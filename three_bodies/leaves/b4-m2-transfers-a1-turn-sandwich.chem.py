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
  A2a the energy split assembles from the definitions: E = T + V, T = T_pair + motion,
      V = V_pair - G m_k(m_i/d_i + m_j/d_j), E_pair = T_pair + V_pair, V_pair = -G m_i m_j/r;
  A2  the margin is u = w - motion + tau, w = B_k/R (the algebra of `jacobi_split`);
  A3  the Lagrange identity |Y x Y'|^2 + (Y . Y')^2 = |Y|^2 |Y'|^2 (a polynomial identity);
  A4  at a turn (R' = 0, i.e. Y . Y' = 0) the motion is exactly f h^2 / (2 R^2);
  A5  the exact turn identity u = B_k/R - f h^2/(2R^2) + tau (combines A2 and A4);
  CS  |Y . q|^2 <= R^2 r^2, from Lagrange's identity as a sum of three squares; CS_bound
      derives the squared bound from it, so E1g/E2g use CS instead of assuming it;
  Ered  the SHARP second-order bound |1/d - 1/R + (v.Y)/R^3| <= |v|^2/(R - |v|)^3,
        for |v.Y| <= R |v| and |v| <= R/8: the tide remainder, proved directly for the
        reciprocal distance, with NO Taylor integral and NO integral-remainder rule;
  E1g, E2g  the two remainders e1, e2 of the tide, bounded at the two endpoints by the sharp
        form |e1| <= alpha^2 r^2/(R - alpha r)^3, |e2| <= beta^2 r^2/(R - beta r)^3;
  C   tau = B_k (beta e1 + alpha e2): the first-order tide terms cancel exactly;
  T1  the LITERAL parent bound |tau| <= G m_k n r^2/(R - rho r)^3, rho = max(alpha,beta):
        the sharp remainders are moved to the single cube (R - rho r)^3 by cube monotonicity
        and added;
  T_c  the coarser constant form |tau| <= B_k alpha beta r^2 C/R^3, C = 512/343, and
        D  hence |tau| <= w/100 at every turn with R >= 8 r;
  E1s the spin route: R >= 2 h^2/(G M) gives motion <= w/4;
  E2  the uniform sandwich 0.74 w <= u <= 1.01 w;
  Jh  R >= S1 = max(8 rho_fw, 2 C/K), C = 6 K rho_fw + jm^2, gives R >= 8 r and
        R >= 2 h^2/(G M);
  G   the sandwich holds at EVERY turn beyond S1: G derives the pointwise bounds
        motion <= w/4 and |tau| <= w/100 from E1s and D (not as givens) and then E2.

JOINS MADE BY READING (no program checks these; listed in the .md):
  J-frame  E, E_pair, T, V are the centre-of-mass-frame energies and potentials; d_i = |Y + alpha q|,
           d_j = |Y - beta q|, alpha = m_j/M_p, beta = m_i/M_p, q = x_j - x_i. A2a assembles the
           algebra and A1 checks the kinetic polynomial identity; the naming is the join.
  J-turn   a turn of the far body is a time with R' = 0 (R'' <= 0 is not used).
  J-lagrange  h = |Y x Y'|; the polynomial identity is A3, the cross-product definition is read.
  J-hyp    beyond S1 of fact_what_is_left the two turn hypotheses hold (re-derived in Jh).
  J-hyp-src  the constant S1 and the spin bound jm are those of fact_what_is_left.
  J-max    rho = max(alpha, beta) satisfies alpha <= rho, beta <= rho, rho <= 1 (T1 states it
           for any such rho; the two inequalities and rho <= 1 are the definition of the max).
