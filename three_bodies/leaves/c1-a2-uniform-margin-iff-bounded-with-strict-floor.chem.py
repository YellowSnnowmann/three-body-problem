"""Leaf c1-a2: a margin common to all trips is the same as a bounded orbit with a strict floor.

Setting: G kept, masses positive, E < 0, e = -E, hit distance d, pair {i,j}, far body k,
B_k = G m_k (m_i + m_j), kappa = G (m_i + m_j), P = m1 m2 + m1 m3 + m2 m3.
J = |s|^2 - 2 kappa d + kappa d^2 / a is the launch margin of r2-g1-drift-uniform-S-star.

This file checks the arithmetic of the proof. The dynamics enter only as named `sorry`s and `given`s.

Hand joins (no program checks them; the .md derives or quotes each):
- J-def: a turn is the maximum of R on a trip, R' = 0 and R'' <= 0, and NOHIT means every gap >= d.
- Turn sandwich: c B/R <= u <= C B/R at a far turn (K6 Thm S; c2-m1-a1 gives c = 275/686). Taken as `given`.
- Jacobi split E = E_pair + (f/2)|Y'|^2 - cross, so E_pair <= E + cross at any time (`sorry` in
  m2-turn-margin-formula, checked as algebra in c2-m1-a1). Taken as `given`.
- Kepler: r >= a(1-e) for the osculating ellipse, s^2 = kappa a (1-e^2), E_pair = -G m_i m_j/(2a).
- DR (drift of a and |s| over one excursion, exponent 3/2) is the named `sorry` DR_uniform_in_B.
- J-peri: over one inner period at R >= S/2 the actual gap comes within eta(S) of the osculating
  periapsis. Named `sorry` actual_gap_reaches_the_osculating_periapsis.
Sources: none read afresh; K3, K6, c2-m1-a1, uniform-S-star are leaves of this repo (read, see the .md).
"""

from chemlean import *

# ---------------------------------------------------------------- the launch margin J

_kappa = unknown("kappa", above=0)
_a = unknown("a", above=0)
_q = unknown("q", above=0)
_d = unknown("d", above=0)


@theorem
def J_is_a_periapsis_margin():
    """With q = a(1-e), s^2 = kappa q (2a - q)/a: J = kappa (q - d)(2a - q - d)/a."""
    s2 = _kappa * _q * (2 * _a - _q) / _a
    J = s2 - 2 * _kappa * _d + _kappa * _d**2 / _a
    with given(_a > 0, _kappa > 0):
        return show(J == _kappa * (_q - _d) * (2 * _a - _q - _d) / _a)


@theorem
def J_is_at_most_twice_kappa_times_the_gap_above_d():
    """d <= q <= a: J <= 2 kappa (q - d), so q - d >= J/(2 kappa)."""
    J = _kappa * (_q - _d) * (2 * _a - _q - _d) / _a
    with given(_kappa > 0, _d > 0, _d <= _q, _q <= _a):
        a1 = show(2 * _a - _q - _d <= 2 * _a)
        a2 = show(J <= 2 * _kappa * (_q - _d))
        return a1 and a2


_ahi = unknown("a_hi", above=0)
_delta = unknown("delta", above=0)
_jstar = unknown("j_star", above=0)


@theorem
def a_gap_above_d_gives_a_margin():
    """d + delta <= q <= a <= a_hi: J >= kappa delta^2 / a_hi =: j_*. (2a-q-d >= a-d >= q-d.)"""
    J = _kappa * (_q - _d) * (2 * _a - _q - _d) / _a
    with given(
        _kappa > 0,
        _d > 0,
        _delta > 0,
        _q >= _d + _delta,
        _q <= _a,
        _a <= _ahi,
        _jstar * _ahi == _kappa * _delta**2,
    ):
        a1 = show(2 * _a - _q - _d >= _q - _d)
        a2 = show(J >= _kappa * (_q - _d) ** 2 / _a)
        a3a = show((_q - _d) ** 2 >= _delta**2)
        a3b = show(_kappa * _delta**2 / _a >= _kappa * _delta**2 / _ahi)
        a3c = show(_kappa * (_q - _d) ** 2 / _a >= _kappa * _delta**2 / _a)
        a3 = show(_kappa * (_q - _d) ** 2 / _a >= _jstar)
        return a1 and a2 and a3a and a3b and a3c and a3


# ---------------------------------------------------------------- the axis range from the energy

