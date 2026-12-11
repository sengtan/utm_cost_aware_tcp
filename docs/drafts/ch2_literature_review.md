# Chapter 2 Draft & Cheaper-Model Authoring Guide (`THS-02C`)

> **Purpose:** Ready-to-use Chapter 2 structure, pre-verified tables, reference pack, and step-by-step instructions so smaller/cheaper models (e.g., Gemini Flash / Flash-Lite) can expand each section cleanly without inventing citations, reverting to outdated hearing-aid/NLP assumptions, or missing thesis milestones (`DEC-01`–`DEC-12`, `EXP-04`, `EXP-05`).
> **Benchmark Standard:** Structured to match the depth, comparative synthesis tables, and Gap-to-RO traceability of Dr. Johanna Binti Ahmad's supervised UTM Master's thesis style (e.g., ~18–23 pages, thematic subsections, criterion coverage matrices, and explicit Gap → RQ/RO mapping).

---

## Global Instructions for Cheaper Models (Paste Above Every Prompt)

1. **Strict Citation Lock:** Cite **only** papers listed in the *Allowed Citations & Verified Reference Pack* below (or already verified in the existing thesis draft). **Never** invent paper titles, authors, years, DOIs, or reported accuracy/speedup numbers from memory.
2. **Scope Rules (`DEC-01`–`DEC-12`):**
   - Domain is **hardware-dependent / embedded systems** (industrial networking, robotics, HiL), **not** proprietary hearing-aid Excel files or NLP precondition extraction (`DEC-01`, `DEC-09`).
   - Prioritization is strictly **black-box** (uses execution durations, historical pass/fail outcomes, and setup-component sets — **no** source-code coverage or AST diffs).
   - Evaluates **complete test-suite permutations** with post-hoc `25% / 50% / 75%` time-budget cutoffs (`DEC-07`), and assumes **no test-to-test blocking dependencies** (`DEC-08`).
   - Cost model uses **Exclusive Active-Rig Isolation with Folded Teardown (`A1`, `DEC-03`)**: $A(T_i) \setminus A(T_{i-1})$ transition setup cost + fixed per-test runtime $R(T_i)$.
   - Empirical evaluation uses **Westermo (`sessiontype=='N'`, `rel=='M'`, 45 recent nightly sessions across 9 rigs, prior-only estimation, `0.2x / 1.0x / 5.0x` setup regimes)** (`DEC-11`, `DEC-12`), **ABB Robotics (Paint Control & IOF/ROL)** (`DEC-04`), an **81-suite synthetic factorial testbed** (`DEC-06`), non-parametric statistics (`EXP-02`), and **Pareto knee/nearest-ideal compromise analysis** (`EXP-05`).
3. **Do Not Fabricate Experimental Findings in Ch. 2:** Chapter 2 reviews existing literature and ends by motivating the research gaps. Any mention of `"Present study"` in comparative tables must state what is evaluated/modeled (e.g., `"Evaluated in Ch. 4"`), without inventing Chapter 4 result numbers.
4. **UTM Formatting Conventions:**
   - Captions use `Table 2.1`, `Table 2.2`, etc. (above tables).
   - Keep prose objective, formal third-person academic English (avoid `"I"`, `"we"`, `"a lot of"`, or conversational fillers).
   - In Word assembly, short single/opening paragraphs use `Para 2 lines` and multi-sentence concluding paragraphs use `Para 4 lines`.

---

## Target Chapter 2 Outline

* `2.1 Introduction`
* `2.2 Fundamentals of Test Case Prioritization (TCP)` *(or `2.1.1.1` if retaining strict `2.1.1` nesting)*
  * `2.2.1 TCP Categorization and White-Box vs. Black-Box Constraints`
  * `2.2.2 Evaluation Metrics and Time-Budget Formulations (APFD, APFDc, Recall@Budget)`
* `2.3 State-of-the-Art in Test Case Prioritization`
  * `2.3.1 Embedded, Hardware-in-the-Loop, and Industrial CI TCP`
  * `2.3.2 Configuration-Aware and Cost-Cognizant TCP`
  * `2.3.3 Multi-Objective Evolutionary TCP (NSGA-II) and Pareto Compromise Selection`
  * `2.3.4 Summary of Surveyed Literature (Table 2.1 & Table 2.2)`
* `2.4 Comparative Analysis of Cost Models, Baselines, and Benchmarks` *(Table 2.3 & Table 2.4)*
* `2.5 Limitations of Existing Approaches`
* `2.6 Research Gaps and Mapping to Research Objectives` *(Table 2.5)*
* `2.7 Chapter Summary`

