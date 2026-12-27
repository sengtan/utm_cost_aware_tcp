# CHAPTER 4

# PROPOSED WORK

> **Document Purpose:** Concise, plain-language Chapter 4 draft (`4.1` and `4.2` only) written in the author's natural, direct explanatory style from Chapters 1 to 3 (`DEC-13`: Westermo + setup-model augments only). Technical terms are explicitly introduced and defined before use, duplication with Chapter 3 is kept minimal, and all verified equations, tables, and preliminary Westermo results are preserved.

---

## 4.1 Introduction

This chapter presents the proposed cost-aware test case prioritization system that puts the six-phase methodology from CHAPTER 3 into practice. Earlier, CHAPTER 3 explained the overall research framework, how the Westermo dataset is prepared, and how the algorithms will be tested and compared. In this chapter, the focus shifts to how the proposed system actually works on the inside, covering the common black-box data format, the sequence-dependent setup cost equations, and the adapted NSGA-II prioritization design. This chapter also checks the math step by step on a small controlled example before reporting early results from the real Westermo dataset.

Because this dissertation is carried out across two semesters, the scope of this chapter covers Section 4.1 and Section 4.2 only. Section 4.2 walks through the proposed design from data preparation to test ordering, proves how the setup-cost model behaves on a five-test example, and summarizes the preliminary experimental results obtained so far. More extensive algorithm tuning, testing a single deployable candidate selection rule, expanded result analysis, and final conclusions will be completed in the next semester.

---

## 4.2 Proposed Work

Section 4.2 explains the proposed cost-aware prioritization framework in six parts. Subsections 4.2.1 to 4.2.4 describe how raw test logs are converted into a standard input format, how setup times are calculated, how the NSGA-II optimizer searches for better test orders, and how the full execution and evaluation workflow runs without leaking future data. Subsections 4.2.5 and 4.2.6 then show a worked five-test proof, early Westermo results, and the main improvements planned for next semester.

---

### 4.2.1 Unified Data Pipeline and Black-Box Schema

Before any prioritization algorithm can reorder a test suite, raw industrial test logs must be cleaned and converted into one consistent format. Figure 2 shows how the proposed pipeline takes nightly main-branch logs from the Westermo dataset and turns them into structured inputs for the cost model and prioritization algorithms. Because this process relies only on recorded execution metadata, past pass or fail history, and structured configuration fields, it stays strictly black-box and does not require access to source code or natural language processing.

```mermaid
flowchart LR
    B1["Westermo Logs<br/>(N + M, sys_profile, cfg_signature)"] --> NORM["Deterministic Schema<br/>Normalization"]
    NORM --> SCHEMA["Unified Test Record<br/>(test_id, A(Ti), R(Ti), p(Ti), S(c))"]
    SCHEMA --> COST["Sequence-Dependent Cost Model<br/>Eq. (4.1) to Eq. (4.3), A1"]
    COST --> OPT["Cost-Aware NSGA-II<br/>and 5 Baselines"]
    OPT --> EVAL["Prior-Only Selection and<br/>Post-Hoc Realized Scoring"]
```

**Figure 2: Unified Black-Box Data and Prioritization Architecture**

After cleaning, each valid test case is stored in a standard four-part format called a unified test record, written as `(test_id, A(T_i), R(T_i), p(T_i))`, together with a component setup cost map $S(c)$. From here onwards, these five pieces form the black-box input schema summarized in Table 11. In simple terms, `test_id` is the unique label for a test instance in a session, $A(T_i)$ is the set of hardware or configuration components that the test needs, and $R(T_i)$ is the fixed time needed to run the test itself. Next, $p(T_i)$ is the estimated chance that the test will fail based on older runs (referred to from here onwards as fault potential), while $S(c)$ stores the setup time cost for each hardware component $c$.

**Table 11: Unified Black-Box Input Schema for the Augmented Westermo Pipeline**

