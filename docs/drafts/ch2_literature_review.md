# CHAPTER 2

# LITERATURE REVIEW


## 2.1 Introduction

Hardware-dependent and embedded systems ranging from industrial network devices and robotics controllers to automotive and medical hardware-in-the-loop (HiL) platforms require rigorous regression testing as software and firmware continue to evolve. As projects grow in scale and complexity, test suites continue to expand, and it becomes impractical and often impossible to execute all test cases due to various constraints such as limited time, manpower and even hardware resources. To address these challenges, algorithms such as Test Case Selection (TCS), Test Case Minimization (TCM), and Test Case Prioritization (TCP) are utilized to strategically execute tests to minimize total test execution time while maximizing fault detection and coverage (Dirim, Ozener, & Sozer, 2023). Unlike TCS and TCM, which permanently or temporarily omit test cases, TCP reorders the complete test suite so that fault-revealing or high-value tests execute earlier, preserving full test coverage while accelerating feedback (Elbaum, Malishevsky, & Rothermel, Test Case Prioritization: A Family of Empirical Studies, 2002). 

This chapter critically reviews the literature that frames and motivates cost-aware TCP for hardware-dependent systems along two intersecting threads. The first thread examines how black-box, history-based, and industrial continuous integration (CI) TCP approaches prioritize test suites without source-code coverage, and why physical hardware configuration and setup switching introduce sequence-dependent costs ignored by standard software-centric models. The second thread examines multi-objective evolutionary prioritization, specifically on Non-dominated Sorting Genetic Algorithm II (NSGA-II) together with cost-cognizant evaluation metrics and Pareto compromise selection. By synthesizing these threads, the chapter identifies concrete algorithmic and benchmark gaps that directly map to the research questions and objectives defined in Chapter 1.


## 2.2 Fundamentals of Test Case Prioritization (TCP)

Test Case Prioritization (TCP) is defined as the process of reordering test cases within a test suite to achieve specific objectives, such as maximizing the rate of fault detection, increasing code coverage, or improving overall testing efficiency, particularly for regression testing. The industrial challenge of managing large test suites under strict time, manpower, and hardware-resource constraints directly aligns with the core motivation for TCP, which is designed to handle large, costly, and time-consuming test suites effectively  (Pan, Bagherzadeh, Ghaleb, & Briand, 2021). By scheduling high-priority test cases early in the execution sequence, TCP streamlines testing activities and ensures timely examination of critical system elements  (Zhang, Fang, Sun, Yu, & Xu, 2022).

Common TCP techniques are categorized based on their underlying principles and typical applications below:

- Coverage-based prioritization: This approach prioritizes test cases based on their ability to cover specific code elements (e.g., statements, branches) or requirements, with the goal of maximizing the quantity of source code exercised early during testing (Pan, Bagherzadeh, Ghaleb, & Briand, 2021).

- Risk-based prioritization: This technique focuses on test cases that target high-risk areas or functionalities with a higher probability of containing defects or a more severe failure impact, evaluating both the probability and severity of defects (Stallbaum, Metzger, & Pohl, 2008).

- Requirements-based prioritization: This method aligns test case priorities with the business criticality or importance of the features and functionalities they validate, safeguarding core system operations (Islam, Marchetto, Susi, & Scanniello, 2012).

- History-based prioritization: This approach leverages historical test execution data, such as past fault detection rates, defect severity, or frequency of changes in associated code, to assign priorities, giving higher precedence to test cases that have previously uncovered defects (Jiang, Chan, & Tse, 2015).

- Cost-based prioritization: This technique explicitly incorporates economic factors associated with test execution, defect detection, or other project costs when assigning priorities, aiming to maximize value with available resources and economic constraints (Parashar, Kalia, & Bhatia, 2012).


### 2.2.1 White-Box vs. Black-Box TCP Constraints

Beyond prioritization principles, TCP techniques are broadly classified into two main categories based on their visibility into the system under test: White-box Test Case Prioritization (WTCP) and Black-box Test Case Prioritization (BTCP)  (Henard, Papadakis, Harman, Jia, & Traon, 2016).

White-box TCP (WTCP): WTCP relies on the internal structure and logic of the system under test. Prioritization is performed through dynamic or static analysis of the source code, encompassing coverage-based and mutation-based techniques  (Lu, et al., 2016).

Black-box TCP (BTCP): BTCP operates without access to source code information. Instead, prioritization is driven by external characteristics of the test cases, such as test diversity, historical fault detection rates, execution durations, or associations with specific system requirements  (Hemmati, Arcuri, & Briand, 2013).

WTCP has been the subject of extensive research, demonstrating notable results and effectiveness in improving the fault detection rate early in the testing cycle (Philip, Bhagwan, Kumar, Maddila, & Nagappan, 2019). However, a significant limitation of WTCP is the high cost associated with data collection and analysis, as it requires access to and deep understanding of the source code (Elbaum, Malishevsky, & Rothermel, Test Case Prioritization: A Family of Empirical Studies, 2002). This can make WTCP impractical or impossible in many real-world scenarios, especially when dealing with proprietary hardware or third-party components where source code is unavailable (Shah, Sinha, & Harrold, 2011). Moreover, in hardware-dependent system testing, code instrumentation can perturb real-time behavior and timing constraints. Consequently, this study adopts a strictly black-box TCP (BTCP) formulation driven solely by historical execution verdicts, test execution durations, and test-environment setup metadata.


### 2.2.2 Evaluation Metrics and Time-Budget Formulations

