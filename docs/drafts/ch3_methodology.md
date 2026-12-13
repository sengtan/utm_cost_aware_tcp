# CHAPTER 3

# RESEARCH METHODOLOGY

> **Document Purpose:** Working scaffold, framework draft, pre-verified reference tables, and section-by-section authoring instructions for **Chapter 3 (`THS-02D`)** organized under **Option A (`3.1` to `3.7`)**, so a smaller/cheaper LLM can expand and polish each section safely without reverting to outdated hearing-aid/NLP assumptions or misquoting experimental parameters.

---

## Global Guardrails for Cheaper-Model Expansion

Paste these rules at the top of every prompt when finishing sections in Chapter 3:

1. **Source of Truth:** Only use counts, parameters, algorithm settings, dataset properties, and file/module names explicitly stated in this document or in `DECISIONS.md` (`DEC-01` to `DEC-12`). Never invent numbers, software versions, or test counts.
2. **Scope Rules (`DEC-01` to `DEC-12`):**
   - **No proprietary hearing-aid data or NLP (`DEC-01`, `DEC-09`):** Never mention hearing aids, Change Requests (CRs), firmware release rounds, Word/Excel precondition extraction, manual stopwatches, or NLP libraries.
   - **Primary vs. secondary benchmarks (`DEC-04`, `DEC-11`):** Primary empirical evaluation uses the **Westermo Test Results Dataset** under the chronological rolling-origin `N` + `rel=M` protocol (`45` sessions across `9` rigs, `0.2x / 1.0x / 5.0x` normalized setup regimes, prior-only estimation and selection). **ABB Robotics (`Paint Control`, `IOF/ROL`)** and the **81-suite synthetic factorial testbed** serve as secondary comparability and controlled factor-sensitivity benchmarks (using `0.25x / 1.0x / 2.0x` per-component scaling). Keep these two tiers clearly separated.
   - **Exclusive active-rig bench state (`DEC-03` / `A1`):** Only the preceding test's required components $A(T_{i-1})$ remain active, unused components are cleared on transition, teardown cost is folded into $S(c)$, and fixed per-test cost is $R(T_i) = E(T_i) + \rho(T_i)$.
   - **Full permutations + post-hoc budgets (`DEC-07`, `DEC-08`):** Every prioritizer outputs a complete permutation of valid unique tests. Time budgets (`25%`, `50%`, `75%` of unoptimized baseline makespan) are post-prioritization cutoffs. Test-to-test blocking dependencies are out of scope.
   - **Prior-only calibration and selection (`DEC-12`):** Setup calibration, predicted runtimes, fault potentials, and Pareto candidate selection rely strictly on earlier completed same-rig, same-release nightly outcomes. Target outcomes and durations are used only for post-selection evaluation. Note honestly that the `DEC-11` final-valid-run filter uses target result codes retrospectively to define valid benchmark instances.
   - **Objective-specific vs. compromise selection (`DEC-12`, `EXP-05`):** Distinguish objective-specific endpoints (`minimum-predicted-makespan`, `maximum-predicted-apfdc`) from compromise rules (`geometric-knee`, `nearest-ideal`), and do not claim a single combined operational policy.
3. **Thesis Writing Style Rules (`AGENTS.md` Section 7):**
   - **Punctuation:** Do **NOT** use em-dashes or semicolons anywhere in drafted thesis prose, tables, or figure captions. Use periods, commas, or shorter sentences instead.
   - **Clarity and Tone:** Write in simple, direct, easy-to-understand English at a high-school or diploma reading level while keeping accurate technical terms (`black-box TCP`, `sequence-dependent setup cost`, `APFDc`, `NSGA-II`, `Pareto front`, `Recall@Budget`, `Wilcoxon signed-rank`, `Mann-Whitney U`, `Vargha-Delaney A12`, `Holm correction`).
   - **Paragraph Length:** Use short, focused paragraphs (typically 3 to 5 sentences) matching UTM formatting (`Para 2 lines` for short openings, `Para 4 lines` for multi-sentence body paragraphs).
4. **Boundary with Chapter 4:**
   - Chapter 3 describes **methodology, framework, datasets, tools, conceptual design, experimental procedure, and evaluation/statistical protocol**. Keep formal mathematical equations (`Eq. (4.1)` to `Eq. (4.3)`), unified pipeline architecture (`Figure 4.1`), analytical proofs (`4.2`), and empirical results (`4.3`) in `CHAPTER 4`.
   - Use exact captions in order: `Figure 3.1`, `Table 3.1` to `Table 3.5`.

