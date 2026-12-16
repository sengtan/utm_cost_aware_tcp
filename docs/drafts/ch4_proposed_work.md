# CHAPTER 4

# PROPOSED WORK

> **Document Purpose:** Working scaffold, outline, framework draft, pre-verified formulas/diagrams/tables, and section-by-section authoring instructions for **Chapter 4 (`4.1` and `4.2` only)**. A smaller/cheaper model can expand and polish each subsection safely without inventing numbers, reverting to old hearing-aid/NLP assumptions, or breaking UTM numbering.
> **Semester Scope Note:** This dissertation work continues next semester. Therefore, Chapter 4 is intentionally scoped up to **Section 4.1 (Introduction)** and **Section 4.2 (Proposed Work, Analytical Verification, Preliminary Findings, and Expected Outcomes)**. Full empirical synthesis, extended tuning, `Sections 4.3` to `4.5`, and `CHAPTER 5` are deferred to the next semester.

---

## Global Guardrails for Cheaper-Model Expansion

Paste these rules at the top of every prompt when finishing sections in Chapter 4:

1. **Source of Truth:** Only state numbers, formulas, dataset counts, algorithm settings, runtime measurements, and empirical findings explicitly given in this document or in the verified project files (`DECISIONS.md`, `docs/cost_model_assumptions.md`, `docs/analytical_proof_sec4_3.md`, `src/cost_model.py`, `src/cost_nsga2.py`, `src/metrics.py`, `results/westermo_exp04_prior_only/`, `results/westermo_exp04_prior_only_exp02/`, `results/exp05_pareto_knee/`). Never invent numbers or copy the outdated `TC1` to `TC5` (`[A, B, C, D, E]`) example from earlier drafts. Use Westermo and setup-model augments only (`DEC-13`), and do not reintroduce ABB or synthetic suites into Chapter 4.
2. **Scope Rules (`DEC-01` to `DEC-13`):**
   - **Pure Westermo + setup-model augments only (`DEC-13`):** Focus strictly on the Westermo Test Results Dataset (`45` nightly `N` + `M` sessions across `9` rigs, `sys_profile`, `cfg_signature`, and prior-calibrated `0.2x / 1.0x / 5.0x` setup-cost regimes). Never include ABB Robotics or synthetic testbed suites as active evaluation benchmarks in Chapter 4.
   - **No proprietary hearing-aid data or NLP (`DEC-01`, `DEC-09`):** Never mention hearing aids, Change Requests (CRs), firmware release rounds, Word/Excel precondition extraction, manual stopwatches, `"1 minute per test step"`, or NLP libraries.
   - **Exclusive active-rig bench state (`DEC-03` / `A1`):** Only the preceding test's required components $A(T_{i-1})$ remain active. Unused components $A(T_{i-1}) \setminus A(T_i)$ are cleared on transition. Teardown cost is folded into $S(c)$, and fixed per-test runtime is $R(T_i) = E(T_i) + \rho(T_i)$.
   - **Full permutations + post-hoc budgets (`DEC-07`, `DEC-08`):** Every prioritizer outputs a complete permutation of valid unique tests. Time budgets (`25%`, `50%`, `75%` of unoptimized baseline makespan) are post-prioritization evaluation cutoffs with a complete-step fit rule. Test-to-test blocking dependencies are out of scope.
   - **Prior-only calibration and selection (`DEC-12`):** Setup calibration, predicted runtimes, fault potentials, and Pareto candidate selection use strictly earlier completed same-rig, same-release nightly outcomes. Target outcomes and durations are used only for post-selection evaluation. Disclose honestly that the `DEC-11` final-valid-run filter uses target result codes retrospectively to define clean benchmark instances.
   - **Objective-specific vs. compromise selection (`DEC-12`, `EXP-05`):** Distinguish objective-specific endpoints (`minimum-predicted-makespan`, `maximum-predicted-apfdc`) from compromise rules (`geometric-knee`, `nearest-ideal`). Do not claim one combined deployable operational policy yet, and do not use superseded first-run `EXP-04` or older pooled `EXP-01` numbers as final Westermo results.
3. **Thesis Writing Style Rules (`AGENTS.md` Section 7):**
   - **Punctuation:** Do **NOT** use em-dashes or semicolons anywhere in drafted thesis prose, tables, equations explanations, or figure captions. Use periods, commas, or shorter sentences instead.
   - **Clarity and Tone:** Write in simple, direct, easy-to-understand English at a high-school or diploma reading level while keeping accurate technical terms (`black-box TCP`, `sequence-dependent setup cost`, `APFDc`, `NSGA-II`, `Pareto front`, `Recall@Budget`, `Exclusive Active-Rig Isolation`, `geometric knee`, `nearest-ideal`).
   - **Paragraph Length:** Use short, focused paragraphs (typically 3 to 5 sentences) matching UTM formatting (`Para 2 lines` for short openings, `Para 4 lines` for multi-sentence body paragraphs).
4. **Sequential Numbering Continuity from CHAPTER 3:**
   - `CHAPTER 3` ended at `Figure 1` and `Table 10`. Therefore, Chapter 4 uses `Figure 2` and `Figure 3`, and `Table 11` through `Table 15`, plus equations `(4.1)` through `(4.4)`.
   - Stop after `4.2.6`. Do not generate `4.3`, `4.4`, `4.5`, or `CHAPTER 5`.

