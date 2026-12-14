"""Leaf b4-s1-excursions-repair-jperi-and-launch (node S1, group s1-excursions).

Inventory residuals covered: s1-excursions-r25 (the c1-a1 launch margin J from a
strict gap floor) and s1-excursions-r26 (the c1-a2 J-peri step), with the two
corrections of c1-a1 (S_0 depends on delta; an outbound launch R'(t0) >= 0).

Part (a), J-peri, in the STRICT-FLOOR form.  One inner period after a launch, with
the far body kept at R >= S/2, the true pair gap passes within eta(S) -> 0 of the
osculating pericentre:
   |r(t_p) - q_p| <= C_T S^-3,   so   min_{[t0,t0+T_in]} r <= q_p + C_T S^-3
                                 and  q_p >= d + delta - C_T S^-3.
The strict floor r >= d + delta keeps the comparison segment at distance >= d, so
L = 2 kappa/d^3 and the tide constant is the one for R >= S/2, tau_0 = 384 m_k a_hi S^-3.
Hence C_T = tau_0 (cosh z - 1)/L = 192 m_k a_hi d^3 (cosh z - 1)/kappa,
z = sqrt(L) T_m = 2 pi sqrt2 (a_hi/d)^(3/2).

Part (b), the launch margin.  If every pair gap on the next inner period is
>= d + delta, then
   J(t0) >= kappa (1 - d/a_lo) (delta - C_T S^-3) >= (3/4) kappa (1 - d/a_lo) delta,
once S >= S_0(delta) = max(12 a_hi, (2 C_T/eps)^(1/3), 2 V T_m, S_1),
eps = min(delta/2, a_hi), V = 2 sqrt(m_i m_j/(mu_o d)), S_1 = 4 m_k kappa d/(m_i m_j).

Corrections over the first version of this same file (audited here):
  (1) the first version stated J-peri with the hypothesis R >= S/2 but the tide
      constant tau_0 = (1024/9) m_k a_hi S^-3 of R >= 3 S/4, which R >= S/2 does not
      give.  The honest R >= S/2 constant is tau_0 = 384 m_k a_hi S^-3, so
      C_T = 192 m_k a_hi d^3 (cosh z - 1)/kappa, NOT (512/9)....  The sharper
      (512/9)... is correct under the stronger R >= 3 S/4 (route b, or route a with
      the larger threshold 4 V T_m); both are recorded.
  (2) the first version wrote the iterated Volterra kernel as (t-s)^{2N}/(2N)!; the
      kernel after N applications is L^N (t-s)^{2N-1}/(2N-1)!, and the bound is
      D_+ <= M L^N (t-t0)^{2N}/(2N)!.  The final bound is right; the identity as
      written is corrected here (the sibling b4-s1-excursions-b4-compact-j-peri uses
      the same correct form).

chemlean has no vectors, integrals, cosh, or a second-order comparison rule, so this
program checks only the SCALAR content of the hand proof written in the .md beside it:
the exact factorisation of J and its two factor signs, the mechanised operator-norm
direction bound, the tide constant chain, the comparison constant, the hyperbolic
argument, the Lipschitz constant, the S_0(delta) closures, the q_p < d vacuity, the two
routes that supply R >= S/2, and the START(S) trichotomy.  The three analytic inputs
that no scalar prover can form are the named sorries at the end, each proved by hand in
the .md: the length-one interval integral, the second-order Volterra comparison, and the
osculating Kepler arc.

Joins no program checks (the .md lists them in full, with a hand proof in each case):
  J-set   q'' = -kappa q/r^3 + T, T = m_k[F(Y - l2 q) - F(Y + l1 q)],
          Y'' = -m_tot[l2 F(Y + l1 q) + l1 F(Y - l2 q)], F(z) = z/|z|^3.
  J-op    ||DF(z)|| = 2/|z|^3 (direction bound mechanised); ||Df|| = 2 kappa/|x|^3.
  J-kepler x_K, the osculating Kepler arc: r_K <= Q, min over a period is q_p,
          T_in = 2 pi sqrt(a^3/kappa) <= T_m.
  J-osc   r(t) lies on the osculating ellipse, r <= a(1+e) <= 2 a_hi.
  J-taylor Mean value inequality on the segment from x_K to q; ||Df|| <= L = 2 kappa/d^3.
  J-jac   The centre-frame Jacobi split of the energy.
  J-inst  chemlean does not link the unknowns of different theorems; the assemblies
          join with `and`.
Sources (read status in the .md): c1-a1-launch-J-from-strict-gap-floor (read),
c1-a2-uniform-margin-iff-bounded-with-strict-floor (read),
s1-tidal-force-and-potential-bounds-general (read),
s1-far-gaps-and-pair-identity (read), c2-m1-a1-margin-iff-bounded-apocentres (read),
b4-s1-excursions-b4-compact-j-peri (read, the NOHIT sibling), B-NONH-AUDIT.md section 3
(read), CORE-c1-drift.md section 2 (read).  No float run.  No outside paper.
"""

