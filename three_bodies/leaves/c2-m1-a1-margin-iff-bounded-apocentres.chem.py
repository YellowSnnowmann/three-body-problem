"""Checks for the lemma c2-m1-a1-margin-iff-bounded-apocentres.

Lemma. Fix the pair {i, j} and the far body k. Let t_n (n >= n0) be apocentre turns of the far body
(R' = 0, R'' <= 0) with R_n >= 8 r_n. Let u_n = E_pair - E at t_n and B = G m_k (m_i + m_j). Then

    (275/686) B <= u_n R_n <= (345/343) B           (the sandwich)

and so (i) a common margin exists iff sup R_n < infinity, and (ii) liminf u_n = 0 iff limsup R_n = infinity.

What this program checks, for every case (unknowns, not samples):
  * K1  the kinetic energy of three bodies splits in Jacobi variables (polynomial identity);
  * K2  Newton's law gives Y'' = -G M (beta F(D1) + alpha F(D2)) (polynomial identity);
  * K3  the exact formula u = B/R - motion + tide from the energy splits (algebra from named parts);
  * K4  the Hessian of 1/|z| has quadratic form at most 2/|z|^3 in size (Cauchy-Schwarz, then arithmetic);
  * K5  the tide bound T1 and the outer-acceleration bound from the Hessian bound (arithmetic, from the
        three calculus facts below);
  * K6  the apocentre inequality, the far constants (2/343, 32/343), and the sandwich;
  * K7  the four threshold statements that give (i) and (ii) at each turn.

Third derivative. K6 held a `sorry` for |D^2 (x/|x|^3)| <= 6/|x|^4 (Legendre and Banach). It is NOT needed.
The outer acceleration is bounded here from the FIRST derivative of F = x/|x|^3 (norm 2/|x|^3, the same
Hessian fact as for T1). The price is the constant: 275/686 > 0.4008 instead of 2325/4802 > 0.4841. Nothing
below depends on the value of the constant, only on its being positive.

Sorries left (each one a textbook calculus fact, hand proof in the md, section 3):
  * `taylor_second_order_remainder`        |f(1) - f(0) - f'(0)| <= (1/2) sup |f''| on [0, 1]
  * `mean_value_inequality_for_a_vector`   |F(Y + v) - F(Y)| <= |v| sup ||DF|| on the segment
  * `symmetric_norm_is_sup_of_quadratic_form`  ||H|| = sup_{|v| = 1} |v^T H v| for symmetric H
`sorry` marks them. Run `uv run chemlean --sorries` on this file to list them.

Joins by reading, and joins no program here checks (also in the md, top):
  J-def. The turn, u, R, r, B are those of K6 and LEAF_B.md. A turn is an apocentre: R' = 0 and R'' <= 0.
  J-eq.  Newton's law with F(z) = z/|z|^3 and the Jacobi variables q = x_j - x_i, Y = x_k - c_ij. The
         equations of motion are used only through K2, which checks the algebra, not the law itself.
  J-rad. At R' = 0, R R'' = |Y'|^2 + Y.Y'' (differentiate R^2 = Y.Y twice). One line, by hand.
  J-tri. |Y + s q| >= R - |s| r (triangle inequality), and 1/|z|^3 is decreasing in |z|.
  J-link. Several inputs of later theorems are `given` hypotheses (Taylor remainder bounds e1, e2 from g'' <= 2 r^2 K;
         tide = B (beta e1 + alpha e2); the F-difference bounds; T1 y^3 <= w ab x^2; P y^3 <= 2 w ab x; the final
         sandwich givens). They are derived by hand in the md, section 3, not here.
  J-frame. E and E_pair are in the centre-of-mass frame.
  J-seq. The step from the pointwise sandwich to sup, inf, liminf, limsup of sequences (md, section 4).
No float is used in a claim. The float run of the md (section 7) is evidence only.
"""

from fractions import Fraction as Q

from chemlean import *

