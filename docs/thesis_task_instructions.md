# Detailed Task Instructions for Completing Chapters 1–4 (Dec 6 – Dec 20, 2026)

> **Purpose:** Self-contained, low-ambiguity task briefs designed so smaller/cheaper models (e.g., Gemini Flash / Flash-Lite) can execute one chapter/task at a time **without inventing numbers, reverting to outdated hearing-aid/NLP assumptions, or breaking UTM formatting**.
> **Target Milestones:** Complete draft by **13 Dec 2026** (target **12 Dec** to leave buffer); final submission by **20 Dec 2026**.

---

> **NOTICE (`DEC-11`, 2026-12-06) — EXPERIMENT REDO IN PROGRESS:**
> Do **not** finalize Chapter 3 methodology details or Chapter 4.3 empirical tables using the older `pop=20, gen=20` `EXP-01`–`EXP-03` / `westermo_rolling` results yet. Under `DEC-11`, experiments are being redone (`ALG-04` → `DAT-06` → `EXP-04`) to: (1) fix the RNG-reset bug in `src/cost_nsga2.py` and `setup_greedy` tie-breaker in `src/baselines.py`, (2) focus primarily on **Westermo** `(system, jid)` sessions with `sessiontype == 'N'`, `rel == 'M'`, `result in {0, 1}`, unique tests (final valid run), chronological prior-history split over the 546-day span, (3) derive `sys_profile` and `cfg_signature`, and (4) calibrate setup-to-execution ratios at **low (`0.2x`), mid (`1.0x`), high (`5.0x`)**. Wait for `EXP-04` outputs before writing `THS-02F`.

## Global Guardrails (Paste at the Top of Every Cheaper-Model Prompt)

1. **Source of Truth:** Only state numbers, dataset counts, algorithm settings, and test results directly observed in the files listed under *Required Inputs* for your task. Never invent, round arbitrarily, or copy numbers from the outdated draft where superseded.
2. **Scope Rules (`DEC-01`–`DEC-11`):**
   - **No proprietary employer / hearing-aid Excel data.** Primary grounded evaluation uses **Westermo** (`sessiontype == 'N'`, `rel == 'M'`, valid `{0, 1}` unique tests per `(system, jid)` session) with derived `sys_profile` & `cfg_signature` (`DEC-11`); secondary comparability uses ABB / synthetic benchmarks only if updated/retained.
   - **No NLP (`DEC-09`).** Component mappings are deterministic (`wordNNNN` + `rig:<system>` + `parameter:<parameters>` for Westermo; `Name mod 16` proxy clusters for ABB).
   - **Full permutation + post-hoc budgets (`DEC-07`).** Prioritizers always return a complete permutation; 25%, 50%, 75% time budgets are post-prioritization cutoffs relative to baseline makespan.
   - **No test-to-test blocking dependencies (`DEC-08`).**
   - **Bench-state model (`DEC-03` / `A1`):** Exclusive active-rig isolation with teardown folded into $S(c)$ and $R(T_i) = E(T_i) + \rho(T_i)$.
3. **Writing Output:** Write clean academic prose in Markdown first (e.g., in `docs/drafts/chX_draft.md`) or directly edit target sections, using exact UTM caption prefixes (`Figure 1.1`, `Table 2.1`, `Table 4.1`) and equation numbering (`Eq. (4.1)`–`Eq. (4.3)`).
4. **Honesty on Current Results:** Dissertation II optimization will continue next semester. Present current `EXP-01`–`EXP-03` results transparently—both statistically significant gains and current `pop=20, gen=20` convergence trade-offs.

---

## Task `THS-02A` (Dec 6): Supervisor Alignment & UTM Working Template Setup

**Goal:** Prepare the clean UTM `.docx` shell and send the alignment note to Ts. Dr. Johanna (`SUP-01`) without blocking writing.

### Required Inputs
- `thesis/UTM-Thesis-Template-v5-2026-Reference.dotx`
- `thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx`
- `DECISIONS.md` (`DEC-01`, `DEC-04`, `DEC-09`)

