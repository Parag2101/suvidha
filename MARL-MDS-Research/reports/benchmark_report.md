# Benchmark evaluation report

**Status:** blocked

## Execution decision

No baseline or MARL-MDS benchmark run was started because:

- The NewsSumm release has zero verified event-level clusters.
- Agent 3 saved no SFT/RL model checkpoint.
- PyTorch and Transformers are absent.
- GPU availability could not be verified because PyTorch and `nvidia-smi` are unavailable.
- CNN/DailyMail, Newsroom, and Multi-News are not present with verified splits.

## Dataset characteristics

- Test examples: 34553
- Average documents per example: 1.000000
- Average source length: 343.065551
- Average reference length: 98.245681
- Classification: single-document SDS

## Split contamination

- Train/test overlap: 13
- Validation/test overlap: 2
- Train/validation overlap: 8
- Counts are intersecting ID/text-hash keys, not necessarily unique example pairs.
- Contamination detected: True

## Scientific integrity

All prediction, metric, table, chart, ablation, and significance values remain unmeasured. No fabricated baseline checkpoints or experimental scores are reported.
