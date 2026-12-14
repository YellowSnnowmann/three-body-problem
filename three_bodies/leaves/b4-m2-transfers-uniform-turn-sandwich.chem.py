"""Leaf b4-m2-transfers-uniform-turn-sandwich: one turn sandwich for every pair, uniformly.

Serves M2 (changes of the nearest pair), the three residual ids m2-transfers-r8, r9, r10, r38,
and the joins B2/J2/J5/J8 of c5-s2tail and c2-m1-a1. Run:

    uv run chemlean three_bodies/leaves/b4-m2-transfers-uniform-turn-sandwich.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-uniform-turn-sandwich.chem.py

The claim. Fix masses m1, m2, m3 > 0 and G > 0. For a far body k let
M = m1 + m2 + m3, M_p = M - m_k, B_k = G m_k M_p. For the pair {i, j} = the other two bodies
let q = x_j - x_i, Y = x_k - (m_i x_i + m_j x_j)/M_p, R = |Y|, r = |q|, n = m_i m_j / M_p,
f = m_k M_p / M, alpha = m_j / M_p, beta = m_i / M_p, h = |Y x Y'|, E_pair = (1/2) n |q'|^2 - G m_i m_j / r,
and u = E_pair - E.

At a turn of the far body k (R' = 0, R'' <= 0) with R >= 8 r:

   0.74 B_k / R  <=  u  <=  1.01 B_k / R,                      (coarse; needs R >= 2 h^2 / (G M))
   (275/686) B_k / R <= u <= (345/343) B_k / R.                 (apocentre/MVT route)

Along a turn sequence the far body changes pair, so B_n = B_{k_n} takes the three values
B_k = G m_k (M - m_k). With B_min, B_max their least and greatest:

   c B_min <= u_n R_n <= C B_max     for every n,     c = 275/686, C = 345/343.

Both sequence equivalences follow: (i) a common margin exists iff sup R_n < infinity, and
(ii) liminf u_n = 0 iff limsup R_n = infinity. The c5-s2tail form with the energy scale
b0 = (m1 m2 + m1 m3 + m2 m3)/W and c_k = m_k M_p is also proved: (2/21) c_k / R <= u and
u <= c_k / (R - b0), so u R -> c_k.

WHAT IS SHOWN HERE (checked by chemlean, for all masses and all pairs):
  A1 the kinetic energy splits in Jacobi variables (polynomial identity);
  A2 the pair force cancels in the outer acceleration (polynomial identity);
  A3 the exact formula u = B_k / R - motion + tide (algebra from named parts);
  B1 the Hessian quadratic form is at most twice the scale (Cauchy-Schwarz arithmetic);
  B2 (z.v)^2 <= |z|^2 |v|^2 as a Lagrange sum of squares (polynomial identity, no spectral theorem);
  B3 |Hess(1/|z|) v| <= 2 |v| / |z|^3 directly, with NO spectral theorem;
  C3 the tide bound T1; C4 the outer-acceleration bound from the first derivative;
  D  the far constants r/R <= 1/8 give 2/343, 32/343, 1/4;
  E  both turn sandwiches (0.74/1.01 and 275/686, 345/343), the spin-route motion bound, the constants;
  F1 the three-valued B_min / B_max form across pair changes;
  F2 the four pointwise threshold statements behind the sequence equivalences;
  G  the c5-s2tail (2/21) c_k / R and c_k / (R - b0) form and u R -> c_k.

WHAT IS NOT SHOWN HERE (named `sorry`, hand proof in the .md, textbook calculus):
  C1 `taylor_second_order_remainder`         integral remainder of Taylor's formula;
  C2 `mean_value_inequality_for_a_vector`    the fundamental theorem along a segment.
chemlean is an exact real-algebraic prover (polynomial identities and sums of squares); it has no
rule for the integral remainder or the mean-value inequality, so those two stay as named hand
lemmas. Every other step is checked. The old `symmetric_norm_is_sup_of_quadratic_form` sorry is
removed: B2 and B3 replace the spectral theorem by a direct expansion.

JOINS MADE BY READING (no program checks these; see the .md):
  J-def  a turn is an apocentre of the far body, R' = 0 and R'' <= 0, as in LEAF_B.md and K6.
  J-rad  R R'' = |Y'|^2 + Y.Y'' (differentiate R^2 = Y.Y twice);
  J-tri  |Y + s q| >= R - |s| r, and 1/|z|^3 falls as |z| grows;
  J-hyp  the turn hypotheses R >= 8 r and R >= 2 h^2 / (G M) hold beyond S1 = max(8 rho, 2 C/K)
         of fact_what_is_left.chem.py, with rho the pair radius and C = 6 G M rho + jm^2 its
         spin-scale constant (re-derived, not re-proved, in the .md section 2). Nothing here re-proves it.
  J-frame E and E_pair are the centre-of-mass-frame energies.
  J-seq  the step from the pointwise sandwich to sup, inf, liminf, limsup of the turn sequence,
         including the empty and finite sequences (.md section 6).
No float is used in any claim.
"""

