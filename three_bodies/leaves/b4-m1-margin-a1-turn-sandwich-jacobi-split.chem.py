"""Checks for the lemma b4-m1-margin-a1-turn-sandwich-jacobi-split.

The lemma, in one place, re-derives the load-bearing input of the c2-m1-a1 sandwich and of
m2-turn-margin-formula: the Jacobi energy split, the EXACT tide (no Taylor remainder, no mean value
inequality), the turn sandwich

    (275/686) B <= u R <= (345/343) B,   B = G m_k (m_i + m_j),

and, new here, the R-sandwich of m2 (R >= 8 r and R >= 2 h^2 / (G M)) derived from the section S1
of fact_what_is_left rather than quoted from a docstring.

The exact route (Parts B and C) replaces the two calculus sorries of the earlier versions
(`taylor_second_order_remainder`, `mean_value_inequality_for_a_vector`) by elementary algebra:
  * the tide is the exact reciprocal sum  tide / w = beta/t_i + alpha/t_j - 1,  t_i = d_i/R;
  * the lower bound 1/t >= (3 - t^2)/2 on [7/8, 9/8]  (that is (t-1)^2 (t+2) >= 0);
  * the upper bound through the exact expansion of the reciprocal sum, bounded by |mu| <= 1 and
    1 + s >= 1 - x  (both distances are within one pair radius of R);
  * the outer acceleration projected on the radial direction, Sigma = beta (1+alpha x mu)/t_i^3 +
    alpha (1-beta x mu)/t_j^3 - 1, bounded by the reciprocal-square expansion
    1/(1+s)^2 <= 1 - 2 s + 5 s^2 for s >= -1/8 (no mean value inequality, no spectral theorem).
The constants improve: u/w in [125/256, 197/196], which contains [275/686, 345/343].

Run `uv run chemlean --sorries FILE` to list the sorries (none here; the program is sorry-free).

Joins by reading, and joins no program here checks (also in the md, top):
  J-def. The turn, u, R, r, B are those of c2-m1-a1 and m2-turn-margin-formula. A turn is an
         apocentre: R' = 0 and R'' <= 0.
  J-eq.  Newton's law with F(z) = z/|z|^3 and the Jacobi variables q = x_j - x_i, Y = x_k - c_ij.
         The equations of motion are used only through the algebra of A2, A3, C1, not the law itself.
  J-rad. At R' = 0, |Y'| = h/R and R R'' = |Y'|^2 + Y.Y'' (differentiate R^2 = Y.Y twice). Hand.
  J-geom. d_i = |Y + alpha q| gives t_i^2 = 1 + 2 alpha x mu + alpha^2 x^2 (and likewise t_j), with
         x = r/R, mu = Y.q/(R r); and 1 + alpha x mu = t_i at mu = ..., never zero as x <= 1/8.
  J-tri. |Y + s q| >= R - |s| r (triangle inequality), giving t_i, t_j in [1 - x, 1 + x].
  J-link. Several inputs of later theorems are `given` hypotheses, each derived by hand in the md.
  J-frame. E and E_pair are in the centre-of-mass frame.
  J-S1.  The S1 definition (S1 = max(8 rho, 2 C / K), rho the pair bound, C = 6 G M rho + jm^2,
         jm^2 >= h^2) is read from fact_what_is_left. The two consequences used here, R >= 8 r and
         R >= 2 h^2 / (G M), are DERIVED in Part F, not quoted.
No float is used in a claim.
"""

from fractions import Fraction as Q

from chemlean import *

# =========================================================================================================
# A. The Jacobi split of the energy.
# =========================================================================================================
_m1 = unknown("m1", above=0)
_m2 = unknown("m2", above=0)
_m3 = unknown("m3", above=0)
_v1 = unknown("v1")
_v2 = unknown("v2")
_v3 = unknown("v3")


@theorem
def kinetic_energy_splits_in_jacobi_variables():
    """The polynomial identity, for all masses and velocities:
    M Mp (m1 v1^2 + m2 v2^2 + m3 v3^2)
      = Mp (m1 v1 + m2 v2 + m3 v3)^2 + m1 m2 M (v2 - v1)^2 + m3 (Mp v3 - m1 v1 - m2 v2)^2."""
    mp = _m1 + _m2
    mt = mp + _m3
    lhs = mt * mp * (_m1 * _v1**2 + _m2 * _v2**2 + _m3 * _v3**2)
    rhs = (
        mp * (_m1 * _v1 + _m2 * _v2 + _m3 * _v3) ** 2
        + _m1 * _m2 * mt * (_v2 - _v1) ** 2
        + _m3 * (mp * _v3 - _m1 * _v1 - _m2 * _v2) ** 2
    )
    return lhs == rhs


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
_g = unknown("G", above=0)