from chemlean import *

# ---- symbols

_kappa = unknown("kappa", above=0)
_a = unknown("a", above=0)
_alo = unknown("a_lo", above=0)
_ahi = unknown("a_hi", above=0)
_d = unknown("d", above=0)
_e = unknown("e")
_mk = unknown("m_k", above=0)
_S = unknown("S", above=0)
_R = unknown("R", above=0)
_r = unknown("r", above=0)
_T = unknown("T")
_tau0 = unknown("tau_0")
_ct = unknown("C_T", above=0)
_cc = unknown("cosh z", above=1)
_pi = unknown("pi", above=0)
_delta = unknown("delta", above=0)
_eps = unknown("eps", above=0)
_err = unknown("err", above=0)
_zs = unknown("|z_s|", above=0)

_V = unknown("V", above=0)
_Tin = unknown("T_in", above=0)
_Tm = unknown("T_m", above=0)
_mi = unknown("m_i", above=0)
_mj = unknown("m_j", above=0)
_muo = unknown("mu_o", above=0)
_mtot = unknown("m_tot", above=0)


# ===========================================================================
# Part A.  The mechanised operator-norm direction bound (closes the first
# version's named sorry `operator_norm_of_the_force_gradient` down to the
# interval integral).  Same route as b4-s1-excursions-b4-compact-j-peri.
# ===========================================================================


@theorem
def cauchy_schwarz_from_a_unit_vector():
    """n = (a, b, c) with a^2 + b^2 + c^2 = 1 and h = (x, y, z): (n.h)^2 <= |h|^2. Cauchy-Schwarz
    from the unit constraint alone."""
    a, b, c, x, y, z = [unknown(n) for n in ("a", "b", "c", "x", "y", "z")]
    with given(a**2 + b**2 + c**2 == 1):
        return show((a * x + b * y + c * z) ** 2 <= x**2 + y**2 + z**2)


@theorem
def df_direction_norm_at_most_two():
    """n unit and (n.h)^2 <= |h|^2: |h - 3(n.h) n|^2 = |h|^2 + 3(n.h)^2 <= 4 |h|^2. With
    DF(z) = (Id - 3 n n^T)/|z|^3 this is the pointwise bound |DF(z) h| <= 2 |h|/|z|^3."""
    a, b, c, x, y, z = [unknown(n) for n in ("a", "b", "c", "x", "y", "z")]
    with given(a**2 + b**2 + c**2 == 1, (a * x + b * y + c * z) ** 2 <= x**2 + y**2 + z**2):
        dd = a * x + b * y + c * z
        lhs = (x - 3 * dd * a) ** 2 + (y - 3 * dd * b) ** 2 + (z - 3 * dd * c) ** 2
        return show(lhs <= 4 * (x**2 + y**2 + z**2))


@theorem
def operator_norm_reduces_to_the_direction_bound():
    """|DF(z) h|^2 = |h - 3(n.h) n|^2 / |z|^6 <= 4 |h|^2 / |z|^6 for |z| > 0, given the direction
    bound. Homogeneity only, so ||DF(z)|| = 2/|z|^3 (eigenvalues of I - 3 n n^T: -2, 1, 1)."""
    nn = unknown("|h minus 3 n dot h n|^2")
    hh = unknown("|h|^2")
    rho = unknown("rho", above=0)
    with given(nn <= 4 * hh, rho > 0):
        return show(nn / rho**6 <= 4 * hh / rho**6)