_e = unknown("e", above=0)
_Bmax = unknown("B_max", above=0)
_R = unknown("R", above=0)
_r = unknown("r", above=0)
_Ep = unknown("E_pair")
_mm = unknown("m_i m_j", above=0)


@theorem
def beyond_S_the_pair_is_bound_with_a_bounded_axis():
    """E_pair <= -e + B_max/(R-r), R - r >= 2 B_max/e: E_pair <= -e/2, so a = G m_i m_j/(2|E_pair|) <= G m_i m_j/e."""
    with given(_R > _r):
        with given(
            _R - _r >= 2 * _Bmax / _e,
            _Ep <= -_e + _Bmax / (_R - _r),
            _Ep < 0,
        ):
            a1 = show(_Bmax / (_R - _r) <= _e / 2)
            a2 = show(_Ep <= -_e / 2)
            with given(_a == _mm / (-2 * _Ep)):
                a3 = show(_a <= _mm / _e)
            return a1 and a2 and a3


# ---------------------------------------------------------------- (ii) => (i): the turn side

_Bmin = unknown("B_min", above=0)
_Bk = unknown("B_k", above=0)
_u = unknown("u", above=0)
_c = unknown("c", above=0)
_C = unknown("C", above=0)
_D = unknown("D_max", above=0)
_ustar = unknown("u_star", above=0)


@theorem
def a_bounded_orbit_gives_the_common_turn_margin():
    """Sandwich u >= c B_k/R, B_k >= B_min, R <= D_max (R <= diameter): u >= c B_min/D_max =: u_*."""
    with given(
        _c > 0,
        _Bk >= _Bmin,
        _R <= _D,
        _u >= _c * _Bk / _R,
        _ustar == _c * _Bmin / _D,
    ):
        return show(_u >= _ustar)


# ---------------------------------------------------------------- (i) => (ii): the turn side

_Rturn = unknown("R_turn", above=0)
_S = unknown("S", above=0)
_g = unknown("g", above=0)
_P = unknown("P", above=0)
_Dbound = unknown("D_bound", above=0)
_dik = unknown("dik", above=0)
_djk = unknown("djk", above=0)


_w = unknown("w", above=0)


@theorem
def a_common_turn_margin_bounds_the_turn_radius():
    """u <= B_k/w, w = R - r > 0, u >= u_*: w <= B_max/u_*, so R <= r + B_max/u_*, and r = g <= P/e."""
    with given(
        _w == _R - _r,
        _Bk <= _Bmax,
        _u <= _Bk / _w,
        _u >= _ustar,
        _g * _e <= _P,
        _r == _g,
    ):
        a1 = show(_w <= _Bk / _u)
        a2 = show(_R <= _r + _Bmax / _ustar)
        a3 = show(_r <= _P / _e)
    return a1 and a2 and a3


@theorem
def a_radius_bound_gives_the_diameter_bound():
    """g <= P/e, R <= S', d_ik, d_jk <= R + g: every gap is <= S' + P/e."""
    Sp = unknown("S_prime", above=0)
    with given(
        _g <= _P / _e,
        _R <= Sp,
        _dik <= _R + _g,
        _djk <= _R + _g,
        _Dbound == Sp + _P / _e,
    ):
        return show(_dik <= _Dbound) and show(_djk <= _Dbound) and show(_g <= _Dbound)


# ---------------------------------------------------------------- (i) => (ii): the gap side

_Jn = unknown("J_launch")
_Jt = unknown("J_t")
_L = unknown("Loss")
_far = unknown("far_gap")
_dprime = unknown("d_floor")
_dc = unknown("delta_c", above=0)


@theorem
def one_trip_keeps_the_gap_above_d_by_a_fixed_amount():
    """J_launch >= j_*, Loss <= j_*/4, J_t >= J_launch - Loss, J_t <= 2 kappa (q_t - d), r >= q_t:
    the pair gap on the excursion is >= d + 3 j_*/(8 kappa) >= d + j_*/(4 kappa)."""
    q_t = unknown("q_t", above=0)
    r_t = unknown("r_t", above=0)
    with given(
        _kappa > 0,
        _jstar > 0,
        _Jn >= _jstar,
        _L >= 0,
        _L <= _jstar / 4,
        _Jt >= _Jn - _L,
        _Jt <= 2 * _kappa * (q_t - _d),
        r_t >= q_t,
    ):
        a1 = show(_Jt >= 3 * _jstar / 4)
        a2 = show(q_t - _d >= 3 * _jstar / (8 * _kappa))
        a3 = show(r_t - _d >= _jstar / (4 * _kappa))
        return a1 and a2 and a3


