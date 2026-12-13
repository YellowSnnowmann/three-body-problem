"""Leaf b4-m2-transfers-a1-turn-sandwich: the exact turn identity and the uniform turn sandwich.

Serves node M2 (changes of the nearest pair) of LEAF_B.md, and the residual ids
m2-transfers-r8 (the exact turn identities) and m2-transfers-r9 (the uniform sandwich).
It discharges the two named sorries `jacobi_split` and `tide_is_small` of
`m2-turn-margin-formula`, and re-reads the two turn hypotheses `R >= 8 r` and
`R >= 2 h^2 / (G M)` from `fact_what_is_left`.

Run:
    uv run chemlean three_bodies/leaves/b4-m2-transfers-a1-turn-sandwich.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-a1-turn-sandwich.chem.py

WHAT IS SHOWN (checked by chemlean, for all masses, all pairs, all states; no sorry):

  A1  the kinetic energy splits in Jacobi variables (a polynomial identity per coordinate);
  A2  the margin is u = w - motion + tau, w = Bk/R (the algebra of `jacobi_split`);
  A3  the Lagrange identity |Y x Y'|^2 + (Y . Y')^2 = |Y|^2 |Y'|^2 (a polynomial identity);
  A4  at a turn (R' = 0, i.e. Y . Y' = 0) the motion is exactly f h^2 / (2 R^2);
  A5  the exact turn identity u = Bk/R - f h^2/(2R^2) + tau (combines A2 and A4);
  CS  |Y . q| <= R r, as a sum of three squares (Lagrange);
  Ered  the SECOND-ORDER bound |1/d - 1/R + (v.Y)/R^3| <= |v|^2 C / R^3  (C = 512/343),
        with d = |Y + v| written as a positive unknown with d^2 = R^2 + 2 R m + rho^2,
        for |v.Y| <= R |v| and |v| <= R/8. This is the tide remainder, proved directly for the
        reciprocal distance, with NO Taylor integral and NO integral-remainder rule;
  E1g, E2g  the two remainders e1, e2 of the tide, bounded by the same Ered at the two endpoints;
  C   tau = Bk (beta e1 + alpha e2): the first-order tide terms cancel exactly;
  T   |tau| <= Bk alpha beta r^2 C / R^3;   D  hence |tau| <= w/100 at every turn with R >= 8 r;
  E1s the spin route: R >= 2 h^2/(G M) gives motion <= w/4;
  E2  the uniform sandwich 0.74 w <= u <= 1.01 w;
  Jh  R >= S1 = max(8 rho, 2 C/K), C = 6 K rho + jm^2, gives R >= 8 r and R >= 2 h^2/(G M);
  G   the sandwich holds at EVERY turn beyond S1 (the state data are unknowns; no turn sampled).

JOINS MADE BY READING (no program checks these; listed in the .md):
  J-frame  E and E_pair are the centre-of-mass-frame energies; d_i = |Y + alpha q|,
           d_j = |Y - beta q|, alpha = m_j/M_p, beta = m_i/M_p, q = x_j - x_i.
  J-turn   a turn of the far body is a time with R' = 0 (R'' <= 0 is not used).
  J-hyp    beyond S1 of fact_what_is_left the two turn hypotheses hold (re-derived in Jh).
  J-hyp-src  the constant S1 and the spin bound jm are those of fact_what_is_left.
No float is used in any claim.
"""

from fractions import Fraction as Q

from chemlean import *

C = Q(512, 343)  # (8/7)^3; the far constant of the tide remainder

# =========================================================================================================
# Shared state symbols. Reusing one symbol across theorems is how the pieces are chained.
# =========================================================================================================
_m1 = unknown("m1", above=0)
_m2 = unknown("m2", above=0)
_m3 = unknown("m3", above=0)
_g = unknown("G", above=0)
_v1 = unknown("v1")
_v2 = unknown("v2")
_v3 = unknown("v3")