---

## Chapter 3 Outline (Option A: `3.1` to `3.7`)

- `3.1 Introduction` *(Framework draft ready below + polish instructions)*
- `3.2 Research Framework` *(Framework draft + `Figure 3.1` + MQF 7 justifications ready below + instructions)*
- `3.3 Dataset and Tools Overview` *(Pre-verified `Table 3.1`, `Table 3.2`, facts + authoring instructions)*
- `3.4 Proposed Method and Baselines` *(Pre-verified `Table 3.3`, `Table 3.4`, facts + authoring instructions)*
- `3.5 Experimental Design and Procedure` *(Pre-verified facts + authoring instructions)*
- `3.6 Evaluation Metrics and Statistical Validation` *(Pre-verified `Table 3.5`, facts + authoring instructions)*
- `3.7 Chapter Summary` *(Framework draft ready below + polish instructions)*

---

## 3.1 Introduction

### `[FRAMEWORK DRAFT - READY FOR REVIEW]`

This chapter presents the research methodology designed to address the three research gaps identified in CHAPTER 2 and to answer RQ1 to RQ3. Conventional black-box test case prioritization (TCP) approaches rely on static per-test execution durations and ignore the hardware reconfiguration overhead incurred when consecutive tests require different test-rig setups. To address this limitation without relying on source-code access or proprietary documentation, this study adopts a six-phase black-box research methodology.

The rest of this chapter is organized as follows. Section 3.2 introduces the six-phase research framework and justifies the main methodological choices. Section 3.3 describes the public benchmarks, synthetic testbeds, and software and hardware tools used in the study. Section 3.4 explains the proposed sequence-dependent cost model, cost-aware NSGA-II design, and baseline methods. Section 3.5 details the experimental design and chronological evaluation procedure, and Section 3.6 defines the evaluation metrics and non-parametric statistical validation protocol. Finally, Section 3.7 summarizes the chapter.

### `[INSTRUCTIONS FOR CHEAPER MODEL - Section 3.1]`
- **Goal:** Keep `3.1 Introduction` concise (2 short paragraphs, ~120 to 160 words).
- **Must include:** Link to `CHAPTER 2` research gaps (`G1` to `G3`) and `CHAPTER 1` research questions (`RQ1` to `RQ3`), plus a clear roadmap of `3.2` through `3.7`.
- **Constraints:** Zero em-dashes, zero semicolons, no results, no hearing-aid or NLP terms.

---

## 3.2 Research Framework

### `[FRAMEWORK DRAFT - READY FOR REVIEW]`

The research follows a structured six-phase methodology that progresses from literature synthesis to mathematical modeling, benchmark preparation, algorithm design, empirical execution, and statistical validation. Figure 3.1 illustrates the overall research framework and the flow of artifacts across all six phases.

```mermaid
flowchart TD
    P1["Phase 1: Literature Review and Gap Analysis<br/>(Black-box TCP, Setup Costs, NSGA-II, Gaps G1-G3)"]
    P2["Phase 2: Sequence-Dependent Cost Model Formulation<br/>(Active-Rig Isolation A1, Scope Rules, Eqs. 4.1-4.3)"]
    P3["Phase 3: Benchmark Preparation and Setup Augmentation<br/>(Primary: Westermo N+M Sessions, Secondary: ABB & 81 Synthetic Suites)"]
    P4["Phase 4: Prioritizer Design and Implementation<br/>(Cost-Aware NSGA-II vs. Recorded, Random, Greedy, Cost-Unaware Baselines)"]
    P5["Phase 5: Multi-Seed Execution and Compromise Analysis<br/>(45 Westermo Sessions x 3 Regimes x 10 Seeds, Knee & Ideal Selection)"]
    P6["Phase 6: Non-Parametric Statistical Validation<br/>(Wilcoxon, Mann-Whitney U, Vargha-Delaney A12, Holm Correction)"]

    P1 --> P2 --> P3 --> P4 --> P5 --> P6
```

**Figure 3.1: Research Framework** *(Note: Render this Mermaid flowchart to a clean PNG/SVG or draw.io diagram before pasting into Word.)*

