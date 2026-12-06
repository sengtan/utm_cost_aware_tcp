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
| cost-unaware-nsga2 | apfdc | 36 | 0.00195312 | 0.00976562 | 0.0200 | 33 | 30 |
| cost-unaware-nsga2 | makespan | 36 | 0.00195312 | 0.00976562 | 1.0000 | 36 | 36 |
| cost-unaware-nsga2 | recall_25 | 36 | 0.0166016 | 0.0664062 | 0.1900 | 22 | 17 |
| cost-unaware-nsga2 | recall_50 | 36 | 0.0136719 | 0.0546875 | 0.2900 | 22 | 17 |
| cost-unaware-nsga2 | recall_75 | 36 | 0.0371094 | 0.148438 | 0.7400 | 20 | 15 |
| fault-greedy | apfdc | 36 | 0.181818 | 0.545455 | 0.0000 | 0 | 0 |
| fault-greedy | makespan | 36 | 0.181818 | 0.545455 | 1.0000 | 0 | 0 |
| fault-greedy | recall_25 | 36 | 0.181818 | 0.545455 | 0.0000 | 0 | 0 |
| fault-greedy | recall_50 | 36 | 0.181818 | 0.545455 | 0.0000 | 0 | 0 |
| fault-greedy | recall_75 | 36 | 0.181818 | 0.683949 | 0.1000 | 0 | 0 |
| random | apfdc | 36 | 0.00195312 | 0.00976562 | 1.0000 | 36 | 36 |
| random | makespan | 36 | 0.00195312 | 0.00976562 | 1.0000 | 36 | 36 |
| random | recall_25 | 36 | 0.00195312 | 0.00976562 | 1.0000 | 36 | 36 |
| random | recall_50 | 36 | 0.00195312 | 0.00976562 | 1.0000 | 36 | 36 |
| random | recall_75 | 36 | 0.00195312 | 0.00976562 | 1.0000 | 36 | 36 |
| setup-greedy | apfdc | 36 | 0.181818 | 0.545455 | 1.0000 | 0 | 0 |
| setup-greedy | makespan | 36 | 0.181818 | 0.545455 | 0.0000 | 0 | 0 |
| setup-greedy | recall_25 | 36 | 0.181818 | 0.545455 | 0.1000 | 0 | 0 |
| setup-greedy | recall_50 | 36 | 0.181818 | 0.545455 | 0.0000 | 0 | 0 |
| setup-greedy | recall_75 | 36 | 0.181818 | 0.545455 | 0.0000 | 0 | 0 |
| unoptimized | apfdc | 36 | 0.181818 | 0.545455 | 1.0000 | 0 | 0 |
| unoptimized | makespan | 36 | 0.181818 | 0.545455 | 1.0000 | 0 | 0 |
| unoptimized | recall_25 | 36 | 0.181818 | 0.545455 | 1.0000 | 0 | 0 |
| unoptimized | recall_50 | 36 | 0.181818 | 0.545455 | 1.0000 | 0 | 0 |
| unoptimized | recall_75 | 36 | 0.181818 | 0.545455 | 1.0000 | 0 | 0 |