# =========================================================================================================
# K1. Kinetic energy in Jacobi variables (one component; the three components add).
# 2 KE = m1 v1^2 + m2 v2^2 + m3 v3^2.  Mp = m1 + m2, M = Mp + m3.
# Identity (no centre-frame hypothesis):  M Mp (m1 v1^2 + m2 v2^2 + m3 v3^2)
#   = Mp (m1 v1 + m2 v2 + m3 v3)^2 + m1 m2 M (v2 - v1)^2 + m3 (Mp v3 - m1 v1 - m2 v2)^2.
# In the centre frame the first term is 0, and the rest is M Mp (n q'^2 + f Y'^2) with n = m1 m2/Mp,
# f = m3 Mp/M, Y' = v3 - (m1 v1 + m2 v2)/Mp.
# =========================================================================================================
_m1 = unknown("m1", above=0)
_m2 = unknown("m2", above=0)
_m3 = unknown("m3", above=0)
_v1 = unknown("v1")
_v2 = unknown("v2")
_v3 = unknown("v3")


@theorem
def kinetic_energy_splits_in_jacobi_variables():
    """The polynomial identity above, for all masses and velocities."""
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
# K2. The outer acceleration in Jacobi variables.
# a1 = G (m2 F(q) + m3 F(D1)),  a2 = G (-m1 F(q) + m3 F(D2)),  a3 = -G (m1 F(D1) + m2 F(D2)),
# with F(q), F(D1), F(D2) the values of z/|z|^3 (one component each: fq, f1, f2).
# Claim: Mp (a3 - (m1 a1 + m2 a2)/Mp) = Mp a3 - m1 a1 - m2 a2 = -G M (m1 f1 + m2 f2).
# So Y'' = -G M (beta F(D1) + alpha F(D2)) with beta = m1/Mp, alpha = m2/Mp.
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
    """Mp a3 - m1 a1 - m2 a2 = -G M (m1 F(D1) + m2 F(D2)): the F(q) terms cancel, and the rest collects."""
    mp = _m1 + _m2
    mt = mp + _m3
    with given(
        _a1 == _g * (_m2 * _fq + _m3 * _f1),
        _a2 == _g * (-_m1 * _fq + _m3 * _f2),
        _a3 == -_g * (_m1 * _f1 + _m2 * _f2),
    ):
        return show(mp * _a3 - _m1 * _a1 - _m2 * _a2 == -_g * mt * (_m1 * _f1 + _m2 * _f2))


# =========================================================================================================
# K3. The exact formula for the margin.
# E = E_pair + (f/2)|Y'|^2 - G m_k m_i / d_i - G m_k m_j / d_j          (K1 and the potential split)
# u = E_pair - E = G m_k m_i / d_i + G m_k m_j / d_j - motion,   motion = (f/2)|Y'|^2.
# Put  tide := G m_k (m_i / d_i + m_j / d_j - Mp / R).  Then  u = B / R - motion + tide,  B = G m_k Mp.
# Names: pi = 1/d_i, pj = 1/d_j, rr = 1/R.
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
    """From E = E_pair + motion + (potential of k with i and j), and the definitions of tide and w."""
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
# K4. The Hessian of 1/|z| and the Jacobian of F(z) = z/|z|^3 are, up to sign, the same matrix
#     H(z) = (3 z z^T - |z|^2 I) / |z|^5.  For a vector v: v^T H v = (3 (z.v)^2 - |z|^2 |v|^2) / |z|^5.
# With a = (z.v)^2 and Z = |z|^2 |v|^2 (Cauchy-Schwarz: 0 <= a <= Z):  -Z <= 3a - Z <= 2Z, so |3a - Z| <= 2Z.
# Then |v^T H v| <= 2 |v|^2 / |z|^3, and (symmetric_norm_is_sup_of_quadratic_form) ||H(z)|| <= 2/|z|^3.
# =========================================================================================================
_a = unknown("a equals z dot v ^2")
_zz = unknown("Z equals |z|^2 |v|^2")


