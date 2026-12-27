"""Generate publication-ready Matplotlib figures for Section 4.2.5.

Outputs both editable SVG and 300 DPI PNG files under thesis/ styled to match
the UTM dissertation figures (Times New Roman, #042433 primary theme, clean
academic layout):
1. thesis/ch4_pareto_selection_example.{svg,png}
   Real Westermo Pareto front (system64, jid2832, high 5.0x, seed 47, N=183)
   illustrating the four prior-only selection rules defined in Section 3.5.
2. thesis/ch4_westermo_tradeoff_summary.{svg,png}
   Three-panel trade-off map (0.2x, 1.0x, 5.0x) comparing mean normalized
   makespan (n=450) against mean realized APFDc (n=400) across all six
   approaches and the four cost-aware-nsga2 selection policies.
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
RAW_CSV = ROOT / "results" / "westermo_exp04_prior_only" / "exp01_raw_results.csv"
EXP05_SEL_CSV = ROOT / "results" / "exp05_pareto_knee" / "exp05_candidate_selections.csv"
EXP05_SUM_CSV = ROOT / "results" / "exp05_pareto_knee" / "exp05_summary.csv"
OUT_DIR = ROOT / "thesis"

NAVY = "#042433"
BLUE = "#1F6F9F"
TEAL = "#1B8A6B"
AMBER = "#D97706"
RED = "#C0392B"
PURPLE = "#6C5CE7"
GRAY = "#5C6B73"
LIGHT_GRID = "#E2E8F0"


def apply_thesis_rcparams() -> None:
    plt.rcParams.update(
        {
            "font.family": "serif",
            "font.serif": ["Times New Roman", "DejaVu Serif"],
            "mathtext.fontset": "stix",
            "axes.edgecolor": NAVY,
            "axes.linewidth": 0.9,
            "xtick.color": "#111111",
            "ytick.color": "#111111",
            "text.color": "#111111",
            "svg.fonttype": "none",
        }
    )


def generate_pareto_selection_figure(raw: pd.DataFrame, sel: pd.DataFrame) -> None:
    """Plot a real Westermo Pareto front showing the 4 prior-only selection rules."""
    suite = "westermo-system64-jid2832-high"
    seed = 47

    ca = raw[(raw["algorithm"] == "cost-aware-nsga2") & (raw["suite"] == suite) & (raw["seed"] == seed)].copy()
    ca = ca.sort_values("predicted_normalized_makespan").reset_index(drop=True)
    row_sel = sel[(sel["suite"] == suite) & (sel["seed"] == seed)].iloc[0]

    x_raw = ca["predicted_normalized_makespan"].to_numpy(dtype=float)
    y_raw = ca["predicted_apfdc"].to_numpy(dtype=float)
    x_min, x_max = x_raw.min(), x_raw.max()
    y_min, y_max = y_raw.min(), y_raw.max()

    x_norm = (x_raw - x_min) / (x_max - x_min)
    y_norm = (y_raw - y_min) / (y_max - y_min)
    ca["x_norm"] = x_norm
    ca["y_norm"] = y_norm

    by_cand = ca.set_index("candidate")
    p_min = by_cand.loc[int(row_sel["minimum_predicted_makespan_candidate"])]
    p_max = by_cand.loc[int(row_sel["maximum_predicted_apfdc_candidate"])]
    p_knee = by_cand.loc[int(row_sel["knee_candidate"])]
    p_ideal = by_cand.loc[int(row_sel["nearest_ideal_candidate"])]

    fig, ax = plt.subplots(figsize=(7.2, 6.1), dpi=300)
    ax.set_aspect("equal", adjustable="box")

    # Grid and reference lines
    ax.grid(True, linestyle=":", linewidth=0.7, color="#CBD5E1", zorder=0)

    # Chord joining the two normalized extremes (0, 0) -> (1, 1)
    ax.plot([0.0, 1.0], [0.0, 1.0], linestyle="--", linewidth=1.2, color=GRAY, zorder=1, label="Extreme-to-extreme chord")

    # Perpendicular projection of geometric-knee onto line y = x
    kx, ky = float(p_knee["x_norm"]), float(p_knee["y_norm"])
    proj = 0.5 * (kx + ky)
    ax.plot([kx, proj], [ky, proj], linestyle="-.", linewidth=1.35, color=TEAL, zorder=2)

    # Small right-angle marker at (proj, proj)
    sq = 0.032
    u = np.array([1.0, 1.0]) / np.sqrt(2.0)
    v = np.array([-1.0, 1.0]) / np.sqrt(2.0)
    c0 = np.array([proj, proj])
    c1 = c0 + sq * u
    c2 = c0 + sq * u + sq * v
    c3 = c0 + sq * v
    ax.plot([c1[0], c2[0], c3[0]], [c1[1], c2[1], c3[1]], color=TEAL, linewidth=1.0, zorder=2)

    # Shortest distance line from nearest-ideal to Ideal Point (0, 1)
    ix, iy = float(p_ideal["x_norm"]), float(p_ideal["y_norm"])
    ax.plot([0.0, ix], [1.0, iy], linestyle=":", linewidth=1.6, color=AMBER, zorder=2)

    # Pareto front curve and regular points
    ax.plot(x_norm, y_norm, color=NAVY, linewidth=1.8, zorder=3, label="Evolved Pareto front (12 schedules)")
    ax.scatter(x_norm, y_norm, s=36, facecolor="#FFFFFF", edgecolor=NAVY, linewidth=1.3, zorder=4)

    # Ideal point (0, 1)
    ax.scatter([0.0], [1.0], s=145, marker="*", facecolor="#F59E0B", edgecolor=NAVY, linewidth=0.9, zorder=6)

    # Highlight the 4 selection rules
    ax.scatter([p_min["x_norm"]], [p_min["y_norm"]], s=85, marker="o", facecolor=BLUE, edgecolor=NAVY, linewidth=1.1, zorder=6)
    ax.scatter([kx], [ky], s=95, marker="D", facecolor=TEAL, edgecolor=NAVY, linewidth=1.1, zorder=6)
    ax.scatter([ix], [iy], s=110, marker="s", facecolor=AMBER, edgecolor=NAVY, linewidth=1.1, zorder=6)
    ax.scatter([p_max["x_norm"]], [p_max["y_norm"]], s=95, marker="^", facecolor=RED, edgecolor=NAVY, linewidth=1.1, zorder=6)

    # Callout annotations (placed cleanly with zero overlap)
    bbox_kw = dict(boxstyle="round,pad=0.28", facecolor="#FFFFFF", edgecolor="#CBD5E1", linewidth=0.8, alpha=0.96)

    ax.annotate(
        "Ideal point (0, 1)\n(fastest + highest APFDc)",
        xy=(0.0, 1.0),
        xytext=(0.11, 1.055),
        fontsize=8.3,
        ha="left",
        va="center",
        bbox=bbox_kw,
        arrowprops=dict(arrowstyle="-|>", color="#92400E", lw=1.0, shrinkA=2, shrinkB=6),
        zorder=7,
    )

    ax.annotate(
        f"minimum-predicted-makespan\n(makespan = {p_min['predicted_normalized_makespan']:.3f}, APFDc = {p_min['predicted_apfdc']:.3f})",
        xy=(0.0, 0.0),
        xytext=(0.24, 0.03),
        fontsize=8.3,
        ha="left",
        va="bottom",
        color=NAVY,
        bbox=dict(boxstyle="round,pad=0.26", facecolor="#F0F7FC", edgecolor=BLUE, linewidth=0.9),
        arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.1, shrinkA=2, shrinkB=6),
        zorder=7,
    )

    ax.annotate(
        f"geometric-knee\n(makespan = {p_knee['predicted_normalized_makespan']:.3f}, APFDc = {p_knee['predicted_apfdc']:.3f})\nMax perpendicular distance to chord",
        xy=(kx, ky),
        xytext=(0.45, 0.28),
        fontsize=8.2,
        ha="left",
        va="center",
        color=NAVY,
        bbox=dict(boxstyle="round,pad=0.26", facecolor="#ECFDF5", edgecolor=TEAL, linewidth=0.9),
        arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=1.1, shrinkA=2, shrinkB=7, connectionstyle="arc3,rad=-0.10"),
        zorder=7,
    )

    ax.annotate(
        f"nearest-ideal\n(makespan = {p_ideal['predicted_normalized_makespan']:.3f}, APFDc = {p_ideal['predicted_apfdc']:.3f})\nShortest Euclidean distance to (0, 1)",
        xy=(ix, iy),
        xytext=(0.17, 0.875),
        fontsize=8.2,
        ha="left",
        va="center",
        color=NAVY,
        bbox=dict(boxstyle="round,pad=0.26", facecolor="#FFFBEB", edgecolor=AMBER, linewidth=0.9),
        arrowprops=dict(arrowstyle="-|>", color=AMBER, lw=1.1, shrinkA=2, shrinkB=7),
        zorder=7,
    )

    ax.annotate(
        f"maximum-predicted-apfdc\n(makespan = {p_max['predicted_normalized_makespan']:.3f}, APFDc = {p_max['predicted_apfdc']:.3f})",
        xy=(1.0, 1.0),
        xytext=(0.49, 1.055),
        fontsize=8.3,
        ha="left",
        va="center",
        color=NAVY,
        bbox=dict(boxstyle="round,pad=0.26", facecolor="#FEF2F2", edgecolor=RED, linewidth=0.9),
        arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.1, shrinkA=2, shrinkB=6),
        zorder=7,
    )

    # Small geometry helper label along the clean middle stretch of the diagonal chord
    ax.text(0.64, 0.61, "Chord (0, 0) to (1, 1)", rotation=45, fontsize=8.0, color=GRAY, ha="center", va="top")

    ax.set_xlim(-0.07, 1.08)
    ax.set_ylim(-0.07, 1.15)
    ax.set_xticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax.set_yticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax.set_xlabel("Normalized Predicted Makespan (0 = fastest, 1 = slowest)", fontsize=10.2, labelpad=6)
    ax.set_ylabel("Normalized Predicted APFDc (0 = lowest, 1 = highest)", fontsize=10.2, labelpad=6)

    # Secondary top/right axes showing actual predicted Westermo scale
    secx = ax.secondary_xaxis(
        "top",
        functions=(lambda v: x_min + v * (x_max - x_min), lambda v: (v - x_min) / (x_max - x_min)),
    )
    secx.set_xlabel("Actual Prior-Predicted Normalized Makespan (vs. unoptimized = 1.00)", fontsize=9.2, labelpad=6, color="#334155")
    secx.tick_params(labelsize=8.5, colors="#334155")

    secy = ax.secondary_yaxis(
        "right",
        functions=(lambda v: y_min + v * (y_max - y_min), lambda v: (v - y_min) / (y_max - y_min)),
    )
    secy.set_ylabel("Actual Prior-Predicted APFDc", fontsize=9.2, labelpad=6, color="#334155")
    secy.tick_params(labelsize=8.5, colors="#334155")

    ax.set_title(
        "Real Westermo Pareto Front and Four Prior-Only Selection Rules\n(system64, jid2832, High 5.0x Setup Regime, Seed 47, N = 183 tests)",
        fontsize=10.6,
        fontweight="bold",
        color=NAVY,
        pad=28,
    )

    fig.tight_layout()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_DIR / "ch4_pareto_selection_example.svg", format="svg", bbox_inches="tight")
    fig.savefig(OUT_DIR / "ch4_pareto_selection_example.png", format="png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def generate_tradeoff_summary_figure(raw: pd.DataFrame, exp05_sum: pd.DataFrame) -> None:
    """Plot 3-panel trade-off comparison across all 6 approaches and 3 setup regimes."""
    regimes = [
        ("low", "(a) Low Setup Regime (0.2x)"),
        ("medium", "(b) Medium Setup Regime (1.0x)"),
        ("high", "(c) High Setup Regime (5.0x)"),
    ]

    # Compute exact random and cost-unaware-nsga2 (pooled frontier) means matching Table 17 scope:
    # makespan over all 45 sessions (n=450), APFDc over 40 detection-eligible sessions (n=400)
    stoch_stats = {}
    for reg, _ in regimes:
        sub = raw[raw["setup_regime"] == reg]
        for alg in ["random", "cost-unaware-nsga2"]:
            a = sub[sub["algorithm"] == alg]
            a_det = a[a["target_failures"] > 0]
            stoch_stats[(reg, alg)] = (
                float(a["normalized_makespan"].mean()),
                float(a_det["apfdc"].mean()),
            )

    fig, axes = plt.subplots(1, 3, figsize=(12.4, 4.35), dpi=300, sharey=True)

    for idx, (reg, title) in enumerate(regimes):
        ax = axes[idx]
        s = exp05_sum[exp05_sum["setup_regime"] == reg].set_index("policy")

        ax.grid(True, linestyle=":", linewidth=0.7, color="#CBD5E1", zorder=0)
        ax.axvline(1.0, linestyle="--", linewidth=1.05, color="#64748B", zorder=1)

        # Cost-aware NSGA-II 4-point trade-off curve
        nsga_policies = [
            "minimum-predicted-makespan",
            "geometric-knee",
            "nearest-ideal",
            "maximum-predicted-apfdc",
        ]
        nx = [float(s.loc[p, "mean_realized_normalized_makespan"]) for p in nsga_policies]
        ny = [float(s.loc[p, "mean_realized_apfdc"]) for p in nsga_policies]

        ax.plot(
            nx,
            ny,
            color=NAVY,
            linewidth=2.0,
            zorder=3,
            label="cost-aware-nsga2 trade-off" if idx == 0 else None,
        )

        # Individual markers for the 4 NSGA-II selection rules
        ax.scatter(
            [nx[0]], [ny[0]], s=65, marker="o", facecolor=BLUE, edgecolor=NAVY, linewidth=1.0, zorder=5,
            label="NSGA-II: min-makespan" if idx == 0 else None,
        )
        ax.scatter(
            [nx[1]], [ny[1]], s=75, marker="D", facecolor=TEAL, edgecolor=NAVY, linewidth=1.0, zorder=6,
            label="NSGA-II: geometric-knee" if idx == 0 else None,
        )
        ax.scatter(
            [nx[2]], [ny[2]], s=85, marker="s", facecolor=AMBER, edgecolor=NAVY, linewidth=1.0, zorder=6,
            label="NSGA-II: nearest-ideal" if idx == 0 else None,
        )
        ax.scatter(
            [nx[3]], [ny[3]], s=78, marker="^", facecolor=NAVY, edgecolor=NAVY, linewidth=0.9, zorder=5,
            label="NSGA-II: max-apfdc" if idx == 0 else None,
        )

        # Deterministic baselines
        ux, uy = float(s.loc["unoptimized", "mean_realized_normalized_makespan"]), float(s.loc["unoptimized", "mean_realized_apfdc"])
        sx, sy = float(s.loc["setup-greedy", "mean_realized_normalized_makespan"]), float(s.loc["setup-greedy", "mean_realized_apfdc"])
        fx, fy = float(s.loc["fault-greedy", "mean_realized_normalized_makespan"]), float(s.loc["fault-greedy", "mean_realized_apfdc"])

        ax.scatter(
            [ux], [uy], s=75, marker="v", facecolor="#94A3B8", edgecolor="#1E293B", linewidth=1.0, zorder=4,
            label="unoptimized (recorded)" if idx == 0 else None,
        )
        ax.scatter(
            [sx], [sy], s=75, marker="P", facecolor="#10B981", edgecolor="#064E3B", linewidth=0.9, zorder=4,
            label="setup-greedy" if idx == 0 else None,
        )
        ax.scatter(
            [fx], [fy], s=85, marker="p", facecolor="#F97316", edgecolor="#7C2D12", linewidth=0.9, zorder=4,
            label="fault-greedy" if idx == 0 else None,
        )

        # Stochastic baselines
        rx, ry = stoch_stats[(reg, "random")]
        cx, cy = stoch_stats[(reg, "cost-unaware-nsga2")]

        ax.scatter(
            [cx], [cy], s=80, marker="o", facecolor="#EDE9FE", edgecolor=PURPLE, linewidth=1.5, zorder=4,
            label="cost-unaware-nsga2 (pooled)" if idx == 0 else None,
        )
        ax.scatter(
            [rx], [ry], s=80, marker="X", facecolor=RED, edgecolor="#7F1D1D", linewidth=0.8, zorder=4,
            label="random" if idx == 0 else None,
        )

        # Regime-specific crisp labels with zero collisions
        if reg == "low":
            ax.set_xlim(0.955, 1.165)
            ax.annotate("unoptimized", (ux, uy), xytext=(-4, -15), textcoords="offset points", fontsize=7.6, color="#334155", ha="center")
            ax.annotate("min-mk", (nx[0], ny[0]), xytext=(-2, 8), textcoords="offset points", fontsize=7.5, color=BLUE, ha="right")
            ax.annotate("setup-greedy", (sx, sy), xytext=(6, -3), textcoords="offset points", fontsize=7.6, color="#065F46", ha="left")
            ax.annotate("knee", (nx[1], ny[1]), xytext=(-7, -3), textcoords="offset points", fontsize=7.6, color=TEAL, ha="right", fontweight="bold")
            ax.annotate("ideal", (nx[2], ny[2]), xytext=(-7, 4), textcoords="offset points", fontsize=7.6, color="#B45309", ha="right", fontweight="bold")
            ax.annotate("fault-greedy &\nmax-apfdc", (fx, fy), xytext=(7, -6), textcoords="offset points", fontsize=7.4, color=NAVY, ha="left")
            ax.annotate("cost-unaware\nNSGA-II", (cx, cy), xytext=(0, 9), textcoords="offset points", fontsize=7.4, color=PURPLE, ha="center")
            ax.annotate("random", (rx, ry), xytext=(0, -14), textcoords="offset points", fontsize=7.6, color=RED, ha="center")
        elif reg == "medium":
            ax.set_xlim(0.93, 1.48)
            ax.annotate("min-mk", (nx[0], ny[0]), xytext=(8, -4), textcoords="offset points", fontsize=7.5, color=BLUE, ha="left")
            ax.annotate("unoptimized", (ux, uy), xytext=(8, -5), textcoords="offset points", fontsize=7.6, color="#334155", ha="left")
            ax.annotate("setup-greedy", (sx, sy), xytext=(-4, 10), textcoords="offset points", fontsize=7.6, color="#065F46", ha="center")
            ax.annotate("knee", (nx[1], ny[1]), xytext=(9, -7), textcoords="offset points", fontsize=7.6, color=TEAL, ha="left", fontweight="bold")
            ax.annotate("ideal", (nx[2], ny[2]), xytext=(-8, 6), textcoords="offset points", fontsize=7.6, color="#B45309", ha="right", fontweight="bold")
            ax.annotate("fault-greedy &\nmax-apfdc", (fx, fy), xytext=(6, -8), textcoords="offset points", fontsize=7.4, color=NAVY, ha="left")
            ax.annotate("cost-unaware\nNSGA-II", (cx, cy), xytext=(0, 10), textcoords="offset points", fontsize=7.4, color=PURPLE, ha="center")
            ax.annotate("random", (rx, ry), xytext=(-4, -14), textcoords="offset points", fontsize=7.6, color=RED, ha="center")
        else:
            ax.set_xlim(0.88, 1.82)
            ax.annotate("min-mk &\nsetup-greedy", (nx[0], ny[0]), xytext=(-4, -24), textcoords="offset points", fontsize=7.2, color=BLUE, ha="center")
            ax.annotate("unopt.", (ux, uy), xytext=(8, -5), textcoords="offset points", fontsize=7.5, color="#334155", ha="left")
            ax.annotate("knee", (nx[1], ny[1]), xytext=(9, -7), textcoords="offset points", fontsize=7.6, color=TEAL, ha="left", fontweight="bold")
            ax.annotate("ideal", (nx[2], ny[2]), xytext=(-8, 6), textcoords="offset points", fontsize=7.6, color="#B45309", ha="right", fontweight="bold")
            ax.annotate("fault-greedy &\nmax-apfdc", (fx, fy), xytext=(8, -6), textcoords="offset points", fontsize=7.4, color=NAVY, ha="left")
            ax.annotate("cost-unaware\nNSGA-II", (cx, cy), xytext=(-4, 10), textcoords="offset points", fontsize=7.4, color=PURPLE, ha="center")
            ax.annotate("random", (rx, ry), xytext=(-4, -14), textcoords="offset points", fontsize=7.6, color=RED, ha="center")

        # Direction cue in top-left corner of panel (a)
        if idx == 0:
            ax.text(
                0.03,
                0.96,
                "Better: faster (left) &\nearlier faults (up)",
                transform=ax.transAxes,
                fontsize=7.6,
                va="top",
                ha="left",
                color=NAVY,
                bbox=dict(boxstyle="round,pad=0.24", facecolor="#F8FAFC", edgecolor="#CBD5E1", linewidth=0.75),
            )

        ax.set_title(title, fontsize=9.8, fontweight="bold", color=NAVY, pad=8)
        ax.set_xlabel("Mean Normalized Makespan (lower is faster)", fontsize=9.2, labelpad=5)
        ax.tick_params(labelsize=8.4)

    axes[0].set_ylim(0.415, 0.845)
    axes[0].set_ylabel("Mean Realized APFDc (higher is better)", fontsize=9.6, labelpad=6)

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="lower center",
        ncol=5,
        frameon=True,
        facecolor="#FFFFFF",
        edgecolor="#CBD5E1",
        fontsize=8.2,
        bbox_to_anchor=(0.5, -0.05),
        columnspacing=1.2,
        handletextpad=0.45,
    )

    fig.suptitle(
        "Westermo Preliminary Trade-Off Across All Six Approaches (45 Sessions, 10 Seeds)",
        fontsize=11.0,
        fontweight="bold",
        color=NAVY,
        y=0.99,
    )
    fig.tight_layout(rect=[0.0, 0.09, 1.0, 0.94])

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_DIR / "ch4_westermo_tradeoff_summary.svg", format="svg", bbox_inches="tight")
    fig.savefig(OUT_DIR / "ch4_westermo_tradeoff_summary.png", format="png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    apply_thesis_rcparams()
    raw = pd.read_csv(RAW_CSV)
    sel = pd.read_csv(EXP05_SEL_CSV)
    exp05_sum = pd.read_csv(EXP05_SUM_CSV)
    generate_pareto_selection_figure(raw, sel)
    generate_tradeoff_summary_figure(raw, exp05_sum)
    print("Generated:")
    print(" -", OUT_DIR / "ch4_pareto_selection_example.svg")
    print(" -", OUT_DIR / "ch4_pareto_selection_example.png")
    print(" -", OUT_DIR / "ch4_westermo_tradeoff_summary.svg")
    print(" -", OUT_DIR / "ch4_westermo_tradeoff_summary.png")


if __name__ == "__main__":
    main()