| Schema Field | Symbol | Westermo Mapping | Optimization vs. Evaluation Role |
| --- | --- | --- | --- |
| Test identifier | `test_id` | Deduplicated final valid `(tid, parameters)` instance per session | Shared across optimization and evaluation |
| Required setup components | $A(T_i)$ | Source-prefixed `wordNNNN` path tokens, physical rig identifier (`system`), and configuration `parameters` | Derived from structured session metadata |
| Fixed per-test runtime | $R(T_i)$ | Prior-only median `oduration` fallback (optimization), realized `oduration` (evaluation) | Strictly separated between prior and target |
| Fault potential | $p(T_i)$ | Prior-only failure rate fallback (`exact`, `tid`, `rig/rel`) | Prior-only input (optimization), realized `result = 1` (evaluation) |
| Component setup cost map | $S(c)$ | Prior-calibrated equal per-component weight (`0.2x`, `1.0x`, `5.0x` suites) | Calibrated strictly from prior predicted runtimes |

To fill in these fields cleanly, the pipeline follows the exact Westermo preparation steps described earlier in Section 3.5, including nightly main-branch filtering, retrospective final-valid-run deduplication, deriving `cfg_signature` and `sys_profile`, estimating past values through the three-level fallback, and calibrating setup costs at `0.2x`, `1.0x`, and `5.0x`. One important rule throughout this pipeline is preventing target leakage, which from here onwards means accidentally letting a prioritization algorithm see the real outcomes or real runtimes of the session it is trying to order. Keeping past estimates strictly separate from real target results makes sure the evaluation stays realistic.

---

### 4.2.2 Sequence-Dependent Hardware Setup Cost Model

To measure how changing the test order changes total testing time, let $L = (T_1, T_2, \ldots, T_k)$ represent a full ordering (referred to from here onwards as a complete permutation) of all $k$ unique valid tests in a session. Each test case $T_i$ needs a set of setup components $A(T_i)$ and has a fixed per-test runtime $R(T_i)$, which combines the test's own execution time and any mandatory per-test reset that cannot be shared across tests. Each setup component $c$ also has a non-negative net setup lifecycle cost $S(c) \ge 0$.

In this study, hardware test bench transitions follow a rule called Exclusive Active-Rig Isolation with Folded Teardown, referred to from here onwards as assumption `A1`. Under `A1`, the test rig starts completely empty before the first test $T_1$ begins. Because nothing is set up yet, every component needed by $T_1$ has to be configured from scratch, which gives the first-step cost in Equation `(4.1)`:

$$\text{Cost}(T_1) = \sum_{c \in A(T_1)} S(c) + R(T_1) \tag{4.1}$$

For every test $T_i$ after the first one ($i \ge 2$), any component that was already set up for the immediately preceding test $T_{i-1}$ stays mounted and costs zero extra setup time. Any component from $T_{i-1}$ that is no longer needed ($A(T_{i-1}) \setminus A(T_i)$) is cleared during the switch, so only the newly needed components ($A(T_i) \setminus A(T_{i-1})$) add setup time, as shown in Equation `(4.2)`:

$$\text{Cost}(T_i) = \sum_{c \in (A(T_i) \setminus A(T_{i-1}))} S(c) + R(T_i), \quad i \ge 2 \tag{4.2}$$

Adding the first-step cost and all following step costs together gives the total time needed to run the full test schedule $L$. From here onwards, this sequence-dependent total testing time is referred to as makespan, written as $\text{TotalTime}(L)$ in Equation `(4.3)`:

$$\text{TotalTime}(L) = \text{Cost}(T_1) + \sum_{i=2}^{k} \text{Cost}(T_i) \tag{4.3}$$

Saving setup time alone is not enough if failing tests are pushed to the end of the run. To measure how fast a schedule uncovers faults relative to the time spent so far, this study uses the sequence-aware cost-cognizant Average Percentage of Faults Detected, referred to from here onwards as $\text{APFD}_c$, shown in Equation `(4.4)`:

$$\text{APFD}_c(L) = \frac{\sum_{i=1}^{k} F(T_i) \left( \sum_{j=i}^{k} c_j - \frac{1}{2} c_i \right)}{\text{TotalTime}(L) \cdot \sum_{i=1}^{k} F(T_i)} \tag{4.4}$$