# ===========================================================================
# Part B.  The exact factorisation of J and the sign of its two factors.
# ===========================================================================


@theorem
def J_factorisation():
    """J = kappa a (1-e^2) - 2 kappa d + kappa d^2/a equals (kappa/a)(q_p-d)(Q-d) with
    q_p = a(1-e), Q = a(1+e).  Exact, no use of the flow."""
    with given(_a > 0, _kappa > 0):
        J = _kappa * _a * (1 - _e**2) - 2 * _kappa * _d + _kappa * _d**2 / _a
        q = _a * (1 - _e)
        Q = _a * (1 + _e)
        return show(_kappa / _a * (q - _d) * (Q - _d) == J)


@theorem
def J_is_also_the_pericentre_form():
    """J = kappa (q_p-d)(Q-d)/a = kappa (q_p-d)(2a - q_p - d)/a with q_p = a(1-e), using
    q_p + Q = 2a."""
    with given(_a > 0, _kappa > 0):
        q = _a * (1 - _e)
        J = _kappa / _a * (q - _d) * (_a * (1 + _e) - _d)
        return show(_kappa * (q - _d) * (2 * _a - q - _d) / _a == J)


@theorem
def the_apocentre_clears_d_when_the_pericentre_does():
    """q_p >= d, e >= 0, a >= d: Q - d = a(1+e) - d >= a - d >= 0, so the sign of J is the
    sign of q_p - d."""
    with given(_kappa > 0, _a > 0, _e >= 0, _a >= _d, _a * (1 - _e) >= _d):
        q = _a * (1 - _e)
        Q = _a * (1 + _e)
        J = _kappa / _a * (q - _d) * (Q - _d)
        return show(Q - _d >= 0) and show(J >= 0)


@theorem
def a_pericentre_below_d_makes_the_margin_nonpositive():
    """q_p < d and Q - d >= 0: J = (kappa/a)(q_p-d)(Q-d) <= 0.  This is the q_p < d
    alternative that the uncorrected c1-a1 did not reach."""
    with given(_kappa > 0, _a > 0, _a * (1 + _e) - _d >= 0, _a * (1 - _e) < _d):
        q = _a * (1 - _e)
        Q = _a * (1 + _e)
        J = _kappa / _a * (q - _d) * (Q - _d)
        return show(J <= 0)


@theorem
def two_factor_bound_positive_regime():
    """q_p - d >= eta >= 0 and (Q-d)/a >= 1 - d/a_lo: J = kappa (q_p-d)(Q-d)/a
    >= kappa (1 - d/a_lo) eta.  The positive regime of the two-factor bound."""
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
    """q_p - d >= eta, eta < 0, (Q-d)/a <= 2 a_hi/a_lo: J = kappa (q_p-d)(Q-d)/a
    >= kappa eta (2 a_hi/a_lo).  The exact two-factor form in the eta < 0 regime; it is
    weaker (more negative) than kappa (1-d/a_lo) eta, which is why the claimed simple
    bound needs eta >= 0."""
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


# ===========================================================================
# Part C.  The tide bound over one period and the comparison-error constant,
# for the strict floor (L = 2 kappa/d^3) and the R >= S/2 tide constant.
# ===========================================================================


@theorem
def the_cosh_of_the_hyperbolic_argument_is_at_least_one():
    """cosh z >= 1 for every real z, so cosh z - 1 >= 0: the comparison factor is
    nonnegative."""
    return show(_cc - 1 >= 0)


@theorem
def tide_bound_scalar_chain():
    """|T| <= m_k (2/rho^3) r with rho >= R/2 gives |T| <= 16 m_k r/R^3.  The analytic
    input (J-op and the length-one interval) is a join; this checks the scalar chain."""
    with given(_mk >= 0, _R > 0, _r >= 0, _mk * 2 * _r / (_R / 2) ** 3 >= _T):
        return show(16 * _mk * _r / _R**3 >= _T)