---

## Chapter 4 Updated Outline and Progress Tracker (Scoped to `4.1` and `4.2` under `DEC-13`)

| Section | Title | Figures / Tables / Equations | Core Content (Westermo + Setup Augments Only) | Current Status |
| --- | --- | --- | --- | --- |
| `4.1` | Introduction | None | Link from Chapter 3, two-semester scope boundary (`4.1` and `4.2`), roadmap of proposed work and next-semester continuation | **DONE** (Final prose drafted) |
| `4.2` | Proposed Work (Opening Bridge) | None | Two-sentence overview linking Subsections `4.2.1` to `4.2.6` | **DONE** (Final prose drafted) |
| `4.2.1` | Unified Data Pipeline and Black-Box Schema | `Figure 2`, `Table 11` | Westermo `N` + `M` session normalization, `(test_id, A(T_i), R(T_i), p(T_i))` + `S(c)`, `cfg_signature`, `sys_profile`, 3-level prior-only fallback, `0.2x / 1.0x / 5.0x` setup calibration, retrospective deduplication disclosure | **DONE** (Final prose drafted) |
| `4.2.2` | Sequence-Dependent Hardware Setup Cost Model | `Eq. (4.1)` to `Eq. (4.4)` | First-step setup, incremental transition cost, total makespan, sequence-aware `APFDc`, `A1` active-rig isolation and folded-teardown justifications (`src/cost_model.py`, `src/metrics.py`) | **DONE** (Final prose drafted) |
| `4.2.3` | Cost-Aware NSGA-II Algorithm Design | None | Bi-objective `(TotalTime(L), -APFDc(L))`, complete permutation repair + dedup, `OX (0.9)` + `Inversion (1/N)` for component blocks, heuristic seeding, persistent RNG, contrast vs. `cost-unaware-nsga2`, verified `1,350`-run Westermo runtime (`0.4083 s` median, `1.1692 s` max) | **DONE** (Final prose drafted) |
| `4.2.4` | Overall Prioritization and Evaluation Flow | `Figure 3` | Step-by-step walk through Steps 1 to 7, strict boundary between prior-only optimization/selection (Steps 1 to 6) and post-selection realized scoring (Step 7), endpoint vs. `geometric-knee` / `nearest-ideal` compromise rules | **DONE** (Final prose drafted) |
| `4.2.5` | Analytical Verification and Small-Suite Proof | `Table 12`, `Table 13`, `Table 14` | Verified 5-test hardware-component example (`T1` to `T5`, `C1 = 14`, `C2 = 14`, `C3 = 10`), step traces for Approaches 1 to 3 (`30 min` cutoff), exhaustive `120`-permutation Pareto front (`3` non-dominated orders, `24` ties at `65 min`), `45` passing `pytest` assertions | **DONE** (Final prose drafted) |
| `4.2.6` | Preliminary Empirical Findings and Expected Outcomes | `Table 15` | Prior-only Westermo `DEC-12` / `EXP-02` / `EXP-05` summary (`45` sessions, `1,350` runs), wins vs. `cost-unaware-nsga2`, `random`, and `fault-greedy`, honest headroom vs. `unoptimized` and `setup-greedy` at `20 x 20`, and next-semester Westermo continuation roadmap | **DONE** (Final prose drafted) |

*(Word `.docx` Sync Note: In the Word report, `CHAPTER 3` ends at `Figure 1` and `Table 10`. Everything currently in Word from `4.2.1` onward still contains legacy hearing-aid diagrams and the outdated `TC1` to `TC5` table, and is ready to be replaced cleanly now that `4.1` through `4.2.6` are complete.)*

---

## 4.1 Introduction

This chapter presents the proposed cost-aware test case prioritization system that implements the methodology designed in CHAPTER 3. While CHAPTER 3 defined the overall six-phase framework, benchmark selection, and evaluation rules, this chapter details the unified data representation, the formal sequence-dependent setup cost equations, and the adapted NSGA-II optimization algorithm. It also provides an analytical verification on a controlled example and reports preliminary empirical findings alongside the expected outcomes for the remainder of the study.

Because this research spans two semesters, the scope of this chapter covers Section 4.1 and Section 4.2. Section 4.2 explains the proposed solution from data normalization through algorithm execution, presents a verified five-test mathematical proof, and summarizes current baseline and prior-only Westermo results. Further algorithm tuning, preference-policy optimization, expanded chronological session validation, and final statistical synthesis will continue in the next semester to complete the full dissertation.

---

## 4.2 Proposed Work

Section 4.2 describes the technical components of the proposed cost-aware prioritization framework in six parts. Subsections 4.2.1 to 4.2.4 specify the unified black-box schema, sequence-dependent cost equations, NSGA-II algorithm design, and end-to-end execution flow, while Subsections 4.2.5 and 4.2.6 present analytical verification, preliminary experimental findings, and expected future outcomes.

---

### 4.2.1 Unified Data Pipeline and Black-Box Schema

The proposed prioritization framework begins by converting raw Westermo test logs into a uniform black-box input representation, as shown in Figure 2. Nightly main-branch logs pass through deterministic schema normalization and setup-cost augmentation. This step relies only on execution metadata, historical outcomes, and structured configuration fields, so it requires no source-code access and no natural language processing.