@theorem
def the_far_gaps_on_an_excursion_clear_d():
    """R >= S, r <= P/e, S >= P/e + d + delta_c: both far gaps are >= R - r >= d + delta_c."""
    with given(_R >= _S, _r <= _P / _e, _S >= _P / _e + _d + _dc, _far >= _R - _r):
        return show(_far >= _d + _dc)


@theorem
def the_floor_is_the_least_of_three_positive_numbers():
    """Compact phases >= d + delta_c, excursion pair gap >= d + j_*/(4 kappa), far gaps >= d + delta_c:
    every gap at every time is >= d + m with m = min(delta_c, j_*/(4 kappa)) > 0."""
    m = unknown("m", above=0)
    gap = unknown("gap")
    inner = _jstar / (4 * _kappa)
    with given(_kappa > 0, _jstar > 0, _dc > 0, m <= _dc, m <= inner):
        with given(gap >= _d + _dc):
            c1 = show(gap >= _d + m)
        with given(gap >= _d + inner):
            c2 = show(gap >= _d + m)
        return c1 and c2 and show(m > 0)


# ---------------------------------------------------------------- strict floor and the failure set

_inf = unknown("inf_gap", above=0)
_dmid = unknown("d_mid", above=0)


@theorem
def strict_floor_is_nohit_at_a_larger_distance():
    """inf_gap > d iff some d' > d has every gap >= d'. Take d' = (d + inf_gap)/2."""
    with given(_inf > _d, 2 * _dmid == _d + _inf):
        a1 = show(_dmid > _d)
        a2 = show(_dmid < _inf)
        return a1 and a2


# ---------------------------------------------------------------- the named sorries


@theorem
def DR_uniform_in_B():
    """DR with exponent 3/2 over one excursion, uniform in the turn radius (r2-g1 leaves, conditional)."""
    return sorry(
        "da, ds <= C S^-3/2 for a and |s| of the pair over one excursion, for all S >= S*, uniform in the "
        "turn radius, under NOHIT. Derived conditionally in r2-g1-drift-pointwise-from-integrals and "
        "r2-g1-drift-scaling-general-range. Not re-derived here."
    )


@theorem
def actual_gap_reaches_the_osculating_periapsis():
    """J-peri: min of r over [t0, t0 + T_in] is at most q_osc(t0) + eta(S), eta(S) -> 0 as S -> infinity."""
    return sorry(
        "Over one inner period T_in <= 2 pi sqrt(a_hi^3/kappa) the far body stays at R >= S/2 (speed bounded by "
        "a constant V, S >= 2 V T_in), the tidal acceleration is <= 4 G M alpha beta r/(R - rho r)^3 (K6, "
        "c2-m1-a1 section 3.3), so the pair relative motion stays within C S^-3 of the Kepler ellipse of t0, "
        "which reaches r = q(t0) once per period. Constants C, eta not computed here."
    )


@theorem
def the_strict_floor_to_the_launch_margin():
    """(ii) => J >= j_*: floor d + delta gives q_osc(t0) >= d + delta - eta - 2 DR, then j_* = kappa (delta/2)^2/a_hi."""
    eta, dr = unknown("eta", above=0), unknown("dr_total", above=0)
    with given(
        _delta > 0,
        _q >= _d + _delta - eta - dr,
        eta <= _delta / 4,
        dr <= _delta / 4,
    ):
        return (
            actual_gap_reaches_the_osculating_periapsis()
            and DR_uniform_in_B()
            and show(_q >= _d + _delta / 2)
        )


@theorem
def the_whole_equivalence_up_to_the_named_joins():
    return (
        J_is_a_periapsis_margin()
        and J_is_at_most_twice_kappa_times_the_gap_above_d()
        and a_gap_above_d_gives_a_margin()
        and beyond_S_the_pair_is_bound_with_a_bounded_axis()
        and a_bounded_orbit_gives_the_common_turn_margin()
        and a_common_turn_margin_bounds_the_turn_radius()
        and a_radius_bound_gives_the_diameter_bound()
        and one_trip_keeps_the_gap_above_d_by_a_fixed_amount()
        and the_far_gaps_on_an_excursion_clear_d()
        and the_floor_is_the_least_of_three_positive_numbers()
        and strict_floor_is_nohit_at_a_larger_distance()
        and the_strict_floor_to_the_launch_margin()
    )