### Step-by-Step Instructions
1. **Create working `.docx` from the `.dotx` template** (save as `thesis/Dissertation_II_Draft_Dec2026.docx`, keeping the original `.docx` untouched as backup):
   - Update Cover Page, `DECLARATION` (PSZ 19:16), and `DECLARATION` body:
     - Title: `COST-AWARE TEST CASE PRIORITIZATION FOR HARDWARE-DEPENDENT SYSTEMS: OPTIMIZING TESTING EFFICIENCY THROUGH SETUP TIME MODELLING`
     - Author: `Tan Seng Hooi` | Matric: `MEC245056` | Supervisor: `Ts. Dr. Johanna Binti Ahmad` | Date: `December 2026` (replace `23 July 2025` and `2024/2025`).
   - Delete Restricted/Confidential letter & Declaration of Cooperation pages (if Open Access and no industrial NDA).
   - **Delete template demo headings** from Chapter 1: `1.5 Captions`, `1.6 Quotation`, `1.7 Equation`, and all Lorem Ipsum (`"Video provides a powerful way..."`, `"On the Insert tab..."`, `"Wan Zuki Azman..."`) placeholders.
   - Ensure the remaining chapter headings match the agreed outline:
     - Ch 1: `1.1 Introduction`, `1.2 Problem Background`, `1.3 Problem Statement`, `1.4 Research Goal`, `1.4.1 Research Question`, `1.4.2 Research Objectives`, `1.5 Scope of Research`, `1.6 Organization of the Thesis`
     - Ch 2: `2.1 Introduction`, `2.1.1 State-of-the-Arts`, `2.2 Limitation`, `2.3 Research Gap`
     - Ch 3: `3.1 Introduction`, `3.1.1 Proposed Method`, `3.1.1.1 Research Activities`, `3.2 Tools and Platforms`, `3.3 Chapter Summary`
     - Ch 4: `4.1 The Big Picture`, `4.2 Analytical Proofs`, `4.3 Result and Discussion`, `4.4 Chapter Summary`
2. **Draft a short email/message to Ts. Dr. Johanna (`SUP-01`)**:
   - Confirm keeping the approved title intact while replacing inaccessible proprietary hearing-aid Excel/NLP data with reproducible public industrial benchmarks (**Westermo**, **ABB Paint Control & IOF/ROL**) + controlled 81-suite synthetic testbed, and confirm whether Chapter 5 (`Conclusion`) is needed in the 20-Dec submission or deferred until final Dissertation II semester.

### Acceptance Criteria
- Clean working `.docx` exists with zero template Lorem Ipsum headings (`1.5 Captions`, `1.6 Quotation`, `1.7 Equation` removed) and updated 2026 metadata.

---

## Task `THS-02B` (Dec 7): Chapter 1 Rewrite — Introduction

**Goal:** Produce a crisp, consistent Chapter 1 (`docs/drafts/ch1_introduction.md`) ready to paste into Word.

### Required Inputs
- Existing Chapter 1 text from `thesis/Cost-Aware-Test-Case-Prioritization-for-Hardware-Dependent-Systems-Optimizing-Testing-Efficiency-through-Setup-Time-Modeling.docx`
- `AGENTS.md` (Sections 1–3)
- `DECISIONS.md` (`DEC-01`, `DEC-04`, `DEC-07`, `DEC-08`, `DEC-09`)

### Step-by-Step Instructions
1. **`1.1 Introduction`:** Keep the existing TCS vs. TCM vs. TCP explanation and citations (`Mohanty et al., 2011`; `Rothermel & Harrold, 1994`; `Garey & Johnson, 1979`; `Elbaum et al., 2002`; `Cruciani et al., 2019`; `Sultan et al., 2017`). Modify the last paragraph so the target context is **hardware-dependent embedded systems** (e.g., industrial networking equipment, robotics, and medical/HiL systems) rather than only medical devices.
2. **`1.2 Problem Background`:** Keep existing hardware reconfiguration delay framing (`Caliebe et al., 2012`; `Kukolj et al., 2013`; `Majiran, 2015`; `Chen et al., 2023`). Add 1–2 sentences stating that public embedded test benchmarks typically log execution times and verdicts without recording component-level setup/switching times.
3. **`1.3 Problem Statement`:** Keep existing two-phase testing bottleneck (setup vs. execution), black-box constraint (`Nazir et al., 2023`), and shift toward cost-effective fault detection (`Dirim et al., 2023`). Remove any implication that source-code diffs or proprietary test-step logs are used.
4. **`1.4 Research Goal`, `1.4.1 Research Question`, `1.4.2 Research Objectives`:** Align word-for-word across RQ1–RQ3 and RO1–RO3:
   - **RQ1:** How can hardware setup time and configuration complexity be modeled as sequence-dependent cost factors in black-box TCP for hardware-dependent systems?
   - **RQ2:** How can multi-objective TCP algorithms (specifically **NSGA-II**) be adapted to leverage this cost model to minimize total testing time while maximizing fault detection?
   - **RQ3:** How effective and efficient is the proposed cost-aware TCP compared to random ordering and traditional (cost-unaware / greedy) TCP approaches?
   - **RO1:** To analyze existing TCP limitations regarding setup/switching costs and formulate a sequence-dependent hardware setup cost model for black-box testing.
   - **RO2:** To adapt NSGA-II using the formulated cost model to jointly minimize total makespan and maximize cost-cognizant fault detection (`APFDc`).
   - **RO3:** To empirically evaluate the proposed cost-aware NSGA-II against random, greedy, and cost-unaware baselines using augmented public industrial benchmarks (Westermo, ABB Robotics) and a controlled synthetic testbed.