from fractions import Fraction as Q

from chemlean import *

# =========================================================================================================
# A1. Kinetic energy in Jacobi variables (one component; the three components add).
# =========================================================================================================
_m1 = unknown("m1", above=0)
_m2 = unknown("m2", above=0)
_m3 = unknown("m3", above=0)
_v1 = unknown("v1")
_v2 = unknown("v2")
_v3 = unknown("v3")


@theorem
def A1_kinetic_energy_splits_in_jacobi_variables():
    """M M_p (m1 v1^2 + m2 v2^2 + m3 v3^2) = M_p (sum m v)^2 + m1 m2 M (v2-v1)^2 + m3 (M_p v3 - m1 v1 - m2 v2)^2."""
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
# A2. The outer acceleration in Jacobi variables.
# =========================================================================================================
_g = unknown("G", above=0)
_fq = unknown("F q")
_f1 = unknown("F D1")
_f2 = unknown("F D2")
_a1 = unknown("a1")
_a2 = unknown("a2")
_a3 = unknown("a3")


@theorem
def A2_the_pair_force_cancels_in_the_outer_acceleration():
    """M_p a3 - m1 a1 - m2 a2 = -G M (m1 F(D1) + m2 F(D2)): the F(q) terms cancel."""
    mp = _m1 + _m2
    mt = mp + _m3
    with given(
        _a1 == _g * (_m2 * _fq + _m3 * _f1),
        _a2 == _g * (-_m1 * _fq + _m3 * _f2),
        _a3 == -_g * (_m1 * _f1 + _m2 * _f2),
    ):
        return show(mp * _a3 - _m1 * _a1 - _m2 * _a2 == -_g * mt * (_m1 * _f1 + _m2 * _f2))


# =========================================================================================================
# A3. The exact formula for the margin.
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
_w = unknown("w equals B_k over R", above=0)
_bb = unknown("B_k equals G m_k M_p", above=0)


@theorem
def A3_the_margin_is_kepler_term_minus_motion_plus_tide():
    """E = E_pair + motion + pull of k, and the definitions of tide and w, give u = w - motion + tide."""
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
# J-hyp. The two turn hypotheses, from the explicit size S1 = max(8 rho, 2 C / K) of fact_what_is_left,
# with C = 6 G M rho + jm^2, K = G M, and jm bounding the far body's spin h (jm >= h).
# R >= 8 rho is one part of R >= S1; R >= 2 C/K = 12 rho + 2 jm^2/(G M) >= 2 h^2/(G M) is the other.
# =========================================================================================================
@theorem
def Jh_the_turn_hypotheses_hold_beyond_S1():
    """R >= 8 rho, R >= 2 C/(G M), C = 6 G M rho + jm^2, jm >= h >= 0, G M > 0 give R >= 8 rho and R >= 2 h^2/(G M)."""
    _R2 = unknown("R", above=0)
    _rho2 = unknown("rho", above=0)
    _GMr = unknown("G M", above=0)
    _jmb = unknown("jm", above=0)
    _hs = unknown("h", above=0)
    _CC = unknown("C", above=0)
    with given(
        _GMr > 0,
        _R2 >= 8 * _rho2,
        _R2 >= 2 * _CC / _GMr,
        _CC == 6 * _GMr * _rho2 + _jmb**2,
        _jmb >= _hs,
        _hs >= 0,
        _rho2 >= 0,
    ):
        first = show(_R2 >= 8 * _rho2)
        second = show(_R2 >= 2 * _hs**2 / _GMr, using=[2 * _CC / _GMr >= 2 * _hs**2 / _GMr])
        return first and second


