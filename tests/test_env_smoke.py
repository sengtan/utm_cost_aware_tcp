"""Smoke tests verifying the Python research environment and core packages."""

import importlib

import matplotlib

matplotlib.use("Agg")


def test_core_packages_importable() -> None:
    """Ensure all core scientific, optimization, and testing packages import."""
    for pkg in ("numpy", "pandas", "yaml", "pymoo", "scipy", "matplotlib", "pytest"):
        module = importlib.import_module(pkg)
        assert module is not None


def test_nsga2_and_stats_extensions_run() -> None:
    """Ensure compiled extensions in pymoo/moocore and scipy.stats execute cleanly."""
    import scipy.stats
    from pymoo.algorithms.moo.nsga2 import NSGA2
    from pymoo.core.problem import ElementwiseProblem
    from pymoo.optimize import minimize

    class TinyBiObjective(ElementwiseProblem):
        def __init__(self) -> None:
            super().__init__(n_var=2, n_obj=2, xl=0.0, xu=1.0)

        def _evaluate(self, x, out, *args, **kwargs) -> None:
            out["F"] = [x[0], 1.0 - x[0] + x[1]]

    res = minimize(TinyBiObjective(), NSGA2(pop_size=10), ("n_gen", 3), seed=42, verbose=False)
    assert len(res.F) > 0

    stat = scipy.stats.mannwhitneyu([1.0, 2.0, 3.0], [4.0, 5.0, 6.0])
    assert 0.0 <= float(stat.pvalue) <= 1.0


def test_src_package_importable() -> None:
    """Ensure the local src package resolves on pytest's pythonpath."""
    import src

    assert src is not None
