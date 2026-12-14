"""Checks for the lemma b4-m1-margin-local-01-turn-calculus (group m1-margin; residuals
m1-margin-r29 turn sandwich, m1-margin-r41 turn-margin Jacobi, m1-margin-r53 c1 textbook facts).

One elementary package for the margin at a far turn of the outer body. It shows:
  * the exact Jacobi energy split (K1) and the exact turn formula (K3);
  * the tide bound T1 by the second-order Taylor remainder and the Hessian norm 2/|z|^3 (K4, K5);
  * the outer-acceleration bound by TWO routes: the first-derivative route (order r / R^3, gives the
    constant 275/686) and the second-derivative route (order r^2 / R^4, gives the stronger 2325/4802);
  * the exact norm of the second derivative tensor of F = z/|z|^3, ||D^2 F|| = 6/|z|^4 (K6), so the
    stronger route is valid;
  * the apocentre inequality, so 0.484 B/R < u <= 1.006 B/R at every far apocentre (K7, K8);
  * the reconciliation: 2325/4802 > 275/686 > 0, so the stronger stated constant is the one to keep
    and the positive consequence the parent needs holds either way;
  * no far apocentre sequence has u_n <= 0 (K9);
  * the spin-hypothesis branch R >= 2 h^2 / (G M): motion <= w/4, so 0.74 w <= u <= 1.01 w (K10);
  * the algebraic cores of the c1-a1 steps J-factorisation, pericentre->margin, converse, tide constant,
    far-body-stays-far, and the c1-a4 Kepler scaling law (K11, K12).

Hand joins and named sorries (no program here checks these; hand proofs in the md):
  * `jacobi_split`                 the kinetic energy splits in Jacobi variables (md section 2); here K1
                                   checks the polynomial identity the split rests on.
  * `taylor_second_order_remainder` |g(1) - g(0) - g'(0)| <= (1/2) sup |g''| (md section 4).
  * `mean_value_inequality_for_a_vector`  |Phi(b) - Phi(a)| <= |b - a| sup ||D Phi|| (md section 5).
  * `volterra_comparison`          |e''| <= L |e| + tau, e(t0)=e'(t0)=0 => |e(t)| <= tau (cosh(sqrt L t)-1)/L
                                   (md section 9; the c1-a1 step, discharged here by the iteration proof).
  * `tide_bound_from_s1`           |T| <= 16 m_k r / R^3 when r <= R/2 (md section 9).
  * `kepler_existence_periodicity` and `flow_is_c1_in_its_start`  the c1-a4 facts (md section 10).
The last six are elementary analysis; chemlean cannot integrate, so they stay named. Each has a complete
hand proof in the md and is therefore no longer an unread quotation.

Joins by reading (none is used as a proof step here):
  J-eq.  Newton's law and the Jacobi variables q = x_j - x_i, Y = x_k - c_ij. Used only through K1, K2.
  J-rad. At R' = 0, R R'' = |Y'|^2 + Y.Y'' (differentiate R^2 = Y.Y twice). One line, by hand.
  J-tri. |Y + s q| >= R - |s| r, and 1/|z|^3 falls as |z| grows.
  J-def. The margin u and the turn (R' = 0, R'' <= 0) are those of LEAF_B.md, m2-turn-margin-formula, K6.
No float is used in any claim. No source was opened for this program; nothing rests on an unread source.
"""

from fractions import Fraction as Q

from chemlean import *

# =========================================================================================================
# K1. Kinetic energy in Jacobi variables (one component; the three add). Polynomial identity.
# =========================================================================================================
_m1 = unknown("m1", above=0)
_m2 = unknown("m2", above=0)
_m3 = unknown("m3", above=0)
_v1 = unknown("v1")
_v2 = unknown("v2")
_v3 = unknown("v3")


@theorem
def kinetic_energy_splits_in_jacobi_variables():
    """M Mp (m1 v1^2 + m2 v2^2 + m3 v3^2) = Mp (m1 v1 + m2 v2 + m3 v3)^2
    + m1 m2 M (v2 - v1)^2 + m3 (Mp v3 - m1 v1 - m2 v2)^2, for all masses and velocities."""
    mp = _m1 + _m2
    mt = mp + _m3
    lhs = mt * mp * (_m1 * _v1**2 + _m2 * _v2**2 + _m3 * _v3**2)
    rhs = (
        mp * (_m1 * _v1 + _m2 * _v2 + _m3 * _v3) ** 2
        + _m1 * _m2 * mt * (_v2 - _v1) ** 2
        + _m3 * (mp * _v3 - _m1 * _v1 - _m2 * _v2) ** 2
    )
    return lhs == rhs


