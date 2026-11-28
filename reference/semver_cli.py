import sys
from semver import parse, compare

for line in sys.stdin:
    p = line.rstrip("\n").split(" ")
    if len(p) != 3 or p[0] != "cmp":
        print("ERR bad_request", flush=True); continue
    try: parse(p[1])
    except ValueError: print("ERR invalid_a", flush=True); continue
    try: parse(p[2])
    except ValueError: print("ERR invalid_b", flush=True); continue
    print(f"OK {compare(p[1], p[2])}", flush=True)