@theorem
def the_margin_is_kepler_term_minus_motion_plus_tide():
    """From E = E_pair + motion + (potential of k with i and j), and the definitions of tide and w:
    u = B/R - motion + tide. This is the Jacobi split H = H_pair + H_outer, read as a margin."""
    with given(
        _ep == _kin_pair + _pot_pair,
        _etot == _ep + _motion - _g * _m3 * (_m1 * _pi + _m2 * _pj),
        _u == _ep - _etot,
        _tide == _g * _m3 * (_m1 * _pi + _m2 * _pj - (_m1 + _m2) * _rr),
        _bb == _g * _m3 * (_m1 + _m2),
        _w == _bb * _rr,
    ):
        return show(_u == _w - _motion + _tide)


_h = unknown("h", above=0)
_k2 = unknown("|Y'|^2", above=0)
_rad = unknown("R", above=0)
_fo = unknown("f", above=0)

_fq = unknown("F q")
_f1 = unknown("F D1")
_f2 = unknown("F D2")
_a1 = unknown("a_i")
_a2 = unknown("a_j")
_a3 = unknown("a_k")


@theorem
def the_pair_force_cancels_in_the_outer_acceleration():
    """Mp a_k - m_i a_i - m_j a_j = -G M (m_i F(D1) + m_j F(D2)): the F(q) terms cancel, and the rest
    collects. So Y'' = -G M (beta F(D1) + alpha F(D2)). The algebra only; the law is J-eq."""
    mp = _m1 + _m2
    mt = mp + _m3
    with given(
        _a1 == _g * (_m2 * _fq + _m3 * _f1),
        _a2 == _g * (-_m1 * _fq + _m3 * _f2),
        _a3 == -_g * (_m1 * _f1 + _m2 * _f2),
    ):
        return show(mp * _a3 - _m1 * _a1 - _m2 * _a2 == -_g * mt * (_m1 * _f1 + _m2 * _f2))


@theorem
def at_a_turn_the_motion_is_the_spin_over_R_squared():
    """J-rad (hand): at R' = 0, |Y'| = h/R, so motion = f |Y'|^2 / 2 = f h^2 / (2 R^2)."""
    with given(_k2 == _h**2 / _rad**2, _motion == _fo * _k2 / 2):
        return show(_motion == _fo * _h**2 / (2 * _rad**2))


# =========================================================================================================
# B. The EXACT tide. No Taylor remainder, no mean value inequality, no Hessian.
# beta = m_i/Mp, alpha = m_j/Mp, t_i = d_i/R, t_j = d_j/R, x = r/R, mu = Y.q/(R r).
# =========================================================================================================
_al = unknown("alpha", above=0)
_be = unknown("beta", above=0)
_x = unknown("x equals r over R", above=0)
_y = unknown("y equals 1 minus x", above=0)
_mu = unknown("mu")
_ti = unknown("t_i equals d_i over R", above=0)
_tj = unknown("t_j equals d_j over R", above=0)
_Si = unknown("1 plus alpha x mu", above=0)
_Sj = unknown("1 minus beta x mu", above=0)
_Z = unknown("alpha beta x^2")
_TW = unknown("tide over w")

_EX_B = [
    _al == 1 / 2,
    _be == 1 / 2,
    _x == 1 / 8,
    _y == 7 / 8,
    _mu == 1,
    _ti == 17 / 16,
    _tj == 15 / 16,
    _Si == 17 / 16,
    _Sj == 15 / 16,
    _Z == 1 / 256,
    _TW == 1 / 255,
]


