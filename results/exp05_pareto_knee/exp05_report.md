# EXP-05 Pareto Knee / Compromise Analysis

## Method

- Candidate front: Pareto-nondominated `cost-aware-nsga2` candidates in prior-only predicted makespan (minimize) and predicted APFDc (maximize).
- Within each `(session, regime, seed)` front, normalize both objectives to `[0, 1]`.
- Primary knee: maximum perpendicular distance from the line joining the normalized minimum-makespan and maximum-APFDc extremes.
- Sensitivity check: nearest normalized ideal point `(0, 1)`.
- A one-point or range-degenerate front is marked degenerate; fronts with no interior non-extreme point or zero perpendicular distance are marked no-clear-knee.
- Selection is prior-only. Realized target metrics are reported only after selection.
- Zero-failure target sessions are excluded from APFDc and Recall, but retained for makespan.

## Rig/session dependence

- Rows from the 45 chronologically sampled Westermo sessions are not independent: adjacent sessions and setup regimes can share prior-history data.
- Reported stability and distributions are descriptive; no unique operational maximum is claimed.

## Regime summary

| Regime | Policy | N | Mean normalized makespan | Median normalized makespan | Mean realized APFDc | Median realized APFDc |
|---|---|---:|---:|---:|---:|---:|
| high | fault-greedy | 450 | 1.334637 | 1.344410 | 0.791420 | 0.801412 |
| high | geometric-knee | 450 | 1.054719 | 1.039488 | 0.645242 | 0.638556 |
| high | maximum-predicted-apfdc | 450 | 1.333059 | 1.344406 | 0.786247 | 0.799079 |
| high | minimum-predicted-makespan | 450 | 0.955427 | 0.970606 | 0.510375 | 0.500028 |
| high | nearest-ideal | 450 | 1.070167 | 1.069632 | 0.665623 | 0.665564 |
| high | setup-greedy | 450 | 0.956214 | 0.970606 | 0.500436 | 0.487529 |
| high | unoptimized | 450 | 1.000000 | 1.000000 | 0.498934 | 0.512118 |
| low | fault-greedy | 450 | 1.060953 | 1.061198 | 0.781177 | 0.796657 |
| low | geometric-knee | 450 | 1.020291 | 1.014432 | 0.647402 | 0.653576 |
| low | maximum-predicted-apfdc | 450 | 1.061837 | 1.061975 | 0.781072 | 0.800334 |
| low | minimum-predicted-makespan | 450 | 0.999282 | 1.000000 | 0.501830 | 0.537054 |
| low | nearest-ideal | 450 | 1.018664 | 1.017732 | 0.666909 | 0.662428 |
| low | setup-greedy | 450 | 1.024165 | 1.026807 | 0.568722 | 0.572665 |
| low | unoptimized | 450 | 1.000000 | 1.000000 | 0.505687 | 0.534209 |
| medium | fault-greedy | 450 | 1.190805 | 1.191172 | 0.786457 | 0.802678 |
| medium | geometric-knee | 450 | 1.048818 | 1.033800 | 0.634032 | 0.637434 |
| medium | maximum-predicted-apfdc | 450 | 1.192891 | 1.192941 | 0.785020 | 0.801718 |
| medium | minimum-predicted-makespan | 450 | 0.988424 | 1.000000 | 0.447701 | 0.487233 |
| medium | nearest-ideal | 450 | 1.052630 | 1.051191 | 0.657850 | 0.645967 |
| medium | setup-greedy | 450 | 0.996601 | 1.005078 | 0.523953 | 0.517748 |
| medium | unoptimized | 450 | 1.000000 | 1.000000 | 0.502686 | 0.528273 |

## Selection stability

- Knee/ideal candidate agreement: 636 / 1,350 selections (47.1%).
- Front status counts: low=knee:450, medium=knee:450, high=knee:450.
- Candidate IDs are seed-local; stability should be interpreted through realized-metric distributions and unique candidate counts in `exp05_selection_stability.csv`, not as a claim of identical orders across rigs.
