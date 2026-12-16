# CHAPTER 3

# RESEARCH METHODOLOGY

## 3.1 Introduction

This chapter outlines the research methodology that will be implemented to tackle the identified limitations and research gaps identified in CHAPTER 2 and to answer RQ1 to RQ3. The existing black-box test case prioritization (TCP) methods rely on static per-test execution durations and ignore the hardware reconfiguration overhead costs when consecutive tests require different test-rig setups. To address this limitation without relying on having access to source code or proprietary documentation, this study will follow a six phase black-box research methodology.

The rest of this chapter starts with introducing the six phase research framework and justification of the main methodological choices in Section 3.2. Then Section 3.3 describes the Westermo benchmark, its setup-model augmentations, and the software and hardware tools used in the study. Section 3.4 explains the proposed sequence-dependent cost model, cost-aware NSGA-II design, and baseline methods. Section 3.5 details the experimental design and chronological evaluation procedure. Section 3.6 defines the evaluation metrics and non-parametric statistical validation protocol. Section 3.7 will summarize the chapter.

## 3.2 Research Framework

The research will be conducted following a structured, six-phase methodology that progresses from literature synthesis to mathematical modelling, benchmark preparation, algorithm design, empirical execution, and statistical validation. Figure 1 illustrates the overall research framework and the flow of artifacts across all six phases.

```mermaid
flowchart TD
    subgraph P1["Phase 1: Literature Review and Gap Analysis"]
        P1A["Activities:
- Review black-box TCP, setup-cost, and NSGA-II literature
- Identify limitations and gaps G1-G3"]
        P1O["Outcome:
- Classified TCP approaches
- Research gaps linked to RQ1-RQ3"]
        P1A --> P1O
    end
    subgraph P2["Phase 2: Sequence-Dependent Cost Model"]
        P2A["Activities:
- Formulate the setup and execution cost model
- Define active-rig assumption A1 and scope"]
        P2O["Outcome:
- Cost-model specification and assumptions for RO1"]
        P2A --> P2O
    end
    subgraph P3["Phase 3: Benchmark Preparation"]
        P3A["Activities:
- Filter and deduplicate Westermo N + M sessions
- Map test configurations to setup components and cost regimes"]
        P3O["Outcome:
- Westermo session suites and setup-cost inputs prepared for evaluation"]
        P3A --> P3O
    end
    subgraph P4["Phase 4: Prioritizer Design"]
        P4A["Activities:
- Design cost-aware permutation NSGA-II
- Define recorded-order, random, greedy, and cost-unaware baselines"]
        P4O["Outcome:
- Complete test-order permutations and NSGA-II Pareto candidates"]
        P4A --> P4O
    end
    subgraph P5["Phase 5: Experimentation and Evaluation"]
        P5A["Activities:
- Calibrate setup costs and score candidates using prior history
- Evaluate selected orders with target outcomes and durations"]
        P5O["Outcome:
- Prior-only selections and realized target metrics kept separate"]
        P5A --> P5O
    end
    subgraph P6["Phase 6: Comparison and Statistical Validation"]
        P6A["Activities:
- Compare makespan, APFDc, and budget-based fault detection
- Apply Wilcoxon and Mann-Whitney U tests
- Measure effect size and apply Holm correction"]
        P6O["Outcome:
- Comparative findings, statistical evidence, and study limitations"]
        P6A --> P6O
    end
    P1O --> P2A
    P2O --> P3A
    P3O --> P4A
    P4O --> P5A
    P5O --> P6A
```

**Figure 1: Research Framework**

The framework links the research activities to the objectives in CHAPTER 1. Phase 1 reviews black-box TCP, setup costs, and multi-objective optimization, and establishes the gaps in CHAPTER 2. Phase 2 addresses RO1 by specifying sequence-dependent setup costs under exclusive active-rig isolation. Setup is charged for components needed by the next test but not already active, while teardown is included in component setup costs. Phase 3 prepares the Westermo sessions and derives component mappings and setup-cost inputs.

Phase 4 addresses RO2 by adapting NSGA-II to complete test-order permutations. It jointly minimizes sequence-dependent makespan and maximizes APFDc, and is compared with five baselines: recorded order, random, fault-greedy, setup-greedy, and cost-unaware NSGA-II. Phase 5 addresses RO3 through experiments across the defined setup-cost regimes and seeds. Prior history is used for setup-cost calibration and Pareto selection. Target outcomes and durations are used only for evaluation.

