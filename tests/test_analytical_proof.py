"""
tests/test_analytical_proof.py
Comprehensive pytest verification of Section 4.3 analytical proof (ISS-01).

Covers:
  - Eq. (4.1)–(4.3) cost model on all 3 approaches (step costs, makespans, cum. faults)
  - APFDc computation for each approach
  - Faults@Budget (30 min) for each approach
  - Strict dominance of Approach 3 over Approaches 1 and 2
  - Exhaustive 120-permutation: global min makespan = 65
  - Pareto-optimality of Approach 3 (makespan vs APFDc)
  - Approach 3 achieves best APFDc among all min-makespan sequences
  - Interleaved sequence T1→T2→T4→T3→T5 inflates to 93 min
  - Cost model edge cases (single test, identical consecutive, disjoint, superset, subset)
"""

from __future__ import annotations

import itertools
import pytest

from src.metrics import recall_at_budget, standard_time_budgets


# ── Test suite definition (Section 4.3) ──────────────────────────

COMPONENTS_S = {"C1": 14, "C2": 14, "C3": 10}

TESTS = {
    "T1": {"A": frozenset({"C1"}), "R": 3, "F": 0.23},
    "T2": {"A": frozenset({"C1"}), "R": 3, "F": 0.21},
    "T3": {"A": frozenset({"C1"}), "R": 3, "F": 0.14},
    "T4": {"A": frozenset({"C2"}), "R": 12, "F": 0.26},
    "T5": {"A": frozenset({"C2", "C3"}), "R": 6, "F": 0.16},
}


# ── Helpers ──────────────────────────────────────────────────────

def evaluate_sequence(seq: list[str] | tuple[str, ...]) -> dict:
    """Compute step costs, makespan, APFDc, and 30-min budget metrics under Eq. (4.1)-(4.3)."""
    prev: frozenset[str] = frozenset()
    costs: list[int] = []
    cum_time: list[int] = []
    cum_fault: list[float] = []
    total_time = 0
    total_fault = 0.0

    for tid in seq:
        spec = TESTS[tid]
        setup_cost = sum(COMPONENTS_S[c] for c in (spec["A"] - prev))
        step_cost = setup_cost + spec["R"]
        total_time += step_cost
        total_fault += spec["F"]
        costs.append(step_cost)
        cum_time.append(total_time)
        cum_fault.append(round(total_fault, 4))
        prev = spec["A"]

    numerator = sum(
        TESTS[tid]["F"] * (sum(costs[i:]) - 0.5 * costs[i])
        for i, tid in enumerate(seq)
    )
    apfdc = numerator / (total_time * total_fault)

    within_30 = [tid for tid, t in zip(seq, cum_time) if t <= 30]
    fault_30 = round(sum(TESTS[tid]["F"] for tid in within_30), 4)
    time_30 = max((t for t in cum_time if t <= 30), default=0)

    return {
        "costs": costs,
        "cum_time": cum_time,
        "cum_fault": cum_fault,
        "makespan": total_time,
        "apfdc": round(apfdc, 4),
        "within_30": within_30,
        "time_30": time_30,
        "fault_30": fault_30,
    }


# ── Suite meta-properties ────────────────────────────────────────

class TestSuiteDefinition:
    def test_fault_potentials_sum_to_one(self):
        total = sum(t["F"] for t in TESTS.values())
        assert abs(total - 1.0) < 1e-9

    @pytest.mark.parametrize("tid,expected", [
        ("T1", 17), ("T2", 17), ("T3", 17), ("T4", 26), ("T5", 30),
    ])
    def test_standalone_costs(self, tid, expected):
        t = TESTS[tid]
        standalone = sum(COMPONENTS_S[c] for c in t["A"]) + t["R"]
        assert standalone == expected

    def test_total_standalone(self):
        total = sum(
            sum(COMPONENTS_S[c] for c in t["A"]) + t["R"]
            for t in TESTS.values()
        )
        assert total == 107

    def test_total_execution_only(self):
        total_r = sum(t["R"] for t in TESTS.values())
        assert total_r == 27


# ── Approach 1: Baseline (Unprioritized) ─────────────────────────

class TestApproach1:
    SEQ = ["T3", "T4", "T2", "T5", "T1"]

    def test_step_costs(self):
        r = evaluate_sequence(self.SEQ)
        assert r["costs"] == [17, 26, 17, 30, 17]

    def test_total_makespan(self):
        r = evaluate_sequence(self.SEQ)
        assert r["makespan"] == 107

    def test_cumulative_faults(self):
        r = evaluate_sequence(self.SEQ)
        assert r["cum_fault"] == [0.14, 0.40, 0.61, 0.77, 1.00]

    def test_apfdc(self):
        r = evaluate_sequence(self.SEQ)
        assert r["apfdc"] == 0.4910

    def test_faults_at_30(self):
        r = evaluate_sequence(self.SEQ)
        assert r["within_30"] == ["T3"]
        assert r["fault_30"] == 0.14


