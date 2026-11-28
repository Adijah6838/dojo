# DOJO: 24-Hour Polyglot Practice Gauntlet

Rehearsal repo for a timed, polyglot software-engineering gauntlet. Three micro-specs,
each mapped to an earlier challenge, implemented across Python, Rust, Go, Java, C++ and
TypeScript, with mutation testing, differential fuzzing, shrinking and exact-truth
numerical grading.

## Micro-specs

| ID | Spec | Rehearses |
|----|------|-----------|
| S1 | SemVer 2.0.0 precedence compare | TaskForge (task authoring, mutants) + ORACLE (differential, shrinking) |
| S2 | Token bucket on a virtual clock | CHRONOS (seeded determinism, invariants, shrinking) |
| S3 | Running (sample) variance | DIMENSIO (exact truth, ULP grading, cross-check) |

## Layout

```
spec/        written specs with worked examples (before any code)
reference/   Python reference implementations + S1 line-protocol CLI
ports/       independent ports: rust_semver, go_semver, ts_semver, java_variance, cpp_variance
tests/       hidden-style test suites, candidate selected by env var
tools/       mutate.py (mutation runner), diff.py (differential fuzzer + shrinker)
submissions/ AI-generated candidates, graded and analysed
viz/         TypeScript report viewer (schema + render)
FAILURE_ANALYSIS.md  one row per failure: test, minimal input, class, line, fix
```

## How to run

```bash
python -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install pytest mpmath

make test      # pytest -q tests
make mutate    # mutation runner, target 8/8 killed on S1
make diff      # differential fuzz: reference vs a port
```

## Status

Round 0 (setup) in progress. Specs, references, tests and tools land round by round;
see the round gates in the gauntlet schedule.

## Limits (honest)

- ULP budgets in the S3 tests are loose until measured; they get tightened to
  2x the reference's observed worst-case error.
- Only the reference is expected to be "correct" - ports are graded by differential
  agreement, not by inspection.

## License

MIT - see LICENSE.