Equation `(4.4)` works in four simple steps. First, $c_i = \text{Cost}(T_i)$ is the step time cost of the test at position $i$, and $F(T_i)$ is the fault weight of test $T_i$ (using the prior-estimated fault potential $p(T_i)$ during optimization and selection, and the actual `1` or `0` failure outcome during final grading). Second, the bracketed part $\sum_{j=i}^{k} c_j - \frac{1}{2} c_i$ calculates how much testing time still remains from the midpoint of test $T_i$ until the end of the schedule, so tests placed earlier get a larger time weight. Third, multiplying that remaining time by $F(T_i)$ and adding it up across all $k$ tests gives a higher total when faults are found earlier. Finally, dividing by $\text{TotalTime}(L) \cdot \sum_{i=1}^{k} F(T_i)$ scales the final score into a `0` to `1` range, where higher values mean faster fault detection.

Assumption `A1` clears unused components after each test instead of keeping every component mounted earlier in the session ($\bigcup_{j=1}^{i-1} A(T_j)$, known as a persistent union cache). If every component stayed connected forever, each component would only ever be set up once in any order, meaning test order would no longer affect total setup time at all. Clearing unused components also matches real single-rig hardware testing, where leaving unused cables, firmware states, or fixtures active can cause port conflicts or electrical interference. In addition, because the rig starts clean before $T_1$ and returns to a clean state after $T_k$, folding teardown into $S(c)$ as noted in Section 3.4 produces the exact same total makespan and optimal test orderings without adding an unmeasured teardown variable. All four equations are implemented in Python and checked with automated unit tests.

---

### 4.2.3 Cost-Aware NSGA-II Algorithm Design

Building on the NSGA-II configuration, heuristic seeding, repair, and duplicate elimination steps described earlier in Section 3.4 and Table 9, the main adaptation in `cost-aware-nsga2` is how each candidate schedule $L$ is scored during search. Instead of using the static standalone setup sum $\sum_{c \in A(T_i)} S(c) + R(T_i)$ assumed by `cost-unaware-nsga2`, each fitness evaluation computes the bi-objective vector $(\text{TotalTime}(L), -\text{APFD}_c(L))$ directly from Equations `(4.1)` to `(4.4)` using prior-history estimates. This allows the optimizer to reward grouping compatible hardware setups together while still pushing risky tests forward to form a Pareto front of trade-off schedules. The chosen variation operators also support this sequence-dependent structure. Order Crossover (`OX`) copies a continuous block of tests from one parent before filling the remaining slots from the second parent, keeping existing shared-component groups intact. Inversion mutation reverses a selected sub-segment, letting the search test new transitions at the edges of a block without breaking the shared setups inside it.

---

### 4.2.4 Overall Prioritization and Evaluation Flow

Figure 3 shows the seven-step workflow used to run and evaluate each chronological Westermo session from start to finish.

```mermaid
flowchart TD
    S1["Step 1: Load Prior History<br/>Same (system, rel), strictly before target start"] --> S2["Step 2: Build Unified Test Inputs<br/>A(Ti), prior R(Ti), prior p(Ti), calibrated S(c)"]
    S2 --> S3["Step 3: Generate Initial Population<br/>unoptimized, setup-greedy, fault-greedy + random"]
    S3 --> S4["Step 4: Evolve with Cost-Aware NSGA-II<br/>OX (0.9), Inversion (1/N), Repair, Dedup"]
    S4 --> S5["Step 5: Extract Prior Pareto Front<br/>Non-dominated (Predicted Makespan, -Predicted APFDc)"]
    S5 --> S6["Step 6: Prior-Only Candidate Selection<br/>Endpoints, Geometric Knee, or Nearest-Ideal"]
    S6 --> S7["Step 7: Post-Selection Realized Evaluation<br/>Observed Makespan, APFDc, Recall@25%/50%/75%"]
```

**Figure 3: Overall Cost-Aware NSGA-II Execution and Selection Flow**

To prevent target leakage, the workflow draws a strict wall between pre-execution scheduling in Steps 1 to 6 and final grading in Step 7. In Steps 1 to 5, the system loads only past completed runs from the same rig and release, builds the unified test inputs, evolves the heuristic-seeded population with Equations `(4.1)` to `(4.4)`, and extracts the prior Pareto front. In Step 6, a candidate schedule is picked from that front using predicted values only (called prior-only candidate selection). This study examines both objective extremes (minimum predicted makespan and maximum predicted $\text{APFD}_c$) and two balanced compromise rules defined in Section 3.5: `geometric-knee`, which picks the sharpest bend on the normalized trade-off curve, and `nearest-ideal`, which picks the schedule closest to the ideal `(0, 1)` corner. These rules serve as separate analytical criteria rather than one fixed operational policy yet. Only in Step 7 is the chosen schedule graded on the actual target durations and failure outcomes to compute realized makespan, realized $\text{APFD}_c$, and post-hoc `Recall@Budget` (the share of real failures caught within `25%`, `50%`, or `75%` of the unoptimized baseline time, counting a test only if it finishes completely inside the budget, known as the complete-step fit rule).