> **Note on UTM Template Heading Numbers:** `docs/thesis_task_instructions.md` (`THS-02A`) lists `2.1 Introduction`, `2.1.1 State-of-the-Arts`, `2.2 Limitation`, `2.3 Research Gap`. If you must keep those exact 4 top-level headings, simply nest Sections `2.2`–`2.4` above as `2.1.1.1`–`2.1.1.4` under `2.1.1 State-of-the-Arts`, rename `2.5` → `2.2 Limitation`, `2.6` → `2.3 Research Gap`, and add `2.4 Chapter Summary`. Both layouts contain the exact same content.

---

## Section-by-Section Draft & Cheaper-Model Instructions

### Section 2.1: Introduction

#### Drafted Text (Ready to Use / Lightly Polish)
Hardware-dependent and embedded systems—ranging from industrial network devices and robotics controllers to automotive and medical hardware-in-the-loop (HiL) platforms—require rigorous regression testing as software and firmware evolve. As test suites expand, executing every test case within tight release schedules becomes impractical due to constraints on testing rigs, human effort, and execution time (Dirim, Ozener, & Sozer, 2023). Test Case Selection (TCS), Test Case Minimization (TCM), and Test Case Prioritization (TCP) have therefore been widely studied to improve testing efficiency without sacrificing fault detection capability. Unlike TCS and TCM, which permanently or temporarily omit test cases, TCP reorders the complete test suite so that fault-revealing or high-value tests execute earlier, preserving full test coverage while accelerating feedback (Elbaum, Malishevsky, & Rothermel, 2002).

This chapter critically reviews the literature that frames and motivates cost-aware TCP for hardware-dependent systems along two intersecting threads. The first thread examines how black-box, history-based, and industrial continuous integration (CI) TCP approaches prioritize test suites without source-code coverage, and why physical hardware configuration and setup switching introduce sequence-dependent costs ignored by standard software-centric models. The second thread examines multi-objective evolutionary prioritization—specifically Non-dominated Sorting Genetic Algorithm II (NSGA-II)—together with cost-cognizant evaluation metrics and Pareto compromise selection. By synthesizing these threads, the chapter identifies concrete algorithmic and benchmark gaps that directly map to the research questions and objectives defined in Chapter 1.

#### `[INSTRUCTION FOR CHEAPER MODEL — Section 2.1]`
- Keep the two paragraphs above as-is or adjust transitions only if heading numbers are changed to `2.1.1` vs `2.2–2.6`. Ensure the final two sentences signpost every section in Chapter 2 in exact numerical order. (~200–250 words total.)

---

### Section 2.2: Fundamentals of Test Case Prioritization (TCP)

#### `[INSTRUCTION FOR CHEAPER MODEL — Section 2.2]`
- **Input to preserve:** Reuse the existing `2.1.1.1 Fundamentals of Test Case Prioritization (TCP)` paragraphs from the current thesis draft (`Pan et al., 2021`; `Zhang et al., 2022`; `Stallbaum et al., 2008`; `Islam et al., 2012`; `Jiang et al., 2015`; `Parashar et al., 2012`; `Henard et al., 2016`; `Lu et al., 2016`; `Hemmati et al., 2013`; `Philip et al., 2019`; `Elbaum et al., 2002`; `Shah et al., 2011`).
- **Required additions & fixes (~350–450 words):**
  1. Fix phrasing in the opening paragraph: remove `"The user's problem of having 'a lot of tests'..."` (replace with formal academic phrasing: `"The industrial challenge of managing large test suites under strict time and hardware-resource constraints..."`).
  2. In `2.2.1`, explicitly conclude why **White-box TCP (WTCP)** is unsuitable for hardware-dependent system testing when firmware/vendor source code is unavailable or instrumentation perturbs real-time behavior, motivating **Black-box TCP (BTCP)** driven by historical verdicts, execution durations, and test-environment metadata.
  3. Add **`2.2.2 Evaluation Metrics and Time-Budget Formulations`**:
     - Explain **APFD** (`Elbaum et al., 2002`; `Mahapatra & Tripathy, 2013`) and why it assumes uniform test costs and equal fault severities.
     - Explain **APFDc** (`Elbaum, Malishevsky, & Rothermel, 2001`), which weights fault detection by variable test execution costs, and point out its implicit limitation when applied naively: standard `APFDc` assumes each test's cost $c_i$ is fixed and independent of its predecessor, whereas in hardware-dependent testing the effective step cost depends on the setup transition from $T_{i-1}$ to $T_i$.
     - Explain **time-budgeted evaluation (`Recall@Budget` / `Faults@Budget`)**: while TCP outputs a complete permutation of all $N$ tests (`DEC-07`), practical regression windows terminate testing after an elapsed budget $B$ (e.g., 25%, 50%, or 75% of unoptimized makespan), making early cumulative setup+execution efficiency critical.

---

### Section 2.3: State-of-the-Art in Test Case Prioritization

> **Authoring Strategy:** Replace the disconnected "10-paper sequential list" in the old draft with **three focused thematic subsections** (`2.3.1`–`2.3.3`) plus a brief contrast with general software TCP, followed by **Table 2.1** and **Table 2.2**.

