import importlib.util, os, random, pytest

path = os.environ.get("CANDIDATE_B", "reference/bucket.py")
spec = importlib.util.spec_from_file_location("candb", path)
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)

def events(seed, n=200):
    rng, t, out = random.Random(seed), 0.0, []
    for _ in range(n):
        t += rng.choice([0, 0, 0.1, 0.5, 2.0, -1.0])      # includes zero gaps and BACKWARDS jumps
        out.append((t, rng.choice([0.5, 1, 1, 2, 5])))
    return out

def violates(evs, cap=5.0, rate=1.0):
    b = mod.Bucket(cap, rate)
    total, t0, tmax = 0.0, evs[0][0] if evs else 0.0, float("-inf")
    for t, c in evs:
        tmax = max(tmax, t)
        if b.allow(t, c): total += c
        if not (-1e-9 <= b.tokens <= cap + 1e-9): return "tokens out of range"
        if total > cap + rate * max(0.0, tmax - min(t0, 0.0)) + 1e-9: return "over-admitted"
    return None

def shrink(evs):
    n = 2
    while len(evs) >= 2:
        chunk = max(1, len(evs) // n); reduced = False
        for i in range(0, len(evs), chunk):
            c = evs[:i] + evs[i + chunk:]
            if c and violates(c): evs, n, reduced = c, max(n - 1, 2), True; break
        if not reduced:
            if n >= len(evs): break
            n = min(len(evs), n * 2)
    return evs

def test_invariants_over_many_seeds():
    for seed in range(2000):
        evs = events(seed)
        if violates(evs):
            raise AssertionError(f"seed {seed}: {violates(evs)}; minimal events: {shrink(evs)}")

def test_deterministic():
    evs = events(7)
    b1 = mod.Bucket(5.0, 1.0)
    b2 = mod.Bucket(5.0, 1.0)
    res1 = [b1.allow(t, c) for t, c in evs]
    res2 = [b2.allow(t, c) for t, c in evs]
    assert res1 == res2

def test_boundary():
    b = mod.Bucket(5.0, 1.0)
    assert b.allow(0.0, 5.0) is True
    assert b.allow(5.0, 5.0) is True
