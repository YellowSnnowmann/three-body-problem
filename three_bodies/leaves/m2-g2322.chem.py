"""Micro-obligation g2322 for child H4 (H4-36) and child h42-exact-reduced-return (H42R-04).

Canonical micro-obligation g2322.  Exact hypotheses: c^2 + s^2 = 1,
Ru = (c u1 - s u2, s u1 + c u2), Rw = (c w1 - s w2, s w1 + c w2).
Exact conclusion: (Ru).(Rw) = u1 w1 + u2 w2.  Single step: expand; c^2 + s^2 = 1.

Reading the conclusion as the row it serves.  Row H4-36 of
m1-extract-h4.md and row H42R-04 of the h42 exact-return ledger both use this scalar fact:
the planar rotation R = ((c, -s), (s, c)) with c^2 + s^2 = 1 preserves the Euclidean
dot product.  This file checks only that algebraic identity in the two vector components.
It does not prove that R is a rotation by any particular angle, that the two-body return
map is reduced, or any dynamical statement of either child.

Encoding of the vectors.  Chemlean has no vector or tuple claim: `show` compares scalars.
So each vector antecedent is written as its two component equations,

    Ru1 == c u1 - s u2,   Ru2 == s u1 + c u2,
    Rw1 == c w1 - s w2,   Rw2 == s w1 + c w2,

which together are exactly the two equalities Ru = (...) and Rw = (...).  The dot product
(Ru).(Rw) is the scalar Ru1 Rw1 + Ru2 Rw2.  This is a faithful writing of the same three
antecedents and the same conclusion, not a weakening or a different claim.

What this program checks, exactly, under the stated assumptions:
  * `the_expanded_dot_product`: the product of the two rotated vectors is
    (c^2 + s^2)(u1 w1 + u2 w2).  This is the expansion, with the cross terms cancelled.
  * `g2322`: with c^2 + s^2 = 1, that expansion is u1 w1 + u2 w2.  This is the exact
    conclusion of the micro-obligation.

Each theorem is proved by chemlean's exact polynomial `show`, not a float.  The `example`
passed to `given` is an exact integer witness that the antecedents are consistent, which
`given` requires; it is not evidence for the claim, which is proved for every unknown.

Joins by reading: none.  No `sorry`, no hand join, no cited source, no A06 definite
integral, no A15 trigonometry, no wave-integral composition, and no float.  The only
antecedents are the three of the micro-implication; the hypotheses are not the conclusion
and no case is dropped.
"""

from chemlean import *


@theorem
def the_expanded_dot_product():
    """Under c^2 + s^2 = 1 and the two vector definitions: (Ru).(Rw) = (c^2+s^2)(u1 w1 + u2 w2).

    Expand the four component products.  The cross terms -c s u1 w2 and +c s u2 w1 cancel in
    pairs, leaving c^2 (u1 w1 + u2 w2) + s^2 (u1 w1 + u2 w2): the expansion, before the circle
    hypothesis c^2 + s^2 = 1 is used.  The circle hypothesis is carried here because the three
    antecedents of the micro-obligation are kept exactly; the expansion itself does not need
    it.  The `example` is an exact integer case that meets the antecedents.
    """
    c, s, u1, u2, w1, w2 = (unknown(name) for name in ("c", "s", "u1", "u2", "w1", "w2"))
    Ru1, Ru2, Rw1, Rw2 = (unknown(name) for name in ("Ru1", "Ru2", "Rw1", "Rw2"))
    with given(
        c**2 + s**2 == 1,
        Ru1 == c * u1 - s * u2,
        Ru2 == s * u1 + c * u2,
        Rw1 == c * w1 - s * w2,
        Rw2 == s * w1 + c * w2,
        example=[
            c == 1,
            s == 0,
            u1 == 1,
            u2 == 2,
            w1 == 3,
            w2 == 5,
            Ru1 == 1,
            Ru2 == 2,
            Rw1 == 3,
            Rw2 == 5,
        ],
    ):
        return show(Ru1 * Rw1 + Ru2 * Rw2 == (c**2 + s**2) * (u1 * w1 + u2 * w2))


@theorem
def g2322():
    """Under c^2 + s^2 = 1 and the two vector definitions: (Ru).(Rw) = u1 w1 + u2 w2.

    Expand the four component products; the cross terms cancel.  What is left is
    (c^2 + s^2)(u1 w1 + u2 w2), and the circle hypothesis c^2 + s^2 = 1 makes it
    u1 w1 + u2 w2.  This is the exact conclusion of g2322, the dot-product preservation used
    by rows H4-36 and H42R-04.
    """
    c, s, u1, u2, w1, w2 = (unknown(name) for name in ("c", "s", "u1", "u2", "w1", "w2"))
    Ru1, Ru2, Rw1, Rw2 = (unknown(name) for name in ("Ru1", "Ru2", "Rw1", "Rw2"))
    with given(
        c**2 + s**2 == 1,
        Ru1 == c * u1 - s * u2,
        Ru2 == s * u1 + c * u2,
        Rw1 == c * w1 - s * w2,
        Rw2 == s * w1 + c * w2,
        example=[
            c == 1,
            s == 0,
            u1 == 1,
            u2 == 2,
            w1 == 3,
            w2 == 5,
            Ru1 == 1,
            Ru2 == 2,
            Rw1 == 3,
            Rw2 == 5,
        ],
    ):
        return show(Ru1 * Rw1 + Ru2 * Rw2 == u1 * w1 + u2 * w2)
