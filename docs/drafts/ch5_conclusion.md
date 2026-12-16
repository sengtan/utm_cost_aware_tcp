# CHAPTER 5

# CONCLUSION AND RECOMMENDATIONS

> **Placeholder Note:** Short interim Chapter 5 draft retaining the original report phrasing and 4-paragraph layout while updating content to match Chapters 1 to 4.2 (`DEC-01` to `DEC-13`).

## 5.1 Research Outcomes

This report has established the critical need for an advanced test case prioritization approach within the domain of hardware-dependent system testing. The unique challenges of this field, characterized by the critical nature of these systems and the significant, sequence-dependent time consumed by test environment setup and configuration, highlight a clear limitation in existing black-box test case prioritization methodologies.

This research bridges this gap by developing a cost-aware TCP approach using NSGA-II. The implemented approach explicitly models test environment setup time as a sequence-dependent cost alongside historical fault detection potential, balancing overall testing time against cost-cognizant fault detection (APFDc). Analytical proofs and preliminary experiments across 45 Westermo nightly test sessions showed consistent makespan gains over random and cost-unaware NSGA-II baselines, regime-dependent trade-offs against fault-greedy sorting, and mixed makespan results against recorded and setup-greedy orders that motivate further search tuning next semester. This work offers a practical framework for industries facing similar challenges with complex, configurable, hardware-dependent systems, where continued optimization and validation could lead to faster testing cycles, reduced operational costs, and enhanced system quality.

## 5.2 Contributions to Knowledge

This research contributes to the field of hardware-dependent systems testing by formulating a black-box cost model that incorporates sequence-dependent test environment setup time and configuration complexity under active-rig isolation, a dimension largely underexplored in existing TCP literature. Moreover, this research develops an adapted NSGA-II prioritization approach with heuristic seeding and prior-only Pareto compromise selection that leverages the proposed cost model to balance makespan and early fault detection for hardware-dependent systems testing. This research also establishes a reproducible, leakage-free empirical evaluation pipeline using chronological nightly sessions from the public Westermo industrial dataset across calibrated setup-cost regimes. Together, these contributions clarify the practical trade-offs between reconfiguration time and early fault detection across varying setup-cost regimes where native setup timestamps are unavailable.

## 5.3 Future Works

In the upcoming semester, immediate work will scale and tune NSGA-II search parameters on larger Westermo sessions, validate a single predeclared Pareto selection policy on held-out sessions, and complete the full empirical and validity analysis. Beyond this dissertation, future work could explore other avenues to extend and enhance the proposed research, including validation on hardware-in-the-loop logs with directly measured setup times, explicit test-to-test blocking dependencies, requirements coverage, and richer black-box fault-potential estimation to further improve prioritization effectiveness.
