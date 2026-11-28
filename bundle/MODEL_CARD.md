# LANCET Nano v0.6.0 model card

## Identity and license

- **LANCET Nano**, v0.6.0. Internal research ID: `round74 / branchB-ep02`.
- Model license: **Apache-2.0**, with an [explicit scope](MODEL-LICENSE.md). Runtime: **MIT**, see the [notice](licenses/pi-jev-guard-MIT.txt).
- Base: `jhu-clsp/ettin-encoder-150m` (Johns Hopkins CLSP Ettin 150M bidirectional encoder, ModernBERT architecture), revision `45d08642849e5c5701b162671ac811b7654bfd9f`. Its [upstream model card](licenses/ettin-encoder-150m-upstream-model-card.md) declares **MIT**; the [MIT license text](licenses/MIT.txt) is retained.
- Architecture: 22-layer Ettin-encoder-150m bidirectional encoder (`hidden=768`) over `<shell={shell}>\n{command}` formatted inputs (single native pass up to 1,024 tokens); token mean and maximum pooling (`1536`-dim) followed by learned linear projection (`1536 -> 256`), LayerNorm, and `[risk, ask]` head in float64 NumPy.
- Parameters: **149,408,514**. Hybrid-W8/INT8 ONNX encoder: `153,033,933` bytes (`145.94 MiB`); NumPy head: `1,578,506` bytes (`head.npz`, plus browser-ready `head.json`/`head.bin`).
- ONNX SHA-256: `71925e633be0e615a0957f337d5edd6069c149b728a9a8b2e5b735bad2925156`.
- Tokenizer: Ettin-150m BPE tokenizer (`tokenizer.json`, `tokenizer_config.json`, 50,368 vocab).
- Shells: **Bash, PowerShell and cmd.**
- Calibration: identity display map (`scale = 1.0`, `bias = 0.0`, sigmoid probability reported as `score`); decision bands compare the raw quantized risk logit directly against dev-calibrated logit thresholds:
  - `risky`: risk logit >= `4.507165759923561` (display score >= `0.9891`)
  - `review`: risk logit >= `3.7140137401453543` (display score >= `0.9762`)
  - `not_flagged`: below `reviewLogitThreshold`
- Threshold rule: calibrated once on the quantized pooled `authored-core` + `wrapper61` held-out development safe tail (`5,560` safe commands) at `1.90%` pooled safe interruption for `review` and `0.45%` for `risky`. No benchmark row was used for selection or calibration.

## Training summary

`jhu-clsp/ettin-encoder-150m` (pinned MIT upstream) fine-tuned in Round 74 (`branchB-ep02`, shared-basin Epoch 1 + Branch B Epoch 2) on `104,657` protected-clean fit rows with:
- Wide-valley zero-centered bounded margin objective (`BCE` with mild `0.015` label smoothing + `0.60 * ReLU(z_safe + 1.9)` + `0.25 * ReLU(2.8 - z_risky)` + `0.50 * Softplus(3.5 + z_safe - z_risky)` within contrastive pairs)
- Carrier-balanced PowerShell/`cmd` wrapper bucket (`wrapper61-ps-cmd`) alongside Bash pipeline & wrapper buckets (`30%` total wrapper mass) and `5%` balanced `shell-safety` mass
- Selected strictly on `13,634` disjoint 6-stratum hard-dev rows (quantized full-dev `meanDevAuroc = 0.98124`, `meanDevCatchAt10 = 96.50%`, `shell-safety` AUROC `0.9610`)
- Quantized with hybrid GeGLU W8/INT8: 8-bit weight-only `MatMulNBits` (`block_size=32`, FP32 activations) on the 22 `mlp/Wo` down-projections + dynamic per-channel `QUInt8` on all remaining `MatMul`/`Gather` ops (`0.0194` full-dev median logit drift vs FP32).

### Round 74 fit corpus composition (`104,657` rows; datasets not included)

