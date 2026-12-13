"""Leaf b4-s1-excursions-k3-turn-margin: both K3 directions, with the kink gap closed.

Group s1-excursions, residual s1-excursions-r34 ("K3 margin"). This reproves the two directions of
K3 (`r2-g4-ledger-K3-margin-from-diameter-bound`) from the Jacobi split, and replaces the
smooth-fixed-pair turn convention by local maxima of R_max beyond the strict-pair section, so a
maximum of R_max that sits on a change of the nearest pair (a kink) is covered.

G = 1.  Masses m1, m2, m3 > 0, E = -e < 0, NOHIT(x, d): every gap is >= d > 0 for all t >= 0.
P = m1 m2 + m1 m3 + m2 m3.  For a nearest pair {i,j} at a time, far body k:

    M_p = m_i + m_j,  B_k = m_k M_p,  f = m_k M_p / M,  q = x_j - x_i,  r = |q|,
    Y = x_k - c_ij,  R = |Y|,  d_i = |Y + alpha q|,  d_j = |Y - beta q|,  u = E_pair - E.

R_max(t) = the largest of the three radii R_ij(t) = |x_k - c_ij| (k the third body).  B_min, B_max
are the least and greatest of the three B_k.  S1 = 8 P/e.

Joins made by reading (no program checks them; the .md derives each by hand):
  J-split   The Jacobi split E = E_pair + (f/2)|Y'|^2 - m_k(m_i/d_i + m_j/d_j), so
            u = m_k(m_i/d_i + m_j/d_j) - (f/2)|Y'|^2.                              (F1)
  J-tri     d_i, d_j lie in [R - r, R + r] (the pair centre is on the segment), and R <= diam.
            (F2, F4)
  J-rad     At a smooth turn R' = 0, R'' <= 0:  f h^2/R^3 <= B_k/(R - r)^2, so
            (f/2)|Y'|^2 <= B_k R/(2 (R - r)^2).                                    (K)
  J-sect    R >= S1 = 8 P/e and r = g <= P/e give r <= R/8, so R >= 8 r, R - r >= 7R/8.   (F3)
  J-kink    Beyond S1 the nearest pair is strict and locally constant, so R_max is smooth there
            and a local maximum of R_max beyond S1 is a smooth turn of the fixed nearest pair.
  J-turn    On an excursion (maximal interval with R_max > S1) the value of R_max is largest at a
            turn, and RETURN says every excursion beyond S1 ends in a turn (so the excursion has an
            interior maximum).  This is K3 join 4, corrected to R_max.
  J-def     The reading of NOHIT, excursion, turn and RETURN fixed in the .md, section 2.

WHAT THIS PROGRAM CHECKS (for every case, not samples): the scalar content of both directions.
Direction A: J-sect and (F1), (F2) with the radial bound (K) give u >= 104 B_k/(441 R) at a far
turn; a uniform bound R <= D_max then gives u >= 104 B_min/(441 D_max) = u_*.  Direction B: the
upper bound u <= B_k/(R - r) and r <= P/e turn u >= u_* into R <= P/e + B_max/u_*; the diameter is
at most R + P/e.  The kink step (J-kink) is the scalar fact r <= R/8 (the nearest pair is strict).

The only open inputs are the interfaces H (the uniform safe-prefix diameter bound, used only in
direction A) and RETURN (used only in direction B).  Neither is proved here.

Note on layout: chemlean's proof search is sensitive to the declaration order of the unknowns, so
each group of symbols is declared just before the theorem that first uses it, as in K3.
"""

from chemlean import *

# ---------------------------------------------------------------------------------------------
# Direction A: a diameter bound gives a common margin at every far turn.
# ---------------------------------------------------------------------------------------------
_B = unknown("B_k", "kg^2", above=0)  # B_k = m_k M_p
_R = unknown("R", "m", above=0)
_r = unknown("r", "m", above=0)
_pot = unknown("pot", "kg^2 m^-1", above=0)  # m_k(m_i/d_i + m_j/d_j)
_T = unknown("T_out", "kg^2 m^-1", above=0)  # (f/2)|Y'|^2
_u = unknown("u", "kg^2 m^-1")  # E_pair - E
_w = unknown("w", "m", above=0)  # R - r


@theorem
def a_far_turn_keeps_a_fixed_part_of_B_over_R():
    """At a far turn (R >= 8 r, r <= P/e <= R/8): pot >= B_k/(R + r) and
    T_out <= B_k R/(2 (R - r)^2) (F1, F2, K) give u = pot - T_out >= 104 B_k/(441 R)."""
    with given(
        _R >= 8 * _r,
        _R > _r,
        _w == _R - _r,
        _pot >= _B / (_R + _r),
        _T <= _B * _R / (2 * _w**2),
        _u == _pot - _T,
    ):
        a1 = show(_B / (_R + _r) >= 8 * _B / (9 * _R))
        a2 = show(_B * _R / (2 * _w**2) <= 32 * _B / (49 * _R))
        a3 = show(_u >= 104 * _B / (441 * _R))
    return a1 and a2 and a3


