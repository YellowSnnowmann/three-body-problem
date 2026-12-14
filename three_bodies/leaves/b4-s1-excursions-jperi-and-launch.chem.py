"""Leaf b4-s1-excursions-jperi-and-launch: J-peri, the launch margin J, and the two-factor case.

Covers s1-excursions residuals s1-excursions-r25 (the c1-a1 launch margin J from a strict gap floor)
and s1-excursions-r26 (the c1-a2 J-peri step) of B-NONH-AUDIT.md section 3, plus the previously
uncovered q_p < d alternative (c1-a1 correction 1) and the START(S) hypothesis (c1-a2 section 1).

Everything that is a statement about numbers is checked here. The analytic steps (operator norm of
DF, the Volterra comparison, the existence/continuation of the Kepler and true motions, the energy
split) are named `sorry`s at the end and are proved by hand in the markdown.

Joins made by reading (no program checks them; the markdown lists them in full):
- J-set: equations of motion q'' = -kappa q/r^3 + T, Y'' = -m_tot[l2 F(Y+l1 q) + l1 F(Y-l2 q)] and
the
  Jacobi split E = E_pair + (f/2)|Y'|^2 - m_k[m_i/d_i + m_j/d_j] of s1-tidal-force.../c2-m1-a1.
- J-op: ||DF(z)|| = 2/|z|^3 (the eigenvalue fact of s1 section 2). The operator norm, not scalar.
- J-kepler: textbook Kepler facts r_K <= Q = a(1+e), min over a period of r_K is q_p = a(1-e),
  |s|^2 = kappa a(1-e^2), period T_in = 2 pi sqrt(a^3/kappa) <= T_m = 2 pi sqrt(a_hi^3/kappa).
- J-osc: r(t) lies on the osculating ellipse, r <= a(1+e) <= 2 a_hi.
- J-instantiate: chemlean does not link the unknowns of different theorems; the assemblies join with
`and`.
Sources: s1-tidal-force-and-potential-bounds-general (read), c1-a1-launch-J-from-strict-gap-floor
(read), c1-a2-uniform-margin-iff-bounded-with-strict-floor (read), r2-g1-drift-uniform-S-star
(read),
m1o-reentry-same-pair-gap-floor (read). No outside paper. No float run.
"""

from chemlean import *

# ---- Part 0. the exact factorisation of J

_kappa = unknown("kappa", above=0)
_a = unknown("a", above=0)
_alo = unknown("a_lo", above=0)
_ahi = unknown("a_hi", above=0)
_d = unknown("d", above=0)
_e = unknown("e")
_mk = unknown("m_k", above=0)


@theorem
def J_factorisation():
    """J = |s|^2 - 2 kappa d + kappa d^2/a, |s|^2 = kappa a (1-e^2), equals
    (kappa/a)(q_p-d)(Q-d)."""
    with given(_a > 0, _kappa > 0):
        J = _kappa * _a * (1 - _e**2) - 2 * _kappa * _d + _kappa * _d**2 / _a
        q = _a * (1 - _e)
        Q = _a * (1 + _e)
        return show(_kappa / _a * (q - _d) * (Q - _d) == J)


@theorem
def J_is_also_the_pericentre_form():
    """J = kappa (q_p-d)(Q-d)/a = kappa (q_p-d)(2a - q_p - d)/a with q_p = a(1-e)."""
    with given(_a > 0, _kappa > 0):
        q = _a * (1 - _e)
        J = _kappa / _a * (q - _d) * (_a * (1 + _e) - _d)
        return show(_kappa * (q - _d) * (2 * _a - q - _d) / _a == J)


@theorem
def the_apocentre_clears_d_when_the_pericentre_does():
    """q_p >= d, e >= 0, a >= d: Q - d = a(1+e) - d >= a - d >= 0, so the sign of J is the sign of
    q_p-d."""
    with given(_kappa > 0, _a > 0, _e >= 0, _a >= _d, _a * (1 - _e) >= _d):
        q = _a * (1 - _e)
        Q = _a * (1 + _e)
        J = _kappa / _a * (q - _d) * (Q - _d)
        return show(Q - _d >= 0) and show(J >= 0)