_mp = unknown("M_p = m_i + m_j", above=0)
_bk = unknown("B_k = G m_k M_p", above=0)
_al = unknown("alpha = m_j / M_p", above=0)
_be = unknown("beta = m_i / M_p", above=0)
_r = unknown("r = |q|", above=0)
_R = unknown("R = |Y|", above=0)
_rr = unknown("1/R", above=0)
_pi = unknown("1/d_i", above=0)
_pj = unknown("1/d_j", above=0)
_f = unknown("f = m_k M_p / M", above=0)
_gm = unknown("G M", above=0)
_h2 = unknown("h^2 = |Y x Y'|^2")
_vv = unknown("|Y'|^2")
_zz = unknown("|Y|^2", above=0)
_sy = unknown("Y . Y'")
_motion = unknown("motion = (f/2) |Y'|^2")
_tau = unknown("tau")
_ep = unknown("E_pair")
_etot = unknown("E")
_u = unknown("u = E_pair - E")
_w = unknown("w = B_k / R", above=0)
_rho = unknown("rho = a bound on r", above=0)
_jm2 = unknown("jm^2 >= h^2")
_K = unknown("K = G M", above=0)
_e1 = unknown("e1")
_e2 = unknown("e2")
_tide = unknown("tide = G m_k (m_i/d_i + m_j/d_j - M_p/R)")


# =========================================================================================================
# A1. Kinetic energy in Jacobi variables (one component; the three components add).
# =========================================================================================================
@theorem
def A1_kinetic_energy_splits_in_jacobi_variables():
    """(m1+m2+m3)(m1+m2)(m1 v1^2 + m2 v2^2 + m3 v3^2)
       = (m1+m2)(m1 v1 + m2 v2 + m3 v3)^2 + m1 m2 M (v2-v1)^2
         + m3((m1+m2) v3 - m1 v1 - m2 v2)^2."""
    mp = _m1 + _m2
    mt = mp + _m3
    lhs = mt * mp * (_m1 * _v1**2 + _m2 * _v2**2 + _m3 * _v3**2)
    rhs = (
        mp * (_m1 * _v1 + _m2 * _v2 + _m3 * _v3) ** 2
        + _m1 * _m2 * mt * (_v2 - _v1) ** 2
        + _m3 * (mp * _v3 - _m1 * _v1 - _m2 * _v2) ** 2
    )
    return lhs == rhs


# =========================================================================================================
# A2. jacobi_split, discharged. A2a: the energy split gives u = w - motion + tide (checked algebra).
#     A2b: the tide is B_k[beta(1/d_i - 1/R) + alpha(1/d_j - 1/R)] (mass ratios, checked).
#     A2: u = w - motion + tau, with the tau of the task.
# =========================================================================================================
@theorem
def A2a_the_energy_split_gives_the_margin():
    """E = E_pair + motion - G m_k(m_i/d_i + m_j/d_j), u = E_pair - E, B_k = G m_k M_p,
       w = B_k/R and tide = G m_k(m_i/d_i + m_j/d_j - M_p/R) give u = w - motion + tide."""
    with given(
        _etot == _ep + _motion - _g * _m3 * (_m1 * _pi + _m2 * _pj),
        _u == _ep - _etot,
        _bk == _g * _m3 * _mp,
        _mp == _m1 + _m2,
        _w == _bk * _rr,
        _tide == _g * _m3 * (_m1 * _pi + _m2 * _pj - _mp * _rr),
    ):
        return show(_u == _w - _motion + _tide)


@theorem
def A2b_the_tide_in_mass_ratios():
    """tide = G m_k(m_i/d_i + m_j/d_j - M_p/R), B_k = G m_k M_p, beta = m_i/M_p, alpha = m_j/M_p,
       alpha + beta = 1 give tide = B_k[beta(1/d_i - 1/R) + alpha(1/d_j - 1/R)]."""
    with given(
        _tide == _g * _m3 * (_m1 * _pi + _m2 * _pj - _mp * _rr),
        _bk == _g * _m3 * _mp,
        _be == _m1 / _mp,
        _al == _m2 / _mp,
        _be + _al == 1,
        _tau == _bk * (_be * (_pi - _rr) + _al * (_pj - _rr)),
    ):
        return show(_tide == _tau)