@theorem
def hessian_quadratic_form_is_at_most_twice_the_scale():
    """0 <= a <= Z gives -2 Z <= 3a - Z <= 2 Z."""
    with given(_a >= 0, _a <= _zz):
        return show(3 * _a - _zz <= 2 * _zz) and show(3 * _a - _zz >= -2 * _zz)


@theorem
def symmetric_norm_is_sup_of_quadratic_form():
    """For a real symmetric matrix H, the operator norm is max |lambda| = sup over |v| = 1 of |v^T H v|."""
    return sorry("spectral theorem for real symmetric matrices (textbook)")


@theorem
def taylor_second_order_remainder():
    """For f twice continuously differentiable on [0, 1]: |f(1) - f(0) - f'(0)| <= (1/2) sup |f''|.

    Proof: f(1) - f(0) - f'(0) = int_0^1 (1 - s) f''(s) ds and int_0^1 (1 - s) ds = 1/2."""
    return sorry("integral remainder of Taylor's formula (textbook)")


@theorem
def mean_value_inequality_for_a_vector():
    """For F of class C^1 on a segment: |F(Y + v) - F(Y)| <= |v| sup ||DF||.

    Proof: F(Y + v) - F(Y) = int_0^1 DF(Y + s v) v ds, and take norms."""
    return sorry("fundamental theorem of calculus along a segment (textbook)")


# =========================================================================================================
# K5. The tide bound T1 and the outer-acceleration bound.
# Let K = 1 / (R - rho r)^3 (an upper bound of 1/|z|^3 on the segments, J-tri) and alpha + beta = 1.
# g(t) = 1/|Y + t q|.  g'' = q^T Hess(1/|.|) q <= 2 r^2 K.  Taylor: |g(t) - g(0) - t g'(0)| <= t^2 r^2 K.
#   tide = G m_k Mp [ beta (g(alpha) - g(0) - alpha g'(0)) + alpha (g(-beta) - g(0) + beta g'(0)) ]
# since the first-order terms beta alpha g'(0) - alpha beta g'(0) cancel.  With e1, e2 the two remainders:
#   |e1| <= alpha^2 r^2 K,  |e2| <= beta^2 r^2 K, so |tide| <= B (beta alpha^2 + alpha beta^2) r^2 K = B alpha beta r^2 K.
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
    """|tide| <= T1 = B alpha beta r^2 K. The first-order terms cancel, so tide = B (beta e1 + alpha e2)."""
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


# Outer acceleration. a_tide = Y'' + G M F(Y) = -G M [ beta (F(D1) - F(Y)) + alpha (F(D2) - F(Y)) ]   (alpha + beta = 1).
# |F(D1) - F(Y)| <= alpha r * 2 K,  |F(D2) - F(Y)| <= beta r * 2 K  (mean value, ||DF|| <= 2/|z|^3 <= 2 K).
# So |a_tide| <= G M (beta alpha 2 K r + alpha beta 2 K r) = 4 G M alpha beta r K.
_gm = unknown("G M", above=0)
_d1 = unknown("|F D1 minus F Y |", above=0)
_d2 = unknown("|F D2 minus F Y |", above=0)
_at = unknown("|a_tide|", above=0)


@theorem
def outer_acceleration_bound_from_the_first_derivative():
    """|a_tide| <= 4 G M alpha beta r K. No third derivative, no Legendre series, no Banach."""
    inputs = mean_value_inequality_for_a_vector() and symmetric_norm_is_sup_of_quadratic_form()
    with given(
        _al + _be == 1,
        _d1 <= 2 * _al * _r * _kk,
        _d2 <= 2 * _be * _r * _kk,
        _at <= _gm * (_be * _d1 + _al * _d2),
    ):
        return inputs and show(_at <= 4 * _gm * _al * _be * _r * _kk)


