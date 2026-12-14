# GCPTest Experimental Data & Reproduction Materials

This repository provides the benchmark metrics, raw Excel workbooks, statistical verification scripts, paper figures, and raw per-task test artifacts for the **GCPTest** evaluation across 100 Python algorithmic tasks and 5 methods.

The companion application source code and CODAMOSA baseline snapshot are hosted in [GCPTest-code](https://github.com/adefssxfds/GCPTest-code).

---

## Benchmark Summary (100 Tasks)

Mean coverage percentages across all 100 tasks (matching `data/task_metrics.csv` and `workbooks/summary.xlsx`):

| Method | Line Coverage (%) | Branch Feedback (%) | Combined Coverage (%) |
|---|---:|---:|---:|
| **GCPTest** | 98.22 | **96.38** | **97.46** |
| Qwen3.7 | **98.43** | 91.23 | 97.01 |
| DeepSeek-V4 | 97.70 | 93.40 | 96.97 |
| ChatGPT | 97.57 | 91.40 | 95.83 |
| CODAMOSA | 78.84 | 62.50 | 75.06 |

---

## 1. Core Data & Documentation

- [data/task_metrics.csv](data/task_metrics.csv): Normalized task-level metrics (5 methods × 100 tasks = 500 rows) reporting `line_coverage`, `implementation_branch_feedback`, and `combined_coverage`.
- [workbooks/](workbooks/): Per-method Excel workbooks (`GCPTest.xlsx`, `Qwen3.7.xlsx`, `DeepSeek-V4.xlsx`, `ChatGPT.xlsx`, `CODAMOSA.xlsx`) and the aggregate summary (`summary.xlsx`).
- [data/statistical_comparisons.csv](data/statistical_comparisons.csv): Archived paired Wilcoxon signed-rank tests, Holm-adjusted p-values, and matched-pairs rank-biserial correlations comparing GCPTest against each baseline.
- [data/task_scale_summary.csv](data/task_scale_summary.csv): Static code-scale summary across the 100 benchmark tasks (SLOC, executable statements, functions, and branch opportunities).
- [data/gcptest_pytest_summary.csv](data/gcptest_pytest_summary.csv): Per-task `pytest` execution breakdown for GCPTest (842 collected, 768 passed, 74 failed, 0 errors, 0 skipped).
- [provenance/data_provenance.md](provenance/data_provenance.md): Experiment protocol, data provenance, and scope notes.
- [prompts/baseline_prompt.txt](prompts/baseline_prompt.txt): Shared baseline prompt used for standalone LLM baselines.

---

## 2. Reproducing Tables, Statistics, and Figures

Using Python 3.10+, install the analysis dependencies and run the scripts from the repository root:

```bash
python -m pip install -r requirements.txt
python scripts/rebuild_tables.py
python scripts/audit_statistics.py
python scripts/generate_figures.py
```

- `scripts/rebuild_tables.py`: Rebuilds `data/task_metrics.csv` and `data/gcptest_pytest_summary.csv` directly from `workbooks/` and `raw_artifacts/GCPTest/`.
- `scripts/audit_statistics.py`: Recomputes the paired Wilcoxon signed-rank tests, Holm-Bonferroni corrections, and Pratt zero-handling sensitivity analysis from `data/task_metrics.csv`.
- `scripts/generate_figures.py`: Generates coverage comparison and workflow figures into `generated_figures/` from `workbooks/summary.xlsx` without overwriting archived files in `figures/`.

Archived publication figures (English and Chinese versions) are stored in [figures/](figures/). See [scripts/README.md](scripts/README.md) for script details.

---

## 3. Raw Experimental Artifacts

[raw_artifacts/](raw_artifacts/) contains the per-method raw directories (`GCPTest`, `Qwen3.7`, `DeepSeek-V4`, `Chat GPT5.5`, `codamosa方法`), preserving target Python implementations, task requirement texts, generated test files, test execution outputs, and HTML coverage reports (`htmlcov/`). Original folder names are retained to preserve traceability to the experimental runs; artifact formats vary slightly across methods.

> **Note:** Do **not** run `pytest` directly at the repository root. `raw_artifacts/` contains multiple benchmark implementations and intentionally preserved failing generated tests; run individual tasks within their corresponding method folder instead.

---

## 4. Integrity Manifest

`manifest.csv` records the byte size and SHA-256 checksum of every tracked file in this release snapshot.

---

## 5. Task Provenance

The 100 benchmark problems originate from classic LeetCode algorithmic tasks. This repository includes the Python implementations, requirement descriptions, and generated test artifacts used in the study; see [provenance/data_provenance.md](provenance/data_provenance.md) for full methodological details.
