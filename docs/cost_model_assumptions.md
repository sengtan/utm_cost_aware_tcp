# Cost Model Assumptions & Worked Examples (`ISS-02` / `DEC-03`)

This reference documents the physical bench-state assumption behind **Eq. (4.1)–(4.3)** and provides worked numerical examples suitable for **Chapter 4 (Methodology)** and **Viva Defense Q&A**.

---

## 1. Physical Bench-State Assumption: Exclusive Active-Rig Isolation

Under **Eq. (4.2)**:

$$\text{Cost}(T_1) = \sum_{c \in A(T_1)} S(c) + R(T_1)$$
$$\text{Cost}(T_i) = \sum_{c \in (A(T_i) \setminus A(T_{i-1}))} S(c) + R(T_i) \quad (i \ge 2)$$

- **Active state at step $i$:** Only the component set $A(T_{i-1})$ required by the immediately preceding test remains mounted/active on the hardware rig.
- **Unused components ($A(T_{i-1}) \setminus A(T_i)$):** Cleared/disconnected on transition to guarantee **clean-state, interference-free test isolation** (preventing port contention, power/thermal bleed, stale firmware state, or electromagnetic interference across unrelated tests).
- **Shared components ($A(T_i) \cap A(T_{i-1})$):** Remain mounted/configured and incur **zero** incremental setup cost.
- **Fixed per-test runtime ($R(T_i)$):** Defined as $R(T_i) = E(T_i) + \rho(T_i)$, where $E(T_i)$ is the test execution duration and $\rho(T_i) \ge 0$ is mandatory, non-shareable per-test reset/cleanup overhead (e.g., DUT reboot, buffer flush, log capture).

### Why Not a Persistent Bench Cache ($\bigcup_{j=1}^{i-1} A(T_j)$)?
If every component stayed mounted permanently across the entire suite once configured, each component $c$ would be set up at most once regardless of test order. Consequently, total setup time $\sum_{c \in \bigcup A(T_i)} S(c)$ would be **invariant across all full-suite permutations**, making total makespan minimization (RO2) degenerate. Exclusive active-rig isolation reflects realistic single-bench hardware hygiene while keeping total makespan genuinely sequence-dependent.

---

## 2. Worked Comparison: Folded Teardown (A1) vs. Explicit Teardown (A2)

Both **A1** and **A2** enforce the exact same physical bench behavior (unused components from $T_{i-1}$ are cleared before $T_i$ starts; immediate reuse incurs zero setup and zero teardown). They differ only in **cost accounting**:

- **A1 (Selected — Folded Teardown):** Uses Eq. (4.2) directly; $S(c)$ represents the net configuration lifecycle cost (setup + amortized teardown) when bringing component $c$ onto the rig.
- **A2 (Alternative — Explicit Separate Teardown $D(c)$):**
  $$\text{Cost}_{\text{A2}}(T_i) = \sum_{c \in (A(T_i) \setminus A(T_{i-1}))} S(c) + \sum_{c \in (A(T_{i-1}) \setminus A(T_i))} D(c) + R(T_i)$$
  plus optional end-of-suite teardown $\sum_{c \in A(T_k)} D(c)$.

### Numerical Example
Suppose two hardware setups (`Cable A`, `Cable B`) each have:
- Physical setup time: $S = 10\text{ min}$
- Physical teardown time: $D = 2\text{ min}$
- Folded A1 transition weight: $S' = S + D = 12\text{ min}$
- Test execution time: $R(T_i) = 5\text{ min}$ for all tests

Tests: $T_1$ needs `{Cable A}`, $T_2$ needs `{Cable B}`, $T_3$ needs `{Cable A}`.

#### Case 1: Poor (Ungrouped) Sequence $T_1 \rightarrow T_2 \rightarrow T_3$

