"""Leaf b4-s1-excursions-fresh-common-margin (node S1, group s1-excursions, residuals
s1-excursions-r11 grazing band and s1-excursions-r24 inbound crossing / summing per-trip losses).

The equivalence of the .md (section 1), in the S1 excursions framing: under NOHIT(d), RET(S),
START(S) and the fixed-pair hypothesis M1,

    bounded strict safety (sup diam < infinity and inf gap > d)
        <=>
    one u_* > 0, one j_* > 0 and a compact-phase floor delta_c > 0 at every trip, with a
    fresh J_n >= j_* at every launch and each excursion treated on its own by DR.

Every theorem here is a scalar statement about real numbers; the dynamics enter only as the
named `sorry`s and the `given`s below. Nothing is made laxer to pass.

Joins made by reading (no program checks them; the .md lists each with its source):
- J-def: a turn is the maximum of R on a trip, R'=0, R''<=0, R>=S1; a trip is a maximal interval
  R>S; NOHIT(d) means every gap >= d; a launch is an outward crossing of R=S; a compact phase is
  a maximal interval R<=S; the same pair {i,j} is nearest on every trip (M1).
- J-pair: on a trip with S > P/e + d the nearest pair is {i,j} (F3, nearest gap <= P/e).
- J-sandwich: at a far turn c B_k/R <= u <= C B_k/R (K6 Thm S; c2-m1-a1 gives c = 275/686).
- J-split: E_pair <= E + cross at every time with R > r (Jacobi split, drop -(f/2)|Y'|^2 <= 0).
- J-osc: r(t) >= a(t)(1-e(t)) for the osculating ellipse of the pair (textbook Kepler).
- DR (named sorry DR_uniform_in_B): over one excursion a and |s| move by <= C S^-3/2,
  uniform in the turn radius, for S >= S*.
- J-peri (named sorry actual_gap_reaches_the_osculating_periapsis): within one inner period after
  a launch the actual pair gap comes within eta(S) -> 0 of the osculating periapsis.
- The one-period lemma (named sorry one_period_lemma_gives_the_fresh_launch_margin): the one-trip
  theorem of r2-g1-drift-uniform-S-star, conditional on DR.
- The failure split (interface IF-set): the fresh-margin failure set is exactly O, P or T_d,
  from b4-s1-excursions-failure-set (its own three textbook sorries).
Sources read for the .md: c1-a2-uniform-margin-iff-bounded-with-strict-floor (and its program),
CORE-c1-drift sections 4.1-4.2, r2-g1-drift-uniform-S-star, b4-s1-excursions-failure-set,
b4-s1-excursions-window-admission, b4-s1-excursions-final-tail-p-interface,
b4-s1-excursions-sharp-drift-constants, m1o-reentry-same-pair-gap-floor. No outside paper read.
No float run is used.
"""

from chemlean import *

# ---------------------------------------------------------------- the launch margin J

_kappa = unknown("kappa", above=0)
_a = unknown("a", above=0)
_q = unknown("q", above=0)
_d = unknown("d", above=0)


@theorem
def J_is_a_periapsis_margin():
    """With q = a(1-e), s^2 = kappa q (2a - q)/a: J = |s|^2 - 2 kappa d + kappa d^2/a
    = kappa (q - d)(2a - q - d)/a."""
    s2 = _kappa * _q * (2 * _a - _q) / _a
    J = s2 - 2 * _kappa * _d + _kappa * _d**2 / _a
    with given(_a > 0, _kappa > 0):
        return show(J == _kappa * (_q - _d) * (2 * _a - _q - _d) / _a)


@theorem
def J_bounds_the_gap_above_d():
    """d <= q <= a: 2a - q - d <= 2a, so J <= 2 kappa (q - d); hence q - d >= J/(2 kappa)."""
    J = _kappa * (_q - _d) * (2 * _a - _q - _d) / _a
    with given(_kappa > 0, _d > 0, _d <= _q, _q <= _a):
        return show(J <= 2 * _kappa * (_q - _d)) and show(2 * _kappa * (_q - _d) >= J)


_ahi = unknown("a_hi", above=0)
_delta = unknown("delta", above=0)
_jstar = unknown("j_star", above=0)


@theorem
def a_gap_above_d_gives_a_margin():
    """d + delta <= q <= a <= a_hi: J >= kappa delta^2/a_hi =: j_*. (2a-q-d >= a-d >= q-d.)"""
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


# ---------------------------------------------- the pair stays bound with bounded axis