Each phase maps directly to the research objectives in CHAPTER 1. Phase 1 establishes the theoretical foundation by reviewing black-box TCP constraints, cost-cognizant metrics, and multi-objective optimization in CHAPTER 2, yielding Research Gaps G1 to G3. Phase 2 addresses RO1 by formulating a sequence-dependent hardware setup-cost model under an exclusive active-rig isolation assumption, where shared components are reused at zero transition cost and teardown overhead is folded into component setup cost. Phase 3 prepares reproducible empirical inputs by extracting chronological nightly sessions from the Westermo dataset as the primary benchmark, alongside ABB Robotics logs and a controlled factorial synthetic generator for cross-domain comparability and parameter sensitivity analysis.

Phase 4 addresses RO2 by adapting NSGA-II to a permutation representation with sequence-dependent makespan and cost-cognizant fault detection (APFDc) as joint objectives, implemented alongside five reference baselines. Phase 5 addresses RO3 by executing multi-seed experiments under strict prior-only history estimation and evaluating both objective-specific selections and Pareto compromise rules across low, medium, and high setup-cost regimes. Finally, Phase 6 validates observed differences using non-parametric hypothesis testing and effect-size measures to ensure rigorous, distribution-free comparisons.

Several key methodological choices guide this framework. First, the Westermo Test Results Dataset is selected as the primary industrial benchmark, supported by ABB Robotics (Paint Control and IOF/ROL) and a parameterized synthetic testbed, based on five selection criteria: industrial or embedded origin, black-box observability of durations and verdicts, metadata sufficient for deterministic component mapping, established precedent in TCP literature, and public availability for replication. Alternative datasets from pure software continuous integration (such as Google GSDTSR), virtual simulation (such as SDC-Scissor), or white-box unit testing (such as SIR and Defects4J) are excluded because they lack physical hardware-rig context or violate black-box constraints.

Second, NSGA-II is chosen over single-objective greedy heuristics and exact optimization solvers. Ordering tests under sequence-dependent setup costs is a combinatorial problem related to the Traveling Salesman Problem, where exact mathematical solvers do not scale cleanly to suites of 100 or more tests within practical nightly windows. Single-objective greedy rules also suffer from narrow bias, because fault-greedy ordering ignores expensive setup switches whereas setup-greedy ordering delays fault detection. Multi-objective permutation NSGA-II avoids fixing arbitrary weights beforehand and exposes a Pareto front of trade-off schedules. Because future test verdicts and actual durations are unknown before running a session, candidate selection from the Pareto front is evaluated using strictly prior-only estimates, comparing objective endpoints alongside normalized geometric-knee and nearest-to-ideal compromise rules.

Third, non-parametric statistical methods are selected instead of parametric tests such as the t-test or ANOVA. Prioritization metrics including normalized makespan, APFDc, and budget-constrained recall are bounded or skewed across sessions and stochastic seeds, violating normality assumptions. Paired two-sided Wilcoxon signed-rank tests are therefore used when comparing Cost-Aware NSGA-II against seed-matched stochastic baselines, while two-sided Mann-Whitney U tests are used against deterministic single-run baselines. Vargha-Delaney A12 quantifies practical effect size, and Holm step-down correction controls family-wise error across multiple baseline comparisons within each suite and metric.

### `[INSTRUCTIONS FOR CHEAPER MODEL - Section 3.2]`
- **Goal:** Keep or lightly polish the framework draft above (~450 to 550 words plus `Figure 3.1`).
- **Verify these four MQF 7 justifications remain explicit:**
  1. Why Westermo (primary) + ABB & Synthetic (secondary) over GSDTSR, SDC-Scissor, SIR/Defects4J.
  2. Why permutation NSGA-II over single-objective greedy rules and exact solvers.
  3. Why prior-only estimation plus endpoint, geometric-knee, and nearest-ideal compromise analysis.
  4. Why Wilcoxon signed-rank, Mann-Whitney U, Vargha-Delaney $\hat{A}_{12}$, and Holm correction over parametric tests.
- **Note for Figure 3.1:** Keep the exact UTM caption `Figure 3.1: Research Framework` below the diagram. Zero em-dashes, zero semicolons.

---

## 3.3 Dataset and Tools Overview

### `[PRE-VERIFIED DATA & TABLES TO INCLUDE]`

**Table 3.1: Overview of Primary and Secondary Evaluation Benchmarks**