Westermo is selected as the evaluation benchmark because its public industrial logs include execution durations, verdicts, and structured configuration metadata that support chronological, black-box evaluation. Because Westermo does not record component-level setup times, deterministic configuration mappings and calibrated setup-cost regimes supply modeled setup inputs rather than measured switching times. Alternative benchmarks were considered and excluded from the evaluation. ABB Paint Control and IOF/ROL lack native hardware-component or configuration metadata, so any component grouping would rely on an arbitrary identifier proxy rather than real hardware or configuration metadata. Synthetic testbeds rely on assumed generative distributions rather than real industrial execution logs. Google GSDTSR represents software continuous integration, SDC-Scissor is virtual simulation, and SIR and Defects4J focus on software testing, so none of them provide the physical hardware-rig context required here.

The study uses permutation NSGA-II because the objectives can conflict, and a single weighted score would require choosing their relative importance in advance. Possible test orders grow factorially with suite size, making exhaustive exact search unsuitable for the larger suites in this study. Fault-greedy prioritizes expected fault detection without accounting for setup switches. Setup-greedy reduces setup changes but may delay tests with higher fault potential. NSGA-II searches for a Pareto front of schedules that represent different trade-offs.

Candidate selection follows a prior-only rule. Objective endpoints are selected using their corresponding prior-history estimates. The study also evaluates two Pareto compromise rules, the normalized geometric knee and nearest-to-ideal selection. These are separate selection strategies, not one combined deployment policy. Realized target outcomes are used only after selection to measure performance.

Phase 6 compares makespan, APFDc, and budget-based fault detection. Because these measures may be bounded or skewed across sessions and seeds, the study uses non-parametric tests. Paired two-sided Wilcoxon signed-rank tests compare cost-aware NSGA-II with seed-matched stochastic baselines. Two-sided Mann-Whitney U tests compare it with deterministic baselines. Vargha-Delaney $\hat{A}_{12}$ measures effect size, and Holm correction adjusts for multiple comparisons. This phase provides comparative evidence and study limitations.

## 3.3 Dataset and Tools Overview

This study uses the Westermo Test Results Dataset as the evaluation benchmark, augmented with deterministic setup-component mappings and calibrated setup-cost regimes. It contains 1,063,915 execution records from 9 test rigs across 528 days. The raw data records test identifiers, rig and release fields, session type, test paths, configuration parameters, pass and fail results, and execution durations. The median recorded execution duration is 79 seconds.

For the chronological evaluation, this study uses nightly sessions (`sessiontype='N'`) on the main branch (`rel='M'`). Invalid and unmappable records are excluded when selecting the valid target suite. Each session is deduplicated to unique test and configuration instances, with the final valid run retained. Earlier outcomes from the same rig and release provide prior fault potential and runtime estimates. Target session outcomes and durations are used only for retrospective evaluation. The mapping uses `wordNNNN` tokens from `path`, `system`, and `parameters` to form each test component set. The `sys_profile` summarizes rig capability constraints and the `cfg_signature` identifies test configuration characteristics. As noted in Section 3.2, ABB Paint Control, ABB IOF/ROL, and synthetic testbeds were considered during benchmark selection but excluded from the final evaluation.

The implementation uses Python 3.12.10 and the `pymoo` 0.6.2 optimization framework. Pandas and NumPy load and process the dataset. SciPy performs the statistical tests and Matplotlib produces plots. PyYAML manages experimental configuration. Pytest verifies the cost equations, metric calculations, deduplication logic, and optimizer invariants. Experiments run on a Windows desktop workstation with an Intel Core i5-10400F processor, 32 GB RAM, and an NVIDIA GeForce GTX 1660 GPU.

**Table 6: Overview of the Westermo Evaluation Benchmark and Setup-Cost Regimes**

| Benchmark | Role in Study | Raw Size / Scope | Native Fields Used | Setup-Component Mapping | Setup-Cost Regimes |
| --- | --- | --- | --- | --- | --- |
| Westermo Test Results Dataset | Industrial chronological evaluation | 1,063,915 raw rows, 9 rigs (`system11` to `system96`), 361 unique test IDs, 45 sampled `N` + `M` sessions (8,558 raw instances, 8,276 unique valid runs) | `jid`, `system`, `sessiontype`, `rel`, `sstarted`, `oid`, `tid`, `path`, `parameters`, `result`, `ostarted`, `oduration` | `wordNNNN` tokens from `path`, `system`, and `parameters` (`cfg_signature` + `sys_profile`) | `0.2x` low, `1.0x` medium, `5.0x` high calibrated from prior predicted runtimes |