_D = unknown("D_max", "m", above=0)
_Bmin = unknown("B_min", "kg^2", above=0)
_ustar = unknown("u_star", "kg^2 m^-1", above=0)


@theorem
def a_diameter_bound_gives_the_common_margin():
    """B_k >= B_min, R <= D_max and u >= 104 B_k/(441 R) give u >= u_* = 104 B_min/(441 D_max) > 0.

    H enters here, and only here: H is "there is D_max < infinity with diam <= D_max on every safe
    prefix", so by R_max <= diam (F4) every far turn has R <= D_max.  No pair floor is used."""
    with given(
        _B >= _Bmin, _R <= _D, _u >= 104 * _B / (441 * _R), _ustar == 104 * _Bmin / (441 * _D)
    ):
        return show(_u >= _ustar)


# ---------------------------------------------------------------------------------------------
# Direction B: a common margin bounds every turn radius, and hence the diameter.
# ---------------------------------------------------------------------------------------------
_Bmax = unknown("B_max", "kg^2", above=0)
_g = unknown("g", "m", above=0)  # the least gap
_P = unknown("P", "kg^2", above=0)  # m1 m2 + m1 m3 + m2 m3
_e = unknown("e", "kg^2 m^-1", above=0)  # -E


@theorem
def a_common_margin_bounds_every_turn_radius():
    """u <= B_k/(R - r) (drop -(f/2)|Y'|^2 <= 0 and use d_i, d_j >= R - r, F5) with B_k <= B_max,
    u >= u_* and r = g <= P/e give R <= r + B_max/u_* <= P/e + B_max/u_*."""
    with given(
        _w == _R - _r,
        _B <= _Bmax,
        _u <= _B / _w,
        _u >= _ustar,
        _g * _e <= _P,
        _r == _g,
    ):
        a1 = show(_w <= _B / _u)
        a2 = show(_R <= _r + _Bmax / _ustar)
        a3 = show(_r <= _P / _e)
    return a1 and a2 and a3


_S = unknown("S", "m", above=0)
_dij = unknown("d_ij", "m", above=0)
_dik = unknown("d_ik", "m", above=0)
_djk = unknown("d_jk", "m", above=0)
_diam = unknown("diameter", "m", above=0)


@theorem
def a_radius_bound_gives_a_diameter_bound():
    """g <= P/e (confinement, sharp form), R <= S, and d_ik, d_jk <= R + g (triangle) give
    diam = max(d_ij, d_ik, d_jk) <= S + P/e, since d_ij = g <= P/e."""
    with given(
        _g <= _P / _e, _R <= _S, _dij == _g, _dik <= _R + _g, _djk <= _R + _g, _diam == _S + _P / _e
    ):
        return show(_dij <= _diam) and show(_dik <= _diam) and show(_djk <= _diam)


# ---------------------------------------------------------------------------------------------
# The kink step: beyond S1 the nearest pair is strict (so R_max is smooth and the corrections hold).
# ---------------------------------------------------------------------------------------------
_S1 = unknown("S1", "m", above=0)


@theorem
def beyond_the_section_the_nearest_pair_is_strict():
    """R >= S1 = 8 P/e and r = g <= P/e give r <= R/8, so R - r >= 7R/8 > R/8 >= r.

    The nearest pair is strict at that time.  By continuity of the gaps and of R, this holds on a
    neighbourhood, so the nearest pair is locally constant and R_max is smooth where R_max >= S1.
    This is the step that removes the kink case from K3: a local maximum of R_max beyond S1 is a
    smooth local maximum of the fixed nearest pair (J-kink)."""
    with given(_S1 == 8 * _P / _e, _R >= _S1, _g <= _P / _e, _r == _g, _e > 0, _P > 0):
        a1 = show(_r <= _R / 8)
        a2 = show(_R - _r >= 7 * _R / 8)
        a3 = show(_R - _r > _r)
    return a1 and a2 and a3


# ---------------------------------------------------------------------------------------------
# The assembly: the two directions and the kink step, given the interfaces H and RETURN.
# ---------------------------------------------------------------------------------------------
@theorem
def the_two_directions_up_to_the_interfaces():
    """Assemble.  Direction A: H (a uniform safe-prefix diameter bound D_max) gives u >= u_* at
    every far turn.  Direction B: RETURN (every excursion beyond S1 ends in a turn) with u >= u_*
    gives R_max(t) <= P/e + B_max/u_* for all t, hence diam(t) <= P/e + B_max/u_*.  The kink step
    shows the nearest pair is strict beyond S1.  Resting on H and RETURN, both named and not proved
    here."""
    return (
        a_far_turn_keeps_a_fixed_part_of_B_over_R()
        and a_diameter_bound_gives_the_common_margin()
        and a_common_margin_bounds_every_turn_radius()
        and a_radius_bound_gives_a_diameter_bound()
        and beyond_the_section_the_nearest_pair_is_strict()
    )