Evaluating the effectiveness of a prioritized test suite requires metrics that capture how quickly faults are detected across the execution sequence. The most widely adopted baseline metric is Average Percentage of Faults Detected (APFD) (Mahapatra & Tripathy, 2013), which measures the weighted average of the percentage of faults detected over the progression of the test suite. While APFD provides an intuitive, order-sensitive summary on a normalized scale from 0 to 1, it implicitly assumes that every test case takes the same amount of time and that all faults carry equal severity.

To address different test durations, cost-cognizant APFD (APFDc) was introduced by weighting fault detection against the cost of executing the tests (Elbaum, Malishevsky, & Rothermel, Incorporating Varying Test Costs and Fault Severities into Test Case Prioritization, 2001). Under APFDc, detecting a fault earlier in terms of cumulative execution cost produces a higher score than detecting the same fault after an expensive test. However, standard APFDc commonly treats each test cost as fixed and independent of the test order. In hardware-dependent systems, this assumption does not hold because the cost of running a test depends on the hardware setup transition from the preceding test, where reusing active hardware components reduces setup overhead whereas switching configurations adds sequence-dependent cost. Evaluating hardware-dependent TCP therefore requires sequence-dependent step costs, combining incremental setup time and per-test runtime, to be used as the cumulative cost when calculating APFDc.

Finally, while TCP formally produces a complete ordering of all test cases without discarding any test, practical regression windows may stop execution once a finite time or resource limit is exhausted. For example, a limit may be set at one quarter, one half, or three quarters of the time needed to run the original, unoptimized suite. This limitation is illustrated by the Westermo experience, where nightly test suites grew as more functions and test cases were implemented, and Westermo reported that the suites eventually did not finish until after 8 a.m., when the Westermo work day began. The teams sometimes stopped the suites manually, creating additional labour and sometimes leaving the test systems in undefined states (Strandberg, Afzal, Ostrand, Weyuker, & Sundmark, 2017). Test durations also varied widely, ranging from 12 seconds to 37 minutes in the reported first-quarter 2014 statistics. Time-budgeted evaluation can therefore report two complementary results. Fault recall within the budget, (Recall@Budget), measures the proportion of all faults that were detected before the limit was reached, while faults found within the budget, (Fault@Budget), reports the absolute number detected before the limit was reached. Together, total testing time, APFD, sequence-aware APFDc, Recall@Budget and Fault@Budget evaluate both full-suite efficiency and early fault detection under realistic operational deadlines.


## 2.3 State-of-the-Art in Test Case Prioritization

This section reviews existing research on Test Case Prioritization (TCP) in two parts. First, Section 2.3.1 gives a broad overview of 10 recent studies published between 2021 and 2025 to show the range of current methods. Next, Sections 2.3.2, 2.3.3, and 2.3.4 zoom into three focused themes that directly support this research. These themes are embedded and industrial continuous integration (CI) TCP, configuration-aware and cost-cognizant TCP, and multi-objective evolutionary TCP using NSGA-II with Pareto compromise selection. Finally, Section 2.3.5 summarizes the surveyed studies in Table 1 and Table 2.


### 2.3.1 Overview of Recent TCP Studies (2021 to 2025)

Researchers have proposed many ways to order regression test cases so that faults are found faster while keeping test effort reasonable. Common metrics across these studies include Average Percentage of Faults Detected (APFD) (Mahapatra & Tripathy, 2013) and Cost-cognizant APFD (APFDc) (Elbaum, Malishevsky, & Rothermel, Incorporating Varying Test Costs and Fault Severities into Test Case Prioritization, 2001). The 10 recent studies below show the main directions explored in recent years.

(Kumari, Jindal, & Sharma, 2025) introduced Grey Wolf Optimization Test Case Optimization (GWO_TCO) by combining Grey Wolf Optimization (GWO) algorithm with the Traveling Salesman Problem (TSP) concept to optimize test cases in software regression testing in an attempt to maximize fault coverage while minimizing test case execution time and size. Evaluated on 17 open-source programs and one Flex benchmark, the paper claims that GWO_TCO achieved 85-100% fault coverage with up to 80% test suite size reduction, outperforming traditional test case optimization methods such as Actual Testcase Prioritization (ATP), Random Form Testcase Prioritization (RFTP), and Highest Rate Testcase Prioritization (HRTP).

(Wang & Zhang, 2024) shares a novel approach named Cluster-based Adaptive test case Prioritization (CAP) which groups similar tests using clustering and updates the remaining test order during execution as new faults are detected. By using real-time fault feedback, their approach reduces the delay between finding a fault and reacting to it. The paper claims that CAP significantly outperforms traditional and cluster-based TCP methods in fault detection efficiency with lower execution-time overhead when experimented on one open-source and three industrial Java programs.

(Torbunova, Strandberg, & Porres, 2024)'s approach uses a TCP schema combining a static and a dynamic prioritization algorithm that reorders pending tests during execution. Although this approach shares similarity with the approach by (Wang & Zhang, 2024) in terms of rearranging test case order during execution, but where it differs is that (Torbunova, Strandberg, & Porres, 2024)'s approach relies on a different heuristic, which uses pairwise conditional probability based on whether tests failed or passed together in past runs. Using a history window of 15 cycles across three industrial datasets (Westermo, ABB Paint Control, and ABB IOF/ROL), they measured APFD and found that dynamic reordering improved weaker static orderings when tests had failure correlations. It only reduced performance when the static schedule was already near optimal.

