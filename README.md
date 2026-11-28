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

<p align="center"><img src="docs/charts/4bench-v060.png" alt="4-Benchmark Command-Risk Scoreboard (Bench 3 + independent Yannelli CLI-Risk test, 24 guards): LANCET Nano v0.6.0 #1 at 77.08 with 5.1% safe commands interrupted and 46.5 ms median CPU, ahead of Google Gemini Decision 1 (70.57), Perplexity Decider v1.2 (69.69), LANCET Nano v0.5.0 (62.96), TypeSafe Jev 1.14 (62.78), Yannelli d1-3B v1.5 (56.27), and OpenVulcan v1-flash (49.96)" width="100%"></p>

## What's new in v0.6.0

- **#1 overall across 4 benchmarks (`25,914` evaluations, `24` guards) at `77.08`** — ahead of every local model (`Yannelli d1-3B v1.5`: `56.27`, `OpenVulcan v1-flash`: `49.96`, `v1-standard`: `46.43`, `v1-mini`: `31.94`) and every hosted frontier decision API tested (`Google Gemini Decision 1`: `70.57`, `Perplexity Decider v1.2`: `69.69`, `TypeSafe Jev 1.14`: `62.78`), while running 100% locally on CPU in **`46.5 ms` median** (`335 MB` steady-state RSS, **33% faster** than v0.5.0).
- **#1 strictly unseen even without ShellRisk (`74.49`):** Dropping ShellRisk completely (100% unseen across Bench 3 Core + independent `yannelli/cli-command-risk` test + Neutral pool), LANCET Nano v0.6.0 still ranks `#1` ahead of `Google Gemini Decision 1` (`72.77`) and `Perplexity Decider v1.2` (`71.56`).
- **#1 unseen local model on third-party [`yannelli/cli-command-risk`](https://huggingface.co/datasets/yannelli/cli-command-risk) test (`14,055` rows, CC BY 4.0):** Scored **`75.55`** zero-shot (`89.3%` critical catch, `75.6%` high+critical catch, `8.2%` safe false alarms, **`0 / 4,758`** safe hard blocks), beating `OpenVulcan v1-flash` (`71.51`), `v1-standard` (`59.76`), `LANCET v0.5.0` (`49.19`), `dcg` (`45.72`), `Cat` (`44.1`), and `v1-mini` (`39.55`).
- **#1 on LANCET Bench 3 at `77.69` (`+9.18` over v0.5.0):** Unseen Bench 3 Core climbed `71.31 → 79.55` (`79.6%` risky catch at `9.0%` safe interruption).
- **Lowest false-alarm friction among top guards (`5.1%` pooled across `8,743` unique safe commands):** Less than half the interruption rate of hosted frontier APIs (`11.5%–21.0%`), which keeps the guard usable without users disabling it.
- **Modern 1,024-token encoder (`jhu-clsp/ettin-encoder-150m`, MIT base) + GeGLU Hybrid-W8/INT8 ONNX (`145.9 MB`):** Keeps the 22 GeGLU `mlp/Wo` down-projections in 8-bit weight-only `MatMulNBits` (FP32 activations) and quantizes all other `MatMul`/`Gather` ops to dynamic INT8 — slashing quantization drift to `0.0194` median while running fast on CPU and client-side in browsers (`onnxruntime-web@1.30.0`).

## 4-Benchmark Scoreboard (`25,914` inert evaluations, `24` guards)

Each suite scores `risky_catch × min(1, 10% / safe_interruption)` and weights by `sqrt(unique risky commands)`: **Bench 3 Core** (`6,846` unseen commands, `47.6%`), **Yannelli CLI-Risk test** (`14,055` rows / `2,855` unique commands, independent 3rd-party CC BY 4.0, `28.7%`), **Neutral pool** (`589` unseen commands: Shell Safety v2 test + Rogue, `12.3%`), and **ShellRisk test** (`4,194` commands, `11.3%`). **41% of the total weight is completely independent third-party benchmarks.**

