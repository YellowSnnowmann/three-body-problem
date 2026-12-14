"""Micro-obligation g1286 for consumer H21R-01 (child h21-return-map-differentiated,
section 2, the conic-radius identity).

Exact hypotheses: k > 0, r > 0, r^2 = y1^2 + y2^2;
h = y1 v2 - y2 v1; a1 = v2 h/k - y1/r; a2 = -v1 h/k - y2/r.
Exact conclusion: r + a1 y1 + a2 y2 = h^2/k.

Single step: expand a1 y1 + a2 y2, use r^2 = y1^2 + y2^2, collect over k.

a1 y1 + a2 y2
  = (v2 h/k - y1/r) y1 + (-v1 h/k - y2/r) y2
  = (h/k) (y1 v2 - y2 v1) - (y1^2 + y2^2)/r
  = (h/k) h - r^2/r
  = h^2/k - r.

Adding r to both sides gives the conclusion.  The two divisions are by k > 0
and r > 0, so neither denominator is zero; the hypotheses r > 0 and k > 0 are
therefore load-bearing for the statements, while the identity itself is
polynomial after the substitutions.  Every step is exact arithmetic over the
reals; no float is used.

What this program checks, exactly, under the three hypotheses k > 0, r > 0 and
r^2 = y1^2 + y2^2, with the definitions h, a1, a2 of the micro-implication:
the micro-obligation r + a1 y1 + a2 y2 = h^2/k itself, decided from the expanded
and collected form above.

What this program does NOT claim:
  * No dynamical or geometric step of the consumer.  H21R-01 is used inside
    section 2 of h21-return-map-differentiated as the conic-radius identity;
    that use is the consumer's own row, not this leaf.
  * No `sorry`, no hand join, no cited source, no definite integral (A06), no
    trigonometry (A15), no composition with another leaf or theorem, and no
    float.
  * The antecedents are exactly k > 0, r > 0 and r^2 = y1^2 + y2^2; h, a1 and
    a2 are definitions of the statement.  Nothing else is assumed, and no
    `given` carries any part of the conclusion.

Joins made by reading: none.  The claim is the scalar algebra of real unknowns
y1, y2, v1, v2, k, r with h, a1, a2 defined; the prover checks it.  There is no
case split: the micro-implication ranges over every real tuple with k > 0,
r > 0 and r^2 = y1^2 + y2^2, and the identity holds in all of them.  The case
r > 0 is exactly what makes the division by r legal; no boundary r = 0 lies in
the range, and no such case is dropped because it is not part of the claim.
"""

from chemlean import *


@theorem
def g1286():
    """H21R-01: with k > 0, r > 0 and r^2 = y1^2 + y2^2, and with
    h = y1 v2 - y2 v1, a1 = v2 h/k - y1/r, a2 = -v1 h/k - y2/r,
    the conic-radius identity r + a1 y1 + a2 y2 = h^2/k holds.

    Expand a1 y1 + a2 y2, collect the terms carrying h/k into
    (h/k)(y1 v2 - y2 v1) = h^2/k, and use r^2 = y1^2 + y2^2 for the remaining
    pair, which contributes -r^2/r = -r.  Adding r gives the conclusion.  The
    antecedents are exactly those of H21R-01.
    """
    y1, y2, v1, v2 = unknown("y1"), unknown("y2"), unknown("v1"), unknown("v2")
    k, r = unknown("k"), unknown("r")
    h = y1 * v2 - y2 * v1
    with given(k > 0, r > 0, r**2 == y1**2 + y2**2):
        a1 = v2 * h / k - y1 / r
        a2 = -v1 * h / k - y2 / r
        return show(r + a1 * y1 + a2 * y2 == h**2 / k)