@theorem
def the_pair_stays_inside_the_cone():
    """r <= 3 a_hi, R >= S/2, S >= 12 a_hi give r <= R/2, so |Y + s q| >= R - r >= R/2 for
    |s| <= 1."""
    with given(_ahi > 0, _r >= 0, _r <= 3 * _ahi, _R >= _S / 2, 12 * _ahi <= _S):
        return show(_r <= 3 * _ahi) and show(_r <= _R / 2)


@theorem
def the_tide_constant_at_half_S():
    """r <= 3 a_hi and R >= S/2 give 16 m_k r/R^3 <= 384 m_k a_hi/S^3 = tau_0.  This is the
    constant the R >= S/2 hypothesis of J-peri actually yields; it is 27/8 times the
    R >= 3 S/4 constant (1024/9) that the first version wrongly used here."""
    with given(
        _mk >= 0,
        _ahi > 0,
        _S > 0,
        _r >= 0,
        _r <= 3 * _ahi,
        _R >= _S / 2,
        _tau0 == exact("384") * _mk * _ahi / _S**3,
    ):
        return show(16 * _mk * _r / _R**3 <= _tau0)


@theorem
def the_comparison_error_constant():
    """tau_0 (cosh z - 1)/L = C_T S^-3 with tau_0 = 384 m_k a_hi/S^3, L = 2 kappa/d^3,
    C_T = 192 m_k a_hi d^3 (cosh z - 1)/kappa."""
    L = unknown("L")
    with given(
        _mk >= 0,
        _ahi > 0,
        _d > 0,
        _kappa > 0,
        _S > 0,
        _cc >= 1,
        L > 0,
        _tau0 == exact("384") * _mk * _ahi / _S**3,
        2 * _kappa / _d**3 == L,
        _ct == 192 * _mk * _ahi * _d**3 * (_cc - 1) / _kappa,
    ):
        return show(_tau0 * (_cc - 1) / L == _ct / _S**3)


@theorem
def the_hyperbolic_argument_of_cosh():
    """L T_m^2 = (2 kappa/d^3)(4 pi^2 a_hi^3/kappa) = 8 pi^2 (a_hi/d)^3, so
    sqrt(L) T_m = 2 pi sqrt2 (a_hi/d)^(3/2) = z.  `pi` is a symbol here, so the identity
    is exact."""
    with given(_kappa > 0, _d > 0, _ahi > 0):
        Tm2 = 4 * _pi**2 * _ahi**3 / _kappa
        return show(2 * _kappa / _d**3 * Tm2 == 8 * _pi**2 * (_ahi / _d) ** 3)


@theorem
def the_sharper_constant_needs_three_quarters_S():
    """(27/8) * (1024/9) = 384 and (27/8) * (512/9) = 192: the R >= S/2 tide constant is
    27/8 times the R >= 3 S/4 one.  So the first version's tau_0 = (1024/9) m_k a_hi S^-3
    and C_T = (512/9) ... are the sharper route's constants, correct under R >= 3 S/4
    (route b, or route a with the larger threshold 4 V T_m), and NOT under R >= S/2."""
    return show(exact("27") / 8 * (exact("1024") / 9) == exact("384")) and show(
        exact("27") / 8 * (exact("512") / 9) == exact("192")
    )


# ===========================================================================
# Part D.  The segment and the Lipschitz constant, for the strict floor.
# ===========================================================================


@theorem
def the_segment_stays_at_least_half_delta_from_the_origin():
    """Every point of the segment from x_K(t) to q(t) has |z_s| >= (d + delta) - err (from the
    q-endpoint, strict floor |q| >= d + delta), and err <= delta/2 gives |z_s| >= d + delta/2 > d.
    So the segment never reaches radius d and ||Df|| <= 2 kappa/d^3 = L on it."""
    with given(_d > 0, _delta > 0, _err <= _delta / 2, _zs >= _d + _delta - _err):
        return show(_zs >= _d + _delta / 2) and show(_zs >= _d) and show(_zs > 0)


@theorem
def the_lipschitz_constant_on_the_period():
    """||Df|| = 2 kappa/|z|^3 and |z| >= d give L = 2 kappa/d^3 >= 2 kappa/|z|^3."""
    L = unknown("L")
    with given(_kappa > 0, _d > 0, _zs > 0, _zs >= _d, L > 0, 2 * _kappa / _d**3 == L):
        return show(2 * _kappa / _zs**3 <= L)