```mermaid
flowchart LR
    B1["Westermo Logs<br/>(N + M, sys_profile, cfg_signature)"] --> NORM["Deterministic Schema<br/>Normalization"]
    NORM --> SCHEMA["Unified Test Record<br/>(test_id, A(Ti), R(Ti), p(Ti), S(c))"]
    SCHEMA --> COST["Sequence-Dependent Cost Model<br/>Eq. (4.1) to Eq. (4.3), A1"]
    COST --> OPT["Cost-Aware NSGA-II<br/>and 5 Baselines"]
    OPT --> EVAL["Prior-Only Selection and<br/>Post-Hoc Realized Scoring"]
```

**Figure 2: Unified Black-Box Data and Prioritization Architecture**

After normalization, every test case is stored as a unified record `(test_id, A(T_i), R(T_i), p(T_i))` paired with a non-negative component setup cost map `S(c)`, as summarized in Table 11. Here, `test_id` uniquely identifies each test instance in a session, $A(T_i)$ lists the set of hardware or environment setup components required by the test, and $R(T_i)$ gives the fixed per-test runtime. The fault potential $p(T_i)$ estimates the likelihood that the test will fail, while `S(c)` assigns a setup cost to each component `c` so the downstream cost model and optimizer can evaluate every session consistently.

**Table 11: Unified Black-Box Input Schema for the Augmented Westermo Pipeline**

| Schema Field | Symbol / Type | Westermo Mapping | Optimization vs. Evaluation Role |
| --- | --- | --- | --- |
| Test identifier | `test_id` (`str`) | Deduplicated final valid `(tid, parameters)` instance per session | Shared across optimization and evaluation |
| Required setup components | $A(T_i)$ (`frozenset[str]`) | Source-prefixed `wordNNNN` path tokens, physical rig identifier (`system`), and configuration `parameters` | Derived from structured session metadata |
| Fixed per-test runtime | $R(T_i)$ (`float`) | Prior-only median `oduration` fallback (optimization), realized `oduration` (evaluation) | Strictly separated between prior and target |
| Fault potential | $p(T_i)$ (`float`) | Prior-only failure rate fallback (`exact`, `tid`, `rig/rel`) | Prior-only input (optimization), realized `result = 1` (evaluation) |
| Component setup cost map | $S(c)$ (`dict[str, float]`) | Prior-calibrated equal per-component weight (`0.2x`, `1.0x`, `5.0x` suites) | Calibrated strictly from prior predicted runtimes |

In the Westermo pipeline (`src/westermo_pipeline.py`), nightly main-branch logs (`sessiontype = 'N'`, `rel = 'M'`) from the final 365-day window are extracted across `9` rigs (`system11` to `system96`). Invalid (`result = 2`) and unmappable (`result = 3`) records are removed, keeping the final valid `{0, 1}` run per `(tid, parameters)` ordered by `(ostarted, oid)`. Because this deduplication uses target result codes to filter out invalid runs, it serves as retrospective benchmark curation to define clean evaluation instances rather than an online runtime input.

Each retained test derives $A(T_i)$ from its `wordNNNN` path tokens, physical rig identifier (`system`), and configuration `parameters` (`cfg_signature`), using source-column prefixes so anonymized tokens from different fields cannot collide. In parallel, `sys_profile` records rig capability boundaries from `result = 3` entries. To avoid data leakage, optimization uses strictly earlier same-`(system, rel)` history for $R(T_i)$ and $p(T_i)$ via a three-level fallback, which resolves `99.5%` of target instances at the exact `(tid, parameters)` level, `0.0%` at the same-test `tid` level, and `0.4%` at the rig/release level in the 45-session sample (with a `0.1%` summary rounding difference). Equal per-component setup costs $S(c)$ are calibrated along the recorded `ostarted` order using prior predicted runtimes so total prior setup cost divided by total prior execution time matches `0.2x` (low), `1.0x` (medium), or `5.0x` (high).

---

### 4.2.2 Sequence-Dependent Hardware Setup Cost Model

To quantify how test order affects total testing time, let $L = (T_1, T_2, \ldots, T_k)$ denote a complete permutation of $k$ unique valid test cases in a session. Each test case $T_i$ requires a set of hardware or configuration setup components $A(T_i)$ and incurs a fixed per-test runtime $R(T_i) = E(T_i) + \rho(T_i)$. Here, $E(T_i)$ is the test execution duration and $\rho(T_i) \ge 0$ represents mandatory non-shareable per-test reset overhead that must run regardless of the preceding test. Each setup component $c$ is assigned a non-negative net setup lifecycle cost $S(c) \ge 0$.

Under the Exclusive Active-Rig Isolation with Folded Teardown (`A1`) assumption, the test rig starts from an empty bench state before the first test $T_1$ executes. Every component required by $T_1$ must therefore be configured initially, giving the first-step cost in Equation `(4.1)`:

$$\text{Cost}(T_1) = \sum_{c \in A(T_1)} S(c) + R(T_1) \tag{4.1}$$

For every subsequent test $T_i$ ($i \ge 2$), components already active from the immediately preceding test $T_{i-1}$ remain mounted at zero setup cost. Unused components in $A(T_{i-1}) \setminus A(T_i)$ are cleared during the transition, and only newly required components in $A(T_i) \setminus A(T_{i-1})$ incur setup cost, as defined in Equation `(4.2)`:

$$\text{Cost}(T_i) = \sum_{c \in (A(T_i) \setminus A(T_{i-1}))} S(c) + R(T_i), \quad i \ge 2 \tag{4.2}$$

Summing the first-step cost and all subsequent transition step costs yields the sequence-dependent total testing time (makespan) of schedule $L$ in Equation `(4.3)`:

$$\text{TotalTime}(L) = \text{Cost}(T_1) + \sum_{i=2}^{k} \text{Cost}(T_i) \tag{4.3}$$

To measure early fault detection weighted by these sequence-dependent step costs, let $c_i = \text{Cost}(T_i)$ denote the step cost at position $i$ and let $F(T_i)$ denote the fault weight of test $T_i$. During prior-only optimization and candidate selection, $F(T_i)$ uses the prior-estimated fault potential $p(T_i)$, whereas during post-selection evaluation, $F(T_i)$ uses the realized binary failure outcome. The sequence-aware cost-cognizant Average Percentage of Faults Detected ($\text{APFD}_c$) is defined in Equation `(4.4)`:

$$\text{APFD}_c(L) = \frac{\sum_{i=1}^{k} F(T_i) \left( \sum_{j=i}^{k} c_j - \frac{1}{2} c_i \right)}{\text{TotalTime}(L) \cdot \sum_{i=1}^{k} F(T_i)} \tag{4.4}$$

The `A1` assumption combines two deliberate physical modeling choices. First, only the preceding test's component set $A(T_{i-1})$ stays active rather than keeping a persistent union cache $\bigcup_{j=1}^{i-1} A(T_j)$ across the entire session. If every previously mounted component remained active indefinitely, each component would be set up at most once in any complete permutation, making total setup cost identical across all test orders and eliminating sequence dependence. Clearing unused components reflects clean-state single-rig hardware isolation, which prevents port contention, stale firmware state, and electrical or thermal interference between unrelated tests.

Second, teardown effort is folded directly into $S(c)$ rather than introducing a separate teardown parameter (`A2`). When a test rig starts clean before $T_1$ and returns to a clean state after $T_k$, every setup activation of component $c$ pairs with exactly one teardown $D(c)$. Representing the net lifecycle cost as $S(c)$ produces the exact same total makespan and optimal test orderings as an explicit teardown equation while avoiding an unmeasured teardown variable that public Westermo logs do not record. Equations `(4.1)` to `(4.3)` are implemented and unit-tested in `src/cost_model.py` (`test_step_cost`, `sequence_step_costs`, and `total_makespan`), and Equation `(4.4)` is verified in `src/metrics.py` (`apfdc`).

---

### 4.2.3 Cost-Aware NSGA-II Algorithm Design

Given a session of $N$ unique valid test cases (where $k = N$ in Equations `(4.3)` and `(4.4)`), the proposed cost-aware NSGA-II (`src/cost_nsga2.py`) encodes each candidate schedule $L$ as a complete integer permutation of `[0, ..., N - 1]`. The optimizer jointly minimizes the bi-objective vector $(\text{TotalTime}(L), -\text{APFD}_c(L))$ on prior-history estimates, which reduces sequence-dependent total testing time while maximizing cost-cognizant early fault detection. After variation, a deterministic permutation repair step scans each chromosome, keeps valid unseen test indexes in `[0, N - 1]`, removes duplicates, and appends any missing indexes in order so every candidate remains a valid full-suite schedule. Duplicate elimination is also enabled in `pymoo` so identical permutations cannot crowd out distinct trade-off candidates in the population.

To preserve shared hardware setups during evolutionary search, the default variation operators are Order Crossover (`OX`) with probability `0.9` and inversion mutation with probability $1/N$ per gene position. `OX` copies a contiguous block of tests from the first parent and fills the remaining slots in the relative order of the second parent, keeping adjacent component-sharing runs intact. Inversion mutation reverses a randomly chosen sub-segment, allowing the optimizer to test new boundary transitions and flip local block order without breaking shared-component clusters inside the segment. Partially Matched Crossover (`PMX`) and swap mutation are also implemented in `src/cost_nsga2.py` as configurable alternatives. Persistent seeded random number generators (`numpy.random.default_rng`) advance continuously across generations so sampling, crossover, and mutation vary reproducibly throughout each run.

In the Westermo experiments (`pop_size = 20`, `n_generations = 20`, fixed seeds `42` to `51`), the initial population combines deduplicated `unoptimized`, `setup-greedy`, and `fault-greedy` sequences with random permutations. This heuristic seeding anchors the search near the recorded, setup-first, and fault-first extremes while keeping random diversity to explore intermediate compromises. By contrast, the `cost-unaware-nsga2` baseline (`src/baselines.py`) uses the same permutation encoding and evolutionary loop, but assigns every test a fixed standalone setup sum $\sum_{c \in A(T_i)} S(c) + R(T_i)$ that ignores $A(T_i) \setminus A(T_{i-1})$ reuse. Evaluating sequence-dependent transition costs inside every fitness call enables `cost-aware-nsga2` to group compatible hardware configurations while balancing early fault detection.

Across all `1,350` prior-only Westermo runs (`45` sessions spanning `N = 56` to `398` tests across `3` setup regimes and `10` seeds), `cost-aware-nsga2` produced between `3` and `20` non-dominated Pareto solutions per run, with a median of `12` and a mean of `12.54` solutions. Run-level wall-clock execution time averaged `0.4289 s`, with a median of `0.4083 s` and a maximum of `1.1692 s`. These sub-second to one-second runtimes confirm that sequence-dependent NSGA-II optimization adds negligible computational overhead before a multi-hour nightly hardware test session begins.