---

### 4.2.5 Analytical Verification and Small-Suite Proof

Before looking at real industrial logs, a small five-test example (`T1` to `T5`) is used to verify Equations `(4.1)` to `(4.4)` by hand and show clearly how setup sharing changes the best test order. The example uses three generic hardware rig components with net setup lifecycle costs $S(c)$ under assumption `A1`: an interface fixture (`C1 = 14 min`), a programmable power and load bank (`C2 = 14 min`), and a thermal chamber (`C3 = 10 min`). As listed in Table 12, tests `T1`, `T2`, and `T3` all share component `C1` and run quickly (`3 min` each). Meanwhile, `T4` has the highest single fault potential (`0.26`) on component `C2`, and `T5` (`{C2, C3}`, `0.16`) has a slightly higher fault potential than `T3` (`0.14`). Running all five tests independently with no component sharing takes `107 min` (`27 min` fixed runtime plus `80 min` standalone setup) across a normalized fault total of `1.00`.

**Table 12: Analytical Verification Test Suite (`N = 5`)**

| Test ID | Required Components $A(T_i)$ | Fixed Runtime $R(T_i)$ (min) | Standalone Cost (min) | Normalized Fault Potential $F(T_i)$ |
| :---: | :--- | :---: | :---: | :---: |
| `T1` | `{C1}` | 3 | 17 | 0.23 |
| `T2` | `{C1}` | 3 | 17 | 0.21 |
| `T3` | `{C1}` | 3 | 17 | 0.14 |
| `T4` | `{C2}` | 12 | 26 | 0.26 |
| `T5` | `{C2, C3}` | 6 | 30 | 0.16 |
| **Total** | **3 components** | **27** | **107** | **1.00** |

Three ordering approaches are tested on this five-test suite using Equations `(4.1)` to `(4.4)`:

1. **Approach 1 (Unprioritized, `T3 -> T4 -> T2 -> T5 -> T1`):** Every adjacent pair switches between completely different component sets, so zero setups are reused. This order needs the full `107 min` makespan and gives $\text{APFD}_c = 0.4910$.
2. **Approach 2 (Fault-Only, `T4 -> T1 -> T2 -> T5 -> T3`):** Tests are sorted strictly from highest to lowest fault potential. Although `T2` reuses `C1` after `T1`, placing `T5` ahead of `T3` forces `C1` to be cleared and then set up all over again for `T3` at the end, resulting in a `93 min` makespan and $\text{APFD}_c = 0.5457$.
3. **Approach 3 (Cost-Aware, `T1 -> T2 -> T3 -> T4 -> T5`):** All three `C1` tests run back-to-back in descending fault order, saving `28 min` of repeated `C1` setup. Then `T4` sets up `C2` and keeps it active for `T5`, saving another `14 min`. Total makespan drops to `65 min` and $\text{APFD}_c$ rises to `0.5795`.

Table 13 compares all three schedules side by side. Approach 3 beats both baselines on every metric. Compared with fault-only sorting, it cuts total makespan by `28 min` (`-30.1%`) while also raising $\text{APFD}_c$ by `+0.0338` (`+6.2%`). Under a `30 min` time cutoff with the complete-step fit rule, reusing `C1` lets Approach 3 finish three tests in `23 min` (`0.58` fault detection), whereas Approach 2 finishes only one test in `26 min` (`0.26` fault detection). That is `2.23x` more fault detection in less time, and the same lead holds at the standard `25%`, `50%`, and `75%` post-hoc budgets of Approach 1's `107 min` makespan.

**Table 13: Analytical Proof Comparison Across Three Approaches**