**Table 7: Software Environment and Hardware Platform**

| Category | Component / Tool | Verified Version / Specification | Role in Research |
| --- | --- | --- | --- |
| Programming Language | Python | 3.12.10 | Core implementation of cost model, pipelines, and experiments |
| Multi-Objective Optimization | `pymoo` | 0.6.2 | NSGA-II framework, permutation operators (`OX`, `Inversion`), repair |
| Numerical and Data Processing | `numpy`, `pandas`, `pyyaml` | 2.2.6, 2.2.3, 6.0.4 | Array math, dataset loading, chronological filtering, CSV manifests |
| Statistical Analysis and Plotting | `scipy`, `matplotlib` | 1.15.2, 3.9.4 | Wilcoxon, Mann-Whitney U, Pareto and sensitivity visualizations |
| Automated Testing | `pytest` | 9.2.0 | Unit verification of cost equations, metrics, and optimizer invariants |
| Hardware Platform | Personal Desktop PC | Intel Core i5-10400F CPU, 32 GB RAM, NVIDIA GeForce GTX 1660 GPU, Windows OS | Local execution of data pipelines, multi-seed experiments, and statistical runs |

## 3.4 Proposed Method and Baselines

This study represents each test case $T_i$ in black-box form using a test identifier, required component set $A(T_i)$, fixed per-test runtime $R(T_i)$, and prior-estimated fault-detection potential $p(T_i)$. Runtime represents execution duration plus a mandatory non-shareable reset. The setup model uses the Exclusive Active-Rig Isolation with Folded Teardown assumption. Components from the preceding test remain active. Components that are no longer required are cleared. Shared components remain mounted at zero cost. Only newly required components incur setup cost $S(c)$. Teardown is folded into $S(c)$ to avoid an unmeasured separate parameter. The formal equations are presented in CHAPTER 4.

The proposed cost-aware NSGA-II encodes a complete permutation of test indexes. Repair removes duplicate indexes and appends missing indexes. Every candidate therefore contains all valid tests exactly once. Duplicate elimination prevents repeated identical schedules from occupying population slots. The optimizer minimizes sequence-dependent total makespan and negative APFDc, represented as $(\text{TotalTime}(L), -\text{APFDc}(L))$. It searches for schedules that provide different makespan and fault-detection trade-offs.

The configuration uses population size 20 and 20 generations. Order Crossover is the default crossover operator, with probability 0.9. Inversion mutation is the default operator, with probability $1/N$ per individual. A persistent seeded random number generator supports sampling, crossover, and mutation. Heuristic seeding adds the unoptimized, setup-greedy, and fault-greedy sequences to random permutations in the initial population. This provides useful starting schedules while retaining population diversity.

Table 8 compares six approaches. The unoptimized baseline preserves recorded execution order and supplies the normalized makespan reference. Random prioritization creates one complete permutation for each fixed seed. Fault-greedy prioritization orders tests by descending prior fault potential while ignoring setup cost. Setup-greedy prioritization selects the remaining test with the smallest next incremental step cost. Ties use descending fault potential, then original suite position. These baselines represent recorded, uninformed, fault-first, and setup-first policies.

The cost-unaware NSGA-II baseline uses permutation encoding and the same evolutionary operators, but does not model component reuse. It charges a fixed standalone setup sum and calculates APFDc with fixed step costs. It therefore cannot capture savings from consecutive tests that share active components. The proposed cost-aware NSGA-II evaluates the full sequence-dependent transition cost in every fitness calculation. It can reduce costly component activation while considering early fault detection.

All prioritizers generate complete permutations. The 25%, 50%, and 75% limits are post-prioritization evaluation cutoffs, not constraints that shorten the generated permutation. Test-to-test blocking dependencies are outside scope because the public benchmark records do not provide a reproducible precedence graph. NLP is also outside scope. Component membership comes only from structured Westermo fields.

**Table 8: Compared Prioritization Algorithms and Cost Assumptions**

