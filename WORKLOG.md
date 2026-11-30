# WORKLOG — Research & Engineering Lab Notebook

> **Format:** Reverse-chronological (newest on top). Keep each entry factual: only record code changes, commands run, and directly observed outputs.

---

## 2026-11-30 | `[L1-Model]` `ISS-05` — Remove NLP Dependency
- **What was done:**
  - Added [`DEC-09`](./DECISIONS.md) to remove NLP from the implementation and thesis method.
  - Added [`docs/nlp_dependency_scope.md`](./docs/nlp_dependency_scope.md) with exact Chapter 3/4 replacement wording and scope boundaries.
  - Kept the implementation dependency-free of NLP: [`src/setup_mapping.py`](./src/setup_mapping.py) uses structured fields, regular expressions, and deterministic modulo partitioning.
  - Updated [`TASKBOARD.md`](./TASKBOARD.md) to mark ISS-05 complete.
- **Replacement scope:**
  - Westermo uses `path` word tokens, `system`, and `parameters`.
  - ABB uses numeric test-name modulo proxy clusters.
  - Synthetic suites generate known component memberships directly.
  - No proprietary Word/Excel document parsing is included in RQ1-RQ3 or the software requirements.
- **Verification:** `.\.venv\Scripts\python.exe -m pytest tests/test_setup_mapping.py -v` → 8 passed, 0 failed.
- **Next small loop:** `ALG-01` implement the cost model, metrics, and unit tests.

---

## 2026-11-30 | `[L1-Model]` `ISS-04` — Test-to-Test Blocking Dependency Scope
- **What was done:**
  - Added [`DEC-08`](./DECISIONS.md) to explicitly exclude test-to-test blocking and precedence constraints from the current research scope.
  - Defined that all algorithms produce complete permutations, even if a historical execution outcome is fail/invalid/pass.
  - Marked ISS-04 complete in [`TASKBOARD.md`](./TASKBOARD.md).
- **Scope result:**
  - The "if Test A fails, Test B and C are blocked" example is operational context from earlier thesis wording, not a required NSGA-II constraint.
  - Static or failure-dependent blocking is deferred as future work requiring dependency data and constraint-aware permutation semantics.
  - No current code or public dataset was changed because neither native dependencies nor a reproducible block/skip field is available.
- **Verification:** Documentation consistency check: DEC-08, TASKBOARD, and WORKLOG agree on scope; no cost equations or metric implementations changed.
- **Next small loop:** `ISS-05` remove or replace NLP dependency in Ch. 3 and Ch. 4.

---

## 2026-11-30 | `[L1-Model]` `ISS-03` — Full-Permutation vs. Time-Budget Scope
- **What was done:**
  - Added [`DEC-07`](./DECISIONS.md) to define TCP as producing/evaluating a complete permutation, with time budgets used only as post-prioritization cutoffs.
  - Standardized 25%, 50%, and 75% cutoffs as fractions of the unoptimized/baseline full-suite makespan.
  - Added [`src/metrics.py`](./src/metrics.py) with baseline-relative budget generation and full-step recall-at-budget calculation.
  - Added full-permutation/budget scope text to [`docs/analytical_proof_sec4_3.md`](./docs/analytical_proof_sec4_3.md).
  - Added 25/50/75% recall assertions to [`tests/test_analytical_proof.py`](./tests/test_analytical_proof.py) and focused metric edge tests in [`tests/test_metrics.py`](./tests/test_metrics.py).
- **Scope result:**
  - The 30-minute toy cutoff remains a concrete illustrative budget; it is not the algorithm scope.
  - The three standard experimental budgets are 26.75, 53.50, and 80.25 minutes for the analytical example, derived from the Approach 1 makespan of 107 minutes.
- **Verification:** `python -m pytest tests/test_metrics.py tests/test_analytical_proof.py -v` → 53 passed, 0 failed.
- **Next small loop:** `ISS-04` decide test-to-test blocking dependencies.

---

## 2026-11-30 | `[L2-Data]` `DAT-04` — Parameterized Synthetic Testbed Generator
- **What was done:**
  - Added [`src/synthetic_generator.py`](./src/synthetic_generator.py) with a seeded `SyntheticConfig`, test/component generators, four-factor configuration values, and factorial iteration.
  - Added [`experiments/generate_synthetic_testbeds.py`](./experiments/generate_synthetic_testbeds.py) to generate suite CSV pairs, a manifest, summaries, and a report.
  - Added [`DEC-06`](./DECISIONS.md) defining synthetic setup ratios, sharing densities, fault-skew concentrations, suite sizes, and reproducibility conventions.
  - Added [`tests/test_synthetic_generator.py`](./tests/test_synthetic_generator.py) covering suite invariants, seed reproducibility, fault normalization, factorial size, parameter validation, and positive costs.