| Benchmark | Role in Study | Raw Size / Scope | Native Fields Used | Setup-Component Mapping | Setup-Cost Regimes |
| --- | --- | --- | --- | --- | --- |
| Westermo Test Results Dataset (Primary) | Primary industrial chronological evaluation | 1,063,915 raw rows, 9 rigs (`system11` to `system96`), 361 unique test IDs, 45 sampled `N` + `M` sessions (8,558 raw instances, 8,276 unique valid runs) | `jid`, `system`, `sessiontype`, `rel`, `sstarted`, `oid`, `tid`, `path`, `parameters`, `result`, `ostarted`, `oduration` | `wordNNNN` tokens from `path`, `rig:<system>`, and `parameter:<parameters>` (`cfg_signature` + `sys_profile`) | `0.2x` (low), `1.0x` (medium), `5.0x` (high) calibrated from prior predicted runtimes |
| ABB Paint Control (Secondary) | Cross-domain industrial CI comparability | 25,594 rows, 89 unique test names, 352 cycles, 19.36% overall failure rate | Numeric `Name`, `Duration`, `Verdict` | Deterministic `Name mod 16` proxy cluster (16 clusters, 1 component per test) | `0.25x` (low), `1.0x` (medium), `2.0x` (high) of benchmark median runtime (25,736 native units) |
| ABB IOF/ROL (Secondary) | Cross-domain industrial CI comparability | 32,260 rows, 1,941 unique test names, 320 cycles, 28.79% overall failure rate | Numeric `Name`, `Duration`, `Verdict` | Deterministic `Name mod 16` proxy cluster (16 clusters, 1 component per test) | `0.25x` (low), `1.0x` (medium), `2.0x` (high) of benchmark median runtime (57,046 native units) |
| Synthetic Factorial Testbed (Secondary) | Controlled parameter sensitivity | 81 suites (`3 x 3 x 3 x 3` design), generator seed 42, $N \in \{50, 100, 200\}$ | Synthetic runtime, Dirichlet fault potential, component sets | Direct ground-truth component sampling (membership prob. `0.05`, `0.15`, `0.35`) | `0.25x` (low), `1.0x` (medium), `2.0x` (high) of median synthetic runtime |

**Verified Benchmark Facts (`DAT-01` to `DAT-04`):**
- **Westermo raw dataset:** `1,063,915` execution rows across `14` columns spanning February 1970 to August 1971 on `9` physical test systems (`system11` to `system96`). Raw verdict counts are `984,682` passing (`result = 0`, `92.55%`), `52,136` failing (`result = 1`, `4.90%`), `23,866` invalid (`result = 2`, `2.24%`), and `3,231` unmappable (`result = 3`, `0.30%`). Median raw `oduration` is `79` seconds, with `366` unique `wordNNNN` path tokens and `20` distinct `parameters` values (`p0-2` accounts for `306` of `361` tests).
- **Westermo `sys_profile` and `cfg_signature` (`DEC-11`):** Because Westermo lacks native setup-time measurements, hardware and configuration context is derived deterministically without NLP. `sys_profile` summarizes rig capability constraints per system from `result = 3` (unmappable) records and `path`/`parameters` prefixes. `cfg_signature` builds each test instance's component set $A(T_i)$ from canonical `wordNNNN` path tokens, `rig:<system>`, and `parameter:<parameters>`.
- **ABB Robotics (`Paint Control`, `IOF/ROL`):** Obtained from the RETECS repository (`Spieker et al., 2017`). Neither dataset provides native component metadata, so numeric `Name` is mapped to `Name mod 16` proxy clusters (`16` components) strictly for cross-domain comparability and sensitivity checks, not as inferred physical robot subsystems.
- **Synthetic Factorial Testbed (`DAT-04`):** Generates `81` suites (`3 x 3 x 3 x 3`, generator seed `42`) across suite sizes $N \in \{50, 100, 200\}$, setup ratios (`0.25x`, `1.0x`, `2.0x`), component sharing probabilities (`0.05` sparse, `0.15` medium, `0.35` dense), and Dirichlet fault concentrations (`10` balanced, `1` moderate, `0.15` skewed), using log-normal execution durations and setup costs.

**Table 3.2: Software Environment and Hardware Platform**

| Category | Component / Tool | Verified Version / Specification | Role in Research |
| --- | --- | --- | --- |
| Programming Language | Python | `3.12.10` | Core implementation of cost model, pipelines, and experiments |
| Multi-Objective Optimization | `pymoo` | `0.6.2` | NSGA-II framework, permutation operators (`OX`, `Inversion`), repair |
| Numerical & Data Processing | `numpy`, `pandas`, `pyyaml` | `2.2.6`, `2.2.3`, `6.0.4` | Array math, dataset loading, chronological filtering, CSV manifests |
| Statistical Analysis & Plotting | `scipy`, `matplotlib` | `1.15.2`, `3.9.4` | Wilcoxon, Mann-Whitney U, Pareto and sensitivity visualizations |
| Automated Testing | `pytest` | `9.2.0` | Unit verification of cost equations, metrics, and optimizer invariants |
| Hardware Platform | Personal Desktop PC | Intel Core i5-10400F CPU, 32 GB RAM, NVIDIA GeForce GTX 1660 GPU, Windows OS | Local execution of data pipelines, multi-seed experiments, and statistical runs |

