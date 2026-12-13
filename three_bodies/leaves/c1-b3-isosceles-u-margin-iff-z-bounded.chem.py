"""Leaf c1-b3-isosceles-u-margin-iff-z-bounded.

Spatial isosceles class, G = 1: bodies 1 and 2 of mass m at (+-rho, z), body 3 of mass m3 at (0, 0, z3),
2 m z + m3 z3 = 0. Put zeta = z - z3 = (M/m3) z, M = 2 m + m3, r = |rho|, s = sqrt(r^2 + zeta^2) (the gap
from the pair to body 3), B = 2 m m3, f = 2 m m3 / M, Pi = m^2/2 + 2 m m3, c = 2 m r^2 theta' (conserved),
e = -E > 0. Then
    E = m r'^2 + c^2/(4 m r^2) + (f/2) zeta'^2 - m^2/(2 r) - B/s,     f zeta'' = -B zeta/s^3.

This program checks the algebra and the exact numbers. It does NOT check the dynamics. Joins by reading
(hand proofs in the .md, section numbers there):
- J1 the isosceles subspace is invariant and has these equations of motion (symmetry plus uniqueness; sec 1);
- J2 Lemma T, the turn dichotomy for zeta (sec 4): a monotone-on-a-component argument;
- J3 global existence of the flow when c != 0 (sec 2);
- J4 the identification of "turn" (K3: R' = 0, R'' <= 0) with zeta' = 0, zeta != 0 (sec 3).
No source was read for the mathematics. c1-b1 and c1-b2 do not exist in this worktree and were not used.
"""

from chemlean import *

_m = unknown("m", above=0)
_m3 = unknown("m3", above=0)
_M = unknown("M", above=0)
_f = unknown("f", above=0)
_B = unknown("B", above=0)
_Pi = unknown("Pi", above=0)
_e = unknown("e", above=0)
_r = unknown("r", above=0)
_s = unknown("s", above=0)
_z = unknown("zeta")
_Z = unknown("Z", above=0)  # |zeta|
_c2 = unknown("c2", above=0)  # c^2 > 0, so c != 0


# 1. Kinetic energy in the variable zeta -------------------------------------------------------------
_zp = unknown("zdot")
_z3p = unknown("z3dot")
_zetap = unknown("zetadot")


@theorem
def the_vertical_kinetic_energy_is_half_f_zeta_dot_squared():
    """z-kinetic = m z'^2 + (m3/2) z3'^2 with z3' = -(2 m/m3) z' and zeta' = z' - z3' equals (f/2) zeta'^2."""
    with given(_M == 2 * _m + _m3, _f == 2 * _m * _m3 / _M, _z3p == -2 * _m * _zp / _m3, _zetap == _zp - _z3p):
        a1 = show(_zetap == _zp * _M / _m3)
        a2 = show(_m * _zp**2 + _m3 * _z3p**2 / 2 == _m * _zp**2 * _M / _m3)
        a3 = show(_f * _zetap**2 / 2 == _m * _zp**2 * _M / _m3)
    return a1 and a2 and a3


# 2. The Hill barrier for r, from E and c alone ---------------------------------------------------
@theorem
def the_pair_radius_lies_between_the_roots_of_a_quadratic():
    """E >= c^2/(4 m r^2) - Pi/r (drop nonnegative kinetic terms, use s >= r) and E = -e give
    e r^2 - Pi r + c^2/(4m) <= 0, hence r <= Pi/e and r >= c^2/(4 m Pi)."""
    with given(_c2 / (4 * _m * _r**2) - _Pi / _r <= -_e):
        a1 = show(_e * _r**2 - _Pi * _r + _c2 / (4 * _m) <= 0)
        a2 = show(_r * _e <= _Pi)
        a3 = show(_c2 <= 4 * _m * _Pi * _r)
    return a1 and a2 and a3


_ep = unknown("e_prime", above=0)


@theorem
def when_body_3_is_far_the_pair_radius_is_at_most_m_squared_over_e():
    """If s >= S0 = 4 m m3/e then B/s <= e/2, so e' = e - B/s >= e/2 and, from
    c^2/(4 m r^2) - m^2/(2 r) <= -e', r <= m^2/(2 e') <= m^2/e. (B = 2 m m3.)"""
    with given(_B == 2 * _m * _m3, _s * _e >= 4 * _m * _m3, _ep == _e - _B / _s, _c2 / (4 * _m * _r**2) - _m**2 / (2 * _r) <= -_ep):
        a1 = show(_ep >= _e / 2)
        a2 = show(_r * _ep <= _m**2 / 2)
        a3 = show(_r * _e <= _m**2)
    return a1 and a2 and a3