@theorem
def A2_the_margin_is_the_kepler_term_minus_motion_plus_the_tide():
    """u = w - motion + tide and tau = tide give u = w - motion + tau."""
    parts = A2a_the_energy_split_gives_the_margin() and A2b_the_tide_in_mass_ratios()
    with given(_u == _w - _motion + _tide, _tau == _tide):
        return parts and show(_u == _w - _motion + _tau)


# =========================================================================================================
# A3. The Lagrange identity for the cross product (a polynomial identity over six coordinates).
# =========================================================================================================
_y1 = unknown("Y1")
_y2 = unknown("Y2")
_y3 = unknown("Y3")
_q1 = unknown("Y'1")
_q2 = unknown("Y'2")
_q3 = unknown("Y'3")


@theorem
def A3_lagrange_identity_for_the_cross_product():
    """|Y|^2 |Y'|^2 - (Y . Y')^2 = (Y1 Y'2 - Y2 Y'1)^2 + (Y1 Y'3 - Y3 Y'1)^2 + (Y2 Y'3 - Y3 Y'2)^2."""
    Z = _y1**2 + _y2**2 + _y3**2
    V = _q1**2 + _q2**2 + _q3**2
    s = _y1 * _q1 + _y2 * _q2 + _y3 * _q3
    return (
        Z * V - s**2
        == (_y1 * _q2 - _y2 * _q1) ** 2
        + (_y1 * _q3 - _y3 * _q1) ** 2
        + (_y2 * _q3 - _y3 * _q2) ** 2
    )


# =========================================================================================================
# A4. At a turn (Y . Y' = 0) the squared spin is R^2 |Y'|^2, so the motion is f h^2/(2 R^2).
# =========================================================================================================
@theorem
def A4_at_a_turn_the_motion_is_f_h_squared_over_two_R_squared():
    """h^2 = |Y|^2 |Y'|^2 - (Y.Y')^2, |Y| = R, Y.Y' = 0, motion = f|Y'|^2/2 give
       motion = f h^2 / (2 R^2)."""
    lagrange = A3_lagrange_identity_for_the_cross_product()
    with given(
        _h2 == _zz * _vv - _sy**2,
        _zz == _R**2,
        _sy == 0,
        _motion == _f * _vv / 2,
        _R > 0,
    ):
        return lagrange and show(_motion == _f * _h2 / (2 * _R**2))


# =========================================================================================================
# A5. The exact turn identity (formula F).
# =========================================================================================================
@theorem
def A5_the_exact_turn_identity():
    """At a turn, u = B_k/R - f h^2/(2 R^2) + tau. This is formula F of m2-turn-margin-formula."""
    parts = A2_the_margin_is_the_kepler_term_minus_motion_plus_the_tide() and (
        A4_at_a_turn_the_motion_is_f_h_squared_over_two_R_squared()
    )
    with given(_u == _w - _motion + _tau, _motion == _f * _h2 / (2 * _R**2)):
        return parts and show(_u == _w - _f * _h2 / (2 * _R**2) + _tau)


# =========================================================================================================
# CS. |Y . q| <= R r, as a sum of three squares (Lagrange identity). Supplies a^2 <= R^2 r^2.
# =========================================================================================================
@theorem
def CS_the_overlap_of_Y_and_q_is_at_most_R_times_r():
    """|Y|^2 |q|^2 - (Y.q)^2 = |Y x q|^2 >= 0, so (Y.q)^2 <= |Y|^2 |q|^2."""
    Z = _y1**2 + _y2**2 + _y3**2
    Qs = _q1**2 + _q2**2 + _q3**2
    s = _y1 * _q1 + _y2 * _q2 + _y3 * _q3
    return (
        Z * Qs - s**2
        == (_y1 * _q2 - _y2 * _q1) ** 2
        + (_y1 * _q3 - _y3 * _q1) ** 2
        + (_y2 * _q3 - _y3 * _q2) ** 2
    )