### `[INSTRUCTIONS FOR CHEAPER MODEL - Section 3.3]`
- **Goal:** Write **4 to 5 short paragraphs (~320 to 420 words)** introducing `Table 3.1` and `Table 3.2`.
- **Must cover:**
  1. The primary Westermo dataset (`1,063,915` rows, `9` rigs, verdict codes `0`–`3`, median `79` s duration) and how `sys_profile` and `cfg_signature` derive deterministic setup metadata without NLP.
  2. How secondary ABB Robotics (`Name mod 16` proxy clusters) and the `81`-suite synthetic factorial generator complement Westermo while clearly distinguishing proxy/synthetic assumptions from measured hardware times.
  3. The Python `3.12.10` / `pymoo 0.6.2` software stack and desktop workstation (`Table 3.2`), noting unit verification of cost-model, metric, and optimizer invariants via `pytest`.
- **CRITICAL GUARDRAILS:**
  - Do **not** mention NLP, Word/Excel files, hearing aids, or any specific `pytest` passing test count (do not write "115 passing tests" or "135 passing tests").
  - Zero em-dashes, zero semicolons.

---

## 3.4 Proposed Method and Baselines

### `[PRE-VERIFIED DATA & TABLES TO INCLUDE]`

- **Conceptual Cost Model & Physical Assumption (`DEC-03` / `A1`):**
  - Each test case $T_i$ is modeled in black-box form by its identifier, required component set $A(T_i)$, fixed per-test runtime $R(T_i) = E(T_i) + \rho(T_i)$ (execution time plus mandatory non-shareable reset), and prior-estimated fault-detection potential $F(T_i)$.
  - Transition cost follows **Exclusive Active-Rig Isolation with Folded Teardown (`A1`)**: only $A(T_{i-1})$ remains active after test $T_{i-1}$, unused components $A(T_{i-1}) \setminus A(T_i)$ are cleared to guarantee clean isolation, shared components $A(T_i) \cap A(T_{i-1})$ remain mounted at zero cost, and only newly needed components $A(T_i) \setminus A(T_{i-1})$ incur setup cost $S(c)$. Teardown is folded into $S(c)$ rather than introducing an unmeasured separate parameter.
  - Formal equations (`Eq. (4.1)` to `Eq. (4.3)`) and the 5-test analytical proof are presented in `CHAPTER 4`.
- **Scope Boundaries (`DEC-07`, `DEC-08`, `DEC-09`):**
  - Every prioritizer generates a **complete permutation** of all valid tests in the suite (`DEC-07`). Time limits (`25%`, `50%`, `75%`) are applied strictly as post-prioritization cutoffs.
  - Explicit test-to-test blocking dependencies (`DEC-08`) and NLP extraction (`DEC-09`) are outside scope.

**Table 3.3: Compared Prioritization Algorithms and Cost Assumptions**

| Algorithm Label | Category | Setup-Cost Modeling | Fault-History Use | Output Type | Role in Evaluation |
| --- | --- | --- | --- | --- | --- |
| `unoptimized` | Recorded Baseline | Evaluated with sequence-dependent model | None (recorded `ostarted` order) | Single sequence | Reference baseline (`normalized makespan = 1.0`) |
| `random` | Uninformed Stochastic | Evaluated with sequence-dependent model | None | Single sequence per seed (`42` to `51`) | Lower-bound stochastic baseline |
| `fault-greedy` | Single-Objective Greedy | Ignored during ordering | Sorts by descending predicted fault potential | Single sequence | Fault-first extreme baseline |
| `setup-greedy` | Single-Objective Greedy | Nearest incremental step cost (`A1`) | Tie-breaker only (descending fault potential) | Single sequence | Setup-first extreme baseline |
| `cost-unaware-nsga2` | Multi-Objective Baseline | Fixed standalone setup sum + runtime (no sharing) | Joint objective (`-APFDc` under fixed costs) | Pareto front per seed | Cost-unaware evolutionary baseline |
| `cost-aware-nsga2` | Proposed Method | Full sequence-dependent reuse (`A1`) | Joint objective (`-APFDc` under sequence costs) | Pareto front per seed | Proposed cost-aware multi-objective optimizer |