@theorem
def the_true_gap_meets_the_osculating_pericentre():
    """At the pericentre time t_p, q_p = r_K(t_p) and the position error is <= err, so the true
    radius r(t_p) = |q(t_p)| obeys |r(t_p) - q_p| <= err: the reverse triangle inequality
    ||q| - |x_K|| <= |q - x_K|.  The honest two-sided reading of `reaches the pericentre`."""
    qp = unknown("q_p")
    rK = unknown("r_K equals r_K t_p")
    rtrue = unknown("r t_p")
    with given(qp == rK, _err >= 0, rtrue >= rK - _err, rtrue <= rK + _err):
        return show(rtrue <= qp + _err) and show(rtrue >= qp - _err)


# ===========================================================================
# Part E.  The period minimum, the strict floor, S_0(delta), the margin.
# ===========================================================================


@theorem
def the_period_minimum_is_at_most_the_osculating_pericentre_plus_the_error():
    """r_K(t_p) = q_p on the period and |r(t_p) - r_K(t_p)| <= err: min over the period
    r <= q_p + err."""
    qp = unknown("q_p")
    rK = unknown("r_K equals r at the pericentre time")
    rtrue = unknown("r at the pericentre time")
    minr = unknown("min over the period of r")
    with given(qp == rK, _err >= 0, rtrue <= qp + _err, minr <= rtrue, _err <= _ct / _S**3):
        return show(minr <= qp + _ct / _S**3)


@theorem
def the_strict_floor_becomes_a_pericentre_gap():
    """min r >= d + delta, delta > 0, and min r <= q_p + C_T S^-3 give
    q_p >= d + delta - C_T S^-3."""
    qp = unknown("q_p")
    err = unknown("err")
    minr = unknown("min over the period of r")
    with given(_delta > 0, err >= 0, minr >= _d + _delta, minr <= qp + err, err <= _ct / _S**3):
        return show(qp >= _d + _delta - _ct / _S**3)


@theorem
def the_error_at_S0_is_below_a_half_eps():
    """S^3 >= 2 C_T/eps gives C_T S^-3 <= eps/2: the running error stays strictly below
    eps, so the segment distance and the cone geometry hold with room and the bootstrap closes."""
    with given(_ct >= 0, _eps > 0, _S > 0, 2 * _ct / _eps <= _S**3):
        return show(_ct / _S**3 <= _eps / 2)


@theorem
def the_speed_route_keeps_strict_room_before_the_period_ends():
    """S >= 2 V T_in and 0 <= tau < T_in give S - V tau > S/2.  Route a only gives R >= S/2,
    but with strict room everywhere before the period ends (V tau < V T_in <= S/2), which is
    what the open/closed bootstrap needs; the first version instead claimed R >= 3 S/4."""
    tau = unknown("tau", above=0)
    with given(_V >= 0, _S > 0, _Tin > 0, tau < _Tin, 2 * _V * _Tin <= _S):
        return show(_S - _V * tau > _S / 2)


@theorem
def at_S0_the_comparison_error_is_below_a_quarter_delta():
    """S^3 >= 2 C_T/eps and eps <= delta/2: C_T S^-3 <= eps/2 <= delta/4, so
    eta = delta - C_T S^-3 >= 3 delta/4 > 0."""
    with given(_ct >= 0, _S > 0, _eps > 0, _delta > 0, _eps <= _delta / 2, 2 * _ct / _eps <= _S**3):
        a1 = show(_ct / _S**3 <= _eps / 2)
        a2 = show(_ct / _S**3 <= _delta / 4)
        a3 = show(_delta - _ct / _S**3 >= 3 * _delta / 4)
        a4 = show(_delta - _ct / _S**3 > 0)
        return a1 and a2 and a3 and a4


@theorem
def eta_positive_regime_applies():
    """eta = delta - C_T S^-3 >= 3 delta/4 > 0, so the pericentre gap q_p - d is positive:
    the q_p < d case does not arise."""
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
    """q_p >= d + delta - C_T S^-3 and C_T S^-3 <= delta/4 give q_p > d: the case q_p < d
    is empty at S >= S_0(delta)."""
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
    """Assembly at S >= S_0(delta): q_p - d >= delta - C_T S^-3 = eta >= 3 delta/4 > 0 and
    (Q-d)/a >= 1 - d/a_lo, so J >= kappa (1 - d/a_lo)(delta - C_T S^-3)
    >= (3/4) kappa (1 - d/a_lo) delta."""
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