(Ozer & Buzluca, 2024) proposes a TCP method that calculates and assigns prioritization scores to each test cases based on various static and historical features collected from the associated embedded systems software, static features could be obtained without running the test cases, and historical features are obtained by running the test cases. Tested on an embedded systems dataset using APFD, APFDc, and execution time cost, the paper claims that the proposed method is able to find a greater number of problems within a shorter duration compared to when no prioritization of test cases.

(Rajasingh, Kumar, & Srinivasan, 2023) developed a multi-phase process that first identifies various significant factors of each test case in the test suite and reduces it using Log Scaling-centered Generalized Discriminant Analysis (LS-GDA), then performs test case selection on the test suite using Fishers Yates Shuffled Shepherd Optimization Algorithm (FY-SSOA), before finally performing test case prioritization using Elliptical Distributions-centric Emperor Penguins Colony Algorithm (ED-EPCA). The process discussed in this paper leverages source code information for test case optimization to provide a robust model that attained 99.23% APFD when tested on their manually generated Java programs.

(Khatiri, Birchler, Derakhshanfar, Panichella, & Panichella, 2023) showcases a Genetic Algorithms (GA) based approach to prioritize test cases for self-driving cars (SDC) in virtual environments, called SDC-Prioritizer. The algorithm introduced in the paper comes with two variants, Single-Objective SDC Prioritizer (SO-SDC-Prioritizer), and Multi-Objective SDC Prioritizer (MO-SDC-Prioritizer), both of which uses static road features, test diversity and execution time. Compared against random search and greedy baselines on virtual driving suites, the paper shows that MO-SDC-Prioritizer significantly enhances fault detection in safety-critical scenarios with negligible execution overhead.

(Dirim, Ozener, & Sozer, 2023) introduces an Integer Linear Programming (ILP) model and a heuristic (H2S) to optimize the allocation and execution order of test cases on multiple test stations. The primary goal is to minimize the overall test execution time for certification tests of Smart TV applications while maintaining strong fault detection. The paper found that the proposed technique was able to reduce testing time and improved APFD compared to existing methods.

(Naheed, Nadeem, & Zaman, 2022) introduces a TCP technique that prioritizes based on two types of requirements, customer priority (CP) which reflects business importance, and developer priority (DP) which reflects technical importance. CP and DP value is assigned by customer and developer respectively to each test case, where the author then takes the sum of both values to imply the weight of the test case. By adding both values together to form a test weight, their method covered requirements earlier in two case studies (Process Flow Manager and ATM) compared to prioritization without requirement weights.

(Vescan, Cretu, Serban, & Diosan, 2021) investigates the use of evolutionary algorithms, Greedy and Genetic Algorithms (GA) in TCP. A key contribution of their approach is the incorporation of dependencies between functional requirements into the prioritization process, alongside the goal of minimizing test cases to maximize fault detection. Tested on three synthetic suites and one SIR software suite, the paper found that GA achieved relatively lower costs compared to Greedy algorithm.

(Samad, Mahdin, Kazmi, Ibrahim, & Baharum, 2021) proposes an enhanced Multiobjective Particle Swarm Optimization (MOPSO) approach for TCP. It aims to optimize three conflicting objectives, minimizing execution time, maximizing fault detection ability, and maximizing code coverage. Evaluated on three open-source Java applications, the study claims that MOPSO outperforms other TCP approaches such as random ordering, reverse ordering and no ordering in terms of code coverage, test time cost and fault detection.

Together, these 10 studies show that TCP research spans software, virtual simulation, and embedded domains. However, most of these studies focus on pure software or rely on static execution times. The next three subsections look more closely at the studies most relevant to hardware-dependent systems, setup costs, and multi-objective optimization.


### 2.3.2 Embedded, Hardware-in-the-Loop, and Industrial CI TCP

In industrial continuous integration (CI), test suites must run quickly and often without access to source code. (Elbaum, Rothermel, & Penix, Techniques for Improving Regression Testing in Continuous Integration Development Environments, 2014) demonstrated this at Google by using lightweight historical failure rates and recent run signals for pre-submit selection and post-submit prioritization. (Spieker, Gotlieb, Marijan, & Mossige, 2017) extended industrial CI TCP with RETECS, an online reinforcement learning method that learns from execution duration, historical failure verdicts, and time since the last run. They also released the ABB Robotics Paint Control and IOF/ROL industrial datasets, which are widely used benchmarks. A systematic mapping by (Prado Lima & Vergilio, 2020) confirmed that duration and failure history are the most common black-box features in CI TCP under tight feedback budgets. (Chen, et al., 2023) further showed that execution logs can guide black-box TCP when source code is unavailable. Even so, these CI studies focus on per-test duration and verdict history rather than physical hardware setup changes between consecutive tests.

In embedded and hardware-dependent systems, nightly system-level tests often run on shared physical test rigs. (Strandberg, Afzal, Ostrand, Weyuker, & Sundmark, 2017) described SuiteBuilder, an industrial tool deployed at Westermo in 2014 for networked embedded devices. Before SuiteBuilder, the first third of a test suite detected only about 27% of failures across 6,758 suites over 23 months. After deployment, the first third detected more than 65% of failures across 8,930 suites over the next 23 months. Later, (Strandberg, The Westermo test results data set, 2022) published the open-access Westermo Test Results Dataset, which contains over one million test verdicts from more than 500 consecutive days of nightly runs on physical test rigs. This dataset logs execution outcomes (pass, fail, invalid, and unavailable-resource verdicts), anonymized paths, and parameters. However, it records only total test duration (oduration) and does not separate hardware setup time from actual test execution time.