#### 2.3.1 Embedded, Hardware-in-the-Loop, and Industrial CI TCP
##### `[INSTRUCTION FOR CHEAPER MODEL — Section 2.3.1]`
- **Target length:** ~600–800 words (4–5 focused paragraphs).
- **Papers to synthesize (in logical order, NOT one-paper-per-paragraph summary dumps):**
  1. *Industrial CI & History-Based Black-Box TCP:*
     - `Elbaum, Rothermel, & Penix (2014)`: Pioneered pre-submit selection and post-submit prioritization in Google CI using lightweight historical failure/recency signals without code coverage.
     - `Spieker, Gotlieb, Marijan, & Mossige (2017)` (**RETECS**): Introduced online reinforcement learning for CI TCP using execution duration, last-run time, and failure history, and released the **ABB Robotics `Paint Control` and `IOF/ROL`** industrial benchmarks. Note explicitly that while RETECS tracks per-test duration and failure history, it does **not** record or model hardware component setup/reconfiguration dependencies between consecutive tests.
     - `Prado Lima & Vergilio (2020)`: Systematic mapping of CI TCP confirming the prevalence of history- and duration-based black-box features alongside strict feedback-time budgets.
     - `Chen et al. (2023)`: Demonstrated black-box TCP via execution log analysis when source code is inaccessible.
  2. *Embedded & Hardware-Dependent Industrial Systems (Westermo & Certification/HiL):*
     - `Strandberg, Afzal, Ostrand, Weyuker, & Sundmark (2017)` (**SuiteBuilder**): Showed at **Westermo** (networked embedded systems) that nightly system-level regression suites exceed overnight capacity unless prioritized by historical failure rates, recency, and change indicators.
     - `Strandberg (2022)`: Published the open-access **Westermo Test Results Dataset** (>1 million verdicts over 500+ consecutive days of nightly automated testing across physical embedded rigs), documenting real test outcomes (`pass`, `fail`, `invalid`, `unmappable`) and anonymized test paths/parameters. Emphasize that even this rich industrial benchmark logs total `oduration` without separating hardware setup/switching time from execution time.
     - `Torbunova, Strandberg, & Porres (2024)`: Combined static and dynamic prioritization using pairwise conditional failure probabilities evaluated directly on **Westermo, ABB Paint Control, and ABB IOF/ROL** (explicitly note this precedent for evaluating across these three industrial benchmarks, and note they used APFD without modeling setup-switching costs).
     - `Ozer & Buzluca (2024)`: Combined static and historical test-case features for embedded software TCP (`APFD`, `APFDc`, execution time), again treating test cost as static per-test duration.
     - `Dirim, Ozener, & Sozer (2023)`: Used Integer Linear Programming (ILP) and an `H2S` heuristic to allocate and sequence certification tests across multiple Smart TV hardware test stations (`APFD`, `APFDc`, total time), highlighting multi-station scheduling constraints—yet assuming static station allocation rather than component-level setup sharing across sequential tests on a shared rig.
     - `Khatiri et al. (2023)` (`SDC-Prioritizer`), `Caliebe, Herpel, & German (2012)`, and `Kukolj, Marinkovic, Popovic, & Bognar (2013)`: Briefly contrast virtual/simulation CPS prioritization (`SDC-Prioritizer` using road features and NSGA-II/GA in virtual simulation, lacking physical rig switching) and earlier embedded dependency/hybrid methods.
- **Key synthesis point to end `2.3.1`:** State clearly that across recent industrial/embedded TCP studies (2017–2024), researchers either evaluate on public CI logs (`Westermo`, `Paint Control`, `IOF/ROL`) without modeling component setup transitions, or study proprietary/station-level embedded schedules without open reproducible component-cost models.

#### 2.3.2 Configuration-Aware and Cost-Cognizant TCP
##### `[INSTRUCTION FOR CHEAPER MODEL — Section 2.3.2]`
- **Target length:** ~450–600 words (3–4 paragraphs).
- **Papers to synthesize:**
  1. `Elbaum, Malishevsky, & Rothermel (2001)` & `Parashar, Kalia, & Bhatia (2012)`: Early cost-cognizant TCP incorporates per-test execution duration into `APFDc` or time-aware ordering, implicitly assuming additive, order-independent test costs ($C(T_i)$ does not depend on $T_{i-1}$).
  2. `Qu, Cohen, & Rothermel (2008)` (*Configuration-aware regression testing*): Demonstrated that in configurable systems, test prioritization must account for system configurations rather than treating all test runs as configuration-agnostic.
  3. `Srikanth, Cohen, & Qu (2009)` (*Reducing Field Failures in System Configurable Software: Cost-Based Prioritization*): Explicitly argued that **switching or rebuilding configurations between tests incurs non-trivial setup overhead**, meaning greedy fault-first or coverage-first orderings can waste substantial time reconfiguring environments. Contrast their combinatorial software-configuration setting with **hardware-dependent rigs**, where tests share subsets of physical hardware/firmware components $A(T_i)$ and switching cost is proportional to newly required components $A(T_i) \setminus A(T_{i-1})$ (under exclusive active-rig isolation).
  4. `Majiran (2015)` & `Wang & Zhang (2024)` / `Naheed, Nadeem, & Zaman (2022)` / `Rajasingh, Kumar, & Srinivasan (2023)`: Briefly note that multi-perspective time-constrained TCP (`Majiran, 2015`) recognizes setup/context constraints, whereas contemporary software TCP papers (`Wang & Zhang, 2024` adaptive clustering; `Naheed et al., 2022` CP/DP requirements; `Rajasingh et al., 2023` white-box source-code selection/prioritization) remain designed for pure software environments where inter-test hardware reconfiguration cost is zero.

