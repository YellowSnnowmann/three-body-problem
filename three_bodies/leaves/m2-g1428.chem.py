"""Micro-obligation g1428, ledger row H42R-05 for consumer child h42-exact-reduced-return.

The exact claim (m1-extract-h42-exact-reduced-return.md, obligation H42R-05):

    H: c^2 + s^2 = 1;  dq = (-s q1 - c q2, c q1 - s q2);  u' = (c u1 - s u2, s u1 + c u2).
    C: u'.dq = u2 q1 - u1 q2.
    Step: expand and collect; use c^2 + s^2 = 1.

How the claim is carried.  chemlean has no vector type, so a planar vector is carried by its two
components, and the dot product is the sum of the componentwise products.  The two vector
hypotheses are the definitions of the rotated components: dq is the image of q under the
fixed-angle matrix [[-s, -c], [c, -s]], and u' is the image of u under [[c, -s], [s, c]].
Those definitions enter the conclusion expression as the component formulas written below.
They are notation for the rotated vectors, not equations that constrain the six reals
c, s, u1, u2, q1, q2.  The one antecedent that does constrain them is c^2 + s^2 = 1, the
fixed-angle (unit) condition on the rotation.  Both readings are checked below: the main
theorem carries the component formulas inline, and the last theorem writes all of them in a
`given` so the antecedent list is literal.

JOINS MADE BY READING: none.  Every step is exact rational algebra on the real unknowns:
expand the dot product and collect, then use c^2 + s^2 = 1.  No source is used, no float is
used, there is no definite integral (A06), no trigonometry (A15), and no wave-integral or
other composition with another leaf.  No `sorry`.
"""

from chemlean import *

c, s, u1, u2, q1, q2 = (unknown(n) for n in ("c", "s", "u1", "u2", "q1", "q2"))


def _rotated_dot() -> object:
    """The dot product u'.dq, with dq and u' carried by the component formulas of H42R-05."""
    up1 = c * u1 - s * u2
    up2 = s * u1 + c * u2
    dq1 = -s * q1 - c * q2
    dq2 = c * q1 - s * q2
    return up1 * dq1 + up2 * dq2


@theorem
def the_dot_product_factors_through_the_pythagorean():
    """The expansion step: for all reals c, s, u1, u2, q1, q2,

        u'.dq = (c^2 + s^2) * (u2 q1 - u1 q2).

    Expanding the two products and collecting, the u1 q1 and u2 q2 terms cancel, and the
    remaining u1 q2, u2 q1 terms carry the common factor c^2 + s^2.  This is a polynomial
    identity with no hypothesis; it shows exactly where the single antecedent enters.
    """
    return show(_rotated_dot() == (c * c + s * s) * (u2 * q1 - u1 * q2))


@theorem
def g1428_rotating_a_point_keeps_the_primitive():
    """The micro-obligation H42R-05, exactly: with c^2 + s^2 = 1,

        u'.dq = u2 q1 - u1 q2,

    where dq = (-s q1 - c q2, c q1 - s q2) and u' = (c u1 - s u2, s u1 + c u2).

    By the expansion theorem u'.dq = (c^2 + s^2)(u2 q1 - u1 q2); the given c^2 + s^2 = 1 makes
    the factor one.  The conclusion is the z-component u2 q1 - u1 q2 = -(u1 q2 - u2 q1) of the
    planar cross product, the pairing the row needs.  Nothing is assumed beyond c^2 + s^2 = 1;
    the vector formulas are the notation by which dq and u' are written.
    """
    with given(c * c + s * s == 1):
        return show(_rotated_dot() == u2 * q1 - u1 * q2)


# The same implication with every antecedent written in a `given`: the pythagorean relation
# and the two component definitions.  This is the literal implication form.  The values named
# by `example` are only a witness that the antecedent set is consistent; they are not a
# hypothesis and the proof is still symbolic over all six reals.
c_, s_, u1_, u2_, q1_, q2_ = (unknown(n) for n in ("c_", "s_", "u1_", "u2_", "q1_", "q2_"))
up1_, up2_, dq1_, dq2_ = (unknown(n) for n in ("up1_", "up2_", "dq1_", "dq2_"))


@theorem
def the_same_claim_with_the_component_formulas_as_givens():
    """H42R-05 with all antecedents in the `given`:

        given c^2 + s^2 = 1, dq1 = -s q1 - c q2, dq2 = c q1 - s q2,
              up1 = c u1 - s u2, up2 = s u1 + c u2;
        show  up1 dq1 + up2 dq2 = u2 q1 - u1 q2.

    This states the two vector hypotheses as four scalar equations, so the antecedent list is
    exactly the three hypotheses of the micro-implication and nothing else.
    """
    with given(
        c_ * c_ + s_ * s_ == 1,
        dq1_ == -s_ * q1_ - c_ * q2_,
        dq2_ == c_ * q1_ - s_ * q2_,
        up1_ == c_ * u1_ - s_ * u2_,
        up2_ == s_ * u1_ + c_ * u2_,
        example=[
            c_ == 1,
            s_ == 0,
            u1_ == 1,
            u2_ == 1,
            q1_ == 1,
            q2_ == 1,
            up1_ == 1,
            up2_ == 1,
            dq1_ == -1,
            dq2_ == 1,
        ],
    ):
        return show(up1_ * dq1_ + up2_ * dq2_ == u2_ * q1_ - u1_ * q2_)
