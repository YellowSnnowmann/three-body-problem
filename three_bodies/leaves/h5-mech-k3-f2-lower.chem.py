"""h5-mech-k3-f2-lower: the lower distance side of K3 (F2), squared and exact.

K3-03 of K3-K4-MICRO-LEDGER.md asks for `|Y + alpha q|` to lie between R - r and
R + r.  Only the upper squared side was checked, in
h5-k3-turn-margin.chem.py `f2_distance_upper_squared`.  The lower side was left as
a hand "norm triangle" join.  This leaf closes the lower squared side with the same
Cauchy-Schwarz inputs:

    R^2 = Y1^2 + Y2^2,  r^2 = q1^2 + q2^2,  |Y.q| <= R r,  |alpha| <= 1,  R >= r >= 0
      =>  (R - r)^2 <= (Y1 + alpha q1)^2 + (Y2 + alpha q2)^2.

The two sides of the norm triangle are then both exact: `|Y + alpha q| <= R + r`
from the upper squared side, and `|Y + alpha q| >= R - r` from this one, with
sqrt monotone on the non-negative reals.  The sqrt extraction stays in the prose
(it is not a polynomial step); the squared inequalities are what the prover checks.

What is checked, and how.  Put S = Y1 q1 + Y2 q2 and E = |Y + alpha q|^2 - (R - r)^2.
Expanding,

    E = 2 alpha S + alpha^2 r^2 + 2 R r - r^2.

The sign of alpha decides which Cauchy bound to use, so the theorem takes the two
cases `alpha >= 0` and `alpha < 0`:

    alpha >= 0:  E = 2 alpha (S + R r) + (1 - alpha) (2 R r - r^2 (1 + alpha)),
    alpha <  0:  E = 2 alpha (S - R r) + (1 + alpha) (2 R r - r^2 (1 - alpha)).

In each line both terms are non-negative: the first by the relevant Cauchy bound
(S + R r >= 0, resp. S - R r <= 0 and alpha < 0), the second because
1 - alpha >= 0 (resp. 1 + alpha >= 0) and 2 R r - r^2 (1 + alpha) = r (2R - r - alpha r)
>= r (2R - 2r) >= 0 (resp. with 1 - alpha), using R >= r and |alpha| <= 1.

Exact, no float, no sorry, no new rule.  The join is only the sqrt extraction:
`0 <= u <= v  =>  sqrt(u) <= sqrt(v)` turns the two squared bounds into the norm
bounds `R - r <= |Y + alpha q| <= R + r`.
"""

from chemlean import *


@theorem
def f2_distance_lower_squared():
    """(R - r)^2 <= |Y + alpha q|^2, given the two Cauchy bounds and |alpha| <= 1.

    Squared form of the lower side of K3 (F2).  |Y.q| <= R r is checked as
    t02_lagrange_identity_plane in h5-k7-direct-derivative-identities.chem.py.
    The case `alpha >= 0` uses S >= -R r; the case `alpha < 0` uses S <= R r.
    """
    Y1, Y2, q1, q2, a, R, r = (unknown(n) for n in ("Y1", "Y2", "q1", "q2", "a", "R", "r"))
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
        example=[Y1 == 1, Y2 == 0, q1 == 1, q2 == 0, a == 1, R == 1, r == 1],
    ):
        d2 = (Y1 + a * q1) ** 2 + (Y2 + a * q2) ** 2
        claim = (R - r) ** 2 <= d2
        if a >= 0:
            # E = 2 a (S + R r) + (1 - a) (2 R r - r^2 (1 + a))
            return show(claim, using=[2 * R * r - r * r * (1 + a)])
        # E = 2 a (S - R r) + (1 + a) (2 R r - r^2 (1 - a))
        return show(claim, using=[2 * R * r - r * r * (1 - a)])


# Prints:
#
#     h5-mech-k3-f2-lower: 1 exact squared distance bound checked
#
@main
def main():
    print("h5-mech-k3-f2-lower: 1 exact squared distance bound checked")
