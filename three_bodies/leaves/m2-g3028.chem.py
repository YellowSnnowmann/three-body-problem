"""Micro-obligation g3028 for consumer H23-E13 (`h23-outer-eccentricity-drift`).

Canonical micro-obligation g3028, serving the child h23-outer-eccentricity-drift (a leaf under
parent H2 in LEAF_B.md), ledger row H23-E13.  Exact hypotheses: p > 0; |delta| <= A p^4;
|L| <= B p^3.  Exact conclusion: |L delta| <= A B p^7.  Single step: multiply the bounds,
|L delta| <= (B p^3)(A p^4) = A B p^7, since p^3 * p^4 = p^7.

Read the conclusion as the row it serves.  Row H23-E13 of
m1-extract-h23-outer-eccentricity-drift.md says that a kept relative-p^4 variation (delta) of a
p^3 scale (L) is order p^7, the order of T.  The two absolute-value bounds multiply to
|L delta| <= A B p^7, and p^3 * p^4 = p^7.  This file checks only that scalar product and power
arithmetic.  It does not prove that delta is the kept relative-p^4 variation, that L is the p^3
scale, or any dynamical or analytic fact of the child; those are the hand analysis of the child
(R2) and no source is used here.

What this program checks, exactly, under the stated assumptions:
  * `g3028`: under p > 0, |delta| <= A p^4, |L| <= B p^3:
      - |L delta| <= A B p^7   (multiplying the two bounds; p^3 * p^4 = p^7).

The arithmetic is chemlean's exact rule for real formulas, not a float.  Every quantity is a
real unknown.  What this program does NOT claim:
  * It does not prove that delta is the kept relative-p^4 variation, nor that L is the p^3 scale
    of the child, nor anything about dC/dtheta.  Those are the read-only joins of the child;
    none is used here.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.

Joins by reading: none beyond the statement of the micro-obligation.  The antecedents are
exactly p > 0, |delta| <= A p^4, |L| <= B p^3; nothing else is assumed.
"""

from chemlean import *


@theorem
def g3028():
    """Under p > 0, |delta| <= A p^4, |L| <= B p^3: |L delta| <= A B p^7.

    Multiply the two absolute-value bounds:
    |L delta| = |L| |delta| <= (B p^3)(A p^4) = A B p^7, since p^3 * p^4 = p^7.  This is the
    exact conclusion of g3028, the order arithmetic of a kept relative-p^4 variation of a p^3
    scale (ledger row H23-E13).  No case split is needed: the theorem is stated for all reals
    p, delta, L, A, B meeting the givens.
    """
    p = unknown("p")
    delta = unknown("delta")
    L = unknown("L")
    A = unknown("A")
    B = unknown("B")
    with given(p > 0, abs(delta) <= A * p**4, abs(L) <= B * p**3):
        return show(abs(L * delta) <= A * B * p**7)