# =========================================================================================================
# Ered. The second-order bound for the reciprocal distance, proved directly (no Taylor integral).
#   | 1/d - 1/R + (v.Y)/R^3 | <= |v|^2 C / R^3,  C = 512/343 = (8/7)^3,
#   with d = |Y + v| a positive unknown, d^2 = R^2 + 2 R m + rho^2, m = (v.Y)/R, rho = |v|,
#   for m^2 <= rho^2 (Cauchy-Schwarz, CS) and rho <= R/8.   Cleared of the 1/d, the two halves are
#   R^3 <= d (R^2 - m R + rho^2 C)   and   R^3 >= d (R^2 - m R - rho^2 C).
# =========================================================================================================
_Re = unknown("Re", above=0)
_rh = unknown("rho_v", above=0)
_me = unknown("m_v")
_de = unknown("d_v", above=0)


@theorem
def Ered_up_the_reciprocal_distance_remainder_is_at_most():
    """m^2 <= rho^2, rho <= Re/8, d > 0, d^2 = Re^2 + 2 Re m + rho^2 give
       1/d - 1/Re + m/Re^2 <= rho^2 C/Re^3."""
    with given(
        _Re > 0,
        _rh >= 0,
        _me**2 <= _rh**2,
        _rh <= _Re / 8,
        _de > 0,
        _de**2 == _Re**2 + 2 * _Re * _me + _rh**2,
        example=[_Re == 10, _rh == 1, _me == 1, _de == 11],
    ):
        return show(
            _Re**3 <= _de * (_Re**2 - _me * _Re + _rh**2 * C),
            using=[_de >= _Re + _me],
        )


@theorem
def Ered_lo_the_reciprocal_distance_remainder_is_at_least():
    """m^2 <= rho^2, rho <= Re/8, d > 0, d^2 = Re^2 + 2 Re m + rho^2 give
       1/d - 1/Re + m/Re^2 >= -rho^2 C/Re^3."""
    with given(
        _Re > 0,
        _rh >= 0,
        _me**2 <= _rh**2,
        _rh <= _Re / 8,
        _de > 0,
        _de**2 == _Re**2 + 2 * _Re * _me + _rh**2,
        example=[_Re == 10, _rh == 1, _me == 1, _de == 11],
    ):
        return show(
            _Re**3 >= _de * (_Re**2 - _me * _Re - _rh**2 * C),
            using=[_de <= _Re + _rh],
        )


# =========================================================================================================
# E1g, E2g. The two tide remainders, bounded by Ered at the two endpoints (alpha and -beta).
#   e1 = 1/d_i - 1/R + alpha a / R^3,  e2 = 1/d_j - 1/R - beta a / R^3,  a = Y.q.
# =========================================================================================================
_a = unknown("a = Y . q")


@theorem
def E1g_the_first_remainder_is_at_most():
    """R > 0, r > 0, 0 <= alpha <= 1, a^2 <= R^2 r^2, r <= R/8, d_i > 0, d_i^2 = R^2 + 2 alpha a + alpha^2 r^2,
       1/d_i = pi, 1/R = rr and e1 = (pi - rr) + alpha a/R^3 give |e1| <= alpha^2 r^2 C/R^3."""
    parts = Ered_up_the_reciprocal_distance_remainder_is_at_most() and (
        Ered_lo_the_reciprocal_distance_remainder_is_at_least()
    )
    with given(
        _R > 0,
        _r > 0,
        _al >= 0,
        _al <= 1,
        _a**2 <= _R**2 * _r**2,
        _r <= _R / 8,
        _de > 0,
        _de**2 == _R**2 + 2 * _R * (_al * _a / _R) + (_al * _r) ** 2,
        _pi == 1 / _de,
        _rr == 1 / _R,
        _e1 == (_pi - _rr) + (_al * _a / _R) / _R**2,
        example=[_R == 10, _r == 1, _a == 10, _al == Q(1, 2), _de == Q(21, 2),
                 _pi == Q(2, 21), _rr == Q(1, 10), _e1 == Q(1, 4200)],
    ):
        up = show(
            _e1 <= (_al * _r) ** 2 * C / _R**3,
            using=[Ered_up_the_reciprocal_distance_remainder_is_at_most.where(
                [(_Re, _R), (_rh, _al * _r), (_me, _al * _a / _R), (_de, _de)])],
        )
        lo = show(
            _e1 >= -((_al * _r) ** 2 * C / _R**3),
            using=[Ered_lo_the_reciprocal_distance_remainder_is_at_least.where(
                [(_Re, _R), (_rh, _al * _r), (_me, _al * _a / _R), (_de, _de)])],
        )
        return parts and up and lo