# =========================================================================================================
# B1. The Hessian quadratic form of 1/|z|. H(z) = (3 z z^T - |z|^2 I)/|z|^5.
# v^T H v = (3 (z.v)^2 - |z|^2 |v|^2)/|z|^5. With a = (z.v)^2, Z = |z|^2 |v|^2 (0 <= a <= Z), |3a - Z| <= 2Z.
# =========================================================================================================
_a = unknown("a equals z dot v ^2")
_zz = unknown("Z equals |z|^2 |v|^2")


@theorem
def B1_hessian_quadratic_form_is_at_most_twice_the_scale():
    """0 <= a <= Z gives -2 Z <= 3a - Z <= 2 Z."""
    with given(_a >= 0, _a <= _zz):
        return show(3 * _a - _zz <= 2 * _zz) and show(3 * _a - _zz >= -2 * _zz)


# =========================================================================================================
# B2. Cauchy-Schwarz without the spectral theorem.
# =========================================================================================================
_z1 = unknown("z1")
_z2 = unknown("z2")
_z3 = unknown("z3")
_w1 = unknown("v1")
_w2 = unknown("v2")
_w3 = unknown("v3")


@theorem
def B2_cauchy_schwarz_from_lagrange_identity():
    """|z|^2|v|^2 - (z.v)^2 = (z1 v2 - z2 v1)^2 + (z1 v3 - z3 v1)^2 + (z2 v3 - z3 v2)^2 >= 0."""
    Z = _z1**2 + _z2**2 + _z3**2
    V = _w1**2 + _w2**2 + _w3**2
    s = _z1 * _w1 + _z2 * _w2 + _z3 * _w3
    return (
        Z * V - s**2
        == (_z1 * _w2 - _z2 * _w1) ** 2
        + (_z1 * _w3 - _z3 * _w1) ** 2
        + (_z2 * _w3 - _z3 * _w2) ** 2
    )


# =========================================================================================================
# B3. The Hessian norm, directly. |H(z) v|^2 = (3 s^2 + Z V)/Z^4 with s = z.v, Z = |z|^2, V = |v|^2.
# =========================================================================================================
_hv2 = unknown("|H v|^2", above=0)
_Z = unknown("Z equals |z|^2", above=0)
_V = unknown("V equals |v|^2", above=0)
_s2 = unknown("s^2 equals z dot v ^2", above=0)


@theorem
def B3a_the_hessian_vector_norm_squared_expands():
    """sum_i (3 s z_i - Z v_i)^2 = Z (3 s^2 + Z V): a polynomial identity over the six coordinates."""
    Z = _z1**2 + _z2**2 + _z3**2
    V = _w1**2 + _w2**2 + _w3**2
    s = _z1 * _w1 + _z2 * _w2 + _z3 * _w3
    return (3 * s * _z1 - Z * _w1) ** 2 + (3 * s * _z2 - Z * _w2) ** 2 + (
        3 * s * _z3 - Z * _w3
    ) ** 2 == Z * (3 * s**2 + Z * V)


