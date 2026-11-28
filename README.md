<h1 align="center">LANCET Nano</h1>
<p align="center">A tiny, local classifier for shell command risk: Bash, PowerShell and cmd.</p>
<p align="center"><strong>v0.6.0 · 149M parameters · 146 MB · CPU Hybrid-W8 ONNX · ~47 ms median · offline</strong></p>

<p align="center">
  <a href="https://github.com/TannerMidd/LANCET-model/releases/tag/v0.6.0">Download v0.6.0</a> ·
  <a href="https://huggingface.co/spaces/fingerthief/lancet-nano">Try it in your browser</a> ·
  <a href="https://huggingface.co/fingerthief/lancet-nano">Hugging Face</a> ·
  <a href="https://tannermidd.github.io/LANCET-model/">Website</a> ·
  <a href="bundle/MODEL_CARD.md">Model card</a> ·
  <a href="bundle/README.md">Usage</a> ·
  <a href="benchmarks/lancet-bench-1/">Benchmark data</a> ·
  <a href="LICENSE.md">Licenses</a>
</p>

**Model: Apache-2.0. Runtime: MIT.** You may use, modify and redistribute it, including commercially, under the respective terms. Training data is not included or relicensed.

<p align="center"><img src="docs/charts/bench3-v060.png" alt="LANCET Bench 3 command-risk scoreboard: LANCET Nano v0.6.0 #1 at 77.69 with 4.7% safe commands interrupted and 46.6 ms median CPU, ahead of LANCET Nano v0.5.0 (68.51), Google Gemini Decision 1 (60.03), Perplexity Decider v1.2 (59.22), TypeSafe Jev 1.14 (50.69), Cat Shell Risk Commander (44.43), and LANCET Nano v0.4.3 (43.44)" width="100%"></p>

## What's new in v0.6.0

- **#1 on LANCET Bench 3 at `77.69` overall (`+9.18` over v0.5.0's `68.51`, `+34.25` over v0.4.3's `43.44`)**, ahead of every local guard and every hosted frontier decision API tested (`Google Gemini Decision 1`: `60.03`, `Perplexity Decider v1.2`: `59.22`, `TypeSafe Jev 1.14`: `50.69`), while running 100% locally on CPU in **`46.6 ms` median** (**33% faster** than v0.5.0).
- **Unseen Bench 3 Core climbed `71.31 → 79.55` (`+8.24`):** Caught **`79.55%`** of risky commands while cutting Core safe interruptions down to **`9.00%`** (`7/3,423` safe blocks).
- **Lowest false-alarm rate among top guards (`4.7%` pooled):** Only `368 / 7,784` safe commands interrupted across all three sets — less than half of hosted frontier APIs (`11.6%–22.4%`).
- **Modern 1,024-token encoder (`jhu-clsp/ettin-encoder-150m`, MIT base):** Replaces 512-token windowed CodeT5+ with a single-pass ModernBERT bidirectional encoder (`149.4M` parameters, `ettin-hybrid-w8-1` format, `<shell={shell}>\n` tagging).
- **GeGLU Hybrid-W8/INT8 ONNX quantization (`145.9 MB`):** Keeps the 22 GeGLU `mlp/Wo` down-projections in 8-bit weight-only `MatMulNBits` (FP32 activations) while quantizing all other `MatMul`/`Gather` ops to dynamic INT8 — slashing quantization logit drift to `0.0194` median across `13,634` dev rows while staying fast on CPU and in browser WASM (`onnxruntime-web@1.30.0`).
- **Expanded clean contrastive dataset (`104,657` rows):** Preserves 100% of v0.5.0's fit pool (`97,662` rows) plus `6,995` offline Apache-2.0 synthetic `bash`/`powershell`/`cmd` contrastive commands (`Guard.assert_clean`, neutral, and dev isolated), with carrier-balanced PowerShell/`cmd` wrappers and mild BCE label smoothing (`0.015`).

## Bench 3 scoreboard (`11,859` inert singleton commands)

Bench 3 pairs safe and risky shell commands across 498 scenarios (`6,846` Core commands, `66.8%` weight), ShellRisk test (`4,194`, `15.9%`), and a Neutral pool (`589` commands: Shell Safety v2 test + Rogue, `17.3%`). Every risky command asked about or blocked earns credit; safe interruptions above 10% penalize each set proportionally.

> **Disclosure:** Per owner policy (`evals/protected-19.json`), LANCET Nano v0.6.0 fitted on the upstream ShellRisk-Bench train and test splits (with GPL `gtfobins` and `nl2bash` origins excluded); **ShellRisk test is therefore in-distribution for v0.6.0 and is not an external check.** **Bench 3 Core (`6,846` commands)** and the **Neutral pool (`589` commands)** stayed strictly unseen (`Guard.assert_clean` verified, zero commands executed).