Other researchers have also studied the Westermo and ABB datasets, as well as related embedded systems. (Felding, 2022) formulated a mathematical optimization model for Westermo regression testing across multiple test systems, software branches, and sessions. The exact mathematical model could not handle the size of the real Westermo problem because it took too long to solve. A simulated annealing approach using the same objective function worked much better and ran fast enough for practical use. (Felding, 2022) also noted that prioritizing tests linked to recent code changes worked well, and that no single simple rule performed best on every factor when time was tight. As summarized in Section 2.3.1, (Torbunova, Strandberg, & Porres, 2024) evaluated dynamic correlation-based TCP directly on Westermo, ABB Paint Control, and ABB IOF/ROL, setting a clear precedent for using these three industrial benchmarks together. However, they used APFD without modeling setup-switching costs. Similarly, (Ozer & Buzluca, 2024) treated test cost as static duration on embedded data. (Dirim, Ozener, & Sozer, 2023) handled multi-station hardware allocation for Smart TV certification, yet they focused on assigning tests to stations rather than sharing hardware setup components between consecutive tests on the same rig. In contrast, (Khatiri, Birchler, Derakhshanfar, Panichella, & Panichella, 2023) worked in virtual driving simulation with no physical rig switching, and earlier embedded work by (Caliebe, Herpel, & German, 2012) focused on component dependency links rather than transition setup time.

Overall, recent industrial and embedded TCP studies either evaluate on public CI logs (Westermo, Paint Control, and IOF/ROL) without modeling setup transitions between tests, or study hardware station schedules without an open, component-level setup cost model.


### 2.3.3 Configuration-Aware and Cost-Cognizant TCP

Early cost-cognizant TCP methods added test duration into prioritization formulas to reward faster fault detection. (Elbaum, Malishevsky, & Rothermel, Incorporating Varying Test Costs and Fault Severities into Test Case Prioritization, 2001) introduced APFDc to account for different test costs and fault severities, and (Parashar, Kalia, & Bhatia, 2012) explored pairwise time-aware ordering. However, these approaches generally assume that each test has a fixed cost that does not change when the test order changes.

Configuration-aware testing challenged that fixed-cost assumption. (Qu, Cohen, & Rothermel, 2008) showed that for configurable systems, test prioritization should consider the system configuration instead of treating every test run the same way. Building on this idea, (Srikanth, Cohen, & Qu, 2009) explained that switching or rebuilding configurations between tests creates extra setup cost. As a result, a greedy order that only chases likely faults can waste a lot of time changing setups back and forth.

This idea is even more important for hardware-dependent systems. In software configuration testing, setup may mean changing a compiler flag or software setting. On a physical hardware test rig, tests often share subsets of physical hardware and firmware components, written as $A(T_i)$. When one test finishes and the next test starts, reusing active components saves time, while adding missing components from $A(T_i) \setminus A(T_{i-1})$ adds sequence-dependent setup cost. By contrast, many recent software-focused studies summarized in Section 2.3.1, including (Wang & Zhang, 2024), (Naheed, Nadeem, & Zaman, 2022), and (Rajasingh, Kumar, & Srinivasan, 2023) assume pure software environments where switching hardware setups between tests costs nothing.


### 2.3.4 Multi-Objective Evolutionary TCP (NSGA-II) and Pareto Compromise Selection

Ordering tests to minimize sequence-dependent total testing time is a hard combinatorial problem related to scheduling and the Traveling Salesman Problem (Garey & Johnson, 1979). As noted in (Felding, 2022), exact mathematical models become too slow to solve as real industrial test suites grow larger. At the same time, minimizing total setup and execution time often conflicts with finding faults as early as possible. A simple greedy rule that always picks the cheapest next setup can delay likely failing tests. A greedy rule that always picks the highest fault risk can trigger heavy setup switching. This conflict motivates multi-objective optimization.

Several TCP studies have applied NSGA-II and related metaheuristics. (Epitropakis, Yoo, Harman, & Burke, 2015) showed that Pareto-based multi-objective algorithms, including NSGA-II, outperformed greedy methods when balancing coverage, fault history, and execution time. (Marchetto, Islam, Asghar, Susi, & Scanniello, 2016) used NSGA-II to balance fault criticality against execution cost. (Wang, Ali, Yue, Bakkeli, & Liaaen, 2016) applied resource-aware multi-objective search to industrial video-conferencing test suites, showing the practical value of modeling test resources. A systematic review by (Bajaj & Sangwan, 2019) confirmed that genetic algorithms and NSGA-II are among the most widely used metaheuristics in TCP, while also noting that results depend on representation, operators, and parameter settings. Compared with the other metaheuristics in Section 2.3.1, (Samad, Mahdin, Kazmi, Ibrahim, & Baharum, 2021) used white-box MOPSO, (Vescan, Cretu, Serban, & Diosan, 2021) used GA for requirement dependencies, and (Kumari, Jindal, & Sharma, 2025) used GWO with TSP distance on software benchmarks rather than hardware setup-sharing regimes.