@theorem
def the_pericentre_gap_gives_the_launch_margin_quadratic():
    """Alternative form (the a2 constant): a in [a_lo, a_hi], e in [0,1), q_p - d >= delta/2 > 0
    give J = kappa (q_p - d)(Q - d)/a >= kappa (delta/2)^2/a_hi, using Q >= q_p."""
    delta = unknown("delta", above=0)
    with given(
        _kappa > 0,
        _a > 0,
        _e >= 0,
        _e < 1,
        _d > 0,
        _a <= _ahi,
        _ahi > 0,
        delta > 0,
        _a * (1 + _e) - _d >= _a * (1 - _e) - _d,
        _a * (1 - _e) - _d >= delta / 2,
    ):
        q = _a * (1 - _e)
        Q = _a * (1 + _e)
        J = _kappa / _a * (q - _d) * (Q - _d)
        return show(_kappa * (delta / 2) ** 2 / _ahi <= J)


# ===========================================================================
# Part F.  Supplying R >= S/2 over the period.
# ===========================================================================


@theorem
def launch_speed_bound_from_the_energy():
    """The Jacobi split gives (mu_o/2)|Y'|^2 <= -e + m_i m_j/d + m_k kappa/d_min with
    d_min >= S/4.  With e >= 0 (E = -e < 0) and 4 m_k kappa/S <= m_i m_j/d:
    (mu_o/2)|Y'|^2 <= 2 m_i m_j/d."""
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
        _ahi > 0,
        epos >= 0,
        dmin > 0,
        dmin >= _S / 4,
        8 * _ahi <= _S,
        _muo / 2 * _V**2 <= -epos + _mi * _mj / _d + _mk * _kappa / dmin,
        4 * _mk * _kappa / _S <= _mi * _mj / _d,
    ):
        a1 = show(_mk * _kappa / dmin <= 4 * _mk * _kappa / _S)
        a2 = show(-epos + _mi * _mj / _d + _mk * _kappa / dmin <= 2 * _mi * _mj / _d)
        return a1 and a2


@theorem
def the_speed_constant():
    """(mu_o/2) V^2 <= 2 m_i m_j/d gives V^2 <= 4 m_i m_j/(mu_o d), V = 2 sqrt(m_i m_j/(mu_o d))."""
    with given(_muo > 0, _mi > 0, _mj > 0, _d > 0, _muo / 2 * _V**2 <= 2 * _mi * _mj / _d):
        return show(4 * _mi * _mj / (_muo * _d) >= _V**2)


@theorem
def far_body_stays_at_half_S_from_the_launch_speed():
    """R(t0) = S, |Y'(s)| <= V on [t0,t], 0 <= t-t0 <= T_in, S >= 2 V T_in:
    R(t) >= S - V T_in >= S/2."""
    el = unknown("t minus t0", above=0)
    with given(_V >= 0, _S > 0, el <= _Tin, _Tin >= 0, 2 * _V * _Tin <= _S, _S - _V * el <= _R):
        a1 = show(_S - _V * _Tin <= _R)
        a2 = show(_S - _V * _Tin >= _S / 2)
        return a1 and a2


@theorem
def far_body_stays_far_from_the_outer_acceleration():
    """R'(t0) >= 0, R'' >= -16 m_tot/S^2 on the period, 0 <= t-t0 <= T_m: R >= 3 S/4 once
    S^3 >= 32 m_tot T_m^2.  c1-a1's route to R >= S/2 (uses the outbound launch)."""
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
def far_body_reaches_three_quarters_S_from_the_launch_speed():
    """R(t0) = S, |Y'| <= V, 0 <= t-t0 <= T_in, S >= 4 V T_in: R(t) >= S - V T_in >= 3 S/4.
    With the larger threshold 4 V T_m in place of 2 V T_m, route a also reaches R >= 3 S/4, so
    the sharper tide constant (1024/9) and C_T = (512/9)... apply on route a too.  Both
    thresholds are recorded so the honest one (2 V T_m, giving R >= S/2) can be used alone."""
    el = unknown("t minus t0", above=0)
    with given(_V >= 0, _S > 0, el <= _Tin, _Tin >= 0, 4 * _V * _Tin <= _S, _S - _V * el <= _R):
        a1 = show(_S - _V * _Tin <= _R)
        a2 = show(_S - _V * _Tin >= 3 * _S / 4)
        return a1 and a2