No float is used in any claim.
"""

from fractions import Fraction as Q

from chemlean import *

C = Q(512, 343)  # (8/7)^3; the far constant of the coarse tide remainder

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
_pr = unknown("1/r", above=0)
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
_rho = unknown("rho_fw = a bound on r", above=0)
_rt = unknown("rho_T = max(alpha, beta)", above=0)
_jm2 = unknown("jm^2 >= h^2")
_K = unknown("K = G M", above=0)
_e1 = unknown("e1")
_e2 = unknown("e2")
_tide = unknown("tide = G m_k (m_i/d_i + m_j/d_j - M_p/R)")

# energy pieces for the checked assembly of the split
_kin = unknown("T = total kinetic energy")
_kinp = unknown("T_pair")
_pot = unknown("V = total potential energy")
_potp = unknown("V_pair")
_n = unknown("n = m_i m_j / M_p")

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
# A2a. jacobi_split's energy half, assembled from the definitions (checked algebra).
#      The one kinetic input T = T_pair + motion is the Jacobi split whose polynomial identity is A1.
# =========================================================================================================
@theorem
def A2a_the_energy_split_gives_the_margin():
    """E = T + V, T = T_pair + motion, V = V_pair - G m_k(m_i/d_i + m_j/d_j),
       E_pair = T_pair + V_pair, V_pair = -G m_i m_j/r, u = E_pair - E, B_k = G m_k M_p,
       w = B_k/R and tide = G m_k(m_i/d_i + m_j/d_j - M_p/R) give u = w - motion + tide."""
    with given(
        _etot == _kin + _pot,
        _kin == _kinp + _motion,
        _pot == _potp - _g * _m3 * (_m1 * _pi + _m2 * _pj),
        _ep == _kinp + _potp,
        _potp == -_g * _m1 * _m2 * _pr,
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
# CS. |Y . q|^2 <= |Y|^2 |q|^2, as a sum of three squares (Lagrange identity).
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


_cZ = unknown("CS_Z = |Y|^2", above=0)
_cQ = unknown("CS_Q = |q|^2", above=0)
_cS = unknown("CS_S = Y.q")


@theorem
def CS_supplies_the_squared_overlap_bound():
    """CS_Z = |Y|^2, CS_Q = |q|^2, CS_S = Y.q and the Lagrange identity give CS_S^2 <= CS_Z CS_Q."""
    identity = CS_the_overlap_of_Y_and_q_is_at_most_R_times_r()
    with given(
        _cZ == _y1**2 + _y2**2 + _y3**2,
        _cQ == _q1**2 + _q2**2 + _q3**2,
        _cS == _y1 * _q1 + _y2 * _q2 + _y3 * _q3,
    ):
        return identity and show(_cS**2 <= _cZ * _cQ,
                                 using=[CS_the_overlap_of_Y_and_q_is_at_most_R_times_r.where([])])


# =========================================================================================================
# Ered. The SHARP second-order bound for the reciprocal distance, proved directly.
#   | 1/d - 1/R + m/R^2 | <= rho^2 / (R - rho)^3,
#   with d = |Y + v| a positive unknown, d^2 = R^2 + 2 R m + rho^2, m = (v.Y)/R, rho = |v|,
#   for m^2 <= rho^2 (Cauchy-Schwarz, supplied by CS) and rho <= R/8.
#   Cleared, with s = R - rho:
#     up:  R^3 s^3 <= d ( s^3 (R^2 - m R) + rho^2 R^3 )
#     lo:  R^2 s^3 + d ( rho^2 R^2 - s^3 (R - m) ) >= 0
# =========================================================================================================
_Re = unknown("Re", above=0)
_rh = unknown("rho_v", above=0)
_me = unknown("m_v")
_de = unknown("d_v", above=0)
_di = unknown("d_i_v", above=0)
_dj = unknown("d_j_v", above=0)


@theorem
def Ered_up_the_reciprocal_distance_remainder_is_at_most():
    """m^2 <= rho^2, rho <= Re/8, d > 0, d^2 = Re^2 + 2 Re m + rho^2 give
       1/d - 1/Re + m/Re^2 <= rho^2/(Re - rho)^3."""
    s = _Re - _rh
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
            _Re**3 * s**3 <= _de * (s**3 * (_Re**2 - _me * _Re) + _rh**2 * _Re**3),
            using=[_de >= _Re + _me],
        )


@theorem
def Ered_lo_the_reciprocal_distance_remainder_is_at_least():
    """m^2 <= rho^2, rho <= Re/8, d > 0, d^2 = Re^2 + 2 Re m + rho^2 give
       1/d - 1/Re + m/Re^2 >= -rho^2/(Re - rho)^3."""
    s = _Re - _rh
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
            _Re**2 * s**3 + _de * (_rh**2 * _Re**2 - s**3 * (_Re - _me)) >= 0,
            using=[_de <= _Re + _rh],
        )


# =========================================================================================================
# E1g, E2g. The two sharp tide remainders, with a^2 <= R^2 r^2 DERIVED from CS.
#   e1 = 1/d_i - 1/R + alpha a / R^3,  e2 = 1/d_j - 1/R - beta a / R^3,  a = Y.q.
# =========================================================================================================
_a = unknown("a = Y . q")


@theorem
def E1g_the_first_remainder_is_at_most():
    """R > 0, r > 0, 0 <= alpha <= 1, a^2 <= R^2 r^2, r <= R/8, d_i > 0,
       d_i^2 = R^2 + 2 alpha a + alpha^2 r^2, 1/d_i = pi, 1/R = rr and
       e1 = (pi - rr) + alpha a/R^3 give |e1| <= alpha^2 r^2/(R - alpha r)^3."""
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
        _di > 0,
        _di**2 == _R**2 + 2 * _R * (_al * _a / _R) + (_al * _r) ** 2,
        _pi == 1 / _di,
        _rr == 1 / _R,
        _e1 == (_pi - _rr) + (_al * _a / _R) / _R**2,
        example=[_R == 10, _r == 1, _a == 10, _al == Q(1, 2), _di == Q(21, 2),
                 _pi == Q(2, 21), _rr == Q(1, 10), _e1 == Q(1, 4200)],
    ):
        up = show(
            _e1 <= (_al * _r) ** 2 / (_R - _al * _r) ** 3,
            using=[Ered_up_the_reciprocal_distance_remainder_is_at_most.where(
                [(_Re, _R), (_rh, _al * _r), (_me, _al * _a / _R), (_de, _di)])],
        )
        lo = show(
            _e1 >= -((_al * _r) ** 2 / (_R - _al * _r) ** 3),
            using=[Ered_lo_the_reciprocal_distance_remainder_is_at_least.where(
                [(_Re, _R), (_rh, _al * _r), (_me, _al * _a / _R), (_de, _di)])],
        )
        return parts and up and lo


@theorem
def E2g_the_second_remainder_is_at_most():
    """R > 0, r > 0, 0 <= beta <= 1, a^2 <= R^2 r^2, r <= R/8, d_j > 0,
       d_j^2 = R^2 - 2 beta a + beta^2 r^2, 1/d_j = pj, 1/R = rr and
       e2 = (pj - rr) - beta a/R^3 give |e2| <= beta^2 r^2/(R - beta r)^3."""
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
        _dj > 0,
        _dj**2 == _R**2 + 2 * _R * (-_be * _a / _R) + (_be * _r) ** 2,
        _pj == 1 / _dj,
        _rr == 1 / _R,
        _e2 == (_pj - _rr) - (_be * _a / _R) / _R**2,
        example=[_R == 10, _r == 1, _a == -10, _be == Q(1, 2), _dj == Q(21, 2),
                 _pj == Q(2, 21), _rr == Q(1, 10), _e2 == Q(1, 4200)],
    ):
        up = show(
            _e2 <= (_be * _r) ** 2 / (_R - _be * _r) ** 3,
            using=[Ered_up_the_reciprocal_distance_remainder_is_at_most.where(
                [(_Re, _R), (_rh, _be * _r), (_me, -_be * _a / _R), (_de, _dj)])],
        )
        lo = show(
            _e2 >= -((_be * _r) ** 2 / (_R - _be * _r) ** 3),
            using=[Ered_lo_the_reciprocal_distance_remainder_is_at_least.where(
                [(_Re, _R), (_rh, _be * _r), (_me, -_be * _a / _R), (_de, _dj)])],
        )
        return parts and up and lo


# =========================================================================================================
# Monotonicity. For 0 <= x <= rho and u = R - rho r > 0, the cube 1/(R - x r)^3 is at most 1/u^3.
# Written with the shift delta = (rho - x) r >= 0, so R - x r = u + delta.
# =========================================================================================================
_uR = unknown("u = R - rho_T r", above=0)
_dl = unknown("delta")


@theorem
def shift_cube_the_shift_cube_is_larger():
    """u >= 0 and delta >= 0 give u^3 <= (u + delta)^3."""
    with given(_uR >= 0, _dl >= 0):
        return show(_uR**3 <= (_uR + _dl) ** 3, using=[_dl, _uR])


@theorem
def shift_recip_the_shift_reciprocal_is_smaller():
    """u > 0 and delta >= 0 give 1/(u + delta)^3 <= 1/u^3."""
    parts = shift_cube_the_shift_cube_is_larger()
    with given(_uR >= 0, _dl >= 0):
        return parts and show(1 / (_uR + _dl) ** 3 <= 1 / _uR**3,
                              using=[shift_cube_the_shift_cube_is_larger.where([])])


@theorem
def mono_alpha_recip():
    """alpha <= rho_T, u = R - rho_T r > 0, r >= 0 give 1/(R - alpha r)^3 <= 1/u^3."""
    parts = shift_recip_the_shift_reciprocal_is_smaller()
    with given(
        _uR == _R - _rt * _r,
        _uR > 0,
        _R > 0,
        _r >= 0,
        _al >= 0,
        _al <= _rt,
    ):
        return parts and show(1 / (_R - _al * _r) ** 3 <= 1 / _uR**3,
                              using=[shift_recip_the_shift_reciprocal_is_smaller.where(
                                  [(_dl, (_rt - _al) * _r)])])


@theorem
def mono_alpha_scale():
    """alpha <= rho_T, u = R - rho_T r > 0, r >= 0 give
       alpha^2 r^2/(R - alpha r)^3 <= alpha^2 r^2/u^3."""
    parts = mono_alpha_recip()
    with given(
        _uR == _R - _rt * _r,
        _uR > 0,
        _R > 0,
        _r >= 0,
        _al >= 0,
        _al <= _rt,
    ):
        return parts and show(
            _al**2 * _r**2 / (_R - _al * _r) ** 3 <= _al**2 * _r**2 / _uR**3,
            using=[mono_alpha_recip.where([]), _al**2 * _r**2 >= 0],
        )


@theorem
def mono_beta_recip():
    """beta <= rho_T, u = R - rho_T r > 0, r >= 0 give 1/(R - beta r)^3 <= 1/u^3."""
    parts = shift_recip_the_shift_reciprocal_is_smaller()
    with given(
        _uR == _R - _rt * _r,
        _uR > 0,
        _R > 0,
        _r >= 0,
        _be >= 0,
        _be <= _rt,
    ):
        return parts and show(1 / (_R - _be * _r) ** 3 <= 1 / _uR**3,
                              using=[shift_recip_the_shift_reciprocal_is_smaller.where(
                                  [(_dl, (_rt - _be) * _r)])])


@theorem
def mono_beta_scale():
    """beta <= rho_T, u = R - rho_T r > 0, r >= 0 give
       beta^2 r^2/(R - beta r)^3 <= beta^2 r^2/u^3."""
    parts = mono_beta_recip()
    with given(
        _uR == _R - _rt * _r,
        _uR > 0,
        _R > 0,
        _r >= 0,
        _be >= 0,
        _be <= _rt,
    ):
        return parts and show(
            _be**2 * _r**2 / (_R - _be * _r) ** 3 <= _be**2 * _r**2 / _uR**3,
            using=[mono_beta_recip.where([]), _be**2 * _r**2 >= 0],
        )


# =========================================================================================================
# E1far, E2far. The two remainders over the single cube (R - rho_T r)^3.
# =========================================================================================================
@theorem
def E1far_up_the_first_remainder_over_the_single_cube():
    """The E1g hypotheses, alpha <= rho_T <= 1, u = R - rho_T r > 0 give
       e1 <= alpha^2 r^2/u^3."""
    parts = E1g_the_first_remainder_is_at_most() and mono_alpha_scale()
    with given(
        _R > 0,
        _r > 0,
        _al >= 0,
        _al <= 1,
        _al <= _rt,
        _rt <= 1,
        _cZ == _y1**2 + _y2**2 + _y3**2,
        _R**2 == _cZ,
        _cQ == _q1**2 + _q2**2 + _q3**2,
        _r**2 == _cQ,
        _cS == _y1 * _q1 + _y2 * _q2 + _y3 * _q3,
        _a == _cS,
        _r <= _R / 8,
        _di > 0,
        _di**2 == _R**2 + 2 * _R * (_al * _a / _R) + (_al * _r) ** 2,
        _pi == 1 / _di,
        _rr == 1 / _R,
        _e1 == (_pi - _rr) + (_al * _a / _R) / _R**2,
        _uR == _R - _rt * _r,
        _uR > 0,
        example=[_R == 10, _r == 1, _al == Q(1, 2), _rt == 1, _uR == 9,
                 _y1 == 10, _y2 == 0, _y3 == 0, _q1 == 1, _q2 == 0, _q3 == 0,
                 _cZ == 100, _cQ == 1, _cS == 10, _a == 10,
                 _di == Q(21, 2), _pi == Q(2, 21), _rr == Q(1, 10), _e1 == Q(1, 4200)],
    ):
        cs_here = CS_supplies_the_squared_overlap_bound.where(
            [(_cZ, _R**2), (_cQ, _r**2), (_cS, _a)])
        return parts and show(
            _e1 <= _al**2 * _r**2 / _uR**3,
            using=[cs_here, E1g_the_first_remainder_is_at_most.where([]), mono_alpha_scale.where([])],
        )


@theorem
def E1far_lo_the_first_remainder_over_the_single_cube():
    """The E1g hypotheses, alpha <= rho_T <= 1, u = R - rho_T r > 0 give
       e1 >= -alpha^2 r^2/u^3."""
    parts = E1g_the_first_remainder_is_at_most() and mono_alpha_scale()
    with given(
        _R > 0,
        _r > 0,
        _al >= 0,
        _al <= 1,
        _al <= _rt,
        _rt <= 1,
        _cZ == _y1**2 + _y2**2 + _y3**2,
        _R**2 == _cZ,
        _cQ == _q1**2 + _q2**2 + _q3**2,
        _r**2 == _cQ,
        _cS == _y1 * _q1 + _y2 * _q2 + _y3 * _q3,
        _a == _cS,
        _r <= _R / 8,
        _di > 0,
        _di**2 == _R**2 + 2 * _R * (_al * _a / _R) + (_al * _r) ** 2,
        _pi == 1 / _di,
        _rr == 1 / _R,
        _e1 == (_pi - _rr) + (_al * _a / _R) / _R**2,
        _uR == _R - _rt * _r,
        _uR > 0,
        example=[_R == 10, _r == 1, _al == Q(1, 2), _rt == 1, _uR == 9,
                 _y1 == 10, _y2 == 0, _y3 == 0, _q1 == 1, _q2 == 0, _q3 == 0,
                 _cZ == 100, _cQ == 1, _cS == 10, _a == 10,
                 _di == Q(21, 2), _pi == Q(2, 21), _rr == Q(1, 10), _e1 == Q(1, 4200)],
    ):
        cs_here = CS_supplies_the_squared_overlap_bound.where(
            [(_cZ, _R**2), (_cQ, _r**2), (_cS, _a)])
        return parts and show(
            _e1 >= -(_al**2 * _r**2 / _uR**3),
            using=[cs_here, E1g_the_first_remainder_is_at_most.where([]), mono_alpha_scale.where([])],
        )


@theorem
def E2far_up_the_second_remainder_over_the_single_cube():
    """The E2g hypotheses, beta <= rho_T <= 1, u = R - rho_T r > 0 give
       e2 <= beta^2 r^2/u^3."""
    parts = E2g_the_second_remainder_is_at_most() and mono_beta_scale()
    with given(
        _R > 0,
        _r > 0,
        _be >= 0,
        _be <= 1,
        _be <= _rt,
        _rt <= 1,
        _cZ == _y1**2 + _y2**2 + _y3**2,
        _R**2 == _cZ,
        _cQ == _q1**2 + _q2**2 + _q3**2,
        _r**2 == _cQ,
        _cS == _y1 * _q1 + _y2 * _q2 + _y3 * _q3,
        _a == _cS,
        _r <= _R / 8,
        _dj > 0,
        _dj**2 == _R**2 + 2 * _R * (-_be * _a / _R) + (_be * _r) ** 2,
        _pj == 1 / _dj,
        _rr == 1 / _R,
        _e2 == (_pj - _rr) - (_be * _a / _R) / _R**2,
        _uR == _R - _rt * _r,
        _uR > 0,
        example=[_R == 10, _r == 1, _be == Q(1, 2), _rt == 1, _uR == 9,
                 _y1 == 10, _y2 == 0, _y3 == 0, _q1 == -1, _q2 == 0, _q3 == 0,
                 _cZ == 100, _cQ == 1, _cS == -10, _a == -10,
                 _dj == Q(21, 2), _pj == Q(2, 21), _rr == Q(1, 10), _e2 == Q(1, 4200)],
    ):
        cs_here = CS_supplies_the_squared_overlap_bound.where(
            [(_cZ, _R**2), (_cQ, _r**2), (_cS, _a)])
        return parts and show(
            _e2 <= _be**2 * _r**2 / _uR**3,
            using=[cs_here, E2g_the_second_remainder_is_at_most.where([]), mono_beta_scale.where([])],
        )


@theorem
def E2far_lo_the_second_remainder_over_the_single_cube():
    """The E2g hypotheses, beta <= rho_T <= 1, u = R - rho_T r > 0 give
       e2 >= -beta^2 r^2/u^3."""
    parts = E2g_the_second_remainder_is_at_most() and mono_beta_scale()
    with given(
        _R > 0,
        _r > 0,
        _be >= 0,
        _be <= 1,
        _be <= _rt,
        _rt <= 1,
        _cZ == _y1**2 + _y2**2 + _y3**2,
        _R**2 == _cZ,
        _cQ == _q1**2 + _q2**2 + _q3**2,
        _r**2 == _cQ,
        _cS == _y1 * _q1 + _y2 * _q2 + _y3 * _q3,
        _a == _cS,
        _r <= _R / 8,
        _dj > 0,
        _dj**2 == _R**2 + 2 * _R * (-_be * _a / _R) + (_be * _r) ** 2,
        _pj == 1 / _dj,
        _rr == 1 / _R,
        _e2 == (_pj - _rr) - (_be * _a / _R) / _R**2,
        _uR == _R - _rt * _r,
        _uR > 0,
        example=[_R == 10, _r == 1, _be == Q(1, 2), _rt == 1, _uR == 9,
                 _y1 == 10, _y2 == 0, _y3 == 0, _q1 == -1, _q2 == 0, _q3 == 0,
                 _cZ == 100, _cQ == 1, _cS == -10, _a == -10,
                 _dj == Q(21, 2), _pj == Q(2, 21), _rr == Q(1, 10), _e2 == Q(1, 4200)],
    ):
        cs_here = CS_supplies_the_squared_overlap_bound.where(
            [(_cZ, _R**2), (_cQ, _r**2), (_cS, _a)])
        return parts and show(
            _e2 >= -(_be**2 * _r**2 / _uR**3),
            using=[cs_here, E2g_the_second_remainder_is_at_most.where([]), mono_beta_scale.where([])],
        )


# =========================================================================================================
# T1. The LITERAL parent bound: |tau| <= B_k alpha beta r^2 / (R - rho_T r)^3,
#     with B_k alpha beta = G m_k n, so |tau| <= G m_k n r^2/(R - rho_T r)^3.
# =========================================================================================================
@theorem
def T1_the_literal_tide_bound():
    """tau = B_k(beta e1 + alpha e2), |e1| <= alpha^2 r^2/u^3, |e2| <= beta^2 r^2/u^3,
       alpha + beta = 1, alpha, beta >= 0, u = R - rho_T r > 0 give
       |tau| <= B_k alpha beta r^2/u^3."""
    parts = (
        E1far_up_the_first_remainder_over_the_single_cube()
        and E1far_lo_the_first_remainder_over_the_single_cube()
        and E2far_up_the_second_remainder_over_the_single_cube()
        and E2far_lo_the_second_remainder_over_the_single_cube()
    )
    with given(
        _tau == _bk * (_be * _e1 + _al * _e2),
        _e1 <= _al**2 * _r**2 / _uR**3,
        _e1 >= -(_al**2 * _r**2 / _uR**3),
        _e2 <= _be**2 * _r**2 / _uR**3,
        _e2 >= -(_be**2 * _r**2 / _uR**3),
        _al + _be == 1,
        _al >= 0,
        _be >= 0,
        _bk > 0,
        _uR > 0,
    ):
        up = show(
            _tau <= _bk * _al * _be * _r**2 / _uR**3,
            using=[_bk * _be * (_al**2 * _r**2 - _e1 * _uR**3) >= 0,
                   _bk * _al * (_be**2 * _r**2 - _e2 * _uR**3) >= 0],
        )
        lo = show(
            _tau >= -(_bk * _al * _be * _r**2 / _uR**3),
            using=[_bk * _be * (_e1 * _uR**3 + _al**2 * _r**2) >= 0,
                   _bk * _al * (_e2 * _uR**3 + _be**2 * _r**2) >= 0],
        )
        return parts and up and lo


@theorem
def T1_mass_ratio_the_coefficient_is_G_m_k_n():
    """B_k = G m_k M_p, M_p = m_i + m_j, alpha = m_j/M_p, beta = m_i/M_p,
       n = m_i m_j/M_p give B_k alpha beta = G m_k n."""
    with given(
        _bk == _g * _m3 * _mp,
        _mp == _m1 + _m2,
        _al == _m2 / _mp,
        _be == _m1 / _mp,
        _n == _m1 * _m2 / _mp,
    ):
        return show(_bk * _al * _be == _g * _m3 * _n)


@theorem
def T1_literal_in_G_m_k_n():
    """|tau| <= B_k alpha beta r^2/u^3 and B_k alpha beta = G m_k n give
       |tau| <= G m_k n r^2/u^3. This is the parent bound T1, u = R - rho_T r."""
    parts = T1_the_literal_tide_bound() and T1_mass_ratio_the_coefficient_is_G_m_k_n()
    with given(
        _tau <= _bk * _al * _be * _r**2 / _uR**3,
        _tau >= -(_bk * _al * _be * _r**2 / _uR**3),
        _bk * _al * _be == _g * _m3 * _n,
        _uR > 0,
    ):
        return parts and show(_tau <= _g * _m3 * _n * _r**2 / _uR**3) and show(
            _tau >= -(_g * _m3 * _n * _r**2 / _uR**3))


# =========================================================================================================
# T_c. The coarser constant form |tau| <= B_k alpha beta r^2 C/R^3, C = 512/343.
# =========================================================================================================
@theorem
def T_c_the_coarse_tide_bound():
    """|tau| <= B_k alpha beta r^2/u^3, u = R - rho_T r, rho_T <= 1, r <= R/8, R > 0 give
       |tau| <= B_k alpha beta r^2 C/R^3, C = (8/7)^3."""
    parts = T1_the_literal_tide_bound()
    with given(
        _tau <= _bk * _al * _be * _r**2 / _uR**3,
        _tau >= -(_bk * _al * _be * _r**2 / _uR**3),
        _uR == _R - _rt * _r,
        _uR > 0,
        _rt <= 1,
        _r <= _R / 8,
        _R > 0,
        _r >= 0,
        example=[_R == 10, _r == 1, _rt == 1, _uR == 9, _tau == 0,
                 _bk == 1, _al == Q(1, 2), _be == Q(1, 2)],
    ):
        hints = [_uR >= 7 * _R / 8, (7 * _R / 8) ** 3 <= _uR**3, 1 / _uR**3 <= C / _R**3,
                 _al * _be >= 0, _r**2 >= 0, _bk >= 0]
        up = show(_tau <= _bk * _al * _be * _r**2 * C / _R**3, using=hints)
        lo = show(_tau >= -(_bk * _al * _be * _r**2 * C / _R**3), using=hints)
        return parts and up and lo


# =========================================================================================================
# D. The far value: |tau| <= w/100 at every turn with R >= 8 r.
# =========================================================================================================
@theorem
def D_the_far_tide_is_at_most_a_hundredth_of_w():
    """|tau| <= B_k alpha beta r^2 C/R^3, w = B_k/R, alpha + beta = 1, alpha, beta >= 0, r <= R/8
       give |tau| <= w/100.   (alpha beta <= 1/4, r^2/R^2 <= 1/64, C = 512/343, C/256 = 2/343 <= 1/100.)"""
    parts = T_c_the_coarse_tide_bound()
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
        example=[_R == 10, _r == 1, _al == Q(1, 2), _be == Q(1, 2), _bk == 1,
                 _w == Q(1, 10), _tau == 0],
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
        _h2 >= 0,
        _R > 0,
    ):
        return show(_motion <= _w / 4) and show(_motion >= 0)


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
# G. The uniform sandwich at EVERY turn beyond S1. The pointwise bounds motion <= w/4 and
#    |tau| <= w/100 are DERIVED here from E1s and D (the latter through the whole tide chain);
#    only the state and the turn hypotheses are given. All state data are unknowns, so the bound
#    is proved for every turn; Jh supplies the two turn hypotheses at every turn beyond S1.
# =========================================================================================================
@theorem
def G_the_sandwich_holds_at_every_turn_beyond_S1():
    """For every turn (R' = 0) with R beyond S1: 0.74 B_k/R <= u <= 1.01 B_k/R.

    The state (R, r, alpha, beta, a, d_i, d_j, ...) is an unknown, so the claim is for every turn.
    The two turn hypotheses R >= 8 r and R >= 2 h^2/(G M) are supplied at every turn beyond S1 by
    Jh. The literal tide bound T1, the coarse form T_c, the far value D and the spin bound E1s are
    chained here with `where`: each conclusion becomes a given for the next, so the pointwise
    bounds motion <= w/4 and |tau| <= w/100 are DERIVED, not assumed. Thus the sandwich is uniform
    over all turns, not merely at a fixed or sampled one."""
    parts = (
        A5_the_exact_turn_identity()
        and T1_the_literal_tide_bound()
        and T_c_the_coarse_tide_bound()
        and D_the_far_tide_is_at_most_a_hundredth_of_w()
        and E1s_at_a_turn_the_motion_is_at_most_a_quarter_of_w()
        and E2_the_uniform_sandwich()
        and E3_the_constants_are_0_74_and_1_01()
        and Jh_the_two_turn_hypotheses_hold_beyond_S1()
    )
    with given(
        _R > 0,
        _r > 0,
        _al >= 0,
        _be >= 0,
        _al + _be == 1,
        _al <= _rt,
        _be <= _rt,
        _rt <= 1,
        _r <= _R / 8,
        _cZ == _y1**2 + _y2**2 + _y3**2,
        _R**2 == _cZ,
        _cQ == _q1**2 + _q2**2 + _q3**2,
        _r**2 == _cQ,
        _cS == _y1 * _q1 + _y2 * _q2 + _y3 * _q3,
        _a == _cS,
        _di > 0,
        _di**2 == _R**2 + 2 * _R * (_al * _a / _R) + (_al * _r) ** 2,
        _dj > 0,
        _dj**2 == _R**2 + 2 * _R * (-_be * _a / _R) + (_be * _r) ** 2,
        _pi == 1 / _di,
        _pj == 1 / _dj,
        _rr == 1 / _R,
        _e1 == (_pi - _rr) + (_al * _a / _R) / _R**2,
        _e2 == (_pj - _rr) - (_be * _a / _R) / _R**2,
        _uR == _R - _rt * _r,
        _uR > 0,
        _tau == _bk * (_be * _e1 + _al * _e2),
        _u == _w - _f * _h2 / (2 * _R**2) + _tau,
        _motion == _f * _h2 / (2 * _R**2),
        _f * _gm == _bk,
        _w * _R == _bk,
        _R * _gm >= 2 * _h2,
        _h2 >= 0,
        _bk > 0,
        example=[_R == 10, _r == 1, _al == Q(1, 2), _be == Q(1, 2), _rt == 1, _uR == 9,
                 _y1 == 10, _y2 == 0, _y3 == 0, _q1 == 1, _q2 == 0, _q3 == 0,
                 _cZ == 100, _cQ == 1, _cS == 10, _a == 10,
                 _di == Q(21, 2), _dj == Q(19, 2),
                 _pi == Q(2, 21), _pj == Q(2, 19), _rr == Q(1, 10),
                 _e1 == Q(1, 4200), _e2 == Q(1, 3800), _tau == Q(1, 3990),
                 _u == Q(799601, 7980000), _motion == Q(1, 20000),
                 _f == 1, _gm == 1, _bk == 1, _w == Q(1, 10), _h2 == Q(1, 100)],
    ):
        chain = [
            E1far_up_the_first_remainder_over_the_single_cube.where([]),
            E1far_lo_the_first_remainder_over_the_single_cube.where([]),
            E2far_up_the_second_remainder_over_the_single_cube.where([]),
            E2far_lo_the_second_remainder_over_the_single_cube.where([]),
            T1_the_literal_tide_bound.where([]),
            T_c_the_coarse_tide_bound.where([]),
            D_the_far_tide_is_at_most_a_hundredth_of_w.where([]),
            E1s_at_a_turn_the_motion_is_at_most_a_quarter_of_w.where([]),
        ]
        return parts and show(_u >= 74 * _w / 100, using=chain) and show(
            _u <= 101 * _w / 100, using=chain)


@main
def run():
    print(
        "b4-m2-transfers-a1-turn-sandwich: exact turn identity and uniform sandwich checked; "
        "literal T1 (sharp denominator) proved; tide remainder direct (Ered), no sorry."
    )