#### 2.3.3 Multi-Objective Evolutionary TCP (NSGA-II) and Pareto Compromise Selection
##### `[INSTRUCTION FOR CHEAPER MODEL — Section 2.3.3]`
- **Target length:** ~500–650 words (3–4 paragraphs).
- **Papers to synthesize:**
  1. *Why Multi-Objective Evolutionary Search:* Minimizing sequence-dependent total testing time (an NP-hard permutation scheduling problem related to TSP/SDST; `Garey & Johnson, 1979`) conflicts with maximizing early fault detection (`APFDc`). Single-objective greedy heuristics (`fault-greedy` or `setup-greedy`) optimize one criterion at the expense of the other, motivating Pareto-based multi-objective optimization.
  2. `Deb, Pratap, Agarwal, & Meyarivan (2002)` (**NSGA-II**): Introduce fast non-dominated sorting, elitism, and crowding-distance diversity preservation, explaining why NSGA-II is the standard baseline for two-objective permutation problems when exact ILP becomes intractable as $N$ grows.
  3. *NSGA-II and Metaheuristics in TCP:*
     - `Epitropakis, Yoo, Harman, & Burke (2015)`: Demonstrated empirically that Pareto-efficient multi-objective algorithms (including NSGA-II) outperform greedy baselines when balancing conflicting test criteria (coverage, fault history, execution cost).
     - `Marchetto, Islam, Asghar, Susi, & Scanniello (2016)`: Applied NSGA-II to balance technical/business fault discovery against test execution cost.
     - `Wang, Ali, Yue, Bakkeli, & Liaaen (2016)`: Applied resource-aware multi-objective search to industrial TCP, highlighting real-world hardware/resource constraints.
     - `Bajaj & Sangwan (2019)`: Systematic literature review confirming genetic algorithms and NSGA-II as dominant metaheuristics for TCP while noting sensitivity to representation, crossover/mutation operators, and parameter tuning.
     - Contrast briefly with alternative metaheuristics from your earlier draft: `Samad et al. (2021)` (MOPSO for white-box code coverage/time/faults), `Vescan et al. (2021)` (GA with functional requirement dependencies), and `Kumari, Jindal, & Sharma (2025)` (`GWO_TCO` combining Grey Wolf Optimization with TSP distance minimization—which models path cost but remains evaluated on white-box/open-source software benchmarks rather than hardware setup-sharing regimes).
  4. *Operationalizing Pareto Fronts via Knee / Compromise Selection:*
     - `Branke, Deb, Dierolf, & Osswald (2004)` (*Finding Knees in Multi-objective Optimization*): Explained that a Pareto front presents a family of non-dominated trade-offs rather than a single deployable order; "knee" points represent compromise solutions where marginal gain in one objective requires steep sacrifice in the other. Connect this directly to black-box TCP: a cost-aware NSGA-II produces a trade-off front between makespan and `APFDc`, requiring an explicit **prior-only** selection rule (such as objective endpoints, normalized geometric knee, or nearest-to-ideal point) evaluated on unseen target sessions rather than post-hoc target selection.

#### 2.3.4 Summary of Surveyed Literature (Pre-Verified Tables)

> **Cheaper-model instruction:** Copy `Table 2.1` and `Table 2.2` below **verbatim** (all typos from the old draft are already fixed, and all newly added papers are included).

**Table 2.1: Recent and Foundational Literature Related to Test Case Prioritization**