# 2b. A Hill barrier that bounds s outright when E is low enough -------------------------------
_k = unknown("k", above=0)  # k = m^5/(4 c^2)


@theorem
def the_pair_energy_has_a_floor_set_by_c():
    """c^2/(4 m r^2) - m^2/(2 r) + m^5/(4 c^2) = (c^2 - m^3 r)^2/(4 m c^2 r^2) >= 0 (circular pair, r = c^2/m^3)."""
    with given(_k * 4 * _c2 == _m**5):
        a1 = show(_c2 / (4 * _m * _r**2) - _m**2 / (2 * _r) + _k >= 0)
    return a1


@theorem
def below_the_circular_pair_energy_the_gap_s_is_bounded_for_all_time():
    """E >= -k - B/s (drop kinetic terms, use the floor) gives B/s >= e - k. If e > k then s <= B/(e - k)."""
    with given(_e > _k, _B / _s >= _e - _k):
        return show(_s * (_e - _k) <= _B)


# 3. The margin at a turn is exact ---------------------------------------------------------------
_u = unknown("u")
_K = unknown("kin")  # (f/2) zeta'^2 at the turn


@theorem
def at_a_turn_of_zeta_the_margin_is_exactly_B_over_s():
    """u = B/s - (f/2) zeta'^2 (the Jacobi split, here exact) and zeta' = 0 at a turn give u = B/s > 0."""
    with given(_u == _B / _s - _K, _K == 0):
        return show(_u == _B / _s) and show(_u > 0)


@theorem
def the_gap_s_is_squeezed_between_Z_and_r_plus_Z():
    """s^2 = r^2 + Z^2, Z = |zeta| >= 0: Z <= s <= r + Z."""
    with given(_s**2 == _r**2 + _Z**2, example=[_s == 5, _r == 3, _Z == 4]):
        return show(_Z <= _s) and show(_s <= _r + _Z)


_rmax = unknown("r_max", above=0)


@theorem
def the_margin_at_a_turn_and_the_turn_height_bound_each_other():
    """With r <= r_max: B/(r_max + Z) <= u <= B/Z at a turn. So u >= u* > 0 iff Z <= B/u* (one way) and
    Z <= B/u*  implies  u >= B/(r_max + B/u*)  (the other)."""
    with given(_u == _B / _s, _Z <= _s, _s <= _r + _Z, _r <= _rmax, _Z > 0):
        a1 = show(_u <= _B / _Z)
        a2 = show(_u >= _B / (_rmax + _Z))
    return a1 and a2


_us = unknown("u_star", above=0)


@theorem
def a_uniform_margin_bounds_every_turn_height():
    """u >= u* > 0 and u = B/s, s >= Z give Z <= B/u*."""
    with given(_u == _B / _s, _u >= _us, _Z <= _s):
        return show(_Z * _us <= _B)


@theorem
def a_bound_on_turn_height_gives_a_uniform_margin():
    """Z <= Zbar and r <= r_max give u >= B/(r_max + Zbar) =: u*, with u* > 0."""
    _Zbar = unknown("Zbar", above=0)
    with given(_u == _B / _s, _s <= _r + _Z, _r <= _rmax, _Z <= _Zbar):
        return show(_u >= _B / (_rmax + _Zbar))


# 4. Far turns: the sign of zeta zeta'' and the nearest pair ---------------------------------------
_zpp = unknown("zetaddot")


@theorem
def every_stationary_point_of_zeta_off_the_plane_is_a_strict_apocentre_of_abs_zeta():
    """f zeta'' = -B zeta/s^3 gives zeta zeta'' = -(B/f) zeta^2/s^3 < 0 for zeta != 0. So R = |zeta| has
    R'' < 0 wherever R' = 0, R > 0: the pericentre case of K3 never occurs in this class."""
    with given(_f * _zpp * _s**3 == -_B * _z, _f > 0, _B > 0, _z != 0):
        return show(_z * _zpp * _f * _s**3 == -_B * _z**2) and show(_z**2 > 0)


_Pk = unknown("P_K3", above=0)  # m1 m2 + m1 m3 + m2 m3 = m^2 + 2 m m3


@theorem
def far_means_the_pair_12_is_nearest_and_R_is_at_least_8_r():
    """Pi <= P_K3, r <= Pi/e, Z >= 8 P_K3/e give Z >= 8 r and s > 2 r (so the nearest pair is {1,2}, gap 2r)."""
    with given(_Pi <= _Pk, _r * _e <= _Pi, _Z * _e >= 8 * _Pk, _s >= _Z):
        return show(_Z >= 8 * _r) and show(_s > 2 * _r)