# ===========================================================================
# Part G.  START(S) and the initial partial trip.
# ===========================================================================

_R0 = unknown("R 0")
_Rp0 = unknown("R' 0")
_trip = unknown("t inside a maximal trip colon R t more S")
_compact = unknown("t in a compact phase colon R t less equals S")


@theorem
def start_below_S_puts_the_start_in_a_compact_phase_or_at_a_crossing():
    """R(0) <= S: R(0) < S (compact phase) or R(0) = S (a crossing of S).  So START(S)
    rules out an initial partial trip with R > S and no launch."""
    with given(_R0 <= _S):
        return show(_R0 < _S or _R0 == _S)


@theorem
def a_crossing_is_outward_or_inward():
    """At R(0) = S: R'(0) >= 0 (an outward launch) or R'(0) < 0 (inward, t = 0 compact)."""
    return show(_Rp0 >= 0 or _Rp0 < 0)


@theorem
def every_time_is_in_a_compact_phase_or_inside_a_trip():
    """For every t >= 0, R(t) <= S (compact phase) or R(t) > S (inside a maximal trip).  So
    under START(S) the launch estimates apply to every trip and the compact phases are the
    only remainder (node S2)."""
    Rt = unknown("R t")
    return show(Rt <= _S or Rt > _S)


# ===========================================================================
# Part H.  The three analytic inputs that no scalar prover can form.
# ===========================================================================


@theorem
def tide_bound_from_s1():
    """|T| <= 16 m_k r/R^3 when r <= R/2 (item 1 of s1-tidal-force-and-potential-bounds-general).

    The pointwise direction bound |DF(z) h| <= 2|h|/|z|^3 is MECHANISED above, and the scalar
    chain too.  What remains is the length-one interval integral
    T = -m_k int_{-l2}^{l1} DF(Y + s q) q ds and the cone geometry |Y + s q| >= R/2, shown by
    hand in the .md, section 3."""
    return sorry(
        "T = -m_k int_{-l2}^{l1} DF(Y + s q) q ds over an interval of length l_1 + l_2 = 1, with "
        "|DF(z) h| <= 2 |h|/|z|^3 and |Y + s q| >= R/2, so |T| <= 16 m_k r/R^3. The direction "
        "bound is mechanised in this file; the interval integral and the cone geometry are shown "
        "by hand in the markdown, section 3."
    )


@theorem
def volterra_comparison():
    """E = q - x_K obeys E'' = f(q) - f(x_K) + T, E(t0) = E'(t0) = 0, and |E''| <= L |E| + tau on
    the period; then |E(t)| <= tau (cosh(sqrt L (t - t0)) - 1)/L."""
    return sorry(
        "E(t) = int_{t0}^t (t - s) E''(s) ds, so with w = |E|, w <= int_{t0}^t (t - s)(L w + tau) "
        "ds. Let u = tau (cosh(sqrt L (t - t0)) - 1)/L, the solution of u'' = L u + tau with "
        "u(t0) = u'(t0) = 0; then u = Phi(u), Phi(w) = int (t-s)(L w + tau) ds. The difference "
        "d = w - u obeys d <= Phi_lin(d), Phi_lin(d) = int (t-s) L d(s) ds. Iterating the positive "
        "kernel gives Phi_lin^N(d)(t) = L^N int (t-s)^{2N-1}/(2N-1)! d(s) ds, and with "
        "d_+ = max(d,0) and M = sup d_+, d_+(t) <= M L^N (t-t0)^{2N}/(2N)! -> 0; hence "
        "d_+ = 0 and w <= u. The "
        "kernel exponent is 2N-1 (the first version wrote 2N); the bound (2N)! is right. Shown by "
        "hand in the .md, section 4."
    )


