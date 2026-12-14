import csv
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.stats import wilcoxon


DATA = Path(__file__).resolve().parents[1] / "data" / "task_metrics.csv"
METRICS = ["line_coverage", "implementation_branch_feedback", "combined_coverage"]
BASELINES = ["ChatGPT", "CODAMOSA", "DeepSeek-V4", "Qwen3.7"]


def holm(raw):
    order = sorted(range(len(raw)), key=lambda i: raw[i])
    adjusted = [0.0] * len(raw)
    running = 0.0
    m = len(raw)
    for rank, original_index in enumerate(order):
        candidate = min(1.0, (m - rank) * raw[original_index])
        running = max(running, candidate)
        adjusted[original_index] = running
    return adjusted


def main():
    values = defaultdict(dict)
    with DATA.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            values[row["method"]][row["task"]] = {
                metric: float(row[metric]) * 100 for metric in METRICS
            }

    rows = []
    for baseline in BASELINES:
        common = sorted(set(values["GCPTest"]) & set(values[baseline]))
        for metric in METRICS:
            diffs = np.round(
                np.array(
                    [values["GCPTest"][task][metric] - values[baseline][task][metric] for task in common],
                    dtype=float,
                ),
                6,
            )
            nonzero = diffs[diffs != 0]
            variants = {}
            for correction in (False, True):
                result = wilcoxon(
                    diffs,
                    zero_method="wilcox",
                    correction=correction,
                    alternative="two-sided",
                    method="approx",
                )
                variants[f"approx_correction_{correction}"] = (float(result.statistic), float(result.pvalue))
            auto = wilcoxon(diffs, zero_method="wilcox", alternative="two-sided", method="auto")
            ranks = np.argsort(np.argsort(np.abs(nonzero))) + 1
            rows.append(
                {
                    "baseline": baseline,
                    "metric": metric,
                    "n": len(diffs),
                    "n_eff": len(nonzero),
                    "mean": diffs.mean(),
                    "median": np.median(diffs),
                    "wins": int((diffs > 0).sum()),
                    "losses": int((diffs < 0).sum()),
                    "ties": int((diffs == 0).sum()),
                    "auto_w": float(auto.statistic),
                    "auto_p": float(auto.pvalue),
                    **variants,
                }
            )
    for key in ("approx_correction_False", "approx_correction_True", "auto_p"):
        raw = [r[key][1] if isinstance(r[key], tuple) else r[key] for r in rows]
        adjusted = holm(raw)
        print(f"\n### {key}")
        for row, p_adj in zip(rows, adjusted):
            pair = row[key]
            if isinstance(pair, tuple):
                w, p_raw = pair
            else:
                w, p_raw = row["auto_w"], pair
            print(
                row["baseline"], row["metric"],
                f"mean={row['mean']:.4f}", f"median={row['median']:.4f}",
                f"w/l/t={row['wins']}/{row['losses']}/{row['ties']}",
                f"n_eff={row['n_eff']}", f"W={w:.4f}",
                f"p_raw={p_raw:.10g}", f"p_holm={p_adj:.10g}",
            )

    print("\n### Pratt sensitivity, no continuity correction")
    raw = []
    pratt_rows = []
    for baseline in BASELINES:
        common = sorted(set(values["GCPTest"]) & set(values[baseline]))
        for metric in METRICS:
            diffs = np.round(
                np.array(
                    [values["GCPTest"][task][metric] - values[baseline][task][metric] for task in common],
                    dtype=float,
                ),
                6,
            )
            result = wilcoxon(
                diffs,
                zero_method="pratt",
                correction=False,
                alternative="two-sided",
                method="approx",
            )
            raw.append(float(result.pvalue))
            pratt_rows.append((baseline, metric, float(result.statistic), float(result.pvalue)))
    for row, p_adj in zip(pratt_rows, holm(raw)):
        print(row[0], row[1], f"W={row[2]:.4f}", f"p_raw={row[3]:.10g}", f"p_holm={p_adj:.10g}")


if __name__ == "__main__":
    main()
