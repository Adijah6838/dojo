| Candidate | Failing test / seed | Minimal input | Failure class | Root-cause line | One-line fix |
|---|---|---|---|---|---|
| s1/model_a | test_spec_precedence_chain[4-5] | 1.0.0-beta.2 vs 1.0.0-beta.11 | spec_misread | return -1 if pa[3] < pb[3] else 1 | Compare prerelease identifiers one-by-one: numeric numerically, numeric < alnum |
| s1/model_a | test_numeric_not_lexical | 1.0.0-rc.10 vs 1.0.0-rc.9 | spec_misread | return -1 if pa[3] < pb[3] else 1 | Same fix as above |
| s1/model_a | test_invalid_rejected[01.2.3] | 01.2.3 | missing_validation | (\d+)\.(\d+)\.(\d+) | Use (0\|[1-9]\d*) for core, same for numeric prerelease |
| s1/model_a | test_invalid_rejected[1.2.3\n] / [1.2.3-a_b] / unicode | 1.2.3\n, 1.2.3-a_b, １.２.３ | unicode_or_regex_pitfall | re.match(... $) + \d + \w | Use fullmatch / \Z, [0-9], [0-9A-Za-z-], re.ASCII |
| s2/model_a | test_boundary | allow(0.0, 5.0) should be True | off_by_one_boundary | if self.tokens > cost: | Use >= |
| s2/model_a | test_boundary | allow(0.0, 5.0) then allow(5.0, 5.0) | nondeterminism | now = time.time() | Use caller-supplied now, clamp with max(now, self.last) |
| s3/model_a | test_catastrophic_cancellation_data | 1e9 + gauss(0,1), n=1000 | numerical_instability | return (sum(x*x for x in xs) - sum(xs)**2/len(xs)) / (len(xs)-1) | Use Welford: track mean + m2, never E[x^2]-E[x]^2 |
| s3/model_a | test_constant_data_is_exactly_zero | [3.14159]*100 | numerical_instability | return (sum(x*x for x in xs) - sum(xs)**2/len(xs)) / (len(xs)-1) | Same fix as above |
| s3/model_a | test_invalid | [1.0, nan] / [inf, 1.0] | missing_validation | No non-finite check in variance() | Reject x != x or x in (inf, -inf) with ValueError |
| s1/model_b | test_spec_precedence_chain[0-1] | 1.0.0-alpha vs 1.0.0-alpha.1 | spec_misread | parts = s.split(".") | Split off -prerelease and +build before splitting core on . |
| s1/model_b | test_equal_and_build_ignored | 1.0.0+a vs 1.0.0+b | spec_misread | parts = s.split(".") | Same fix: strip +build before parse, ignore it in compare |
| s1/model_b | test_invalid_rejected[01.2.3] | 01.2.3 | missing_validation | if not p.isdigit(): raise | Check no leading zeros: p == "0" or not p.startswith("0") |
| s1/model_b | test_unicode_digits | １.２.３ | unicode_or_regex_pitfall | if not p.isdigit(): raise | isdigit() accepts Unicode digits, use [0-9] / re.ASCII |
| s2/model_b | test_invariants_over_many_seeds seed 0 | [(50.5, 0.5)] | edge_case_missed | self.tokens = self.tokens + (now - self.last) * self.rate | Cap refill: min(capacity, tokens + ...) |
| s2/model_b | test_invariants_over_many_seeds seed 0 | backwards jump | edge_case_missed | No max(now, self.last) | Clamp now = max(now, self.last) |
| s3/model_b | test_catastrophic_cancellation_data | 1e9 + gauss(0,1), n=1000 | numerical_instability | x = struct.unpack('f', struct.pack('f', x))[0] | Do not downcast to float32, keep float64 |
| s3/model_b | test_wide_range_and_small_sets | [-0.81, 67099.77, 0.07, 2118.88, -92853.11] | numerical_instability | return m2 / n | Use m2 / (n-1) for sample variance |
