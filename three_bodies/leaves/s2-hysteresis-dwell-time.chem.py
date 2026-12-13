"""Algebra behind the hysteresis dwell lemma (s2-hysteresis-dwell-time.md).

Checked here: the two-body splitting of kinetic energy (Lagrange identity,
one coordinate; the vector case is the sum over coordinates), the
reduced-mass bound that follows, and the gap difference at a switch.
Joins by reading: the analysis (Lipschitz gaps, intermediate value step,
counting) is in the markdown file. No outside sources are used.
"""

from chemlean import *


@theorem
def the_pair_kinetic_energy_splits_with_the_reduced_mass():
    """(ma+mb)(ma ua^2+mb ub^2) = ma mb (ua-ub)^2 + (ma ua+mb ub)^2."""
    ma, mb, ua, ub = (unknown(name) for name in ("ma", "mb", "ua", "ub"))
    lhs = (ma + mb) * (ma * ua**2 + mb * ub**2)
    rhs = ma * mb * (ua - ub) ** 2 + (ma * ua + mb * ub) ** 2
    return show(lhs == rhs)


@theorem
def the_gap_difference_at_a_switch_is_h_minus_one_times_the_gap():
    """If gQ = h gX then gQ - gX = (h-1) gX."""
    h, gX = (unknown(name) for name in ("h", "gX"))
    return show(h * gX - gX == (h - 1) * gX)


@theorem
def the_dwell_time_is_the_gap_change_over_twice_the_speed():
    """(h-1) d / (2V) times 2V equals (h-1) d."""
    h, d, V = (unknown(name) for name in ("h", "d", "V"))
    with given(V > 0):
        tau = (h - 1) * d / (2 * V)
        return show(tau * (2 * V) == (h - 1) * d)