---

### 4.2.4 Overall Prioritization and Evaluation Flow

Figure 3 illustrates the seven-step execution and evaluation flow for each chronological Westermo session. To prevent future-data leakage, the workflow enforces a strict boundary between pre-execution scheduling in Steps 1 to 6 and post-selection scoring in Step 7. Target-session failure verdicts and observed test durations never enter setup calibration, fitness evaluation, or candidate selection.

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

In Step 1 and Step 2, the pipeline loads completed nightly runs from the same `(system, rel)` history strictly before the target session starts, builds each test's component set $A(T_i)$, estimates prior runtime $R(T_i)$ and fault potential $p(T_i)$, and calibrates the setup cost map $S(c)$ for the chosen regime. Step 3 initializes the `20`-individual population by combining deduplicated `unoptimized`, `setup-greedy`, and `fault-greedy` schedules with seeded random permutations. In Step 4, cost-aware NSGA-II evolves this population over `20` generations using Equations `(4.1)` to `(4.4)` on the prior estimates, applying `OX` crossover, inversion mutation, permutation repair, and duplicate elimination. Step 5 extracts the resulting prior Pareto front of non-dominated full-suite permutations that trade off predicted makespan against predicted $\text{APFD}_c$.

Because true failure outcomes and test durations are unknown before execution, Step 6 selects a schedule from the prior Pareto front using predicted metrics only (`src/pareto_selection.py`). For objective-specific comparisons, the selector picks the extreme endpoint with either minimum predicted makespan or maximum predicted $\text{APFD}_c$ and recall. For compromise analysis, each front is min-max normalized to `[0, 1]` on predicted objectives to identify either the `geometric-knee` point, defined by maximum perpendicular distance from the line joining the extreme endpoints with degenerate and no-clear-knee guards, or the `nearest-ideal` point closest to `(0, 1)`. These endpoint and compromise rules serve as distinct analytical selection criteria rather than a single predeclared operational utility policy. Finally, Step 7 evaluates the selected complete permutation against observed target `oduration` values and `result = 1` failure outcomes to compute realized normalized makespan, $\text{APFD}_c$, and post-hoc `Recall@25%`, `Recall@50%`, and `Recall@75%` under the complete-step fit rule.

---

### 4.2.5 Analytical Verification and Small-Suite Proof

Before evaluating multi-session Westermo logs, a controlled five-test analytical suite (`T1` to `T5`) is used to verify Equations `(4.1)` to `(4.4)` step by step and show how sequence-dependent setup reuse changes optimal test order. The example models three generic hardware rig components with net setup lifecycle costs $S(c)$ under assumption `A1`: an interface fixture and protocol analyzer (`C1 = 14 min`), a programmable power and load bank (`C2 = 14 min`), and an environmental and thermal chamber (`C3 = 10 min`). As listed in Table 12, tests `T1`, `T2`, and `T3` share component `C1` with short fixed runtimes of `3 min` each, whereas `T4` has the highest individual fault potential (`0.26`) on component `C2` (`26 min` standalone cost) and `T5` (`{C2, C3}`, `0.16`) outranks `T3` (`0.14`) on fault potential alone. Summing all five tests independently gives `27 min` of fixed runtime, `107 min` of standalone cost without component reuse, and a normalized total fault potential of `1.00`.

**Table 12: Analytical Verification Test Suite (`N = 5`)**

| Test ID | Required Components $A(T_i)$ | Fixed Runtime $R(T_i)$ (min) | Standalone Cost (min) | Normalized Fault Potential $F(T_i)$ |
| :---: | :--- | :---: | :---: | :---: |
| `T1` | `{C1}` | 3 | 17 | 0.23 |
| `T2` | `{C1}` | 3 | 17 | 0.21 |
| `T3` | `{C1}` | 3 | 17 | 0.14 |
| `T4` | `{C2}` | 12 | 26 | 0.26 |
| `T5` | `{C2, C3}` | 6 | 30 | 0.16 |
| **Total** | **3 components** | **27** | **107** | **1.00** |

Approach 1 represents an unprioritized baseline order (`T3 -> T4 -> T2 -> T5 -> T1`) that alternates repeatedly between incompatible hardware setups. Every transition switches between disjoint component sets (`{C1}` to `{C2}`, `{C2}` to `{C1}`, `{C1}` to `{C2, C3}`, and `{C2, C3}` to `{C1}`), so zero setup components carry over across adjacent tests. Under Equations `(4.1)` and `(4.2)`, the resulting step costs are `[17, 26, 17, 30, 17]` min, producing cumulative completion times of `[17, 43, 60, 90, 107]` min and cumulative fault detection of `[0.14, 0.40, 0.61, 0.77, 1.00]`. This schedule requires the full `107 min` makespan and yields $\text{APFD}_c = 0.4910$. When evaluated at a post-prioritization `30 min` time budget under the complete-step fit rule, only `['T3']` finishes (`17 min`) before `T4` reaches `43 min`, detecting `0.14` (`14%`) of total fault potential.

