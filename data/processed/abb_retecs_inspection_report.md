# ABB Robotics RETECS Dataset Inspection

## Provenance

- Primary source: `mregorova/RETECS`, commit `9980ab6035f7a961c56e3b33e202bf2c18d15e6f`
- License: MIT (RETECS repository)
- Inspection date: 2026-11-30
- Files inspected:
  - `DATA/paintcontrol.csv`
  - `DATA/iofrol.csv`
- Confirmation source: `AsmarMuqeet/BootQA`, commit `3569aebf5f0f240d49ef0e820fd9af8c2d27f26f3`

BootQA's `code/dataset/*.csv` files contain only derived test `time` and `rate` fields, not the RETECS execution histories. Paint Control contains 89 derived tests and IOF/ROL contains 1,941; the Paint Control and IOF/ROL values match the unique-test median duration aggregates and observed failure-rate aggregates from RETECS.

## paintcontrol

- Rows: 25,594
- Unique test names: 89
- Unique execution IDs: 25,594
- Cycles: 352 (range 1-352)
- Overall failures: 4,956 / 25,594 (19.36%)
- Missing values: 0
- Duplicate execution IDs: 0
- Duration (dataset-native units): min=1000.000, P25=10485.000, median=25736.000, mean=25467.674, P75=40509.000, P95=45758.000, P99=47131.000, max=475631.000
- Per-cycle suite size: min=1.000, P25=58.750, median=76.000, mean=72.710, P75=80.000, P95=115.250, P99=284.770, max=385.000
- Per-cycle unique tests: min=1.000, P25=57.000, median=76.000, mean=63.239, P75=78.000, P95=82.000, P99=82.000, max=85.000
- Per-cycle failures: min=0.000, P25=0.000, median=2.000, mean=14.080, P75=7.000, P95=72.000, P99=182.820, max=301.000
- Cycles with >=1 failure: 257
- Cycles with zero failures: 95
- Per-cycle observed makespan (sum of Duration): min=10485.000, P25=1589536.500, median=1877052.000, mean=1851760.364, P75=2005578.000, P95=3013358.550, P99=7152636.830, max=9416507.000
- Executions per test: min=3.000, P25=297.000, median=304.000, mean=287.573, P75=358.000, P95=383.600, P99=394.120, max=395.000
- Tests with zero observed failures: 1
- Tests failing in every observed execution: 2
- Test-level observed failure rate: min=0.000, P25=0.151, median=0.189, mean=0.228, P75=0.231, P95=0.668, P99=1.000, max=1.000
- Parsed LastResults history length: min=1.000, P25=79.000, median=160.000, mean=162.491, P75=242.000, P95=322.000, P99=361.000, max=395.000

## iofrol

- Rows: 32,260
- Unique test names: 1,941
- Unique execution IDs: 32,260
- Cycles: 320 (range 1-320)
- Overall failures: 9,289 / 32,260 (28.79%)
- Missing values: 0
- Duplicate execution IDs: 0
- Duration (dataset-native units): min=2459.000, P25=55588.000, median=57046.000, mean=92236.357, P75=70766.750, P95=557342.000, P99=607655.000, max=860832.000
- Per-cycle suite size: min=1.000, P25=1.000, median=24.000, mean=100.812, P75=93.750, P95=561.050, P99=803.340, max=1064.000
- Per-cycle unique tests: min=1.000, P25=1.000, median=18.000, mean=86.450, P75=72.000, P95=534.200, P99=770.770, max=1058.000
- Per-cycle failures: min=0.000, P25=1.000, median=8.000, mean=29.028, P75=33.000, P95=111.050, P99=297.240, max=662.000
- Cycles with >=1 failure: 271
- Cycles with zero failures: 49
- Per-cycle observed makespan (sum of Duration): min=2952.000, P25=111006.500, median=2537148.000, mean=9298577.691, P75=13200243.500, P95=39053499.100, P99=59166306.150, max=93834351.000
- Executions per test: min=1.000, P25=10.000, median=17.000, mean=16.620, P75=22.000, P95=32.000, P99=38.000, max=52.000
- Tests with zero observed failures: 278
- Tests failing in every observed execution: 101
- Test-level observed failure rate: min=0.000, P25=0.087, median=0.217, mean=0.300, P75=0.444, P95=1.000, P99=1.000, max=1.000
- Parsed LastResults history length: min=0.000, P25=4.000, median=9.000, mean=10.028, P75=15.000, P95=25.000, P99=33.000, max=51.000

## Suitability for this study

- Both datasets provide test execution durations and historical/future pass-fail verdicts in repeated CI cycles.
- Neither CSV contains native hardware setup components, rig identifiers, or setup-time measurements.
- `Name` is only a numeric test identifier; `Id` identifies executions.
- Therefore, ABB remains suitable for full-suite TCP evaluation and augmentation with transparent setup-component mappings, but it does not provide a defensible components field without synthetic or inferred mapping (to be documented in DAT-03).
- The unit of `Duration` is not stated in the RETECS data documentation; all calculations use the raw dataset-native numeric values consistently.
