# TASKBOARD — Dissertation II Issue & Loop Tracker

> **Big Loop Tags:** `[Setup]` | `[L1-Model]` | `[L2-Data]` | `[L3-Algo]` | `[L4-Thesis]`
> **Rule:** Keep `In Progress` to 1–2 small loops at a time. Add newly discovered bugs or questions directly here.

---

## In Progress

---

## Ready Next (Small Loops)
- [ ] **`THS-02` `[L4-Thesis]` Complete Chapters 1–4 in the UTM reference format (Draft: 13 Dec, Final: 20 Dec)**
  - `ALG-04`, `DAT-06`, and the prior-only `EXP-04` rerun are complete. Use `results/westermo_exp04_prior_only/` and `results/westermo_exp04_prior_only_exp02/` for Chapter 4.3; do not use the first EXP-04 run or older `EXP-01`–`EXP-03` numbers as final Westermo evidence.
  - Detailed task briefs (update Ch. 3 & Ch. 4.3 per `DEC-11`): `docs/thesis_task_instructions.md`.
  - Source inventory: `docs/thesis_document_inventory.md`.
  - [X] `THS-02A` (Dec 6): Send `SUP-01` alignment note & prepare clean `.docx` from `UTM-Thesis-Template-v5-2026-Reference.dotx` (remove `1.5 Captions / 1.6 Quotation / 1.7 Equation` placeholders).
  - [X] `THS-02B` (Dec 7): Rewrite Chapter 1 (`1.1–1.4.2`, `1.5 Scope`, `1.6 Organization`), generalizing away from hearing-aid/NLP scope.
  - [X] `THS-02C` (Dec 8): Update Chapter 2 (`2.1–2.7`), fix Table 1/2 typos/classifications, add RETECS/Westermo/APFDc/NSGA-II & dual research gap *(drafted in `docs/drafts/ch2_literature_review.md`)*.
    - [X] Plain-language revision of Section 2.2.2: removed sequence-variable notation and explained fault recall within the budget and faults found within the budget..
    - [X] Reorganized and drafted Section 2.3 (`2.3.1` 10-paper overview + `2.3.2`–`2.3.4` thematic subsections + `2.3.5` Tables 2.1–2.2), incorporating `Felding (2022)`, `Strandberg et al. (2017)`, and `Torbunova et al. (2024)` PDFs; verified zero em-dashes and zero semicolons.
    - [X] Drafted Section 2.4 prose and revised `Table 2.3`–`Table 2.4` to focus strictly on existing literature/benchmarks (`392` words, `0` em-dashes, `0` semicolons; no `"Present Study"` row or Ch. 3 specifics).
    - [X] Drafted Section 2.5 (Limitations of Existing Approaches) in `docs/drafts/ch2_literature_review.md` (`387` words, `0` em-dashes, `0` semicolons; Option A pure literature review framing).
    - [X] Drafted Section 2.6 (Research Gaps and Mapping to Research Objectives, `389` prose words, `Table 2.5`) and Section 2.7 (Chapter Summary, `174` words) in `docs/drafts/ch2_literature_review.md` (`0` em-dashes, `0` semicolons).
  - [ ] `THS-02D` (Dec 9–10): Rewrite Chapter 3 (`3.1–3.7` Option A), document `DEC-11`/`DEC-12` Westermo `N/rel=M` protocol, `sys_profile`/`cfg_signature`, `0.2x/1x/5x` regimes, and datasets/tools/statistical validation.
    - [X] Drafted Chapter 3 framework scaffold (`3.1`, `3.2` + `Figure 3.1` + MQF 7 justifications, `3.7`), pre-verified `Table 3.1`–`Table 3.5`, and section-by-section cheaper-model authoring instructions (`3.3`–`3.6`) in `docs/drafts/ch3_methodology.md`.
  - [ ] `THS-02E` (Dec 11): Rewrite Chapter `4.1` (unified pipeline, Eq. 4.1–4.3 + `A1` assumptions, `cost_nsga2`) & `4.2` (verified 5-test analytical proof + Pareto front).
  - [ ] `THS-02F` (Dec 12): Write Chapter `4.3 Result and Discussion` from the prior-only `EXP-04` results (`DEC-12`) + MQF 7 critical reflection; distinguish objective-specific candidate selections from a single deployable trade-off policy.
  - [ ] `THS-02G` (Dec 13): Assemble Chapters 1–4 in UTM `.docx`, run QA checklist, and submit draft to Ts. Dr. Johanna.