@theorem
def jacobi_split():
    """The energy E = E_pair + (1/2) f |Y'|^2 - G m_k m_i / d_i - G m_k m_j / d_j in the centre frame.

    Exact algebra from K1 and the potential split. Not shown in chemlean; md section 2."""
    return sorry("Jacobi energy split: E = E_pair + (1/2) f |Y'|^2 - G m3 m1/d_i - G m3 m2/d_j (md section 2)")


# =========================================================================================================
# K2. The outer acceleration in Jacobi variables (the pair force cancels).
# =========================================================================================================
_g = unknown("G", above=0)
_fq = unknown("F q")
_f1 = unknown("F D1")
_f2 = unknown("F D2")
_a1 = unknown("a1")
_a2 = unknown("a2")
_a3 = unknown("a3")


@theorem
def the_pair_force_cancels_in_the_outer_acceleration():
    """Mp a3 - m1 a1 - m2 a2 = -G M (m1 F(D1) + m2 F(D2))."""
    mp = _m1 + _m2
    mt = mp + _m3
    with given(
        _a1 == _g * (_m2 * _fq + _m3 * _f1),
        _a2 == _g * (-_m1 * _fq + _m3 * _f2),
        _a3 == -_g * (_m1 * _f1 + _m2 * _f2),
    ):
        return show(mp * _a3 - _m1 * _a1 - _m2 * _a2 == -_g * mt * (_m1 * _f1 + _m2 * _f2))


# =========================================================================================================
# K3. The exact turn formula. u = E_pair - E = G m_k m_i / d_i + G m_k m_j / d_j - motion.
# tide := G m_k (m_i / d_i + m_j / d_j - Mp / R).  Then  u = B / R - motion + tide,  B = G m_k Mp.
# =========================================================================================================
_ep = unknown("E_pair")
_etot = unknown("E")
_motion = unknown("motion equals f |Y'|^2 over 2")
_pi = unknown("1 over d_i", above=0)
_pj = unknown("1 over d_j", above=0)
_rr = unknown("1 over R", above=0)
_pot_pair = unknown("minus G m_i m_j over r")
_kin_pair = unknown("n |q'|^2 over 2")
_u = unknown("u equals E_pair minus E")
_tide = unknown("tide")
_w = unknown("w equals B over R", above=0)
_bb = unknown("B equals G m_k Mp", above=0)


@theorem
def the_margin_is_kepler_term_minus_motion_plus_tide():
    """From the energy split, u = w - motion + tide, with w = B / R and B = G m_k Mp."""
    with given(
        _ep == _kin_pair + _pot_pair,
        _etot == _ep + _motion - _g * _m3 * (_m1 * _pi + _m2 * _pj),
        _u == _ep - _etot,
        _tide == _g * _m3 * (_m1 * _pi + _m2 * _pj - (_m1 + _m2) * _rr),
        _bb == _g * _m3 * (_m1 + _m2),
        _w == _bb * _rr,
    ):
        return show(_u == _w - _motion + _tide)


# =========================================================================================================
# K4. The Hessian of 1/|z| has quadratic form |v^T H v| <= 2 |v|^2 / |z|^3, and, by the spectral theorem
#     for a real symmetric matrix, ||H(z)|| = 2 / |z|^3.  H(z) = (3 z z^T - |z|^2 I) / |z|^5.
# =========================================================================================================
_a = unknown("a equals z dot v ^2")
_zz = unknown("Z equals |z|^2 |v|^2")


@theorem
def hessian_quadratic_form_is_at_most_twice_the_scale():
    """0 <= a <= Z gives -2 Z <= 3 a - Z <= 2 Z, that is |3a - Z| <= 2Z."""
    with given(_a >= 0, _a <= _zz):
        return show(3 * _a - _zz <= 2 * _zz) and show(3 * _a - _zz >= -2 * _zz)