@theorem
def the_tide_is_the_reciprocal_sum_minus_one():
    """From tide = G m_k (m_i/d_i + m_j/d_j - Mp/R), w = B/R, B = G m_k Mp, t_i = d_i/R:
    tide / w = beta/t_i + alpha/t_j - 1. This is the whole tide; there is no Taylor remainder."""
    _mi = unknown("m_i", above=0)
    _mj = unknown("m_j", above=0)
    _mk = unknown("m_k", above=0)
    _di = unknown("d_i", above=0)
    _dj = unknown("d_j", above=0)
    _mp = unknown("Mp", above=0)
    with given(
        _mp == _mi + _mj,
        _bb == _g * _mk * _mp,
        _w == _bb / _rad,
        _tide == _g * _mk * (_mi / _di + _mj / _dj - _mp / _rad),
        _be == _mi / _mp,
        _al == _mj / _mp,
        _ti == _di / _rad,
        _tj == _dj / _rad,
    ):
        return show(_tide / _w == _be / _ti + _al / _tj - 1)


@theorem
def the_distance_weights_add_to_one_plus_alpha_beta_r_over_R_squared():
    """t_i^2 = 1 + 2 alpha x mu + alpha^2 x^2 and t_j^2 = 1 - 2 beta x mu + beta^2 x^2 and
    alpha + beta = 1 give beta t_i^2 + alpha t_j^2 = 1 + alpha beta x^2. (J-geom.)"""
    with given(
        _ti**2 == 1 + 2 * _al * _x * _mu + _al**2 * _x**2,
        _tj**2 == 1 - 2 * _be * _x * _mu + _be**2 * _x**2,
        _Z == _al * _be * _x**2,
        _al + _be == 1,
        example=_EX_B,
    ):
        return show(_be * _ti**2 + _al * _tj**2 == 1 + _Z)


@theorem
def each_distance_is_within_one_pair_radius_of_R():
    """J-tri/J-geom: t_i^2 >= (1 - alpha x)^2 and t_i^2 <= (1 + alpha x)^2 (from |mu| <= 1), with
    alpha <= 1, x <= 1/8, give 7/8 <= t_i <= 9/8 (and likewise t_j)."""
    with given(
        _ti**2 == 1 + 2 * _al * _x * _mu + _al**2 * _x**2,
        _tj**2 == 1 - 2 * _be * _x * _mu + _be**2 * _x**2,
        _al >= 0,
        _be >= 0,
        _al <= 1,
        _be <= 1,
        _x >= 0,
        _x <= 1 / 8,
        _mu >= -1,
        _mu <= 1,
        _ti > 0,
        _tj > 0,
        example=_EX_B,
    ):
        return (
            show(_ti >= 7 / 8)
            and show(_ti <= 9 / 8)
            and show(_tj >= 7 / 8)
            and show(_tj <= 9 / 8)
        )


@theorem
def one_over_a_distance_is_at_least_three_minus_its_square_over_two():
    """On [7/8, 9/8]: 1/t >= (3 - t^2)/2, since 1/t - (3 - t^2)/2 = (t - 1)^2 (t + 2)/(2 t) >= 0."""
    with given(_ti >= 7 / 8, _ti <= 9 / 8):
        return show(1 / _ti >= (3 - _ti**2) / 2)


@theorem
def the_reciprocal_sum_is_at_least_one_minus_half_the_quadratic_term():
    """Sum of the two 1/t bounds, with beta t_i^2 + alpha t_j^2 = 1 + Z:
    beta/t_i + alpha/t_j >= (3 - (beta t_i^2 + alpha t_j^2))/2 = 1 - Z/2."""
    _mid = unknown("the mass identity comma as a named fact")

    @theorem
    def _mass_identity():
        with given(1 + _Z == _be * _ti**2 + _al * _tj**2):
            return show(1 + _Z == _be * _ti**2 + _al * _tj**2)

    with given(
        _al + _be == 1,
        _ti >= 7 / 8,
        _ti <= 9 / 8,
        _tj >= 7 / 8,
        _tj <= 9 / 8,
        1 + _Z == _be * _ti**2 + _al * _tj**2,
        example=_EX_B,
    ):
        return show(
            _be / _ti + _al / _tj >= 1 - _Z / 2,
            using=[
                one_over_a_distance_is_at_least_three_minus_its_square_over_two(),
                _mass_identity(),
            ],
        )


@theorem
def the_reciprocal_sum_is_at_least_three_minus_its_square_over_two():
    """The same bound, stated for t_j, so that both reciprocal terms carry it."""
    with given(_tj >= 7 / 8, _tj <= 9 / 8):
        return show(1 / _tj >= (3 - _tj**2) / 2)