5. **`1.5 Scope of Research` (replaces `1.5–1.7` template placeholders):** State clearly:
   - Black-box inputs only (execution durations, historical verdicts/fault potentials, setup-component sets).
   - Complete permutation TCP with 25%/50%/75% baseline-relative post-hoc budget evaluation (`DEC-07`).
   - No test-to-test blocking dependencies (`DEC-08`).
   - Deterministic metadata/proxy setup mapping with no NLP extraction (`DEC-09`).
6. **`1.6 Organization of the Thesis`:** 1 short paragraph summarizing Chapters 2–4 (and noting future optimization continuation if applicable).

### Acceptance Criteria
- No mentions of `Captions`, `Quotation`, `Equation`, hearing-aid Excel files, or NLP.
- `RQ1–RQ3` map 1-to-1 to `RO1–RO3`.
- UTM paragraph style note: short single/first paragraphs use `Para 2 lines`, final/multi-sentence concluding paragraphs use `Para 4 lines`.

---

## Task `THS-02C` (Dec 8): Chapter 2 Update — Literature Review

**Goal:** Polish Chapter 2 (`docs/drafts/ch2_literature_review.md`) so it satisfies MQF 7 gap identification and directly motivates Westermo, ABB Robotics, `APFDc`, and NSGA-II.

### Required Inputs
- Existing Chapter 2 text, `Table 1`, and `Table 2` from the initial `.docx`
- `DECISIONS.md` (`DEC-04`)

### Step-by-Step Instructions
1. **`2.1 Introduction`:** Keep existing overview; ensure it previews fundamentals (WTCP vs. BTCP), recent empirical TCP studies, cost-cognizant multi-objective optimization, limitations, and the research gap.
2. **`2.1.1 State-of-the-Arts`:**
   - Keep the Fundamentals subsection (`Coverage`, `Risk`, `Requirements`, `History`, `Cost-based`, `WTCP vs. BTCP`).
   - Update `Table 2.1` (formerly `Table 1`) & `Table 2.2` (formerly `Table 2`):
     - Fix typo in `(Khatiri et al., 2023)` row: `"AFPDc"` → `"APFDc"`.
     - Check `(Torbunova, Strandberg, & Porres, 2024)` in `Table 2.2`: note they evaluate on **Westermo, Paint Control, and IOF/ROL** (industrial embedded/automation datasets), so update `"Software"` → `"Embedded / Industrial"` (or `"Industrial / Embedded"`), and explicitly note their precedent for using those three benchmarks.
   - **Add 2–3 new paragraphs** (and add rows to `Table 2.1`/`Table 2.2` if appropriate) covering:
     - **Industrial TCP Benchmarks:** `Spieker et al. (2017)` (RETECS—introducing ABB Paint Control & IOF/ROL) and `Westermo Test Results Dataset` (industrial networking equipment regression logs), noting that neither provides native hardware setup-time fields.
     - **Multi-Objective TCP & Metrics:** `Elbaum et al. (2001)` (`APFDc` incorporating variable test costs), `Wang et al. (2016)`, and `Bajaj & Sangwan (2019)` (NSGA-II for multi-objective TCP), highlighting why sequence-dependent setup costs make single-objective or cost-unaware prioritization suboptimal.