**Table 3.4: NSGA-II Algorithmic Configuration**

| Parameter | Experimental Setting (`EXP-04` / `EXP-03`) | Implementation Notes (`src/cost_nsga2.py`) |
| --- | --- | --- |
| Chromosome representation | Complete permutation of $[0, \dots, N-1]$ | Repaired and deduplicated (`_permutation_repair`, `eliminate_duplicates=True`) |
| Objectives | Minimize `(TotalTime(L), -APFDc(L))` | Sequence-dependent step costs for `cost-aware-nsga2`, fixed standalone costs for `cost-unaware-nsga2` |
| Population size (`pop_size`) | `20` | Library default supports `50` for standalone scalability runs |
| Generations (`n_generations`) | `20` | Persistent seeded RNG across generations (`DEC-11` fix) |
| Crossover operator & rate | Order Crossover (`OX`), `p = 0.9` | `PMX` also implemented in `src/cost_nsga2.py` |
| Mutation operator & rate | `Inversion` mutation, `p = 1 / N` per individual | `Swap` mutation also implemented in `src/cost_nsga2.py` |
| Heuristic seeding (`cost-aware-nsga2`) | `unoptimized`, `setup-greedy`, `fault-greedy` | Seeded into initial population alongside random permutations (`DEC-11`) |
| Random seeds | `10` fixed seeds (`42` to `51`) | Identical seeds shared across `random`, `cost-unaware-nsga2`, and `cost-aware-nsga2` |

### `[INSTRUCTIONS FOR CHEAPER MODEL - Section 3.4]`
- **Goal:** Write **4 to 5 short paragraphs (~320 to 420 words)** introducing `Table 3.3` and `Table 3.4`.
- **Must cover:**
  1. Conceptual overview of the sequence-dependent cost model, Assumption `A1`, and scope boundaries (`DEC-07`, `DEC-08`, `DEC-09`), pointing to `CHAPTER 4` for `Eq. (4.1)`–`Eq. (4.3)`.
  2. How `cost-aware-nsga2` works (permutation encoding, repair, duplicate elimination, `OX` crossover, `inversion` mutation, heuristic seeding, and bi-objective `(TotalTime(L), -APFDc(L))` fitness).
  3. How the five baselines (`unoptimized`, `random`, `fault-greedy`, `setup-greedy`, and `cost-unaware-nsga2`) behave and why `cost-unaware-nsga2` fails to exploit component sharing.
- **Forbidden:** Do not copy Chapter 4 runtime numbers (e.g., `2.613 s`) or numerical proof tables into Chapter 3. Zero em-dashes, zero semicolons.

---

## 3.5 Experimental Design and Procedure

### `[PRE-VERIFIED FACTS TO INCLUDE]`
- **Step-by-Step Primary Westermo Chronological Procedure (`DEC-11`, `DEC-12`):**
  1. **Session Filtering:** Filter raw Westermo logs to nightly executions (`sessiontype = 'N'`) on the main release branch (`rel = 'M'`) within the final `365`-day evaluation window.
  2. **Chronological Sampling:** Select up to `5` evenly spaced sessions per rig across all `9` systems (`system11` to `system96`), requiring at least `50` outcome instances and at least one preceding completed actionable nightly outcome on the same rig and release. This yields `45` target sessions containing `8,558` outcome instances (`57` to `398` per session): `7,440` passing, `837` failing, `248` invalid, and `33` unmappable.
  3. **Valid-Run Deduplication:** Exclude invalid (`result = 2`) and unmappable (`result = 3`) outcomes, and retain the final valid `{0, 1}` run per `(tid, parameters)` ordered by `(ostarted, oid)`, yielding `8,276` prioritized test-configuration instances (`56` to `398` per session). Five of the `45` sessions contain zero target failures and are kept for makespan analysis while excluded from detection inference (`40` detection-eligible sessions). State clearly that this final-valid-run filter uses target result codes retrospectively to define benchmark instances.
  4. **Prior-Only Feature Estimation (`DEC-12`):** Using strictly earlier completed actionable nightly outcomes on the same `(system, rel)` (`completed_at < session_start`), estimate each instance's fault risk and predicted runtime via three-level fallback: exact `(system, rel, tid, parameters)` (`99.5%`), same-test `(system, rel, tid)` (`0.0%`), and rig/release history (`0.4%`). Target outcomes and target durations never enter predicted features.
  5. **Setup-Cost Calibration (`DEC-11`, `DEC-12`):** Rebuild component sets $A(T_i)$ from each instance's `path`, `system`, and `parameters`. Calibrate equal per-component setup cost $S(c)$ along the recorded `ostarted` order using prior-history predicted runtimes so that total setup cost divided by total predicted execution time matches `0.2x` (low), `1.0x` (medium), or `5.0x` (high).
  6. **Prioritizer Execution & Dual Scoring:** Run all six algorithms across `10` seeds (`42` to `51`) on `45 sessions x 3 regimes = 135` session-regime suites, producing `24,142` raw candidate rows. Record both **prior-estimate metrics** (for candidate selection) and **realized target metrics** (from observed `oduration` and `result = 1`, strictly for post-selection scoring).
  7. **Pareto Candidate & Compromise Selection (`EXP-02`, `EXP-05`):** For objective-specific comparisons (`EXP-02`), pick the per-seed candidate maximizing or minimizing the corresponding prior-estimate metric (`minimum-predicted-makespan` for makespan, `maximum-predicted-apfdc` / `Recall` for detection). For Pareto compromise analysis (`EXP-05`), min-max normalize `(predicted_makespan, predicted_apfdc)` to `[0, 1]` on each of the `1,350` `(session, regime, seed)` Pareto fronts (`45 x 3 x 10`), and compare objective extremes against the **geometric knee** (maximum perpendicular distance to the extreme-joining line, with `degenerate` and `no-clear-knee` guards) and the **nearest-ideal point** (`(0, 1)` Euclidean distance sensitivity check).