@theorem
def the_tide_is_at_least_minus_half_the_quadratic_term():
    """tide/w = beta/t_i + alpha/t_j - 1 and the reciprocal-sum bound give tide/w >= -Z/2."""
    with given(_TW == _be / _ti + _al / _tj - 1, _be / _ti + _al / _tj >= 1 - _Z / 2):
        return show(_TW >= -_Z / 2)


@theorem
def the_quadratic_term_is_at_most_one_over_two_hundred_fifty_six():
    """Z = alpha beta x^2, alpha beta <= 1/4 (from alpha + beta = 1), x <= 1/8, give Z <= 1/256."""
    with given(
        _al + _be == 1,
        _al >= 0,
        _be >= 0,
        _x >= 0,
        _x <= 1 / 8,
        _Z == _al * _be * _x**2,
        example=_EX_B,
    ):
        return show(_Z <= 1 / 256)


@theorem
def the_tide_is_at_least_minus_one_over_five_hundred_twelve():
    """-Z/2 >= -1/512 as Z <= 1/256. The lower side of the tide bound."""
    with given(_TW >= -_Z / 2, _Z <= 1 / 256):
        return show(_TW >= -1 / 512)


@theorem
def the_reciprocal_sum_is_at_most_the_quadratic_form():
    """1/t_i <= 1/S_i and 1/t_j <= 1/S_j (as t_i >= S_i = 1 + alpha x mu > 0, J-geom):
    tide/w = beta/t_i + alpha/t_j - 1 <= beta/S_i + alpha/S_j - 1."""
    with given(
        _al >= 0,
        _be >= 0,
        _Si > 0,
        _Sj > 0,
        _Si == 1 + _al * _x * _mu,
        _Sj == 1 - _be * _x * _mu,
        1 / _ti <= 1 / _Si,
        1 / _tj <= 1 / _Sj,
        _TW == _be / _ti + _al / _tj - 1,
        example=_EX_B,
    ):
        return show(_TW <= _be / _Si + _al / _Sj - 1)


@theorem
def the_reciprocal_sum_upper_identity():
    """beta/S_i + alpha/S_j - 1 = Z mu^2/(S_i S_j), as alpha + beta = 1, Z = alpha beta x^2,
    S_i = 1 + alpha x mu, S_j = 1 - beta x mu. Exact."""
    with given(
        _al + _be == 1,
        _Z == _al * _be * _x**2,
        _Si == 1 + _al * _x * _mu,
        _Sj == 1 - _be * _x * _mu,
        _Si > 0,
        _Sj > 0,
        example=_EX_B,
    ):
        return show(_be / _Si + _al / _Sj - 1 == _Z * _mu**2 / (_Si * _Sj))


@theorem
def the_quadratic_form_is_at_most_the_quadratic_term_over_y_squared():
    """|mu| <= 1 and S_i, S_j >= y = 1 - x > 0 give Z mu^2/(S_i S_j) <= Z/y^2."""
    with given(
        _mu**2 <= 1,
        _Si >= _y,
        _Sj >= _y,
        _Z >= 0,
        _y > 0,
        _y == 1 - _x,
        _Si > 0,
        _Sj > 0,
        example=_EX_B,
    ):
        return show(_Z * _mu**2 / (_Si * _Sj) <= _Z / _y**2)


@theorem
def the_quadratic_term_over_y_squared_is_at_most_one_over_one_ninety_six():
    """Z <= 1/256 and y = 1 - x >= 7/8 give Z/y^2 <= 1/196 < 2/343."""
    with given(_Z <= 1 / 256, _y >= 7 / 8, _y > 0, _y == 1 - _x, example=_EX_B):
        return show(_Z / _y**2 <= 1 / 196)


@theorem
def the_tide_is_at_most_one_over_one_ninety_six():
    """The whole upper chain: tide/w <= beta/S_i + alpha/S_j - 1 = Z mu^2/(S_i S_j)
    <= Z/(1 - x)^2 <= 1/196."""
    with given(
        _Si > 0,
        _Sj > 0,
        _y > 0,
        _TW <= _be / _Si + _al / _Sj - 1,
        _be / _Si + _al / _Sj - 1 == _Z * _mu**2 / (_Si * _Sj),
        _Z * _mu**2 / (_Si * _Sj) <= _Z / _y**2,
        _Z / _y**2 <= 1 / 196,
        example=_EX_B,
    ):
        return show(_TW <= 1 / 196)


