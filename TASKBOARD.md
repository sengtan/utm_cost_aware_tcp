# TASKBOARD — Dissertation II Issue & Loop Tracker

> **Big Loop Tags:** `[Setup]` | `[L1-Model]` | `[L2-Data]` | `[L3-Algo]` | `[L4-Thesis]`
> **Rule:** Keep `In Progress` to 1–2 small loops at a time. Add newly discovered bugs or questions directly here.

---

## In Progress
- *(Empty — pick the first Small Loop from `Ready Next`)*

---

## Ready Next (Small Loops)
- [ ] **`DAT-01` `[L2-Data]` Download & inspect Westermo `test-results-dataset`**
  - Pull sample/full dataset from `westermo/test-results-dataset`, inspect columns (`jid`, `system`, `sessiontype`, `rel`, `tid`, `path`, `parameters`, `oduration`, `result`), missing values, cycle structure, and failure rates.

---

## Backlog

### Loop 1: Model & Scope Hardening (`[L1-Model]`)
- [ ] **`ISS-03` `[L1-Model]` Reconcile TCP full permutation vs. time-budget cutoff**
  - Ensure proposal & code consistently treat TCP as full permutation prioritization (Chapter 1) while evaluating time-constrained performance via `APFDc` and `Recall@Budget` (25% / 50% / 75% time budgets).
- [ ] **`ISS-04` `[L1-Model]` Decide scope of test-to-test blocking dependencies**
  - Section 3.2.1 mentions "if Test A fails, Test B & C are blocked", which is absent in Chapter 4. Either formulate precedence constraints in NSGA-II or explicitly scope dependencies out as Future Work.
- [ ] **`ISS-05` `[L1-Model]` Remove or replace NLP dependency in Ch. 3 & Ch. 4**
  - NLP in Section 4.2.2 was only needed to parse proprietary hearing-aid Word/Excel preconditions. Decide whether to remove NLP cleanly so software requirements stay lean.

### Loop 2: Datasets & Simulation (`[L2-Data]`)
- [ ] **`DAT-02` `[L2-Data]` Download & inspect ABB Robotics (`Paint Control` & `IOF/ROL`)**
  - Inspect cycle structure, test durations, and fault histories from RETECS replication data (`mregorova/RETECS` or `AsmarMuqeet/BootQA`).
- [ ] **`DAT-03` `[L2-Data]` Design setup-component mapping for public benchmarks**
  - Define a deterministic, defensible way to attach hardware/configuration setup components and setup times $S(c)$ to Westermo (e.g., via `system`, `path`, `parameters`) and ABB suites, plus low/medium/high setup-overhead regimes.
- [ ] **`DAT-04` `[L2-Data]` Build parameterized synthetic testbed generator**
  - Generate configurable test suites ($N \in \{50, 100, 200\}$) varying setup-to-execution ratio, component-sharing density, and fault-potential skew for controlled sensitivity experiments.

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
- [x] **`ISS-01` `[L1-Model]` Fix Section 4.3 Analytical Proof (Table 3)** (Redesigned 5-test proof verified: Approach 3 strictly dominates on makespan `65 vs 93`, APFDc `0.5795 vs 0.5457`, and Faults@30min `0.58 vs 0.26`; Pareto front documented; 42 pytest assertions pass in `tests/test_analytical_proof.py`)
- [x] **`ISS-02` `[L1-Model]` Clarify Eq. (4.2) physical setup/teardown assumption** (`DEC-03` accepted: Exclusive Active-Rig / Folded Teardown A1; worked examples saved in `docs/cost_model_assumptions.md`)
- [x] **`SET-01` `[Setup]` Configure Python environment & test runner** (`.venv` on Python 3.12.10, `requirements.txt`, `pyproject.toml`, `pytest` smoke suite passing)
- [x] **`SET-00` `[Setup]` Initialize research workspace** (`AGENTS.md`, `TASKBOARD.md`, `WORKLOG.md`, `DECISIONS.md`, folder structure, Git repo & remote `utm_cost_aware_tcp`).