@theorem
def a_pericentre_below_d_makes_the_margin_nonpositive():
    """q_p < d and Q - d >= 0: J = (kappa/a)(q_p-d)(Q-d) <= 0, and J < 0 unless Q = d.
    This is the q_p < d alternative."""
    with given(_kappa > 0, _a > 0, _a * (1 + _e) - _d >= 0, _a * (1 - _e) < _d):
        q = _a * (1 - _e)
        Q = _a * (1 + _e)
        J = _kappa / _a * (q - _d) * (Q - _d)
        return show(J <= 0)


@theorem
def two_factor_bound_positive_regime():
    """q_p - d >= eta >= 0 and (Q-d)/a >= 1 - d/a_lo: J = kappa (q_p-d)(Q-d)/a >= kappa (1-d/a_lo)
    eta."""
    eta = unknown("eta")
    with given(
        _e >= 0,
        _e < 1,
        _a >= _alo,
        _alo >= _d,
        eta >= 0,
        _a * (1 - _e) - _d >= eta,
        (_a * (1 + _e) - _d) / _a >= 1 - _d / _alo,
    ):
        q = _a * (1 - _e)
        Q = _a * (1 + _e)
        J = _kappa / _a * (q - _d) * (Q - _d)
        return show(_kappa * (1 - _d / _alo) * eta <= J)


@theorem
def the_apocentre_factor_is_at_least_one_minus_d_over_a_lo():
    """a >= a_lo >= d > 0 and Q = a(1+e) >= a: (Q-d)/a >= 1 - d/a >= 1 - d/a_lo >= 0."""
    with given(_a > 0, _d > 0, _alo >= _d, _a >= _alo, _e >= 0):
        Q = _a * (1 + _e)
        s1 = show((Q - _d) / _a >= 1 - _d / _a)
        s2 = show(1 - _d / _a >= 1 - _d / _alo)
        s3 = show(1 - _d / _alo >= 0)
        return s1 and s2 and s3


@theorem
def two_factor_bound_negative_regime():
    """q_p - d >= eta, eta < 0, (Q-d)/a <= 2 a_hi/a_lo: J = kappa (q_p-d)(Q-d)/a >= kappa eta (2
        a_hi/a_lo).

    This is the exact two-factor form in the regime eta < 0; it is weaker (more negative) than
    kappa(1-d/a_lo)eta, which is why the claimed simple bound needs eta >= 0 (see the vacuity
        theorem)."""
    eta = unknown("eta")
    with given(
        _e >= 0,
        _e < 1,
        _a >= _alo,
        _alo >= _d,
        eta < 0,
        _a * (1 - _e) - _d >= eta,
        (_a * (1 + _e) - _d) / _a <= 2 * _ahi / _alo,
    ):
        q = _a * (1 - _e)
        Q = _a * (1 + _e)
        J = _kappa / _a * (q - _d) * (Q - _d)
        fac = (Q - _d) / _a
        s1 = show(q - _d >= eta)
        s2 = show(fac >= 0)
        s3 = show(_kappa * eta * fac <= J, using=[q - _d >= eta, fac >= 0])
        s4 = show(
            _kappa * eta * fac >= _kappa * eta * (2 * _ahi / _alo),
            using=[fac <= 2 * _ahi / _alo, eta < 0],
        )
        return s1 and s2 and s3 and s4


@theorem
def the_apocentre_factor_is_at_most_two_a_hi_over_a_lo():
    """Q = a(1+e) <= 2a <= 2 a_hi, a >= a_lo > 0: (Q-d)/a <= Q/a <= 2 a_hi/a_lo."""
    with given(_a > 0, _e < 1, _a <= _ahi, _alo > 0, _a >= _alo):
        Q = _a * (1 + _e)
        return show(2 * _a >= Q) and show((Q - _d) / _a <= 2 * _ahi / _alo)


# ---- Part 1. tide bound and the Volterra error

_R = unknown("R", above=0)
_r = unknown("r", above=0)
_T = unknown("T equals m_k F Y minus l2 q minus F Y plus l1 q")
_tau0 = unknown("tau_0")
_S = unknown("S", above=0)
_ct = unknown("C_T", above=0)
_cc = unknown("c", above=0)


