# EXP-02 Statistical Significance and Effect Sizes

Cost-aware NSGA-II is the reference algorithm (`A`) in every A12 result.
For makespan, lower is better; for APFDc and Recall, higher is better.

## Analysis convention

- Paired Wilcoxon signed-rank tests are used for random and cost-unaware NSGA-II because both have seed-matched observations.
- Mann-Whitney U tests are used for deterministic baselines.
- Pareto candidates are selected per seed by the corresponding prior-estimate metric; the selected candidate's realized target-session metric is used in each comparison.
- Holm correction is applied across baselines within each suite and metric.

## Summary

| Regime | Baseline | Metric | N suites | Median p | Median Holm p | Median A12 | Significant (raw) | Significant (Holm) |
|---|---|---|---:|---:|---:|---:|---:|---:|
| high | cost-unaware-nsga2 | apfdc | 40 | 0.00390625 | 0.015625 | 0.9000 | 36 | 29 |
| high | cost-unaware-nsga2 | makespan | 45 | 0.00195312 | 0.00976562 | 1.0000 | 45 | 45 |
| high | cost-unaware-nsga2 | recall_25 | 40 | 0.0117188 | 0.03125 | 0.8725 | 24 | 23 |
| high | cost-unaware-nsga2 | recall_50 | 40 | 0.0078125 | 0.0283843 | 0.9150 | 24 | 21 |
| high | cost-unaware-nsga2 | recall_75 | 40 | 0.00390625 | 0.015625 | 0.9500 | 25 | 24 |
| high | fault-greedy | apfdc | 40 | 0.814581 | 0.934145 | 0.5500 | 0 | 0 |
| high | fault-greedy | makespan | 45 | 0.00442653 | 0.0132796 | 1.0000 | 42 | 29 |
| high | fault-greedy | recall_25 | 40 | 1 | 1 | 0.5000 | 0 | 0 |
| high | fault-greedy | recall_50 | 40 | 1 | 1 | 0.5000 | 0 | 0 |
| high | fault-greedy | recall_75 | 40 | 1 | 1 | 0.5000 | 0 | 0 |
| high | random | apfdc | 40 | 0.00195312 | 0.00976562 | 1.0000 | 37 | 34 |
| high | random | makespan | 45 | 0.00195312 | 0.00976562 | 1.0000 | 45 | 45 |
| high | random | recall_25 | 40 | 0.00195312 | 0.00976562 | 1.0000 | 35 | 31 |
| high | random | recall_50 | 40 | 0.00195312 | 0.00976562 | 1.0000 | 37 | 29 |
| high | random | recall_75 | 40 | 0.00195312 | 0.00976562 | 1.0000 | 35 | 29 |
| high | setup-greedy | apfdc | 40 | 0.0993178 | 0.297954 | 1.0000 | 5 | 1 |
| high | setup-greedy | makespan | 45 | 1 | 1 | 0.5000 | 2 | 1 |
| high | setup-greedy | recall_25 | 40 | 0.0347992 | 0.104398 | 1.0000 | 22 | 16 |
| high | setup-greedy | recall_50 | 40 | 0.13202 | 0.396059 | 0.9750 | 16 | 10 |
| high | setup-greedy | recall_75 | 40 | 0.308954 | 0.688401 | 0.6500 | 7 | 7 |
| high | unoptimized | apfdc | 40 | 0.0993178 | 0.297954 | 1.0000 | 5 | 1 |
| high | unoptimized | makespan | 45 | 0.00442653 | 0.0132796 | 1.0000 | 40 | 28 |
| high | unoptimized | recall_25 | 40 | 0.0347992 | 0.104398 | 1.0000 | 21 | 15 |
| high | unoptimized | recall_50 | 40 | 0.0827496 | 0.261475 | 1.0000 | 18 | 11 |
| high | unoptimized | recall_75 | 40 | 0.137516 | 0.412547 | 0.9250 | 12 | 10 |
| low | cost-unaware-nsga2 | apfdc | 40 | 0.00195312 | 0.00976562 | 0.9900 | 32 | 31 |
| low | cost-unaware-nsga2 | makespan | 45 | 0.00195312 | 0.00976562 | 1.0000 | 45 | 45 |
| low | cost-unaware-nsga2 | recall_25 | 40 | 0.00585938 | 0.0214844 | 0.9100 | 26 | 23 |
| low | cost-unaware-nsga2 | recall_50 | 40 | 0.03125 | 0.0625 | 0.8000 | 25 | 19 |
| low | cost-unaware-nsga2 | recall_75 | 40 | 0.140625 | 0.34375 | 0.7000 | 18 | 14 |
| low | fault-greedy | apfdc | 40 | 0.834418 | 0.854696 | 0.6000 | 0 | 0 |
| low | fault-greedy | makespan | 45 | 0.00442653 | 0.0132796 | 1.0000 | 41 | 31 |
| low | fault-greedy | recall_25 | 40 | 1 | 1 | 0.5000 | 0 | 0 |
| low | fault-greedy | recall_50 | 40 | 1 | 1 | 0.5000 | 0 | 0 |
| low | fault-greedy | recall_75 | 40 | 1 | 1 | 0.5000 | 0 | 0 |
| low | random | apfdc | 40 | 0.00195312 | 0.00976562 | 1.0000 | 37 | 34 |
| low | random | makespan | 45 | 0.00195312 | 0.00976562 | 1.0000 | 45 | 45 |
| low | random | recall_25 | 40 | 0.00195312 | 0.00976562 | 1.0000 | 33 | 32 |
| low | random | recall_50 | 40 | 0.00488281 | 0.0214844 | 0.9175 | 37 | 29 |
| low | random | recall_75 | 40 | 0.0078125 | 0.03125 | 0.9000 | 26 | 22 |
| low | setup-greedy | apfdc | 40 | 0.0993178 | 0.324755 | 1.0000 | 8 | 2 |
| low | setup-greedy | makespan | 45 | 0.00442653 | 0.0132796 | 1.0000 | 36 | 27 |
| low | setup-greedy | recall_25 | 40 | 0.00442653 | 0.0208319 | 1.0000 | 30 | 24 |
| low | setup-greedy | recall_50 | 40 | 0.0347992 | 0.104398 | 1.0000 | 21 | 18 |
| low | setup-greedy | recall_75 | 40 | 0.0703114 | 0.211833 | 0.8250 | 18 | 17 |
| low | unoptimized | apfdc | 40 | 0.0993178 | 0.324755 | 1.0000 | 8 | 2 |
| low | unoptimized | makespan | 45 | 1 | 1 | 0.5000 | 5 | 4 |
| low | unoptimized | recall_25 | 40 | 0.00442653 | 0.0195312 | 1.0000 | 33 | 25 |
| low | unoptimized | recall_50 | 40 | 0.0196129 | 0.0632651 | 1.0000 | 26 | 20 |
| low | unoptimized | recall_75 | 40 | 0.0520395 | 0.157666 | 1.0000 | 20 | 19 |
| medium | cost-unaware-nsga2 | apfdc | 40 | 0.00195312 | 0.00976562 | 1.0000 | 33 | 27 |
| medium | cost-unaware-nsga2 | makespan | 45 | 0.00195312 | 0.00976562 | 1.0000 | 45 | 45 |
| medium | cost-unaware-nsga2 | recall_25 | 40 | 0.00390625 | 0.015625 | 0.9325 | 24 | 22 |
| medium | cost-unaware-nsga2 | recall_50 | 40 | 0.015625 | 0.0625 | 0.8550 | 25 | 19 |
| medium | cost-unaware-nsga2 | recall_75 | 40 | 0.015625 | 0.046875 | 0.8500 | 24 | 20 |
| medium | fault-greedy | apfdc | 40 | 0.814581 | 0.814581 | 0.6000 | 0 | 0 |
| medium | fault-greedy | makespan | 45 | 0.00442653 | 0.0132796 | 1.0000 | 39 | 25 |
| medium | fault-greedy | recall_25 | 40 | 1 | 1 | 0.5000 | 0 | 0 |
| medium | fault-greedy | recall_50 | 40 | 1 | 1 | 0.5000 | 0 | 0 |
| medium | fault-greedy | recall_75 | 40 | 1 | 1 | 0.5000 | 0 | 0 |
| medium | random | apfdc | 40 | 0.00195312 | 0.00976562 | 1.0000 | 36 | 34 |
| medium | random | makespan | 45 | 0.00195312 | 0.00976562 | 1.0000 | 45 | 45 |
| medium | random | recall_25 | 40 | 0.00195312 | 0.00976562 | 1.0000 | 34 | 33 |
| medium | random | recall_50 | 40 | 0.00195312 | 0.00976562 | 0.9925 | 36 | 31 |
| medium | random | recall_75 | 40 | 0.00390625 | 0.0195312 | 0.9500 | 33 | 27 |
| medium | setup-greedy | apfdc | 40 | 0.0993178 | 0.297954 | 1.0000 | 8 | 2 |
| medium | setup-greedy | makespan | 45 | 0.0692799 | 0.20784 | 1.0000 | 22 | 12 |
| medium | setup-greedy | recall_25 | 40 | 0.00442653 | 0.0221326 | 1.0000 | 29 | 21 |
| medium | setup-greedy | recall_50 | 40 | 0.0697956 | 0.209387 | 1.0000 | 17 | 12 |
| medium | setup-greedy | recall_75 | 40 | 0.12324 | 0.369721 | 0.9750 | 14 | 13 |
| medium | unoptimized | apfdc | 40 | 0.0993178 | 0.297954 | 1.0000 | 8 | 2 |
| medium | unoptimized | makespan | 45 | 0.813664 | 1 | 0.6000 | 17 | 13 |
| medium | unoptimized | recall_25 | 40 | 0.0196129 | 0.0632651 | 1.0000 | 28 | 20 |
| medium | unoptimized | recall_50 | 40 | 0.0593464 | 0.20784 | 1.0000 | 18 | 12 |
| medium | unoptimized | recall_75 | 40 | 0.102842 | 0.291759 | 0.9500 | 16 | 14 |

## Rolling Westermo interpretation limits

- Sessions with `target_failures == 0` are excluded from APFDc and Recall comparisons because these detection metrics are undefined for a suite with no target failures; they remain in makespan comparisons.
- Candidate selection uses prior-only predicted scores: predicted makespan for makespan comparisons, and predicted APFDc/Recall for detection comparisons. Realized target metrics evaluate the selected candidate.
- Objective-specific candidate selection is not one combined utility rule; the selected order can differ by metric.
- The three setup regimes reuse the same target sessions, and chronologically nearby sessions can share training history. Suite-level significance counts are descriptive, not counts of independent systems.
- Deterministic-baseline Mann-Whitney tests have one fixed baseline observation per suite; non-significance is inconclusive and should not be read as evidence of equivalence.
