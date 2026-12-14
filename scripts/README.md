# Scripts Guide

- `rebuild_tables.py`: Regenerates `data/task_metrics.csv` and `data/gcptest_pytest_summary.csv` from the five method workbooks in `workbooks/` and the `pytest` output logs in `raw_artifacts/GCPTest/`.
- `audit_statistics.py`: Recomputes two-sided paired Wilcoxon signed-rank statistics, Holm-adjusted p-values, and Pratt zero-handling sensitivity checks from `data/task_metrics.csv`, printing results to stdout.
- `generate_figures.py`: Reads `workbooks/summary.xlsx` and renders the coverage bar chart and workflow diagram to `generated_figures/` (without modifying `figures/`). Note that `generate_figures.py` renders Chinese labels and requires a CJK-capable font (e.g., Microsoft YaHei) on the host system.
- `audit_panel_alignment.py`: Layout and panel-alignment verification helper imported by `generate_figures.py`.

`data/statistical_comparisons.csv` and `data/task_scale_summary.csv` are archived summary tables; run `audit_statistics.py` to independently verify the statistical tests.