| Step | Test (Setup) | A2 Breakdown (`S=10, D=2, R=5`) | A2 Clock | A1 Breakdown (`S'=12, R=5`) | A1 Clock |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | $T_1$ (`A`) | Plug A (`10`) + Run (`5`) = **15** | 15 min | Mount A (`12`) + Run (`5`) = **17** | 17 min |
| 2 | $T_2$ (`B`) | Unplug A (`2`) + Plug B (`10`) + Run (`5`) = **17** | 32 min | Mount B (`12`) + Run (`5`) = **17** | 34 min |
| 3 | $T_3$ (`A`) | Unplug B (`2`) + Plug A (`10`) + Run (`5`) = **17** | 49 min | Mount A (`12`) + Run (`5`) = **17** | 51 min |
| End | *(Cleanup)* | Unplug A (`2`) = **2** | **51 min** | *(Already folded into $S'$)* | **51 min** |

#### Case 2: Optimized (Grouped) Sequence $T_1 \rightarrow T_3 \rightarrow T_2$

| Step | Test (Setup) | A2 Breakdown (`S=10, D=2, R=5`) | A2 Clock | A1 Breakdown (`S'=12, R=5`) | A1 Clock |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | $T_1$ (`A`) | Plug A (`10`) + Run (`5`) = **15** | 15 min | Mount A (`12`) + Run (`5`) = **17** | 17 min |
| 2 | $T_3$ (`A`) | A stays plugged (`0`) + Run (`5`) = **5** | 20 min | A stays mounted (`0`) + Run (`5`) = **5** | 22 min |
| 3 | $T_2$ (`B`) | Unplug A (`2`) + Plug B (`10`) + Run (`5`) = **17** | 37 min | Mount B (`12`) + Run (`5`) = **17** | 39 min |
| End | *(Cleanup)* | Unplug B (`2`) = **2** | **39 min** | *(Already folded into $S'$)* | **39 min** |

### Why A1 Was Chosen Over A2 (Viva & Paper Justification)
1. **Makespan & Optimal Ordering Equivalence:** Whenever the bench starts and ends clean, every setup of component $c$ is paired with exactly one teardown of $c$. Thus, total suite makespan under A2 equals total makespan under A1 with $S'(c) = S(c) + D(c)$ (**51 min** ungrouped, **39 min** grouped in both models). The optimal test sequence is identical.
2. **Avoids Unmeasured Synthetic Parameters:** Public benchmarks (`Westermo`, `ABB Robotics`) do not record component-level setup times, let alone separate teardown ratios $D(c)/S(c)$. Folding teardown into $S(c)$ prevents introducing an arbitrary second synthetic parameter that cannot be grounded in public logs.
3. **Preserves Clean Analytical Formulation:** Keeps Eq. (4.1)–(4.3) concise and consistent across Chapter 4 and `src/cost_model.py`. *(Engineering note: `src/cost_model.py` may optionally accept `teardown_costs` defaulting to `0` if an auxiliary sensitivity check is ever desired, while A1 remains the canonical model.)*

---

## 3. Worked Example: Retests & Cost-Aware vs. Cost-Unaware Prioritization

Consider a test $T_1$ requiring `Cable A` ($S' = 12\text{ min}$, $R = 5\text{ min}$), a retest or second run $T_1'$ on the same `Cable A` setup ($R = 5\text{ min}$), and an unrelated test $T_2$ requiring `Cable B` ($S' = 12\text{ min}$, $R = 5\text{ min}$).

### A. Static Suite Containing Repeated / Same-Setup Tests ($T_1, T_1', T_2$)

1. **Cost-Unaware Prioritization (No Sharing / Fault-Only Ordering):**
   - Suppose fault-history or naive ordering places $T_2$ between $T_1$ and $T_1'$: **$T_1 \rightarrow T_2 \rightarrow T_1'$**.
   - **What happens:**
     - $T_1$: Mount `Cable A` (`12`) + Run (`5`) = **17 min**
     - $T_2$: Tear down `Cable A`, mount `Cable B` (`12`) + Run (`5`) = **17 min**
     - $T_1'$: Tear down `Cable B`, **re-mount `Cable A` (`12`)** + Run (`5`) = **17 min**
   - **Total Makespan:** **51 min** (paid `Cable A` reconfiguration twice = `24 min` wasted on `A`).
   - *(Note: Traditional cost-unaware baselines also assume no sharing at all, estimating every test independently as $S'(A(T_i)) + R(T_i) = 17\text{ min}$, so they see zero incentive to keep $T_1'$ adjacent to $T_1$.)*

2. **Cost-Aware Prioritization (NSGA-II with Eq. 4.2):**
   - Cost-aware optimization recognizes $A(T_1') \setminus A(T_1) = \emptyset$ and groups compatible tests: **$T_1 \rightarrow T_1' \rightarrow T_2$**.
   - **What happens:**
     - $T_1$: Mount `Cable A` (`12`) + Run (`5`) = **17 min**
     - $T_1'$: `Cable A` is already mounted (`0`) + Run (`5`) = **5 min**
     - $T_2$: Mount `Cable B` (`12`) + Run (`5`) = **17 min**
   - **Total Makespan:** **39 min** — saving **12 min (23.5%)** by avoiding redundant teardown and re-setup of `Cable A`.

> **Key takeaway for `A2` readers too:** Even if tracked explicitly as `Setup = 10`, `Run = 5`, `Teardown = 2`, the `Cable A` block ($T_1 \rightarrow T_1'$) takes `10 + 5 + 5 + 2 = 22 min` when grouped, versus `(10 + 5 + 2) + (10 + 5 + 2) = 34 min` when separated by $T_2$—the exact same **12 min** saving.

### B. Online / Dynamic Retries on Failure (Scope Boundary Note)
- While static TCP (`ISS-03`) prioritizes a fixed suite permutation before execution, **A1 also explains the efficiency of immediate runtime retries**: if $T_1$ fails mid-run and the engineer/harness immediately re-runs $T_1$ before advancing to $T_2$, `Cable A` remains mounted, so each retry costs only $R(T_1) = 5\text{ min}$ rather than $S'(A) + R(T_1) = 17\text{ min}$.
- Conversely, deferring retries until the end of the suite (after `Cable A` has been torn down for later tests) re-incurs the full `12 min` setup+teardown penalty.