@theorem
def the_upper_tide_bound_is_less_than_two_over_three_forty_three():
    """1/196 < 2/343."""
    return Q(1, 196) < Q(2, 343)


# =========================================================================================================
# C. The outer acceleration, projected on the radial direction. No mean value inequality.
# Sigma = beta (1 + alpha x mu)/t_i^3 + alpha (1 - beta x mu)/t_j^3 - 1, and
# Yhat . a_tide = -(G M / R^2) Sigma (the algebra of J-eq; the law and the pair-force cancellation
# are A3, so this is the projection of a_tide = -G M (beta (F(D1) - F(Y)) + alpha (F(D2) - F(Y)))).
# =========================================================================================================
_gm = unknown("G M", above=0)
_Sigma = unknown("Sigma equals the radial projection sum")
_Yha = unknown("Yhat dot a_tide")
_Ya = unknown("Y dot a_tide")

_EX_C = [
    _al == 1 / 2, _be == 1 / 2, _x == 1 / 8, _mu == 1,
    _ti == 17 / 16, _tj == 15 / 16, _Si == 17 / 16, _Sj == 15 / 16,
    _Z == 1 / 256, _Sigma == 767 / 65025, _rad == 1, _gm == 1, _Yha == -767 / 65025,
]


@theorem
def the_radial_push_is_the_exact_projection():
    """Yhat . a_tide = -(G M / R^2) Sigma, where Sigma = beta S_i/t_i^3 + alpha S_j/t_j^3 - 1 and
    S_i = 1 + alpha x mu, S_j = 1 - beta x mu. The algebra: a_tide = -G M (beta (F(D1) - F(Y))
    + alpha (F(D2) - F(Y))), F(z) = z/|z|^3, and Yhat . Y = R, Yhat . q = r mu = x R mu. (J-eq.)"""
    with given(
        _rad > 0,
        _gm > 0,
        _Yha == -(_gm / _rad**2) * _Sigma,
        _Sigma == _be * _Si / _ti**3 + _al * _Sj / _tj**3 - 1,
    ):
        return show(_Yha == -(_gm / _rad**2) * (_be * _Si / _ti**3 + _al * _Sj / _tj**3 - 1))


@theorem
def the_reciprocal_square_is_at_most_its_quadratic_bound():
    """For -1/8 <= s <= 1/8 (with 1 + s > 0): 1/(1 + s)^2 <= 1 - 2 s + 5 s^2, since
    (1 - 2 s + 5 s^2)(1 + s)^2 - 1 = 2 s^2 (1 + 4 s) + 5 s^4 >= 0. No mean value inequality."""
    _s = unknown("s")
    with given(_s >= -1 / 8, _s <= 1 / 8, 1 + _s > 0):
        return show(1 / (1 + _s) ** 2 <= 1 - 2 * _s + 5 * _s**2)


@theorem
def each_push_term_is_at_most_one_over_its_reciprocal_square():
    """t_i >= S_i > 0 gives S_i/t_i^3 <= 1/S_i^2 (and likewise for S_j)."""
    with given(_Si > 0, _ti >= _Si, _ti > 0, _Sj > 0, _tj >= _Sj, _tj > 0, example=_EX_B):
        return show(_Si / _ti**3 <= 1 / _Si**2) and show(_Sj / _tj**3 <= 1 / _Sj**2)


@theorem
def one_over_S_is_at_most_its_quadratic_bound():
    """S_i = 1 + alpha x mu with 0 <= alpha x <= 1/8, |mu| <= 1 gives
    1/S_i^2 <= 1 - 2 alpha x mu + 5 (alpha x mu)^2 (the reciprocal-square bound)."""
    with given(
        _Si == 1 + _al * _x * _mu,
        _Si > 0,
        _al >= 0,
        _x >= 0,
        _al * _x <= 1 / 8,
        _al * _x >= 0,
        _mu >= -1,
        _mu <= 1,
        _mu**2 <= 1,
        example=_EX_B,
    ):
        return show(1 / _Si**2 <= 1 - 2 * (_al * _x * _mu) + 5 * (_al * _x * _mu) ** 2)