| Author | Algorithm / Methodology | Prioritization Factor | Dataset | Evaluation Metric |
| :--- | :--- | :--- | :--- | :--- |
| (Kumari, Jindal, & Sharma, 2025) | Grey Wolf Optimization Test Case Optimization (GWO_TCO) with TSP | 1. Fault coverage<br>2. Test execution time<br>3. Test suite size | 1. 17 open-source programs<br>2. 1 benchmark Flex dataset | 1. APFD<br>2. Fault coverage<br>3. Execution time efficiency<br>4. Percentage efficiency |
| (Torbunova, Strandberg, & Porres, 2024) | Combined static and dynamic TCP using pairwise conditional failure probabilities | 1. Historical test execution results<br>2. Pairwise test failure/pass correlations | 3 industrial-grade datasets: Westermo, Paint Control, IOF/ROL | APFD |
| (Ozer & Buzluca, 2024) | Feature-score TCP from static and historical attributes | 1. Static test-case features<br>2. Historical execution features | 1 embedded systems dataset | 1. APFD<br>2. APFDc<br>3. Execution time cost |
| (Wang & Zhang, 2024) | Cluster-based Adaptive Test Case Prioritization (CAP) | 1. Requirement coverage similarity<br>2. Real-time fault detection | 1. 1 open-source Java program<br>2. 3 industrial Java programs | 1. APFD<br>2. APFDc<br>3. Execution time cost |
| (Dirim, Ozener, & Sozer, 2023) | Integer Linear Programming (ILP) + H2S heuristic for multi-station allocation | 1. Test execution time<br>2. Fault coverage | Certification suites of 3 Smart TV applications | 1. Total test execution time<br>2. APFD<br>3. APFDc |
| (Khatiri et al., 2023) | SDC-Prioritizer (Single- and Multi-Objective GA) | 1. Static road features<br>2. Test diversity<br>3. Test execution time | 3 virtual SDC suites (BeamNG.AI, Driver.AI) | 1. APFD<br>2. APFDc<br>3. Prioritization & execution time |
| (Rajasingh, Kumar, & Srinivasan, 2023) | Multi-phase LS-GDA + FY-SSOA selection + ED-EPCA prioritization | 1. Source-code factors<br>2. Execution time<br>3. Fault proneness & requirements | Manually generated Java programs | 1. APFD<br>2. Execution time<br>3. Memory usage<br>4. Fitness value |
| (Naheed, Nadeem, & Zaman, 2022) | Requirements-based TCP using "Additional" coverage | 1. Customer priority<br>2. Developer priority<br>3. Requirements covered | 2 case studies (Process Flow Manager, ATM) | 1. Early requirements covered<br>2. Cumulative test weight |
| (Samad et al., 2021) | Multiobjective Particle Swarm Optimization (MOPSO) | 1. Execution time<br>2. Fault coverage<br>3. Code coverage | 3 open-source Java applications | 1. Total execution time<br>2. APFD<br>3. Code coverage |
| (Vescan et al., 2021) | Greedy and Genetic Algorithm TCP | Dependencies between functional requirements | 1. 3 synthetic suites<br>2. 1 SIR suite | 1. Relative cost<br>2. Number of tests |
| (Bajaj & Sangwan, 2019) | Systematic Literature Review of GA-based TCP | Genetic operators, fitness functions, representations | SLR (multi-study survey) | Survey of APFD, APFDc, time |
| (Spieker et al., 2017) | RETECS (Reinforcement Learning for CI TCP/TCS) | 1. Execution duration<br>2. Historical failure verdicts<br>3. Time since last execution | ABB Paint Control, ABB IOF/ROL, GSDTSR | NAPFD |
| (Strandberg et al., 2017) | SuiteBuilder modular industrial prioritizer | 1. Historical failures<br>2. Time since last execution<br>3. Change indicators | Westermo embedded WeOS nightly test suites | Faults detected within time window |
| (Marchetto et al., 2016) | Multi-objective NSGA-II TCP | 1. Technical & business fault criticality<br>2. Execution cost | Open-source software systems | 1. APFDc<br>2. Cumulative cost & coverage |
| (Wang et al., 2016) | Resource-aware multi-objective search TCP | 1. Fault detection<br>2. Execution time & test resource constraints | Industrial Cisco video-conferencing suites | 1. Cost-effectiveness<br>2. Resource utilization |
| (Epitropakis et al., 2015) | Pareto-efficient multi-objective TCP (NSGA-II, TAEA) | 1. Coverage & delta coverage<br>2. Fault history<br>3. Execution time | Open-source C/Java benchmarks (SIR) | 1. APFD<br>2. APFDc<br>3. Hypervolume |
| (Elbaum, Rothermel, & Penix, 2014) | Pre-submit RTS & post-submit CI TCP | 1. Historical failure rate<br>2. Execution window recency | Google continuous integration dataset | Fault detection delay & suite cost |
| (Srikanth, Cohen, & Qu, 2009) | Cost-based prioritization for configurable systems | 1. Configuration switching/setup cost<br>2. Fault severity | Configurable software systems | APFDc |

**Table 2.2: Classification of Surveyed Literature by Visibility and System Domain**