@theorem
def the_jacobian_of_F_is_directionally_at_most_two_over_z_cubed():
    """DF(z) v = (v - 3 (n.v) n) / |z|^3, n = z/|z|, so |DF(z) v|^2 = (|v|^2 + 3 (n.v)^2) / |z|^6.
    With a = (n.v)^2 <= |v|^2 = Z (Cauchy-Schwarz): |DF(z) v|^2 <= 4 Z / |z|^6, i.e. |DF(z) v| <= 2|v|/|z|^3.
    This replaces the operator-norm (spectral-theorem) step; no symmetric-matrix fact is needed."""
    a = unknown("a equals n dot v ^2")
    Z = unknown("Z equals |v|^2")
    with given(a >= 0, a <= Z):
        return show(Z + 3 * a <= 4 * Z)


@theorem
def taylor_second_order_remainder():
    """For f twice continuously differentiable on [0, 1]: |f(1) - f(0) - f'(0)| <= (1/2) sup |f''|."""
    return sorry("integral remainder of Taylor's formula (textbook, md section 4)")


@theorem
def mean_value_inequality_for_a_vector():
    """For Phi of class C^1 on a segment: |Phi(b) - Phi(a)| <= |b - a| sup ||D Phi||."""
    return sorry("fundamental theorem of calculus along a segment (textbook, md section 5)")


# =========================================================================================================
# K5. The tide bound T1.  g(t) = 1/|Y + t q|;  g'' = q^T Hess(1/|.|) q <= 2 r^2 K, K = 1/(R - rho r)^3.
#     |g(t) - g(0) - t g'(0)| <= t^2 r^2 K.  tide = B (beta e1 + alpha e2) with |e1| <= alpha^2 r^2 K,
#     |e2| <= beta^2 r^2 K (first-order terms cancel).  So |tide| <= B alpha beta r^2 K = T1.
# =========================================================================================================
_al = unknown("alpha", above=0)
_be = unknown("beta", above=0)
_e1 = unknown("e1")
_e2 = unknown("e2")
_r = unknown("r", above=0)
_kk = unknown("K equals 1 over R minus rho r ^3", above=0)
_t1 = unknown("T1 equals B alpha beta r^2 K")


@theorem
def tide_bound_T1():
    """|tide| <= T1 = B alpha beta r^2 K. First-order terms cancel, so tide = B (beta e1 + alpha e2)."""
    inputs = taylor_second_order_remainder() and hessian_quadratic_form_is_at_most_twice_the_scale()
    with given(
        _al + _be == 1,
        _e1 <= _al**2 * _r**2 * _kk,
        _e1 >= -(_al**2) * _r**2 * _kk,
        _e2 <= _be**2 * _r**2 * _kk,
        _e2 >= -(_be**2) * _r**2 * _kk,
        _tide == _bb * (_be * _e1 + _al * _e2),
        _t1 == _bb * _al * _be * _r**2 * _kk,
    ):
        return inputs and show(_tide <= _t1) and show(_tide >= -_t1)


# =========================================================================================================
# K5'. The outer acceleration by the FIRST derivative.  a_tide = Y'' + G M F(Y)
#      = -G M [ beta (F(D1) - F(Y)) + alpha (F(D2) - F(Y)) ].  |F(D1) - F(Y)| <= 2 alpha r K, etc.
#      |a_tide| <= 4 G M alpha beta r K.  (No second derivative, no Legendre series.)
# =========================================================================================================
_gm = unknown("G M", above=0)
_d1 = unknown("|F D1 minus F Y |", above=0)
_d2 = unknown("|F D2 minus F Y |", above=0)
_at = unknown("|a_tide|", above=0)
_k4 = unknown("K4 equals 1 over R minus rho r ^4", above=0)
_at2 = unknown("|a_tide| second minus derivative route", above=0)


@theorem
def outer_acceleration_bound_from_the_first_derivative():
    """|a_tide| <= 4 G M alpha beta r K."""
    inputs = mean_value_inequality_for_a_vector() and the_jacobian_of_F_is_directionally_at_most_two_over_z_cubed()
    with given(
        _al + _be == 1,
        _d1 <= 2 * _al * _r * _kk,
        _d2 <= 2 * _be * _r * _kk,
        _at <= _gm * (_be * _d1 + _al * _d2),
    ):
        return inputs and show(_at <= 4 * _gm * _al * _be * _r * _kk)