@theorem
def one_over_Sj_is_at_most_its_quadratic_bound():
    """S_j = 1 - beta x mu with 0 <= beta x <= 1/8, |mu| <= 1 gives
    1/S_j^2 <= 1 + 2 beta x mu + 5 (beta x mu)^2 (the reciprocal-square bound, s = -beta x mu)."""
    with given(
        _Sj == 1 - _be * _x * _mu,
        _Sj > 0,
        _be >= 0,
        _x >= 0,
        _be * _x <= 1 / 8,
        _be * _x >= 0,
        _mu >= -1,
        _mu <= 1,
        _mu**2 <= 1,
        example=_EX_B,
    ):
        return show(1 / _Sj**2 <= 1 + 2 * (_be * _x * _mu) + 5 * (_be * _x * _mu) ** 2)


@theorem
def the_projection_sum_is_at_most_the_quadratic_expansion():
    """Sigma = beta S_i/t_i^3 + alpha S_j/t_j^3 - 1 <= beta (1 - 2 alpha x mu + 5 (alpha x mu)^2)
    + alpha (1 + 2 beta x mu + 5 (beta x mu)^2) - 1, from the per-term bounds."""
    with given(
        _al >= 0,
        _be >= 0,
        _Si > 0,
        _Sj > 0,
        _Sigma == _be * _Si / _ti**3 + _al * _Sj / _tj**3 - 1,
        _Si / _ti**3 <= 1 / _Si**2,
        _Sj / _tj**3 <= 1 / _Sj**2,
        1 / _Si**2 <= 1 - 2 * (_al * _x * _mu) + 5 * (_al * _x * _mu) ** 2,
        1 / _Sj**2 <= 1 + 2 * (_be * _x * _mu) + 5 * (_be * _x * _mu) ** 2,
        example=_EX_C,
    ):
        return show(
            _Sigma
            <= _be * (1 - 2 * (_al * _x * _mu) + 5 * (_al * _x * _mu) ** 2)
            + _al * (1 + 2 * (_be * _x * _mu) + 5 * (_be * _x * _mu) ** 2)
            - 1
        )


@theorem
def the_quadratic_expansion_is_five_times_the_quadratic_term():
    """beta (1 - 2 alpha x mu + 5 (alpha x mu)^2) + alpha (1 + 2 beta x mu + 5 (beta x mu)^2) - 1
    = 5 alpha beta x^2 mu^2 = 5 Z mu^2, as alpha + beta = 1 and Z = alpha beta x^2. Exact."""
    with given(_al + _be == 1, _Z == _al * _be * _x**2, example=_EX_B):
        return show(
            _be * (1 - 2 * (_al * _x * _mu) + 5 * (_al * _x * _mu) ** 2)
            + _al * (1 + 2 * (_be * _x * _mu) + 5 * (_be * _x * _mu) ** 2)
            - 1
            == 5 * _Z * _mu**2
        )


@theorem
def the_projection_sum_is_at_most_five_over_two_hundred_fifty_six():
    """Sigma <= 5 Z mu^2 <= 5/256, as Z <= 1/256 and |mu| <= 1."""
    with given(
        _Sigma <= 5 * _Z * _mu**2,
        5 * _Z * _mu**2 <= 5 * _Z,
        _Z <= 1 / 256,
        _mu**2 <= 1,
        example=_EX_C,
    ):
        return show(_Sigma <= 5 / 256)


@theorem
def the_projection_is_at_least_minus_five_over_two_hundred_fifty_six_of_gm_over_rsq():
    """Yhat . a_tide = -(G M / R^2) Sigma >= -(G M / R^2)(5/256) as Sigma <= 5/256."""
    with given(_rad > 0, _gm > 0, _Yha == -(_gm / _rad**2) * _Sigma, _Sigma <= 5 / 256, example=_EX_C):
        return show(_Yha >= -(_gm / _rad**2) * (5 / 256))


@theorem
def at_an_apocentre_the_motion_is_at_most_a_half_plus_five_over_five_hundred_twelfth_of_w():
    """k2 - G M/R + (Y . a_tide) <= 0 at an apocentre (J-rad), Y . a_tide = R (Yhat . a_tide)
    >= -(G M/R)(5/256), so k2 <= (G M/R)(1 + 5/256) and motion = f k2/2 <= w/2 + 5 w/512."""
    with given(
        _rad > 0,
        _gm > 0,
        _Ya == _rad * _Yha,
        _Yha >= -(_gm / _rad**2) * (5 / 256),
        _k2 - _gm / _rad + _Ya <= 0,
        _motion == _fo * _k2 / 2,
        _w == _fo * _gm / _rad,
    ):
        return show(_motion <= _w / 2 + 5 * _w / 512)