Approach 2 applies traditional cost-unaware fault-only greedy sorting (`T4 -> T1 -> T2 -> T5 -> T3`), ordering tests strictly by descending $F(T_i)$ ($0.26 > 0.23 > 0.21 > 0.16 > 0.14$). Starting from an empty rig, `T4` mounts `C2` (`14 + 12 = 26 min`), and `T1` clears `C2` to mount `C1` (`14 + 3 = 17 min`). Because `C1` remains active after `T1`, `T2` runs with zero new setup (`0 + 3 = 3 min`). However, `T5` (`0.16`) then interrupts the `C1` group ahead of `T3` (`0.14`), clearing `C1` to mount `{C2, C3}` (`24 + 6 = 30 min`) and forcing `T3` to remount `C1` at the end (`14 + 3 = 17 min`). The resulting step costs `[26, 17, 3, 30, 17]` min give cumulative times `[26, 43, 46, 76, 93]` min, cumulative fault detection `[0.26, 0.49, 0.70, 0.86, 1.00]`, a `93 min` makespan, and $\text{APFD}_c = 0.5457$. Within the `30 min` budget, only `['T4']` finishes (`26 min`), detecting `0.26` (`26%`) fault potential because `T1` does not complete until `43 min`.

Approach 3 applies cost-aware component sharing (`T1 -> T2 -> T3 -> T4 -> T5`), keeping the `C1` cluster together in descending fault order before transitioning smoothly from `C2` to `{C2, C3}`. Step 1 mounts `C1` for `T1` (`14 + 3 = 17 min`), while Steps 2 and 3 reuse `C1` at zero setup cost for `T2` (`3 min`) and `T3` (`3 min`), saving `28 min` of repeated `C1` setup transitions. Step 4 switches from `C1` to `C2` for `T4` (`14 + 12 = 26 min`), and Step 5 keeps `C2` active so `T5` pays only for the newly added chamber `C3` (`10 + 6 = 16 min`), saving another `14 min`. These step costs `[17, 3, 3, 26, 16]` min produce cumulative completion times `[17, 20, 23, 49, 65]` min and cumulative fault detection `[0.23, 0.44, 0.58, 0.84, 1.00]`, cutting total makespan to `65 min` and raising $\text{APFD}_c$ to `0.5795`. Within the `30 min` cutoff, all three `C1` tests (`['T1', 'T2', 'T3']`) complete in `23 min`, detecting `0.58` (`58%`) of total fault potential.

Table 13 compares all three complete permutations across full-suite and bounded-time metrics. Approach 3 strictly dominates both baselines, reducing total makespan by `28 min` (`-30.1%`) relative to fault-only sorting while increasing full-suite $\text{APFD}_c$ by `+0.0338` (`+6.2%`). Under the `30 min` cutoff, reusing `C1` allows Approach 3 to finish three tests in less wall-clock time than Approach 2 needs for one test (`23 min` versus `26 min`), more than doubling early fault detection (`0.58` versus `0.26`, or `2.23x`). The same dominance holds at the standard `25%`, `50%`, and `75%` post-hoc budgets derived from Approach 1's `107 min` makespan (`26.75`, `53.50`, and `80.25 min`). Across these three cutoffs, Approach 3 reaches recall values of `0.58`, `0.84`, and `1.00`, beating Approach 1 (`0.14`, `0.40`, `0.61`) and Approach 2 (`0.26`, `0.70`, `0.86`) at every budget.

**Table 13: Analytical Proof Comparison Across Three Approaches**

| Metric | Approach 1 (Unprioritized) | Approach 2 (Fault-Only) | Approach 3 (Cost-Aware) | Approach 3 vs. Approach 2 |
| :--- | :---: | :---: | :---: | :---: |
| Sequence | `T3 -> T4 -> T2 -> T5 -> T1` | `T4 -> T1 -> T2 -> T5 -> T3` | `T1 -> T2 -> T3 -> T4 -> T5` | Clustered `C1` and `C2` reuse |
| Total Makespan (min) | 107 | 93 | 65 | `-28 min` (`-30.1%`) |
| `APFDc` | 0.4910 | 0.5457 | 0.5795 | `+0.0338` (`+6.2%`) |
| Tests completed ($\le 30\text{ min}$) | `['T3']` (1 test, 17 min) | `['T4']` (1 test, 26 min) | `['T1', 'T2', 'T3']` (3 tests, 23 min) | `3x` tests in less time |
| Faults detected ($\le 30\text{ min}$) | 0.14 (14%) | 0.26 (26%) | 0.58 (58%) | `+0.32` (`2.23x` detection) |

To place Approach 3 within the full search space, exhaustive evaluation of all $5! = 120$ complete permutations confirms that `65 min` is the global minimum makespan and identifies three non-dominated Pareto-optimal sequences trading off makespan and $\text{APFD}_c$, as shown in Table 14. Exactly `24` of the `120` permutations tie at the `65 min` minimum makespan, and Approach 3 achieves the highest $\text{APFD}_c$ (`0.5795`) among all `24` by ordering the `C1` cluster internally by descending $F(T_i)$. Moving to the opposite Pareto extreme (`T1 -> T2 -> T4 -> T3 -> T5`) raises $\text{APFD}_c$ to `0.6287`, but breaking the `C1` cluster to run `T4` before `T3` inflates total makespan from `65 min` to `93 min` (`+43%`).

**Table 14: Exhaustive 120-Permutation Pareto Front for the Five-Test Suite**