3. **`2.2 Limitation` & `2.3 Research Gap`:**
   - Organize into **two explicit, numbered gaps** (directly answering MQF 7 *"clear gap identification"*):
     - **Gap 1 (Algorithmic / Modeling):** Existing TCP models treat test cost as independent/static per test case rather than sequence-dependent across consecutive hardware setups ($A(T_i) \setminus A(T_{i-1})$).
     - **Gap 2 (Empirical / Benchmark Data):** Existing public industrial benchmarks lack native component-level setup times, requiring transparent metadata/proxy augmentation and controlled synthetic sensitivity studies to isolate when cost-aware TCP pays off.
   - End `2.3` with a brief 3-row summary mapping **Gap → RQ → Proposed Contribution**.

### Acceptance Criteria
- Captions renamed to `Table 2.1` and `Table 2.2`.
- All typos (`AFPDc`) fixed; `Spieker et al. (2017)`, `Elbaum et al. (2001)`, `Bajaj & Sangwan (2019)`, and `Westermo` clearly cited.
- Clear causal bridge from `2.3 Research Gap` to Chapter 3.

---

## Task `THS-02D` (Dec 9–10): Chapter 3 Rewrite — Research Methodology

**Goal:** Rewrite Chapter 3 (`docs/drafts/ch3_methodology.md`) to match the actual implemented experimental methodology and MQF 7 justification standards.

### Required Inputs
- `DECISIONS.md` (`DEC-01` through `DEC-09`)
- `docs/nlp_dependency_scope.md`
- `data/processed/westermo_inspection_report.md` (summary stats)
- `data/processed/abb_retecs_inspection_report.md` (summary stats)
- `data/processed/dat03_setup_component_mapping_report.md`
- `data/synthetic/synthetic_testbed_report.md`
- `src/baselines.py`, `src/cost_nsga2.py`, `src/statistics.py`
- `requirements.txt`

### Step-by-Step Instructions
1. **`3.1 Introduction`:** 1 concise paragraph introducing the 6-phase black-box research methodology addressing RQ1–RQ3.
2. **`3.1.1 Proposed Method`:**
   - Describe the **6-phase framework** (replace old hearing-aid Phases 2–3) and specify a new **`Figure 3.1: Research Framework`** (draw clean flowchart in draw.io / Mermaid-to-PNG / PowerPoint):
     - Phase 1: Literature & Gap Analysis
     - Phase 2: Sequence-Dependent Cost Model Formulation (`Eq. 4.1–4.3`, `A1`)
     - Phase 3: Public Benchmark Augmentation (`Westermo`, `ABB`) & Synthetic Factorial Generation
     - Phase 4: Cost-Aware NSGA-II & Baseline Prioritizers Implementation
     - Phase 5: Multi-Seed Empirical Execution (`EXP-01`, `EXP-03`)
     - Phase 6: Non-Parametric Statistical Analysis (`EXP-02`)
   - **Justify every methodological choice** (critical for MQF 7 *"Methodology with justification for choice"*):
     - *Why Westermo + ABB + Synthetic (and why TCP-CI, SDC-Scissor, SIR/Defects4J were excluded):* cite the 5 Dataset Selection Criteria in `DEC-04`.
     - *Why NSGA-II over single-objective greedy or exact ILP:* NP-hard sequence-dependent permutation space + conflicting makespan vs. early fault detection objectives.
     - *Why Wilcoxon signed-rank + Mann-Whitney U + Vargha-Delaney $\hat{A}_{12}$ + Holm correction:* non-normal bounded/skewed metric distributions across 10 seeds and multiple pairwise baseline comparisons.