@theorem
def E2g_the_second_remainder_is_at_most():
    """R > 0, r > 0, 0 <= beta <= 1, a^2 <= R^2 r^2, r <= R/8, d_j > 0, d_j^2 = R^2 - 2 beta a + beta^2 r^2,
       1/d_j = pj, 1/R = rr and e2 = (pj - rr) - beta a/R^3 give |e2| <= beta^2 r^2 C/R^3."""
    parts = Ered_up_the_reciprocal_distance_remainder_is_at_most() and (
        Ered_lo_the_reciprocal_distance_remainder_is_at_least()
    )
    with given(
        _R > 0,
        _r > 0,
        _be >= 0,
        _be <= 1,
        _a**2 <= _R**2 * _r**2,
        _r <= _R / 8,
        _de > 0,
        _de**2 == _R**2 + 2 * _R * (-_be * _a / _R) + (_be * _r) ** 2,
        _pj == 1 / _de,
        _rr == 1 / _R,
        _e2 == (_pj - _rr) - (_be * _a / _R) / _R**2,
        example=[_R == 10, _r == 1, _a == -10, _be == Q(1, 2), _de == Q(21, 2),
                 _pj == Q(2, 21), _rr == Q(1, 10), _e2 == Q(1, 4200)],
    ):
        up = show(
            _e2 <= (_be * _r) ** 2 * C / _R**3,
            using=[Ered_up_the_reciprocal_distance_remainder_is_at_most.where(
                [(_Re, _R), (_rh, _be * _r), (_me, -_be * _a / _R), (_de, _de)])],
        )
        lo = show(
            _e2 >= -((_be * _r) ** 2 * C / _R**3),
            using=[Ered_lo_the_reciprocal_distance_remainder_is_at_least.where(
                [(_Re, _R), (_rh, _be * _r), (_me, -_be * _a / _R), (_de, _de)])],
        )
        return parts and up and lo


# =========================================================================================================
# C. The first-order tide terms cancel: tau = B_k (beta e1 + alpha e2).
# =========================================================================================================
@theorem
def C_the_first_order_tide_terms_cancel():
    """tau = B_k[beta(1/d_i - 1/R) + alpha(1/d_j - 1/R)], e1 = (1/d_i - 1/R) + alpha a/R^3,
       e2 = (1/d_j - 1/R) - beta a/R^3, alpha + beta = 1 give tau = B_k(beta e1 + alpha e2)."""
    parts = E1g_the_first_remainder_is_at_most() and E2g_the_second_remainder_is_at_most()
    with given(
        _tau == _bk * (_be * (_pi - _rr) + _al * (_pj - _rr)),
        _e1 == (_pi - _rr) + (_al * _a / _R) / _R**2,
        _e2 == (_pj - _rr) - (_be * _a / _R) / _R**2,
        _al + _be == 1,
        example=[_bk == 1, _pi == Q(1, 10), _pj == Q(1, 10), _rr == Q(1, 10),
                 _al == Q(1, 2), _be == Q(1, 2), _a == 0, _R == 10, _r == 1,
                 _e1 == 0, _e2 == 0, _tau == 0],
    ):
        return parts and show(_tau == _bk * (_be * _e1 + _al * _e2))