| Pareto-Optimal Sequence | Makespan (min) | `APFDc` | Trade-Off Role |
| :--- | :---: | :---: | :--- |
| `T1 -> T2 -> T3 -> T4 -> T5` (Approach 3) | 65 | 0.5795 | Global minimum makespan with highest `APFDc` among the 24 minimum-makespan orders |
| `T1 -> T2 -> T4 -> T5 -> T3` | 79 | 0.5832 | Intermediate compromise point |
| `T1 -> T2 -> T4 -> T3 -> T5` | 93 | 0.6287 | Maximum `APFDc` extreme (`+43%` makespan from breaking the `C1` cluster) |

This three-point Pareto front illustrates why single-objective heuristics are insufficient for hardware-dependent test suites. Optimizing setup cost alone cannot distinguish among the `24` minimum-makespan orders with different early fault detection rates, whereas maximizing $\text{APFD}_c$ alone splits shared hardware setups and adds `28 min` of avoidable reconfiguration time. Cost-aware NSGA-II addresses both objectives simultaneously by evolving the non-dominated trade-off front so a schedule can be chosen according to session time constraints. All step-cost traces, four-decimal $\text{APFD}_c$ values, `30 min` and `25%/50%/75%` budget cutoffs, exhaustive `120`-permutation Pareto assertions, and single-test, identical, disjoint, superset, and subset transition edge cases are verified by `45` passing `pytest` tests in `tests/test_analytical_proof.py`.

---

### 4.2.6 Preliminary Empirical Findings and Expected Outcomes

To evaluate how the proposed framework performs on real industrial logs before next semester's extended tuning, the unified pipeline and all six prioritizers were executed across the `45` chronological Westermo nightly main-branch sessions under the low (`0.2x`), medium (`1.0x`), and high (`5.0x`) setup-cost regimes. Across `10` fixed random seeds (`42` to `51`), this `135`-suite evaluation generated `1,350` runs per stochastic optimizer and `24,142` raw candidate rows. Table 15 summarizes post-selection realized performance for the deterministic baselines and four prior-only NSGA-II candidate selection rules. Each setup regime covers `450` session-seed observations for normalized makespan (`45` sessions times `10` seeds), while realized $\text{APFD}_c$ covers `400` observations across the `40` detection-eligible sessions after excluding `5` zero-failure sessions where fault detection is undefined.

**Table 15: Preliminary Westermo Prior-Only Selection Summary (`45` Sessions, `1,350` Runs)**

| Setup Regime | Policy / Baseline | Mean Norm. Makespan ($n = 450$) | Median Norm. Makespan ($n = 450$) | Mean Realized `APFDc` ($n = 400$) | Median Realized `APFDc` ($n = 400$) |
| --- | --- | :---: | :---: | :---: | :---: |
| Low (`0.2x`) | `unoptimized` (recorded order) | 1.0000 | 1.0000 | 0.5057 | 0.5342 |
| Low (`0.2x`) | `setup-greedy` | 1.0242 | 1.0268 | 0.5687 | 0.5727 |
| Low (`0.2x`) | `fault-greedy` | 1.0610 | 1.0612 | 0.7812 | 0.7967 |
| Low (`0.2x`) | `minimum-predicted-makespan` (NSGA-II) | 0.9993 | 1.0000 | 0.5018 | 0.5371 |
| Low (`0.2x`) | `geometric-knee` (NSGA-II) | 1.0203 | 1.0144 | 0.6474 | 0.6536 |
| Low (`0.2x`) | `nearest-ideal` (NSGA-II) | 1.0187 | 1.0177 | 0.6669 | 0.6624 |
| Low (`0.2x`) | `maximum-predicted-apfdc` (NSGA-II) | 1.0618 | 1.0620 | 0.7811 | 0.8003 |
| Medium (`1.0x`) | `unoptimized` (recorded order) | 1.0000 | 1.0000 | 0.5027 | 0.5283 |
| Medium (`1.0x`) | `setup-greedy` | 0.9966 | 1.0051 | 0.5240 | 0.5177 |
| Medium (`1.0x`) | `fault-greedy` | 1.1908 | 1.1912 | 0.7865 | 0.8027 |
| Medium (`1.0x`) | `minimum-predicted-makespan` (NSGA-II) | 0.9884 | 1.0000 | 0.4477 | 0.4872 |
| Medium (`1.0x`) | `geometric-knee` (NSGA-II) | 1.0488 | 1.0338 | 0.6340 | 0.6374 |
| Medium (`1.0x`) | `nearest-ideal` (NSGA-II) | 1.0526 | 1.0512 | 0.6578 | 0.6460 |
| Medium (`1.0x`) | `maximum-predicted-apfdc` (NSGA-II) | 1.1929 | 1.1929 | 0.7850 | 0.8017 |
| High (`5.0x`) | `unoptimized` (recorded order) | 1.0000 | 1.0000 | 0.4989 | 0.5121 |
| High (`5.0x`) | `setup-greedy` | 0.9562 | 0.9706 | 0.5004 | 0.4875 |
| High (`5.0x`) | `fault-greedy` | 1.3346 | 1.3444 | 0.7914 | 0.8014 |
| High (`5.0x`) | `minimum-predicted-makespan` (NSGA-II) | 0.9554 | 0.9706 | 0.5104 | 0.5000 |
| High (`5.0x`) | `geometric-knee` (NSGA-II) | 1.0547 | 1.0395 | 0.6452 | 0.6386 |
| High (`5.0x`) | `nearest-ideal` (NSGA-II) | 1.0702 | 1.0696 | 0.6656 | 0.6656 |
| High (`5.0x`) | `maximum-predicted-apfdc` (NSGA-II) | 1.3331 | 1.3444 | 0.7862 | 0.7991 |

