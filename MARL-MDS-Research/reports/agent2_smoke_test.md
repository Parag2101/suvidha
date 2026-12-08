# Agent 2 smoke-test record

This is a two-example software smoke test from the existing **training** JSONL split,
not an evaluation result. Both input rows have one document and `cluster_id: null`.
No validation or test records were read.

| Measurement | Observed value |
|---|---:|
| Examples processed | 2 |
| Failed examples | 0 |
| Generation mode | `extractive_fallback_not_abstractive` |
| A1 selected sentences | 8 and 10 |
| A1 approximate token counts | 204 / 768 and 268 / 768 |
| Summary lengths | 131 and 154 whitespace-separated words |
| End-to-end latency | 0.0206 s and 0.0219 s |
| Mean latency | 0.0213 s/example |
| Device | CPU |
| CUDA/GPU available | No |
| PyTorch / Transformers installed | No |
| Model parameter count | Not measured (no pretrained model loaded) |
| Pretrained-model GPU memory | Not applicable |
| Configured generator input cap | 1,024 model tokens (not exercised by fallback) |
| RL-trained | No |

Latency values include local parsing, A1 packing, A2 aggregation and the extractive
fallback on this machine; they are not representative pretrained-model benchmarks.
The token counter is an approximation, not the configured model tokenizer. Pilot
outputs and verbose traces containing dataset text remain untracked under
`outputs/pilot/`.