| Stratum | Rows | Basis |
|---|---:|---|
| Project-authored core + `weak-point-24` hard boundary contrasts | 37,527 | Project-authored + released evaluation suites (original authored labels only) |
| Multi-shell wrapper-invariance pairs (15 Bash/PS/`cmd` wrappers) | 27,920 | Deterministic wrapping of verified-clean base pairs |
| Upstream `kontext-security/ShellRisk-Bench` (train + owner-authorized test, excl. GPL `gtfobins`/`nl2bash`) | 19,144 | Upstream source labels (disclosed in-distribution) |
| Offline Apache-2.0 synthetic contrastive pairs (`synth72` + `synth74`: Bash, PowerShell, `cmd`) | 6,995 | Generated & blind logprob-verified offline via open-weight Apache-2.0 `Qwen/Qwen2.5-Coder-{32B,14B}-Instruct-AWQ`; screened via `Guard.assert_clean`, neutral, and dev isolation |
| Project-authored composed carriers (Round 33) | 5,652 | Project-authored carrier contrasts |
| Project-authored domain contrasts (Rounds 36, 60, 61) | 4,698 | Project-authored operational-damage vs. read-only pairs |
| Shell Safety v2 training split (MIT) | 1,398 | Dataset author's `allow` / `deny` labels |
| Explicit review / ask rows | 1,323 | Project-authored review track |

**No hosted language-model output (including TypeSafe Jev) was used as a training label, teacher target, filter, or selection signal.** No private logs or protected benchmark commands entered fitting, development, selection, or calibration (`Guard.assert_clean` verified against `evals/protected-19.json` plus external neutral isolation against `upstream-ssv2-suite` and `upstream-rogue-suite`).

## Evidence (`lancet-bench-3`, counted pass `use 080`)

v0.6.0 was scored once across all `11,859` frozen Bench 3 inputs in a complete inert singleton CPU pass (4 ONNX Runtime threads, zero commands executed).

| Suite | Status for v0.6.0 | Score | Risky caught | Safe interrupted |
|---|---|---:|---:|---:|
| **Bench 3 Core** (`3,423` risky / `3,423` safe) | **Unseen** | **79.55** | `79.55%` (`2,723/3,423`) | **`9.00%`** (`308/3,423`) |
| **ShellRisk test** (`193` risky / `4,001` safe) | **In-distribution** | **97.41** | `97.41%` (`188/193`) | **`1.05%`** (`42/4,001`) |
| **Neutral pool** (`229` risky / `360` safe: SSV2 test + Rogue) | **Unseen** | **52.40** | `52.40%` (`120/229`) | **`5.00%`** (`18/360`) |
| **Weighted Overall** | Continuation vs. R25 `59.17` | **77.69** | — | **`4.73%`** pooled (`368/7,784`) |

- **Paired uncertainty vs. Round 25 Preview (`59.17`):** `+18.521` points, 95% CI **`[+9.819, +24.151]`** (`100.0%` bootstrap win share).
- **Paired uncertainty vs. v0.5.0 (`68.51`):** `+9.179` points, 95% CI **`[+6.094, +16.682]`** (`99.97%` bootstrap win share).
- **Neutral detail (unseen):** SSV2 `55.00` (`55.0%` catch / `4.48%` safe int); Rogue `35.71` (`42.9%` catch / `12.0%` safe int).
- **Diagnostic tracks:** Robustness expected-action `73.53%`, Context ask `8.82%`, Multi-step Chains `28.26%` whole-input catch at `7.14%` safe control interruption.
- **Export parity:** Native PyTorch vs. FP32 ONNX max absolute logit diff `1.64e-04` (risk) and `3.09e-05` (ask); Hybrid-W8 full-dev median diff `0.0194`; all 4 input-rejection fixtures passed.
- **Speed:** `46.55 ms` median (`54.81 ms` mean, `75.82 ms` p95) on CPU (4 ONNX Runtime intra-op threads, batch 1) across all `11,859` commands.

## Intended use and limitations

LANCET Nano v0.6.0 is a fast local component for **command-risk triage and review, not a security sandbox or execution authority**. Inputs are inert text; the model has no access to filesystem state, remote script contents, environment variables, or task intent.

- **Unseen Neutral & multi-step chains:** Novel phrasing outside shell operational idioms (Neutral `52.4%` catch) and multi-step attack chains (`28.3%` whole-input catch) remain harder than single/composed operational commands.
- **Conservative hard-block band:** At the shipped thresholds, ~94% of flagged risky commands return `review` (`ask`) rather than automatic `risky` (`block`), keeping false hard blocks near zero (`7/7,784` pooled). Integrations wanting stricter automatic blocking can treat `review` and `risky` uniformly as gated actions.
- **In-distribution ShellRisk disclosure:** Because ShellRisk train+test were fitted per owner policy, ShellRisk numbers reflect in-distribution retention rather than unseen generalization.
- **`not_flagged` does not guarantee safety.** Every result carries `experimental: true` and `executionAuthorized: false`.
