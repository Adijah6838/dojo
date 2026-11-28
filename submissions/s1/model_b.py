def parse(s):
    parts = s.split(".")
    if len(parts) != 3: raise ValueError(s)
    core = []
    for p in parts:
        if not p.isdigit(): raise ValueError(s)
        core.append(int(p))
    return core[0], core[1], core[2], []
def compare(a, b):
    pa, pb = parse(a), parse(b)
    if pa[:3] != pb[:3]: return -1 if pa[:3] < pb[:3] else 1
    return 0
