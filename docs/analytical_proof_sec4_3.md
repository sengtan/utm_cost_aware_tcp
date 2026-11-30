# Section 4.3 Analytical Proof — Redesigned 5-Test Example (`ISS-01`)

This document provides the corrected, mathematically verified 5-test analytical proof for **Chapter 4, Section 4.3 (Table 3)**, replacing the earlier toy example where Approach 2 (`[TC4]`, 30 min, fault `0.9`) outperformed Approach 3 (`[TC1, TC3]`, 27 min, fault `0.8`) under a 30-minute time budget.

All cost calculations follow the canonical **Exclusive Active-Rig Isolation with Folded Teardown (`DEC-03` / `A1`)** model in **Eq. (4.1)–(4.3)**:

$$\text{Cost}(T_1) = \sum_{c \in A(T_1)} S(c) + R(T_1)$$
$$\text{Cost}(T_i) = \sum_{c \in (A(T_i) \setminus A(T_{i-1}))} S(c) + R(T_i) \quad (i \ge 2)$$
$$\text{TotalTime}(L) = \sum_{i=1}^{k} \text{Cost}(T_i)$$

---

## 1. Synthetic 5-Test Suite & Hardware Setup Components

### Hardware Setup Components ($S(c)$)
| Component | Description (Generic Hardware Rig) | Net Setup Lifecycle Cost $S(c)$ (min) |
| :--- | :--- | :---: |
| `C1` | Interface Fixture & Protocol Analyzer | 14 |
| `C2` | Programmable Power & Load Bank | 14 |
| `C3` | Environmental / Thermal Chamber | 10 |

### Test Suite Specification ($N = 5$)
| Test ID | Required Components $A(T_i)$ | Execution + Reset $R(T_i)$ (min) | Standalone Cost (min) | Normalized Fault Potential $F(T_i)$ |
| :---: | :--- | :---: | :---: | :---: |
| `T1` | `{C1}` | 3 | 17 | 0.23 |
| `T2` | `{C1}` | 3 | 17 | 0.21 |
| `T3` | `{C1}` | 3 | 17 | 0.14 |
| `T4` | `{C2}` | 12 | 26 | 0.26 |
| `T5` | `{C2, C3}` | 6 | 30 | 0.16 |
| **Total** | — | **27** | **107** | **1.00** |

> **Design rationale:**
> - `T1`, `T2`, and `T3` share hardware component `C1` ($S(\text{C1}) = 14\text{ min}$) and have short per-test execution times ($R = 3\text{ min}$).
> - `T4` has the highest individual fault potential ($F(T_4) = 0.26$), which causes fault-only prioritization to select it first, but requires heavy standalone setup (`C2`, $14 + 12 = 26\text{ min}$).
> - `T5` requires both `C2` and `C3` and has $F(T_5) = 0.16 > F(T_3) = 0.14$, causing fault-only ordering to break the `C1` cluster before `T3` executes.

---

## 2. Step-by-Step Sequence Traces (Eq. 4.1–4.3)

### Approach 1: Unprioritized / Baseline Order (`T3 -> T4 -> T2 -> T5 -> T1`)
| Step | Test | Active Before $A(T_{i-1})$ | New Setup $A(T_i) \setminus A(T_{i-1})$ | Setup Cost | $R(T_i)$ | Step Cost | Cum. Time | Cum. Fault |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | `T3` | `∅` | `{C1}` | 14 | 3 | 17 | 17 | 0.14 |
| 2 | `T4` | `{C1}` | `{C2}` | 14 | 12 | 26 | 43 | 0.40 |
| 3 | `T2` | `{C2}` | `{C1}` | 14 | 3 | 17 | 60 | 0.61 |
| 4 | `T5` | `{C1}` | `{C2, C3}` | 24 | 6 | 30 | 90 | 0.77 |
| 5 | `T1` | `{C2, C3}` | `{C1}` | 14 | 3 | 17 | **107** | **1.00** |

### Approach 2: Traditional Cost-Unaware TCP — Fault-Only Greedy (`T4 -> T1 -> T2 -> T5 -> T3`)
Sorted strictly by $F(T_i)$ descending ($0.26 > 0.23 > 0.21 > 0.16 > 0.14$):

| Step | Test | Active Before $A(T_{i-1})$ | New Setup $A(T_i) \setminus A(T_{i-1})$ | Setup Cost | $R(T_i)$ | Step Cost | Cum. Time | Cum. Fault |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | `T4` | `∅` | `{C2}` | 14 | 12 | 26 | 26 | 0.26 |
| 2 | `T1` | `{C2}` | `{C1}` | 14 | 3 | 17 | 43 | 0.49 |
| 3 | `T2` | `{C1}` | `∅` | 0 | 3 | 3 | 46 | 0.70 |
| 4 | `T5` | `{C1}` | `{C2, C3}` | 24 | 6 | 30 | 76 | 0.86 |
| 5 | `T3` | `{C2, C3}` | `{C1}` | 14 | 3 | 17 | **93** | **1.00** |

### Approach 3: Proposed Cost-Aware TCP — Component Sharing (`T1 -> T2 -> T3 -> T4 -> T5`)
Groups compatible `C1` tests first (in descending fault order) and transitions smoothly from `C2` (`T4`) to `{C2, C3}` (`T5`):

