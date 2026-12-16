"""h5-mech-k3-f2-unsquared: d = |Y + alpha q| between R - r and R + r, exactly.

K3-03 of K3-K4-MICRO-LEDGER.md asks for R - r <= |Y + alpha q| <= R + r.  Both
squared sides are proved: the lower in h5-mech-k3-f2-lower.totum.py, the upper in
h5-k3-turn-margin.totum.py `f2_distance_upper_squared`.  Both left the step from
the squared inequality to the distance inequality as a hand "sqrt monotone" join.

This leaf removes that join.  It assumes d >= 0 and d^2 = |Y + alpha q|^2 (the
coordinate expansion of the norm) and proves both R - r <= d and d <= R + r
over the ordered reals, with no square root, no completed-square monotonicity,
no new proof rule.  The step is exact sign algebra: a product of two nonnegative
factors is nonnegative, and a sum that is nonnegative with one sign fixed cannot
have the other sign the wrong way.

The hypotheses are the same pointwise ones as the two squared leaves:

    R^2 = Y1^2 + Y2^2,   r^2 = q1^2 + q2^2,   R >= r >= 0,   |alpha| <= 1,
    |Y.q| <= R r,   d >= 0,   d^2 = (Y1 + alpha q1)^2 + (Y2 + alpha q2)^2
      =>   R - r <= d   and   d <= R + r.

The program re-derives both squared sides from these hypotheses, so it rests on
nothing but its own givens.  The lower side takes the two signs of alpha (see
h5-mech-k3-f2-lower.totum.py for the same identity); the upper side is direct.
The final two `show`s are the signed extraction.  No float, no `sorry`, no new
rule, no claim weakened.  Cauchy-Schwarz (|Y.q| <= R r) is an input, checked as
t02_lagrange_identity_plane in h5-k7-direct-derivative-identities.totum.py.
"""

from totum import *


@theorem
def f2_distance_unsquared():
    """R - r <= d and d <= R + r, for d >= 0 with d^2 = |Y + alpha q|^2.

    The squared sides are re-derived here from R^2 = |Y|^2, r^2 = |q|^2,
    |Y.q| <= R r and |alpha| <= 1.  The distance bounds then follow by exact
    order algebra (difference of squares and the sign of the sum), not by a
    square root.  |Y.q| <= R r is checked as t02_lagrange_identity_plane in
    h5-k7-direct-derivative-identities.totum.py.
    """
    Y1, Y2, q1, q2, a, R, r, d = (unknown(n) for n in ("Y1", "Y2", "q1", "q2", "a", "R", "r", "d"))
    with given(
        a <= 1,
        a >= -1,
        R >= 0,
        r >= 0,
        r <= R,
        R * R == Y1 * Y1 + Y2 * Y2,
        r * r == q1 * q1 + q2 * q2,
        Y1 * q1 + Y2 * q2 <= R * r,
        -(Y1 * q1 + Y2 * q2) <= R * r,
        d >= 0,
        d * d == (Y1 + a * q1) ** 2 + (Y2 + a * q2) ** 2,
        example=[Y1 == 1, Y2 == 0, q1 == 1, q2 == 0, a == 1, R == 1, r == 1, d == 2],
    ):
        # Upper squared side: |Y + a q|^2 <= (R + r)^2, directly.
        up = d * d <= (R + r) ** 2
        show(up)
        # Lower squared side: (R - r)^2 <= |Y + a q|^2.  The sign of a decides
        # which Cauchy bound is used:
        #   a >= 0:  E = 2 a (S + R r) + (1 - a) (2 R r - r^2 (1 + a)),
        #   a <  0:  E = 2 a (S - R r) + (1 + a) (2 R r - r^2 (1 - a)),
        # with E = |Y + a q|^2 - (R - r)^2 and S = Y1 q1 + Y2 q2.
        if a >= 0:
            lo = (R - r) ** 2 <= d * d
            show(lo, using=[2 * R * r - r * r * (1 + a)])
        else:
            lo = (R - r) ** 2 <= d * d
            show(lo, using=[2 * R * r - r * r * (1 - a)])
        # Unsquared extraction, both sides, by exact order algebra.
        return show(R - r <= d, using=[lo]) and show(d <= R + r, using=[up])


# Prints:
#
#     h5-mech-k3-f2-unsquared: R - r <= d <= R + r checked without a square root
#
@main
def main():
    print("h5-mech-k3-f2-unsquared: R - r <= d <= R + r checked without a square root")
