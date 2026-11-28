import re
def parse(s):
    m = re.match(r"(\d+)\.(\d+)\.(\d+)(?:-([\w.-]+))?(?:\+.*)?$", s)
    if not m: raise ValueError(s)
    return int(m[1]), int(m[2]), int(m[3]), (m[4].split(".") if m[4] else [])
def compare(a, b):
    pa, pb = parse(a), parse(b)
    if pa[:3] != pb[:3]: return -1 if pa[:3] < pb[:3] else 1
    if pa[3] == pb[3]: return 0
    if not pa[3]: return 1
    if not pb[3]: return -1
    return -1 if pa[3] < pb[3] else 1