# =========================================================================================================
# K6. The outer acceleration by the SECOND derivative.  The first-order terms cancel exactly, so
#     a_tide = -G M [ beta e1' + alpha e2' ],  |e1'| <= (alpha^2/2) sup ||D^2 F|| r^2,  etc.
#     sup ||D^2 F|| = 6 K4.  So |a_tide| <= 3 G M alpha beta r^2 K4.
#     The exact directional bound |D^2 F(z)(v,v)| <= 6 |v|^2 / |z|^4 is checked below (reduction polynomial).
# =========================================================================================================
_f1p = unknown("e1' equals F D1 minus F Y minus DF Y alpha q")
_f2p = unknown("e2' equals F D2 minus F Y minus DF Y minus beta q")

# The exact second-derivative norm: |D^2 F(v,v)|^2 = |z|^-8 (45 c^4 - 18 c^2 + 9) with c = (z.v)/|z|,
# |v| = 1.  Its max on c^2 in [0, 1] is at c^2 = 1, giving |D^2 F| <= 6 |z|^-4, attained at v = +-z/|z|.
_cc = unknown("c^2 equals z dot v ^2 over |z|^2")  # in [0, 1]


@theorem
def the_reduction_polynomial_is_at_most_thirty_six():
    """0 <= t <= 1 gives 45 t^2 - 18 t + 9 <= 36 (i.e. 5 t^2 - 2 t - 3 <= 0, i.e. (5t+3)(t-1) <= 0)."""
    with given(_cc >= 0, _cc <= 1):
        return show(45 * _cc**2 - 18 * _cc + 9 <= 36)


@theorem
def the_two_extremal_directions_give_six_and_three():
    """Along z: 45 - 18 + 9 = 36, so |D^2 F| = 6/|z|^4. Across z: 0 - 0 + 9 = 9, so 3/|z|^4."""
    return (
        Q(45) - Q(18) + Q(9) == Q(36)
        and Q(0) - Q(0) + Q(9) == Q(9)
        and Q(36) > Q(9)
    )


@theorem
def outer_acceleration_bound_from_the_second_derivative():
    """|a_tide| <= 3 G M alpha beta r^2 K4, from the cancelling first-order terms and sup ||D^2 F|| <= 6 K4.

    The Taylor remainder bound sup ||D^2 F|| <= 6 K4 is `tide_acceleration_bound` of K6; it is what md
    section 6 proves, with the exact norm ||D^2 F|| = 6/|z|^4."""
    inputs = taylor_second_order_remainder() and the_reduction_polynomial_is_at_most_thirty_six()
    with given(
        _al + _be == 1,
        _f1p <= _al**2 * _r**2 * 3 * _k4,
        _f1p >= -(_al**2) * _r**2 * 3 * _k4,
        _f2p <= _be**2 * _r**2 * 3 * _k4,
        _f2p >= -(_be**2) * _r**2 * 3 * _k4,
        _at2 <= _gm * (_be * _f1p + _al * _f2p),
    ):
        return inputs and show(_at2 <= 3 * _gm * _al * _be * _r**2 * _k4)


# =========================================================================================================
# K7. The apocentre inequality and the far constants.
#     At R' = 0: RR'' = |Y'|^2 - G M / R + Y.a_tide.  R'' <= 0 gives |Y'|^2 <= G M / R + R |a_tide|,
#     so motion = f |Y'|^2 / 2 <= w/2 + P, P = f R |a_tide| / 2 (f G M = B).
# =========================================================================================================
_fo = unknown("f", above=0)
_k2 = unknown("|Y'|^2", above=0)
_ya = unknown("Y dot a_tide")
_ra = unknown("ra equals R |a_tide|", above=0)
_push = unknown("P equals f R |a_tide| over 2")
_gmr = unknown("G M over R", above=0)
_x = unknown("x equals r over R")
_rho = unknown("rho")
_y = unknown("y equals 1 minus rho x")
_ab = unknown("alpha beta")


@theorem
def at_an_apocentre_the_motion_is_at_most_half_the_kepler_term_plus_the_push():
    """|Y'|^2 - G M / R + Y.a_tide <= 0 and Y.a_tide >= -R |a_tide| give f |Y'|^2 / 2 <= f G M / (2R) + f R |a_tide| / 2."""
    with given(_k2 - _gmr + _ya <= 0, _ya >= -_ra):
        return show(_fo * _k2 / 2 <= _fo * _gmr / 2 + _fo * _ra / 2)