Finally, a multi-objective algorithm does not output a single test order. Instead, it outputs a Pareto front containing many valid trade-offs between total testing time and early fault detection. (Branke, Deb, Dierolf, & Osswald, 2004) explained that "knee" points on a Pareto front are attractive compromise solutions because moving away from the knee gives only a small gain in one goal while causing a large loss in the other. In real black-box regression testing, future test verdicts and actual durations are unknown before running the suite. Therefore, a practical system must choose a candidate sequence using only prior-history estimates, such as objective endpoints, a normalized geometric knee, or a nearest-to-ideal point, and then score that chosen order on the real test run.


### 2.3.5 Summary of Surveyed Literature

Table 1 summarizes the algorithms, prioritization factors, datasets, and evaluation metrics of the surveyed studies, including both the 10 recent studies from Section 2.3.1 and the focused foundational and industrial papers from Sections 2.3.2 to 2.3.4. Table 2 classifies each study by visibility (white-box or black-box) and system domain (software or embedded/industrial).

**Table 1: Recent and Foundational Literature Related to Test Case Prioritization**

| Author | Algorithm / Methodology | Prioritization Factor | Dataset | Evaluation Metric |
| --- | --- | --- | --- | --- |
| (Kumari, Jindal, & Sharma, 2025) | Grey Wolf Optimization Test Case Optimization (GWO_TCO) with TSP | 1. Fault coverage2. Test execution time3. Test suite size | 1. 17 open-source programs2. 1 benchmark Flex dataset | 1. APFD2. Fault coverage3. Execution time efficiency4. Percentage efficiency |
| (Torbunova, Strandberg, & Porres, 2024) | Combined static and dynamic TCP using pairwise conditional failure probabilities | 1. Historical test execution results2. Pairwise test failure/pass correlations | 1. Westermo2. ABB Paint Control3. ABB IOF/ROL | 1. APFD |
| (Ozer & Buzluca, 2024) | Feature-score TCP from static and historical attributes | 1. Static test-case features2. Historical execution features | 1. 1 embedded systems dataset | 1. APFD2. APFDc3. Execution time cost |
| (Wang & Zhang, 2024) | Cluster-based Adaptive Test Case Prioritization (CAP) | 1. Test case requirement coverage similarity2. Fault-detected during execution | 1. 1 open-source Java program2. 3 industrial-grade Java programs | 1. APFD2. APFDC3. Execution time cost |
| (Dirim, Ozener, & Sozer, 2023) | Integer Linear Programming (ILP) + H2S heuristic for multi-station allocation | 1. Test execution time2. Fault coverage | 1. Certification suites of 3 Smart TV applications | 1. Total test execution time2. APFD3. APFDc |
| (Khatiri, Birchler, Derakhshanfar, Panichella, & Panichella, 2023) | SDC-Prioritizer, a Genetic Algorithms (GA) based prioritization approach that supports either single or multiple objectives. | 1. Static features of roads2. Test diversity3. Test execution time | 1. 3 virtual SDC test suites: BeamNG.AI.AF1, BeamNG.AI.AF1.5, Driver.AI | 1. APFD2. AFPDc3. Total test prioritization and execution time cost |
| (Rajasingh, Kumar, & Srinivasan, 2023) | Multi-phase LS-GDA + FY-SSOA selection + ED-EPCA prioritization | 1. Various source code related factors2. Test execution time3. Fault proneness & requirements | 1. Manually generated Java programs | 1. APFD2. Execution time cost3. Memory usage4. Fitness value |
| (Felding, 2022) | Mathematical optimization model and Simulated Annealing (SA) | 1. Historical fail rate2. Time since last execution3. Coverage and recent code changes | 1. Westermo industrial regression test data | 1. Performance profiles across fail rate, recency, and coverage |
| (Naheed, Nadeem, & Zaman, 2022) | Prioritized Requirements TCP using "Additional" coverage strategy. | 1. Customer Priority2. Developer Priority3. Number of requirements covered by each test case | 1. 2 case study programs, "Process Flow Manager", "Automatic Teller Machine" | 1. Number of requirements covered early2. Total weight of test cases covered early |
| (Samad, Mahdin, Kazmi, Ibrahim, & Baharum, 2021) | Multiobjective Particle Swarm Optimization (MOPSO) | 1. Test execution time2. Fault coverage3. Code coverage | 1. 3 open-source Java applications | 1. Total execution time2. APFD3. Code coverage |
| (Vescan, Cretu, Serban, & Diosan, 2021) | Greedy and Genetic Algorithm based TCP | 1. Dependencies between functional requirements | 1. 3 synthetic test suites2. 1 real test suite from Software-artifact Infrastructure Repository (SIR) | 1. Relative cost2. Number of tests |
| (Bajaj & Sangwan, 2019) | Systematic Literature Review of GA-based TCP | 1. Genetic operators, fitness functions, representations | 1. SLR (multi-study survey) | 1. Survey of APFD, APFDc, time |
| (Spieker, Gotlieb, Marijan, & Mossige, 2017) | RETECS (Reinforcement Learning for CI TCP/TCS) | 1. Execution duration2. Historical failure verdicts3. Time since last execution | 1. ABB Paint control2. ABB IOF/ROL3. GSDTSR | 1. NAPFD |
| (Strandberg, Afzal, Ostrand, Weyuker, & Sundmark, 2017) | SuiteBuilder modular industrial prioritizer | 1. Historical failures2. Time since last execution3. Change indicators | 1. Westermo embedded WeOS nightly test suites | 1. Faults detected within time window |
| (Marchetto, Islam, Asghar, Susi, & Scanniello, 2016) | Multi-objective NSGA-II TCP | 1. Technical & business fault criticality2. Execution cost | 1. Open-source software systems | 1. APFDc2. Cumulative cost & coverage |
| (Wang, Ali, Yue, Bakkeli, & Liaaen, 2016) | Resource-aware multi-objective search TCP | 1. Fault detection2. Execution time & test resource constraint | 1. Industrial Cisco video-conferencing suites | 1. Cost-effectiveness2. Resource utilization |
| (Epitropakis, Yoo, Harman, & Burke, 2015) | Pareto-efficient multi-objective TCP (NSGA-II, TAEA) | 1. Coverage & delta coverage2. Fault history3. Execution time | 1. Open-source C/Java benchmarks (SIR) | 1. APFD2. APFDc3. Hypervolume |
| (Elbaum, Rothermel, & Penix, Techniques for Improving Regression Testing in Continuous Integration Development Environments, 2014) | Pre-submit RTS & post-submit CI TCP | 1. Historical failure rate2. Execution window recency | 1. Google continuous integration dataset | 1. Fault detection delay & suite cost |
| (Srikanth, Cohen, & Qu, 2009) | Cost-based prioritization for configurable systems | 1. Configuration switching/setup cost2. Fault severity | 1. Configurable software systems | 1. APFDc |


