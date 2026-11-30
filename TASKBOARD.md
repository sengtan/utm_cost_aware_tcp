# TASKBOARD — Dissertation II Issue & Loop Tracker

> **Big Loop Tags:** `[Setup]` | `[L1-Model]` | `[L2-Data]` | `[L3-Algo]` | `[L4-Thesis]`
> **Rule:** Keep `In Progress` to 1–2 small loops at a time. Add newly discovered bugs or questions directly here.

---

## In Progress
- *(Empty — DAT-04 complete)*

---

## Ready Next (Small Loops)
- *(DAT-04 complete; next loop is in L3-Algo)*

---

## Backlog

### Loop 1: Model & Scope Hardening (`[L1-Model]`)
- *(ISS-05 complete; no open model items)*

### Loop 2: Datasets & Simulation (`[L2-Data]`)
- *(No open items)*

### Loop 3: Algorithms & Experiments (`[L3-Algo]`)
- [ ] **`ALG-01` `[L3-Algo]` Implement `src/cost_model.py`, `src/metrics.py`, and unit tests**
  - Implement Eq. (4.1)–(4.3), `APFD`, `APFDc`, and `Recall@Budget` with thorough `pytest` coverage (including edge cases: 0 faults, 1 test, identical components, disjoint components).
- [ ] **`ALG-02` `[L3-Algo]` Implement baseline prioritizers (`src/baselines.py`)**
  - Random ordering, Fault-potential greedy, Setup-greedy (nearest-setup), and Standard Cost-Unaware NSGA-II (ignores component sharing, assumes fixed setup per test).
- [ ] **`ALG-03` `[L3-Algo]` Implement Cost-Aware NSGA-II (`src/cost_nsga2.py`)**
  - Permutation encoding (OX/PMX crossover, swap/inversion mutation), bi-objective fitness (minimize total makespan / maximize early fault detection rate), runtime tracking (< 5 min target for $N=100$).
- [ ] **`EXP-01` `[L3-Algo]` Run multi-seed experiments & sensitivity analysis**
  - Run ≥ 10–30 seeds per algorithm across Westermo, ABB benchmarks, and synthetic regimes; save raw results CSVs and Pareto/APFDc plots to `results/`.
- [ ] **`EXP-02` `[L3-Algo]` Run statistical significance & effect-size tests**
  - Apply Wilcoxon signed-rank / Mann-Whitney U tests and Vargha-Delaney $\hat{A}_{12}$ (or Cliff's delta) across baselines vs. Cost-Aware NSGA-II.

### Loop 4: Thesis Writing & Defense (`[L4-Thesis]`)
- [ ] **`THS-01` `[L4-Thesis]` Archive current proposal docs in `docs/`**
  - Store original proposal PDF/DOCX and thesis template in `docs/` for versioned comparison.
- [ ] **`THS-02` `[L4-Thesis]` Revise Chapters 1, 3, and 4 for general hardware-dependent systems**
  - Generalize hearing-aid wording, update Data Sourcing & Preparation (Section 4.2.1–4.2.2), insert corrected analytical proof, and document exact experimental design.
- [ ] **`THS-03` `[L4-Thesis]` Draft Chapters 4.4 (Results & Discussion) & 5 (Conclusion)**
  - Populate tables, Pareto fronts, boxplots, statistical p-values, threats to validity, and viva Q&A prep.

---

## Needs Supervisor Alignment
- [ ] **`SUP-01` `[L4-Thesis]` Confirm dataset & scope pivot with Ts. Dr. Johanna**
  - Confirm replacing proprietary hearing-aid Excel data (+ NLP precondition extraction) with public embedded benchmarks (Westermo, ABB Paint Control/IOF-ROL) + controlled setup-time simulation, while keeping the approved thesis title intact.

---

## Done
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