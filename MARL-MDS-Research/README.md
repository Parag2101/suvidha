# MARL-MDS Research: NewsSumm acquisition and audit

Source: [Zenodo record 17670865](https://zenodo.org/records/17670865),
DOI [10.5281/zenodo.17670865](https://doi.org/10.5281/zenodo.17670865).
The record publishes version 1.0.0, open access under CC BY 4.0, created by
Manish Motghare. Its only file is `NewsSumm Dataset.xlsx` (372,450,330 bytes),
published MD5 `1b55e77a5e22a1d82d744a71dcf86fc3`. Keep the original in
`data/raw/` unchanged. The downloaded SHA-256 is
`372F934101BD2DCB27AF2918709404D47817BFCC97EC07EF4A300F37430F47BA`.

The observed workbook contains article-summary rows and no article, event, or cluster
identifier. This repository reports the source as an article-summary resource and
does not claim verified MDS ground truth.

## Reproduce acquisition and audit

From this directory:

```powershell
python -m pip install -r requirements.txt
python src/download_dataset.py
python src/verify_integrity.py
python src/dataset_statistics.py
```

`download_dataset.py` fetches the published record metadata, resumes interrupted
downloads, verifies Zenodo file sizes/checksums, skips already verified files, and
writes `data/raw/download_manifest.json` and `data/raw/download_log.txt`.
`verify_integrity.py` validates all expected local files, checks archive CRCs, opens
supported formats, and counts workbook data rows. `dataset_statistics.py` streams
the complete workbook and writes reports to `reports/`, tables to
`outputs/tables/`, and actual-data charts to `outputs/figures/`.

The audit's duplicate definition is exact normalized-text SHA-256; it does not
estimate near-duplicate leakage. The release metadata does not publish an expected
record count. No document groups or cluster statistics can be inferred from this
release's schema. Previous experiment-preparation artifacts under `data/processed/`
and `data/splits/` are not a substitute for verified cluster-level splits.

## Tests

```powershell
python -m pytest tests -q
```

## Agent 2: MARL-MDS core interfaces

The cooperating A1/A2/A3 components, configurations, equations, input/output
contracts, and limitations are documented in [docs/architecture.md](docs/architecture.md),
[docs/mathematical_formulation.md](docs/mathematical_formulation.md), and
[docs/model_interfaces.md](docs/model_interfaces.md). The NewsSumm release remains
single-document-only; the current pipeline is a smoke-testable architecture with an
explicit extractive fallback, not an RL-trained or validated MDS system.

Run a small pilot only on the training split:

```powershell
python src/run_marl_mds.py --input data/splits/train.jsonl --limit 2
```

For pretrained inference, consult [requirements-optional.txt](requirements-optional.txt)
for the optional BART/PEGASUS/T5 and MiniLM stack. No test split is read by this
command. Run diagnostics and check `generation_mode` before describing outputs as
abstractive.

## Agent 3: gated SFT and RL infrastructure

The SFT/RL utilities enforce the verified-cluster schema before training and refuse
the held-out test split. Run `python src/training/check_training_data.py` to
regenerate the MDS eligibility report. The NewsSumm release does not provide
verified clusters, so the default MDS training configuration is expected to stop
before loading model weights. An explicit `single_document_sft` run is a different
task and must not be called MDS training.

See [docs/training.md](docs/training.md) for SFT commands, multi-agent trainer
interfaces, reward requirements, checkpoint recovery, and known limitations.
Optional PyTorch/Transformers dependencies are in `requirements-optional.txt`;
they are not installed by the dataset-audit requirements.

## Agent 4: evaluation framework

The evaluation package is designed to block benchmark execution rather than invent
experimental results. It validates the NewsSumm test split, detects exact split
overlap, records baseline and MARL-MDS checkpoint status, and defines reproducible
metric/statistical interfaces. The current benchmark is blocked:

- NewsSumm test is a 34,553-row single-document fallback, not verified MDS.
- Agent 3 has no trained checkpoint.
- PyTorch and Transformers are unavailable.
- CNN/DailyMail, Newsroom, and Multi-News are not present as verified official splits.
- Exact text/ID overlap was detected across split pairs; the overlap is reported
  honestly and the contaminated test may not support a valid final benchmark.

Run:

```powershell
python src/evaluation/run_evaluation.py
python src/evaluation/ablation/run_ablation.py
python src/evaluation/generate_charts.py
python -m pytest tests/test_evaluation_pipeline.py -q
```

See [docs/evaluation.md](docs/evaluation.md), [reports/benchmark_report.md](reports/benchmark_report.md),
[reports/reproducibility_report.json](reports/reproducibility_report.json), and
[reports/ablation_report.json](reports/ablation_report.json). Human evaluation remains
pending and is not replaced by an automated judge.

## Agent 5: publication package

The publication package is built from verified evidence only. It includes a
journal-neutral manuscript section set, LaTeX source, DOCX, bibliography,
23-table status manifest and eight implementation architecture figures.
Measured experimental figures and claims remain unavailable until models and
checkpoints exist.

Generate or refresh the package:

```powershell
python -m pip install -r requirements-publication.txt
python src/publication/build_publication.py
python -m pytest tests/test_publication.py -q
```

See [paper/](paper/) and [paper/documentation/evidence_manifest.md](paper/documentation/evidence_manifest.md).