**Table 2: Classification of Surveyed Literature by Visibility and System Domain**

| Author | White / Black Box Based | Software / Embedded Based |
| --- | --- | --- |
| (Kumari, Jindal, & Sharma, 2025) | Black-Box | Software |
| (Torbunova, Strandberg, & Porres, 2024) | Black-Box | Embedded/Industrial |
| (Ozer & Buzluca, 2024) | Black-Box | Embedded |
| (Wang & Zhang, 2024) | Black-Box | Software |
| (Dirim, Ozener, & Sozer, 2023) | Black-Box | Embedded |
| (Khatiri, Birchler, Derakhshanfar, Panichella, & Panichella, 2023) | Black-Box | Embedded (Virtual CPS/SDC) |
| (Rajasingh, Kumar, & Srinivasan, 2023) | White-Box | Software |
| (Felding, 2022) | Hybrid (Black-Box + code changes/coverage) | Embedded/Industrial (Westermo) |
| (Naheed, Nadeem, & Zaman, 2022) | Black-Box | Software |
| (Samad, Mahdin, Kazmi, Ibrahim, & Baharum, 2021) | White-Box | Software |
| (Vescan, Cretu, Serban, & Diosan, 2021) | White-Box | Software |
| (Spieker, Gotlieb, Marijan, & Mossige, 2017) | Black-Box | Embedded/Industrial  (ABB) |
| (Strandberg, Afzal, Ostrand, Weyuker, & Sundmark, 2017) | Black-Box | Embedded/Industrial (Westermo) |
| (Marchetto, Islam, Asghar, Susi, & Scanniello, 2016) | White-Box | Software |
| (Wang, Ali, Yue, Bakkeli, & Liaaen, 2016) | Black-Box | Embedded/Industrial |
| (Epitropakis, Yoo, Harman, & Burke, 2015) | White-Box | Software |
| (Elbaum, Rothermel, & Penix, Techniques for Improving Regression Testing in Continuous Integration Development Environments, 2014) | Black-Box | Software (CI) |
| (Srikanth, Cohen, & Qu, 2009) | Black-Box | Configurable Software |


## 2.4 Comparative Analysis of Cost Models, Baselines, and Benchmarks

While Section 2.3 grouped existing work by research theme, a direct side-by-side comparison helps show what each method and dataset can and cannot support. Table 3 compares common prioritization families and representative studies across six technical properties. These properties cover black-box inputs, sequence-dependent setup sharing , historical fault awareness, multi-objective Pareto search, prior-only evaluation without target leakage, and Pareto compromise or knee analysis. 

As shown in Table 3, existing approaches usually address only one or two parts of the problem at a time. Random ordering uses no fault or setup information. Fault-potential greedy focuses on past failures, but it ignores hardware setup switches between tests. Setup-greedy reduces setup switching by picking the nearest configuration, yet it only treats fault history as a secondary tie-breaker. Industrial CI approaches such as (Spieker, Gotlieb, Marijan, & Mossige, 2017) and (Torbunova, Strandberg, & Porres, 2024) are black-box and history-aware, but they do not model hardware component reuse between consecutive tests. Similarly, cost-unaware NSGA-II performs multi-objective Pareto search (Bajaj & Sangwan, 2019), but it assumes each test has a fixed cost. Even configuration-cost TCP (Srikanth, Cohen, & Qu, 2009) and multi-station ILP scheduling (Dirim, Ozener, & Sozer, 2023) only offer partial support for sequential component sharing on a single rig. Overall, none of the surveyed approaches combines all six properties within a single black-box framework.

Comparing available datasets is just as important as comparing algorithms. Table 4 reviews public TCP benchmarks by system domain, available native fields, setup-time availability, and suitability for black-box hardware-setup TCP. Pure software benchmarks such as Google GSDTSR (Elbaum, Rothermel, & Penix, Techniques for Improving Regression Testing in Continuous Integration Development Environments, 2014) and SIR / Defects4J (Epitropakis, Yoo, Harman, & Burke, 2015) come from software-only environments without physical hardware test rigs. Virtual simulation suites such as SDC-Scissor (Khatiri, Birchler, Derakhshanfar, Panichella, & Panichella, 2023) also do not involve swapping physical rig components.