- **Observed output:**
  - Default seed 42 produced 81 suites: 3 suite sizes × 3 setup ratios × 3 sharing densities × 3 fault skews.
  - Generated [`data/synthetic/synthetic_manifest.csv`](./data/synthetic/synthetic_manifest.csv), [`synthetic_summary.json`](./data/synthetic/synthetic_summary.json), [`synthetic_testbed_report.md`](./data/synthetic/synthetic_testbed_report.md), and 162 suite-level CSV files.
  - Each test has positive execution time and at least one component; normalized fault potential sums to 1; every suite contains at least one binary fault.
- **Verification:** `python -m pytest tests/test_synthetic_generator.py tests/test_setup_mapping.py tests/test_analytical_proof.py -v` → 54 passed, 0 failed in `.venv`. `python experiments/generate_synthetic_testbeds.py` generated 81 suites successfully.
- **Next small loop:** `ALG-01` implement cost model, metrics, and tests.

---

## 2026-11-30 | `[L2-Data]` `DAT-03` — Setup-Component Mapping for Public Benchmarks
- **What was done:**
  - Added [`src/setup_mapping.py`](./src/setup_mapping.py) for deterministic Westermo and ABB mappings plus low/medium/high setup scaling.
  - Added [`experiments/build_setup_mappings.py`](./experiments/build_setup_mappings.py) to generate test-level mappings and [`data/processed/dat03_setup_component_mapping_report.md`](./data/processed/dat03_setup_component_mapping_report.md).
  - Added [`DEC-05`](./DECISIONS.md) documenting the augmentation, proxy limitations, runtime units, and regime definitions.
  - Added 7 focused unit tests in [`tests/test_setup_mapping.py`](./tests/test_setup_mapping.py).
- **Observed mapping coverage:**
  - Westermo: 354 actionable tests, 390 unique components, median 5 components/test.
  - Westermo component mapping: unique `wordNNNN` path tokens plus `rig:<system>` and `parameter:<parameters>`.
  - Paint Control: 89 tests mapped across 16 deterministic proxy clusters.
  - IOF/ROL: 1,941 tests mapped across 16 deterministic proxy clusters.
  - Low/medium/high component setup costs are 0.25x/1x/2x the benchmark median test runtime.
- **Limitations:**
  - Public source files contain no native component or setup-time fields.
  - Westermo anonymized metadata is used as a defensible configuration proxy.
  - ABB cluster assignment is explicitly synthetic and is not interpreted as inferred semantic robot subsystems.
- **Verification:** `python -m pytest tests/test_setup_mapping.py tests/test_analytical_proof.py -v` → 49 passed, 0 failed. The mapping generator completed and wrote Westermo, Paint Control, IOF/ROL test-level CSV files.
- **Next small loop:** `DAT-04` build the parameterized synthetic testbed generator.

---

## 2026-11-30 | `[L2-Data]` `DAT-02` - Download & Inspect ABB Robotics
- **What was done:**
  - Cloned `mregorova/RETECS` at commit `9980ab6035f7a961c56e3b33e202bf2c18d15e6f` and `AsmarMuqeet/BootQA` at commit `3569aebf5f0f240d49ef0e820fd9af8c2d27f26f3`.
  - Added [`experiments/inspect_abb_retecs.py`](./experiments/inspect_abb_retecs.py) to inspect cycle, duration, verdict, test-history, and suite-size structure.
  - Generated [`data/processed/abb_retecs_inspection_report.md`](./data/processed/abb_retecs_inspection_report.md).
- **Key findings:**
  - Paint Control: 25,594 rows, 89 unique test names, 25,594 unique execution IDs, 352 cycles, 4,956 failures (19.36%), median duration 25,736 dataset-native units, median suite size 76 tests, and 257 cycles with at least one failure.
  - IOF/ROL: 32,260 rows, 1,941 unique test names, 32,260 unique execution IDs, 320 cycles, 9,289 failures (28.79%), median duration 57,046 dataset-native units, median suite size 24 tests, and 271 cycles with at least one failure.
  - Both CSVs have no missing values or duplicate execution IDs.
  - BootQA's derived test `time` and `rate` CSVs match the RETECS unique-test median duration and observed failure-rate aggregates.
  - Neither dataset contains native component, rig, or setup-time fields; `Name` is only a numeric test identifier.
