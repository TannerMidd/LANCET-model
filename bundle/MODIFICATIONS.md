# Modifications to upstream models

**LANCET Nano v0.6.0 is a modified downstream model. It is not the unmodified Johns Hopkins CLSP Ettin-encoder-150m model.**

- **`model/encoder-int8.onnx`:**
  - Architecture: the 22-layer `jhu-clsp/ettin-encoder-150m` bidirectional encoder (ModernBERT architecture) in place of the original masked language modeling head.
  - Lineage: pinned upstream `jhu-clsp/ettin-encoder-150m` (revision `45d08642849e5c5701b162671ac811b7654bfd9f`) fine-tuned in Round 74 (`branchB-ep02`).
  - Training data: `104,657` protected-clean rows covering project-authored command-semantics and domain contrasts, `27,920` multi-shell wrapper-invariance pairs across 15 Bash/PowerShell/`cmd` wrappers, `6,995` offline Apache-2.0 synthetic contrastive pairs, non-GPL `ShellRisk-Bench` rows (train+test, excluding `gtfobins`/`nl2bash`), and `Shell Safety v2` train rows.
  - Training method: zero-centered bounded margin objective with mild BCE label smoothing (`0.015`), carrier-balanced PowerShell/`cmd` wrappers, and boosted `shell-safety` sampling, selected strictly on 6-stratum held-out development data.
  - Export: exported to ONNX (opset 18, native vs. FP32 max diff `1.64e-04`) and quantized with hybrid GeGLU W8/INT8: 8-bit weight-only `MatMulNBits` (`block_size=32`, FP32 activations) on the 22 `mlp/Wo` down-projections + dynamic per-channel `QUInt8` on all remaining `MatMul`/`Gather` ops (full-dev median diff `0.0194`).
- **`model/head.npz` (and browser copies `model/head.json`, `model/head.bin`):** trained pooling projection (`1536 -> 256`), LayerNorm, and `[risk, ask]` head applied in float64 NumPy after the encoder over mean+max pooled token states.
- **`model/tokenizer.json`, `model/tokenizer_config.json`:** Ettin-150m BPE tokenizer files (50,368 vocabulary, up to 1,024 tokens per single pass).
- **`model/model.json`:** display calibration, quantized pooled-dev calibrated review and risky thresholds, `ettin-hybrid-w8-1` input contract, lineage and hashes.
- **`model/export.json`:** integrity metadata. The FP32 graph is not shipped.
- **`classify.py`, `model/classify.py`:** the MIT LANCET runtime updated for `ettin-hybrid-w8-1` single-window 1,024-token inference across Bash, PowerShell, and `cmd`.

The model's license is [Apache-2.0](MODEL-LICENSE.md), with the upstream [MIT license](licenses/MIT.txt) and [Ettin model card](licenses/ettin-encoder-150m-upstream-model-card.md) retained. The runtime code remains [MIT](LICENSE.md). Training data is not included or relicensed. No upstream endorsement is claimed.