By contrast, Westermo, introduced by (Strandberg, The Westermo test results data set, 2022) and evaluated by (Torbunova, Strandberg, & Porres, 2024), comes from real industrial networked embedded systems and logs test duration, verdicts, rig names, test paths, and parameters. ABB Paint Control and IOF/ROL (Spieker, Gotlieb, Marijan, & Mossige, 2017) come from industrial robotics automation and support comparison with earlier CI TCP studies. However, none of these public benchmarks provides native component-level setup or switching times. This gap in benchmark data shows why studies of hardware setup costs must clearly document how setup overhead is modeled and tested, as described later in CHAPTER 3.


**Table 3: Criterion and Capability Coverage Across Prioritization Approaches**

| Approach / Representative Study | Black-Box Inputs | Sequence-Dependent Setup Sharing | Historical Fault Awareness | Multi-Objective Pareto Search | Prior-Only / Non-Leaking Evaluation | Pareto Compromise / Knee Analysis |
| --- | --- | --- | --- | --- | --- | --- |
| Random Ordering | Yes | No | No | No | N/A | No |
| Fault-Potential Greedy (e.g. History-based) | Yes | No | Yes | No | Yes | No |
| Setup-Greedy (Nearest Configuration) | Yes | Yes | Partial(tie-break) | No | Yes | No |
| Cost-Unaware NSGA-II (Static Cost, e.g. (Bajaj & Sangwan, 2019)) | Yes | No | Yes | Yes | Yes | No |
| Industrial CI TCP (Spieker, Gotlieb, Marijan, & Mossige, 2017), (Torbunova, Strandberg, & Porres, 2024) | Yes | No | Yes | No | Yes | No |
| Multi-Station Embedded ILP  (Dirim, Ozener, & Sozer, 2023) | Yes | Partial (station allocation) | Yes | No (scalar/ILP) | Yes | No |
| Configuration-Cost TCP (Srikanth, Cohen, & Qu, 2009) | Yes | Partial (config switch) | Yes | No | No | No |


**Table 4: Comparison of Public Benchmarks Used in TCP Research**

| Benchmark / Source | Domain | Native Inputs Available | Native Setup-Component / Switch Times | Suitability for Black-Box Hardware-Setup TCP |
| --- | --- | --- | --- | --- |
| Westermo (Strandberg, The Westermo test results data set, 2022), (Torbunova, Strandberg, & Porres, 2024) | Industrial networked embedded systems | Execution duration (oduration), pass / fail / invalid / unmappable verdicts, system, path, parameters | No (requires transparent metadata derivation) | High: Real rig, path, and parameter metadata supports black-box setup-component modelling |
| ABB Paint Control & IOF/ROL (Spieker, Gotlieb, Marijan, & Mossige, 2017) | Industrial robotics automation | Per-cycle durations, pass / fail verdicts, numeric test Name | No (requires proxy clustering) | Moderate: Industrial robotics logs enable comparison with RETECS and CI studies |
| Google GSDTSR (Elbaum, Rothermel, & Penix, Techniques for Improving Regression Testing in Continuous Integration Development Environments, 2014) | Cloud / web software CI | Execution duration, verdicts | No | Low: Pure software CI, lacks physical hardware rig setup |
| SDC-Scissor (Khatiri, Birchler, Derakhshanfar, Panichella, & Panichella, 2023) | Virtual self-driving simulation | Road geometry features, simulation verdicts | No | Low: Virtual simulation only, no physical rig component swapping |
| SIR / Defects4J (Epitropakis, Yoo, Harman, & Burke, 2015) | General Java/C software | Source code, coverage, mutants | No | Low: Pure software and typically white-box |


## 2.5 Limitations of Existing Approaches

Based on the literature reviewed in Sections 2.3 to 2.4, there exist three main limitations evident in existing TCP research for hardware-dependent systems.


### 2.5.1 Order-Independent and Static Cost Assumptions

Most cost-cognizant TCP methods and metrics treat each test case as having a fixed execution cost that does not depend on test order. For example, standard APFDc (Elbaum, Malishevsky, & Rothermel, Incorporating Varying Test Costs and Fault Severities into Test Case Prioritization, 2001) and embedded or industrial CI studies such as (Ozer & Buzluca, 2024), (Spieker, Gotlieb, Marijan, & Mossige, 2017), and (Torbunova, Strandberg, & Porres, 2024) rely on static per-test durations. In real hardware testing, the time needed to run a test also depends on the active hardware setup left behind by the previous test . Even multi-station scheduling work such as (Dirim, Ozener, & Sozer, 2023) focuses on assigning tests across different stations rather than modeling sequential component sharing on the same rig. As a result, static-cost models can underestimate real testing time when consecutive tests force repeated hardware changes.


### 2.5.2 Lack of Native Setup-Cost Benchmarks and Sensitivity Controls

Public industrial benchmarks provide realistic execution logs, but they do not separate physical setup and teardown time from test execution time. Both the Westermo dataset (Strandberg, The Westermo test results data set, 2022) and the ABB Paint Control and IOF/ROL datasets (Spieker, Gotlieb, Marijan, & Mossige, 2017) record total run durations and verdicts without isolating component-level switching costs. In addition, many studies evaluate algorithms on pooled test lists or under a single cost setting. They rarely examine how prioritization performance shifts when hardware setup overhead varies from low to high relative to test execution time, or when decisions must rely strictly on prior chronological history.


### 2.5.3 Single-Objective Bias and Unselected Multi-Objective Fronts