3. **`3.1.1.1 Research Activities`:** Detail the concrete activities:
   - **Dataset Preparation & Setup Augmentation (`DAT-01`–`DAT-04`):**
     - *Westermo (`DEC-11` primary protocol):* 1,063,915 total raw rows spanning 546 days (`1970-02-01`–`1971-08-02`); `487,510` rows (`2,874` `(system, jid)` sessions) under `sessiontype == 'N'` & `rel == 'M'`, with `472,447` valid `{0, 1}` outcomes (median `oduration = 79.0 s`). Deduplicated per session to unique tests (final valid run), bound to each system's mappable subset (`result != 3`), with `sys_profile` (capability constraints inferred from `result == 3` and `path`/`parameters`) and `cfg_signature` (clustered from `path` hierarchy + `parameters`), using earlier history for fault potential/runtime and the recent window for evaluation.
     - *Setup Regimes (`DEC-11`):* Low (`0.2x`), Medium (`1.0x`), High (`5.0x`) reconfiguration-to-execution cost ratio relative to test execution time (calibrated per configuration switch). *(Note: earlier exploratory runs used `0.25x / 1.0x / 2.0x` per component.)*
     - *Synthetic Factorial Suite (`DEC-06`):* 81 suites ($3\times 3\times 3\times 3$: $N \in \{50,100,200\}$, setup ratio $\{0.25,1.0,2.0\}$, sharing density $\{0.05,0.15,0.35\}$, Dirichlet fault concentration $\{10,1,0.15\}$), generator seed 42, log-normal runtimes/setup costs.
   - **Scope Boundaries (`DEC-07`, `DEC-08`, `DEC-09`):** Complete permutations, 25/50/75% post-hoc budgets, no blocking graph, no NLP.
   - **Comparative Baselines (`src/baselines.py`):** Define all 5 baselines (`unoptimized`, `random`, `fault-greedy`, `setup-greedy`, `cost-unaware-nsga2`) vs. `cost-aware-nsga2`.
   - **Evaluation Metrics (`src/metrics.py`) & Statistical Protocol (`src/statistics.py`):** Total Makespan, `APFDc`, `Recall@25%/50%/75%`; 10 optimizer seeds (`42–51`); paired two-sided Wilcoxon (for stochastic `random` and `cost-unaware-nsga2`), Mann-Whitney U (for deterministic baselines), $\hat{A}_{12}$ effect size, and Holm correction ($\alpha = 0.05$).
