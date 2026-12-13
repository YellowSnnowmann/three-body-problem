"""Exact algebra behind r2-g6-r-circular-sorryB-parabolic-outer-orbit.md.

Checked here: the outer-energy rate eps' = V.W (so the outer Kepler energy is
driven only by the O(R^-4) tidal remainder W), the angular speed |e'|^2 = h^2/R^4
of the outer direction, the speed bound |V|^2 <= 3K/R, and the constants of the
integrals in the clock R (squares of the constants, since sqrt is not exact).
Joins by reading: every inequality and integration (markdown file), and the
bounds of r1-parabolic-asymptotics.md (J1-J4 there). No float run. No source read
beyond the repo files named in the markdown.
"""

from chemlean import *


@theorem
def the_outer_kepler_energy_changes_only_by_the_tidal_remainder():
    """eps = |V|^2/2 - K/R, V' = -K Y/R^3 + W, R^2 = |Y|^2: eps' = V.W."""
    y1, y2, v1, v2, w1, w2, k, r = (
        unknown(name) for name in ("y1", "y2", "v1", "v2", "w1", "w2", "k", "r")
    )
    with given(r > 0, r * r == y1**2 + y2**2):
        a1 = -k * y1 / r**3 + w1
        a2 = -k * y2 / r**3 + w2
        rdot = (y1 * v1 + y2 * v2) / r
        eps_dot = v1 * a1 + v2 * a2 + k * rdot / r**2
        return show(eps_dot == v1 * w1 + v2 * w2)


@theorem
def the_outer_direction_turns_at_rate_spin_over_r_squared():
    """e = Y/R: |e'|^2 = |V|^2/R^2 - (R')^2/R^2 = h^2/R^4, h = y1 v2 - y2 v1."""
    y1, y2, v1, v2, r = (unknown(name) for name in ("y1", "y2", "v1", "v2", "r"))
    with given(r > 0, r * r == y1**2 + y2**2):
        h = y1 * v2 - y2 * v1
        rdot = (y1 * v1 + y2 * v2) / r
        e1p = v1 / r - y1 * rdot / r**2
        e2p = v2 / r - y2 * rdot / r**2
        return show(e1p**2 + e2p**2 == h**2 / r**4)


@theorem
def the_angle_rate_is_spin_over_r_squared():
    """theta = arg Y: theta' = (y1 v2 - y2 v1)/R^2, as the derivative of atan(y2/y1)."""
    y1, y2, v1, v2 = (unknown(name) for name in ("y1", "y2", "v1", "v2"))
    with given(y1 > 0):
        d_ratio = (v2 * y1 - y2 * v1) / y1**2
        return show(d_ratio / (1 + (y2 / y1) ** 2) == (y1 * v2 - y2 * v1) / (y1**2 + y2**2))


@theorem
def the_transverse_term_is_below_one_sixth_of_the_kepler_term_at_the_start_radius():
    """R K >= 2 H^2 gives H^2/R^2 <= K/(2R); so |V|^2 <= 5K/(2R) + K/(2R) = 3K/R."""
    big_k, h, r = unknown("K"), unknown("H"), unknown("R")
    with given(big_k > 0, r > 0, r * big_k >= 2 * h**2):
        return show(h**2 / r**2 <= big_k / (2 * r))


@theorem
def the_energy_integral_constant_squares_to_two():
    """sqrt(3K) * sqrt(2/(3K)) = sqrt 2: the squares multiply to 2."""
    big_k = unknown("K")
    with given(big_k > 0):
        return show((3 * big_k) * (2 / (3 * big_k)) == 2)


@theorem
def the_angle_tail_constant_squares_to_two_over_k():
    """int_R^inf rho^(-3/2) d rho / sqrt(2K) = 2 R^(-1/2)/sqrt(2K); (2/sqrt(2K))^2 = 2/K."""
    big_k = unknown("K")
    with given(big_k > 0):
        return show(4 / (2 * big_k) == 2 / big_k)


@theorem
def the_antiderivatives_of_the_tail_integrals_are_right():
    """x = sqrt(R): d/dR (2 R^(-1/2)) = -R^(-3/2) and d/dR ((2/5) R^(-5/2)) = -R^(-7/2),
    using d/dR = (1/(2x)) d/dx."""
    x = unknown("x")
    with given(x > 0):
        first = (2 * (-1) * x ** (-2)) / (2 * x)
        second = ((2 / 5) * (-5) * x ** (-6)) / (2 * x)
        return show(first == -(x ** (-3))) and show(second == -(x ** (-7)))


@theorem
def the_relative_error_of_the_inner_semi_major_axis_is_twice_the_energy_error():
    """a = m1 m2/(2|E_in|): |a - a_inf|/a_inf = |E - E_in|/|E_in|; if |E_in| >= |E|/2
    this is at most 2|E - E_in|/|E|."""
    p, e, ein = unknown("P"), unknown("E"), unknown("Ein")
    with given(p > 0, e > 0, ein > 0, 2 * ein >= e):
        a, a_inf = p / (2 * ein), p / (2 * e)
        return show((a - a_inf) / a_inf == (e - ein) / ein) and show(1 / ein <= 2 / e)
