# Westermo Pooled Baseline vs. Rolling Session Evaluation

The table is descriptive, not a paired comparison. The pooled baseline
is one all-history, one-row-per-`tid` suite per setup regime; rolling
results are per-session estimates from chronological targets.
Pooled APFDc/Recall use continuous all-history failure rates, whereas
rolling APFDc/Recall use target-session binary failing-test outcomes.
Therefore, APFDc and Recall values should not be interpreted as a
like-for-like change in algorithm quality.

| Regime | Algorithm | Rolling sessions | Pooled normalized makespan | Rolling normalized makespan | Pooled APFDc | Rolling APFDc | Pooled Recall@25% | Rolling Recall@25% |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| high | cost-aware-nsga2 | 45 | 1.2475 | 1.3273 | 0.5967 | 0.6845 | 0.3354 | 0.4000 |
| high | cost-unaware-nsga2 | 45 | 1.4131 | 1.5825 | 0.6462 | 0.6339 | 0.3745 | 0.2632 |
| high | fault-greedy | 45 | 1.3906 | 1.2243 | 0.7963 | 0.7748 | 0.6133 | 0.5000 |
| high | random | 45 | 1.4564 | 1.6765 | 0.4839 | 0.4895 | 0.1564 | 0.0000 |
| high | setup-greedy | 45 | 0.8446 | 0.9737 | 0.5138 | 0.4405 | 0.3289 | 0.2000 |
| high | unoptimized | 45 | 1.0000 | 1.0000 | 0.4222 | 0.4495 | 0.1843 | 0.0435 |
| low | cost-aware-nsga2 | 45 | 1.0915 | 1.1060 | 0.5948 | 0.6750 | 0.3758 | 0.5000 |
| low | cost-unaware-nsga2 | 45 | 1.1385 | 1.1939 | 0.6502 | 0.6162 | 0.4325 | 0.3158 |
| low | fault-greedy | 45 | 1.1467 | 1.0798 | 0.7849 | 0.7427 | 0.6320 | 0.5000 |
| low | random | 45 | 1.1714 | 1.2249 | 0.4765 | 0.4935 | 0.1843 | 0.1250 |
| low | setup-greedy | 45 | 0.9796 | 1.0238 | 0.5885 | 0.4950 | 0.3440 | 0.2368 |
| low | unoptimized | 45 | 1.0000 | 1.0000 | 0.4314 | 0.4749 | 0.1911 | 0.0435 |
| medium | cost-aware-nsga2 | 45 | 1.1962 | 1.2522 | 0.5938 | 0.6805 | 0.3401 | 0.4444 |
| medium | cost-unaware-nsga2 | 45 | 1.3197 | 1.4533 | 0.6403 | 0.6540 | 0.3925 | 0.3000 |
| medium | fault-greedy | 45 | 1.3156 | 1.1754 | 0.7933 | 0.7728 | 0.6209 | 0.5000 |
| medium | random | 45 | 1.3687 | 1.5324 | 0.4808 | 0.4897 | 0.1634 | 0.0000 |
| medium | setup-greedy | 45 | 0.8847 | 0.9926 | 0.5393 | 0.4501 | 0.2478 | 0.2000 |
| medium | unoptimized | 45 | 1.0000 | 1.0000 | 0.4251 | 0.4734 | 0.1850 | 0.0435 |

Pooled and rolling makespans also use different test-instance sets and
runtime summaries; interpret them as separate benchmark outcomes rather
than a before/after estimate of one fixed suite.

## Observed rolling makespan direction

- After choosing the minimum-realized-makespan Pareto candidate per seed, cost-aware NSGA-II's median rolling ratio was 1.1060 (low), 1.2522 (medium), and 1.3273 (high); all exceed the recorded-order baseline ratio of 1.0.
- Setup-greedy's rolling medians were 1.0238 (low), 0.9926 (medium), and 0.9737 (high).
- These are descriptive results for the sampled sessions; use the
  session-level EXP-02 report for statistical context and its limits.