@theorem
def the_osculating_kepler_arc_reaches_the_pericentre():
    """The osculating Kepler arc x_K exists on [t0, t0 + T_in], is the Kepler ellipse with elements
    (a, e), r_K <= Q, and r_K = q_p = a(1 - e) at some time in [t0, t0 + T_in]; T_in <= T_m."""
    return sorry(
        "The osculating Kepler orbit at t0 has the same position and velocity as the pair and "
        "elements (a, e), a Kepler ellipse that exists for all time (a > 0, 0 <= e < 1, so "
        "q_p = a(1 - e) > 0 and no collision). With eccentric anomaly E, M = E - e sin E is "
        "strictly increasing from -inf to +inf, so M = 0 (pericentre) has one solution per "
        "2 pi; the radial distance there is a(1-e) = q_p, and r_K runs between q_p and Q = a(1+e). "
        "So some "
        "t_p in [t0, t0 + T_in] has r_K(t_p) = q_p; T_in = 2 pi sqrt(a^3/kappa) <= T_m. Textbook; "
        "shown by hand in the .md, section 4."
    )


# ===========================================================================
# Assemblies.
# ===========================================================================


@theorem
def J_peri_assembly():
    """J-peri, assembled: over one inner period at R >= S/2 with the strict floor, the actual gap
    passes within eta(S) = C_T S^-3 of the launch osculating pericentre, |r(t_p) - q_p| <= C_T S^-3,
    so min r <= q_p + C_T S^-3 and q_p >= d + delta - C_T S^-3.  The three analytic inputs are the
    named sorries; everything else is scalar."""
    return (
        cauchy_schwarz_from_a_unit_vector()
        and df_direction_norm_at_most_two()
        and operator_norm_reduces_to_the_direction_bound()
        and tide_bound_from_s1()
        and volterra_comparison()
        and the_osculating_kepler_arc_reaches_the_pericentre()
        and the_cosh_of_the_hyperbolic_argument_is_at_least_one()
        and tide_bound_scalar_chain()
        and the_pair_stays_inside_the_cone()
        and the_tide_constant_at_half_S()
        and the_comparison_error_constant()
        and the_hyperbolic_argument_of_cosh()
        and the_segment_stays_at_least_half_delta_from_the_origin()
        and the_lipschitz_constant_on_the_period()
        and the_true_gap_meets_the_osculating_pericentre()
        and the_period_minimum_is_at_most_the_osculating_pericentre_plus_the_error()
        and the_strict_floor_becomes_a_pericentre_gap()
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
        and the_error_at_S0_is_below_a_half_eps()
        and the_speed_route_keeps_strict_room_before_the_period_ends()
        and at_S0_the_comparison_error_is_below_a_quarter_delta()
        and eta_positive_regime_applies()
        and vacuity_of_the_pericentre_below_d_alternative()
        and the_strict_floor_gives_the_launch_margin()
        and the_pericentre_gap_gives_the_launch_margin_quadratic()
        and the_sharper_constant_needs_three_quarters_S()
    )


@theorem
def the_speed_route_assembly():
    """Route a (the launch speed bound) and route b (the outer acceleration), either of which
    supplies R >= S/2 over the period; and the larger threshold 4 V T_m at which route a also
    reaches R >= 3 S/4."""
    return (
        launch_speed_bound_from_the_energy()
        and the_speed_constant()
        and far_body_stays_at_half_S_from_the_launch_speed()
        and far_body_stays_far_from_the_outer_acceleration()
        and far_body_reaches_three_quarters_S_from_the_launch_speed()
    )


@theorem
def whole_leaf():
    return (
        J_peri_assembly()
        and the_launch_margin_assembly()
        and the_speed_route_assembly()
        and start_below_S_puts_the_start_in_a_compact_phase_or_at_a_crossing()
        and a_crossing_is_outward_or_inward()
        and every_time_is_in_a_compact_phase_or_inside_a_trip()
    )


# Prints:
#
#     scalar content of b4-s1-excursions-repair-jperi-and-launch checked
#
@main
def show_it():
    print("scalar content of b4-s1-excursions-repair-jperi-and-launch checked")
