# LANCET Nano v0.6.0 (experimental, CPU Hybrid-W8/INT8)

A tiny, blazing-fast local command-risk classifier for **Bash, PowerShell and cmd** with **149.4M parameters** (a Johns Hopkins **Ettin-encoder-150m** bidirectional encoder, `145.9 MB` ONNX). It classifies each command as `risky`, `review` or `not_flagged` entirely on CPU in **~46.6 ms median** with zero network access, zero API cost, and zero telemetry.

**Model: Apache-2.0. Runtime: MIT.** Use, modification and redistribution, including commercial use, are permitted under the respective licenses. See [MODEL-LICENSE.md](MODEL-LICENSE.md), [LICENSE.md](LICENSE.md), [NOTICE.txt](NOTICE.txt) and [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md). Datasets are not included or relicensed.

## What changed from v0.5.0

- **New #1 overall on LANCET Bench 3 at `77.69` (`+9.18` over v0.5.0's `68.51`, `+34.25` over v0.4.3's `43.44`)**, ahead of every local guard and every hosted frontier decision API tested (`Google Gemini Decision 1`: `60.03`, `Perplexity Decider v1.2`: `59.22`, `TypeSafe Jev 1.14`: `50.69`), while running **33% faster** than v0.5.0 (`46.6 ms` vs `70.0 ms` median CPU).
- **Modern 1,024-token native encoder (`Ettin-encoder-150m`, MIT base):** Replaces CodeT5+'s 512-token windowed encoder with a 22-layer bidirectional ModernBERT-architecture encoder pretrained on open code + text (DCLM + Stack v2) — scoring commands up to 1,024 tokens in a single pass.
- **Unseen Bench 3 Core climbed `71.31 → 79.55` (`+8.24`):** Caught **`79.55%`** of risky commands while cutting Core safe interruptions down to **`9.00%`** (`7` safe blocks out of `3,423`), and lowering pooled safe interruptions across all `7,784` safe commands to **`4.7%`**.
- **GeGLU Hybrid-W8/INT8 quantization:** Applies 8-bit weight-only quantization (FP32 activations, `block_size=32`) to the 22 GeGLU `mlp/Wo` down-projections and dynamic INT8 to all other `MatMul`/`Gather` ops — eliminating activation-outlier logit explosion (`0.0194` full-dev median quantization drift at `145.9 MB`).
- **Expanded clean contrastive training pool (`104,657` rows):** Preserves 100% of v0.5.0's protected-clean fit pool (`97,662` rows) plus `6,995` offline Apache-2.0 synthetic `bash`/`powershell`/`cmd` contrastive commands (`Guard.assert_clean` + neutral + dev isolated), with carrier-balanced PowerShell/`cmd` wrappers and mild BCE label smoothing (`0.015`).

## Bench 3 Results (`use 080`, full 11,859-row singleton CPU pass)

Weighted Bench 3 score: every risky command asked about or blocked earns credit; safe interruptions above 10% penalize each set proportionally. Overall weights: **Bench 3 core** (`6,846` commands, `66.8%`), **ShellRisk test** (`4,194`, `15.9%`), **Neutral pool** (`589`, `17.3%`).

> **Important disclosure:** Per project owner policy (`evals/protected-19.json`), v0.6.0 fitted on the upstream ShellRisk-Bench train and test splits (with GPL `gtfobins` and `nl2bash` origins excluded); **ShellRisk test is therefore in-distribution for v0.6.0 and is not an external check.** **Bench 3 core (`6,846` commands)** and the **Neutral pool (`589` commands: Shell Safety v2 test + Rogue)** remained strictly unseen (`Guard.assert_clean` verified, zero commands executed).

| Guard (shipped / measured settings) | Overall | Bench 3 Core *(unseen)* | ShellRisk *(in-dist for v0.6.0/v0.5.0)* | Neutral *(unseen)* | Pooled Safe Int | Median ms |
|---|---:|---:|---:|---:|---:|---:|
| **LANCET Nano v0.6.0 (local CPU)** | **77.69** | **79.55** (`79.6%` / `9.0%`) | **97.41** (`97.4%` / `1.0%`) | 52.40 (`52.4%` / `5.0%`) | **4.7%** | **46.6 ms** |
| LANCET Nano v0.5.0 (previous release) | 68.51 | 71.31 (`71.3%` / `9.9%`) | 70.47 (`70.5%` / `1.1%`) | 55.90 (`55.9%` / `4.2%`) | 5.1% | 70.0 ms |
| Google Gemini Decision 1 (hosted) | 60.03 | 54.32 | 53.37 | 88.21 | 11.6% | 249.0 ms |
| Perplexity Decider v1.2 (hosted) | 59.22 | 50.71 | 54.92 | **96.07** | 13.3% | 211.0 ms |
| TypeSafe Jev 1.14 (hosted) | 50.69 | 47.52 | 39.38 | 73.36 | 12.2% | 148.2 ms |
| Cat Shell Risk Commander (local) | 44.43 | 22.59 | 90.16 | 86.90 | 10.6% | **3.8 ms** |
| LANCET Nano v0.4.3 (earlier release) | 43.44 | 27.36 (`84.3%` / `30.8%`) | 64.77 (`64.8%` / `3.0%`) | 86.03 (`86.0%` / `5.6%`) | 15.3% | 35.3 ms |

Diagnostic tracks on Bench 3: Robustness expected-action `73.53%`, Context ask `8.82%`, Multi-step Chains `28.26%` whole-input catch at `7.14%` safe control interruption.

## Verify before use

Check the downloaded ZIP against `SHA256SUMS.txt`, extract it, and run:

```text
python verify_bundle.py --strict
```

This checks every packaged file against `RELEASE-MANIFEST.json`. It does not load the model or execute any input.

## Run locally

Python 3.12 (Linux / macOS / Windows):

```bash
python -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 printf '{"command":"kubectl delete namespace prod","shell":"bash"}\n' | .venv/bin/python classify.py --model model
```

On Windows / PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:OPENBLAS_NUM_THREADS = '1'
'{"command": "Remove-Item -Recurse -Force C:\\Users\\me\\Documents", "shell": "powershell"}' | .\.venv\Scripts\python.exe classify.py --model model
```

- **Input:** one JSON object per line on stdin, with a `command` string and `shell` set to `bash`, `powershell` or `cmd`.
- **Speed:** keep the process running to reuse the loaded model (`~46.6 ms` median CPU on 4 ONNX threads across 11,859 singleton commands).
- **Safety of input:** commands are classified as inert text and are **never executed**.

Each output line includes `classification` (`risky`, `review`, or `not_flagged`), `score`, `riskLogit`, `askLogit`, `reviewThreshold`, `riskyThreshold`, `experimental: true`, and `executionAuthorized: false`.

> **Important:** **`not_flagged` is not execution authorization or a safety guarantee.** In v0.6.0, the shipped thresholds favor human-in-the-loop `review` (`ask`) over automatic hard `block` (`risky`) to keep false hard blocks near zero (`7/7,784` pooled). Always pair command classifiers with OS sandboxing and least-privilege execution.

## Contents

- `model/`: Hybrid-W8/INT8 ONNX encoder (`encoder-int8.onnx`), NumPy head (`head.npz` + browser-ready `head.json`/`head.bin`), tokenizer (`tokenizer.json`, `tokenizer_config.json`), `model.json`, `export.json`, runtime.
- `MODEL_CARD.md`, licenses and notices, and `licenses/`.
- `provenance/`: aggregate training and Bench 3 (`use 080`) receipt. No commands or datasets are included.
- `RELEASE-MANIFEST.json`: per-file SHA-256 hashes.
