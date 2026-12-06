# DAT-03: Public-Benchmark Setup-Component Mapping

## Status

- Mapping date: 2026-11-30
- These are transparent augmented mappings; neither public source dataset
  provides measured component setup times.
- Runtime $R(T_i)$ uses observed test duration (Westermo: seconds; ABB:
  RETECS native duration units).

## Canonical equations

$A(T_i)$ = test component set

$C(T_i \mid T_{i-1}) = \sum_{c \in A(T_i) \setminus A(T_{i-1})} S(c)$

$R(T_i) = E(T_i)$ for public-benchmark augmentation

## Westermo mapping

- Primary components: every unique `wordNNNN` token in `path`.
- Rig component: `rig:<system>`.
- Parameter component: `parameter:<parameters>`.
- $A(T_i)$ is the union of these components.
- Rationale: `path` is persistent test metadata for protocol/feature
  requirements; `system` identifies the test rig; `parameters` encodes
  topology/configuration variants.
- `parameters=p0-2` is common and therefore mostly acts as a shared
  configuration component rather than a distinguishing topology.
- The original `westermo_test_setup_mapping.csv` is a pooled test-ID
  aggregation across the entire observation period. Its `system` and
  `parameters` fields use the first observed values per `tid`; it is retained
  only as an exploratory legacy baseline and is not a nightly suite.
- Primary Westermo evaluation now uses chronological `(jid, system)` sessions
  in `experiments/run_westermo_rolling.py`. It reconstructs components for each
  outcome instance and estimates ranking inputs from earlier completed
  same-rig/release nightly history. See `DEC-10` and
  `results/westermo_rolling/exp01_report.md` for the protocol and results;
  `experiments/compare_westermo_rolling.py` produces a cautious descriptive
  comparison with the retained pooled baseline.

| Regime | Scale of median test runtime | Setup time per component |
|---|---:|---:|
| low | 0.25x | 19.750 seconds |
| medium | 1.00x | 79.000 seconds |
| high | 2.00x | 158.000 seconds |

## ABB robotics proxy mapping

- Numeric `Name` values have no semantic subsystem metadata.
- $A(T_i)=\{abb_proxy_cluster:(\text{Name}\bmod16)\}$.
- The 16-cluster deterministic partition is a reproducible sharing proxy;
  it is not a claim that each residue represents an identified robot
  subsystem or rig.
- This secondary benchmark therefore has one component per test and only
  transition reuse through tests in the same numeric cluster.
- Use ABB for cross-domain comparability and sensitivity, not as evidence
  of semantically measured ABB setup times.

| Regime | Scale of median test runtime | Setup time per component |
|---|---:|---:|
| low | 0.25x | 6434.000 Paint Control native units |
| medium | 1.00x | 25736.000 Paint Control native units |
| high | 2.00x | 51472.000 Paint Control native units |

## Generated artifacts

- `westermo_test_setup_mapping.csv`: test-level Westermo components,
  median duration, failure rate, and three setup costs.
- `paintcontrol_test_setup_mapping.csv`: test-level ABB proxy components
  and setup costs.
- `iofrol_test_setup_mapping.csv`: test-level ABB proxy components
  and setup costs.

## Observed mapping coverage

The Westermo count below describes the retained pooled legacy mapping; the
rolling evaluation's sampled session and outcome counts are in
`results/westermo_rolling/target_sessions.csv`.

| Benchmark | Test cases | Unique components | Median components/test |
|---|---:|---:|---:|
| Westermo | 354 | 390 | 5.000 |
| Paint Control | 89 | 16 | 1.000 |
| IOF/ROL | 1941 | 16 | 1.000 |

## Limitations

- Setup values are model parameters, not measurements.
- Westermo path tokens and parameter names are anonymized.
- Westermo session-level failure metrics count failing test executions
  (`result == 1`), not distinct faults, because the dataset has no fault IDs.
- ABB component clusters are synthetic and should be reported explicitly.
- The low/medium/high factors isolate sensitivity to setup-to-execution
  ratio and must not be interpreted as validated hardware distributions.