| Algorithm Label | Category | Setup-Cost Modeling | Fault-History Use | Output Type | Role in Evaluation |
| --- | --- | --- | --- | --- | --- |
| unoptimized | Recorded Baseline | Evaluated with sequence-dependent model | None, recorded `ostarted` order | Single sequence | Normalized makespan reference, value 1.0 |
| random | Uninformed Stochastic | Evaluated with sequence-dependent model | None | Single sequence per seed, 42 to 51 | Lower-bound stochastic baseline |
| fault-greedy | Single-Objective Greedy | Ignored during ordering | Descending predicted fault potential | Single sequence | Fault-first extreme baseline |
| setup-greedy | Single-Objective Greedy | Nearest incremental step cost, A1 | Tie-breaker only | Single sequence | Setup-first extreme baseline |
| cost-unaware-nsga2 | Multi-Objective Baseline | Fixed standalone setup sum | Joint objective with fixed costs | Pareto front per seed | Cost-unaware evolutionary baseline |
| cost-aware-nsga2 | Proposed Method | Full sequence-dependent reuse, A1 | Joint objective with sequence-dependent costs | Pareto front per seed | Proposed cost-aware multi-objective optimizer |

**Table 9: NSGA-II Algorithmic Configuration**

| Parameter | Experimental Setting | Implementation Notes |
| --- | --- | --- |
| Chromosome representation | Complete permutation of $[0, \ldots, N-1]$ | Repaired and deduplicated |
| Objectives | Minimize $(\text{TotalTime}(L), -\text{APFDc}(L))$ | Sequence-dependent costs for cost-aware NSGA-II, fixed standalone costs for cost-unaware NSGA-II |
| Population size (`pop_size`) | 20 | Library default supports 50 for standalone scalability runs |
| Generations (`n_generations`) | 20 | Persistent seeded RNG across generations |
| Crossover operator and rate | Order Crossover (OX), 0.9 | PMX is also implemented in `src/cost_nsga2.py` |
| Mutation operator and rate | Inversion mutation, $1/N$ per individual | Swap mutation is also implemented in `src/cost_nsga2.py` |
| Heuristic seeding | unoptimized, setup-greedy, fault-greedy | Added to random permutations in the initial population |
| Random seeds | 10 fixed seeds, 42 to 51 | Shared across random, cost-unaware NSGA-II, and cost-aware NSGA-II |

## 3.5 Experimental Design and Procedure

Raw Westermo logs are filtered to nightly runs (`sessiontype='N'`) on the main release branch (`rel='M'`) within the final 365-day evaluation window. Across all 9 rigs, up to 5 evenly spaced sessions per rig are sampled chronologically. Each sampled session requires at least 50 outcome instances and at least one earlier completed actionable nightly outcome on the same rig and release. This yields 45 target sessions containing 8,558 raw instances, comprising 7,440 passing, 837 failing, 248 invalid, and 33 unmappable outcomes.

Next, invalid (`result=2`) and unmappable (`result=3`) outcomes are removed, and only the final valid $\{0,1\}$ run per (`tid`, `parameters`) ordered by (`ostarted`, `oid`) is retained. This produces 8,276 unique prioritized test-configuration instances. Five of the 45 sessions contain zero target failures. They are kept for makespan analysis but excluded from fault-detection inference, leaving 40 detection-eligible sessions. As a methodological disclosure, this final-valid-run filter uses target result codes retrospectively to define clean benchmark instances before prioritization begins.

All prioritization features come strictly from earlier completed actionable nightly outcomes on the same (`system`, `rel`), completed before the target session start. Fault risk and predicted runtime are estimated using a three-level fallback: exact (`system`, `rel`, `tid`, `parameters`) matches (99.5%), same-test (`system`, `rel`, `tid`) history (0.0%), and rig/release history (0.4%). Target outcomes and target durations never enter these predicted features. Component sets $A(T_i)$ are rebuilt from each instance's `path`, `system`, and `parameters`. Equal per-component setup cost $S(c)$ is calibrated along the recorded `ostarted` order using prior predicted runtimes so that total setup cost divided by total predicted execution time matches 0.2x low, 1.0x medium, or 5.0x high.

All six algorithms are executed across 10 fixed seeds, 42 to 51, on the 45 sessions under all 3 setup regimes, creating 135 session-regime suites and 24,142 raw candidate rows. Each run records both prior-estimate metrics and realized target metrics. Prior-estimate metrics are used strictly to guide optimization and select candidate sequences. Realized target metrics, computed from observed `oduration` and `result=1`, are used strictly for post-selection scoring. This separation prevents target leakage into prioritization decisions.

