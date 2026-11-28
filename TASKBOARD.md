# TASKBOARD — Dissertation II Issue & Loop Tracker

> **Big Loop Tags:** `[Setup]` | `[L1-Model]` | `[L2-Data]` | `[L3-Algo]` | `[L4-Thesis]`
> **Rule:** Keep `In Progress` to 1–2 small loops at a time. Add newly discovered bugs or questions directly here.

---

## In Progress
- *(Empty — pick the first Small Loop from `Ready Next`)*

---

## Ready Next (Small Loops)
- [ ] **`SET-01` `[Setup]` Configure Python environment & test runner**
  - Resolve Windows Python path / virtual environment (`.venv`), install core dependencies (`numpy`, `pandas`, `pyyaml`, `pymoo` or `deap`, `scipy`, `matplotlib`, `pytest`), and verify `pytest` runs cleanly.
- [ ] **`ISS-02` `[L1-Model]` Clarify Eq. (4.2) physical setup/teardown assumption**
  - Decide whether switching from $T_{i-1}$ to $T_i$ tears down unused components (`A(T_{i-1}) \setminus A(T_i)`), whether teardown has a separate cost or is folded into $S(c)$, and whether fixed mandatory resets (`R(T_i)`) cover per-test reset overhead. Log choice in `DECISIONS.md`.
- [ ] **`ISS-01` `[L1-Model]` Fix Section 4.3 Analytical Proof (Table 3)**
  - Current 30-min toy example yields Approach 2 (`[TC4]`, 30 min, fault `0.9`) > Approach 3 (`[TC1, TC3]`, 27 min, fault `0.8`), which weakens the thesis claim. Redesign the 5-test analytical proof so Component Sharing clearly dominates on APFDc and/or faults-within-budget.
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
- [x] **`SET-00` `[Setup]` Initialize research workspace** (`AGENTS.md`, `TASKBOARD.md`, `WORKLOG.md`, `DECISIONS.md`, folder structure, Git repo & remote `utm_cost_aware_tcp`).