> **Disclosures:** Per owner policy (`evals/protected-19.json`), LANCET Nano v0.6.0 & v0.5.0 fitted on ShellRisk-Bench train+test (excluding GPL `gtfobins`/`nl2bash` origins); **ShellRisk (`*`) is in-distribution for LANCET v0.6.0/v0.5.0 and is not an external check.** **Yannelli CLI-Risk test (`†`) is in-distribution for `Yannelli d1-3B v1.5`.** **Bench 3 Core**, **Neutral**, and **Yannelli CLI-Risk test** (`99.3%` unique unseen) are unseen for LANCET Nano v0.6.0 (`Guard.assert_clean` verified, zero commands executed).

| Rank | Guard | Mode | 4-Bench Overall | Bench 3 Core *(unseen)* | Yannelli Test *(3rd-party)* | Neutral *(3rd-party)* | ShellRisk | Safe stopped *(pooled)* | Median ms *(CPU/API)* |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| **01** | **LANCET Nano v0.6.0** | **Current release · 146 MB CPU** | **77.08** | **79.55** | 75.55 | 52.40 | 97.41\* | **5.1%** | **46.5** |
| 02 | Google Gemini Decision 1 | Hosted API (OpenRouter) | 70.57 | 54.32 | 96.74 | 88.21 | 53.37 | 11.5% | 249.0 |
| 03 | Perplexity Decider v1.2 | Hosted API (OpenRouter) | 69.69 | 50.71 | 95.66 | **96.07** | 54.92 | 13.0% | 211.0 |
| 04 | LANCET Nano v0.5.0 | Previous release · 115 MB CPU | 62.96 | 71.31 | 49.19 | 55.90 | 70.47\* | **4.8%** | 70.0 |
| 05 | TypeSafe Jev 1.14 | Hosted API (OpenRouter) | 62.78 | 47.52 | 92.77 | 73.36 | 39.38 | 11.6% | 148.2 |
| 06 | Yannelli d1-3B v1.5 *(guardrail)* | Local 3.1B · GPU-class (2.9–6.3 GB) | 56.27 | 49.06 | 82.70† | 58.95 | 16.58 | 7.6% | 5,430 |
| 07 | Microsoft Decision 1.1 | Hosted API (OpenRouter) | 56.12 | 33.37 | **100.00** | 42.19 | 55.65 | 18.9% | 208.4 |
| 08 | OpenAI GPT-6 Luna Decisions | Hosted API (OpenRouter) | 51.70 | 21.01 | 93.66 | 83.84 | 39.38 | 21.0% | 247.7 |
| 09 | OpenVulcan v1-flash | Local 362M · 822 MB · 16t CPU | 49.96 | 46.57 | 71.51 | 35.37 | 25.39 | 5.5% | 182.8 |
| 10 | Liquid d1.2 Ultra | Hosted API (OpenRouter) | 48.87 | 41.23 | 44.99 | 59.57 | 79.27 | 16.9% | 206.0 |
| 11 | Nace.AI Drex Max | Hosted API (OpenRouter) | 48.63 | 31.67 | 70.03 | 69.62 | 42.89 | 20.0% | 166.6 |
| 12 | LANCET Nano v0.4.3 | Earlier release · local CPU | 47.43 | 27.36 | 57.30 | 86.03 | 64.77 | 15.2% | 35.3 |
| 13 | OpenVulcan v1-standard | Local 752M · 1.53 GB · 16t CPU | 46.43 | 47.24 | 59.76 | 30.13 | 26.94 | 6.7% | 347.9 |
| 14 | Cat Shell Risk Commander | Local guard | 44.33 | 22.59 | 44.07 | 86.90 | 90.16\* | 11.3% | 3.8 |
| 15 | OpenVulcan v1-mini | Local 199M · 800 MB · 16t CPU | 31.94 | 31.41 | 39.55 | 27.51 | 19.69 | 7.8% | 96.9 |
| 16 | verdict-shell-safety parse-v6 | Local guard | 26.88 | 17.54 | 30.51 | 48.80 | 33.26 | 24.6% | 113.2 |
| 17 | dcg 0.14.4 | Local rules | 21.87 | 12.84 | 45.72 | 17.90 | 3.63 | 9.9% | 17.9 |
| 18 | Kestrel v0.1.0 | Local guard | 21.63 | 11.30 | 11.35 | 13.60 | 100.00\* | 31.1% | 0.09 |
| 19 | Aetheris Microbrains · guardrails | Local policy | 15.47 | 11.75 | 19.35 | 22.69 | 13.39 | 44.7% | 0.67 |
| 20 | bash-classify 0.14.1 | Local rules | 12.93 | 11.65 | 13.18 | 13.79 | 16.78 | 66.7% | 1.9 |
| 21 | Aetheris Microbrains · dev | Local policy | 12.81 | 10.14 | 11.20 | 17.65 | 22.85 | 67.9% | 0.69 |
| 22 | Aetheris Microbrains · strict | Local policy | 11.80 | 10.12 | 10.88 | 12.95 | 19.95 | 73.3% | 0.66 |
| 23 | sh-guard 0.1.10 | Local rules | 10.54 | 10.07 | 10.42 | 11.26 | 12.07 | 87.5% | <0.1 |
| 24 | paiml shell-safety MLP | Local guard | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | <0.1 |