- **Verification:** `python experiments/inspect_abb_retecs.py` completed and wrote the report successfully.
- **Next small loop:** `DAT-03` design the transparent setup-component mapping for Westermo and ABB.

---

## 2026-11-30 | `[L2-Data]` `DAT-01` — Download & Inspect Westermo Test-Results-Dataset
- **What was done:**
  - Cloned `westermo/test-results-dataset` (CC BY 4.0) to `data/raw/westermo-test-results-dataset/`.
  - Extracted `test-results.csv` (128 MB, tab-separated) from `test-results.zip`.
  - Ran comprehensive Python inspection scripts covering schema, missing values, result distribution, test durations, session/cycle structure, path keyword analysis, and component-mapping potential.
  - Created full inspection report at [`data/processed/westermo_inspection_report.md`](./data/processed/westermo_inspection_report.md).
- **Key findings:**
  - **1,063,915 rows × 14 columns**, 361 unique test cases, 9 test systems, 528 days of nightly testing.
  - **Missing values:** Only `sduration` (0.82%); all test-level fields 100% complete.
  - **Result distribution:** 92.6% pass, 4.9% fail, 2.2% invalid, 0.3% unmappable. **Actionable failure rate: 5.03%** (nightly: 3.88%).
  - **Test durations:** Median 79s (mean 102s), range 1s–107,387s. P99 = 442s — outlier cap needed.
  - **Nightly sessions:** 5,649 sessions; median suite size 143 tests (P25=116, P75=169); 70.8% contain ≥1 failure.
  - **Path structure:** Space-separated anonymized keywords (`wordNNNN`), 2–7 words per path. **366 unique words** across 361 tests → natural mapping to setup components $A(T_i)$. 44 unique first-word groups act as protocol family clusters. Words shared by up to 39 tests provide rich component-reuse structure for the cost model.
  - **Parameters:** 20 unique values; 85% of tests use `p0-2`; limited discriminative power as sub-components.
  - **Component-mapping strategy for `DAT-03`:** `A(T_i) = {wordNNNN tokens in path(T_i)}`, `R(T_i) = oduration(T_i)`.
- **Verification:** Two Python inspection scripts (`inspect_westermo.py`, `inspect_westermo_2.py`) executed successfully against the full 1M+ row CSV. All reported numbers directly observed from pandas output.
- **Next small loop:** `DAT-02` (download & inspect ABB Robotics) or `DAT-03` (design setup-component mapping).

---

## 2026-11-30 | `[L2-Data]` `DEC-04` — Lock Dataset Selection: Westermo (Primary) + ABB (Secondary) + Synthetic
- **What was done:**
  - Evaluated 6 candidate TCP datasets (Westermo, ABB Paint Control/IOF/ROL, TCP-CI, SDC-Scissor, SIR/Defects4J) against 5 selection criteria: industrial/embedded origin, black-box observability, metadata for component mapping, TCP literature precedent, and public availability.
  - Recorded [`DEC-04`](./DECISIONS.md) adopting a 3-tier evaluation design:
    1. **Westermo** (primary) — richest metadata (`system`, `path`, `parameters`) for defensible component mapping.
    2. **ABB Paint Control & IOF/ROL** (secondary) — most cited TCP benchmark, enables direct comparison with 20+ prior papers; low marginal effort.
    3. **Synthetic generator** (`DAT-04`) — controlled sensitivity analysis across setup-to-execution ratio, sharing density, fault skew, and suite size.
  - Rejected TCP-CI (no hardware context), SDC-Scissor (simulation only), and SIR/Defects4J (violates black-box assumption).
  - Documented 5 explicit dataset selection criteria for Chapter 4, Section 4.2 (viva defense ready).
- **Key rationale:** Two real industrial benchmarks from distinct domains (networking + robotics) pre-empt generalizability concerns. More datasets multiply effort without adding hardware-dependent diversity. Fewer datasets invite examiner pushback.
- **Verification:** Decision documentation only; no code or data files modified.
- **Next small loop:** `DAT-01` (download & inspect Westermo) or `ISS-03`–`ISS-05` from L1-Model backlog.