- `THS-03` (Dec 14–20): Supervisor feedback integration, front matter (`ABSTRACT`, `LIST OF SYMBOLS`, TOC/TOF), Chapter 5 status confirmation, and final submission.

---

## Backlog

### Loop 1: Model & Scope Hardening (`[L1-Model]`)
- *(ISS-05 complete; no open model items)*

### Loop 2: Datasets & Simulation (`[L2-Data]`)
- *(No open items)*

### Loop 3: Algorithms & Experiments (`[L3-Algo]`)
*(No open items)*

### Loop 4: Thesis Writing & Defense (`[L4-Thesis]`)
- [ ] **`THS-03` `[L4-Thesis]` Draft Chapters 4.4 (Results & Discussion) & 5 (Conclusion)**
  - Populate tables, Pareto fronts, boxplots, statistical p-values, threats to validity, and viva Q&A prep.

---

## Done
- [x] **`SUP-01` `[L4-Thesis]` Confirm dataset & scope pivot with Ts. Dr. Johanna** (confirmed 2026-12-09)
  - Approved replacing proprietary hearing-aid Excel data (+ NLP precondition extraction) with public embedded benchmarks (Westermo, ABB Paint Control/IOF-ROL) + controlled setup-time simulation, while keeping the approved thesis title intact.
- [x] **`EXP-05` `[L3-Algo]` Pareto knee/compromise analysis for prior-only candidates**
  - Added normalized geometric-knee and nearest-to-ideal selection in [`src/pareto_selection.py`](./src/pareto_selection.py) and [`experiments/analyze_exp05.py`](./experiments/analyze_exp05.py), with degenerate/no-clear-knee handling and realized-target scoring.
  - Processed 1,350 `(session, regime, seed)` selections from the DEC-12 raw CSV. All 1,350 fronts were classified `knee`; the knee and nearest-ideal candidates agreed in 636 selections (47.1%). Generated 1,350 Pareto PNG plots and CSV/Markdown outputs under [`results/exp05_pareto_knee/`](./results/exp05_pareto_knee/).
  - The geometric-knee mean realized normalized makespan/APFDc was `1.0203/0.6474` low, `1.0488/0.6340` medium, and `1.0547/0.6452` high. Nearest-ideal was `1.0187/0.6669`, `1.0526/0.6578`, and `1.0702/0.6656`, respectively. These are descriptive compromises, not a single deployable utility policy.
  - Focused selection tests: **4 passed**.
- [x] **`EXP-04` `[L3-Algo]` Re-run multi-session experiments & statistics under `DEC-11` / `DEC-12`**
  - Pinned Westermo source at commit `31ca0ab802fd2eecf3455c6622c2c18f5b3fe775`; ran 45 `(system, jid)` sessions across 9 rigs, three setup regimes, seeds 42–51, population 20, and 20 generations.
  - The first DEC-11 result is preserved in `results/westermo_exp04/` but superseded for final interpretation: it calibrated setup using target durations and selected candidates by realized metrics.
  - Corrected under `DEC-12`: setup costs, predicted candidate makespan/APFDc/Recall, and objective-specific per-seed candidate choices use prior-history estimates only. Target outcomes/durations are used only for scoring the selected sequence. The corrected run wrote 24,142 raw rows; EXP-02 wrote 3,075 comparisons, all marked `prior-estimate`.
  - Five of 45 sessions had zero target failures and were excluded from detection comparisons but retained for makespan analysis. Outputs: [`results/westermo_exp04_prior_only/`](./results/westermo_exp04_prior_only/) and [`results/westermo_exp04_prior_only_exp02/`](./results/westermo_exp04_prior_only_exp02/). Full suite: **135 passed, 13 warnings**.
- [x] **`DAT-06` `[L2-Data]` Build Westermo `N` + `rel=M` session pipeline with `sys_profile` & `cfg_signature` (`DEC-11`)**
  - Added [`src/westermo_pipeline.py`](./src/westermo_pipeline.py) for `N` + `M` filtering, final-valid-run deduplication by `(tid, parameters)`, result-3 rig capability profiles, and deterministic `cfg_signature` derivation.
  - Updated [`experiments/run_westermo_rolling.py`](./experiments/run_westermo_rolling.py) to filter target/prior history to nightly main-branch outcomes, keep the final valid run, select the final 365-day window, expose profile/signature counts in the manifest, and report 0.2x/1.0x/5.0x suite-level calibration.
  - Added normalized DEC-11 per-switch setup calibration in [`src/setup_mapping.py`](./src/setup_mapping.py). Verified by the full suite: **131 passed, 13 warnings**. The raw Westermo CSV is not currently present locally, so real-session smoke execution remains pending after DAT-01 source restoration.
