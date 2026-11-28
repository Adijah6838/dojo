# SemVer 2.0.0 Compare Spec

Version format: `MAJOR.MINOR.PATCH[-PRERELEASE][+BUILD]`

## Rules
1. **Core numbers (MAJOR, MINOR, PATCH):** Non-negative integers, no leading zeros, ASCII digits only (0-9). Unbounded size (no overflow).
2. **PRERELEASE:** Dot-separated identifiers. Non-empty. Allowed characters: `[0-9A-Za-z-]`. Numeric identifiers cannot have leading zeros.
3. **BUILD:** Dot-separated non-empty identifiers. Allowed characters: `[0-9A-Za-z-]`. **Ignored** in comparison.
4. **Precedence:**
   - Compare MAJOR, then MINOR, then PATCH numerically.
   - A version *with* a prerelease is lower than the same version *without* one.
   - Prerelease identifiers compare left to right:
     - Numeric vs Numeric: numerically.
     - Alphanumeric vs Alphanumeric: ASCII order.
     - Numeric < Alphanumeric.
     - If all shared identifiers are equal, the version with *more* identifiers is higher.

## Line Protocol
Input line: `cmp <version_a> <version_b>`
Output: 
- `OK -1` (a < b)
- `OK 0`  (a == b)
- `OK 1`  (a > b)
- `ERR invalid_a` (a fails parse, checked first)
- `ERR invalid_b` (b fails parse)
- `ERR bad_request` (not exactly 3 space-separated parts, or first is not "cmp")

## 5 Worked Examples
1. `cmp 1.2.3 1.2.3` -> `OK 0` (exact match)
2. `cmp 1.0.0-alpha 1.0.0` -> `OK -1` (prerelease is lower than no prerelease)
3. `cmp 1.0.0-alpha.1 1.0.0-alpha.beta` -> `OK -1` (numeric < alphanumeric)
4. `cmp 1.0.0-beta.2 1.0.0-beta.11` -> `OK -1` (numeric compare: 2 < 11, not lexical)
5. `cmp 1.0.0+a 1.0.0+b` -> `OK 0` (build metadata ignored)
*Invalid example:* `cmp 01.2.3 1.2.3` -> `ERR invalid_a` (leading zero in MAJOR)