- **Secondary Exploratory Design (`EXP-03` Synthetic Sensitivity):**
  - Run all six approaches across the `81` synthetic suites (`3` sizes $\times$ `3` setup ratios $\times$ `3` sharing densities $\times$ `3` fault skews, generator seed `42`) $\times$ `10` optimizer seeds (`42` to `51`) with `pop_size = 20` and `n_generations = 20`, averaging factor effects to isolate sensitivity under known ground-truth component structures.

### `[INSTRUCTIONS FOR CHEAPER MODEL - Section 3.5]`
- **Goal:** Write **5 to 6 clear paragraphs (~400 to 500 words)** walking cleanly through Steps 1 to 7 of the Westermo experimental design and procedure, followed by 1 concise paragraph on the secondary `81`-suite synthetic sensitivity matrix.
- **Must highlight:**
  1. Exact numbers (`45` sessions, `9` rigs, `8,558` raw instances, `8,276` unique valid instances, `5` zero-failure sessions, `40` detection-eligible sessions, `99.5%` exact prior history, `0.2x / 1.0x / 5.0x` regimes, `135` suites, `10` seeds `42` to `51`, `24,142` raw rows, `1,350` Pareto fronts).
  2. Clear separation between prior-only selection and post-selection realized evaluation (`DEC-12`), plus honest disclosure of the retrospective final-valid-run filter and distinction between objective-specific endpoints and compromise rules (`EXP-05`).
- **Forbidden:** Do not report Chapter 4 realized makespan or APFDc outcomes here. Zero em-dashes, zero semicolons.

---

## 3.6 Evaluation Metrics and Statistical Validation

### `[PRE-VERIFIED DATA & TABLES TO INCLUDE]`

**Table 3.5: Evaluation Metrics and Post-Hoc Budget Definitions**

| Metric | Optimization / Evaluation Role | Definition and Direction | Scope / Notes |
| --- | --- | --- | --- |
| Total Testing Time (`Makespan`) & Normalized Makespan | Objective 1 (Minimize) & Efficiency Metric | Total sequence-dependent setup plus runtime (`Eq. 4.3`), normalized by dividing by `unoptimized` makespan (`< 1.0` improves over recorded order) | Evaluated on all `45` Westermo sessions (`135` suites) |
| Cost-Cognizant APFD (`APFDc`) | Objective 2 (Maximize `-(-APFDc)`) & Effectiveness Metric | Fault detection weighted by cumulative sequence-dependent step costs (`[0, 1]`, higher is better) | Evaluated on `40` detection-eligible sessions (`120` suites, excluding `5` zero-failure sessions) |
| `Recall@25%`, `Recall@50%`, `Recall@75%` | Bounded-Horizon Early Detection Metrics | Fraction of total session failures detected before cumulative step cost exceeds `25%`, `50%`, or `75%` of `unoptimized` baseline makespan (complete-step fit rule, no partial credit) | Post-hoc cutoff on complete permutations (`DEC-07`), evaluated on `40` detection-eligible sessions |
| Algorithm Runtime (`seconds`) | Computational Feasibility Metric | Wall-clock execution time per prioritizer run | Logged in raw CSV for scalability verification |