- [x] **`ALG-04` `[L3-Algo]` Fix optimizer & baseline bugs before redoing experiments (`DEC-11`)**
  - Replaced per-call RNG resets in `src/cost_nsga2.py` with persistent seeded RNGs for sampling, crossover, and per-gene mutation; added `heuristic_seeding` and `initial_sequences`; corrected setup-greedy tie-breaking in `src/baselines.py`.
  - Added focused tests for heuristic/explicit seeding, seeded reproducibility, Pareto non-dominance, and setup-greedy fault-first ties. Verified by the full suite: **127 passed, 13 warnings**.
- [x] **`DAT-05` `[L2-Data]` Replace pooled Westermo primary evaluation with rolling session-level evaluation**
  - Accepted `DEC-10`; implemented chronological `(jid, system)` evaluation using prior-only same-rig/release history. Preserved pooled outputs as an exploratory baseline.
  - Evaluated 45 sessions across 9 rigs (8,857 outcome instances), wrote 15,230 EXP-01 rows, and ran EXP-02 over 135 session/regime suites. Reports and raw outputs are in `results/westermo_rolling/`.
  - The cost-aware optimizer did not reduce median makespan against recorded order in this sample; pooled-versus-rolling metrics remain descriptive and non-comparable due to different suite definitions and failure labels.
- [x] **`EXP-03` `[L3-Algo]` Show synthetic factor sensitivity**
  - Ran all 81 synthetic suites across sizes 50/100/200, setup ratios, sharing levels, and fault patterns; added marginal factor summaries and plots for six approaches. Results: `results/synthetic_sensitivity/`; full raw run: `results/exp01_synthetic_full/`. Uses one generated-data seed (42), so conclusions are conditional on that synthetic realization.
- [x] **`EXP-02` `[L3-Algo]` Run statistical significance & effect-size tests**
  - Added Wilcoxon signed-rank, Mann-Whitney U, Vargha-Delaney $\hat{A}_{12}$, Holm correction, and suite-level aggregation. Generated 900 comparisons across 36 suites and five baselines/metrics; outputs: `results/exp02/exp02_statistical_tests.csv`, `exp02_summary.csv`, `exp02_report.md`. Added 4 focused runner/statistics tests.
- [x] **`ALG-03` `[L3-Algo]` Implement Cost-Aware NSGA-II (`src/cost_nsga2.py`)**
  - Added seeded permutation NSGA-II with OX/PMX crossover, swap/inversion mutation, sequence-dependent makespan and negative-APFDc objectives, Pareto metadata, and runtime tracking. Added 7 focused tests.