| Metric | Approach 1 (Unprioritized) | Approach 2 (Fault-Only) | Approach 3 (Cost-Aware) | Approach 3 vs. Approach 2 |
| :--- | :---: | :---: | :---: | :---: |
| Sequence | `T3 -> T4 -> T2 -> T5 -> T1` | `T4 -> T1 -> T2 -> T5 -> T3` | `T1 -> T2 -> T3 -> T4 -> T5` | Clustered `C1` and `C2` reuse |
| Total Makespan (min) | 107 | 93 | 65 | `-28 min` (`-30.1%`) |
| `APFDc` | 0.4910 | 0.5457 | 0.5795 | `+0.0338` (`+6.2%`) |
| Tests completed ($\le 30\text{ min}$) | `['T3']` (1 test, 17 min) | `['T4']` (1 test, 26 min) | `['T1', 'T2', 'T3']` (3 tests, 23 min) | `3x` tests in less time |
| Faults detected ($\le 30\text{ min}$) | 0.14 (14%) | 0.26 (26%) | 0.58 (58%) | `+0.32` (`2.23x` detection) |

Checking all $5! = 120$ possible test orders confirms that `65 min` is the true shortest possible makespan and uncovers three unbeatable trade-off schedules on the exact Pareto front, shown in Table 14. Exactly `24` orders tie at `65 min`, and Approach 3 gets the highest $\text{APFD}_c$ (`0.5795`) among all `24`. Pushing $\text{APFD}_c$ even higher to `0.6287` is possible, but it splits the `C1` group and makes the suite `43%` slower (`93 min`). This simple check shows why chasing only one goal is not enough and why a multi-objective optimizer like NSGA-II is needed. All math and edge cases in this proof are verified by automated unit tests.

**Table 14: Exhaustive 120-Permutation Pareto Front for the Five-Test Suite**

| Pareto-Optimal Sequence | Makespan (min) | `APFDc` | Trade-Off Role |
| :--- | :---: | :---: | :--- |
| `T1 -> T2 -> T3 -> T4 -> T5` (Approach 3) | 65 | 0.5795 | Shortest makespan with highest `APFDc` among 24 tied orders |
| `T1 -> T2 -> T4 -> T5 -> T3` | 79 | 0.5832 | Middle compromise point |
| `T1 -> T2 -> T4 -> T3 -> T5` | 93 | 0.6287 | Highest `APFDc` extreme (`+43%` makespan from splitting `C1`) |

---

### 4.2.5 Preliminary Empirical Findings and Expected Outcomes

To evaluate the proposed framework on real industrial logs before next semester's extended tuning, the Chapter 3 pipeline was executed in Python on the 45 chronological Westermo nightly main-branch sessions across low (0.2x), medium (1.0x), and high (5.0x) setup-cost regimes over 10 fixed seeds (1,350 runs per stochastic method, 56 to 398 tests per session). All six approaches were tested together, keeping both `unoptimized` (Westermo's recorded order, which already groups some related tests) and `random` (an uninformed lower bound with zero setup reuse or fault awareness). Before comparing prioritization performance across all six approaches, a runtime feasibility check was conducted on `cost-aware-nsga2` to confirm that optimization would not consume hours before nightly testing can begin. This check focused on `cost-aware-nsga2` because it is the most compute-intensive method among the six and is expected to take the longest. Across all 1,350 runs, it averaged 0.4289 seconds with a maximum of 1.1692 seconds per schedule, confirming that it is practical for real nightly sessions and leaves ample room to scale up the NSGA-II budget (for example, from 20 by 20 to 50 by 50 or higher) next semester.

**[Keep your updated Table 17 here: Preliminary Westermo Prior-Only Selection Summary (45 Sessions, 1350 Runs), now including `random`, `cost-unaware-nsga2`, and the four renamed `cost-aware-nsga2` rows]**

**[Insert Figure 3 here: `thesis/ch4_westermo_tradeoff_summary.png`, Trade-Off Map Across All 6 Approaches for 3 Setup Regimes]**

**[Insert Figure 4 here: `thesis/ch4_pareto_selection_example.png`, Real Westermo Pareto Front & Four Selection Rules]**