| Step | Test | Active Before $A(T_{i-1})$ | New Setup $A(T_i) \setminus A(T_{i-1})$ | Setup Cost | $R(T_i)$ | Step Cost | Cum. Time | Cum. Fault |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | `T1` | `∅` | `{C1}` | 14 | 3 | 17 | 17 | 0.23 |
| 2 | `T2` | `{C1}` | `∅` | 0 | 3 | 3 | 20 | 0.44 |
| 3 | `T3` | `{C1}` | `∅` | 0 | 3 | 3 | 23 | 0.58 |
| 4 | `T4` | `{C1}` | `{C2}` | 14 | 12 | 26 | 49 | 0.84 |
| 5 | `T5` | `{C2}` | `{C3}` (`C2` reused!) | 10 | 6 | 16 | **65** | **1.00** |

---

## 3. Summary Comparison (Replacement for Table 3)

> **Scope convention (`DEC-07` / `ISS-03`):** Each approach below is a complete five-test permutation; no ordering is shortened to fit a budget. The 25%, 50%, and 75% budgets are post-prioritization cutoffs computed from Approach 1's unoptimized makespan of 107 min: 26.75, 53.50, and 80.25 min. `APFDc` covers the full permutation, while `Faults@Budget` reports only fault potential whose full step cost completes by the cutoff.

Using weighted cost-cognizant $\text{APFD}_c$:
$$\text{APFD}_c(L) = \frac{\sum_{i=1}^{n} F(T_i) \left( \sum_{k=i}^{n} c_k - \frac{1}{2} c_i \right)}{\text{TotalTime}(L) \cdot \sum_{i=1}^{n} F(T_i)}$$
where $c_i = \text{Cost}(T_i)$ in sequence $L$.

| Metric | Approach 1: Baseline (Unprioritized) | Approach 2: Fault-Only (Cost-Unaware) | Approach 3: Cost-Aware (Component Sharing) | Approach 3 Improvement vs. Approach 2 |
| :--- | :---: | :---: | :---: | :---: |
| **Sequence** | `T3 → T4 → T2 → T5 → T1` | `T4 → T1 → T2 → T5 → T3` | `T1 → T2 → T3 → T4 → T5` | — |
| **Total Makespan (min)** | 107 | 93 | **65** | **−28 min (−30.1%)** |
| **$\text{APFD}_c$** | 0.4910 | 0.5457 | **0.5795** | **+0.0338 (+6.2%)** |
| **Tests Completed ($\le 30\text{ min}$)** | `['T3']` (1 test, 17 min) | `['T4']` (1 test, 26 min) | **`['T1', 'T2', 'T3']` (3 tests, 23 min)** | **3× tests in less time** |
| **Faults Detected ($\le 30\text{ min}$)** | 0.14 (14%) | 0.26 (26%) | **0.58 (58%)** | **+0.32 (+2.23×)** |

---

## 4. Key Takeaways for Chapter 4.3 & Viva Defense
1. **Strict Dominance Across All Evaluation Criteria:** Approach 3 achieves the **global minimum makespan** (`65 min`), the **highest $\text{APFD}_c$** (`0.5795`) among all sequences that achieve that minimum, and **more than double** the fault detection within a 30-minute time budget (`0.58` vs. `0.26`) compared to traditional fault-only prioritization.
2. **Double Reuse Mechanism:** Approach 3 eliminates redundant setups in two places:
   - Clustering `{T1, T2, T3}` avoids re-mounting `C1` (saving `2 × 14 = 28 min` of setup transitions).
   - Ordering `T4 → T5` reuses `C2` across `T4` (`{C2}`) and `T5` (`{C2, C3}`), saving an additional `14 min`.
3. **Pareto Trade-Off Motivates Bi-Objective Optimization:** Exhaustive enumeration of all $5! = 120$ permutations reveals a genuine Pareto front between makespan and $\text{APFD}_c$:

   | Pareto-Optimal Sequence | Makespan (min) | $\text{APFD}_c$ | Character |
   | :--- | :---: | :---: | :--- |
   | `T1 → T2 → T3 → T4 → T5` **(Approach 3)** | **65** | **0.5795** | Min makespan; best $\text{APFD}_c$ at that makespan |
   | `T1 → T2 → T4 → T5 → T3` | 79 | 0.5832 | Trade-off compromise |
   | `T1 → T2 → T4 → T3 → T5` | 93 | 0.6287 | Max $\text{APFD}_c$; interleaves `T4` before `T3` |

   - The highest-$\text{APFD}_c$ sequence (`0.6287`) inflates makespan from `65` to `93 min` (+43%) by breaking the `C1` cluster to run the high-fault `T4` earlier. This illustrates why Cost-Aware NSGA-II must jointly optimize **both** objectives — selecting from the Pareto front based on the practitioner's time-budget constraints — rather than optimizing either in isolation.
   - **24 sequences** achieve the global minimum makespan of `65 min`. Among these, Approach 3 (`T1 → T2 → T3 → T4 → T5`) achieves the **best** $\text{APFD}_c$ (`0.5795`), by ordering the `C1` cluster internally by descending fault potential ($0.23 > 0.21 > 0.14$).

## 5. Computational Verification

All numerical values in Sections 2–4 have been independently verified by:
1. **Exhaustive Python enumeration** of all $5! = 120$ permutations, confirming `65 min` as the global minimum makespan and Approach 3 as Pareto-optimal.
2. **42 pytest assertions** in [`tests/test_analytical_proof.py`](../tests/test_analytical_proof.py) covering:
   - Step costs, cumulative times, and cumulative faults for all three approaches
   - $\text{APFD}_c$ values (4 decimal places) and Faults@Budget (30 min)
   - Strict dominance of Approach 3 over Approaches 1 and 2 on all metrics
   - Pareto-optimality: no sequence dominates Approach 3 on (makespan, $\text{APFD}_c$)
   - Approach 3 is the best-$\text{APFD}_c$ sequence among the 24 that achieve minimum makespan
   - Cost model edge cases (single test, identical components, disjoint, superset, subset transitions)