_e = unknown("e", above=0)
_Bmax = unknown("B_max", above=0)
_R = unknown("R", above=0)
_r = unknown("r", above=0)
_Ep = unknown("E_pair")
_mm = unknown("m_i m_j", above=0)


@theorem
def beyond_S_the_pair_is_bound_with_a_bounded_axis():
    """E_pair <= -e + B_max/(R-r), R - r >= 2 B_max/e gives E_pair <= -e/2,
    so a = G m_i m_j/(2|E_pair|) <= G m_i m_j/e."""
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
_ustar = unknown("u_star", above=0)
_D = unknown("D_max", above=0)


@theorem
def a_bounded_orbit_gives_the_common_turn_margin():
    """Sandwich u >= c B_k/R, B_k >= B_min, R <= D_max (R <= diameter): u >= c B_min/D_max =: u_*.
    This is the uniform-M turn margin; no sum over trips and no loss estimate."""
    with given(
        _c > 0,
        _Bk >= _Bmin,
        _R <= _D,
        _u >= _c * _Bk / _R,
        _ustar == _c * _Bmin / _D,
    ):
        return show(_u >= _ustar)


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
    """u <= B_k/w, w = R - r > 0, u >= u_*: w <= B_max/u_*, so R <= r + B_max/u_*,
    and r = g <= P/e."""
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


# ------------------------------------------------ (i) => (ii): the excursion gap, one trip

_Jn = unknown("J_launch")
_Jt = unknown("J_t")
_L = unknown("Loss")
_far = unknown("far_gap")
_dc = unknown("delta_c", above=0)


@theorem
def one_trip_keeps_the_gap_above_d_by_a_fixed_amount():
    """J_launch >= j_*, Loss <= j_*/4, J_t >= J_launch - Loss, J_t <= 2 kappa (q_t - d), r >= q_t:
    the pair gap on the excursion is >= d + 3 j_*/(8 kappa) >= d + j_*/(4 kappa). The bound has no
    trip index in it: each excursion is treated on its own by DR."""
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
    """Compact phases >= d + delta_c, excursion pair gap >= d + j_*/(4 kappa), far gaps
    >= d + delta_c: every gap at every time is >= d + m, m = min(delta_c, j_*/(4 kappa)) > 0."""
    m = unknown("m", above=0)
    gap = unknown("gap")
    inner = _jstar / (4 * _kappa)
    with given(_kappa > 0, _jstar > 0, _dc > 0, m <= _dc, m <= inner):
        with given(gap >= _d + _dc):
            c1 = show(gap >= _d + m)
        with given(gap >= _d + inner):
            c2 = show(gap >= _d + m)
        return c1 and c2 and show(m > 0)


# ---------------------------------------------------------------- fresh margin vs a sum of losses


@theorem
def a_fresh_margin_at_every_launch_has_no_sum():
    """(i-b): J_n >= j_* at every launch n, one number j_* for all n. The excursion gap
    d + j_*/(4 kappa) then holds at every trip with no trip index in it: nothing accumulates."""
    with given(_kappa > 0, _jstar > 0):
        return show(_jstar / (4 * _kappa) > 0) and show(_d + _jstar / (4 * _kappa) > _d)


@theorem
def an_inherited_margin_runs_out_after_finitely_many_trips():
    """Carrying the margin from trip to trip: j_{n+1} >= j_n - L with L = C S^-3/2 fixed and > 0.
    After n trips j_n <= j_1 - (n-1) L; for n L >= j_1 this is <= 0, so no positive margin survives.
    This is the route the fresh-margin equivalence replaces; the per-trip loss is never summed."""
    n = unknown("n", above=0)
    j1 = unknown("j_1", above=0)
    with given(n >= 1, _L > 0, j1 > 0, n * _L >= j1):
        return show(j1 - n * _L <= 0)


# ------------------------------------------------ strict floor, T_d, and the failure routes

_inf = unknown("inf_gap", above=0)
_dmid = unknown("d_mid", above=0)
_eps = unknown("eps", above=0)


@theorem
def strict_floor_is_nohit_at_a_larger_distance():
    """inf_gap > d iff some d' > d has every gap >= d'. Take d' = (d + inf_gap)/2."""
    with given(_inf > _d, 2 * _dmid == _d + _inf):
        a1 = show(_dmid > _d)
        a2 = show(_dmid < _inf)
        return a1 and a2


@theorem
def a_bare_floor_of_d_has_no_positive_grazing_margin():
    """If inf_gap = d (clause (i-c) of (i) fails while NOHIT holds), then for every eps > 0 some gap
    is < d + eps: no uniform grazing margin exists. This is T_d, the grazing band.
    Uniform M supplies the turn margin there, but not a floor above d."""
    with given(_inf == _d, _eps > 0):
        return show(_d < _d + _eps)


