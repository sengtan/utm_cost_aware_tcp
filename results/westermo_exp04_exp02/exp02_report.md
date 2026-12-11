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
| cost-unaware-nsga2 | apfdc | 120 | 0.00195312 | 0.00976562 | 0.9900 | 103 | 86 |
| cost-unaware-nsga2 | makespan | 135 | 0.00195312 | 0.00976562 | 1.0000 | 135 | 135 |
| cost-unaware-nsga2 | recall_25 | 120 | 0.00390625 | 0.015625 | 0.9575 | 90 | 83 |
| cost-unaware-nsga2 | recall_50 | 120 | 0.00390625 | 0.015625 | 0.9500 | 84 | 77 |
| cost-unaware-nsga2 | recall_75 | 120 | 0.0117188 | 0.03125 | 0.8750 | 74 | 64 |
| fault-greedy | apfdc | 120 | 0.406428 | 0.545455 | 0.8000 | 0 | 0 |
| fault-greedy | makespan | 135 | 0.00442653 | 0.0132796 | 1.0000 | 114 | 77 |
| fault-greedy | recall_25 | 120 | 0.686443 | 0.813664 | 0.6250 | 8 | 7 |
| fault-greedy | recall_50 | 120 | 0.632338 | 0.768142 | 0.6750 | 12 | 10 |
| fault-greedy | recall_75 | 120 | 1 | 1 | 0.5000 | 8 | 8 |
| random | apfdc | 120 | 0.00195312 | 0.00976562 | 1.0000 | 116 | 115 |
| random | makespan | 135 | 0.00195312 | 0.00976562 | 1.0000 | 135 | 135 |
| random | recall_25 | 120 | 0.00195312 | 0.00976562 | 1.0000 | 115 | 111 |
| random | recall_50 | 120 | 0.00195312 | 0.00976562 | 1.0000 | 114 | 99 |
| random | recall_75 | 120 | 0.00195312 | 0.00976562 | 0.9975 | 103 | 87 |
| setup-greedy | apfdc | 120 | 0.148107 | 0.452887 | 1.0000 | 5 | 1 |
| setup-greedy | makespan | 135 | 0.490388 | 0.490388 | 0.7500 | 55 | 38 |
| setup-greedy | recall_25 | 120 | 0.0951878 | 0.285563 | 1.0000 | 49 | 39 |
| setup-greedy | recall_50 | 120 | 0.104956 | 0.297954 | 1.0000 | 46 | 43 |
| setup-greedy | recall_75 | 120 | 0.147159 | 0.42999 | 1.0000 | 40 | 38 |
| unoptimized | apfdc | 120 | 0.150962 | 0.452887 | 1.0000 | 5 | 1 |
| unoptimized | makespan | 135 | 0.135573 | 0.406719 | 1.0000 | 58 | 39 |
| unoptimized | recall_25 | 120 | 0.0692799 | 0.237386 | 1.0000 | 51 | 39 |
| unoptimized | recall_50 | 120 | 0.0993178 | 0.305227 | 1.0000 | 47 | 45 |
| unoptimized | recall_75 | 120 | 0.104956 | 0.314868 | 1.0000 | 49 | 48 |

## Rolling Westermo interpretation limits

- Sessions with `target_failures == 0` are excluded from APFDc and Recall comparisons because these detection metrics are undefined for a suite with no target failures; they remain in makespan comparisons.
- Pareto candidates are reduced using their realized target-session metrics. This is a post-hoc frontier summary, not an online rule for choosing a candidate before execution.
- The three setup regimes reuse the same target sessions, and chronologically nearby sessions can share training history. Suite-level significance counts are descriptive, not counts of independent systems.
- Deterministic-baseline Mann-Whitney tests have one fixed baseline observation per suite; non-significance is inconclusive and should not be read as evidence of equivalence.