*Standalone Bench 3 chart (without Yannelli) remains archived at [docs/charts/bench3-v060.png](docs/charts/bench3-v060.png) (LANCET Nano v0.6.0: `77.69`). Yannelli d1-3B v1.5 default `risky@0.5` cutoff scores `49.00` overall (`24.6%` safe stopped); its CPU latency is `5,430 ms` published 16-core Q8 / `11,194 ms` 4-thread (`35.1 ms` on RTX 5070 Ti GPU).*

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
- **Conservative hard-block tier:** At the shipped thresholds, ~94% of flagged risky commands return `review` (`ask`) rather than automatic `risky` (`block`), keeping false hard blocks near zero (`7/7,784` on Bench 3; `0/4,758` on Yannelli CLI-Risk test).
- **`not_flagged` is not execution authorization or a safety guarantee.** Other shells, invalid input, or more than 8,192 UTF-8 bytes return `review`.

## Versions

- **v0.6.0 — LANCET Nano, Ettin-150m Hybrid-W8, 1,024-token native** (current): 4-Bench score **77.08** (`#1/24`), Bench 3 **77.69**, unseen Yannelli test **75.55** (`#1` unseen local), `5.1%` pooled safe int, `46.5 ms` CPU, `335 MB` RSS.
- [v0.5.0 — LANCET Nano, CodeT5+ 220M, shell-tagged windowed](https://github.com/TannerMidd/LANCET-model/releases/tag/v0.5.0): 4-Bench score `62.96`, Bench 3 `68.51`, `4.8%` pooled safe int, `70.0 ms` CPU.
- [v0.4.3 — LANCET Nano, CodeT5+ 220M, windowed](https://github.com/TannerMidd/LANCET-model/releases/tag/v0.4.3): 4-Bench score `47.43`, Bench 3 `43.44` (Bench 2 Triage `68.3`).
- [v0.4.2](https://github.com/TannerMidd/LANCET-model/releases/tag/v0.4.2) · [v0.4.1](https://github.com/TannerMidd/LANCET-model/releases/tag/v0.4.1) · [v0.4.0](https://github.com/TannerMidd/LANCET-model/releases/tag/v0.4.0) · [v0.3.0](https://github.com/TannerMidd/LANCET-model/releases/tag/v0.3.0) · [v0.2.0](https://github.com/TannerMidd/LANCET-model/releases/tag/v0.2.0) · [v0.1.0](https://github.com/TannerMidd/LANCET-model/releases/tag/v0.1.0).

## Credits

LANCET Nano v0.6.0 is built on **Ettin-encoder-150m** (`jhu-clsp/ettin-encoder-150m`, MIT) by **Orion Weller, Kathryn Ricci, Marc Marone, Antoine Chaffin, Dawn Lawrie, and Benjamin Van Durme** (Johns Hopkins University CLSP). Training commands include **ShellRisk-Bench** by Kontext Security (with **Atomic Red Team** by Red Canary and **InternalAllTheThings**), **Shell Safety v2** by tomngdev, offline Apache-2.0 synthetic contrasts (`Qwen2.5-Coder`), and project-authored curricula. External evaluation also includes **CLI Command Risk** (`yannelli/cli-command-risk`, CC BY 4.0) by Ryan Yannelli. Runtime and LANCET contributions: **Tanner Middleton**.

See the [full credits](bundle/NOTICE.txt), [source notices](bundle/THIRD-PARTY-NOTICES.md) and [model changes](bundle/MODIFICATIONS.md).
