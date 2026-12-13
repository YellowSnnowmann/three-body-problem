"""Scalar steps of the leaf h11-diameter-from-spin (H1, note 184 section 1).

Joins by reading, not checked here (each is a named sorry below):
  J1  E, L of notes 95/183 are the total energy and spin over the reduced
      mass mu12; so E = 1/2|u|^2 + rho/2 |V|^2 - sum_ij w_ij / r_ij with
      w_12 = 1, w_13 = m3/m2, w_23 = m3/m1 (checked by hand in the .md).
  J2  |s| <= r |u|, |h| <= R |V|, |q| <= D, |Y| <= D, where Y is measured
      from the mass centre of the pair (a point of the segment 12).
  J3  The three gaps obey the triangle inequality and move continuously.
This file checks only the scalar inequality chain built on J1 to J3.
"""

from chemlean import *


@theorem
def speeds_are_bounded_by_the_total_weight():
    """T = E + sum w_i x_i, E <= 0, 0 < x_i <= 1 (gaps >= 1) give T <= W."""
    w1, w2, w3, x1, x2, x3, E, T = (
        unknown(n) for n in ("w1", "w2", "w3", "x1", "x2", "x3", "E", "T")
    )
    with given(w1 > 0, w2 > 0, w3 > 0, x1 > 0, x2 > 0, x3 > 0,
               x1 <= 1, x2 <= 1, x3 <= 1, E <= 0, T == E + w1 * x1 + w2 * x2 + w3 * x3,
               example=[w1 == 1, w2 == 1, w3 == 1, x1 == 1, x2 == 1, x3 == 1, E == exact("-1/2"), T == exact("5/2")]):
        return show(T <= w1 + w2 + w3)


@theorem
def nearest_gap_is_bounded():
    """-E <= sum w_i x_i <= W xm, with xm the largest 1/gap and E <= -1/3."""
    w1, w2, w3, x1, x2, x3, xm, E, T = (
        unknown(n) for n in ("w1", "w2", "w3", "x1", "x2", "x3", "xm", "E", "T")
    )
    with given(w1 > 0, w2 > 0, w3 > 0, x1 > 0, x2 > 0, x3 > 0,
               x1 <= xm, x2 <= xm, x3 <= xm, T >= 0, E <= exact("-1/3"),
               T == E + w1 * x1 + w2 * x2 + w3 * x3,
               example=[w1 == 1, w2 == 1, w3 == 1, x1 == 1, x2 == 1, x3 == 1, xm == 1, E == exact("-1/2"), T == exact("5/2")]):
        # 1/3 <= -E <= sum w x <= W xm, i.e. the nearest gap 1/xm is <= 3 W
        return show(3 * (w1 + w2 + w3) * xm >= 1)


@theorem
def cauchy_step_for_the_spin_sum():
    """(a + rho b)^2 <= (1+rho)(a^2 + rho b^2)."""
    a, b, rho = unknown("a"), unknown("b"), unknown("rho")
    with given(rho > 0, example=[a == 1, b == 1, rho == 1]):
        return show((1 + rho) * (a**2 + rho * b**2) - (a + rho * b) ** 2 >= 0)


@theorem
def diameter_is_at_least_spin_over_speed():
    """Lc <= D (a + rho b), a^2 + rho b^2 <= 2W, Lc p = rho sqrtK give
    2 W (1+rho) D^2 p^2 >= rho^2 K.  Here k stands for sqrtK."""
    a, b, rho, D, Lc, p, W, k = (
        unknown(n) for n in ("a", "b", "rho", "D", "Lc", "p", "W", "k")
    )
    with given(a >= 0, b >= 0, rho > 0, D > 0, Lc > 0, p > 0, W > 0, k > 0,
               Lc <= D * (a + rho * b), a**2 + rho * b**2 <= 2 * W,
               Lc * p == rho * k,
               example=[a == 1, b == 0, rho == 1, D == 1, Lc == 1, p == 1, W == 1, k == 1]):
        S2 = (a + rho * b) ** 2
        step = cauchy_step_for_the_spin_sum()
        return step and show(S2 <= (1 + rho) * 2 * W) and show(
            2 * W * (1 + rho) * D**2 * p**2 >= rho**2 * k**2
        )


@theorem
def two_small_gaps_cap_the_diameter():
    """A tie g1 = g2 = m of the nearest gaps gives max gap <= 2m."""
    g1, g2, g3, m = (unknown(n) for n in ("g1", "g2", "g3", "m"))
    with given(g1 == m, g2 == m, g3 <= g1 + g2, g1 > 0,
               example=[g1 == 1, g2 == 1, g3 == 1, m == 1]):
        return show(g3 <= 2 * m)


@theorem
def vector_and_dynamical_joins():
    """J1 to J3 above: reduced-mass energy and spin, cross-product bounds,
    convexity of the pair centre, triangle inequality and continuity."""
    return (
        sorry("J1: E and L of notes 95/183 are total energy and spin over mu12, weights 1, m3/m2, m3/m1")
        and sorry("J2: |s|<=r|u|, |h|<=R|V|, r<=D, R<=D (pair centre lies on segment 12)")
        and sorry("J3: gaps are continuous in time and obey the triangle inequality, so a tie of nearest gaps is an interval-crossing")
    )


@theorem
def h11_chain():
    """Speeds, nearest gap, diameter and uniqueness of the nearest pair, from J1 to J3."""
    return (
        speeds_are_bounded_by_the_total_weight()
        and nearest_gap_is_bounded()
        and diameter_is_at_least_spin_over_speed()
        and two_small_gaps_cap_the_diameter()
        and vector_and_dynamical_joins()
    )
