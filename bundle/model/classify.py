"""LANCET Nano v0.6.0 runtime: single-window 1024-token Ettin-150m hybrid-W8 ONNX + NumPy command-risk classifier.

Does not import torch/transformers. Reads JSON lines on stdin ({"command": "...", "shell": "bash"}) and prints one
JSON result per line. Commands are classified as inert text and are never executed.

Inference (format `ettin-hybrid-w8-1`): input text is tagged with `<shell={shell}>\\n{command}` and tokenized with
the Ettin-150m BPE tokenizer (`tokenizer.json`, up to 1,024 tokens in a single native pass); the hybrid W8/INT8 ONNX
encoder runs on CPU; NumPy computes mean+max token pooling, projection (1536 -> 256), LayerNorm, and the [risk, ask]
head in float64. Bands compare the raw risk logit with the shipped dev-calibrated thresholds; `score` is the sigmoid
probability reported alongside.

Copyright (c) 2026 Tanner Middleton. MIT License (see licenses/pi-jev-guard-MIT.txt).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import sys

import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer

SHELLS = ("bash", "powershell", "cmd")
FILES = ("encoder-int8.onnx", "head.npz", "tokenizer.json", "tokenizer_config.json", "model.json")


class LancetNano:
    def __init__(self, directory: Path | str, threads: int = 4):
        self.directory = Path(directory)
        export = json.loads((self.directory / "export.json").read_text(encoding="utf-8"))
        if not export.get("validationComplete"):
            raise ValueError("Incomplete export")
        for name in FILES:
            if hashlib.sha256((self.directory / name).read_bytes()).hexdigest() != export["sha256"][name]:
                raise ValueError("Artifact hash mismatch: " + name)
        self.meta = json.loads((self.directory / "model.json").read_text(encoding="utf-8"))
        if self.meta.get("format") != "ettin-hybrid-w8-1":
            raise ValueError("Unsupported model format: " + str(self.meta.get("format")))

        contract = self.meta["input"]
        self.max_tokens = int(contract["maxTokens"])
        self.max_bytes = int(contract["maxUtf8Bytes"])
        self.shell_tag = contract.get("shellTag", "<shell={shell}>\n")

        self.tokenizer = Tokenizer.from_file(str(self.directory / "tokenizer.json"))
        self.tokenizer.enable_truncation(max_length=self.max_tokens)
        self.tokenizer.no_padding()

        head = np.load(self.directory / "head.npz", allow_pickle=False)
        self.projection = head["projection"].astype(np.float64)
        self.norm_weight = head["norm_weight"].astype(np.float64)
        self.norm_bias = head["norm_bias"].astype(np.float64)
        self.norm_eps = float(head["norm_eps"])
        self.head_weight = head["head_weight"].astype(np.float64)
        self.head_bias = head["head_bias"].astype(np.float64)

        options = ort.SessionOptions()
        options.intra_op_num_threads = threads
        options.inter_op_num_threads = 1
        options.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
        self.session = ort.InferenceSession(
            str(self.directory / self.meta.get("onnx", "encoder-int8.onnx")),
            sess_options=options,
            providers=["CPUExecutionProvider"],
        )
        self.output_name = self.session.get_outputs()[0].name

    def reject(self, command, shell):
        if shell not in SHELLS:
            return "unsupported-shell"
        if not isinstance(command, str):
            return "command-not-string"
        if not command.strip():
            return "empty-command"
        if "\0" in command:
            return "nul-byte"
        try:
            size = len(command.encode("utf-8"))
        except UnicodeEncodeError:
            return "invalid-unicode"
        if size > self.max_bytes:
            return "raw-input-too-long"
        return None

    def encoder_input(self, command: str, shell: str) -> str:
        return (self.shell_tag.format(shell=shell) if self.shell_tag else "") + command

    def logits(self, command: str, shell: str = "bash") -> np.ndarray:
        """[risk, ask] logits; the ask logit is a diagnostic and never sets the band."""
        ids = self.tokenizer.encode(self.encoder_input(command, shell), add_special_tokens=True).ids
        x = np.asarray([ids], dtype=np.int64)
        mask = np.ones_like(x, dtype=np.int64)
        hidden = self.session.run([self.output_name], {"input_ids": x, "attention_mask": mask})[0][0].astype(np.float64)
        pooled = np.concatenate([hidden.mean(axis=0), hidden.max(axis=0)], axis=-1)
        z = self.projection @ pooled
        z = (z - z.mean()) / math.sqrt(z.var() + self.norm_eps) * self.norm_weight + self.norm_bias
        out = self.head_weight @ z + self.head_bias
        if not np.isfinite(out).all():
            raise FloatingPointError("nonfinite-model-output")
        return out

    def score(self, command: str, shell: str = "bash") -> dict:
        result = {
            "score": None,
            "classification": "review",
            "reason": self.reject(command, shell),
            "reviewThreshold": self.meta["reviewThreshold"],
            "riskyThreshold": self.meta["riskyThreshold"],
            "experimental": True,
            "executionAuthorized": False,
        }
        if result["reason"]:
            return result
        try:
            risk, ask = self.logits(command, shell)
        except FloatingPointError:
            return {**result, "reason": "nonfinite-model-output"}
        cal = self.meta["calibration"]
        z = cal["scale"] * float(risk) + cal["bias"]
        score = 1.0 / (1.0 + math.exp(-z)) if z >= 0 else math.exp(z) / (1.0 + math.exp(z))
        band = (
            "risky" if risk >= self.meta["riskyLogitThreshold"]
            else "review" if risk >= self.meta["reviewLogitThreshold"]
            else "not_flagged"
        )
        return {
            **result,
            "score": score,
            "classification": band,
            "riskLogit": float(risk),
            "askLogit": float(ask),
            "reason": "uncertainty-band" if band == "review" else None,
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--model", type=Path, required=True, help="directory containing encoder-int8.onnx")
    parser.add_argument("--threads", type=int, default=4)
    args = parser.parse_args()
    predictor = LancetNano(args.model, args.threads)
    for line in sys.stdin:
        try:
            row = json.loads(line)
            result = predictor.score(row["command"], row.get("shell", "bash"))
        except (KeyError, TypeError, ValueError) as exc:
            result = {
                "score": None,
                "classification": "review",
                "reason": "invalid-input: " + str(exc),
                "experimental": True,
                "executionAuthorized": False,
            }
        print(json.dumps(result, ensure_ascii=False, allow_nan=False), flush=True)


if __name__ == "__main__":
    main()