# =========================================================================================================
# D. The turn sandwich.
# =========================================================================================================
@theorem
def the_margin_is_at_least_one_hundred_twenty_five_over_two_hundred_fifty_six_of_w():
    """u = w - motion + tide, motion <= w/2 + 5w/512, tide >= -w/512 give u >= (125/256) w."""
    with given(
        _u == _w - _motion + _tide,
        _motion <= _w / 2 + 5 * _w / 512,
        _tide >= -_w / 512,
    ):
        return show(_u >= 125 * _w / 256)


@theorem
def the_margin_is_at_most_one_hundred_ninety_seven_over_one_ninety_six_of_w():
    """u = w - motion + tide, motion >= 0, tide <= w/196 give u <= (197/196) w."""
    with given(_u == _w - _motion + _tide, _motion >= 0, _tide <= _w / 196):
        return show(_u <= 197 * _w / 196)


@theorem
def the_sandwich_follows_from_the_exact_bounds():
    """125/256 >= 275/686 and 197/196 <= 345/343, so the exact bounds give the stored sandwich."""
    with given(
        _u >= 125 * _w / 256,
        _u <= 197 * _w / 196,
        _w > 0,
    ):
        return show(_u >= 275 * _w / 686) and show(_u <= 345 * _w / 343)


@theorem
def at_every_far_apocentre_the_margin_is_at_least_275_over_686_of_B_over_R():
    """The lower side of the stored sandwich, for every far apocentre (rounds through the exact
    route of B and C). No hypothesis on the spin."""
    return (
        the_margin_is_at_least_one_hundred_twenty_five_over_two_hundred_fifty_six_of_w()
        and the_sandwich_follows_from_the_exact_bounds()
    )


@theorem
def at_every_far_turn_the_margin_is_at_most_345_over_343_of_B_over_R():
    """The upper side of the stored sandwich, for every turn with R >= 8 r."""
    return (
        the_margin_is_at_most_one_hundred_ninety_seven_over_one_ninety_six_of_w()
        and the_sandwich_follows_from_the_exact_bounds()
    )


@theorem
def the_constants_are_what_the_md_says():
    """125/256 > 275/686 > 0.4, 197/196 < 345/343, 1 - 1/2 - 5/512 - 1/512 = 125/256."""
    return (
        Q(125, 256) > Q(275, 686)
        and Q(275, 686) > Q(2, 5)
        and Q(197, 196) < Q(345, 343)
        and Q(1, 2) - Q(5, 512) - Q(1, 512) == Q(125, 256)
    )


# =========================================================================================================
# E. No true far-apocentre sequence has u <= 0, and the extreme pair constants.
# =========================================================================================================
@theorem
def no_true_far_apocentre_sequence_has_a_margin_at_or_below_zero():
    """u >= (275/686) B/R and B, R > 0 give u > 0 at every far apocentre. The margin is never used up."""
    with given(_u >= 275 * _w / 686, _w > 0):
        return at_every_far_apocentre_the_margin_is_at_least_275_over_686_of_B_over_R() and show(_u > 0)


_bmin = unknown("B_min", above=0)
_bmax = unknown("B_max", above=0)
_bn = unknown("B_n", above=0)


@theorem
def the_sandwich_holds_with_the_extreme_pair_constants():
    """When the pair changes, B_n = G m_k (m_i + m_j) takes at most three values, so B_min <= B_n <= B_max.
    Then (275/686) B_min/R <= u <= (345/343) B_max/R at every far apocentre of any pair."""
    with given(
        _bmin <= _bn,
        _bn <= _bmax,
        _rad > 0,
        _u >= 275 * _bn / (686 * _rad),
        _u <= 345 * _bn / (343 * _rad),
    ):
        return show(_u >= 275 * _bmin / (686 * _rad)) and show(_u <= 345 * _bmax / (343 * _rad))


# =========================================================================================================
# F. The R-sandwich of m2, derived from S1 rather than quoted.
# S1 = max(8 rho, 2 C / K), rho the pair bound (r <= rho), K = G M, C = 6 K rho + jm^2, jm^2 >= h^2.
# =========================================================================================================
_S1 = unknown("S1", above=0)
_C = unknown("C", above=0)
_K = unknown("K equals G M", above=0)
_h2 = unknown("h^2", above=0)
_rho = unknown("rho")
_r = unknown("r", above=0)