- [x] **`THS-01` `[L4-Thesis]` Archive and classify thesis source documents** (`docs/thesis_document_inventory.md`; initial dissertation, proposal form, and UTM `.dotx` reference template identified and recorded)
- [x] **`ISS-05` `[L1-Model]` Remove NLP dependency in Ch. 3 & Ch. 4** (`DEC-09`; proprietary Word/Excel precondition extraction was removed; deterministic structured-field mappings replace it with no NLP package or source-text parsing)
- [x] **`DAT-04` `[L2-Data]` Build parameterized synthetic testbed generator** (Generated 81 one-seed suites in a 3×3×3×3 factorial: $N\in\{50,100,200\}$ × setup ratio × sharing density × fault skew. Implementation: `src/synthetic_generator.py`, `experiments/generate_synthetic_testbeds.py`, `tests/test_synthetic_generator.py`; artifacts: `data/synthetic/synthetic_manifest.csv`, `synthetic_summary.json`, 81 test/component CSV pairs, and `synthetic_testbed_report.md`; `DEC-06` records the synthetic generator conventions.)
- [x] **`DAT-03` `[L2-Data]` Design setup-component mapping for public benchmarks** (Westermo: 354 actionable tests, 390 unique components, median 5 components/test. ABB Paint Control: 89 tests/16 proxy clusters. IOF/ROL: 1,941 tests/16 proxy clusters. Low/medium/high setup costs use 0.25x/1x/2x benchmark median runtime. Implementation: `src/setup_mapping.py`, `experiments/build_setup_mappings.py`, `tests/test_setup_mapping.py`; report: `data/processed/dat03_setup_component_mapping_report.md`; `DEC-05` records the mapping and limitations.)
- [x] **`DAT-02` `[L2-Data]` Download & inspect ABB Robotics (`Paint Control` & `IOF/ROL`)** (Cloned RETECS at commit `9980ab6035f7...` and BootQA at commit `3569aebf5f0f...`; inspected Paint Control (25,594 rows, 89 tests, 352 cycles, 19.36% failure) and IOF/ROL (32,260 rows, 1,941 tests, 320 cycles, 28.79% failure). Reproducible inspection in `experiments/inspect_abb_retecs.py`; report at `data/processed/abb_retecs_inspection_report.md`; no native setup-component fields found.)
- [x] **`DAT-01` `[L2-Data]` Download & inspect Westermo `test-results-dataset`** (Cloned repo, unzipped `test-results.csv` (1,063,915 rows × 14 cols, 361 unique tests, 9 systems, 528 days). 5% failure rate, median test duration 79s, 366 unique path-words → natural component mapping for $A(T_i)$. Full report in `data/processed/westermo_inspection_report.md`)
- [x] **`ISS-01` `[L1-Model]` Fix Section 4.3 Analytical Proof (Table 3)** (Redesigned 5-test proof verified: Approach 3 strictly dominates on makespan `65 vs 93`, APFDc `0.5795 vs 0.5457`, and Faults@30min `0.58 vs 0.26`; Pareto front documented; 42 pytest assertions pass in `tests/test_analytical_proof.py`)
- [x] **`ISS-02` `[L1-Model]` Clarify Eq. (4.2) physical setup/teardown assumption** (`DEC-03` accepted: Exclusive Active-Rig / Folded Teardown A1; worked examples saved in `docs/cost_model_assumptions.md`)
- [x] **`SET-01` `[Setup]` Configure Python environment & test runner** (`.venv` on Python 3.12.10, `requirements.txt`, `pyproject.toml`, `pytest` smoke suite passing)
- [x] **`SET-00` `[Setup]` Initialize research workspace** (`AGENTS.md`, `TASKBOARD.md`, `WORKLOG.md`, `DECISIONS.md`, folder structure, Git repo & remote `utm_cost_aware_tcp`).
- [x] **`ISS-03` `[L1-Model]` Reconcile TCP full permutation vs. time-budget cutoff** (`DEC-07`; complete permutation plus 25/50/75% baseline-relative post-evaluation cutoffs)
  - Ensure proposal & code consistently treat TCP as full permutation prioritization (Chapter 1) while evaluating time-constrained performance via `APFDc` and `Recall@Budget` (25% / 50% / 75% time budgets).
- [x] **`ISS-04` `[L1-Model]` Decide scope of test-to-test blocking dependencies** (`DEC-08`; blocking/dependency constraints explicitly out of current scope; complete permutations and no prerequisite graph)
  - Section 3.2.1's fail-blocked-test example is operational motivation, not an algorithm constraint. Static or dynamic dependencies are deferred until native/reproducible dependency data is available.
- [x] **`ALG-01` `[L3-Algo]` Implement `src/cost_model.py`, `src/metrics.py`, and unit tests**
  - Implement Eq. (4.1)–(4.3), `APFD`, `APFDc`, and `Recall@Budget` with thorough `pytest` coverage (including edge cases: 0 faults, 1 test, identical components, disjoint components).
- [x] **`ALG-02` `[L3-Algo]` Implement baseline prioritizers (`src/baselines.py`)**
  - Random ordering, Fault-potential greedy, Setup-greedy (nearest-setup), and Standard Cost-Unaware NSGA-II (ignores component sharing, assumes fixed setup per test).
- [x] **`ALG-03` `[L3-Algo]` Implement Cost-Aware NSGA-II (`src/cost_nsga2.py`)**
  - Permutation encoding (OX/PMX crossover, swap/inversion mutation), bi-objective fitness (minimize total makespan / maximize early fault detection rate), runtime tracking (< 5 min target for $N=100$).
- [x] **`EXP-01` `[L3-Algo]` Run multi-seed experiments & sensitivity analysis**
  - Ran 10 seeds across Westermo, Paint Control, IOF/ROL, low/medium/high setup regimes, and the 27 N=50 synthetic factor combinations; raw seed summaries and algorithm distributions are saved under `results/`.