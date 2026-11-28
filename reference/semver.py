import re

_ID = r"(?:0|[1-9]\d*|\d*[A-Za-z-][0-9A-Za-z-]*)"
SEMVER = re.compile(
    rf"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    rf"(?:-({_ID}(?:\.{_ID})*))?"
    rf"(?:\+([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?\Z",
    re.ASCII)


def parse(s: str):
    m = SEMVER.match(s)
    if not m:
        raise ValueError(f"invalid semver: {s!r}")
    major, minor, patch, pre, _build = m.groups()
    return (int(major), int(minor), int(patch), pre.split(".") if pre else [])


def compare(a: str, b: str) -> int:
    pa, pb = parse(a), parse(b)
    for x, y in zip(pa[:3], pb[:3]):
        if x != y: return -1 if x < y else 1
    ra, rb = pa[3], pb[3]
    if not ra and not rb: return 0
    if not ra: return 1
    if not rb: return -1
    for x, y in zip(ra, rb):
        xn, yn = x.isdigit(), y.isdigit()
        if xn and yn:
            xi, yi = int(x), int(y)
            if xi != yi: return -1 if xi < yi else 1
        elif xn: return -1
        elif yn: return 1
        elif x != y: return -1 if x < y else 1
    return (len(ra) > len(rb)) - (len(ra) < len(rb))