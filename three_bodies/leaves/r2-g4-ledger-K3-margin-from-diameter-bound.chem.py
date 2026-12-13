"""Leaf r2-g4-ledger-K3-margin-from-diameter-bound: a diameter bound gives a margin, and back.

G = 1. Masses positive, E < 0, e = -E. Far body k, nearest pair {i, j} with gap r, M_p = m_i + m_j,
B = m_k M_p. At a turn of R (R' = 0, R'' <= 0), u = E_pair - E = potential(k) - T_out, where
potential(k) = m_k (m_i/d_i + m_j/d_j) and T_out = (f/2)|Y'|^2.

Joins made by reading (no program here checks them; the .md derives each by hand):
- The Jacobi split of the energy, so that u is the formula above.
- R'' = |Y'|^2/R + Yhat . Y'' at R' = 0, and f Y'' = F_k, so f |Y'|^2 / R <= B/(R - r)^2 at a turn.
- d_i, d_j lie in [R - r, R + r], and R <= the diameter.
Sources: none read. All by hand.
"""

from chemlean import *

_B = unknown("B", "kg^2", above=0)  # B = m_k M_p, so B/R is an energy in kg^2 m^-1
_R = unknown("R", "m", above=0)
_r = unknown("r", "m", above=0)
_pot = unknown("pot", "kg^2 m^-1", above=0)
_T = unknown("T_out", "kg^2 m^-1", above=0)
_u = unknown("u", "kg^2 m^-1")
_w = unknown("w", "m", above=0)


@theorem
def a_far_turn_keeps_a_fixed_part_of_B_over_R():
    """If R >= 8 r, pot >= B/(R+r) and T_out <= B R/(2 (R-r)^2), then u = pot - T_out >= 104 B/(441 R)."""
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
    """B >= B_min, R <= D_max, u >= 104 B/(441 R) give u >= 104 B_min/(441 D_max) =: u*. A common margin."""
    with given(
        _B >= _Bmin,
        _R <= _D,
        _u >= 104 * _B / (441 * _R),
        _ustar == 104 * _Bmin / (441 * _D),
    ):
        return show(_u >= _ustar)


_Bmax = unknown("B_max", "kg^2", above=0)
_Rmax = unknown("R_turn", "m", above=0)
_g = unknown("g", "m", above=0)
_P = unknown("P", "kg^2", above=0)
_e = unknown("e", "kg^2 m^-1", above=0)


@theorem
def a_common_margin_bounds_every_turn_radius():
    """u <= B/(R - r) (pot <= B/(R-r), T_out >= 0) and u >= u* give R <= r + B/u*, and r = g <= P/e."""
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
_dij, _dik, _djk = (unknown(n, "m", above=0) for n in ("dij", "dik", "djk"))
_c = unknown("c", "m", above=0)


@theorem
def a_radius_bound_gives_a_diameter_bound():
    """Confinement (b), sharp form: g <= P/e, R <= S, d_ik, d_jk <= R + g give diameter <= S + P/e."""
    with given(
        _g <= _P / _e, _R <= _S, _dij == _g, _dik <= _R + _g, _djk <= _R + _g, _c == _S + _P / _e
    ):
        return show(_dij <= _c) and show(_dik <= _c) and show(_djk <= _c)


@theorem
def the_whole_equivalence_up_to_the_named_joins():
    return (
        a_far_turn_keeps_a_fixed_part_of_B_over_R()
        and a_diameter_bound_gives_the_common_margin()
        and a_common_margin_bounds_every_turn_radius()
        and a_radius_bound_gives_a_diameter_bound()
    )
