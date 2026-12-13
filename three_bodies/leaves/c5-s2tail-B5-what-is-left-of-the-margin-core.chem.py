"""Leaf c5-s2tail-B5: what is left of the margin core after strategy B.

G = 1, E = -e < 0, no hit. S >= S1 = 8 P/e. At a time with nearest pair {i,j} (gap r), far body k,
R = |x_k - centre of the pair|, B = m_k (m_i + m_j). A far turn is a time with R > S, R' = 0, R'' <= 0
for the fixed pair. No pair history enters anything below.

What the programs check: the arithmetic of each step. What they do not check (named sorries):
the vector calculus at a turn, the topology of the far set, and the two open items NB and ID.
Joins made by reading are listed at the top of the .md file.
"""

from fractions import Fraction as Q  # F is fluorine in chemlean

from chemlean import *

_B = unknown("B", "kg^2", above=0)
_Bmin = unknown("B_min", "kg^2", above=0)
_Bmax = unknown("B_max", "kg^2", above=0)
_R = unknown("R", "m", above=0)
_r = unknown("r", "m", above=0)
_g = unknown("g", "m", above=0)
_P = unknown("P", "kg^2", above=0)
_e = unknown("e", "kg^2 m^-1", above=0)
_u = unknown("u", "kg^2 m^-1")
_S = unknown("S", "m", above=0)
_Sig = unknown("Sigma", "m", above=0)
_ustar = unknown("u_star", "kg^2 m^-1", above=0)
_dik, _djk = (unknown(n, "m", above=0) for n in ("dik", "djk"))
_w = unknown("w", "m", above=0)
_diam = unknown("diam", "m", above=0)


@theorem
def a_far_time_has_a_strict_nearest_pair():
    """r = g <= P/e and R >= S >= 8 P/e give R >= 8 r, so every other gap is >= R - r >= 7R/8 > r.
    The nearest pair is strict, so it is locally constant: the far set has no kinks."""
    with given(_g * _e <= _P, _r == _g, _S >= 8 * _P / _e, _R >= _S, _dik >= _R - _r, _djk >= _R - _r):
        a1 = show(_R >= 8 * _r)
        a2 = show(_dik > _r)
        a3 = show(_djk > _r)
        a4 = show(_dik >= 7 * _R / 8)
    return a1 and a2 and a3 and a4


@theorem
def the_turn_margin_is_pinched_between_two_over_R_laws():
    """(L) u >= 104 B/(441 R) was shown in K3 section 3 (arithmetic repeated in the theorem below),
    (U) u <= B/(R-r). With B_min <= B <= B_max: 104 B_min/441 <= u R and u (R - r) <= B_max.
    No history, no pair label. Units are dropped here so that an example can be named."""
    R, r, w, B, Bmin, Bmax, u = (unknown(n, above=0) for n in ("R", "r", "w", "B", "Bmin", "Bmax", "u"))
    with given(
        R >= 8 * r,
        w == R - r,
        B >= Bmin,
        B <= Bmax,
        u >= 104 * B / (441 * R),
        u <= B / w,
        example=[R == 8, r == 1, w == 7, B == 1, Bmin == 1, Bmax == 1, u == Q(1, 10)],
    ):
        a1 = show(u * R >= 104 * Bmin / 441)
        a2 = show(u * w <= Bmax)
    return a1 and a2


@theorem
def a_bound_on_turn_radii_gives_a_common_margin():
    """R_n <= Sigma at every turn gives u_n >= 104 B_min/(441 Sigma) =: u_star."""
    R, B, Bmin, Sig, u, us = (unknown(n, above=0) for n in ("R", "B", "Bmin", "Sig", "u", "us"))
    with given(
        R <= Sig,
        B >= Bmin,
        u >= 104 * B / (441 * R),
        us == 104 * Bmin / (441 * Sig),
        example=[R == 1, Sig == 2, B == 1, Bmin == 1, u == 1, us == Q(52, 441)],
    ):
        return show(u >= us)


@theorem
def a_common_margin_gives_a_bound_on_turn_radii():
    """u_n >= u_star > 0 and u_n <= B/(R_n - r_n) give R_n <= P/e + B_max/u_star."""
    R, r, w, B, Bmax, u, us, Pe = (unknown(n, above=0) for n in ("R", "r", "w", "B", "Bmax", "u", "us", "Pe"))
    with given(
        w == R - r,
        u >= us,
        u <= B / w,
        B <= Bmax,
        r <= Pe,
        example=[R == 3, r == 1, w == 2, B == 1, Bmax == 1, u == Q(1, 2), us == Q(1, 2), Pe == 1],
    ):
        a1 = show(w <= Bmax / us)
        a2 = show(R <= Pe + Bmax / us)
    return a1 and a2


@theorem
def the_nearest_pair_radius_and_the_diameter_differ_by_at_most_the_gap():
    """rho <= diam <= rho + g, where rho = R of a nearest pair, g <= P/e: the radius of the
    nearest pair is a diameter bound up to the constant P/e, pair changes or not."""
    with given(_R <= _diam, _diam <= _R + _g, _g <= _P / _e):
        return show(_R <= _diam) and show(_diam <= _R + _P / _e)


@theorem
def an_interior_maximum_exists_above_the_turn_bound():
    """If R(T) > max(Sigma, L, S) and both endpoints of [s1, s2] have R <= max(L, S), then the
    maximum of R on [s1, s2] exceeds Sigma and is not at an endpoint, so it is a far turn
    with R_n > Sigma. (The step 'interior max has R' = 0, R'' <= 0' is calculus, join J3.)"""
    _L = unknown("L", "m", above=0)
    _RT = unknown("RT", "m", above=0)
    _E = unknown("E_end", "m", above=0)
    with given(_E <= _L + _S, _RT > _Sig, _RT > _L + _S, _Sig > 0):
        return show(_RT > _E) and show(_RT > _Sig)


@theorem
def the_radial_equation_at_a_turn():
    """Named sorry, J2: R'' at a turn, R'^2 + R R'' = |Y'|^2 + Y.Y''. K3 section 2, by hand."""
    return sorry("jacobi_radial_equation_at_a_turn: f R'' = f h^2/R^3 + Yhat.F_k (K3 section 2, hand)")


@theorem
def the_far_set_is_open_and_pair_constant_on_components():
    """Named sorry, J1: continuity of the gaps and the strict inequalities above give an open set;
    a component boundary has R = S; analytic flow under no hit. Hand, md section 3."""
    return sorry("far_set_components: topology of the far set, md section 3")


@theorem
def NB_the_floor_on_the_compact_tail():
    """Named sorry, open. Pi_1: for all t, every gap >= d. This is what is left of S2."""
    return sorry("NB(d,S1): all gaps >= d for all t, in particular on an infinite compact tail (Pi_1)")


@theorem
def ID_pair_identity_at_the_next_launch():
    """Named sorry, open, not a margin statement. Same as next_launch_pair_is_the_s2_conclusion in L4."""
    return sorry("ID: nearest pair at the next outward crossing of R = S (L4); not retired by B5")