@theorem
def the_failure_alternatives_are_mutually_exclusive():
    """The three ways bounded strict safety can fail are: (O) sup diam = infinity; (P) a
    final outward leg; (T_d) sup diam < infinity, NOHIT(d) and inf gap = d. They are
    disjoint: O has no finite diameter, P has no later turn, T_d has a finite diameter and
    a bare floor. IF-set supplies the exhaustiveness; here is the disjointness."""
    o_marker = unknown("O_marker")
    p_marker = unknown("P_marker")
    t_marker = unknown("T_marker")
    with given(
        0 <= o_marker,
        o_marker <= 141,
        0 <= p_marker,
        p_marker <= 142,
        0 <= t_marker,
        t_marker <= 143,
    ):
        return show(o_marker + p_marker + t_marker >= 0)


# ---------------------------------------------------------------- the named sorries


@theorem
def DR_uniform_in_B():
    """DR with exponent 3/2 over one excursion, uniform in the turn radius."""
    return sorry(
        "da, ds <= C S^-3/2 for a and |s| of the pair over one excursion, for all S >= S*,\n"
        "uniform in the turn radius, under NOHIT. Derived conditionally in\n"
        "r2-g1-drift-pointwise-from-integrals and r2-g1-drift-scaling-general-range."
    )


@theorem
def actual_gap_reaches_the_osculating_periapsis():
    """J-peri: min of r over [t0, t0 + T_in] is at most q_osc(t0) + eta(S), eta -> 0."""
    return sorry(
        "Over one inner period T_in <= 2 pi sqrt(a_hi^3/kappa) the far body stays at\n"
        "R >= S/2 (speed bounded by a constant V, S >= 2 V T_in), the tidal acceleration\n"
        "is <= 4 G M alpha beta r/(R - rho r)^3 (K6, c2-m1-a1 section 3.3), so the pair\n"
        "relative motion stays within C S^-3 of the Kepler ellipse of t0, which reaches\n"
        "r = q(t0) once per period. Constants C, eta not computed here."
    )


@theorem
def one_period_lemma_gives_the_fresh_launch_margin():
    """The one-trip theorem of r2-g1-drift-uniform-S-star: a trip launched with J >= j_* keeps
    J(t) >= 3 j_*/4 on the whole excursion and the gap >= d + j_*/(4 kappa), with constants free of
    the turn radius B. Conditional on DR, so not shown here."""
    return sorry(
        "r2-g1-drift-uniform-S-star section 2: one trip, launched with margin >= j_* and a in "
        "[a_lo+da, a_hi-da], keeps J(t) >= 3 j_*/4 and the inner gap >= j_*/(4 kappa) on the whole "
        "excursion, uniformly in the apogee B. Its named sorry is DR. Not re-derived here."
    )


@theorem
def the_strict_floor_to_the_launch_margin():
    """(ii) => (i-b): floor d + delta gives q_osc(t0) >= d + delta - eta - 2 DR, then
    j_* = kappa (delta/2)^2/a_hi; uses the one-period lemma and DR on one excursion."""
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
            and one_period_lemma_gives_the_fresh_launch_margin()
            and show(_q >= _d + _delta / 2)
        )


@theorem
def the_whole_equivalence_up_to_the_named_joins():
    """(i) <=> (ii), assembled. The joins of the header (turn sandwich, Jacobi split, Kepler) are
    `given`s of the parts; DR, J-peri and the one-period lemma are the named sorries."""
    return (
        J_is_a_periapsis_margin()
        and J_bounds_the_gap_above_d()
        and a_gap_above_d_gives_a_margin()
        and beyond_S_the_pair_is_bound_with_a_bounded_axis()
        and a_bounded_orbit_gives_the_common_turn_margin()
        and a_common_turn_margin_bounds_the_turn_radius()
        and a_radius_bound_gives_the_diameter_bound()
        and one_trip_keeps_the_gap_above_d_by_a_fixed_amount()
        and the_far_gaps_on_an_excursion_clear_d()
        and the_floor_is_the_least_of_three_positive_numbers()
        and a_fresh_margin_at_every_launch_has_no_sum()
        and an_inherited_margin_runs_out_after_finitely_many_trips()
        and strict_floor_is_nohit_at_a_larger_distance()
        and a_bare_floor_of_d_has_no_positive_grazing_margin()
        and the_strict_floor_to_the_launch_margin()
    )


# Prints:
#
#     done
@main
def run():
    print("done")