Comparing multi-objective and stochastic baselines confirms the value of modeling sequence-dependent component reuse inside the fitness function. Across all `135` suites, pooled frontier means of `cost-aware-nsga2` achieve normalized makespans of `1.0248` (low), `1.0705` (medium), and `1.1026` (high), whereas `cost-unaware-nsga2` degrades to `1.1178`, `1.3684`, and `1.6448`, and `random` ordering degrades to `1.1350`, `1.4198`, and `1.7311`. Under objective-specific prior-only selection across `3,075` pairwise statistical tests with Holm step-down adjustment ($\alpha = 0.05$), `cost-aware-nsga2` achieves significantly lower makespan than both `cost-unaware-nsga2` and `random` on all `45/45` sessions in every setup regime (median $\hat{A}_{12} = 1.0000$, median Holm $p = 0.0098$). When optimizing predicted $\text{APFD}_c$, it beats `random` on `34/40` eligible sessions in all three regimes and achieves significantly higher realized $\text{APFD}_c$ than `cost-unaware-nsga2` on `30/40` low-regime sessions (with `1/40` favoring the baseline among `31` Holm-significant differences), `27/40` medium-regime sessions, and `29/40` high-regime sessions.

Clear gains also appear relative to cost-unaware fault-first sorting. Ordering strictly by prior fault potential (`fault-greedy`) raises mean normalized makespan to `1.0610` in the low regime, `1.1908` in the medium regime, and `1.3346` in the high regime because high-risk tests trigger repeated configuration switches across unrelated subsystems. Selecting `minimum-predicted-makespan` from `cost-aware-nsga2` significantly reduces makespan compared with `fault-greedy` on `31/45` low, `25/45` medium, and `29/45` high sessions (median $\hat{A}_{12} = 1.0000$). At the other extreme, selecting `maximum-predicted-apfdc` reaches mean realized $\text{APFD}_c$ values of `0.7811`, `0.7850`, and `0.7862`, matching `fault-greedy` (`0.7812`, `0.7865`, and `0.7914`) with `0/40` Holm-significant differences across all three regimes.

Between those two objective extremes, the prior-only Pareto compromise rules provide balanced schedules without requiring target-session feedback. Every one of the `1,350` evolved Pareto fronts contained a valid interior knee solution (`450` per regime). Across the low, medium, and high regimes, `geometric-knee` achieves mean realized $\text{APFD}_c$ of `0.6474`, `0.6340`, and `0.6452` at normalized makespans of `1.0203`, `1.0488`, and `1.0547`, while `nearest-ideal` reaches `0.6669`, `0.6578`, and `0.6656` at makespans of `1.0187`, `1.0526`, and `1.0702`. Both compromise selectors avoid the `19%` to `33%` medium-to-high makespan overhead of `fault-greedy` while lifting early fault detection substantially above `unoptimized` (`0.4989` to `0.5057`) and `setup-greedy` (`0.5004` to `0.5687`). Because `geometric-knee` and `nearest-ideal` pick the exact same permutation in `636` of `1,350` fronts (`47.1%`), they serve as distinct descriptive trade-off heuristics rather than a single predeclared operational policy.

At the same time, comparisons against `unoptimized` recorded order and `setup-greedy` reveal clear room for further search tuning. Under the lightweight `20` by `20` evolutionary budget, `minimum-predicted-makespan` outperforms `setup-greedy` on `27/45` low-regime and `12/45` medium-regime sessions where greedy nearest-step choices exceed the recorded baseline (`1.0242` low mean). In the high-setup regime, it lowers mean normalized makespan to `0.9554` (`0.9706` median), achieving `28/45` Holm-significant wins over `unoptimized` while tying `setup-greedy` (`0.9562` mean, `0.9706` median, `1/45` Holm-significant). In the low and medium regimes, however, mean normalized makespan remains near the recorded `ostarted` order (`0.9993` and `0.9884`, with `1.0000` medians and `4/45` and `13/45` Holm-significant wins over `unoptimized`). This headroom reflects both existing configuration locality in Westermo's recorded nightly schedules and the tight `400`-evaluation search budget on suites containing up to `398` tests.

Because this dissertation continues in the next semester, these verified prototype findings define three targeted follow-up activities to complete the research. First, population size, generation count, and variation operators (`OX` versus `PMX`, `inversion` versus `swap`, and local transition-refinement heuristics) will be scaled and tuned on larger Westermo sessions ($N \ge 100$) to pursue stronger makespan reductions against both `unoptimized` and `setup-greedy` across all setup regimes. Second, a single predeclared preference rule, such as a knee-guided or budget-bounded selection policy, will be validated on held-out chronological Westermo sessions so engineers obtain one deployable pre-execution schedule rather than separate objective-specific rankings. Third, expanded chronological Westermo analyses, Pareto front and distribution plots, threats to validity (`Sections 4.3` to `4.5`), and final conclusions and contributions (`CHAPTER 5`) will be completed in the final semester.