@theorem
def tide_bound_scalar_chain():
    """|T| <= m_k (2/rho^3) r and rho >= R/2 give |T| <= 16 m_k r/R^3."""
    with given(_mk >= 0, _R > 0, _r >= 0, _mk * 2 * _r / (_R / 2) ** 3 >= _T):
        return show(16 * _mk * _r / _R**3 >= _T)


@theorem
def tide_constant_at_three_quarters_S():
    """r <= 3 a_hi and R >= 3 S/4: 16 m_k r/R^3 <= (1024/9) m_k a_hi/S^3 = tau_0."""
    with given(
        _mk >= 0,
        _ahi > 0,
        _S > 0,
        _r >= 0,
        _r <= 3 * _ahi,
        _R >= 3 * _S / 4,
        _tau0 == exact("1024") / 9 * _mk * _ahi / _S**3,
    ):
        return show(16 * _mk * _r / _R**3 <= _tau0)


@theorem
def tide_error_constant():
    """tau_0 (cosh z - 1)/L = C_T S^-3 with C_T = (512/9) m_k a_hi d^3 (cosh z - 1)/kappa."""
    with given(_mk >= 0, _ahi > 0, _d > 0, _kappa > 0, _S > 0, _cc >= 1):
        tau0 = exact("1024") / 9 * _mk * _ahi / _S**3
        Lk = 2 * _kappa / _d**3
        CT = exact("512") / 9 * _mk * _ahi * _d**3 * (_cc - 1) / _kappa
        return show(tau0 * (_cc - 1) / Lk == CT / _S**3)


_pi = unknown("pi", above=0)


@theorem
def hyperbolic_argument_of_cosh():
    """L T_m^2 = (2 kappa/d^3)(4 pi^2 a_hi^3/kappa) = 8 pi^2 (a_hi/d)^3, so sqrt(L) T_m equals
        (a_hi/d)^(3/2).

    `pi` is a symbol here, not the library constant, so the identity is exact."""
    with given(_kappa > 0, _d > 0, _ahi > 0):
        Tm2 = 4 * _pi**2 * _ahi**3 / _kappa
        return show(2 * _kappa / _d**3 * Tm2 == 8 * _pi**2 * (_ahi / _d) ** 3)


@theorem
def the_period_minimum_is_at_most_the_osculating_pericentre_plus_the_error():
    """r_K(t_p) = q_p on the period and |r(t_p) - r_K(t_p)| <= err: min over the period r <= q_p +
    err."""
    qp = unknown("q_p")
    rK = unknown("r_K equals r at the pericentre time")
    err = unknown("err")
    minr = unknown("min over the period of r")
    with given(qp == rK, _r <= rK + err, err >= 0, minr <= _r):
        return show(minr <= qp + err)


@theorem
def the_strict_floor_becomes_a_pericentre_gap():
    """min r >= d + delta and min r <= q_p + err and err <= C_T S^-3: q_p >= d + delta - C_T
    S^-3."""
    qp = unknown("q_p")
    err = unknown("err")
    delta = unknown("delta")
    minr = unknown("min over the period of r")
    with given(delta > 0, err >= 0, minr >= _d + delta, minr <= qp + err, err <= _ct / _S**3):
        return show(qp >= _d + delta - _ct / _S**3)


# ---- Part 2. the far body stays at R >= S/2

_V = unknown("V", above=0)
_Tin = unknown("T_in", above=0)
_mi = unknown("m_i", above=0)
_mj = unknown("m_j", above=0)
_muo = unknown("mu_o", above=0)
_mtot = unknown("m_tot", above=0)
_Tm = unknown("T_m", above=0)


@theorem
def far_body_stays_at_half_S_from_the_launch_speed():
    """R(t0) = S, |Y'(s)| <= V on [t0,t], 0 <= t-t0 <= T_in, S >= 2 V T_in: R(t) >= S - V T_in >=
    S/2."""
    el = unknown("t minus t0", above=0)
    with given(_V >= 0, _S > 0, el <= _Tin, _Tin >= 0, 2 * _V * _Tin <= _S, _S - _V * el <= _R):
        a1 = show(_S - _V * _Tin <= _R)
        a2 = show(_S - _V * _Tin >= _S / 2)
        return a1 and a2