4. **`3.2 Tools and Platforms`:**
   - Software stack (`requirements.txt`): Python `3.12.10`, `pymoo==0.6.2`, `numpy==2.2.6`, `pandas==2.2.3`, `scipy==1.15.2`, `matplotlib==3.9.4`, `pyyaml==6.0.4`, `pytest==9.2.0` (115 passing automated tests).
   - Hardware platform: Desktop PC (verify exact CPU/RAM from user's Proposal Form: Intel i5-10400F, 32 GB RAM, GTX 1660, Windows).
5. **`3.3 Chapter Summary`:** 1 concise paragraph summarizing the revised methodology.

### Acceptance Criteria
- Zero references to hearing-aid Excel sheets, CR forms, `"1 min per test step"`, or NLP.
- Every dataset count matches `dat03_setup_component_mapping_report.md`, `westermo_inspection_report.md`, `abb_retecs_inspection_report.md`, and `synthetic_testbed_report.md`.
- Includes explicit justifications for dataset, algorithm, and statistical test choices.

---

## Task `THS-02E` (Dec 11): Chapter 4.1 & 4.2 — The Big Picture & Analytical Proofs

**Goal:** Draft Sections `4.1` and `4.2` (`docs/drafts/ch4_1_and_4_2.md`) cleanly, replacing the outdated data-sourcing/NLP section and flawed `Table 3`.

### Required Inputs
- `docs/cost_model_assumptions.md`
- `docs/analytical_proof_sec4_3.md`
- `src/cost_model.py`, `src/cost_nsga2.py`, `tests/test_analytical_proof.py`

### Step-by-Step Instructions
1. **`4.1 The Big Picture`:**
   - **Unified Data Pipeline & Schema (replaces old `4.2.1`–`4.2.2` and `Figures 2–7`):** Show how Westermo, ABB, and Synthetic suites normalize into one schema per test $T_i$: `(test_id, A(T_i), R(T_i), F(T_i))` plus component cost map $S(c)$. Include a clean architecture/flow diagram (`Figure 4.1`).
   - **Sequence-Dependent Cost Model (`Eq. 4.1–4.3`):**
     - Present Eq. (4.1), Eq. (4.2), Eq. (4.3) with all symbol definitions intact.
     - Incorporate the **Exclusive Active-Rig Isolation with Folded Teardown (`A1`)** justification from `docs/cost_model_assumptions.md` (including why a persistent union cache is rejected and why folded teardown $S'(c)=S(c)+D(c)$ preserves identical optimal orderings without adding unmeasured teardown parameters).
   - **Cost-Aware NSGA-II Design (`src/cost_nsga2.py`):**
     - Encoding: complete permutation of $[0..N-1]$ with repair and duplicate elimination.
     - Objectives: minimize `(TotalTime(L), -APFDc(L))`.
     - Genetic operators: Order Crossover (`OX`, default in `EXP-01`–`EXP-03`; `PMX` also supported), `inversion` mutation (default `1/N`; `swap` also supported).
     - Parameters & runtime evidence: `EXP-01`/`EXP-03` used `pop_size=20`, `n_generations=20`, 10 seeds (`42–51`); standalone runtime check on $N=100$, `pop_size=50`, `n_generations=100` (seed 42) completed in **2.613 s** (well under the 5-minute target) and returned **9 Pareto solutions**.
2. **`4.2 Analytical Proofs`:**
   - Copy/adapt **verbatim** the verified 5-test numerical example from `docs/analytical_proof_sec4_3.md` (`T1`–`T5`, `C1=14, C2=14, C3=10`):
     - `Table 4.1`: Sample Test Suite ($N=5$)
     - Step-by-step traces for Approach 1 (Unprioritized: `107 min`, `APFDc=0.4910`, `Faults@30m=0.14`), Approach 2 (Fault-Only: `93 min`, `APFDc=0.5457`, `Faults@30m=0.26`), and Approach 3 (Cost-Aware: `65 min`, `APFDc=0.5795`, `Faults@30m=0.58`).
     - `Table 4.2`: Summary Comparison (showing strict dominance: −30.1% makespan, +6.2% `APFDc`, 2.23× `Faults@30min` vs. Approach 2).
     - `Table 4.3`: Exhaustive 120-Permutation Pareto Front (`65/0.5795`, `79/0.5832`, `93/0.6287`) + verification note referencing the **42 passing `pytest` assertions** in `tests/test_analytical_proof.py`.

### Acceptance Criteria
- Old `TC1–TC5` / `[A,B,C,D,E]` flawed example is completely gone.
- Every number in `4.2` matches `docs/analytical_proof_sec4_3.md` to 4 decimal places.

---

## Task `THS-02F` (Dec 12 — Blocked on `EXP-04`): Chapter 4.3 — Result and Discussion

**Goal:** Draft Section `4.3 Result and Discussion` (`docs/drafts/ch4_3_results_discussion.md`) using strictly observed `EXP-04` (`DEC-11`) results (replacing superseded `pop=20, gen=20` `EXP-01`–`EXP-03` tables).

### Required Inputs
- Revised `EXP-04` outputs (Westermo `N + rel=M` rolling sessions across `0.2x / 1.0x / 5.0x` setup regimes, `sys_profile` & `cfg_signature` analysis, and updated `EXP-02` statistical tests) — **do not run this task until `EXP-04` is complete**.

### Step-by-Step Instructions
1. **Optional quick plot script (30 min max, no re-running experiments):** Read `results/exp01_public/exp01_raw_results.csv` and plot **Makespan (% vs. unoptimized)** and **APFDc** side-by-side faceted by `westermo`, `paintcontrol`, and `iofrol` so scales are readable in Word.
2. **Subsection `4.3.1 Public Benchmark Performance (`EXP-01`)`:**
   - Present a formatted summary table for `westermo`, `paintcontrol`, and `iofrol` across `low`, `medium`, `high` regimes comparing all 6 approaches on Makespan (mean & min), `APFDc` (mean & max), and `Recall@25%/50%/75%`.
   - Highlight key observed patterns (e.g., on `westermo-high`, `cost-aware-nsga2` mean makespan `238,772.6 s` / min `226,701.0 s` beats `cost-unaware-nsga2` `262,093.0 s` and `random` `270,688.2 s`, while `setup-greedy` hits `157,181.0 s` at the expense of `APFDc` `0.5138` vs. `cost-aware-nsga2` max `0.6186` and `fault-greedy` `0.7963`).
3. **Subsection `4.3.2 Statistical Significance and Effect Sizes (`EXP-02`)`:**
   - Present `Table 4.x` from `results/exp02/exp02_summary.csv` (900 comparisons across 36 suites: 9 public + 27 $N=50$ synthetic).
   - State exact results:
     - **vs. Random:** Significant improvement on all 5 metrics in **36/36 suites** (Holm $p = 0.0098$, median $\hat{A}_{12} = 1.0000$).
     - **vs. Cost-Unaware NSGA-II:** Significant makespan reduction in **36/36 suites** (Holm $p = 0.0098$, median $\hat{A}_{12} = 1.0000$); however, `cost-unaware-nsga2` retained higher `APFDc` (significant in 30/36 suites, median $\hat{A}_{12} = 0.0200$).
     - **vs. Deterministic Greedy (`setup-greedy`, `fault-greedy`, `unoptimized`):** Explain clearly why Mann-Whitney ($n_1=10, n_2=1$) has a minimum two-sided $p=0.1818$ (Holm $0.5455$), so deterministic single-run baselines cannot reach $\alpha=0.05$ under per-suite Mann-Whitney tests even when $\hat{A}_{12} = 1.0$ or $0.0$; interpret $\hat{A}_{12}$ alongside raw metric means.
4. **Subsection `4.3.3 Synthetic Sensitivity Analysis (`EXP-03`, 81 Suites)`:**
   - Embed `synthetic_factor_effects.png` and present the 4 factor tables from `synthetic_factor_effects.md`:
     - Suite size $N$: savings `13.66%` ($N=50$) → `8.43%` ($N=100$) → `4.40%` ($N=200$).
     - Setup ratio: `5.14%` (low) → `9.63%` (medium) → `11.73%` (high).
     - Sharing density: `7.58%` (sparse) → `9.24%` (medium) → `9.68%` (dense).
     - Fault skew: `APFDc` `0.544` (balanced) → `0.598` (moderate) → `0.699` (skewed).
   - Explicitly note the interpretation boundary: generator seed 42, continuous fault-potential weights.
5. **Subsection `4.3.4 Critical Discussion, Limitations & Next-Semester Optimization Roadmap` (MQF 7 Requirement!):**
   - Explain *why* `cost-aware-nsga2` achieves strong makespan wins over `cost-unaware-nsga2` and `random` while trailing single-objective `setup-greedy` (makespan) and `fault-greedy`/`cost-unaware-nsga2` (`APFDc`) at `pop=20, gen=20`:
     1. Small search budget (`400` evaluations) with unseeded random initialization on $N=50..1,941$ permutations.
     2. Pareto front spread reduces per-metric mean when averaged or reduced at extremes.
     3. Conclude with concrete next-semester enhancements: seeding initial NSGA-II population with `setup-greedy` + `fault-greedy`, larger eval budgets / adaptive mutation, memetic local search, and knee-point selection.
6. **`4.4 Chapter Summary`:** 1 paragraph summarizing Chapter 4.

### Acceptance Criteria
- Every cited number matches `exp01_summary.csv`, `exp02_report.md`, and `synthetic_factor_effects.md` exactly.
- Honest explanation of both positive significance and current optimization bottlenecks.

---

## Task `THS-02G` (Dec 13): Draft Assembly, Formatting & Supervisor Review Send-Off

### Checklist
- [ ] Paste Ch. 1–4 drafts into `thesis/Dissertation_II_Draft_Dec2026.docx` using `.dotx` styles (`Heading 1–4`, `Para 2 lines`, `Para 4 lines`, `Caption for Figure/Table UTM`, repeated table headers).
- [ ] Check all cross-references (`Figure 3.1`, `Figure 4.1`, `Table 2.1`, `Table 4.1..4.x`, `Eq. (4.1)–(4.3)`).
- [ ] Grep/Ctrl+F for forbidden leftover words: `hearing aid`, `NLP`, `Natural Language`, `Excel`, `Word document`, `Round 1`, `Change Request`, `1 minute`, `Video provides`, `Captions`, `Quotation`, `Equation`, `23 July 2025`.
- [ ] Update `References` list (include Spieker et al. 2017, Westermo dataset, Elbaum et al. 2001/2002, Bajaj & Sangwan 2019, Torbunova et al. 2024, etc.; remove any unused template citations).
- [ ] Export to PDF, skim page breaks/tables, and send draft to Ts. Dr. Johanna on **13 Dec**.

---

## Task `THS-03` (Dec 14–20): Supervisor Feedback, Front Matter & Final Submission

### Checklist
- [ ] Apply Ts. Dr. Johanna's comments (`SUP-01` confirmation + technical feedback).
- [ ] Complete front matter: `ABSTRACT` (and `ABSTRAK` if required by UTM ODL checklist), `ACKNOWLEDGEMENT`, `LIST OF TABLES`, `LIST OF FIGURES`, `LIST OF ABBREVIATIONS`, `LIST OF SYMBOLS`.
- [ ] Confirm with supervisor whether `CHAPTER 5 CONCLUSION AND RECOMMENDATIONS` should be included as an interim conclusion (summarizing current verified outcomes, contributions, and next-semester optimization plan) or kept minimal.
- [ ] Update all Word fields (`Ctrl+A` → `F9`), verify page numbering (Roman numerals in front matter, Arabic starting Chapter 1), export final PDF, and submit by **20 Dec 2026**.