# =========================================================================================================
# K6. The apocentre inequality, the far constants, and the sandwich.
# At R' = 0:  motion = (f/2)|Y'|^2 and R R'' = |Y'|^2 - G M / R + Y.a_tide <= 0 (J-rad, apocentre).
# Put k2 = |Y'|^2, ya = Y.a_tide >= -R |a_tide| = -ra.  Then k2 <= G M / R + ra,
# so  motion = f k2 / 2 <= f G M / (2R) + f ra / 2 = w/2 + P,  P = f R |a_tide| / 2,  f G M = B.
# =========================================================================================================
_fo = unknown("f", above=0)
_k2 = unknown("|Y'|^2", above=0)
_ya = unknown("Y dot a_tide")
_ra = unknown("ra", above=0)
_push = unknown("P")
_gmr = unknown("G M over R", above=0)


@theorem
def at_an_apocentre_the_motion_is_at_most_half_the_kepler_term_plus_the_push():
    """k2 - G M/R + ya <= 0 and ya >= -ra give f k2/2 <= f G M/(2R) + f ra/2."""
    with given(_k2 - _gmr + _ya <= 0, _ya >= -_ra):
        return show(_fo * _k2 / 2 <= _fo * _gmr / 2 + _fo * _ra / 2)


# Far constants. x = r/R <= 1/8, rho <= 1, so y = 1 - rho x >= 7/8; alpha beta <= 1/4.
_x = unknown("x equals r over R")
_rho = unknown("rho")
_y = unknown("y equals 1 minus rho x")
_ab = unknown("alpha beta")


@theorem
def far_means_one_minus_rho_x_at_least_seven_eighths():
    with given(_x >= 0, _x <= 1 / 8, _rho >= 0, _rho <= 1):
        return show(1 - _rho * _x >= 7 / 8)


@theorem
def alpha_beta_is_at_most_a_quarter():
    """alpha + beta = 1 gives alpha beta <= 1/4 since (alpha - beta)^2 >= 0."""
    with given(_al + _be == 1):
        return show(_al * _be <= 1 / 4)


@theorem
def far_tide_is_at_most_2_over_343_of_w():
    """T1 y^3 = w alpha beta x^2 (that is T1 = B alpha beta r^2 K, K = 1/(R y)^3, w = B/R), so T1 <= 2w/343."""
    with given(_y >= 7 / 8, _x >= 0, _x <= 1 / 8, _ab >= 0, _ab <= 1 / 4, _t1 >= 0, _t1 * _y**3 <= _w * _ab * _x**2):
        return show(_t1 <= 2 * _w / 343)


@theorem
def far_push_is_at_most_32_over_343_of_w():
    """P = f R |a_tide|/2 with |a_tide| <= 4 G M alpha beta r K and f G M = B gives P y^3 <= 2 w alpha beta x,
    so P <= 2 (1/4)(1/8)(512/343) w = 32 w / 343."""
    with given(_y >= 7 / 8, _x >= 0, _x <= 1 / 8, _ab >= 0, _ab <= 1 / 4, _push >= 0, _push * _y**3 <= 2 * _w * _ab * _x):
        return show(
            _push <= 32 * _w / 343,
            using=[_ab * _x <= 1 / 32, _y**3 >= 343 / 512, _push * _y**3 >= _push * 343 / 512, _w * _ab * _x <= _w / 32],
        )


@theorem
def at_every_far_apocentre_the_margin_is_at_least_275_over_686_of_B_over_R():
    """u >= w - (w/2 + P) - |tide| >= (1/2 - 32/343 - 2/343) w = (275/686) w. No hypothesis on the spin."""
    inputs = tide_bound_T1() and outer_acceleration_bound_from_the_first_derivative()
    with given(
        _u == _w - _motion + _tide,
        _motion <= _w / 2 + _push,
        _push <= 32 * _w / 343,
        _tide >= -2 * _w / 343,
    ):
        return inputs and show(_u >= 275 * _w / 686)


@theorem
def at_every_far_turn_the_margin_is_at_most_345_over_343_of_B_over_R():
    """motion >= 0 and tide <= 2w/343. Holds at every time with R >= 8 r, apocentre or not."""
    with given(_u == _w - _motion + _tide, _motion >= 0 * _w, _tide <= 2 * _w / 343):
        return show(_u <= 345 * _w / 343)