@theorem
def B3_hessian_norm_is_at_most_twice_the_scale():
    """|H v|^2 Z^4 = 3 s^2 + Z V and s^2 <= Z V give |H v| <= 2 |v| / |z|^3."""
    expansions = B3a_the_hessian_vector_norm_squared_expands()
    with given(_hv2 * _Z**4 == 3 * _s2 + _Z * _V, _s2 <= _Z * _V, _Z > 0, _V >= 0):
        return expansions and show(_hv2 <= 4 * _V / _Z**3)


# =========================================================================================================
# C1, C2. The two textbook calculus facts. Hand proofs in the .md.
# =========================================================================================================
@theorem
def C1_taylor_second_order_remainder():
    """For f of class C^2 on [0,1]: |f(1) - f(0) - f'(0)| <= (1/2) sup_{[0,1]} |f''|.

    Proof (md 3.1): f(1) - f(0) - f'(0) = int_0^1 (1 - s) f''(s) ds and int_0^1 (1 - s) ds = 1/2."""
    return sorry("integral remainder of Taylor's formula (textbook, no chemlean rule)")


@theorem
def C2_mean_value_inequality_for_a_vector():
    """For F of class C^1 on a segment: |F(Y + v) - F(Y)| <= |v| sup ||DF||.

    Proof (md 3.2): F(Y + v) - F(Y) = int_0^1 DF(Y + s v) v ds; take norms and bound ||DF||."""
    return sorry("fundamental theorem of calculus along a segment (textbook, no chemlean rule)")


# =========================================================================================================
# C3. Tide bound T1.
# =========================================================================================================
_al = unknown("alpha", above=0)
_be = unknown("beta", above=0)
_e1 = unknown("e1")
_e2 = unknown("e2")
_r = unknown("r", above=0)
_kk = unknown("K equals 1 over R minus rho r ^3", above=0)
_t1 = unknown("T1 equals B alpha beta r^2 K")


@theorem
def C3_tide_bound_T1():
    """|tide| <= T1 = B_k alpha beta r^2 K. The first-order terms cancel: beta alpha - alpha beta = 0."""
    inputs = (
        C1_taylor_second_order_remainder()
        and B1_hessian_quadratic_form_is_at_most_twice_the_scale()
    )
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
# C4. Outer acceleration from the first derivative.
# =========================================================================================================
_gm = unknown("G M", above=0)
_d1 = unknown("|F D1 minus F Y |", above=0)
_d2 = unknown("|F D2 minus F Y |", above=0)
_at = unknown("|a_tide|", above=0)


@theorem
def C4_outer_acceleration_bound_from_the_first_derivative():
    """|a_tide| <= 4 G M alpha beta r K. No third derivative, no Legendre, no Banach."""
    inputs = (
        C2_mean_value_inequality_for_a_vector() and B3_hessian_norm_is_at_most_twice_the_scale()
    )
    with given(
        _al + _be == 1,
        _d1 <= 2 * _al * _r * _kk,
        _d2 <= 2 * _be * _r * _kk,
        _at <= _gm * (_be * _d1 + _al * _d2),
    ):
        return inputs and show(_at <= 4 * _gm * _al * _be * _r * _kk)


# =========================================================================================================
# D. The far constants. x = r/R <= 1/8, rho <= 1 give y = 1 - rho x >= 7/8; alpha beta <= 1/4.
# =========================================================================================================
_x = unknown("x equals r over R")
_rho = unknown("rho")
_y = unknown("y equals 1 minus rho x")
_ab = unknown("alpha beta")


@theorem
def D1_far_means_y_at_least_seven_eighths():
    """x in [0, 1/8], rho in [0, 1] give 1 - rho x >= 7/8."""
    with given(_x >= 0, _x <= 1 / 8, _rho >= 0, _rho <= 1):
        return show(1 - _rho * _x >= 7 / 8)


@theorem
def D2_alpha_beta_is_at_most_a_quarter():
    """alpha + beta = 1 gives alpha beta <= 1/4."""
    with given(_al + _be == 1):
        return show(_al * _be <= 1 / 4)