**Statistical Analysis Protocol (`src/statistics.py`, `experiments/run_exp02.py`):**
- **Pairwise comparison matrix:** `cost-aware-nsga2` is compared against each of the `5` baselines per suite and per metric (`makespan`, `apfdc`, `recall_25`, `recall_50`, `recall_75`), yielding `3,075` comparisons in the primary Westermo `EXP-02` analysis (`135` makespan suites $\times$ `5` baselines + `120` detection suites $\times$ `4` detection metrics $\times$ `5` baselines).
- **Hypothesis tests ($\alpha = 0.05$):**
  - **Paired two-sided Wilcoxon signed-rank test** against seed-matched stochastic baselines (`random`, `cost-unaware-nsga2`, $n = 10$ paired seeds).
  - **Two-sided Mann-Whitney U test** against deterministic baselines (`unoptimized`, `fault-greedy`, `setup-greedy`), noting that comparing `10` seeds against `1` fixed baseline limits power so non-significance does not prove equivalence.
- **Multiple-comparison correction:** **Holm step-down correction** applied across the `5` baselines within each suite and metric.
- **Practical effect size:** **Vargha-Delaney $\hat{A}_{12}$**, estimating the probability that `cost-aware-nsga2` outperforms the baseline (`lower_is_better=True` for makespan, `lower_is_better=False` for `APFDc` and `Recall@Budget`, where $\hat{A}_{12} > 0.5$ favors `cost-aware-nsga2`).
- **Interpretation caveats:** Zero-failure sessions (`5` of `45`) are excluded from `APFDc` and `Recall@Budget` inference because detection metrics are undefined when zero faults occur, while remaining in makespan comparisons. Furthermore, because the `45` sessions reuse `9` rigs across chronological history and `3` setup regimes, suite-level significance counts are descriptive summaries rather than independent system trials.

### `[INSTRUCTIONS FOR CHEAPER MODEL - Section 3.6]`
- **Goal:** Write **3 to 4 short paragraphs (~250 to 320 words)** introducing `Table 3.5` and explaining the `EXP-02` statistical validation protocol and its interpretation boundaries.
- **Must cover:**
  1. Definitions and interpretation of `Makespan` / normalized makespan, sequence-aware `APFDc`, `Recall@25%/50%/75%` (complete-step cutoff, `DEC-07`), and runtime.
  2. Why `3,075` pairwise comparisons arise (`135` makespan suites and `120` detection suites across `5` baselines).
  3. Wilcoxon signed-rank vs. Mann-Whitney U, Holm correction, Vargha-Delaney $\hat{A}_{12}$, deterministic-baseline power limits, zero-failure exclusion, and rig/history dependence caveats.
- **Forbidden:** Do not state any observed `p`-values, `A12` medians, or win counts from Chapter 4. Zero em-dashes, zero semicolons.

---

## 3.7 Chapter Summary

### `[FRAMEWORK DRAFT - READY FOR REVIEW / POLISH]`

This chapter presented the six-phase black-box research methodology used to model sequence-dependent hardware setup costs and evaluate cost-aware test case prioritization. Section 3.2 introduced the overall research framework and justified the selection of benchmarks, permutation NSGA-II, prior-only Pareto compromise analysis, and non-parametric statistical methods. Section 3.3 detailed the primary Westermo dataset, the secondary ABB Robotics and synthetic sensitivity benchmarks, and the Python software and desktop hardware environment. Section 3.4 defined the active-rig setup-cost model, scope boundaries, Cost-Aware NSGA-II configuration, and five comparison baselines. Section 3.5 outlined the chronological `N` and `M` evaluation procedure, prior-only setup calibration, and Pareto candidate selection rules, while Section 3.6 specified the evaluation metrics and statistical testing protocol. Building on this methodology, CHAPTER 4 presents the formal cost equations, verified analytical proofs, and empirical results.

### `[INSTRUCTIONS FOR CHEAPER MODEL - Section 3.7]`
- Keep `3.7 Chapter Summary` to **1 concise paragraph (~120 to 160 words)** matching the style of `2.7 Chapter Summary`.
- Verify zero em-dashes, zero semicolons, and accurate section references (`Section 3.2` through `Section 3.6`, bridging to `CHAPTER 4`).