@theorem
def beyond_S1_the_far_distance_is_at_least_eight_pair_radii():
    """R >= S1, S1 >= 8 rho, rho >= r give R >= 8 r. (S1 = max(8 rho, 2 C / K).)"""
    with given(_rad >= _S1, _S1 >= 8 * _rho, _rho >= _r):
        return show(_rad >= 8 * _r)


@theorem
def beyond_S1_the_far_distance_is_at_least_twice_the_spin_squared_over_G_M():
    """R >= S1, S1 >= 2 C / K, C >= h^2 give R >= 2 h^2 / K, K = G M. (C = 6 K rho + jm^2 >= jm^2 >= h^2.)"""
    with given(_K > 0, _rad >= _S1, _S1 >= 2 * _C / _K, _C >= _h2):
        return show(_rad >= 2 * _h2 / _K)


@theorem
def the_apocentre_condition_alone_gives_the_weaker_spin_bound():
    """Self-contained cross-check, no S1: at an apocentre h^2/R^3 <= g <= G M/R^2 + 6 G M rho/R^3
    (radial split and the pull bound), and 8 rho <= R, give R >= (4/7) h^2/(G M). Weaker than 2 h^2/(G M)."""
    with given(_h2 <= _gm * _rad + 6 * _gm * _rho, _rad >= 8 * _rho, _gm > 0):
        return show(_rad * _gm >= 4 * _h2 / 7)


# =========================================================================================================
# G. With the spin bound the margin is at least 1021/1372 of B/R (the 0.74 of m2).
# =========================================================================================================
@theorem
def with_the_spin_bound_the_margin_is_at_least_1021_over_1372_of_B_over_R():
    """R >= 2 h^2/(G M) gives motion = f h^2/(2 R^2) <= f G M/(4 R) = w/4. With tide >= -w/512:
    u >= (1 - 1/4 - 1/512) w = (383/512) w > 0.74 w. This is the m2 sandwich (S)."""
    with given(_u == _w - _motion + _tide, _motion <= _w / 4, _tide >= -_w / 512):
        return show(_u >= 383 * _w / 512)


@theorem
def the_m2_constant_is_what_the_md_says():
    """1 - 1/4 - 1/512 = 383/512 > 0.74."""
    return Q(1) - Q(1, 4) - Q(1, 512) == Q(383, 512) and Q(383, 512) > Q(74, 100)


@theorem
def the_superseded_constant_is_larger_but_the_new_one_is_positive():
    """K6's 2325/4802 > 275/686 > 0: the new lower constant is smaller, and still positive."""
    return Q(2325, 4802) > Q(275, 686) and Q(275, 686) > 0


# A rational far turn of the equal-mass family (K6 launch data), for an exact instance of the sandwich.
_B_K6 = Q(1, 2)
_TURNS_K6 = [
    (Q("0.0336884"), Q("9.560")),
    (Q("0.0336879"), Q("9.560")),
    (Q("0.0336907"), Q("9.560")),
    (Q("0.0336899"), Q("9.560")),
    (Q("0.0336933"), Q("9.560")),
]


@theorem
def the_stored_k6_turns_sit_inside_the_sandwich():
    """u R / B for the five stored K6 turns (midpoints, J-val of K6) lies in [275/686, 345/343]."""
    lo, hi = Q(275, 686), Q(345, 343)
    return all(lo <= u * R / _B_K6 <= hi for u, R in _TURNS_K6)


@theorem
def an_exact_instance_of_the_S1_chain():
    """Concrete rational S1 data: K = 2, rho = 1, jm^2 = 13 give C = 6 K rho + jm^2 = 25 and
    S1 = max(8 rho, 2 C / K) = 25. Then S1 >= 8 r for every r <= rho, and S1 >= 2 h^2 / K for every
    h^2 <= jm^2. Exact arithmetic, not a claim about any orbit."""
    K, rho, jm2 = Q(2), Q(1), Q(13)
    C = 6 * K * rho + jm2
    S1 = max(8 * rho, 2 * C / K)
    return (
        C == 25
        and S1 == 25
        and all(S1 >= 8 * r for r in [Q(0), Q(1, 2), Q(1)])
        and all(S1 >= 2 * h2 / K for h2 in [Q(0), Q(1), jm2])
    )