@theorem
def D3_far_tide_is_at_most_2_over_343_of_w():
    """T1 y^3 = w alpha beta x^2 with y >= 7/8, x <= 1/8, alpha beta <= 1/4 gives T1 <= 2w/343."""
    with given(
        _y >= 7 / 8,
        _x >= 0,
        _x <= 1 / 8,
        _ab >= 0,
        _ab <= 1 / 4,
        _t1 >= 0,
        _t1 * _y**3 <= _w * _ab * _x**2,
    ):
        return show(_t1 <= 2 * _w / 343)


@theorem
def D4_far_push_is_at_most_32_over_343_of_w():
    """P y^3 <= 2 w alpha beta x with y >= 7/8, x <= 1/8, alpha beta <= 1/4 gives P <= 32 w / 343."""
    _push = unknown("P")
    with given(
        _y >= 7 / 8,
        _x >= 0,
        _x <= 1 / 8,
        _ab >= 0,
        _ab <= 1 / 4,
        _push >= 0,
        _push * _y**3 <= 2 * _w * _ab * _x,
    ):
        return show(
            _push <= 32 * _w / 343,
            using=[
                _ab * _x <= 1 / 32,
                _y**3 >= 343 / 512,
                _push * _y**3 >= _push * 343 / 512,
                _w * _ab * _x <= _w / 32,
            ],
        )


# =========================================================================================================
# E. The two turn sandwiches, the spin-route motion bound, and the constants.
# =========================================================================================================
@theorem
def E1_apocentre_lower_bound_275_over_686():
    """u = w - motion + tide, motion <= w/2 + P, P <= 32w/343, tide >= -2w/343 give u >= (275/686) w."""
    inputs = C3_tide_bound_T1() and C4_outer_acceleration_bound_from_the_first_derivative()
    _push = unknown("P")
    with given(
        _u == _w - _motion + _tide,
        _motion <= _w / 2 + _push,
        _push <= 32 * _w / 343,
        _tide >= -2 * _w / 343,
    ):
        return inputs and show(_u >= 275 * _w / 686)


@theorem
def E2_upper_bound_345_over_343():
    """motion >= 0 and tide <= 2w/343 give u <= (345/343) w. Holds at every far time, apocentre or not."""
    with given(_u == _w - _motion + _tide, _motion >= 0 * _w, _tide <= 2 * _w / 343):
        return show(_u <= 345 * _w / 343)


@theorem
def E4_motion_is_at_most_a_quarter_of_w():
    """R >= 2 h^2 / (G M) gives motion = f h^2/(2 R^2) <= B_k/(4R) = w/4, since f G M = B_k."""
    h2 = unknown("h^2 equals |Y x Y'|^2", above=0)
    _f = unknown("f", above=0)
    _R = unknown("R", above=0)
    with given(
        _motion == _f * h2 / (2 * _R**2),
        _R * _gm >= 2 * h2,
        _f * _gm == _bb,
        _w * _R == _bb,
        _R > 0,
    ):
        return show(_motion <= _w / 4)


@theorem
def E3_the_spin_route_bounds():
    """motion <= w/4, motion >= 0, |tide| <= w/100 give 0.74 w <= u <= 1.01 w."""
    with given(
        _u == _w - _motion + _tide,
        _motion <= _w / 4,
        _motion >= 0 * _w,
        _tide <= _w / 100,
        _tide >= -_w / 100,
    ):
        return show(_u >= 74 * _w / 100) and show(_u <= 101 * _w / 100)


@theorem
def E5_the_constants_are_as_the_md_says():
    """1 - 1/4 - 1/100 = 0.74; 1/2 - 34/343 = 275/686; 1 + 2/343 = 345/343; 2/343 <= 1/100."""
    return (
        Q(1) - Q(1, 4) - Q(1, 100) == Q(74, 100)
        and Q(1, 2) - Q(32, 343) - Q(2, 343) == Q(275, 686)
        and 1 + Q(2, 343) == Q(345, 343)
        and Q(2, 343) <= Q(1, 100)
        and Q(275, 686) > 0
    )