| Author | White / Black Box Based | Software / Embedded Based |
| :--- | :--- | :--- |
| (Kumari, Jindal, & Sharma, 2025) | Black-Box | Software |
| (Torbunova, Strandberg, & Porres, 2024) | Black-Box | Embedded / Industrial |
| (Ozer & Buzluca, 2024) | Black-Box | Embedded |
| (Wang & Zhang, 2024) | Black-Box | Software |
| (Dirim, Ozener, & Sozer, 2023) | Black-Box | Embedded |
| (Khatiri et al., 2023) | Black-Box | Embedded (Virtual CPS/SDC) |
| (Rajasingh, Kumar, & Srinivasan, 2023) | White-Box | Software |
| (Naheed, Nadeem, & Zaman, 2022) | Black-Box | Software |
| (Samad et al., 2021) | White-Box | Software |
| (Vescan et al., 2021) | White-Box | Software |
| (Spieker et al., 2017) | Black-Box | Embedded / Industrial (ABB) |
| (Strandberg et al., 2017) | Black-Box | Embedded / Industrial (Westermo) |
| (Marchetto et al., 2016) | White-Box | Software |
| (Wang et al., 2016) | Black-Box | Embedded / Industrial |
| (Epitropakis et al., 2015) | White-Box | Software |
| (Elbaum, Rothermel, & Penix, 2014) | Black-Box | Software (CI) |
| (Srikanth, Cohen, & Qu, 2009) | Black-Box | Configurable Software |

---

### Section 2.4: Comparative Analysis of Cost Models, Baselines, and Benchmarks