@theorem
def launch_speed_bound_from_the_energy():
    """The Jacobi split gives (mu_o/2)|Y'|^2 <= -e + m_i m_j/d + m_k kappa/d_min with d_min >= S/4.
    With e >= 0 (E = -e < 0) and 4 m_k kappa/S <= m_i m_j/d: (mu_o/2) V^2 <= 2 m_i m_j/d, i.e.
    V^2 <= 4 m_i m_j/(mu_o d)."""
    epos = unknown("e equals minus E more 0")
    dmin = unknown("d_min", above=0)
    with given(
        _muo > 0,
        _mi > 0,
        _mj > 0,
        _mk >= 0,
        _kappa > 0,
        _d > 0,
        _S > 0,
        epos >= 0,
        dmin > 0,
        dmin >= _S / 4,
        _V >= 0,
        _muo / 2 * _V**2 <= -epos + _mi * _mj / _d + _mk * _kappa / dmin,
        4 * _mk * _kappa / _S <= _mi * _mj / _d,
        8 * _ahi <= _S,
        _ahi > 0,
    ):
        a1 = show(_mk * _kappa / dmin <= 4 * _mk * _kappa / _S)
        a2 = show(-epos + _mi * _mj / _d + _mk * _kappa / dmin <= 2 * _mi * _mj / _d)
        return a1 and a2


@theorem
def far_body_stays_far_from_the_outer_acceleration():
    """R'(t0) >= 0, R'' >= -16 m_tot/S^2 on the period, 0 <= t-t0 <= T_m: R is at least
        3S/4
    once S^3 >= 32 m_tot T_m^2. (c1-a1's alternative route to R >= S/2.)"""
    el = unknown("t minus t0", above=0)
    with given(
        _S > 0,
        _mtot >= 0,
        _Tm >= 0,
        el <= _Tm,
        32 * _mtot * _Tm**2 <= _S**3,
        _S - 8 * _mtot * _Tm**2 / _S**2 <= _R,
    ):
        return show(_R >= 3 * _S / 4)


@theorem
def pair_stays_inside_the_cone():
    """r <= r_K + eps <= 2 a_hi + a_hi = 3 a_hi (eps <= a_hi), R >= S/2, S >= 12 a_hi: r <= R/2."""
    eps = unknown("eps")
    rK = unknown("r_K")
    with given(
        _ahi > 0, eps <= _ahi, rK <= 2 * _ahi, _r <= rK + eps, _R >= _S / 2, 12 * _ahi <= _S
    ):
        return show(_r <= 3 * _ahi) and show(_r <= _R / 2)


# ---- Part 3. the launch margin at S_0(delta)

_delta = unknown("delta", above=0)
_eps = unknown("eps", above=0)


@theorem
def at_S0_the_comparison_error_is_below_a_quarter_delta():
    """S >= (2 C_T/eps)^(1/3) and eps <= delta/2: C_T S^-3 <= eps/2 <= delta/4, so eta = delta - C_T
    S^-3 >= 3 delta/4 > 0."""
    with given(_ct >= 0, _S > 0, _eps > 0, _delta > 0, _eps <= _delta / 2, 2 * _ct / _eps <= _S**3):
        a1 = show(_ct / _S**3 <= _eps / 2)
        a2 = show(_ct / _S**3 <= _delta / 4)
        a3 = show(_delta - _ct / _S**3 >= 3 * _delta / 4)
        a4 = show(_delta - _ct / _S**3 > 0)
        return a1 and a2 and a3 and a4


@theorem
def eta_positive_regime_applies():
    """eta = delta - C_T S^-3 >= 3 delta/4 > 0: the pericentre gap eta is positive, so
    0."""
    qp = unknown("q_p")
    with given(
        _delta > 0,
        _ct >= 0,
        _S > 0,
        _eps > 0,
        _eps <= _delta / 2,
        2 * _ct / _eps <= _S**3,
        qp >= _d + _delta - _ct / _S**3,
    ):
        return show(qp - _d >= 3 * _delta / 4) and show(qp - _d > 0)