Single-objective heuristics tend to favor one goal at the expense of the other. A fault-greedy rule may find likely failures early while triggering expensive setup switches, whereas a setup-greedy rule may reduce switching time while delaying important fault-revealing tests. Multi-objective evolutionary TCP studies, including (Epitropakis, Yoo, Harman, & Burke, 2015), (Wang, Ali, Yue, Bakkeli, & Liaaen, 2016), and the survey by (Bajaj & Sangwan, 2019), address this conflict by generating Pareto fronts of trade-off solutions. However, they typically report aggregate fronts without testing how a single candidate should be picked before execution. In practice, future test verdicts and actual durations are unknown beforehand, so evaluating prior-only candidate selection such as knee or compromise points (Branke, Deb, Dierolf, & Osswald, 2004) on unseen sessions remains underexplored.


## 2.6 Research Gaps and Mapping to Research Objectives

Based on the limitations identified in Section 2.5, three specific research gaps are established for black-box test case prioritization (TCP) in hardware-dependent systems. Each gap maps directly to one research question (RQ1 to RQ3) and one research objective (RO1 to RO3) defined in CHAPTER 1.


### 2.6.1 Gap 1: Sequence-Dependent Setup Cost Modelling

Existing black-box TCP models treat each test case as having a static, order-independent execution cost. They do not formally capture how consecutive tests share active hardware components or trigger exclusive active-rig reconfiguration  without relying on source-code coverage or proprietary documentation. This modeling gap directly motivates RQ1 (how hardware setup time and configuration complexity can be modeled as sequence-dependent cost factors in black-box TCP) and RO1 (to analyze existing TCP limitations regarding setup and switching costs and formulate a sequence-dependent hardware setup cost model for black-box testing).


### 2.6.2 Gap 2: Multi-Objective Adaptation and Prior-Only Compromise Selection

Multi-objective evolutionary TCP using NSGA-II has not been systematically adapted to jointly minimize sequence-dependent total makespan and maximize cost-cognizant fault detection (APFDc). In addition, existing multi-objective TCP studies rarely evaluate strict prior-only candidate and knee selection where target test verdicts and actual durations are withheld before execution. This algorithmic gap motivates RQ2 (how multi-objective TCP algorithms, specifically NSGA-II, can be adapted to leverage this cost model to minimize total testing time while maximizing fault detection) and RO2 (to adapt NSGA-II using the formulated cost model to jointly minimize total makespan and maximize APFDc).


### 2.6.3 Gap 3: Chronological Setup-Regime Sensitivity Evidence on Industrial Sessions

Because public industrial benchmarks omit native component setup times, there is a lack of leakage-free chronological evidence quantifying when cost-aware multi-objective TCP outperforms recorded, random, greedy, and cost-unaware baselines across varying setup-to-execution cost regimes. Existing industrial evaluations such as Westermo studies rely on static test durations or pooled test lists without evaluating how sequence-dependent setup overhead shifts trade-off performance from low to high setup-cost scenarios under strict prior-history calibration. This empirical gap motivates RQ3 (how effective the proposed cost-aware TCP approach is in balancing makespan, cost-cognizant fault detection (APFDc), and budget-constrained recall compared to recorded, random, greedy, and cost-unaware baselines on industrial embedded test sessions) and RO3 (to empirically evaluate the proposed cost-aware NSGA-II using the public Westermo test results dataset across varying setup-to-execution cost regimes against recorded, random, fault-greedy, setup-greedy, and cost-unaware NSGA-II baselines).


### 2.6.4 Summary of Research Gaps

Table 5 summarizes the three research gaps and their direct mapping to the research questions and objectives of this study.

**Table 5: Research Gaps Mapped to Research Questions and Objectives**

| Gap | Statement | Mapped RQ & RO |
| --- | --- | --- |
| G1 | Existing black-box TCP models treat test cost as static and order-independent rather than modeling sequence-dependent hardware setup transitions. | RQ1, RO1 |
| G2 | Multi-objective NSGA-II has not been adapted to optimize sequence-dependent makespan and APFDc jointly with strict prior-only Pareto candidate and compromise selection. | RQ2, RO2 |
| G3 | Public embedded benchmarks lack native setup-time fields, leaving the sensitivity of cost-aware TCP across low, medium, and high setup-to-execution regimes on chronological industrial sessions empirically unestablished. | RQ3, RO3 |


## 2.7 Chapter Summary

This chapter reviewed the literature on test case prioritization for hardware-dependent and embedded systems. Section 2.2 established the fundamentals of TCP, explained why black-box TCP is required when source code is unavailable or instrumentation perturbs timing, and reviewed evaluation metrics including APFD, APFDc, and time-budget recall. Section 2.3 synthesized recent studies across embedded and industrial continuous integration, configuration-aware and cost-cognizant prioritization, and multi-objective evolutionary search using NSGA-II and Pareto compromise selection. Section 2.4 compared existing prioritization families and public benchmarks side by side, showing that current datasets such as Westermo and ABB Paint Control and IOF/ROL provide valuable industrial logs but omit native component-level setup times. Section 2.5 examined three key limitations in current work, namely static cost assumptions, missing setup-cost sensitivity controls, and unselected Pareto fronts. Finally, Section 2.6 formulated three research gaps (G1 to G3) mapped directly to RQ1 to RQ3 and RO1 to RO3. Building on these gaps, CHAPTER 3 presents the research methodology, including the sequence-dependent setup cost model, the cost-aware NSGA-II design, and the benchmark evaluation protocol.
