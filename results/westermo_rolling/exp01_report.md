# EXP-01: Westermo Chronological Session Evaluation

## Protocol

- Evaluation unit: one nightly `(jid, system)` session; each `oid` is
  one schedulable outcome instance, preserving parameterized repeats.
- Target sessions are evenly spaced in chronological order per rig from
  sessions with at least 50 outcomes and prior same-rig/release
  nightly history. The sample selects 5 sessions per rig where
  available; targets are listed in `target_sessions.csv`.
- Prior ranking inputs use completed actionable nightly outcomes strictly
  before the target session start, restricted to the same rig and release.
- Failure risk and duration use exact `(tid, parameters)` history, then
  same-test history, then rig/release history. Target outcomes never enter
  these estimates.
- Current-session ordering is the recorded `ostarted` order. Evaluation
  uses target-session durations and treats only `result == 1` as a detected
  test failure; invalid/unmappable outcomes consume observed duration but
  are not counted as software failures.
- Component memberships are rebuilt per outcome from that session's
  `path`, `system`, and `parameters`. Setup time remains an assumption:
  the selected regime fraction of the prior rig/release median runtime.
- Seeds: 42, 43, 44, 45, 46, 47, 48, 49, 50, 51; NSGA-II population: 20; generations: 20.
- Both NSGA-II variants use OX crossover (p=0.9), inversion mutation
  (p=1/N), and record per-run algorithm runtime in the raw CSV.
- This sampled rolling-origin run supplements rather than overwrites the
  existing pooled-test-ID Westermo baseline.

## Sample coverage

- 45 sessions across 9 rigs; 8,857 outcome instances (65-398 per session).
- Target verdicts: 8,041 passing, 472 failing, 215 invalid, and 129 unmappable outcomes.
- Prior-history level for target instances: 94.4% exact configuration, 0.3% same-test fallback, 5.4% rig/release fallback.

## Results

| Regime | Algorithm | Sessions | Mean normalized makespan | Median normalized makespan | Mean APFDc | Recall@25% | Recall@50% | Recall@75% |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| high | cost-aware-nsga2 | 45 | 1.3606 | 1.3651 | 0.4862 | 0.2371 | 0.4045 | 0.5551 |
| high | cost-unaware-nsga2 | 45 | 1.5239 | 1.5499 | 0.3112 | 0.1442 | 0.2281 | 0.3135 |
| high | fault-greedy | 45 | 1.2142 | 1.2243 | 0.6382 | 0.5159 | 0.6705 | 0.7398 |
| high | random | 45 | 1.6504 | 1.6737 | 0.4040 | 0.1057 | 0.2452 | 0.3706 |
| high | setup-greedy | 45 | 0.9661 | 0.9737 | 0.4050 | 0.2534 | 0.4280 | 0.5961 |
| high | unoptimized | 45 | 1.0000 | 1.0000 | 0.4062 | 0.2048 | 0.3735 | 0.6063 |
| low | cost-aware-nsga2 | 45 | 1.1232 | 1.1209 | 0.4839 | 0.2798 | 0.4653 | 0.6298 |
| low | cost-unaware-nsga2 | 45 | 1.1790 | 1.1849 | 0.3165 | 0.1825 | 0.2872 | 0.3844 |
| low | fault-greedy | 45 | 1.0717 | 1.0798 | 0.6339 | 0.5301 | 0.6882 | 0.7449 |
| low | random | 45 | 1.2216 | 1.2248 | 0.4045 | 0.1615 | 0.3357 | 0.4961 |
| low | setup-greedy | 45 | 1.0211 | 1.0238 | 0.4474 | 0.2960 | 0.4451 | 0.6326 |
| low | unoptimized | 45 | 1.0000 | 1.0000 | 0.4044 | 0.2092 | 0.3638 | 0.5925 |
| medium | cost-aware-nsga2 | 45 | 1.2820 | 1.2834 | 0.4799 | 0.2449 | 0.4171 | 0.5656 |
| medium | cost-unaware-nsga2 | 45 | 1.4103 | 1.4306 | 0.3294 | 0.1592 | 0.2666 | 0.3570 |
| medium | fault-greedy | 45 | 1.1663 | 1.1754 | 0.6369 | 0.5208 | 0.6734 | 0.7361 |
| medium | random | 45 | 1.5078 | 1.5285 | 0.4041 | 0.1189 | 0.2684 | 0.4076 |
| medium | setup-greedy | 45 | 0.9861 | 0.9926 | 0.4175 | 0.2892 | 0.4039 | 0.6026 |
| medium | unoptimized | 45 | 1.0000 | 1.0000 | 0.4058 | 0.2044 | 0.3625 | 0.6015 |

## Interpretation limits

- This is a deterministic chronological sample, not a census of all
  nightly sessions. Do not generalize its means to all Westermo runs
  without expanding the target-session sample.
- `result == 1` denotes a failing test execution, not a distinct fault
  identity. APFDc and Recall therefore describe failing-test detection.
- Per-component setup times are modeled sensitivity values, not measured
  Westermo setup durations.
- Anonymized `path` tokens are configuration proxies; their real
  protocol/component identities cannot be recovered.
- Summary means pool all returned Pareto candidates. The EXP-02
  per-seed metric extremes are post-hoc summaries, not a deployable
  rule for choosing a Pareto candidate before execution.
- The source's invalid (`2`) and unmappable (`3`) outcomes remain in the
  target sequence and contribute their recorded `oduration`; only result
  `1` contributes to the detection metric.
