# Synthetic Factor Sensitivity Analysis

## How to read this report

- Each factor is varied while results are averaged over the other three factors.
- The experiment contains 81 suites: 3 sizes × 3 setup ratios × 3 sharing levels × 3 fault patterns.
- Higher makespan savings (%) means less time than the original test order.
- Higher APFDc and Recall mean more fault potential detected earlier.
- For NSGA-II, each metric uses its best Pareto-front value per seed; these values may come from different schedules.
- The generated suite data uses generator seed 42. The 10 experiment seeds vary algorithm randomness, not the generated test data.
- APFDc and Recall use continuous fault-potential weights. Generated binary fault masks are not used in this experiment.
- Synthetic results show sensitivity to the stated assumptions; they are not measurements of industrial systems.

## Cost-aware NSGA-II by factor

### N Tests

| Level | Suites | Mean makespan savings (%) | Makespan per test | Mean APFDc | Recall@25% | Recall@50% | Recall@75% |
|---|---:|---:|---:|---:|---:|---:|---:|
| 50 | 27 | 13.66 | 250.23 | 0.640 | 0.475 | 0.736 | 0.928 |
| 100 | 27 | 8.43 | 373.03 | 0.623 | 0.443 | 0.698 | 0.896 |
| 200 | 27 | 4.40 | 662.65 | 0.579 | 0.371 | 0.630 | 0.850 |

### Setup Ratio

| Level | Suites | Mean makespan savings (%) | Makespan per test | Mean APFDc | Recall@25% | Recall@50% | Recall@75% |
|---|---:|---:|---:|---:|---:|---:|---:|
| low | 27 | 5.14 | 179.06 | 0.611 | 0.419 | 0.674 | 0.872 |
| medium | 27 | 9.63 | 403.78 | 0.614 | 0.433 | 0.690 | 0.893 |
| high | 27 | 11.73 | 703.06 | 0.616 | 0.438 | 0.700 | 0.907 |

### Sharing Density

| Level | Suites | Mean makespan savings (%) | Makespan per test | Mean APFDc | Recall@25% | Recall@50% | Recall@75% |
|---|---:|---:|---:|---:|---:|---:|---:|
| sparse | 27 | 7.58 | 239.76 | 0.614 | 0.425 | 0.683 | 0.885 |
| medium | 27 | 9.24 | 406.12 | 0.618 | 0.438 | 0.696 | 0.895 |
| dense | 27 | 9.68 | 640.02 | 0.610 | 0.427 | 0.685 | 0.893 |

### Fault Skew

| Level | Suites | Mean makespan savings (%) | Makespan per test | Mean APFDc | Recall@25% | Recall@50% | Recall@75% |
|---|---:|---:|---:|---:|---:|---:|---:|
| balanced | 27 | 8.92 | 433.31 | 0.544 | 0.317 | 0.594 | 0.844 |
| moderate | 27 | 8.72 | 430.65 | 0.598 | 0.401 | 0.670 | 0.884 |
| skewed | 27 | 8.85 | 421.94 | 0.699 | 0.572 | 0.800 | 0.945 |

## Full results

The companion CSV includes every factor level and all six approaches, plus means and standard deviations.
Read `mean_makespan_per_test` alongside total makespan when comparing suite sizes, because larger suites naturally take longer.
