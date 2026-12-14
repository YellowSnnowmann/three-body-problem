"""Micro-obligation g1461, row R-E11 under child R of parent B ("Safe and bounded")
(see m2-g1461.md).

The exact claim, and nothing else:

    B_k >= B_min > 0;  R <= D_max;  u >= 23*B_k/(36*R);
    u* = 23*B_min/(36*D_max)
      ==>  u >= u* > 0.

The single step, written out: replace B_k by B_min and R by D_max in the
positive quantity 23*B_k/(36*R).  Since B_k >= B_min > 0 and
D_max >= R > 0,

    23*B_k/(36*R) >= 23*B_min/(36*D_max) = u* > 0,

and u >= 23*B_k/(36*R) gives u >= u*.

Joins made by reading: none.  The claim is one order/quotient implication over
the reals, shown by chemlean's prover.  There is no flow, no hand join, no cited
source, no integral (A06), no trigonometry (A15) and no wave composition.  No
float run is used.

The fractions 23*B_k/(36*R) and 23*B_min/(36*D_max) have to be defined, so the
lengths `R` and `D_max` are declared `above=0`.  That is not an extra
antecedent: in this micro-implication `R` is the far-body distance |Y| and
`D_max` the positive diameter bound, and `R <= D_max` with `R > 0` already gives
`D_max > 0`, so the cases covered are exactly those of the micro-implication.
The explicit antecedents in the `given` are exactly its hypotheses:
`B_min <= B_k`, `B_min > 0`, `R <= D_max`, `u >= 23*B_k/(36*R)` and `u*` equal
to its defining expression.

The `example` in the `given` is a witness for the prover's case search, not an
assumption: it is checked against every given and the conclusion.
"""

from chemlean import *

_Bk = unknown("B_k")
_Bmin = unknown("B_min")
_R = unknown("R", above=0)  # a distance: the far-body distance |Y|
_Dmax = unknown("D_max", above=0)  # a positive diameter bound
_u = unknown("u")
_ustar = unknown("u_star")

# One case meeting every given and the conclusion: B_k = B_min = 1, R = 1,
# D_max = 2, u = 1, so 23*B_k/(36*R) = 23/36, u* = 23/72, and 1 >= 23/72 > 0.
# A witness for the case search only.
_CASE = [
    _Bk == 1,
    _Bmin == 1,
    _R == 1,
    _Dmax == 2,
    _u == 1,
    _ustar == exact("23/72"),
]


@theorem
def g1461_diameter_bound_gives_the_common_margin():
    """B_k >= B_min > 0, R <= D_max, u >= 23*B_k/(36*R), u* = 23*B_min/(36*D_max):
    u >= u* > 0.

    Monotonicity of the positive quotient 23*B/(36*R) in B and 1/R:
    B_k >= B_min > 0 and D_max >= R > 0 give
    23*B_k/(36*R) >= 23*B_min/(36*D_max) = u*, and u* > 0 because B_min > 0 and
    D_max > 0.  Chaining with u >= 23*B_k/(36*R) gives u >= u*.
    """
    with given(
        _Bmin <= _Bk,
        _Bmin > 0,
        _R <= _Dmax,  # noqa: SIM300 (the claim is stated as asked)
        _u >= 23 * _Bk / (36 * _R),
        _ustar == 23 * _Bmin / (36 * _Dmax),
        example=_CASE,
    ):
        lower = show(_u >= _ustar)
        positive = show(_ustar > 0)
        return lower and positive