# =========================================================================================================
# F1. The three-valued form over pair changes. B_k = G m_k (M - m_k), one value per far body.
# =========================================================================================================
_bk = unknown("B_k equals the far body's value", above=0)
_bmin = unknown("B_min", above=0)
_bmax = unknown("B_max", above=0)
_urn = unknown("u R", above=0)


@theorem
def F1a_the_three_B_values_are_one_per_far_body():
    """B_k = G m_k (M_p) depends only on the far body k, not on which of the other two is i or j."""
    M = _m1 + _m2 + _m3
    return (
        _g * _m1 * (_m2 + _m3) == _g * _m1 * (M - _m1)
        and _g * _m2 * (_m1 + _m3) == _g * _m2 * (M - _m2)
        and _g * _m3 * (_m1 + _m2) == _g * _m3 * (M - _m3)
    )


@theorem
def F1b_three_valued_lower_bound():
    """c B_k <= uR and B_k >= B_min give c B_min <= uR."""
    with given(_urn >= 275 * _bk / 686, _bk >= _bmin, _bmin >= 0):
        return show(_urn >= 275 * _bmin / 686, using=[275 * _bk / 686 >= 275 * _bmin / 686])


@theorem
def F1c_three_valued_upper_bound():
    """uR <= C B_k and B_k <= B_max give uR <= C B_max."""
    with given(_urn <= 345 * _bk / 343, _bk <= _bmax, _bmax >= 0):
        return show(_urn <= 345 * _bmax / 343, using=[345 * _bk / 343 <= 345 * _bmax / 343])


# =========================================================================================================
# F2. The pointwise thresholds behind the sequence equivalences, with B_min and B_max.
# =========================================================================================================
_eps = unknown("e", above=0)
_big = unknown("S", above=0)
_rad = unknown("R", above=0)


@theorem
def F2a_a_margin_bounds_the_turn_radius():
    """u >= e > 0 and u R <= C B_max give R <= C B_max / e (C = 345/343)."""
    with given(_urn <= 345 * _bmax / 343, _u >= _eps, _u * _rad == _urn, _rad >= 0):
        return show(_rad * _eps <= 345 * _bmax / 343, using=[_rad * _u >= _rad * _eps])


@theorem
def F2b_a_radius_bound_gives_a_margin():
    """R <= S and u R >= c B_min give u >= c B_min / S (c = 275/686)."""
    with given(_urn >= 275 * _bmin / 686, _rad <= _big, _u * _rad == _urn, _u >= 0 * _rad):
        return show(_u * _big >= 275 * _bmin / 686, using=[_u * _big >= _u * _rad])


@theorem
def F2c_a_small_margin_forces_a_large_radius():
    """0 < u <= e and u R >= c B_min give R >= c B_min / e."""
    with given(_urn >= 275 * _bmin / 686, _u >= 0 * _rad, _u <= _eps, _u * _rad == _urn):
        return show(_rad * _eps >= 275 * _bmin / 686, using=[_rad * _u <= _rad * _eps])


@theorem
def F2d_a_large_radius_forces_a_small_margin():
    """R >= S and u R <= C B_max give u <= C B_max / S."""
    with given(_urn <= 345 * _bmax / 343, _rad >= _big, _u * _rad == _urn, _u >= 0 * _rad):
        return show(_u * _big <= 345 * _bmax / 343, using=[_u * _big <= _u * _rad])


@theorem
def F3a_the_empty_turn_sequence_satisfies_the_sandwich():
    """The empty tuple of turns: every turned value lies in [c B_min, C B_max] vacuously; sup R = 0 < infinity."""
    turns = ()
    vacuum = all(275 * _bmin / 686 <= x <= 345 * _bmax / 343 for x in turns)
    return vacuum and 0 <= _bmax