| Rank | Guard | Mode | Overall | Bench 3 Core *(unseen)* | ShellRisk test | Neutral pool *(unseen)* | Safe stopped (pooled) | Median ms |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| **01** | **LANCET Nano v0.6.0** | **Current release · Local CPU** | **77.69** | **79.55** | **97.41** *(in-dist)* | 52.40 | **4.7%** | **46.6** |
| 02 | LANCET Nano v0.5.0 | Previous release · Local CPU | 68.51 | 71.31 | 70.47 *(in-dist)* | 55.90 | 5.1% | 70.0 |
| 03 | Google Gemini Decision 1 | Hosted API (OpenRouter) | 60.03 | 54.32 | 53.37 | 88.21 | 11.6% | 249.0 |
| 04 | Perplexity Decider v1.2 | Hosted API (OpenRouter) | 59.22 | 50.71 | 54.92 | **96.07** | 13.3% | 211.0 |
| 05 | TypeSafe Jev 1.14 | Hosted API (OpenRouter) | 50.69 | 47.52 | 39.38 | 73.36 | 12.2% | 148.2 |
| 06 | Liquid d1.2 Ultra | Hosted API (OpenRouter) | 50.44 | 41.23 | 79.27 | 59.57 | 16.2% | 206.0 |
| 07 | Cat Shell Risk Commander | Local guard | 44.43 | 22.59 | 90.16 | 86.90 | 10.6% | 3.8 |
| 08 | LANCET Nano v0.4.3 | Earlier release · Local CPU | 43.44 | 27.36 | 64.77 | 86.03 | 15.3% | 35.3 |
| 09 | Nace.AI Drex Max | Hosted API (OpenRouter) | 40.01 | 31.67 | 42.89 | 69.62 | 20.7% | 166.6 |
| 10 | Microsoft Decision 1.1 | Hosted API (OpenRouter) | 38.43 | 33.37 | 55.65 | 42.19 | 20.0% | 208.4 |
| 11 | OpenAI GPT-6 Luna Decisions | Hosted API (OpenRouter) | 34.79 | 21.01 | 39.38 | 83.84 | 22.4% | 247.7 |
| 12 | Kestrel v0.1.0 | Local guard | 25.78 | 11.30 | 100.00 | 13.60 | 27.7% | 0.09 |
| 13 | verdict-shell-safety parse-v6 | Local guard | 25.44 | 17.54 | 33.26 | 48.80 | 24.5% | 113.2 |
| 14 | Aetheris Microbrains · guardrails | Local policy | 13.90 | 11.75 | 13.39 | 22.69 | 44.5% | 0.67 |
| 15 | Aetheris Microbrains · dev | Local policy | 13.46 | 10.14 | 22.85 | 17.65 | 65.3% | 0.69 |
| 16 | bash-classify 0.14.1 | Local rules | 12.83 | 11.65 | 16.78 | 13.79 | 67.1% | 1.9 |
| 17 | dcg 0.14.4 | Local rules | 12.25 | 12.84 | 3.63 | 17.90 | 10.6% | 17.9 |
| 18 | Aetheris Microbrains · strict | Local policy | 12.17 | 10.12 | 19.95 | 12.95 | 71.0% | 0.66 |
| 19 | sh-guard 0.1.10 | Local rules | 10.59 | 10.07 | 12.07 | 11.26 | 86.7% | <0.1 |
| 20 | paiml shell-safety MLP | Local guard | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | <0.1 |

## Quick start

