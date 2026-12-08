# Training eligibility gate

- **Status:** blocked
- **Mode:** multi-document summarization
- **Training started:** no
- **Training completed:** 0 epochs, 0 episodes (0%)
- **ML runtime:** torch installed: `False`, Transformers installed: `False`
- **GPU:** not verified; torch and nvidia-smi are unavailable

## Split scans

| Mode | Split | Rows seen | Eligible rows | Exclusions |
|---|---|---:|---:|---|
| mds | train | 279549 | 0 | `{"invalid_document": 17, "missing_reference_summary": 3, "not_multi_document": 279529}` |
| mds | validation | 34664 | 0 | `{"not_multi_document": 34664}` |
| single_document_sft | train | 279549 | 279529 | `{"invalid_document": 17, "missing_reference_summary": 3}` |
| single_document_sft | validation | 34664 | 34664 | `{}` |

Only records with at least two documents, an explicit cluster ID, and `cluster_ground_truth: true` are admitted. This scan does not infer clusters.
