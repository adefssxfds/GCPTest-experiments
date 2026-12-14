from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import openpyxl
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


ROOT = Path(__file__).resolve().parents[1]
FIG_DIR = ROOT / "generated_figures"
DATA_DIR = ROOT / "workbooks"
from audit_panel_alignment import require_matplotlib_panel_alignment


mpl.rcParams.update(
    {
        "font.family": "sans-serif",
        "font.sans-serif": ["Microsoft YaHei", "Arial", "DejaVu Sans", "sans-serif"],
        "font.size": 7,
        "axes.labelsize": 7,
        "xtick.labelsize": 6.5,
        "ytick.labelsize": 6.5,
        "legend.fontsize": 6.5,
        "axes.linewidth": 0.7,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "svg.fonttype": "none",
        "pdf.fonttype": 42,
        "savefig.facecolor": "white",
    }
)


def save_figure(fig: plt.Figure, stem: str, *, tight: bool = True) -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    base = FIG_DIR / stem
    fig.canvas.draw()
    require_matplotlib_panel_alignment(
        fig,
        json_out=str(base.with_suffix(".alignment-layout.json")),
        overlay_svg=str(base.with_suffix(".alignment-overlay.svg")),
        tolerance_pt=1.5,
        gutter_tolerance_pt=1.5,
        strict=True,
    )
    save_args = {"bbox_inches": "tight", "pad_inches": 0.02} if tight else {}
    fig.savefig(base.with_suffix(".svg"), **save_args)
    svg_path = base.with_suffix(".svg")
    svg_path.write_text(
        re.sub(r"<!DOCTYPE svg[^>]*>\s*", "", svg_path.read_text(encoding="utf-8"), flags=re.S),
        encoding="utf-8",
    )
    fig.savefig(base.with_suffix(".pdf"), **save_args)
    fig.savefig(base.with_suffix(".png"), dpi=600, **save_args)
    fig.savefig(base.with_suffix(".tiff"), dpi=600, pil_kwargs={"compression": "tiff_lzw"}, **save_args)
    plt.close(fig)


def read_summary() -> tuple[list[str], np.ndarray]:
    workbook = openpyxl.load_workbook(DATA_DIR / "summary.xlsx", read_only=True, data_only=True)
    sheet = workbook.active
    rows = list(sheet.iter_rows(min_row=2, max_col=4, values_only=True))
    workbook.close()
    methods = [str(row[0]) for row in rows]
    values = np.asarray([[float(v) * 100 for v in row[1:4]] for row in rows])
    assert values.shape == (5, 3) and np.isfinite(values).all()
    assert ((0 <= values) & (values <= 100)).all()
    return methods, values


def build_coverage_comparison() -> dict[str, object]:
    methods, values = read_summary()
    metrics = ["行覆盖率", "分支覆盖率", "综合覆盖率"]
    x = np.arange(len(methods))
    width = 0.22
    colors = ["#4C78A8", "#72A0C1", "#F28E2B"]

    fig, ax = plt.subplots(figsize=(183 / 25.4, 92 / 25.4), constrained_layout=True)
    for j, metric in enumerate(metrics):
        bars = ax.bar(
            x + (j - 1) * width,
            values[:, j] - 60,
            bottom=60,
            width=width,
            color=colors[j],
            edgecolor="none",
            linewidth=0,
            label=metric,
            zorder=3,
        )
        for i, bar in enumerate(bars):
            value = values[i, j]
            label_y = value - 2.0 if 90 < value < 92 else value - 0.8
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                label_y,
                f"{value:.2f}",
                ha="center",
                va="top",
                fontsize=5.8,
                color="white",
                fontweight="bold",
            )

    display_names = ["GCPTest", "Qwen3.7", "DeepSeek-V4", "ChatGPT", "CODAMOSA"]
    ax.set_ylabel("指标值（%）")
    ax.set_xticks(x, display_names)
    ax.set_ylim(60, 102)
    ax.set_yticks(np.arange(60, 101, 10))
    ax.grid(axis="y", color="#D9DEE7", linewidth=0.6, zorder=0)
    ax.tick_params(axis="x", length=0, pad=4)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.10), ncol=3, frameon=False)
    # 明示纵轴截断，避免高覆盖区间的局部放大被误读。
    kwargs = dict(transform=ax.transAxes, color="#334155", clip_on=False, linewidth=0.8)
    ax.plot((-0.008, 0.008), (-0.012, 0.012), **kwargs)
    ax.plot((-0.008, 0.008), (0.012, 0.036), **kwargs)
    save_figure(fig, "figure_2_coverage_comparison")
    return {"methods": methods, "metrics": metrics, "values_percent": values.tolist()}