# ── Approach 2: Fault-Only (Cost-Unaware) ────────────────────────

class TestApproach2:
    SEQ = ["T4", "T1", "T2", "T5", "T3"]

    def test_sequence_is_descending_fault(self):
        faults = [TESTS[tid]["F"] for tid in self.SEQ]
        assert faults == sorted(faults, reverse=True)

    def test_step_costs(self):
        r = evaluate_sequence(self.SEQ)
        assert r["costs"] == [26, 17, 3, 30, 17]

    def test_total_makespan(self):
        r = evaluate_sequence(self.SEQ)
        assert r["makespan"] == 93

    def test_cumulative_faults(self):
        r = evaluate_sequence(self.SEQ)
        assert r["cum_fault"] == [0.26, 0.49, 0.70, 0.86, 1.00]

    def test_apfdc(self):
        r = evaluate_sequence(self.SEQ)
        assert r["apfdc"] == 0.5457

    def test_faults_at_30(self):
        r = evaluate_sequence(self.SEQ)
        assert r["within_30"] == ["T4"]
        assert r["fault_30"] == 0.26

    def test_c1_reuse_between_t1_t2(self):
        """T1→T2 have same component C1 → zero setup on T2."""
        r = evaluate_sequence(self.SEQ)
        assert r["costs"][2] == 3  # T2 at index 2: R only


# ── Approach 3: Cost-Aware (Component Sharing) ───────────────────

class TestApproach3:
    SEQ = ["T1", "T2", "T3", "T4", "T5"]

    def test_step_costs(self):
        r = evaluate_sequence(self.SEQ)
        assert r["costs"] == [17, 3, 3, 26, 16]

    def test_total_makespan(self):
        r = evaluate_sequence(self.SEQ)
        assert r["makespan"] == 65

    def test_cumulative_faults(self):
        r = evaluate_sequence(self.SEQ)
        assert r["cum_fault"] == [0.23, 0.44, 0.58, 0.84, 1.00]

    def test_apfdc(self):
        r = evaluate_sequence(self.SEQ)
        assert r["apfdc"] == 0.5795

    def test_faults_at_30(self):
        r = evaluate_sequence(self.SEQ)
        assert r["within_30"] == ["T1", "T2", "T3"]
        assert r["time_30"] == 23
        assert r["fault_30"] == 0.58

    def test_c1_cluster_zero_setup(self):
        """T2 and T3 reuse C1 from T1 → zero setup cost."""
        r = evaluate_sequence(self.SEQ)
        assert r["costs"][1] == 3
        assert r["costs"][2] == 3

    def test_c2_reuse_t4_to_t5(self):
        """T5 reuses C2 from T4 → only pays for C3."""
        r = evaluate_sequence(self.SEQ)
        assert r["costs"][4] == 10 + 6  # S(C3) + R(T5) = 16


# ── Cross-approach comparisons ───────────────────────────────────

class TestCrossApproach:
    def test_approach3_strict_dominance(self):
        """Approach 3 strictly dominates Approaches 1 and 2 on all three metrics."""
        a1 = evaluate_sequence(TestApproach1.SEQ)
        a2 = evaluate_sequence(TestApproach2.SEQ)
        a3 = evaluate_sequence(TestApproach3.SEQ)

        # Makespan: lower is better
        assert a3["makespan"] < a2["makespan"] < a1["makespan"]
        # APFDc: higher is better
        assert a3["apfdc"] > a2["apfdc"] > a1["apfdc"]
        # Faults@30: higher is better
        assert a3["fault_30"] > a2["fault_30"] > a1["fault_30"]

    def test_makespan_improvement_30_percent(self):
        ms2 = evaluate_sequence(TestApproach2.SEQ)["makespan"]
        ms3 = evaluate_sequence(TestApproach3.SEQ)["makespan"]
        improvement = (ms2 - ms3) / ms2 * 100
        assert abs(improvement - 30.1) < 0.5

    def test_faults_at_30_multiplier(self):
        """Approach 3 detects > 2x the faults at 30 min vs Approach 2."""
        f2 = evaluate_sequence(TestApproach2.SEQ)["fault_30"]
        f3 = evaluate_sequence(TestApproach3.SEQ)["fault_30"]
        assert f3 / f2 > 2.0

    @pytest.mark.parametrize(
        "approach,expected",
        [
            (TestApproach1, [0.14, 0.40, 0.61]),
            (TestApproach2, [0.26, 0.70, 0.86]),
            (TestApproach3, [0.58, 0.84, 1.00]),
        ],
    )
    def test_standard_25_50_75_budget_recall(self, approach, expected):
        """All sequences are cut off at the same baseline (Approach 1) time budgets."""
        result = evaluate_sequence(approach.SEQ)
        baseline_makespan = evaluate_sequence(TestApproach1.SEQ)["makespan"]
        budgets = standard_time_budgets(baseline_makespan)

        recall = [
            recall_at_budget(
                result["costs"],
                [TESTS[tid]["F"] for tid in approach.SEQ],
                budget,
            )
            for budget in budgets.values()
        ]
        assert [round(value, 2) for value in recall] == expected