For objective-specific comparisons, one candidate per seed is selected by optimizing the corresponding prior-estimate metric, namely minimum predicted makespan for time efficiency or maximum predicted APFDc and recall for fault detection. For Pareto compromise analysis, each of the 1,350 `(session, regime, seed)` Pareto fronts is min-max normalized to $[0,1]$ on predicted makespan and predicted APFDc. The analysis compares objective endpoints against the geometric knee, defined by maximum perpendicular distance to the line joining the extremes with degenerate and no-clear-knee guards, and against the nearest-ideal point $(0,1)$ under Euclidean distance as a sensitivity check.

## 3.6 Evaluation Metrics and Statistical Validation

**Table 10 summarizes** the metrics used to measure testing efficiency, fault detection, and computational feasibility. Makespan sums the sequence-dependent setup costs and test runtimes across the full schedule. Normalized makespan divides this value by the unoptimized baseline makespan, so values below 1.0 show time savings. Sequence-aware APFDc measures how quickly faults are found relative to cumulative step costs on a 0 to 1 scale, where higher values are better.

To evaluate time-limited runs on complete permutations, the study computes Recall@25%, Recall@50%, and Recall@75% after prioritization. These metrics measure the fraction of session faults found before cumulative step cost exceeds 25%, 50%, or 75% of the unoptimized baseline makespan. A test counts only if its full step fits inside the budget, with no partial credit. Wall-clock runtime in seconds is also logged to check feasibility.

Statistical validation compares cost-aware NSGA-II against all five baselines per suite and metric at $\alpha=0.05$. Makespan covers all 135 Westermo suites, giving 675 comparisons. Five sessions have zero target failures, so APFDc and the three recall metrics are excluded there because detection is undefined. The remaining 40 detection-eligible sessions, or 120 suites, add 2,400 comparisons, yielding 3,075 pairwise tests in total.

Paired two-sided Wilcoxon signed-rank tests compare cost-aware NSGA-II with the seed-matched stochastic baselines, random and cost-unaware NSGA-II. Two-sided Mann-Whitney U tests compare it with the deterministic baselines, unoptimized, fault-greedy, and setup-greedy. Comparing 10 seeds against one fixed baseline limits power, so non-significance does not prove equivalence. Holm step-down correction adjusts across the five baselines per suite and metric. Vargha-Delaney $\hat{A}_{12}$ measures effect size, with values above 0.5 favoring cost-aware NSGA-II. Because the 45 sessions reuse 9 rigs across chronological history and 3 regimes, significance counts serve as descriptive summaries rather than independent trials.

**Table 10: Evaluation Metrics and Post-Hoc Budget Definitions**

| Metric | Optimization / Evaluation Role | Definition and Direction | Scope / Notes |
| --- | --- | --- | --- |
| Total Testing Time (Makespan) and Normalized Makespan | Objective 1, minimize, and efficiency metric | Total sequence-dependent setup plus runtime. Normalized makespan divides by unoptimized makespan. Values below 1.0 improve over recorded order. | Evaluated on all 45 Westermo sessions, 135 suites |
| Cost-Cognizant APFD (APFDc) | Objective 2, maximize $-\text{APFDc}$, and effectiveness metric | Fault detection weighted by cumulative sequence-dependent cost, from 0 to 1, higher is better | 40 detection-eligible sessions, 120 suites, excluding five zero-failure sessions |
| Recall@25%, Recall@50%, Recall@75% | Bounded-horizon early detection metrics | Fraction of failures detected before cumulative step cost exceeds 25%, 50%, or 75% of unoptimized baseline makespan | Complete-step fit rule, no partial credit |
| Algorithm Runtime (seconds) | Computational feasibility metric | Wall-clock execution time per prioritizer run | Logged in raw CSV |

## 3.7 Summary

This chapter presented the six-phase black-box research methodology used to model sequence-dependent hardware setup costs and evaluate cost-aware test case prioritization. Section 3.2 introduced the overall research framework and justified the choice of Westermo over excluded alternatives, permutation NSGA-II, prior-only Pareto candidate selection, and non-parametric statistical methods. Section 3.3 detailed the Westermo dataset, its setup-model augmentations, and the Python software and desktop hardware environment. Section 3.4 described the active-rig setup-cost model, scope boundaries, cost-aware NSGA-II configuration, and five comparison baselines. Section 3.5 outlined the chronological `N` and `M` evaluation procedure, prior-only setup calibration, and Pareto candidate selection rules, while Section 3.6 specified the evaluation metrics and statistical validation protocol. Building on this methodology, CHAPTER 4 presents the unified data pipeline, formal cost equations, analytical verification, and preliminary empirical findings.
