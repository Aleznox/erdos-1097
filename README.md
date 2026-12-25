# Erdős #1097 — improved lower bounds M₁₉ ≥ 39, M₂₀ ≥ 43, M₂₁ ≥ 47

For a finite set `A` of integers let
`P(A) = {d > 0 : a, a+d, a+2d ∈ A for some a}` and
`M_n = max_{|A|=n} |P(A)|`. Erdős #1097 asks how large `M_n` can be
(in particular whether `M_n = O(n^{3/2})`; that asymptotic question
is untouched here).

## Claim (partial, finite cases)

- `M_19 ≥ 39`, witnessed by
  `A19 = {3, 91, 107, 123, 149, 171, 175, 179, 191, 193, 200, 207,
  209, 211, 235, 243, 251, 295, 379}` with `|P(A19)| = 39`.
- `M_20 ≥ 43`, witnessed by `A20 = A19 ∪ {222}` with `|P(A20)| = 43`.
- `M_21 ≥ 47`, witnessed by `A21 = A20 ∪ {192}` with `|P(A21)| = 47`.

## What was known

Submission vutzas (PARTIAL, December 2026, erdosproblemaday.com)
computed exact `M_8,…,M_16 = 8, 10, 13, 15, 18, 20, 23, 25, 28` and
left intervals `31 ≤ M_17 ≤ 34`, `34 ≤ M_18 ≤ 40`,
`38 ≤ M_19 ≤ 47`, `41 ≤ M_20 ≤ 55`. The sets above raise the lower
ends for `n = 19` (38 → 39) and `n = 20` (41 → 43). No `n = 21`
value was located in the December 2026 submissions or web search on
25 December 2026. No exact value is claimed for any `n ≥ 17`.

## Method

Iterated local search (simulated annealing with restarts from the
best set found) over integer sets, seeded from the vutzas lower-bound
sets; the `n = 20` and `n = 21` witnesses were then obtained by
best single-element addition. The search itself is not part of the
claim: the witnesses are checked directly from the definition.

## How to check

`python3 verify_erdos1097.py` (standard library only, under a
second): recomputes `P(A)` for the three witnesses, reproduces the
vutzas controls `|P| = 31` (n = 17) and `|P| = 41` (n = 20) and the
interval control, and checks that perturbing a witness element is
detected. Ends PASS/FAIL.

## Disclosure

Computed with AI assistance (Mega, Muse Spark 1.3 by Meta), directed
and approved by Aleznox. MIT license.
Repository: https://github.com/Aleznox/erdos-1097