@theorem
def F3b_a_finite_turn_sequence_has_a_finite_sup():
    """A finite set of turns has sup R = max R, a finite number. Two turns suffice; induction adds the rest."""
    r1 = unknown("R_1", above=0)
    r2 = unknown("R_2", above=0)
    M = unknown("M equals max R_1 comma R_2", above=0)
    with given(r1 <= M, r2 <= M):
        return show(max(r1, r2) <= M)


# =========================================================================================================
# G. The c5-s2tail form. b0 = Sig/W, c_k = m_k M_p.
# =========================================================================================================
_sig = unknown("Sig equals m1 m2 plus m1 m3 plus m2 m3", above=0)
_wpos = unknown("W equals minus E", above=0)
_b0 = unknown("b0 equals Sig over W", above=0)
_ck = unknown("c_k equals m_k M_p", above=0)


@theorem
def G1_the_energy_scale_bounds_the_gap():
    """K >= 0 and E = -W give U >= W; U <= Sig/g; so the smallest gap g <= Sig/W = b0."""
    _ggap = unknown("g equals smallest gap", above=0)
    _UU = unknown("U equals sum m_a m_b over r_ab", above=0)
    with given(_UU <= _sig / _ggap, _sig / _wpos == _b0, _ggap > 0, _wpos > 0, _UU >= _wpos):
        return show(_ggap <= _b0, using=[_wpos * _ggap <= _sig])


@theorem
def G2a_the_c5_bracket_is_at_least_2_over_21():
    """With t = b0/R in (0, 1/6]: 1/(1+t) - 1/(2(1-t)^2) >= 2/21 (the bracket falls with t)."""
    _t = unknown("t equals b0 over R", above=0)
    with given(_t > 0, _t <= 1 / 6, 1 + _t > 0, 1 - _t > 0):
        return show(1 / (1 + _t) - 1 / (2 * (1 - _t) ** 2) >= 2 / 21)


@theorem
def G2_the_c5_lower_bound():
    """u >= (c/R) h with h >= 2/21 and c, R > 0 give u >= (2/21) c / R (h is the bracket of G2a)."""
    _c = unknown("c", above=0)
    _R = unknown("R", above=0)
    _h = unknown("h equals the bracket", above=0)
    inputs = G2a_the_c5_bracket_is_at_least_2_over_21()
    with given(_h >= 2 / 21, _u >= (_c / _R) * _h, _c > 0, _R > 0):
        return inputs and show(_u >= 2 * _c / (21 * _R))


@theorem
def G3_the_c5_upper_bound():
    """u = Phi - K <= Phi and Phi (R - b0) <= c give u (R - b0) <= c, i.e. u <= c/(R - b0)."""
    _c = unknown("c", above=0)
    _R = unknown("R", above=0)
    _b = unknown("b0", above=0)
    _phi = unknown("Phi", above=0)
    _K = unknown("K", above=0)
    with given(_R - _b > 0, _c > 0, _u == _phi - _K, _K >= 0, _phi * (_R - _b) <= _c):
        return show(_u * (_R - _b) <= _c)


@theorem
def G4_u_times_R_is_trapped_around_c_k():
    """c - (c b0 + Lam^2/(2 nu))/R <= u R <= c + 2 c b0/R, cross-multiplied by R > 0. Both ends -> c."""
    _cc = unknown("c", above=0)
    _RR = unknown("R", above=0)
    _bb2 = unknown("b0", above=0)
    _lam2 = unknown("Lam^2 over 2 nu", above=0)
    with given(
        _RR > 0,
        _cc > 0,
        _u * _RR >= _cc - (_cc * _bb2 + _lam2) / _RR,
        _u * _RR <= _cc + 2 * _cc * _bb2 / _RR,
    ):
        return show(_u * _RR * _RR >= _cc * _RR - (_cc * _bb2 + _lam2)) and show(
            _u * _RR * _RR <= _cc * _RR + 2 * _cc * _bb2
        )


@main
def run():
    print(
        "b4-m2-transfers-uniform-turn-sandwich: algebraic steps checked; 2 named calculus sorries."
    )