Executing all six algorithms produces Table 17, which reports realized normalized makespan (n = 450 per regime) and realized APFDc (n = 400 across the 40 sessions with failures). Because `cost-aware-nsga2` outputs a Pareto front of trade-off schedules (3 to 20 schedules per run, median 12) instead of one fixed order, Table 17 lists the four prior-only selection rules recalled from Section 3.5. Specifically, `cost-aware-nsga2 (minimum makespan)` picks the fastest predicted schedule, `cost-aware-nsga2 (maximum APFDc)` picks the highest predicted early fault detection, `cost-aware-nsga2 (geometric-knee)` picks the sharpest bend on the normalized trade-off curve, and `cost-aware-nsga2 (nearest-ideal)` picks the schedule closest to the ideal corner (0, 1). In contrast, `cost-unaware-nsga2` appears as one pooled row because it ignores setup reuse (Equations 4.6 and 4.7), keeping static total time constant across permutations so its returned schedules cluster tightly instead of forming a wide makespan-versus-APFDc trade-off curve.

Figure 4 shows how these four selection rules work visually on a real Westermo Pareto front (`system64`, `jid2832`, high 5.0x regime, seed 47, 183 tests). Prior-predicted makespan and APFDc are scaled to [0, 1] (with actual predicted values on the top and right axes) so `minimum makespan` sits at (0, 0) and `maximum APFDc` sits at (1, 1). On this map, the dashed chord links both ends and the perpendicular line locates `geometric-knee` (makespan 1.003, APFDc 0.654) as the farthest point from the chord, where fault detection rises sharply for almost no extra time. Meanwhile, the star at (0, 1) marks the ideal point (fastest time and highest APFDc), and the dotted line locates `nearest-ideal` (makespan 1.045, APFDc 0.691) as the point with the shortest distance to that ideal corner.

Figure 3 maps mean normalized makespan against mean realized APFDc across all six approaches for the three setup regimes, where points closer to the top-left corner perform better (faster runs and earlier fault detection). Together with Table 17, three clear patterns stand out. First, ignoring setup sharing hurts badly as reconfiguration costs grow: `random` (1.1350 to 1.7311) and `cost-unaware-nsga2` (1.1178 to 1.6448) drift far right, whereas pooled `cost-aware-nsga2` stays within 1.0248 to 1.1026 and significantly cuts makespan against both on all 45/45 sessions in every regime (3,075 Holm-adjusted tests, alpha = 0.05) while beating both on APFDc across most eligible sessions. Second, single-objective greedy baselines struggle across changing setup regimes: `setup-greedy` is actually slower than Westermo's recorded order in the low regime (1.0242 versus 1.0000) and keeps APFDc near 0.50 in the high regime (0.5004), while `fault-greedy`'s time penalty more than quintuples from +6.1% (low) to +19.1% (medium) and +33.5% (high). Third, `cost-aware-nsga2 (nearest-ideal)` sits closest to the top-left ideal region across all three regimes (with `geometric-knee` right beside it), showing a clear trade-off where the curve rises steeply at first to capture 55% to 59% of `fault-greedy`'s APFDc gain (reaching 0.6578 to 0.6669 APFDc) while trading off only +1.9% to +7.0% extra time (21% to 31% of `fault-greedy`'s time penalty). Beyond that point, chasing more APFDc hits steep diminishing returns, where gaining the remaining 0.126 APFDc in the high regime costs an extra +26.5% testing time.

Because Westermo's recorded order already groups some related tests and this prototype used a lightweight 20 by 20 search budget (400 evaluations), pure makespan savings were clearest in the high regime (0.9554, beating `unoptimized` on 28/45 sessions) while low and medium minimum makespans remained close to 1.00 (0.9993 and 0.9884). Next semester will therefore extend this work in three focused steps. First, population size, generations, operators (OX versus PMX, inversion versus swap), and local transition refinement will be scaled up and tuned on larger sessions (N >= 100) to push makespan further below `unoptimized` and `setup-greedy`. Second, because `geometric-knee` and `nearest-ideal` agree on 47.1% of fronts (636/1,350), a single predeclared selection rule, such as a knee-guided or makespan-capped policy, will be validated on unseen chronological sessions so engineers receive one ready-to-run schedule. Third, the full bounded-horizon Recall@25%, Recall@50%, and Recall@75% breakdown (logged in these preliminary runs and already showing positive early-detection gains over `random` and `cost-unaware-nsga2`), along with full distribution plots, threats to validity, and final conclusions, will be completed in the extended Results and Discussion chapter.