---

## 2026-11-30 | `[L1-Model]` `ISS-01` — Verify & Finalize Section 4.3 Analytical Proof
- **What was done:**
  - Computationally verified every numerical claim in [`docs/analytical_proof_sec4_3.md`](./docs/analytical_proof_sec4_3.md) via exhaustive Python enumeration of all $5! = 120$ permutations (scratch script `verify_proof.py`).
  - All step costs, cumulative times, cumulative faults, makespans, $\text{APFD}_c$ values, and Faults@Budget numbers match the document exactly.
  - Expanded [`tests/test_analytical_proof.py`](./tests/test_analytical_proof.py) from the original 2 tests to **42 pytest assertions** organized in 9 test classes, covering:
    - Suite definition properties (fault sum = 1.0, standalone costs, total execution)
    - Each approach's step costs, makespans, cumulative faults, $\text{APFD}_c$, and Faults@Budget
    - Strict dominance of Approach 3 over Approaches 1 and 2 on all three metrics
    - Exhaustive 120-permutation: global min makespan = 65, Pareto-optimality, best $\text{APFD}_c$ among min-makespan sequences
    - Cost model edge cases (single test, identical/disjoint/superset/subset component transitions)
  - **42 passed, 0 failed** (`pytest tests/test_analytical_proof.py -v`, 0.13s).
  - Updated Section 4 of `analytical_proof_sec4_3.md` with the full **Pareto front table** (3 Pareto-optimal sequences) and enriched takeaways:
    - Approach 3 is the global minimum makespan (65 min) **and** achieves the best $\text{APFD}_c$ among all 24 sequences that tie at 65 min.
    - The highest-$\text{APFD}_c$ sequence overall (`0.6287`, `T1→T2→T4→T3→T5`) inflates makespan from 65 to 93 min (+43%), demonstrating the genuine trade-off that motivates bi-objective NSGA-II.
  - Added Section 5 (Computational Verification) to the document referencing the 42 pytest tests.
- **Key findings:**
  - Approach 3 (`T1→T2→T3→T4→T5`) strictly dominates Approach 2 (Fault-Only) on **all** evaluation criteria: makespan (65 vs 93, −30.1%), $\text{APFD}_c$ (0.5795 vs 0.5457, +6.2%), Faults@30min (0.58 vs 0.26, +2.23×).
  - The C1 cluster saves 28 min of setup transitions; the T4→T5 C2 reuse saves another 14 min.
  - **ISS-01 is fully resolved.** The original problem (Approach 2 beating Approach 3) no longer exists; the redesigned proof has been verified exhaustively and by pytest.
- **Verification:** `pytest tests/test_analytical_proof.py -v` → 42 passed, 0 failed.
- **Next small loop:** `DAT-01` (download & inspect Westermo `test-results-dataset`) or `ISS-03` / `ISS-04` / `ISS-05` from L1-Model backlog.

---

## 2026-11-29 | `[L1-Model]` `ISS-02` — Lock Eq. (4.2) Physical Bench-State & Teardown Assumption (A1)
- **What was done:**
  - Evaluated four candidate interpretations of Eq. (4.2) against RQ1–RQ3, implementation complexity, and public-benchmark grounding (`Westermo`, `ABB Robotics`): Exclusive Active-Rig with Folded Teardown (`A1`), Exclusive Active-Rig with Explicit Teardown `D(c)` (`A2`), Hybrid Mutex Slots + Persistent Cache (`B`), and Pure Persistent Cache (`C`).
  - Selected **A1 (Exclusive Active-Rig Isolation with Folded Teardown)** and recorded [`DEC-03`](./DECISIONS.md) in [`DECISIONS.md`](./DECISIONS.md).
  - Updated [`AGENTS.md`](./AGENTS.md) canonical conventions (`Section 6`) and marked `ISS-02` done in [`TASKBOARD.md`](./TASKBOARD.md).
  - Created [`docs/cost_model_assumptions.md`](./docs/cost_model_assumptions.md) with thesis/viva-ready worked numerical examples comparing **A1 vs. A2** (`S=10, R=5, D=2` trace) and demonstrating **Cost-Aware vs. Cost-Unaware** savings on **retests and immediate setup reuse**.