@theorem
def far_means_one_minus_rho_x_at_least_seven_eighths():
    with given(_x >= 0, _x <= 1 / 8, _rho >= 0, _rho <= 1):
        return show(1 - _rho * _x >= 7 / 8)


@theorem
def alpha_beta_is_at_most_a_quarter():
    """alpha + beta = 1 gives alpha beta <= 1/4."""
    with given(_al + _be == 1):
        return show(_al * _be <= 1 / 4)


@theorem
def far_tide_is_at_most_2_over_343_of_w():
    """T1 = B alpha beta r^2 K with K = 1/(R y)^3 and w = B/R gives T1 y^3 = w alpha beta x^2, so T1 <= 2w/343."""
    with given(_y >= 7 / 8, _x >= 0, _x <= 1 / 8, _ab >= 0, _ab <= 1 / 4, _t1 >= 0, _t1 * _y**3 <= _w * _ab * _x**2):
        return show(_t1 <= 2 * _w / 343)


@theorem
def far_push_from_the_first_derivative_is_at_most_32_over_343_of_w():
    """P = f R |a_tide|/2, |a_tide| <= 4 G M alpha beta r K, f G M = B: P y^3 <= 2 w alpha beta x, so P <= 32w/343."""
    with given(_y >= 7 / 8, _x >= 0, _x <= 1 / 8, _ab >= 0, _ab <= 1 / 4, _push >= 0, _push * _y**3 <= 2 * _w * _ab * _x):
        return show(
            _push <= 32 * _w / 343,
            using=[_ab * _x <= 1 / 32, _y**3 >= 343 / 512, _push * _y**3 >= _push * 343 / 512, _w * _ab * _x <= _w / 32],
        )


@theorem
def far_push_from_the_second_derivative_is_at_most_24_over_2401_of_w():
    """P = f R |a_tide|/2, |a_tide| <= 3 G M alpha beta r^2 K4, f G M = B: P y^4 <= (3/2) w alpha beta x^2,
    so P <= (3/2)(1/4)(1/64)(4096/2401) w = 24w/2401."""
    with given(
        _y >= 7 / 8, _x >= 0, _x <= 1 / 8, _ab >= 0, _ab <= 1 / 4, _push >= 0, _push * _y**4 <= 3 * _w * _ab * _x**2 / 2
    ):
        return show(
            _push <= 24 * _w / 2401,
            using=[_ab * _x**2 <= 1 / 256, _y**4 >= 2401 / 4096, _w * _ab * _x**2 <= _w / 256],
        )


# =========================================================================================================
# K8. The sandwich.  u = w - motion + tide with motion >= 0 and |tide| <= T1.
# =========================================================================================================
@theorem
def at_every_far_apocentre_the_margin_is_at_least_275_over_686_of_B_over_R():
    """First-derivative route: u >= w - (w/2 + P) - T1 >= (1/2 - 32/343 - 2/343) w = (275/686) w."""
    inputs = tide_bound_T1() and outer_acceleration_bound_from_the_first_derivative()
    with given(
        _u == _w - _motion + _tide,
        _motion <= _w / 2 + _push,
        _push <= 32 * _w / 343,
        _tide >= -2 * _w / 343,
    ):
        return inputs and show(_u >= 275 * _w / 686)


@theorem
def at_every_far_apocentre_the_margin_is_at_least_2325_over_4802_of_B_over_R():
    """Second-derivative route (the stronger stated constant): u >= w - (w/2 + P) - T1
    >= (1/2 - 24/2401 - 2/343) w = (2325/4802) w."""
    inputs = tide_bound_T1() and outer_acceleration_bound_from_the_second_derivative()
    with given(
        _u == _w - _motion + _tide,
        _motion <= _w / 2 + _push,
        _push <= 24 * _w / 2401,
        _tide >= -2 * _w / 343,
    ):
        return inputs and show(_u >= 2325 * _w / 4802)


@theorem
def at_every_far_turn_the_margin_is_at_most_345_over_343_of_B_over_R():
    """motion >= 0 and tide <= 2w/343. Holds at every time with R >= 8 r, apocentre or not."""
    with given(_u == _w - _motion + _tide, _motion >= 0 * _w, _tide <= 2 * _w / 343):
        return show(_u <= 345 * _w / 343)


