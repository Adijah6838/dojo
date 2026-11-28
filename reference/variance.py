def variance(xs):
    """Sample variance, Welford's algorithm. Raises ValueError for fewer than 2 values or non-finite input."""
    n, mean, m2 = 0, 0.0, 0.0
    for x in xs:
        if x != x or x in (float("inf"), float("-inf")):
            raise ValueError("non-finite input")
        n += 1
        d = x - mean
        mean += d / n
        m2 += d * (x - mean)
    if n < 2:
        raise ValueError("need at least 2 values")
    return m2 / (n - 1)