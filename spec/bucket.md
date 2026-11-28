# Token Bucket Spec (Virtual Clock)

## State
- `capacity`: Maximum tokens.
- `rate`: Tokens added per second.
- `tokens`: Current tokens (starts at `capacity`).
- `last`: Timestamp of last update (starts at `0.0`).

## Method: `allow(now, cost) -> bool`
1. **Clock:** Clamp `now` to `last` (`now = max(now, last)`). The clock never goes backwards.
2. **Refill:** `tokens = min(capacity, tokens + (now - last) * rate)`.
3. **Update time:** `last = now`.
4. **Check:** If `tokens >= cost`:
   - Subtract `cost` from `tokens`.
   - Return `True`.
5. **Else:** Return `False`.

## Invariants (must always hold)
1. `0 <= tokens <= capacity`
2. Total admitted cost over a run `<= capacity + rate * (t_last - t_first)`
3. Same seed produces byte-identical event logs.

## 5 Worked Examples
*(Assume Capacity = 5, Rate = 1.0)*

1. **Initial full:** `allow(0, 5)` -> `True`. (Tokens: 5 >= 5, becomes 0).
2. **Refill:** `allow(2.0, 2)` (after ex 1) -> `True`. (Refill: 0 + 2*1 = 2. Check: 2 >= 2, becomes 0).
3. **Cap on refill:** `allow(100.0, 5)` (after ex 2) -> `True`. (Refill: 100*1 = 100, capped at 5. Check: 5 >= 5, becomes 0).
4. **Backwards clock:** `allow(50.0, 5)` (after ex 3 at t=100) -> `False`. (Clamped to 100. Refill 0. Check: 0 >= 5 is False. `last` remains 100).
5. **Boundary `>=`:** `allow(0, 5)` then immediately `allow(0, 0.0001)` -> `False`. (Tokens: 0. 0 >= 0.0001 is False).