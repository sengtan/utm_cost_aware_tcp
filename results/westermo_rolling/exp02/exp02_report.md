# EXP-02 Statistical Significance and Effect Sizes

Cost-aware NSGA-II is the reference algorithm (`A`) in every A12 result.
For makespan, lower is better; for APFDc and Recall, higher is better.

## Analysis convention

- Paired Wilcoxon signed-rank tests are used for random and cost-unaware NSGA-II because both have seed-matched observations.
- Mann-Whitney U tests are used for deterministic baselines.
- Cost-aware Pareto candidates are reduced per seed to minimum makespan or maximum detection metric.
- Holm correction is applied across baselines within each suite and metric.

## Summary

| Baseline | Metric | N suites | Median p | Median Holm p | Median A12 | Significant (raw) | Significant (Holm) |
|---|---|---:|---:|---:|---:|---:|---:|
| cost-unaware-nsga2 | apfdc | 135 | 0.232422 | 0.727273 | 0.5300 | 41 | 26 |
| cost-unaware-nsga2 | makespan | 135 | 0.00195312 | 0.00976562 | 1.0000 | 135 | 135 |
| cost-unaware-nsga2 | recall_25 | 135 | 0.375 | 0.859375 | 0.5200 | 33 | 19 |
| cost-unaware-nsga2 | recall_50 | 135 | 0.3125 | 0.65625 | 0.6000 | 33 | 20 |
| cost-unaware-nsga2 | recall_75 | 135 | 0.25 | 0.90625 | 0.6150 | 43 | 23 |
| fault-greedy | apfdc | 135 | 0.181818 | 0.727273 | 0.1000 | 0 | 0 |
| fault-greedy | makespan | 135 | 0.15379 | 0.461371 | 0.0000 | 0 | 0 |
| fault-greedy | recall_25 | 135 | 0.382114 | 1 | 0.3500 | 1 | 0 |
| fault-greedy | recall_50 | 135 | 0.496152 | 1 | 0.4000 | 0 | 0 |
| fault-greedy | recall_75 | 135 | 0.852911 | 1 | 0.4500 | 3 | 3 |
| random | apfdc | 135 | 0.00390625 | 0.0195312 | 0.9000 | 95 | 80 |
| random | makespan | 135 | 0.00195312 | 0.00976562 | 1.0000 | 135 | 135 |
| random | recall_25 | 135 | 0.0078125 | 0.0390625 | 0.9000 | 89 | 69 |
| random | recall_50 | 135 | 0.0078125 | 0.0390625 | 0.8900 | 86 | 72 |
| random | recall_75 | 135 | 0.0078125 | 0.0390625 | 0.8750 | 82 | 72 |
| setup-greedy | apfdc | 135 | 0.181818 | 0.727273 | 1.0000 | 0 | 0 |
| setup-greedy | makespan | 135 | 0.15379 | 0.461371 | 0.0000 | 0 | 0 |
| setup-greedy | recall_25 | 135 | 0.36131 | 0.918168 | 0.7500 | 2 | 1 |
| setup-greedy | recall_50 | 135 | 0.36131 | 0.722621 | 0.5500 | 4 | 4 |
| setup-greedy | recall_75 | 135 | 0.686443 | 1 | 0.5000 | 11 | 8 |
| unoptimized | apfdc | 135 | 0.181818 | 0.727273 | 1.0000 | 0 | 0 |
| unoptimized | makespan | 135 | 0.15379 | 0.461371 | 0.0000 | 0 | 0 |
| unoptimized | recall_25 | 135 | 0.256839 | 0.716375 | 0.8500 | 4 | 2 |
| unoptimized | recall_50 | 135 | 0.221099 | 0.607628 | 0.7000 | 14 | 10 |
| unoptimized | recall_75 | 135 | 0.628136 | 1 | 0.5000 | 17 | 15 |

## Rolling Westermo interpretation limits

- Pareto candidates are reduced using their realized target-session metrics. This is a post-hoc frontier summary, not an online rule for choosing a candidate before execution.
- The three setup regimes reuse the same target sessions, and chronologically nearby sessions can share training history. Suite-level significance counts are descriptive, not counts of independent systems.
- Deterministic-baseline Mann-Whitney tests have one fixed baseline observation per suite; non-significance is inconclusive and should not be read as evidence of equivalence.
