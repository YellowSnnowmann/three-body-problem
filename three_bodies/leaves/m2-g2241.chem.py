"""Leaf m2-g2241: the radius is bounded by adding the nearest gap to the excess.

Micro-obligation g2241, row R-E08 under child R of parent B ("Safe and bounded"),
under E < 0 and NOHIT(d) (see m2-g2241.md).

Exact hypotheses:
    R - r <= B_max/u*;   r <= P/e.
Exact conclusion:
    R <= P/e + B_max/u*.
Single step:
    R = r + (R - r) <= P/e + B_max/u*.

Joins made by reading: none.  The claim is one addition/order implication over
the reals, shown by chemlean's prover.  There is no flow, no hand join, no cited
source, no integral (A06), no trigonometry (A15) and no wave composition.  No
float run is used.

The quotients B_max/u* and P/e have to be defined, so the positive physical
quantities are declared `above=0`.  In this micro-implication R, r are distances
(R = |Y| the far-body distance, r the nearest gap), B_max a positive upper bound,
u* the positive common margin, P = sum_{i<j} m_i m_j > 0 and e = -E > 0.  This is
the same encoding as the route theorem a_common_margin_bounds_every_turn_radius,
which declares these same unknowns `above=0`.  It is not an extra antecedent: the
two explicit hypotheses in `given` are exactly the micro-implication's.
"""

from chemlean import *

_R = unknown("R", above=0)  # far-body distance |Y|
_r = unknown("r", above=0)  # nearest gap
_Bmax = unknown("B_max", above=0)  # positive upper bound on B_k
_ustar = unknown("u_star", above=0)  # positive common margin
_P = unknown("P", above=0)  # sum of pair products m_i m_j
_e = unknown("e", above=0)  # e = -E > 0

# One case meeting every given and the conclusion: R = 2, r = 1, B_max = 3,
# u* = 1, P = 1, e = 1, so R - r = 1 <= 3 and r = 1 <= 1, and
# R = 2 <= 1 + 3 = 4.  A witness for the case search only.
_CASE = [_R == 2, _r == 1, _Bmax == 3, _ustar == 1, _P == 1, _e == 1]


@theorem
def g2241_radius_bound_by_adding_the_nearest_gap():
    """R - r <= B_max/u* and r <= P/e imply R <= P/e + B_max/u*.

    The two givens are two nonnegative quantities whose sum is
    (B_max/u* - (R - r)) + (P/e - r) = P/e + B_max/u* - R.  Being a sum of
    nonnegative quantities it is nonnegative, which is the conclusion.  No sign
    of B_max/u* or P/e is needed for the addition, only that both quotients are
    defined, which the positive domains supply.
    """
    with given(
        _R - _r <= _Bmax / _ustar,
        _r <= _P / _e,
        example=_CASE,
    ):
        return show(_R <= _P / _e + _Bmax / _ustar)  # noqa: SIM300 (the claim is stated as asked)
