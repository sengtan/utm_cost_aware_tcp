# EXP-01: Westermo Chronological Session Evaluation

## Protocol

- Evaluation unit: one nightly `(jid, system)` session; each `oid` is
  one schedulable outcome instance, preserving parameterized repeats.
- Target sessions are evenly spaced in chronological order per rig from
  sessions with at least 50 outcomes and prior same-rig/release
  nightly history. The sample selects 5 sessions per rig where
  available; targets are listed in `target_sessions.csv`.
- Sessions are drawn from the final 365-day evaluation window and from
  `sessiontype='N'` + `rel='M'` only.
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
  DEC-11 low/mid/high regimes use 0.2x/1.0x/5.0x suite-level
  switch-to-execution calibration.
- Seeds: 42, 43, 44, 45, 46, 47, 48, 49, 50, 51; NSGA-II population: 20; generations: 20.
- Both NSGA-II variants use OX crossover (p=0.9), inversion mutation
  (p=1/N), and record per-run algorithm runtime in the raw CSV.
- This sampled rolling-origin run supplements rather than overwrites the
  existing pooled-test-ID Westermo baseline.

## Sample coverage

- 45 sessions across 9 rigs; 8,558 outcome instances (57-398 per session).
- Target verdicts: 7,440 passing, 837 failing, 248 invalid, and 33 unmappable outcomes.
- Prior-history level for target instances: 99.5% exact configuration, 0.0% same-test fallback, 0.4% rig/release fallback.

## Results

| Regime | Algorithm | Sessions | Mean normalized makespan | Median normalized makespan | Mean APFDc | Recall@25% | Recall@50% | Recall@75% |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| high | cost-aware-nsga2 | 45 | 1.1054 | 1.0636 | 0.5636 | 0.3523 | 0.5809 | 0.7579 |
| high | cost-unaware-nsga2 | 45 | 1.6503 | 1.6639 | 0.5752 | 0.3011 | 0.4621 | 0.5775 |
| high | fault-greedy | 45 | 1.3450 | 1.3545 | 0.7041 | 0.5516 | 0.6806 | 0.8151 |
| high | random | 45 | 1.7505 | 1.7610 | 0.4448 | 0.1127 | 0.2577 | 0.3803 |
| high | setup-greedy | 45 | 0.9551 | 0.9704 | 0.4434 | 0.2177 | 0.4425 | 0.7287 |
| high | unoptimized | 45 | 1.0000 | 1.0000 | 0.4429 | 0.1985 | 0.4328 | 0.6566 |
| low | cost-aware-nsga2 | 45 | 1.0275 | 1.0185 | 0.5654 | 0.3804 | 0.6025 | 0.7531 |
| low | cost-unaware-nsga2 | 45 | 1.1332 | 1.1358 | 0.5765 | 0.3809 | 0.5693 | 0.7102 |
| low | fault-greedy | 45 | 1.0690 | 1.0709 | 0.6952 | 0.5847 | 0.7323 | 0.8358 |
| low | random | 45 | 1.1501 | 1.1522 | 0.4464 | 0.1845 | 0.3912 | 0.5776 |
| low | setup-greedy | 45 | 1.0238 | 1.0270 | 0.5064 | 0.2679 | 0.5601 | 0.7329 |
| low | unoptimized | 45 | 1.0000 | 1.0000 | 0.4491 | 0.2054 | 0.4636 | 0.6401 |
| medium | cost-aware-nsga2 | 45 | 1.0744 | 1.0488 | 0.5565 | 0.3452 | 0.5835 | 0.7483 |
| medium | cost-unaware-nsga2 | 45 | 1.3873 | 1.3959 | 0.5758 | 0.3317 | 0.4980 | 0.6308 |
| medium | fault-greedy | 45 | 1.2070 | 1.2127 | 0.7003 | 0.5676 | 0.6990 | 0.8261 |
| medium | random | 45 | 1.4503 | 1.4566 | 0.4454 | 0.1381 | 0.3104 | 0.4628 |
| medium | setup-greedy | 45 | 0.9926 | 1.0000 | 0.4589 | 0.2601 | 0.4677 | 0.6628 |
| medium | unoptimized | 45 | 1.0000 | 1.0000 | 0.4460 | 0.1996 | 0.4588 | 0.6416 |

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