@theorem
def vacuity_of_the_pericentre_below_d_alternative():
    """q_p >= d + delta - C_T S^-3 and C_T S^-3 <= delta/4 give q_p > d: the case q_p < d is empty
    >= S_0(delta)."""
    qp = unknown("q_p")
    with given(
        _delta > 0,
        _d > 0,
        _ct >= 0,
        _S > 0,
        _ct / _S**3 <= _delta / 4,
        qp >= _d + _delta - _ct / _S**3,
    ):
        return show(qp > _d)


@theorem
def the_strict_floor_gives_the_launch_margin():
    """Assembly, at S >= S_0(delta): q_p - d >= delta - C_T S^-3 = eta >= 3 delta/4 > 0, and
    (Q-d)/a >= 1 - d/a_lo, so J >= kappa (1 - d/a_lo)(delta - C_T S^-3) >= (3/4) kappa (1 - d/a_lo)
        delta."""
    with given(
        _kappa > 0,
        _a > 0,
        _alo > 0,
        _d > 0,
        _alo >= _d,
        _a >= _alo,
        _e >= 0,
        _e < 1,
        _delta > 0,
        _ct >= 0,
        _S > 0,
        _eps > 0,
        _eps <= _delta / 2,
        2 * _ct / _eps <= _S**3,
        _a * (1 - _e) >= _d + _delta - _ct / _S**3,
        (_a * (1 + _e) - _d) / _a >= 1 - _d / _alo,
    ):
        q = _a * (1 - _e)
        Q = _a * (1 + _e)
        J = _kappa / _a * (q - _d) * (Q - _d)
        a1 = show(q - _d >= 3 * _delta / 4)
        a2 = show(_kappa * (1 - _d / _alo) * (_delta - _ct / _S**3) <= J)
        a3 = show(
            _kappa * (1 - _d / _alo) * (_delta - _ct / _S**3)
            >= 3 / 4 * _kappa * (1 - _d / _alo) * _delta
        )
        return a1 and a2 and a3


# ---- Part 4. START(S) and the initial leg

_R0 = unknown("R 0")
_Rp0 = unknown("R' 0")
_trip = unknown("t inside a maximal trip colon R t more S")
_compact = unknown("t in a compact phase colon R t less equals S")


@theorem
def start_below_S_puts_the_start_in_a_compact_phase_or_at_a_crossing():
    """R(0) <= S: R(0) < S (compact phase) or R(0) = S (a crossing of S). So there is no initial
    partial trip that has R > S without a launch."""
    with given(_R0 <= _S):
        return show(_R0 < _S or _R0 == _S)


@theorem
def a_crossing_is_outward_or_inward():
    """At R(0) = S: R'(0) >= 0 (a launch, outward) or R'(0) < 0 (inward, and t = 0 is compact)."""
    return show(_Rp0 >= 0 or _Rp0 < 0)


@theorem
def every_time_is_in_a_compact_phase_or_inside_a_trip():
    """For every time t >= 0, R(t) <= S (compact phase) or R(t) > S (inside a maximal trip). So the
    launch estimates apply to every trip and the compact phases are the only remainder (node S2)."""
    Rt = unknown("R t")
    return show(Rt <= _S or Rt > _S)


# ---------------------------------------------------------------- Part 5. the named sorries

_evec = unknown("e t equals q t minus x_K t")


@theorem
def volterra_comparison():
    """|e''| <= L |e| + tau, e(t0) = e'(t0) = 0 gives |e(t)| <= tau (cosh(sqrt(L)(t-t0)) - 1)/L."""
    return sorry(
        "Volterra comparison: e(t) = int (t-s) e''(s) ds, so w = |e| obeys w <= int (t-s)(L w + "
        "tau) ds; "
        "the minimal majorant u = tau (cosh(sqrt L t) - 1)/L (u'' = L u + tau, u(0)=u'(0)=0) "
        "dominates by "
        "iteration of the positive Volterra kernel. Shown by hand in the markdown, section 4."
    )


