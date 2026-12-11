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
- Current-session ordering is the recorded `ostarted` order. The prioritized
  suite keeps each test/configuration's final valid (`0` or `1`) run.
  `result == 1` is a detected failing test; result `2` and `3` rows are
  excluded from the prioritized sequence and counted in the manifest.
- Component memberships are rebuilt per outcome from that session's
  `path`, `system`, and `parameters`. Setup costs are calibrated to the
  DEC-11 0.2x/1.0x/5.0x ratio using prior-history predicted runtimes and
  recorded order; target runtimes/verdicts do not enter setup or candidate
  scores. DEC-11 final-valid-run deduplication still uses target result codes
  to define the retrospectively evaluated instances.
- Each Pareto candidate's predicted metrics are computed from prior-only
  fault/runtime estimates. EXP-02 selects candidates by those estimates
  and reports their realized target-session metrics.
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
| high | cost-aware-nsga2 | 45 | 1.1026 | 1.0643 | 0.5671 | 0.3542 | 0.5915 | 0.7631 |
| high | cost-unaware-nsga2 | 45 | 1.6448 | 1.6592 | 0.5613 | 0.2839 | 0.4465 | 0.5729 |
| high | fault-greedy | 45 | 1.3346 | 1.3444 | 0.7035 | 0.5517 | 0.6810 | 0.8163 |
| high | random | 45 | 1.7311 | 1.7404 | 0.4448 | 0.1151 | 0.2601 | 0.3845 |
| high | setup-greedy | 45 | 0.9562 | 0.9706 | 0.4448 | 0.2172 | 0.4401 | 0.7323 |
| high | unoptimized | 45 | 1.0000 | 1.0000 | 0.4435 | 0.1987 | 0.4334 | 0.6543 |
| low | cost-aware-nsga2 | 45 | 1.0248 | 1.0167 | 0.5659 | 0.3815 | 0.6054 | 0.7576 |
| low | cost-unaware-nsga2 | 45 | 1.1178 | 1.1196 | 0.5862 | 0.3853 | 0.5821 | 0.7463 |
| low | fault-greedy | 45 | 1.0610 | 1.0612 | 0.6944 | 0.5888 | 0.7323 | 0.8370 |
| low | random | 45 | 1.1350 | 1.1383 | 0.4464 | 0.1888 | 0.3951 | 0.5906 |
| low | setup-greedy | 45 | 1.0242 | 1.0268 | 0.5055 | 0.2726 | 0.5555 | 0.7324 |
| low | unoptimized | 45 | 1.0000 | 1.0000 | 0.4495 | 0.2169 | 0.4641 | 0.6397 |
| medium | cost-aware-nsga2 | 45 | 1.0705 | 1.0451 | 0.5568 | 0.3496 | 0.5826 | 0.7476 |
| medium | cost-unaware-nsga2 | 45 | 1.3684 | 1.3733 | 0.5436 | 0.2959 | 0.4782 | 0.6159 |
| medium | fault-greedy | 45 | 1.1908 | 1.1912 | 0.6991 | 0.5694 | 0.6978 | 0.8275 |
| medium | random | 45 | 1.4198 | 1.4290 | 0.4455 | 0.1404 | 0.3194 | 0.4731 |
| medium | setup-greedy | 45 | 0.9966 | 1.0051 | 0.4657 | 0.2386 | 0.4539 | 0.6657 |
| medium | unoptimized | 45 | 1.0000 | 1.0000 | 0.4468 | 0.2015 | 0.4610 | 0.6414 |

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
- The EXP-01 summary means pool all returned Pareto candidates. EXP-02
  selects a candidate per seed and metric using its corresponding
  prior-estimate score; these separate objective choices are not a
  single combined operational utility rule.
- Result `2` and `3` outcomes are excluded from the prioritized unique-test
  sequence by the DEC-11 filter; the reported invalid/unmappable counts
  describe raw target-session rows, not scored test instances.
- The DEC-11 final-valid-run filter uses target result codes to define test
  instances. This is retrospective benchmark curation, not a deployable
  pre-execution test-suite selection mechanism.
