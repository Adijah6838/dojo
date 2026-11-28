# Running (Sample) Variance Spec

## Rules
1. Compute the **sample variance** (divide by `n - 1`).
2. Must use an algorithm that does not suffer from catastrophic cancellation (e.g., Welford's algorithm).
3. If input has fewer than 2 values, raise `ValueError`.
4. If input contains `NaN` or `Infinity`, raise `ValueError`.
5. Constant input must yield exactly `0.0`.

## 5 Worked Examples
1. **Basic:** `[1.0, 2.0, 3.0]` -> Mean is 2.0. Deviations are -1, 0, 1. Squared deviations sum to 2.0. `2.0 / (3 - 1) = 1.0`.
2. **Two values:** `[1.0, 3.0]` -> Mean 2.0. Sum of squared devs = 2.0. `2.0 / 1 = 2.0`.
3. **Constant:** `[3.14, 3.14, 3.14]` -> Variance is exactly `0.0` (no floating-point drift allowed here).
4. **Catastrophic cancellation trap:** `[1000000001.0, 1000000002.0, 1000000003.0]` -> True variance is `1.0`. A naive `E[x^2] - E[x]^2` yields massive error due to float precision limits; Welford yields exactly `1.0`.
5. **Invalid (too short):** `[1.0]` -> raises `ValueError("need at least 2 values")`.