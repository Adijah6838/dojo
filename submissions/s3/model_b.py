import struct
def variance(xs):
    if len(xs) < 2: raise ValueError("need at least 2 values")
    for x in xs:
        if x != x or x in (float("inf"), float("-inf")):
            raise ValueError("non-finite input")
    n, mean, m2 = 0, 0.0, 0.0
    for x in xs:
        x = struct.unpack('f', struct.pack('f', x))[0]
        n += 1
        d = x - mean
        mean += d / n
        m2 += d * (x - mean)
    return m2 / n