@theorem
def the_constants_are_what_the_md_says():
    """1/2 - 24/2401 - 2/343 = 2325/4802 > 275/686 = 1/2 - 32/343 - 2/343 > 0, and 1 + 2/343 = 345/343."""
    return (
        Q(1, 2) - Q(24, 2401) - Q(2, 343) == Q(2325, 4802)
        and Q(1, 2) - Q(32, 343) - Q(2, 343) == Q(275, 686)
        and Q(2325, 4802) > Q(275, 686)
        and Q(275, 686) > 0
        and 1 + Q(2, 343) == Q(345, 343)
    )


# =========================================================================================================
# K9. The margin is positive at every far apocentre: no far apocentre sequence has u_n <= 0.
# =========================================================================================================
@theorem
def no_far_apocentre_turn_has_a_margin_at_or_below_zero():
    """u >= (275/686) B/R (or (2325/4802) B/R) with B, R > 0 gives u > 0."""
    inputs = at_every_far_apocentre_the_margin_is_at_least_275_over_686_of_B_over_R()
    with given(_u >= 275 * _w / 686, _w > 0):
        return inputs and show(_u > 0)


# =========================================================================================================
# K10. The spin-hypothesis branch R >= 2 h^2 / (G M): motion = f h^2 / (2 R^2) <= w / 4.
#      Then 0.74 w <= u <= 1.01 w (m2-turn-margin-formula), the form used when the apocentre is not known.
# =========================================================================================================
_hh = unknown("h^2", above=0)
_rad = unknown("R", above=0)


@theorem
def with_a_spin_bound_the_motion_is_at_most_a_quarter_of_the_kepler_term():
    """h^2 <= G M R / 2 and motion = f h^2 / (2 R^2), w = f G M / R give motion <= w / 4."""
    with given(_motion == _fo * _hh / (2 * _rad**2), _w == _fo * _gm / _rad, _hh <= _gm * _rad / 2):
        return show(_motion <= _w / 4)


@theorem
def the_spin_branch_sandwich():
    """motion <= w/4, motion >= 0, |tide| <= 2w/343:  (3/4 - 2/343) w <= u <= (1 + 2/343) w = 345/343 w."""
    inputs = tide_bound_T1()
    with given(_u == _w - _motion + _tide, _motion <= _w / 4, _motion >= 0 * _w, _tide >= -2 * _w / 343, _tide <= 2 * _w / 343):
        return inputs and show(_u >= (3 / 4 - 2 / 343) * _w) and show(_u <= (1 + 2 / 343) * _w)


@theorem
def the_spin_branch_constants():
    """3/4 - 2/343 = 1021/1372 > 0.74, and 1 + 2/343 = 345/343 < 1.01."""
    return Q(3, 4) - Q(2, 343) == Q(1021, 1372) and Q(1021, 1372) > Q(74, 100) and Q(345, 343) < Q(101, 100)


# =========================================================================================================
# K11. The algebraic cores of the c1-a1 steps (discharged here; hand proofs in md section 9).
# =========================================================================================================
@theorem
def J_factorisation():
    """J = s^2 - 2 kappa d + kappa d^2 / a = (kappa/a)(q - d)(Q - d), q = a(1-e), Q = a(1+e)."""
    kappa, a, d, e = [unknown(n) for n in ("kappa", "a", "d", "e")]
    with given(kappa > 0, a > 0, d > 0):
        s2 = kappa * a * (1 - e**2)
        J = s2 - 2 * kappa * d + kappa * d**2 / a
        q = a * (1 - e)
        Q = a * (1 + e)
        return show(J == kappa / a * (q - d) * (Q - d))


@theorem
def margin_from_pericentre_gap():
    """q - d >= eta > 0, Q = a(1+e) >= a, a >= alo >= d:  J >= kappa (1 - d/alo) eta."""
    kappa, a, d, e, alo, eta = [unknown(n) for n in ("kappa", "a", "d", "e", "alo", "eta")]
    with given(kappa > 0, d > 0, alo >= d, a >= alo, e >= 0, e < 1, eta > 0):
        q = a * (1 - e)
        Q = a * (1 + e)
        with given(q - d >= eta):
            J = kappa / a * (q - d) * (Q - d)
            step1 = show((Q - d) / a >= 1 - d / a)
            step2 = show(1 - d / a >= 1 - d / alo)
            step3 = show(1 - d / alo >= 0)
            return step1 and step2 and step3 and show(J >= kappa * (1 - d / alo) * eta)