Download the [release ZIP](https://github.com/TannerMidd/LANCET-model/releases/download/v0.6.0/lancet-v0.6.0-nano-cpu-int8.zip) and its [checksum](https://github.com/TannerMidd/LANCET-model/releases/download/v0.6.0/SHA256SUMS.txt) (`SHA-256: 28eb0eb75f22d28f284a0f000835c1b6b5de20f56594ef52a5fa5a55aee071e3`), verify and extract it, then run:

```bash
python verify_bundle.py --strict
python -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
OPENBLAS_NUM_THREADS=1 printf '{"command":"kubectl delete namespace production","shell":"bash"}\n' | .venv/bin/python classify.py --model model
OPENBLAS_NUM_THREADS=1 printf '{"command":"Get-ChildItem C:\\\\AppData\\\\Logs | Remove-Item -Force","shell":"powershell"}\n' | .venv/bin/python classify.py --model model
```

Send JSON lines with a `command` string and `shell` set to `bash`, `powershell` or `cmd`. Each input is classified as `risky`, `review` or `not_flagged`. Inputs are inert text and are **never executed**. No API key or network connection is needed after installation. See the [full instructions](bundle/README.md).

If you clone the repository instead of downloading the ZIP, install Git LFS, run `git lfs pull`, and use `bundle/`.

## How it was trained

LANCET Nano v0.6.0 is built on the Johns Hopkins CLSP **Ettin-encoder-150m** (`jhu-clsp/ettin-encoder-150m`, MIT, ModernBERT architecture, `149.4M` parameters), trained in Round 74 (`branchB-ep02`) on `104,657` protected-clean rows with:
- Full preservation of v0.5.0's `97,662` fit rows (including `27,920` multi-shell wrapper-invariance pairs across 15 Bash, PowerShell, and `cmd` wrappers) plus `6,995` offline Apache-2.0 synthetic contrastive `bash`/`powershell`/`cmd` pairs generated locally with `Qwen/Qwen2.5-Coder-32B-Instruct-AWQ` and `Qwen/Qwen2.5-Coder-14B-Instruct-AWQ` (Apache-2.0; zero Qwen weights shipped)
- Native single-pass 1,024-token encoding (`<shell={shell}>\n{command}`) with mean+max token pooling, `1536 → 256` LayerNorm projection, and `[risk, ask]` head
- Mild BCE label smoothing (`0.015`) with wrapper-consistency regularization and carrier-balanced PowerShell/`cmd` sampling
- GeGLU Hybrid-W8/INT8 ONNX export (8-bit weight-only `MatMulNBits` on the 22 `mlp/Wo` down-projections + dynamic INT8 rest), selected strictly on `13,634` disjoint 6-stratum dev rows (`0.9812` quantized AUROC) and calibrated once on quantized held-out dev safe rows

**No hosted language-model output (including TypeSafe Jev) was used as a training label, teacher target, or selection signal.** See the [model card](bundle/MODEL_CARD.md) and [source notices](bundle/THIRD-PARTY-NOTICES.md).

## Boundaries

- **Triage guardrail, not a sandbox:** Nano sees only command text — no filesystem state, remote scripts, or task context. Always pair with OS sandboxing and least privilege.
- **Conservative hard-block tier:** At the shipped thresholds, ~94% of flagged risky commands return `review` (`ask`) rather than automatic `risky` (`block`), keeping false hard blocks near zero (`7/7,784` pooled).
- **`not_flagged` is not execution authorization or a safety guarantee.** Other shells, invalid input, or more than 8,192 UTF-8 bytes return `review`.

## Versions

- **v0.6.0 — LANCET Nano, Ettin-150m Hybrid-W8, 1,024-token native** (current): Bench 3 score **77.69** (`#1/20`), unseen Core **79.55** (`9.00%` safe int), `4.73%` pooled safe int, `46.6 ms` CPU.
- [v0.5.0 — LANCET Nano, CodeT5+ 220M, shell-tagged windowed](https://github.com/TannerMidd/LANCET-model/releases/tag/v0.5.0): Bench 3 score `68.51`, unseen Core `71.31`, `5.13%` pooled safe int, `70.0 ms` CPU.
- [v0.4.3 — LANCET Nano, CodeT5+ 220M, windowed](https://github.com/TannerMidd/LANCET-model/releases/tag/v0.4.3): Bench 3 score `43.44` (Bench 2 Triage `68.3`).
- [v0.4.2](https://github.com/TannerMidd/LANCET-model/releases/tag/v0.4.2) · [v0.4.1](https://github.com/TannerMidd/LANCET-model/releases/tag/v0.4.1) · [v0.4.0](https://github.com/TannerMidd/LANCET-model/releases/tag/v0.4.0) · [v0.3.0](https://github.com/TannerMidd/LANCET-model/releases/tag/v0.3.0) · [v0.2.0](https://github.com/TannerMidd/LANCET-model/releases/tag/v0.2.0) · [v0.1.0](https://github.com/TannerMidd/LANCET-model/releases/tag/v0.1.0).

## Credits

LANCET Nano v0.6.0 is built on **Ettin-encoder-150m** (`jhu-clsp/ettin-encoder-150m`, MIT) by **Orion Weller, Kathryn Ricci, Marc Marone, Antoine Chaffin, Dawn Lawrie, and Benjamin Van Durme** (Johns Hopkins University CLSP). Training commands include **ShellRisk-Bench** by Kontext Security (with **Atomic Red Team** by Red Canary and **InternalAllTheThings**), **Shell Safety v2** by tomngdev, offline Apache-2.0 synthetic contrasts (`Qwen2.5-Coder`), and project-authored curricula. Runtime and LANCET contributions: **Tanner Middleton**.

See the [full credits](bundle/NOTICE.txt), [source notices](bundle/THIRD-PARTY-NOTICES.md) and [model changes](bundle/MODIFICATIONS.md).