def add_box(ax, xy, wh, title, subtitle="", fill="#EEF2F6", edge="#64748B", lw=0.8):
    x, y = xy
    w, h = wh
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.01,rounding_size=0.018",
        facecolor=fill,
        edgecolor=edge,
        linewidth=lw,
        zorder=2,
    )
    ax.add_patch(patch)
    ax.text(x + w / 2, y + h * 0.61, title, ha="center", va="center", fontsize=7, zorder=3)
    if subtitle:
        ax.text(x + w / 2, y + h * 0.32, subtitle, ha="center", va="center", fontsize=6.8, color="#334155", zorder=3)
    return patch


def arrow(ax, start, end, *, dashed=False, rad=0.0, color="#475569", lw=1.0):
    style = "arc3" if rad == 0 else f"arc3,rad={rad}"
    patch = FancyArrowPatch(
        start,
        end,
        arrowstyle="-|>",
        mutation_scale=7,
        linewidth=lw,
        color=color,
        linestyle=(0, (3, 2)) if dashed else "solid",
        connectionstyle=style,
        shrinkA=3,
        shrinkB=3,
        zorder=1,
    )
    ax.add_patch(patch)
    return patch


def build_workflow_schematic() -> None:
    fig, ax = plt.subplots(figsize=(183 / 25.4, 118 / 25.4))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    # External inputs and one-time analysis.
    add_box(ax, (0.02, 0.78), (0.15, 0.13), "输入", "Python 代码与需求", fill="#FFFFFF")
    add_box(ax, (0.22, 0.78), (0.18, 0.13), "代码分析智能体", "抽象语法树与边界条件", fill="#E8F1F8")
    arrow(ax, (0.17, 0.845), (0.22, 0.845), lw=1.2)

    # Iterative loop container.
    loop = FancyBboxPatch(
        (0.18, 0.17),
        0.79,
        0.52,
        boxstyle="round,pad=0.018,rounding_size=0.022",
        facecolor="#FBFCFE",
        edgecolor="#94A3B8",
        linewidth=0.9,
        linestyle=(0, (4, 2)),
        zorder=0,
    )
    ax.add_patch(loop)
    ax.text(0.205, 0.655, "迭代闭环（最多 3 轮）", fontsize=7, fontweight="bold", ha="left")

    add_box(ax, (0.23, 0.48), (0.17, 0.12), "行动者—评论家策略", "8 维状态 → 4 类动作之一", fill="#FDE7CF", edge="#D97706", lw=1.1)
    add_box(ax, (0.48, 0.48), (0.18, 0.12), "测试生成智能体", "生成或修复 pytest 用例", fill="#E8F1F8")
    add_box(ax, (0.74, 0.48), (0.18, 0.12), "测试执行智能体", "pytest 与 coverage.py", fill="#E8F1F8")
    add_box(ax, (0.74, 0.25), (0.18, 0.12), "覆盖率分析智能体", "未覆盖行与分支", fill="#E8F1F8")
    add_box(ax, (0.43, 0.25), (0.23, 0.12), "奖励计算与策略更新", "覆盖增益、通过率与 TD 更新", fill="#FDE7CF", edge="#D97706", lw=1.1)
    add_box(ax, (0.72, 0.06), (0.22, 0.10), "停止判定", "达到目标、早停或轮次上限", fill="#EEF2F6")

    arrow(ax, (0.40, 0.54), (0.48, 0.54), lw=1.2)
    arrow(ax, (0.66, 0.54), (0.74, 0.54), lw=1.2)
    arrow(ax, (0.83, 0.48), (0.83, 0.37), lw=1.2)
    arrow(ax, (0.74, 0.31), (0.66, 0.31), lw=1.2)
    arrow(ax, (0.43, 0.31), (0.315, 0.48), dashed=True, rad=-0.22, color="#D97706", lw=1.1)
    arrow(ax, (0.83, 0.25), (0.83, 0.16), lw=1.0)

    # Analysis context enters the generator; terminal output exits the loop.
    ax.plot([0.40, 0.565], [0.845, 0.845], color="#64748B", linewidth=0.9, linestyle=(0, (3, 2)), zorder=1)
    arrow(ax, (0.565, 0.845), (0.565, 0.60), dashed=True, color="#64748B", lw=0.9)
    add_box(ax, (0.42, 0.02), (0.25, 0.10), "输出", "可执行测试与覆盖率报告", fill="#FFFFFF")
    arrow(ax, (0.72, 0.11), (0.67, 0.07), lw=1.1)

    fig.subplots_adjust(left=0.01, right=0.99, top=0.98, bottom=0.01)
    save_figure(fig, "figure_1_gcptest_workflow", tight=False)


def main() -> None:
    summary = build_coverage_comparison()
    build_workflow_schematic()
    with (FIG_DIR / "figure_data_summary.json").open("w", encoding="utf-8") as handle:
        json.dump(summary, handle, ensure_ascii=False, indent=2)
    print(json.dumps({"figure_dir": str(FIG_DIR), "summary": summary}, ensure_ascii=False))


if __name__ == "__main__":
    main()
