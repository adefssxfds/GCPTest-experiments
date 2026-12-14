# 脚本说明

- `rebuild_tables.py`：从 `workbooks/` 中的五份原始 Excel 和 `raw_artifacts/GCPTest/` 的测试结果文本重新生成 `data/task_metrics.csv` 与 `data/gcptest_pytest_summary.csv`。
- `audit_statistics.py`：从 `data/task_metrics.csv` 重新核算 Wilcoxon 符号秩检验、Holm 校正以及 Pratt 零值敏感性分析，向终端输出结果。
- `generate_figures.py`：从 `workbooks/summary.xlsx` 重新绘制论文覆盖率对比图与流程示意图，输出到 `generated_figures/`（不覆盖 `figures/` 中的归档图件）；中文字体显示取决于本机环境。
- `audit_panel_alignment.py`：绘图脚本调用的版面与对齐检查辅助模块。

`data/statistical_comparisons.csv` 与 `data/task_scale_summary.csv` 为归档统计表；统计检验复算请运行 `audit_statistics.py`。