# ── Exhaustive enumeration ───────────────────────────────────────

class TestExhaustive:
    @pytest.fixture(scope="class")
    @classmethod
    def all_results(cls):
        """Compute makespan & APFDc for all 120 permutations."""
        return [
            (evaluate_sequence(perm)["makespan"],
             evaluate_sequence(perm)["apfdc"],
             list(perm))
            for perm in itertools.permutations(TESTS.keys())
        ]

    def test_120_permutations(self, all_results):
        assert len(all_results) == 120

    def test_global_min_makespan_is_65(self, all_results):
        assert min(r[0] for r in all_results) == 65

    def test_approach3_achieves_global_min(self, all_results):
        assert evaluate_sequence(TestApproach3.SEQ)["makespan"] == min(r[0] for r in all_results)

    def test_approach3_is_pareto_optimal(self, all_results):
        """No other sequence has both <= makespan AND >= APFDc."""
        ms3 = evaluate_sequence(TestApproach3.SEQ)["makespan"]
        ap3 = evaluate_sequence(TestApproach3.SEQ)["apfdc"]
        for ms, ap, seq in all_results:
            if seq == list(TestApproach3.SEQ):
                continue
            dominated = (ms <= ms3 and ap >= ap3 and (ms < ms3 or ap > ap3))
            assert not dominated, \
                f"{seq} dominates Approach 3: ms={ms}, apfdc={ap}"

    def test_approach3_best_apfdc_at_min_makespan(self, all_results):
        """Among all sequences achieving makespan=65, Approach 3 has the highest APFDc."""
        min_seqs = [r for r in all_results if r[0] == 65]
        best_apfdc_at_65 = max(r[1] for r in min_seqs)
        ap3 = evaluate_sequence(TestApproach3.SEQ)["apfdc"]
        assert ap3 == best_apfdc_at_65

    def test_interleaved_sequence_inflates_makespan(self):
        """T1→T2→T4→T3→T5 (breaking C1 cluster) inflates to 93 min."""
        r = evaluate_sequence(["T1", "T2", "T4", "T3", "T5"])
        assert r["makespan"] == 93


# ── Cost model edge cases ────────────────────────────────────────

class TestCostModelEdgeCases:
    def test_single_test_full_standalone_cost(self):
        """Single test pays full standalone cost."""
        for tid, spec in TESTS.items():
            r = evaluate_sequence([tid])
            expected = sum(COMPONENTS_S[c] for c in spec["A"]) + spec["R"]
            assert r["costs"][0] == expected

    def test_identical_components_zero_setup(self):
        """Running two tests with same components → second has zero setup."""
        r = evaluate_sequence(["T1", "T2"])
        assert r["costs"][1] == 3  # Only R(T2)

    def test_disjoint_components_full_setup(self):
        """Switching from C1 to C2 → full setup for C2."""
        r = evaluate_sequence(["T1", "T4"])
        assert r["costs"][1] == 14 + 12  # S(C2) + R(T4)

    def test_superset_only_new_components(self):
        """T4→T5: T5 needs {C2,C3}, T4 had {C2} → only C3 setup."""
        r = evaluate_sequence(["T4", "T5"])
        assert r["costs"][1] == 10 + 6  # S(C3) + R(T5)

    def test_subset_zero_new_setup(self):
        """T5→T4: T4 needs {C2}, T5 had {C2,C3} → no new components."""
        r = evaluate_sequence(["T5", "T4"])
        assert r["costs"][1] == 0 + 12  # Zero setup + R(T4)

    def test_three_way_cluster(self):
        """Running all three C1 tests → only first pays setup."""
        r = evaluate_sequence(["T1", "T2", "T3"])
        assert r["costs"] == [17, 3, 3]
        assert r["makespan"] == 23