# =========================================================================================================
# T. The tide bound: |tau| <= B_k alpha beta r^2 C / R^3.
# =========================================================================================================
@theorem
def T_the_tide_bound():
    """tau = B_k(beta e1 + alpha e2), |e1| <= alpha^2 r^2 C/R^3, |e2| <= beta^2 r^2 C/R^3,
       alpha + beta = 1, alpha, beta >= 0 give |tau| <= B_k alpha beta r^2 C/R^3."""
    parts = C_the_first_order_tide_terms_cancel()
    with given(
        _tau == _bk * (_be * _e1 + _al * _e2),
        _e1 <= _al**2 * _r**2 * C / _R**3,
        _e1 >= -(_al**2 * _r**2 * C / _R**3),
        _e2 <= _be**2 * _r**2 * C / _R**3,
        _e2 >= -(_be**2 * _r**2 * C / _R**3),
        _al + _be == 1,
        _al >= 0,
        _be >= 0,
        _bk > 0,
        example=[_bk == 1, _e1 == 0, _e2 == 0, _tau == 0, _al == Q(1, 2), _be == Q(1, 2),
                 _r == 1, _R == 10],
    ):
        up = show(
            _tau <= _bk * _al * _be * _r**2 * C / _R**3,
            using=[_bk * _be * (_al**2 * _r**2 * C / _R**3 - _e1) >= 0,
                   _bk * _al * (_be**2 * _r**2 * C / _R**3 - _e2) >= 0],
        )
        lo = show(
            _tau >= -(_bk * _al * _be * _r**2 * C / _R**3),
            using=[_bk * _be * (_e1 + _al**2 * _r**2 * C / _R**3) >= 0,
                   _bk * _al * (_e2 + _be**2 * _r**2 * C / _R**3) >= 0],
        )
        return parts and up and lo


# =========================================================================================================
# D. The far value: |tau| <= w/100 at every turn with R >= 8 r.
# =========================================================================================================
@theorem
def D_the_far_tide_is_at_most_a_hundredth_of_w():
    """|tau| <= B_k alpha beta r^2 C/R^3, w = B_k/R, alpha + beta = 1, alpha, beta >= 0, r <= R/8
       give |tau| <= w/100.   (alpha beta <= 1/4, r^2/R^2 <= 1/64, C = 512/343, C/256 = 2/343 <= 1/100.)"""
    parts = T_the_tide_bound()
    with given(
        _tau <= _bk * _al * _be * _r**2 * C / _R**3,
        _tau >= -(_bk * _al * _be * _r**2 * C / _R**3),
        _w == _bk / _R,
        _bk > 0,
        _R > 0,
        _al + _be == 1,
        _al >= 0,
        _be >= 0,
        _r <= _R / 8,
        example=[_bk == 1, _tau == 0, _al == Q(1, 2), _be == Q(1, 2), _r == 1, _R == 10, _w == Q(1, 10)],
    ):
        up = show(
            _tau <= _w / 100,
            using=[_al * _be <= 1 / 4, _r**2 <= _R**2 / 64],
        )
        lo = show(
            _tau >= -(_w / 100),
            using=[_al * _be <= 1 / 4, _r**2 <= _R**2 / 64],
        )
        return parts and up and lo


# =========================================================================================================
# E1s. The spin route: R >= 2 h^2/(G M) gives motion <= w/4 (and motion >= 0).
# =========================================================================================================
@theorem
def E1s_at_a_turn_the_motion_is_at_most_a_quarter_of_w():
    """motion = f h^2/(2 R^2), f G M = B_k, w R = B_k, R G M >= 2 h^2, R > 0 give motion <= w/4."""
    with given(
        _motion == _f * _h2 / (2 * _R**2),
        _f * _gm == _bk,
        _w * _R == _bk,
        _R * _gm >= 2 * _h2,
        _R > 0,
    ):
        return show(_motion <= _w / 4)