- **Key modeling rationale:**
  - Persistent bench cache (`C`) makes full-suite makespan order-invariant, contradicting RO2.
  - Explicit separate teardown (`A2`) pairs every setup with one teardown across a clean start/end run, making total makespan and optimal ordering equivalent to `A1` (`S'(c) = S(c) + D(c)`) while forcing an unmeasured second synthetic parameter `D(c)` on public datasets.
  - Under `A1`, consecutive reuse and immediate retests incur zero reconfiguration cost (`A(T_i) \ A(T_{i-1}) = empty`), charging only `R(T_i) = E(T_i) + rho(T_i)`.
- **Verification:** Documentation-only modeling loop; no Python source or test files modified.
- **Next small loop:** `ISS-01` (redesign Section 4.3 5-test analytical proof) or `DAT-01` (download and inspect Westermo `test-results-dataset`).

---

## 2026-11-28 | `[Setup]` `SET-01` — Python Environment & Test Runner Configuration
- **What was done:**
  - Installed standard Python `3.12.10` (`Python.Python.3.12` via `winget`, located at `C:\Users\tanse\AppData\Local\Programs\Python\Python312\python.exe`) because the pre-existing Microsoft Store `WindowsApps` Python alias failed inside the restricted execution environment.
  - Created `.venv` with Python `3.12.10` (`pip 25.0.1`) and added [`pyproject.toml`](./pyproject.toml), [`requirements.txt`](./requirements.txt), and [`tests/test_env_smoke.py`](./tests/test_env_smoke.py).
  - Updated [`README.md`](./README.md) with `.venv` setup and test execution commands.
- **Key findings / issues resolved:**
  - Windows Smart App Control (`VerifiedAndReputablePolicyState = 1`) blocked unsigned C-extension `.pyd` files from bleeding-edge PyPI releases (`pandas 3.1.1`, `matplotlib 3.11.2`, `scipy 1.18.1`, `cffi 2.1.1`).
  - Pinning established releases (`numpy==2.2.6`, `pandas==2.2.3`, `pyyaml==6.0.4`, `pymoo==0.6.2`, `cffi==1.17.1`, `scipy==1.15.2`, `matplotlib==3.9.4`, `pytest==9.2.0`) resolved all DLL load blocks cleanly.
- **Verification:**
  - `.\.venv\Scripts\python.exe -m pytest` ran inside the sandbox and passed (`3 passed, 13 warnings in 1.92s` in [`tests/test_env_smoke.py`](./tests/test_env_smoke.py), verifying `NSGA2`, `scipy.stats.mannwhitneyu`, `pandas`, `matplotlib`, `yaml`, and `src` package imports).
- **Next small loop:** `ISS-02` (clarify Eq. 4.2 physical setup/teardown assumption and log in `DECISIONS.md`).

---

## 2026-11-28 | `[Setup]` `SET-00` — Workspace Initialization & Proposal Audit
- **What was done:**
  - Audited Dissertation II proposal draft and CV to align thesis scope with remaining 2-semester timeline and job change.
  - Set up workspace structure (`docs/`, `data/`, `src/`, `experiments/`, `results/`, `tests/`), root tracking files (`AGENTS.md`, `TASKBOARD.md`, `WORKLOG.md`, `DECISIONS.md`), and Git repository linked to `https://github.com/sengtan/utm_cost_aware_tcp.git`.
  - Seeded `TASKBOARD.md` with initial issues from proposal review (`ISS-01` to `ISS-05`, `DAT-01` to `DAT-04`, `ALG-01` to `ALG-03`, `EXP-01` to `EXP-02`, `THS-01` to `THS-03`, `SUP-01`).
- **Key findings / issues identified:**
  - Public TCP datasets (`westermo/test-results-dataset`, ABB `Paint Control` / `IOF/ROL`, `SDC-Scissor`, `TCP-CI`) provide execution durations and historical verdicts, not component-level hardware setup times—confirming the literature gap and motivating a 2-tier validation design (augmented public benchmarks + parameterized synthetic simulator).
  - Section 4.3 analytical proof currently yields lower fault potential for Approach 3 (`0.8`) than Approach 2 (`0.9`), needing revision (`ISS-01`).
  - Windows `python.exe` currently hits the Windows Store execution alias error; need to locate/configure the actual Python environment (`SET-01`).
- **Next small loop:** `SET-01` (configure Python `.venv` + `pytest`) and `ISS-02` / `ISS-01` (lock cost model assumptions & fix analytical proof).
