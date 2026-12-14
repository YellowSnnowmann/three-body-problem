"""Micro-obligation g0778 for consumer H23-E12 (`h23-outer-eccentricity-drift`).

Canonical micro-obligation g0778, serving the child h23-outer-eccentricity-drift (a leaf under
H23 in LEAF_B.md), ledger row H23-E12.  Exact hypotheses: 0 < p <= 1; |delta| <= A p^2 (the
tilt, c = O(p)); |L| <= B p^4.  Exact conclusion: |L delta| <= A B p^6 and p^6 <= p^5, so
|L delta| <= A B p^5.  Single step: multiply the bounds, |L delta| <= A B p^6; p^6 = p^5 p <= p^5.

Read the conclusion as the row it serves.  Row H23-E12 of
m1-extract-h23-outer-eccentricity-drift.md says that a relative-p^2 neglect (the tilt, c = O(p))
of a p^4 field L leaves an O(p^5) remainder: |delta| <= A p^2 and |L| <= B p^4 multiply to
|L delta| <= A B p^6, and p^6 = p^5 p <= p^5 because 0 < p <= 1.  This file checks only that
scalar product and order arithmetic.  It does not prove that delta is the tilt, that L is a p^4
field, or any dynamical or analytic fact of the child; those are the hand analysis of the child
(dropped D02) and no source is used here.

What this program checks, exactly, under the stated assumptions:
  * `g0778`: under 0 < p <= 1, |delta| <= A p^2, |L| <= B p^4, the three claims together:
      - |L delta| <= A B p^6   (multiplying the two bounds; p^4 * p^2 = p^6),
      - p^6 <= p^5             (order; p^6 = p^5 p and 0 < p <= 1),
      - |L delta| <= A B p^5   (the two together).

The arithmetic is chemlean's exact rule for real formulas, not a float.  Every quantity is a
real unknown.  What this program does NOT claim:
  * It does not prove that delta is the tilt c = O(p), nor that L is the p^4 field of the child,
    nor that the neglect is O(p^5) in any analytic sense.  Those are the read-only joins of the
    child; none is used here.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.

Joins by reading: none beyond the statement of the micro-obligation.  The antecedents are
exactly 0 < p <= 1, |delta| <= A p^2, |L| <= B p^4; nothing else is assumed.
"""

from chemlean import *


@theorem
def g0778():
    """Under 0 < p <= 1, |delta| <= A p^2, |L| <= B p^4:
    |L delta| <= A B p^6, and p^6 <= p^5, so |L delta| <= A B p^5.

    Multiply the two absolute-value bounds: |L delta| = |L| |delta| <= (B p^4)(A p^2) = A B p^6.
    Since 0 < p <= 1, p^6 = p^5 p <= p^5.  The last claim chains the two:
    |L delta| <= A B p^6 <= A B p^5.  This is the exact conclusion of g0778, the order arithmetic
    of a relative-p^2 neglect of a p^4 field (ledger row H23-E12).
    """
    p = unknown("p")
    delta = unknown("delta")
    L = unknown("L")
    A = unknown("A")
    B = unknown("B")
    with given(p > 0, p <= 1, abs(delta) <= A * p**2, abs(L) <= B * p**4):
        return (
            show(abs(L * delta) <= A * B * p**6)
            and show(p**6 <= p**5)
            and show(abs(L * delta) <= A * B * p**5)
        )