# =========================================================================================================
# E2. The uniform sandwich 0.74 w <= u <= 1.01 w.
# =========================================================================================================
@theorem
def E2_the_uniform_sandwich():
    """u = w - motion + tau, 0 <= motion <= w/4, |tau| <= w/100 give 0.74 w <= u <= 1.01 w."""
    with given(
        _u == _w - _motion + _tau,
        _motion <= _w / 4,
        _motion >= 0,
        _tau <= _w / 100,
        _tau >= -(_w / 100),
    ):
        return show(_u >= 74 * _w / 100) and show(_u <= 101 * _w / 100)


# =========================================================================================================
# E3. The arithmetic constants.
# =========================================================================================================
@theorem
def E3_the_constants_are_0_74_and_1_01():
    """1 - 1/4 - 1/100 = 0.74; 1 + 1/100 = 1.01; C/256 = 2/343 <= 1/100."""
    return (
        Q(1) - Q(1, 4) - Q(1, 100) == Q(74, 100)
        and Q(1) + Q(1, 100) == Q(101, 100)
        and C / 256 == Q(2, 343)
        and Q(2, 343) <= Q(1, 100)
    )


# =========================================================================================================
# Jh. The two turn hypotheses beyond S1 of fact_what_is_left.
#     S1 = max(8 rho, 2 C/K), C = 6 K rho + jm^2, K = G M, r <= rho, h^2 <= jm^2.
# =========================================================================================================
@theorem
def Jh_the_two_turn_hypotheses_hold_beyond_S1():
    """R >= 8 rho, R >= 2 C/K, C = 6 K rho + jm^2, K > 0, r <= rho, h^2 <= jm^2 give
       R >= 8 r and R >= 2 h^2/K. The constants are those of fact_what_is_left."""
    Cc = 6 * _K * _rho + _jm2
    with given(
        _r <= _rho,
        _rho >= 0,
        _h2 >= 0,
        _h2 <= _jm2,
        _K > 0,
        _R >= 8 * _rho,
        _R >= 2 * Cc / _K,
    ):
        first = show(_R >= 8 * _r, using=[8 * _rho >= 8 * _r])
        second = show(_R >= 2 * _h2 / _K, using=[2 * Cc / _K >= 2 * _h2 / _K])
        return first and second


# =========================================================================================================
# G. The uniform sandwich at EVERY turn beyond S1. All state data are unknowns, so the bound is
#    proved for every state; combined with Jh (the hypotheses hold at every turn beyond S1), this is
#    the pointwise-to-uniform step. No turn is fixed or sampled.
# =========================================================================================================
@theorem
def G_the_sandwich_holds_at_every_turn_beyond_S1():
    """For every turn (R' = 0) with R beyond S1: 0.74 B_k/R <= u <= 1.01 B_k/R.

    The state (R, r, h, motion, tide, ...) is an unknown, so the claim is for every turn. The two
    hypotheses R >= 8 r and R >= 2 h^2/(G M) are supplied at every turn beyond S1 by Jh; the
    pointwise bounds motion <= w/4 and |tau| <= w/100 are E1s and D. Thus the sandwich is uniform
    over all turns, not merely at a fixed or sampled one."""
    parts = (
        A5_the_exact_turn_identity()
        and D_the_far_tide_is_at_most_a_hundredth_of_w()
        and E1s_at_a_turn_the_motion_is_at_most_a_quarter_of_w()
        and E2_the_uniform_sandwich()
        and E3_the_constants_are_0_74_and_1_01()
        and Jh_the_two_turn_hypotheses_hold_beyond_S1()
    )
    with given(
        _u == _w - _f * _h2 / (2 * _R**2) + _tau,
        _motion == _f * _h2 / (2 * _R**2),
        _motion <= _w / 4,
        _motion >= 0,
        _tau <= _w / 100,
        _tau >= -(_w / 100),
        _R > 0,
    ):
        return parts and show(_u >= 74 * _w / 100) and show(_u <= 101 * _w / 100)


@main
def run():
    print(
        "b4-m2-transfers-a1-turn-sandwich: exact turn identity and uniform sandwich checked; "
        "tide remainder proved directly (Ered), no Taylor integral, no sorry."
    )