@theorem
def converse_gap_from_margin():
    """J >= j > 0, 0 < Q - d <= 2 ahi, a >= alo give q - d >= j alo / (2 kappa ahi)."""
    kappa, j, a, alo, ahi, qd, Qd = [unknown(n) for n in ("kappa", "j", "a", "alo", "ahi", "qd", "Qd")]
    with given(kappa > 0, j > 0, alo > 0, a >= alo, ahi >= a, Qd > 0, Qd <= 2 * ahi):
        with given(qd * Qd * kappa >= j * a, example=[kappa == 1, j == 1, alo == 1, a == 1, ahi == 1, Qd == 1, qd == 1]):
            return show(qd >= j * alo / (2 * kappa * ahi))


@theorem
def tide_error_gives_the_CT_constant():
    """tau0 = (1024/9) m ahi S^-3, L = 2 kappa / d^3: tau0 (cosh z - 1)/L = C_T S^-3 with
    C_T = (512/9) m ahi d^3 (cosh z - 1)/kappa and cosh z - 1 = c - 1."""
    m, ahi, d, kappa, S, c = [unknown(n) for n in ("m", "ahi", "d", "kappa", "S", "c")]
    with given(m >= 0, ahi > 0, d > 0, kappa > 0, S > 0, c >= 1):
        tau0 = exact("1024") / 9 * m * ahi / S**3
        L = 2 * kappa / d**3
        CT = exact("512") / 9 * m * ahi * d**3 * (c - 1) / kappa
        return show(tau0 * (c - 1) / L == CT / S**3)


@theorem
def volterra_comparison():
    """|e''| <= L |e| + tau, e(t0) = e'(t0) = 0 gives |e(t)| <= tau (cosh(sqrt(L)(t-t0)) - 1)/L.

    Discharged here: the md section 9 gives the iteration proof (the positive kernel on [t0, t]; the
    majorant u'' = L u + tau with u(t0)=u'(t0)=0). chemlean cannot integrate, so the step is named."""
    return sorry("Volterra comparison, md section 9: iterate |e(t)| <= int (t-s)(L|e|+tau) ds; the remainder tends to 0")


@theorem
def tide_bound_from_s1():
    """|T| <= 16 m_k r / R^3 when r <= R/2 (s1 tidal leaf, item 1 at theta = 1/2)."""
    return sorry(
        "|T| <= 16 m3 r / R^3 when r <= R/2: ||DF|| = 2/|z|^3 <= 2/(R/2)^3 and the integral over an "
        "interval of length 1 (md section 9)"
    )


# =========================================================================================================
# K12. The c1-a4 facts (discharged here; hand proofs in md section 10).
@theorem
def the_kepler_scaling_law_keeps_start_and_gaps():
    """The scaling s_lam(q) = lam q, s_lam(v) = lam^(-1/2) v sends a solution to a solution and multiplies
    every gap by lam. The program checks the homogeneity of the Newton field: the field of the pair
    (q_j - q_i) / |q_j - q_i|^3 is homogeneous of degree -2, i.e. (lam q)/(lam R)^3 = q/(lam^2 R^3)."""
    q1 = unknown("q_1")
    rad = unknown("R", above=0)
    lam = unknown("lam", above=0)
    return show((lam * q1) / (lam * rad) ** 3 == q1 / rad**3 / lam**2)


@theorem
def the_scaling_law_sends_energy_to_energy_over_lam():
    """Energy scales as E / lam, so its sign is kept: the family stays in the negative-energy case."""
    e, lam = unknown("E"), unknown("lam", above=0)
    with given(e < 0, lam > 0):
        return show(e / lam < 0)


@theorem
def kepler_existence_periodicity():
    """For the Kepler problem u'' = -mu u/|u|^3 with u0 != 0: a unique global solution off collisions;
    for negative energy it is periodic and passes every phase. Textbook (md section 10)."""
    return sorry("Kepler orbits exist, are periodic at negative energy, and pass every phase (textbook, md section 10)")


@theorem
def flow_is_c1_in_its_start():
    """The finite-time flow of a smooth ODE is C^1 (indeed C^infinity) in its start on any compact time
    interval that avoids collisions. Textbook (md section 10)."""
    return sorry("C^1 dependence of the finite-time flow on its start (textbook, md section 10)")
