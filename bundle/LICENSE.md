# LANCET licenses

LANCET has separate licenses for model assets and code. This is **not a blanket license for third-party training data**.

| Component | License | Governing notice |
|---|---|---|
| LANCET Nano v0.6.0 weights, tokenizer and model metadata | **Apache-2.0** | [Model license and exact asset scope](MODEL-LICENSE.md); [full license](licenses/Apache-2.0.txt) |
| Upstream Johns Hopkins CLSP Ettin-encoder-150m model | **MIT** | [Upstream model card](licenses/ettin-encoder-150m-upstream-model-card.md); [MIT text](licenses/MIT.txt) |
| LANCET runtime and project-authored code | **MIT** | [Full notice](licenses/pi-jev-guard-MIT.txt), copyright (c) 2026 Tanner Middleton |
| Runtime dependencies | Their own licenses | Installed separately; not bundled |
| Third-party datasets and unreleased research checkpoints | **No license grant here** | [Source-specific provenance](THIRD-PARTY-NOTICES.md) |

The model and runtime licenses permit use, modification and redistribution, including commercial use, subject to their terms. Preserve the applicable notices. The experimental and safety warnings are not additional license restrictions.

## Attribution and provenance

The base model is `jhu-clsp/ettin-encoder-150m` at revision `45d08642849e5c5701b162671ac811b7654bfd9f`; its [original model card](licenses/ettin-encoder-150m-upstream-model-card.md) declares MIT.

Nano v0.6.0 fine-tunes Ettin-encoder-150m on `104,657` protected-clean rows covering project-authored command-semantics and wrapper-invariance contrasts, offline Apache-2.0 synthetic contrastive pairs (`Qwen/Qwen2.5-Coder-32B-Instruct-AWQ` and `Qwen/Qwen2.5-Coder-14B-Instruct-AWQ`, Apache-2.0), non-GPL rows from **ShellRisk-Bench** (train and test splits, excluding `gtfobins` and `nl2bash` origins), and the **Shell Safety v2** training split (MIT). Credits and changes are in [NOTICE.txt](NOTICE.txt), [MODIFICATIONS.md](MODIFICATIONS.md) and [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
