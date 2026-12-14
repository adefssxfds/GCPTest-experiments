"""Regenerate task metrics and pytest summary from the included raw materials."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / 'raw_artifacts'
EXCEL_DIR = ROOT / 'workbooks'
SUPP_DIR = ROOT
WORKBOOKS = {
    'GCPTest': EXCEL_DIR / 'GCPTest.xlsx',
    'Qwen3.7': EXCEL_DIR / 'Qwen3.7.xlsx',
    'DeepSeek-V4': EXCEL_DIR / 'DeepSeek-V4.xlsx',
    'ChatGPT': EXCEL_DIR / 'ChatGPT.xlsx',
    'CODAMOSA': EXCEL_DIR / 'CODAMOSA.xlsx',
}
DIFFICULTY = {'E': 'Easy', 'M': 'Medium', 'H': 'Hard'}


def normalize_task(value: object) -> str:
    name = str(value).strip().replace("\\", "/").split("/")[-1]
    if name.lower().endswith(".py"):
        name = name[:-3]
    return "_".join(name.lower().split())

def build_task_metrics() -> pd.DataFrame:
    frames = []
    for method, path in WORKBOOKS.items():
        frame = pd.read_excel(path)
        frame = frame.loc[frame["待测代码"].notna(), ["待测代码", "难度", "行覆盖率", "分支覆盖率", "总覆盖率"]].copy()
        frame["task"] = frame["待测代码"].map(normalize_task)
        frame["difficulty"] = frame["难度"].astype(str).str.strip().map(DIFFICULTY)
        frame["method"] = method
        frame = frame.rename(
            columns={
                "行覆盖率": "line_coverage",
                "分支覆盖率": "implementation_branch_feedback",
                "总覆盖率": "combined_coverage",
            }
        )
        for column in ("line_coverage", "implementation_branch_feedback", "combined_coverage"):
            frame[column] = pd.to_numeric(frame[column], errors="raise")
        if len(frame) != 100 or frame["task"].nunique() != 100:
            raise ValueError(f"{method} 记录数量或任务名不满足 100 个唯一任务")
        if frame["difficulty"].isna().any():
            raise ValueError(f"{method} 存在无法识别的难度标签")
        frames.append(
            frame[
                [
                    "method",
                    "task",
                    "difficulty",
                    "line_coverage",
                    "implementation_branch_feedback",
                    "combined_coverage",
                ]
            ]
        )
    result = pd.concat(frames, ignore_index=True)
    result = result.sort_values(["method", "difficulty", "task"], kind="stable")
    result.to_csv(SUPP_DIR / "data" / "task_metrics.csv", index=False, encoding="utf-8-sig", float_format="%.4f")
    return result

def build_pytest_summary() -> pd.DataFrame:
    rows = []
    for difficulty in ("easy", "medium", "hard"):
        folder = DATA_DIR / "GCPTest" / difficulty
        for path in sorted(folder.glob("*结果.txt")):
            text = path.read_text(encoding="utf-8", errors="replace")
            passed = sum(" PASSED" in line for line in text.splitlines())
            failed = sum(" FAILED" in line for line in text.splitlines())
            errors = sum(" ERROR" in line and "ERRORS" not in line for line in text.splitlines())
            skipped = sum(" SKIPPED" in line for line in text.splitlines())
            total = passed + failed + errors + skipped
            rows.append(
                {
                    "task": path.name.removesuffix("结果.txt"),
                    "difficulty": difficulty.capitalize(),
                    "collected": total,
                    "passed": passed,
                    "failed": failed,
                    "errors": errors,
                    "skipped": skipped,
                    "all_passed": int(total > 0 and failed == 0 and errors == 0),
                }
            )
    result = pd.DataFrame(rows).sort_values(["difficulty", "task"], kind="stable")
    if len(result) != 100:
        raise ValueError(f"GCPTest pytest 日志应为 100 份，实际为 {len(result)}")
    if result[["collected", "passed", "failed", "errors", "skipped"]].sum().to_dict() != {
        "collected": 842,
        "passed": 768,
        "failed": 74,
        "errors": 0,
        "skipped": 0,
    }:
        raise ValueError("pytest 汇总与论文核验值不一致")
    result.to_csv(SUPP_DIR / "data" / "gcptest_pytest_summary.csv", index=False, encoding="utf-8-sig")
    return result

if __name__ == '__main__':
    (ROOT / 'data').mkdir(exist_ok=True)
    build_task_metrics()
    build_pytest_summary()
    print('Regenerated data/task_metrics.csv and data/gcptest_pytest_summary.csv')