@theorem
def the_constants_are_what_the_md_says():
    """1/2 - 32/343 - 2/343 = 275/686 > 0.4, and 1 + 2/343 = 345/343."""
    return Q(1, 2) - Q(32, 343) - Q(2, 343) == Q(275, 686) and Q(275, 686) > Q(2, 5) and 1 + Q(2, 343) == Q(345, 343)


# =========================================================================================================
# K7. The lemma at one turn. R, u, B are the turn data; the sandwich is the input.
#   (275/686) B <= u R <= (345/343) B.
# =========================================================================================================
_ur = unknown("u")
_rad = unknown("R", above=0)
_bm = unknown("B", above=0)
_eps = unknown("e", above=0)
_big = unknown("S", above=0)


def _sandwich():
    return (_ur * _rad >= 275 * _bm / 686, _ur * _rad <= 345 * _bm / 343)


@theorem
def a_margin_bounds_the_turn_radius():
    """(i), the part 'margin gives bounded radii'. u >= e > 0 at a turn gives R <= (345/343) B / e."""
    lo, hi = _sandwich()
    with given(lo, hi, _ur >= _eps):
        return show(_rad * _eps <= 345 * _bm / 343, using=[_rad * _ur >= _rad * _eps])


@theorem
def a_radius_bound_gives_a_margin():
    """(i), the part 'bounded radii give a margin'. R <= S at a turn gives u >= (275/686) B / S > 0."""
    lo, hi = _sandwich()
    with given(lo, hi, _rad <= _big):
        return show(_ur * _big >= 275 * _bm / 686, using=[_ur * _big >= _ur * _rad, _ur >= 0 * _rad])


@theorem
def a_small_margin_forces_a_large_radius():
    """(ii), 'u small gives R large'. 0 < u <= e at a turn gives R >= (275/686) B / e."""
    lo, hi = _sandwich()
    with given(lo, hi, _ur >= 0 * _rad, _ur <= _eps):
        return show(_rad * _eps >= 275 * _bm / 686, using=[_rad * _ur <= _rad * _eps])


@theorem
def a_large_radius_forces_a_small_margin():
    """(ii), 'R large gives u small'. R >= S at a turn gives u <= (345/343) B / S."""
    lo, hi = _sandwich()
    with given(lo, hi, _rad >= _big):
        return show(_ur * _big <= 345 * _bm / 343, using=[_ur * _big <= _ur * _rad, _ur >= 0 * _rad])


# The margin is positive at every far apocentre (the sandwich with B, R > 0).
@theorem
def the_margin_is_positive_at_a_far_apocentre():
    lo, hi = _sandwich()
    with given(lo, hi):
        return show(_ur * _rad > 0)


# An exact instance of the sandwich at a launch with rational data (the K6 launch): u R / B = 0.3427.../ ... .
# Equal masses 1/2, G = 1, E = -139937/878592, u(launch) = 0.0342741568..., R = 6 at launch (not a turn).
# The turn data below are the validated enclosures of K6 (section 5 of that md), taken as stored, not re-run.
_B_K6 = Q(1, 2)
_TURNS_K6 = [  # (u_n, R_n) midpoints at the five apocentres of the K6 launch
    (Q("0.0336884"), Q("9.560")),
    (Q("0.0336879"), Q("9.560")),
    (Q("0.0336907"), Q("9.560")),
    (Q("0.0336899"), Q("9.560")),
    (Q("0.0336933"), Q("9.560")),
]


@theorem
def the_stored_k6_turns_sit_inside_the_new_sandwich():
    """u R / B for the five stored K6 turns lies in [275/686, 345/343]. Data are stored midpoints (J-val of K6)."""
    lo, hi = Q(275, 686), Q(345, 343)
    return all(lo <= u * R / _B_K6 <= hi for u, R in _TURNS_K6)
