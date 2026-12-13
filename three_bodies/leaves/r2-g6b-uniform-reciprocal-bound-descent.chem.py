"""Scalar identities for the reciprocal-bound descent leaf (r2-g6b).

Joins by reading (also listed in the .md file): the structure of the descent of
notes 125 and 126 sec 4 (quoted from the notes, read in this pass), the
claim that the coefficients J_j have degree O(j+1) in the coordinates, and
that the adjoined reciprocals do or do not occur in J_j. Nothing here checks an
orbit. It checks the exponent bookkeeping and the toy system of sec 4.
"""

from chemlean import *


@theorem
def rescaling_the_parameter_leaves_the_growth_ratio_unchanged():
    """s = sigma^m: coordinate size exponent eps becomes m*eps, degree growth per order kappa becomes kappa/m."""
    eps, kappa, m = (unknown(x) for x in ("eps", "kappa", "m"))
    with given(m != 0):
        return show((m * eps) * (kappa / m) == eps * kappa)


@theorem
def net_exponent_per_division_step_is_one_minus_the_ratio():
    """One step of the final division gains s^1 and loses s^(-eps*kappa): net exponent 1 - eps*kappa."""
    eps, kappa = unknown("eps"), unknown("kappa")
    return show(1 + (-(eps * kappa)) == 1 - eps * kappa)


@theorem
def toy_tie_survives_with_a_vanishing_adjoined_quantity():
    """Toy: F = y - s^2 and the adjoined reciprocal w with y*w = 1. On F = 0 we get s^2*w = 1, so w = s^(-2)."""
    y, s, w = (unknown(x) for x in ("y", "s", "w"))
    with given(y - s**2 == 0, y * w == 1):
        return show(s**2 * w == 1)


@theorem
def toy_has_no_tie_at_a_nondegenerate_constant_point():
    """At s = 0 the toy F = y - s^2 reduces to y, so y(0) != 0 makes F(0) != 0: no formal tie at a point with q unit."""
    y, s = unknown("y"), unknown("s")
    with given(s == 0):
        return show(y - s**2 == y)


@theorem
def weight_of_the_reduction_step_in_the_toy_is_one_reciprocal_per_power():
    """In the toy ring the unit is 1 = s^2*w: dividing by s^2 costs exactly one w, which has size s^(-2): net exponent 0."""
    s, w = unknown("s"), unknown("w")
    with given(s**2 * w == 1):
        return show(s**2 * w * w == w)
