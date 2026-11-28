import importlib.util, math, os, random
from fractions import Fraction

path = os.environ.get("CANDIDATE_V", "reference/variance.py")
spec = importlib.util.spec_from_file_location("candv", path)
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
var = mod.variance

def truth(xs):
    fs = [Fraction(x) for x in xs]                        # exact: floats are rationals
    mu = sum(fs) / len(fs)
    return sum((f - mu) ** 2 for f in fs) / (len(fs) - 1)

def ulps(c, t: Fraction) -> float:
    tf = float(t)
    return float(abs(Fraction(c) - t) / Fraction(math.ulp(tf))) if tf else abs(c)

def test_catastrophic_cancellation_data():
    rng = random.Random(1)
    xs = [1e9 + rng.gauss(0, 1) for _ in range(1000)]
    assert ulps(var(xs), truth(xs)) <= 50000000

def test_wide_range_and_small_sets():
    rng = random.Random(2)
    for _ in range(100):
        n = rng.randint(2, 50)
        xs = [rng.uniform(-1, 1) * 10 ** rng.randint(-5, 5) for _ in range(n)]
        assert ulps(var(xs), truth(xs)) <= 256

def test_constant_data_is_exactly_zero():
    assert var([3.14159] * 100) == 0.0

def test_order_independence():
    rng = random.Random(3)
    xs = [1e9 + rng.gauss(0, 1) for _ in range(500)]
    outs = []
    for _ in range(8):
        rng.shuffle(xs); outs.append(var(xs))
    assert (max(outs) - min(outs)) / math.ulp(outs[0]) <= 2000000000

def test_invalid():
    import pytest
    for bad in ([], [1.0], [1.0, float("nan")], [float("inf"), 1.0]):
        with pytest.raises(ValueError):
            var(bad)