_t = unknown("t_ratio", above=0)


@theorem
def the_exact_margin_beats_the_k3_constant():
    """At a far turn s^2 = r^2 + R^2 <= (65/64) R^2, so t = u R/B = R/s has t^2 >= 64/65; hence
    t >= 104/441 (the constant of K3). Here in fact u R/B >= 0.992."""
    with given(_t**2 >= exact("64/65")):
        return show(_t >= exact("104/441")) and show(_t >= exact("99/100"))


# 5. Escape is possible at E < 0: so the lemma needs RETURN ---------------------------------------
@theorem
def the_monotone_quantity_W_does_not_decrease_on_an_outward_leg():
    """W = (f/2) zeta'^2 - B/zeta, zeta > 0. W' = zeta'(f zeta'' + B/zeta^2) = zeta' B (1/zeta^2 - zeta/s^3) >= 0
    when zeta' > 0, because s >= zeta > 0 gives zeta/s^3 <= 1/zeta^2."""
    with given(_z > 0, _s >= _z, _B > 0):
        return show(_B * _z / _s**3 <= _B / _z**2)


# exact instance: m = m3 = 1, r = 1, theta' = 1/2, zeta0 = 20200/201, s0 = 20201/201, zeta'0 = 1/3
_m_ = 1
_m3_ = 1
_M_ = 2 * _m_ + _m3_
_f_ = exact("2") * _m_ * _m3_ / _M_
_B_ = 2 * _m_ * _m3_
_z0 = exact("20200/201")
_s0 = exact("20201/201")
_v0 = exact("1/3")
_th = exact("1/2")
_E0 = _m_ * _th**2 - exact("1/2") * _m_**2 - _B_ / _s0 + _f_ / 2 * _v0**2
_W0 = _f_ / 2 * _v0**2 - _B_ / _z0


@theorem
def an_exact_start_with_E_negative_c_nonzero_and_an_outward_leg_that_never_turns():
    """Start (r, theta', zeta, zeta') = (1, 1/2, 20200/201, 1/3), masses 1, 1, 1. s0^2 = 1 + zeta0^2 exactly.
    c = 2 m r^2 theta' = 1 != 0. E < 0. W0 > 0, so (with the W theorem and zeta' > 0 initially) zeta' stays
    >= sqrt(2 W0/f) > 0: zeta -> infinity with no turn. This orbit has diameter infinity and no turn at all."""
    return (
        _s0**2 == 1 + _z0**2
        and 2 * _m_ * _th == 1
        and _E0 < 0
        and _W0 > 0
        and _f_ == exact("2/3")
    )


@theorem
def hill_discriminant_holds_for_the_instance():
    """Pi^2 >= e c^2/m, the condition for the roots r_pm to be real (as it must, the start exists)."""
    _Pi_ = exact("1/2") * _m_**2 + 2 * _m_ * _m3_
    return _Pi_**2 >= -_E0 * 1 / _m_


# 6. The open core, named ----------------------------------------------------------------------
@theorem
def the_open_core_zeta_is_bounded_for_the_start():
    """sup_t |zeta(t)| < infinity for a given rational start (isosceles, E < 0, c != 0). Not shown here.
    By the iff of the .md it is the whole content of the u-margin in this class."""
    return sorry("sup_t |zeta| < infinity for the given start (an invariant circle of the section map, c1-b1/b2/b4)")


@theorem
def the_equivalence_up_to_the_named_joins():
    return (
        the_vertical_kinetic_energy_is_half_f_zeta_dot_squared()
        and the_pair_radius_lies_between_the_roots_of_a_quadratic()
        and when_body_3_is_far_the_pair_radius_is_at_most_m_squared_over_e()
        and the_pair_energy_has_a_floor_set_by_c()
        and below_the_circular_pair_energy_the_gap_s_is_bounded_for_all_time()
        and at_a_turn_of_zeta_the_margin_is_exactly_B_over_s()
        and a_uniform_margin_bounds_every_turn_height()
        and a_bound_on_turn_height_gives_a_uniform_margin()
        and every_stationary_point_of_zeta_off_the_plane_is_a_strict_apocentre_of_abs_zeta()
        and far_means_the_pair_12_is_nearest_and_R_is_at_least_8_r()
        and the_exact_margin_beats_the_k3_constant()
        and the_monotone_quantity_W_does_not_decrease_on_an_outward_leg()
        and an_exact_start_with_E_negative_c_nonzero_and_an_outward_leg_that_never_turns()
    )
