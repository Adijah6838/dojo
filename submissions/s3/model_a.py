def variance(xs):
    if len(xs) < 2:
        raise ValueError("need at least 2 values")
    return (sum(x*x for x in xs) - sum(xs)**2/len(xs)) / (len(xs)-1)