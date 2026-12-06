# DAT-04: Parameterized Synthetic Testbed Generator

## Status

- This report describes a synthetic sensitivity-test generator.
- It has known ground-truth component structure and no claims of
  physical measurement or industrial distribution.

## Factorial design

- Suite sizes: 50, 100, 200 tests.
- Default full factorial: 81 suites for seed 42.
- Setup-to-execution ratios: low=0.25x, medium=1x, high=2x.
- Sharing density: sparse=0.05, medium=0.15, dense=0.35 membership
  probability per component.
- Fault-potential skew: balanced, moderate, and highly skewed.

## Generated artifacts

- `synthetic_manifest.csv`: one row per generated suite.
- `synthetic_summary.json`: numerical invariants and suite summaries.
- `<suite_id>_tests.csv`: test execution time, fault potential, binary
  fault mask, and serialized component set.
- `<suite_id>_components.csv`: component setup times.

## Experiment use

- EXP-01/EXP-03 use continuous normalized fault-potential weights for APFDc
  and Recall; the generated binary fault mask is not used.
- EXP-03 evaluates all 81 suites across 10 algorithm seeds (42-51),
  population 20, and 20 generations.
- Factor summaries average over the other three factors and are sensitivity
  results, not industrial measurements.

## Interpretation

- Component setup costs are varied relative to median synthetic execution
  time to isolate makespan sensitivity.
- Fault-potential values are normalized Dirichlet samples.
- Binary fault masks are available as generated data but are not used by the
  current EXP-01/EXP-03 metrics.
- Shared components are sampled independently with the selected probability;
  each test is guaranteed at least one component.