@theorem
def tide_bound_from_s1():
    """|T| <= 16 m_k r / R^3 when r <= R/2 (s1-tidal-force-and-potential-bounds-general, item 1)."""
    return sorry(
        "s1-tidal-force-and-potential-bounds-general, item 1: T = -m_k int_{-l2}^{l1} DF(Y + s q) "
        "q "
        "ds over an "
        "interval of length 1, so |T| <= m_k ||DF|| r with ||DF(z)|| = 2/|z|^3 and |Y + s q| >= "
        "R/2. "
        "Re-proved by hand in the markdown, section 4 (steps 1 and 2)."
    )


@theorem
def o_kepler_comparison_existence():
    """The true pair motion and the osculating Kepler motion both exist on [t0, t0 + T_in] and the
        comparison
    ODE ||Df|| <= 2 kappa/d^3 holds on the segment (Gronwall/continuation input)."""
    return sorry(
        "Existence and continuation of the true motion and of the osculating Kepler motion on [t0, "
        "t0 + T_in] "
        "under the gap floor r >= d + delta; ||Df(x)|| = 2 kappa/|x|^3 <= 2 kappa/d^3 on the "
        "segment between "
        "x_K and q (mean value inequality). Shown by hand in the markdown, section 4."
    )


@theorem
def jacobi_split_of_the_energy():
    """E = E_pair + (mu_o/2)|Y'|^2 - m_k[m_i/d_i + m_j/d_j] (per-coordinate polynomial identity;
    c2-m1-a1 3.1)."""
    return sorry(
        "The centre-frame kinetic energy splits as (1/2) m_red |q'|^2 + (1/2) mu_o |Y'|^2 and the "
        "potential is "
        "-m_i m_j/r - m_k m_i/d_i - m_k m_j/d_j, d_i = |Y + alpha q|, d_j = |Y - beta q|. Read "
        "from "
        "c2-m1-a1-margin-iff-bounded-apocentres section 3.1; the polynomial identity is algebraic "
        "but not "
        "re-checked here."
    )


@theorem
def J_peri_assembly():
    """J-peri: over one inner period at R >= S/2 the actual gap comes within eta(S) = C_T S^-3
        launch
    osculating pericentre q_p = a(1-e). Assembly of the named sorries and the scalar theorems
    above."""
    return (
        tide_bound_from_s1()
        and o_kepler_comparison_existence()
        and volterra_comparison()
        and tide_bound_scalar_chain()
        and tide_constant_at_three_quarters_S()
        and tide_error_constant()
        and hyperbolic_argument_of_cosh()
        and the_period_minimum_is_at_most_the_osculating_pericentre_plus_the_error()
    )


@theorem
def the_launch_margin_assembly():
    """The strict-floor-to-J estimate and the q_p < d resolution, assembled from the scalar
    theorems."""
    return (
        J_factorisation()
        and J_is_also_the_pericentre_form()
        and the_apocentre_clears_d_when_the_pericentre_does()
        and a_pericentre_below_d_makes_the_margin_nonpositive()
        and two_factor_bound_positive_regime()
        and the_apocentre_factor_is_at_least_one_minus_d_over_a_lo()
        and two_factor_bound_negative_regime()
        and the_apocentre_factor_is_at_most_two_a_hi_over_a_lo()
        and the_period_minimum_is_at_most_the_osculating_pericentre_plus_the_error()
        and the_strict_floor_becomes_a_pericentre_gap()
        and at_S0_the_comparison_error_is_below_a_quarter_delta()
        and eta_positive_regime_applies()
        and vacuity_of_the_pericentre_below_d_alternative()
        and the_strict_floor_gives_the_launch_margin()
    )


@theorem
def whole_leaf():
    return (
        J_peri_assembly()
        and the_launch_margin_assembly()
        and far_body_stays_at_half_S_from_the_launch_speed()
        and launch_speed_bound_from_the_energy()
        and far_body_stays_far_from_the_outer_acceleration()
        and pair_stays_inside_the_cone()
        and start_below_S_puts_the_start_in_a_compact_phase_or_at_a_crossing()
        and a_crossing_is_outward_or_inward()
        and every_time_is_in_a_compact_phase_or_inside_a_trip()
    )
