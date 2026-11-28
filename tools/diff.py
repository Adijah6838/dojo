import random, subprocess, sys

def start(cmd):
    return subprocess.Popen(cmd.split(), stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            text=True, encoding='utf-8', bufsize=1)

def ask(p, line):
    p.stdin.write(line + '\n')
    p.stdin.flush()
    return p.stdout.readline().strip()

JUNK = ['0', '1', '9', '10', '01', 'a', 'B', '-', '+', '.', 'alpha', 'rc', 'x-y', 'e', '１']

def ver(rng):
    core = '.'.join(str(rng.choice([0, 1, 2, 9, 10, 10**22])) for _ in range(3))
    if rng.random() < .6:
        pre = [rng.choice(['alpha', 'beta', '1', '2', '11', '0', 'a-b', 'rc']) for _ in range(rng.randint(1, 3))]
        # 20% chance to make it a prefix of another version (to catch length tie bugs)
        if rng.random() < .2 and len(pre) > 1:
            pre = pre[:rng.randint(1, len(pre)-1)]
        core += '-' + '.'.join(pre)
    if rng.random() < .2: core += '+' + rng.choice(['a', 'b', '001'])
    if rng.random() < .15:
        i = rng.randrange(len(core) + 1)
        core = core[:i] + rng.choice(JUNK) + core[i:]
    return core

def shrink(s, still_fails):
    n = 2
    while len(s) >= 2:
        chunk = max(1, len(s) // n); reduced = False
        for i in range(0, len(s), chunk):
            c = s[:i] + s[i + chunk:]
            if c and still_fails(c):
                s, n, reduced = c, max(n - 1, 2), True; break
        if not reduced:
            if n >= len(s): break
            n = min(len(s), n * 2)
    return s

def main(ref_cmd, cand_cmd, n=5000, seed=1):
    ref, cand, rng = start(ref_cmd), start(cand_cmd), random.Random(seed)
    for k in range(n):
        a, b = ver(rng), ver(rng)
        if ' ' in a or ' ' in b: continue
        r, c = ask(ref, f'cmp {a} {b}'), ask(cand, f'cmp {a} {b}')
        if r != c:
            fa = shrink(a, lambda x: ' ' not in x and ask(ref, f'cmp {x} {b}') != ask(cand, f'cmp {x} {b}'))
            fb = shrink(b, lambda x: ' ' not in x and ask(ref, f'cmp {fa} {x}') != ask(cand, f'cmp {fa} {x}'))
            print(f'MISMATCH seed={seed} case={k}')
            print(f'  minimal: cmp {fa!r} {fb!r}')
            r1 = ask(ref, f'cmp {fa} {fb}')
            c1 = ask(cand, f'cmp {fa} {fb}')
            print(f'  ref={r1} cand={c1}')
            return 1
    print(f'{n} cases agree'); return 0

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print('Usage: python tools/diff.py "python reference/semver_cli.py" "ports/rust_semver/target/release/semver_rs.exe"')
        sys.exit(1)
    sys.exit(main(sys.argv[1], sys.argv[2]))
