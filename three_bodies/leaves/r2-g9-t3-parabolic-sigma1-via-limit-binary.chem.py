"""Scalar steps behind r2-g9-t3-parabolic-sigma1-via-limit-binary.md.

Checked here: the constants of the radial bound R'' <= -M/(4 R^2) (note 5, section 4),
the derivative of the fast-escape quantity, and the fall-back time of a receding R.
Not checked (named sorries): the dichotomy of note 16 (N16), the family hypothesis
(FAM), the tidal and angular bounds that give R'' (J1), the lower bound of note 15
(J15), and the Noetherian chain of Lie derivatives (textbook).
A float run is not used. Sources: note 5 section 4 read; note 16 sections 1 and 2 read;
note 15 only through p1; Q_P and Q_T not read and not used here.
"""

from chemlean import *


@theorem
def the_pull_of_the_third_body_is_at_least_038_over_R_squared():
    """For R >= 4a > 0: (R - a) R^2 >= 0.38 (R + a)^3, so M (R-a)/(R+a)^3 >= 0.38 M / R^2."""
    a, R = unknown("a"), unknown("R")
    with given(a > 0, R >= 4 * a):
        x = R / a
        # 0.62 x^3 - 2.14 x^2 - 1.14 x - 0.38 at x >= 4: write x = 4 + s, s >= 0.
        s = x - 4
        poly = exact("0.62") * x**3 - exact("2.14") * x**2 - exact("1.14") * x - exact("0.38")
        expanded = exact("0.5") + exact("11.5") * s + exact("5.3") * s**2 + exact("0.62") * s**3
        same = show(poly == expanded)
        return same and show((x - 1) * x**2 >= exact("0.38") * (x + 1) ** 3, using=[same])


@theorem
def the_spin_push_is_small_beside_the_pull():
    """With R >= 10 h^2/M: h^2/R^3 <= 0.1 M/R^2, so -0.38 M/R^2 + h^2/R^3 <= -M/(4R^2)."""
    M, h, R = unknown("M"), unknown("h"), unknown("R")
    with given(M > 0, R > 0, R * M >= 10 * h**2):
        push = h**2 / R**3
        return show(push <= exact("0.1") * M / R**2) and show(
            -exact("0.38") * M / R**2 + push <= -M / (4 * R**2)
        )


@theorem
def the_fast_escape_quantity_has_this_derivative():
    """d/dt (R'^2 - 4/R) = 2 R' (R'' + 2/R^2), so it is non-decreasing when R' > 0 and R'' >= -2/R^2."""
    R, Rp, Rpp = unknown("R"), unknown("Rp"), unknown("Rpp")
    with given(R > 0):
        return show(2 * Rp * Rpp + 4 * Rp / R**2 == 2 * Rp * (Rpp + 2 / R**2))


@theorem
def a_receding_R_falls_to_b_in_finite_time():
    """If R' <= -w < 0 and R'' <= 0 then R(t) <= R0 - w t, which is <= b once t >= (R0 - b)/w."""
    R0, b, w, t = (unknown(n) for n in ("R0", "b", "w", "t"))
    with given(w > 0, R0 >= b, t * w >= R0 - b):
        return show(R0 - w * t <= b)


@theorem
def the_slow_corridor_holds_the_parabolic_speed():
    """The corridor 1/R <= R'^2 <= 4/R of notes 15 and 16 contains the Kepler parabolic speed^2 2/R."""
    R = unknown("R")
    with given(R > 0):
        return show(1 / R <= 2 / R) and show(2 / R <= 4 / R)


@theorem
def the_bound_on_R_double_prime_from_the_tides():
    """J1: on r <= a, R >= b >= max(4a, 10 h^2/M), R'' <= -M/(4R^2). Tidal and spin bounds are read, not shown."""
    return (
        the_pull_of_the_third_body_is_at_least_038_over_R_squared()
        and the_spin_push_is_small_beside_the_pull()
        and sorry("J1: R'' <= -pull + l^2/R^3 with l <= h on r <= a, R >= 4a (note 5 section 4, read; no program)")
    )


@theorem
def the_dichotomy_at_a_section():
    """N16 (note 16 sections 1, 2): unique v*; below it R' turns, above it fast escape; same data otherwise."""
    return sorry("N16: for S >= S0 and inner data in the compact family, v < v* turns and re-enters; v > v* escapes fast")


@theorem
def the_noetherian_chain_of_lie_derivatives_stops():
    """Textbook: I_k = (L, XL, ..., X^k L) in a polynomial ring stops growing, then X(I) is in I."""
    return sorry("Hilbert basis theorem for the ascending chain I_0 in I_1 in ...; then X(I_k0) in I_k0")
