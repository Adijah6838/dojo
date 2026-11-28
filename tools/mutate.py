import os, pathlib, subprocess, sys

REF = pathlib.Path("reference/semver.py")
MUTANTS = [
    ("prerelease_inverted",  "if not ra: return 1",                         "if not ra: return -1"),
    ("lexical_numeric",      "xi, yi = int(x), int(y)",                     "xi, yi = x, y"),
    ("numeric_above_alnum",  "elif xn: return -1",                          "elif xn: return 1"),
    ("ignore_length_tie",    "return (len(ra) > len(rb)) - (len(ra) < len(rb))", "return 0"),
    ("unicode_digits",       ",\n    re.ASCII)",                            ")"),
    ("dollar_anchor",        r"\Z",                                         "$"),
    ("ignore_patch",         "zip(pa[:3], pb[:3])",                         "zip(pa[:2], pb[:2])"),
    ("allow_leading_zero",   "(0|[1-9]\\d*)\\.(0|[1-9]\\d*)\\.(0|[1-9]\\d*)", "(\\d+)\\.(\\d+)\\.(\\d+)"),
]

def run(tmp: pathlib.Path) -> bool:
    env = {**os.environ, "CANDIDATE": str(tmp)}
    return subprocess.run([sys.executable, "-m", "pytest", "-q", "-x", "tests/test_semver.py"],
                          env=env, capture_output=True).returncode == 0

src = REF.read_text(encoding="utf-8")
survivors = []
for name, old, new in MUTANTS:
    assert old in src, f"mutant {name}: pattern not found in reference (fix the rule)"
    tmp = pathlib.Path(f"/tmp/mut_{name}.py")
    # On Windows, use the temp directory
    tmp = pathlib.Path(os.getenv('TEMP', '/tmp')) / f"mut_{name}.py"
    tmp.write_text(src.replace(old, new, 1), encoding="utf-8")
    if run(tmp): survivors.append(name)
print(f"killed {len(MUTANTS) - len(survivors)}/{len(MUTANTS)}")
if survivors: sys.exit(f"SURVIVORS (tests too weak): {survivors}")