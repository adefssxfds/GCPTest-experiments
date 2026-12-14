# GCPTest 实验数据与复现材料

本仓库整理了论文实验的核心统计数据、原始 Excel 记录、复现脚本、论文图件以及完整原始实验产物。配套应用源码另存于 [GCPTest-code](https://github.com/adefssxfds/GCPTest-code) 仓库。

## 1. 核心数据

- [规范化任务指标](data/task_metrics.csv)：五种方法 × 100 个任务，记录行覆盖率、实现分支反馈和综合覆盖率。
- [原始 Excel](workbooks/)：五种方法的逐题覆盖率工作簿（`GCPTest.xlsx`、`Qwen3.7.xlsx`、`DeepSeek-V4.xlsx`、`ChatGPT.xlsx`、`CODAMOSA.xlsx`）及汇总表（`summary.xlsx`）。
- [统计比较](data/statistical_comparisons.csv)：归档的 Wilcoxon 符号秩检验、Holm 校正及配对秩双列相关效应量。
- [任务规模](data/task_scale_summary.csv)：归档的 100 个任务静态代码规模摘要。
- [pytest 汇总](data/gcptest_pytest_summary.csv)：GCPTest 100 个任务的用例通过/失败统计。
- [来源与说明](provenance/data_provenance.md)、[基线 Prompt](prompts/baseline_prompt.txt)。

## 2. 复现与图件

使用 Python 3.10+，在本仓库根目录安装依赖并运行：

```bash
python -m pip install -r requirements.txt
python scripts/rebuild_tables.py
python scripts/audit_statistics.py
python scripts/generate_figures.py
```

- `rebuild_tables.py`：从 `workbooks/` 与 `raw_artifacts/GCPTest/` 重新生成 `data/task_metrics.csv` 与 `data/gcptest_pytest_summary.csv`。
- `audit_statistics.py`：从 `data/task_metrics.csv` 重新核算 Wilcoxon 检验与 Holm 校正结果并输出到终端。
- `generate_figures.py`：基于 `workbooks/summary.xlsx` 在 `generated_figures/` 下重新绘图。

论文图件（英文版与中文版）保存在 [figures/](figures/)，各脚本详情见 [脚本说明](scripts/README.md)。

## 3. 完整原始材料（按需查阅）

[raw_artifacts/](raw_artifacts/) 按 `GCPTest`、`Qwen3.7`、`DeepSeek-V4`、`Chat GPT5.5`、`codamosa方法` 分组，保留待测源码、生成测试、测试结果文本和覆盖率 HTML 报告。各方法的原始记录格式与完备程度略有差异。

> 注意：不要直接在仓库根目录运行 `pytest`。`raw_artifacts/` 中包含各方法的待测程序以及执行失败的生成用例，需按方法及具体任务单独运行。

## 4. 校验清单

`manifest.csv` 记录本仓库中各文件的字节大小与 SHA-256 校验值。运行复现脚本产生新文件或改动后，`manifest.csv` 对应发布时快照。

## 5. 数据来源说明

100 个待测任务来源于 LeetCode 经典算法题，本目录包含实验使用的待测 Python 实现、需求描述及各方法生成的测试产物；详细实验口径见 [data_provenance.md](provenance/data_provenance.md)。
