"""Generate a concise, publication-ready Section 3.5 Experimental Procedure flow diagram.

Outputs both an editable SVG and a 300 DPI PNG under thesis/ styled to match
the existing UTM dissertation figures (Times New Roman, #042433 strokes,
clean compact layout).
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


NAVY = "#042433"
SLATE_BORDER = "#4A6070"
ZONE_LIGHT = "#F7F9FB"
ZONE_PRIOR = "#F4F7FA"
BOX_BG = "#FFFFFF"
HEADER_BG = "#EBF0F5"
BYPASS_COLOR = "#3B5568"
TEXT_COLOR = "#111111"
MUTED_TEXT = "#334155"


def draw_rounded_box(
    ax,
    x,
    y,
    w,
    h,
    facecolor=BOX_BG,
    edgecolor=NAVY,
    linewidth=1.5,
    linestyle="-",
    rounding=1.0,
    zorder=2,
):
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0,rounding_size={rounding}",
        facecolor=facecolor,
        edgecolor=edgecolor,
        linewidth=linewidth,
        linestyle=linestyle,
        zorder=zorder,
    )
    ax.add_patch(patch)
    return patch


def draw_arrow(
    ax,
    p1,
    p2,
    color=NAVY,
    linewidth=1.5,
    linestyle="-",
    mutation_scale=12,
    zorder=4,
):
    arrow = FancyArrowPatch(
        p1,
        p2,
        arrowstyle="-|>",
        color=color,
        linewidth=linewidth,
        linestyle=linestyle,
        mutation_scale=mutation_scale,
        shrinkA=0,
        shrinkB=0,
        zorder=4,
    )
    ax.add_patch(arrow)
    return arrow


def draw_polyline_arrow(
    ax,
    points,
    color=NAVY,
    linewidth=1.5,
    linestyle="-",
    mutation_scale=12,
    zorder=4,
):
    if len(points) >= 2:
        ax.plot(
            [p[0] for p in points[:-1]],
            [p[1] for p in points[:-1]],
            color=color,
            linewidth=linewidth,
            linestyle=linestyle,
            solid_capstyle="butt",
            zorder=zorder,
        )
    draw_arrow(
        ax,
        points[-2],
        points[-1],
        color=color,
        linewidth=linewidth,
        linestyle=linestyle,
        mutation_scale=mutation_scale,
        zorder=zorder,
    )


def draw_card(ax, x, y, w, h, title, lines, title_h=3.4, fontsize=10.2, title_size=10.8):
    draw_rounded_box(
        ax, x, y, w, h, facecolor=BOX_BG, edgecolor=NAVY, linewidth=1.45, rounding=0.9, zorder=3
    )
    draw_rounded_box(
        ax,
        x + 0.14,
        y + h - title_h,
        w - 0.28,
        title_h - 0.14,
        facecolor=HEADER_BG,
        edgecolor="none",
        linewidth=0,
        rounding=0.75,
        zorder=3.2,
    )
    ax.plot(
        [x + 0.18, x + w - 0.18],
        [y + h - title_h, y + h - title_h],
        color=NAVY,
        linewidth=0.8,
        zorder=3.5,
    )
    ax.text(
        x + w / 2.0,
        y + h - title_h / 2.0,
        title,
        ha="center",
        va="center",
        fontsize=title_size,
        fontweight="bold",
        color=NAVY,
        zorder=4,
    )
    ax.text(
        x + w / 2.0,
        y + (h - title_h) / 2.0,
        "\n".join(lines),
        ha="center",
        va="center",
        fontsize=fontsize,
        color=TEXT_COLOR,
        linespacing=1.38,
        zorder=4,
    )


def draw_zone_label(ax, x, y, text, border_color=NAVY):
    ax.text(
        x,
        y,
        text,
        ha="center",
        va="center",
        fontsize=10.2,
        fontweight="bold",
        color=NAVY,
        bbox=dict(
            boxstyle="round,pad=0.25",
            facecolor="#FFFFFF",
            edgecolor=border_color,
            linewidth=0.9,
        ),
        zorder=5,
    )


def build_diagram(svg_path: Path, png_path: Path) -> None:
    plt.rcParams["font.family"] = "serif"
    plt.rcParams["font.serif"] = ["Times New Roman", "DejaVu Serif"]
    plt.rcParams["svg.fonttype"] = "none"

    fig, ax = plt.subplots(figsize=(10.4, 6.2), dpi=300)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 62)
    ax.axis("off")

    # =========================================================================
    # STAGE A: BENCHMARK PREPARATION
    # =========================================================================
    draw_rounded_box(
        ax,
        x=2.5,
        y=44.5,
        w=81.5,
        h=14.8,
        facecolor=ZONE_LIGHT,
        edgecolor=SLATE_BORDER,
        linewidth=1.2,
        linestyle="--",
        rounding=1.2,
        zorder=1,
    )
    draw_zone_label(ax, 43.25, 59.3, "Stage A: Benchmark Preparation (Pre-Prioritization)", SLATE_BORDER)

    draw_card(
        ax,
        x=4.8,
        y=46.3,
        w=36.0,
        h=10.6,
        title="1. Filter and Sample",
        lines=[
            "Westermo nightly N + M (final 365 days)",
            "45 sessions across 9 rigs (8,558 raw runs)",
        ],
    )
    draw_arrow(ax, (40.8, 51.6), (45.7, 51.6), color=NAVY)

    draw_card(
        ax,
        x=45.7,
        y=46.3,
        w=36.0,
        h=10.6,
        title="2. Clean and Order",
        lines=[
            "Final valid {0, 1} run per (tid, parameters)",
            "8,276 unique instances (40 with failures)",
        ],
    )

    # =========================================================================
    # STAGE B: PRIOR-ONLY PRIORITIZATION (ZERO TARGET LEAKAGE)
    # =========================================================================
    draw_rounded_box(
        ax,
        x=2.5,
        y=21.2,
        w=81.5,
        h=16.8,
        facecolor=ZONE_PRIOR,
        edgecolor=NAVY,
        linewidth=1.5,
        linestyle="-",
        rounding=1.2,
        zorder=1,
    )
    draw_zone_label(
        ax, 43.25, 38.0, "Stage B: Prior-Only Prioritization (Zero Target Leakage)", NAVY
    )

    # Connector Stage A -> Stage B (cleanly routed around the centered Stage B badge)
    draw_polyline_arrow(
        ax,
        [(63.7, 46.3), (63.7, 41.4), (16.4, 41.4), (16.4, 34.4)],
        color=NAVY,
    )
    ax.text(
        40.0,
        42.0,
        "Clean test suites and ostarted order",
        ha="center",
        va="bottom",
        fontsize=9.1,
        style="italic",
        color=MUTED_TEXT,
        zorder=5,
    )

    draw_card(
        ax,
        x=4.8,
        y=23.2,
        w=23.2,
        h=11.2,
        title="3. Prior Inputs & Setup",
        lines=[
            "3-level prior history fallback",
            "sys_profile & cfg_signature",
            "0.2x / 1.0x / 5.0x regimes",
        ],
        fontsize=9.8,
        title_size=10.4,
    )
    draw_arrow(ax, (28.0, 28.8), (31.6, 28.8), color=NAVY)

    draw_card(
        ax,
        x=31.6,
        y=23.2,
        w=23.2,
        h=11.2,
        title="4. Multi-Seed Execution",
        lines=[
            "6 prioritization algorithms",
            "135 suites (45 × 3 regimes)",
            "10 fixed seeds (42 to 51)",
        ],
        fontsize=9.8,
        title_size=10.4,
    )
    draw_arrow(ax, (54.8, 28.8), (58.4, 28.8), color=NAVY)

    draw_card(
        ax,
        x=58.4,
        y=23.2,
        w=23.3,
        h=11.2,
        title="5. Prior-Only Selection",
        lines=[
            "NSGA-II (1,350 Pareto fronts):",
            "endpoints, knee, ideal (0, 1)",
            "4 baselines: single order",
        ],
        fontsize=9.8,
        title_size=10.4,
    )

    # =========================================================================
    # STAGE C: POST-SELECTION REALIZED EVALUATION
    # =========================================================================
    draw_rounded_box(
        ax,
        x=2.5,
        y=1.8,
        w=81.5,
        h=13.8,
        facecolor=ZONE_LIGHT,
        edgecolor=SLATE_BORDER,
        linewidth=1.2,
        linestyle="--",
        rounding=1.2,
        zorder=1,
    )
    draw_zone_label(ax, 43.25, 15.6, "Stage C: Post-Selection Realized Evaluation", SLATE_BORDER)

    # Connector Stage B -> Stage C (exits Box 5 bottom, clear of centered Stage C badge)
    draw_arrow(ax, (70.0, 23.2), (70.0, 13.0), color=NAVY)
    ax.text(
        68.6,
        18.6,
        "Selected schedules (locked)",
        ha="right",
        va="center",
        fontsize=9.1,
        style="italic",
        color=MUTED_TEXT,
        zorder=5,
    )

    draw_card(
        ax,
        x=4.8,
        y=3.4,
        w=76.9,
        h=9.6,
        title="6. Realized Target Scoring (Feeds Section 3.6 Metrics and Statistical Tests)",
        lines=[
            "Score locked schedules using actual target durations (oduration) and failures (result=1)",
            "Makespan (45 sessions, 135 suites)   |   APFDc and Recall@25%/50%/75% (40 sessions, 120 suites)",
        ],
        title_h=3.2,
        fontsize=10.0,
        title_size=10.6,
    )

    # =========================================================================
    # RIGHT CORRIDOR: HELD-OUT TARGET BYPASS (ZERO LEAKAGE BARRIER)
    # =========================================================================
    draw_polyline_arrow(
        ax,
        [(81.7, 51.6), (90.0, 51.6), (90.0, 8.2), (81.7, 8.2)],
        color=BYPASS_COLOR,
        linewidth=1.6,
        linestyle="--",
        mutation_scale=13,
    )
    ax.text(
        94.4,
        29.9,
        "Held-out target truth (oduration, result=1)\nBypasses Stage B to prevent leakage",
        ha="center",
        va="center",
        rotation=270,
        fontsize=9.6,
        style="italic",
        fontweight="bold",
        color=BYPASS_COLOR,
        linespacing=1.35,
        zorder=5,
    )

    plt.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    fig.savefig(svg_path, format="svg", bbox_inches="tight", pad_inches=0.08)
    fig.savefig(png_path, format="png", dpi=300, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    out_svg = root / "thesis" / "experimental_design_and_procedure_flow.svg"
    out_png = root / "thesis" / "experimental_design_and_procedure_flow.png"
    build_diagram(out_svg, out_png)
    print(f"Saved SVG: {out_svg}")
    print(f"Saved PNG: {out_png}")
