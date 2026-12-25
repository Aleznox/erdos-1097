#!/usr/bin/env python3
"""Verify improved lower bounds for Erdos problem #1097.

For a finite set A of integers let
    P(A) = {d > 0 : a, a+d, a+2d in A for some a},
    M_n  = max_{|A|=n} |P(A)|.

Claim (partial, finite cases): M_19 >= 39, M_20 >= 43, M_21 >= 47,
witnessed by the explicit sets A19, A20, A21 below.  Submission
vutzas (PARTIAL, Dec 2026) gives exact M_8..M_16 and the intervals
38 <= M_19 <= 47 and 41 <= M_20 <= 55, so the first two bounds
improve the published lower ends by 1 and 2.  No exact value and
nothing about the asymptotic exponent is claimed.

Controls: the interval {0,...,16} has |P| = 8; the vutzas lower-bound
sets for n = 17 and n = 20 reproduce 31 and 41; perturbing a witness
element is detected (the count changes).  Pure standard library,
runs in well under a second.  Ends PASS/FAIL.
"""
import sys

A19 = [3, 91, 107, 123, 149, 171, 175, 179, 191, 193, 200, 207, 209,
       211, 235, 243, 251, 295, 379]
A20 = [3, 91, 107, 123, 149, 171, 175, 179, 191, 193, 200, 207, 209,
       211, 222, 235, 243, 251, 295, 379]
A21 = sorted(A20 + [192])

# Published sets from submission vutzas, section 5 (controls).
VUTZAS17 = [0, 6, 43, 46, 70, 80, 86, 90, 91, 92, 94, 97, 102, 114,
            134, 137, 182]
VUTZAS20 = [0, 12, 70, 86, 92, 137, 140, 160, 172, 180, 182, 183, 184,
            188, 194, 204, 228, 268, 274, 364]


def differences(A):
    """P(A) by direct enumeration from the definition."""
    S = set(A)
    return sorted({b - a for a in A for b in A
                   if b > a and 2 * b - a in S})


def main():
    ok = True

    def check(name, cond):
        nonlocal ok
        print(("ok  " if cond else "FAIL"), name)
        ok = ok and cond

    # Controls.
    check("control interval n=17: |P| = 8",
          len(differences(list(range(17)))) == 8)
    check("control vutzas n=17 set: |P| = 31",
          len(differences(VUTZAS17)) == 31)
    check("control vutzas n=20 set: |P| = 41",
          len(differences(VUTZAS20)) == 41)

    # Witnesses.
    for A, n, claimed in ((A19, 19, 39), (A20, 20, 43), (A21, 21, 47)):
        d = differences(A)
        check(f"witness n={n}: {n} distinct integers",
              len(A) == n and len(set(A)) == n)
        check(f"witness n={n}: |P(A)| = {claimed} (got {len(d)})",
              len(d) == claimed)
        print(f"     P(A{n}) = {d}")
        # Sensitivity: some single-element perturbation changes |P|,
        # so the counter is not vacuous on these inputs.
        changed = any(
            len(differences(A[:i] + [A[i] + 1] + A[i + 1:])) != claimed
            for i in range(n) if A[i] + 1 not in A)
        check(f"sensitivity n={n}: perturbation detected", changed)

    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