#### `[INSTRUCTION FOR CHEAPER MODEL — Section 2.4]`
- **Target length:** ~350–450 words introducing `Table 2.3` and `Table 2.4` (mirrors the sample thesis's `Table 2.4`, `Table 2.5`, `Table 2.6` comparative positioning).
- **What to write:**
  1. Explain how `Table 2.3` contrasts representative prioritization families (`Random`, `Fault-Greedy`, `Setup-Greedy`, `Static-Cost / Cost-Unaware NSGA-II`, `CI/Embedded Industrial TCP`, and `Configuration-Aware TCP`) against the **Present Study** across six technical properties: Black-box applicability, Sequence-dependent setup sharing ($A(T_i) \setminus A(T_{i-1})$), Fault-potential awareness, Multi-objective Pareto search, Prior-only chronological calibration (no target leakage), and Knee/compromise evaluation.
  2. Explain how `Table 2.4` summarizes public TCP benchmark datasets (`Westermo`, `ABB Paint Control & IOF/ROL`, `Smart TV Certification`, `SDC-Scissor`, `Google GSDTSR`, `SIR`) and justifies why **Westermo + ABB Robotics + Controlled Synthetic Factorial Suites** satisfy industrial embedded origin, black-box observability, component-mapping metadata, and reproducibility (`DEC-04`), while explaining that none provide native component-level setup times—necessitating transparent sensitivity regimes (`0.2x / 1.0x / 5.0x`) and controlled simulation.

**Table 2.3: Criterion and Capability Coverage Across Prioritization Approaches**

| Approach / Representative Study | Black-Box Inputs | Sequence-Dependent Setup Sharing | Historical Fault Awareness | Multi-Objective Pareto Search | Prior-Only / Non-Leaking Evaluation | Pareto Compromise / Knee Analysis |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Random Ordering | Yes | No | No | No | N/A | No |
| Fault-Potential Greedy (e.g., History-based) | Yes | No | Yes | No | Yes | No |
| Setup-Greedy (Nearest Configuration) | Yes | Yes | Partial (tie-break) | No | Yes | No |
| Cost-Unaware NSGA-II (Static Cost; e.g., Bajaj & Sangwan, 2019) | Yes | No | Yes | Yes | Yes | No |
| Industrial CI TCP (Spieker et al., 2017; Torbunova et al., 2024) | Yes | No | Yes | No | Yes | No |
| Multi-Station Embedded ILP (Dirim et al., 2023) | Yes | Partial (station allocation) | Yes | No (scalar/ILP) | Yes | No |
| Configuration-Cost TCP (Srikanth et al., 2009) | Yes | Partial (config switch) | Yes | No | No | No |
| **Present Study (Cost-Aware NSGA-II)** | **Yes** | **Yes ($A(T_i) \setminus A(T_{i-1})$)** | **Yes** | **Yes** | **Yes** | **Yes** |

**Table 2.4: Comparison of Public Benchmarks Used in TCP Research**

| Benchmark / Source | Domain | Native Inputs Available | Native Setup-Component / Switch Times | Suitability for Black-Box Hardware-Setup TCP |
| :--- | :--- | :--- | :--- | :--- |
| **Westermo** (Strandberg, 2022; Torbunova et al., 2024) | Industrial networked embedded systems | Execution duration (`oduration`), pass/fail/invalid/unmappable verdicts, `system`, `path`, `parameters` | No (requires transparent metadata derivation) | **Primary:** Rich real rig/path/parameter metadata supports deterministic `sys_profile` and `cfg_signature` mapping |
| **ABB Paint Control & IOF/ROL** (Spieker et al., 2017) | Industrial robotics automation | Per-cycle durations, pass/fail verdicts, numeric test `Name` | No (requires proxy clustering) | **Secondary:** Enables cross-domain comparability with 20+ RETECS/CI studies |
| **Google GSDTSR** (Elbaum et al., 2014) | Cloud / web software CI | Execution duration, verdicts | No | Excluded: Pure software CI; lacks physical hardware rig setup |
| **SDC-Scissor** (Khatiri et al., 2023) | Virtual self-driving simulation | Road geometry features, simulation verdicts | No | Excluded: Virtual simulation only; no physical rig component swapping |
| **SIR / Defects4J** (Epitropakis et al., 2015) | General Java/C software | Source code, coverage, mutants | No | Excluded: Pure software and typically white-box |

---

### Section 2.5: Limitations of Existing Approaches *(or `2.2 Limitation`)*

#### `[INSTRUCTION FOR CHEAPER MODEL — Section 2.5]`
- **Target length:** ~350–450 words organized around **three concrete, evidence-backed limitations** (upgrading the 2 short paragraphs in the old draft):
  1. **Order-Independent / Static Cost Assumptions:** Existing cost-cognizant metrics (`APFDc`, Elbaum et al., 2001) and embedded TCP studies (`Ozer & Buzluca, 2024`; `Spieker et al., 2017`; `Torbunova et al., 2024`) model each test's cost as a fixed scalar duration rather than a function of the preceding test's active hardware configuration ($A(T_i) \setminus A(T_{i-1})$). Even `Dirim et al. (2023)` optimizes multi-station assignment rather than sequential component sharing on a rig.
  2. **Lack of Native Setup-Cost Benchmarks and Sensitivity Controls:** Public industrial benchmarks (`Westermo`, `ABB Paint Control`, `IOF/ROL`) log execution durations and verdicts without isolating physical setup/teardown durations (`Strandberg, 2022`; `Spieker et al., 2017`), while many studies evaluate on single-regime or pooled test lists without examining how setup-to-execution overhead ratio (`0.2x` vs. `1.0x` vs. `5.0x`) or chronological prior-only estimation affects prioritization gains.
  3. **Single-Objective Bias vs. Unselected Multi-Objective Fronts:** Single-objective heuristics optimize either fault rate or setup time independently, while multi-objective TCP studies (`Epitropakis et al., 2015`; `Wang et al., 2016`; `Bajaj & Sangwan, 2019`) typically report aggregate Pareto fronts without evaluating prior-only candidate selection (`Branke et al., 2004`) on unseen future test sessions or assessing whether knee/compromise solutions remain robust when target outcomes are unknown beforehand.

---

### Section 2.6: Research Gaps and Mapping to Research Objectives *(or `2.3 Research Gap`)*

#### `[INSTRUCTION FOR CHEAPER MODEL — Section 2.6]`
- **Target length:** ~300–400 words + `Table 2.5`.
- **What to write:** State **three explicit, numbered Research Gaps (`G1`–`G3`)** matching `Table 2.5` (mirroring the sample thesis's `Section 2.7` and `Table 2.8`), using the exact RQ1–RQ3 and RO1–RO3 wording from `docs/thesis_task_instructions.md` (`THS-02B`):
  - **Gap 1 (Cost-Modeling Gap — `G1`):** Black-box TCP lacks a formalized, reproducible sequence-dependent setup cost model that captures component sharing and exclusive active-rig reconfiguration ($A(T_i) \setminus A(T_{i-1})$) without relying on source-code coverage or proprietary documentation. *(Maps to `RQ1`, `RO1`.)*
  - **Gap 2 (Algorithmic & Compromise-Selection Gap — `G2`):** Multi-objective evolutionary TCP (`NSGA-II`) has not been systematically adapted to jointly minimize sequence-dependent makespan and maximize cost-cognizant fault detection (`APFDc`), nor evaluated under strict prior-only candidate/knee selection where target verdicts and durations are withheld prior to execution. *(Maps to `RQ2`, `RO2`.)*
  - **Gap 3 (Empirical & Benchmark-Sensitivity Gap — `G3`):** Because public industrial benchmarks omit native component setup times, there is a lack of controlled, multi-benchmark empirical evidence (spanning chronological Westermo sessions, ABB comparability suites, and factorial synthetic testbeds across varying setup-to-execution ratios) quantifying when cost-aware multi-objective TCP outperforms random, greedy, and cost-unaware baselines. *(Maps to `RQ3`, `RO3`.)*

**Table 2.5: Research Gaps Mapped to Research Questions and Objectives**

| Gap | Statement | Mapped RQ & RO |
| :--- | :--- | :--- |
| **G1** | Existing black-box TCP models treat test cost as static and order-independent rather than modeling sequence-dependent hardware setup transitions ($A(T_i) \setminus A(T_{i-1})$). | `RQ1`; `RO1` |
| **G2** | Multi-objective TCP (`NSGA-II`) has not been adapted for sequence-dependent setup sharing and evaluated under prior-only objective and knee/compromise selection. | `RQ2`; `RO2` |
| **G3** | Public embedded benchmarks lack native setup-time fields, leaving the sensitivity of cost-aware TCP across setup-to-execution regimes and industrial domains empirically unestablished. | `RQ3`; `RO3` |

---

### Section 2.7: Chapter Summary

#### `[INSTRUCTION FOR CHEAPER MODEL — Section 2.7]`
- **Target length:** ~150–200 words (1 concise paragraph, matching sample thesis `Section 2.8`).
- Summarize what Sections `2.2`–`2.6` established and close with a direct transition sentence to Chapter 3 (Research Methodology).

---

## Verified Reference Pack (New Additions to Merge into Word References)

> **Instruction for Cheaper Model:** Add these exact APA entries to the thesis `References` list in alphabetical order alongside the existing 40 references. Do **not** alter DOIs, years, or page numbers. Keep `Arcuri & Briand (2014)` and `Vargha & Delaney (2000)` ready for Chapter 3/4 as well.

1. Arcuri, A., & Briand, L. (2014). A hitchhiker's guide to statistical tests for assessing randomized algorithms in software engineering. *Software Testing, Verification and Reliability*, 24(3), 219–250. https://doi.org/10.1002/stvr.1486
2. Branke, J., Deb, K., Dierolf, H., & Osswald, M. (2004). Finding knees in multi-objective optimization. In *Parallel Problem Solving from Nature – PPSN VIII* (Lecture Notes in Computer Science, Vol. 3242, pp. 722–731). Springer. https://doi.org/10.1007/978-3-540-30217-9_73
3. Deb, K., Pratap, A., Agarwal, S., & Meyarivan, T. (2002). A fast and elitist multiobjective genetic algorithm: NSGA-II. *IEEE Transactions on Evolutionary Computation*, 6(2), 182–197. https://doi.org/10.1109/4235.996017
4. Prado Lima, J. A., & Vergilio, S. R. (2020). Test case prioritization in continuous integration environments: A systematic mapping study. *Information and Software Technology*, 121, 106268. https://doi.org/10.1016/j.infsof.2020.106268
5. Elbaum, S., Rothermel, G., & Penix, J. (2014). Techniques for improving regression testing in continuous integration development environments. In *Proceedings of the 22nd ACM SIGSOFT International Symposium on Foundations of Software Engineering (FSE)* (pp. 235–245). ACM. https://doi.org/10.1145/2635868.2635910
6. Epitropakis, M. G., Yoo, S., Harman, M., & Burke, E. K. (2015). Empirical evaluation of Pareto efficient multi-objective regression test case prioritisation. In *Proceedings of the 2015 International Symposium on Software Testing and Analysis (ISSTA)* (pp. 234–245). ACM. https://doi.org/10.1145/2771783.2771788
7. Marchetto, A., Islam, M. M., Asghar, W., Susi, A., & Scanniello, G. (2016). A multi-objective technique to prioritize test cases. *IEEE Transactions on Software Engineering*, 42(10), 918–940. https://doi.org/10.1109/TSE.2015.2510633
8. Qu, X., Cohen, M. B., & Rothermel, G. (2008). Configuration-aware regression testing: An empirical study of sampling and prioritization. In *Proceedings of the 2008 International Symposium on Software Testing and Analysis (ISSTA)* (pp. 75–86). ACM. https://doi.org/10.1145/1390630.1390641
9. Spieker, H., Gotlieb, A., Marijan, D., & Mossige, M. (2017). Reinforcement learning for automatic test case prioritization and selection in continuous integration. In *Proceedings of the 26th ACM SIGSOFT International Symposium on Software Testing and Analysis (ISSTA)* (pp. 12–22). ACM. https://doi.org/10.1145/3092703.3092709
10. Srikanth, H., Cohen, M. B., & Qu, X. (2009). Reducing field failures in system configurable software: Cost-based prioritization. In *2009 IEEE 20th International Symposium on Software Reliability Engineering (ISSRE)* (pp. 61–70). IEEE. https://doi.org/10.1109/ISSRE.2009.26
11. Strandberg, P. E. (2022). The Westermo test results data set. *arXiv preprint arXiv:2211.13622*.
12. Strandberg, P. E., Afzal, W., Ostrand, T. J., Weyuker, E. J., & Sundmark, D. (2017). Automated system-level regression test prioritization in a nutshell. *IEEE Software*, 34(4), 30–37. https://doi.org/10.1109/MS.2017.92
