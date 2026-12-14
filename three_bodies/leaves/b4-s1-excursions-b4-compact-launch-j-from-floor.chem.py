"""Leaf b4-s1-excursions-b4-compact-launch-j-from-floor: a strict gap floor over the next inner
period gives a launch margin J.

Covers residual s1-excursions-r25 (the c1-a1 launch margin J from a strict gap floor) of
B-NONH-AUDIT.md section 3. It is the one-period ingredient of the S1 compactness route: a
certificate of the one-excursion margin is a strict gap floor read off through a one-period tide
bound, with no sum over trips.

What this file mechanises. Every statement about numbers: the exact factorisation of J, the
two-factor sign analysis of both corrections (S_0 must depend on delta; the launch must be
outbound), the scalar reduction of the tide bound, the cosh argument of the tide constant, the
far-body radius, the cone geometry, the closing inequality and the converse. It also mechanises
the *method* of the one-period comparison:

- the direction bound |DF(z) h| <= 2|h|/|z|^3 (operator-norm core of the tide);
- the cone geometry |Y + s q| >= R/2 (case split on the sign of s);
- the Kepler force operator norm ||Df|| = 2 kappa/rho^3 <= 2 kappa/d^3;
- the change of the comparison form g = |V|^2 + L|E|^2,
  2 V.Om + 2 L E.V <= (2 r + 1) g + tau^2 with r^2 = L, from the pointwise Lipschitz and tide
  bounds;
- the Gronwall lift g' <= K g + c => g < a e^{K t} + (c/K)(e^{K t} - 1).

These four together are the whole first-order/second-order comparison *method*, mechanised. What
does NOT mechanise in the current chemlean, with the precise reason, is stated in the markdown
(section: Obstruction). Every such step is a named `sorry` at the end. The three named `sorry`s
are: the length-one interval integral of the tide (chemlean has no vector-valued integral), the
sharp cosh constant of the comparison (chemlean's `gronwall` is first-order-scalar; the sharp
second-order comparison, and only its *constant*, needs a rule chemlean does not have), and the
existence/continuation of the two ODEs and the mean-value inequality (chemlean has no ODE
existence rule).

Joins made by reading (no program checks them; the markdown lists them in full):
- J-set: the equations of motion q'' = -kappa q/r^3 + T, T = m_k[F(Y - l_2 q) - F(Y + l_1 q)],
  Y'' = -m_tot[l_2 F(Y + l_1 q) + l_1 F(Y - l_2 q)]. From s1-tidal-force-and-potential-bounds-
  general sections 1 and 2.
- J-kepler: textbook Kepler, r_K <= Q = a(1+e), min over a period of r_K = q_p = a(1-e),
  |s|^2 = kappa a(1-e^2), period T_in = 2 pi sqrt(a^3/kappa) <= T_m, and r(t) <= a(1+e) <= 2 a_hi.
- J-instantiate: chemlean does not link the unknowns of different theorems; the assemblies join
  with `and`.

Sources (read status in the markdown): c1-a1-launch-J-from-strict-gap-floor (read),
s1-tidal-force-and-potential-bounds-general (read), b4-s1-excursions-jperi-and-launch (read),
r2-g1-drift-uniform-S-star (read). No outside paper. No float run.
"""

from chemlean import *

# ---------------------------------------------------------------- named quantities

_kappa = unknown("kappa", above=0)
_a = unknown("a", above=0)
_alo = unknown("a_lo", above=0)
_ahi = unknown("a_hi", above=0)
_d = unknown("d", above=0)
_e = unknown("e")
_mk = unknown("m_k", above=0)
_R = unknown("R", above=0)
_r = unknown("r", above=0)
_S = unknown("S", above=0)
_T = unknown("T")
_ct = unknown("C_T", above=0)
_delta = unknown("delta", above=0)
_eps = unknown("eps", above=0)
_mtot = unknown("m_tot", above=0)
_Tm = unknown("T_m", above=0)
_pi = unknown("pi", above=0)


# ---------------------------------------------------------------- 0. the exact factorisation of J


@theorem
def J_factorisation():
    """J = |s|^2 - 2 kappa d + kappa d^2/a, |s|^2 = kappa a (1 - e^2), equals
    (kappa/a)(q_p - d)(Q - d).  An exact identity; no use of the flow."""
    with given(_a > 0, _kappa > 0):
        J = _kappa * _a * (1 - _e**2) - 2 * _kappa * _d + _kappa * _d**2 / _a
        qp = _a * (1 - _e)
        Q = _a * (1 + _e)
        return show(_kappa / _a * (qp - _d) * (Q - _d) == J)


@theorem
def apocentre_factor_clears_d():
    """a >= a_lo >= d > 0, e >= 0: (Q - d)/a >= 1 - d/a >= 1 - d/a_lo >= 0.  The apocentre factor is
    at least the claim's factor 1 - d/a_lo."""
    with given(_a > 0, _alo > 0, _d > 0, _alo >= _d, _a >= _alo, _e >= 0):
        Q = _a * (1 + _e)
        s1 = show((Q - _d) / _a >= 1 - _d / _a)
        s2 = show(1 - _d / _a >= 1 - _d / _alo)
        s3 = show(1 - _d / _alo >= 0)
        return s1 and s2 and s3


@theorem
def margin_from_positive_pericentre_gap():
    """q_p - d >= eta > 0 and (Q - d)/a >= 1 - d/a_lo: J = kappa (q_p - d)(Q - d)/a >=
    kappa (1 - d/a_lo) eta."""
    eta = unknown("eta")
    with given(
        _kappa > 0,
        _a > 0,
        _alo > 0,
        _d > 0,
        _alo >= _d,
        _a >= _alo,
        _e >= 0,
        _e < 1,
        eta > 0,
        _a * (1 - _e) - _d >= eta,
        (_a * (1 + _e) - _d) / _a >= 1 - _d / _alo,
    ):
        qp = _a * (1 - _e)
        Q = _a * (1 + _e)
        J = _kappa / _a * (qp - _d) * (Q - _d)
        return show(_kappa * (1 - _d / _alo) * eta <= J)


@theorem
def simple_bound_fails_when_the_second_factor_is_negative():
    """Correction 1.  In the regime where the second factor eta = q_p - d is negative, the apocentre
    factor can exceed 1 - d/a_lo, so J = kappa eta (Q - d)/a is at most kappa (1 - d/a_lo) eta, the
    opposite of the lemma's bound.  Concrete exact instance, no floats:
    kappa = 1, d = 1, a_lo = 2, a_hi = 4, a = 3, e = 9/10 give q_p = 3/10, Q = 57/10, eta = -7/10,
    (Q - d)/a = 47/30, J = -329/300, while kappa (1 - d/a_lo) eta = -7/20.  And -329/300 < -7/20."""
    kappa, a, d, alo, e = 1, 3, 1, 2, exact("9/10")
    qp = a * (1 - e)
    Q = a * (1 + e)
    eta = qp - d
    J = kappa / a * (qp - d) * (Q - d)
    claimed = kappa * (1 - d / alo) * eta
    return (
        show(qp == exact("3/10"))
        and show(exact("57/10") == Q)
        and show(eta == exact("-7/10"))
        and show((Q - d) / a == exact("47/30"))
        and show(exact("-329/300") == J)
        and show(claimed == exact("-7/20"))
        and show(claimed > J)
    )


# ---------------------------------------- 1. the floor gives a pericentre gap


@theorem
def pericentre_from_period_floor():
    """At the pericentre time t_p the Kepler radius is q_p and the true radius is >= d + delta; the
    position error is at most err, so q_p >= d + delta - err."""
    qp = unknown("q_p")
    rtrue = unknown("r at the pericentre time")
    err = unknown("err")
    with given(rtrue >= _d + _delta, err >= 0, qp >= rtrue - err):
        return show(qp >= _d + _delta - err)


@theorem
def closing_gives_a_positive_gap():
    """C_T S^-3 <= eps/2 and eps <= delta/2: delta - C_T S^-3 >= 3 delta/4 > 0, so eta is strictly
    positive.  This is exactly the corrected S_0 >= (2 C_T/eps)^(1/3)."""
    with given(
        _delta > 0,
        _eps > 0,
        _ct >= 0,
        _S > 0,
        _eps <= _delta / 2,
        2 * _ct / _eps <= _S**3,
    ):
        a1 = show(_ct / _S**3 <= _eps / 2)
        a2 = show(_delta - _ct / _S**3 >= 3 * _delta / 4)
        a3 = show(_delta - _ct / _S**3 > 0)
        return a1 and a2 and a3


@theorem
def the_strict_floor_gives_the_launch_margin():
    """Assembly at S >= S_0(delta): q_p - d >= delta - C_T S^-3 = eta >= 3 delta/4 > 0, and
    (Q - d)/a >= 1 - d/a_lo, so J >= kappa (1 - d/a_lo)(delta - C_T S^-3) >= (3/4) kappa
    (1 - d/a_lo) delta."""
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
        _eps > 0,
        _ct >= 0,
        _S > 0,
        _eps <= _delta / 2,
        2 * _ct / _eps <= _S**3,
        _a * (1 - _e) >= _d + _delta - _ct / _S**3,
        (_a * (1 + _e) - _d) / _a >= 1 - _d / _alo,
    ):
        qp = _a * (1 - _e)
        Q = _a * (1 + _e)
        J = _kappa / _a * (qp - _d) * (Q - _d)
        a1 = show(qp - _d >= 3 * _delta / 4)
        a2 = show(_kappa * (1 - _d / _alo) * (_delta - _ct / _S**3) <= J)
        a3 = show(
            _kappa * (1 - _d / _alo) * (_delta - _ct / _S**3)
            >= 3 / 4 * _kappa * (1 - _d / _alo) * _delta
        )
        return a1 and a2 and a3


# ---------------------------------------------------------------- 2. the operator norm of DF


@theorem
def cauchy_schwarz_from_a_unit_vector():
    """n = (a, b, c) with a^2 + b^2 + c^2 = 1 and h = (x, y, z): (n.h)^2 <= |h|^2.  This is
    Cauchy-Schwarz, proved from the unit constraint alone."""
    a, b, c, x, y, z = [unknown(n) for n in ("a", "b", "c", "x", "y", "z")]
    with given(a**2 + b**2 + c**2 == 1):
        return show((a * x + b * y + c * z) ** 2 <= x**2 + y**2 + z**2)


@theorem
def df_direction_norm_at_most_two():
    """n unit and (n.h)^2 <= |h|^2: |h - 3(n.h) n|^2 = |h|^2 + 3(n.h)^2 <= 4 |h|^2.  With
    DF(z) = (Id - 3 n n^T)/|z|^3 this is the pointwise bound |DF(z) h| <= 2 |h|/|z|^3; the
    operator norm is 2/|z|^3 (eigenvalues 1, 1, -2)."""
    a, b, c, x, y, z = [unknown(n) for n in ("a", "b", "c", "x", "y", "z")]
    with given(a**2 + b**2 + c**2 == 1, (a * x + b * y + c * z) ** 2 <= x**2 + y**2 + z**2):
        dd = a * x + b * y + c * z
        lhs = (x - 3 * dd * a) ** 2 + (y - 3 * dd * b) ** 2 + (z - 3 * dd * c) ** 2
        return show(lhs <= 4 * (x**2 + y**2 + z**2))


@theorem
def operator_norm_reduces_to_the_direction_bound():
    """|DF(z) h|^2 = |h - 3(n.h) n|^2 / |z|^6 <= 4 |h|^2 / |z|^6 for |z| > 0, given the direction
    bound.  Homogeneity only."""
    nn = unknown("|h minus 3 n dot h n|^2")
    hh = unknown("|h|^2")
    rho = unknown("rho", above=0)
    with given(nn <= 4 * hh, rho > 0):
        return show(nn / rho**6 <= 4 * hh / rho**6)


@theorem
def cauchy_schwarz_general():
    """(Y.q)^2 <= (Y.Y)(q.q) for the two vectors of the tide bound.  Mechanised so the cone geometry
    below can use it directly."""
    yx, yy, yz, qx, qy, qz = [unknown(n) for n in ("Yx", "Yy", "Yz", "qx", "qy", "qz")]
    yy2 = yx**2 + yy**2 + yz**2
    qq2 = qx**2 + qy**2 + qz**2
    yq = yx * qx + yy * qy + yz * qz
    with given():
        return show(yq**2 <= yy2 * qq2)


@theorem
def cone_geometry():
    """With |Y| = R, |q| = r, r <= R/2, s^2 <= 1 and |Y.q| <= R r: |Y + s q|^2 >= (R/2)^2, so every
    point of the segment has norm >= R/2.  Case split on sign(s).  This was the cone step of the
    tide bound; it is now mechanised (the scalar tail of `tide_bound_from_s1`)."""
    Yq = unknown("Y dot q")
    s = unknown("s")
    with given(_r <= _R / 2, s**2 <= 1, Yq >= -_R * _r, Yq <= _R * _r, _R > 0):
        C2 = _R**2 + 2 * s * Yq + s**2 * _r**2
        if s >= 0:
            a = show((_R - s * _r) ** 2 <= C2)
            b = show(_R - s * _r >= _R - _r)
            c = show((_R - _r) ** 2 >= (_R / 2) ** 2)
        else:
            a = show((_R + s * _r) ** 2 <= C2)
            b = show(_R + s * _r >= _R - _r)
            c = show((_R - _r) ** 2 >= (_R / 2) ** 2)
        return a and b and c


# ---------------------------------------------------------------- 3. the tide bound over one period


@theorem
def tide_scalar_chain():
    """The interval of length one gives |T| <= m_k (2/rho^3) r, and rho >= R/2 gives
    |T| <= 16 m_k r/R^3."""
    with given(_mk >= 0, _R > 0, _r >= 0, _mk * 2 * _r / (_R / 2) ** 3 >= _T):
        return show(16 * _mk * _r / _R**3 >= _T)


@theorem
def tide_constant_at_three_quarters_S():
    """r <= 3 a_hi and R >= 3 S/4: 16 m_k r/R^3 <= (1024/9) m_k a_hi/S^3 = tau_0."""
    tau0 = unknown("tau_0")
    with given(
        _mk >= 0,
        _ahi > 0,
        _S > 0,
        _r >= 0,
        _r <= 3 * _ahi,
        _R >= 3 * _S / 4,
        tau0 == exact("1024") / 9 * _mk * _ahi / _S**3,
    ):
        return show(16 * _mk * _r / _R**3 <= tau0)


@theorem
def tide_error_constant():
    """tau_0 (cosh z - 1)/L = C_T S^-3 with L = 2 kappa/d^3 and
    C_T = (512/9) m_k a_hi d^3 (cosh z - 1)/kappa.  Here `c` names cosh z; the identity is
    exact."""
    cc = unknown("c equals cosh z", above=0)
    with given(_mk >= 0, _ahi > 0, _d > 0, _kappa > 0, _S > 0, cc >= 1):
        tau0 = exact("1024") / 9 * _mk * _ahi / _S**3
        Lk = 2 * _kappa / _d**3
        CT = exact("512") / 9 * _mk * _ahi * _d**3 * (cc - 1) / _kappa
        return show(tau0 * (cc - 1) / Lk == CT / _S**3)


@theorem
def hyperbolic_argument_of_cosh():
    """L T_m^2 = (2 kappa/d^3)(4 pi^2 a_hi^3/kappa) = 8 pi^2 (a_hi/d)^3, so sqrt(L) T_m =
    2 pi sqrt2 (a_hi/d)^(3/2) = z."""
    with given(_kappa > 0, _d > 0, _ahi > 0):
        Tm2 = 4 * _pi**2 * _ahi**3 / _kappa
        return show(2 * _kappa / _d**3 * Tm2 == 8 * _pi**2 * (_ahi / _d) ** 3)


@theorem
def far_body_stays_far():
    """Outbound launch (R'(t0) >= 0) and R'' >= -16 m_tot/S^2 on the period: R(t) >=
    S - 8 m_tot (t - t0)^2/S^2 >= 3S/4 once S^3 >= 32 m_tot T_m^2.  This is the step that needs the
    outbound hypothesis (correction 2)."""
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


@theorem
def kepler_force_operator_norm():
    """||Df(x)|| = 2 kappa/rho^3 for rho = |x| (the same eigenvalue fact as the tide), so on the
    segment between x_K and q, whose norm is >= d, ||Df|| <= 2 kappa/d^3 = L.  Mechanised: the
    monotone step.  What remains of `kepler_comparison_existence` is the ODE existence and the
    mean-value inequality, not this operator norm."""
    rho = unknown("rho", above=0)
    with given(rho >= _d, _kappa > 0):
        Lk = 2 * _kappa / _d**3
        return show(2 * _kappa / rho**3 <= Lk)


# ------------------------------------------------------- 4. the comparison method, mechanised


@theorem
def lyapunov_change_inequality():
    """The change of g = v^2 + L e^2 under the two pointwise bounds V.Om <= L e v and E.V <= e v:
    2 V.Om + 2 L E.V <= 2 r g with r^2 = L.  This is the arithmetic core of the second-order
    comparison, mechanised (the square r (v - r e)^2 >= 0 is the sharp AM-GM)."""
    L, r = unknown("L", above=0), unknown("r", above=0)
    e, v = unknown("e", above=0), unknown("v", above=0)
    VdotO, EdotV = unknown("VdotO"), unknown("EdotV")
    with given(r**2 == L, VdotO <= L * e * v, EdotV <= e * v):
        return show(
            2 * VdotO + 2 * L * EdotV <= 2 * r * (v * v + L * e * e),
            using=[r * (v - r * e) ** 2 >= 0, e * v - EdotV >= 0, L * e * v - VdotO >= 0],
        )


@theorem
def lyapunov_change_with_tide():
    """With the tide: V.Om <= L e v + tau v gives
    2 V.Om + 2 L E.V <= (2 r + 1)(v^2 + L e^2) + tau^2, r^2 = L.  The comparison's rate is 2 r + 1,
    the additive term tau^2.  Mechanised."""
    L, r = unknown("L", above=0), unknown("r", above=0)
    e, v, tau = unknown("e", above=0), unknown("v", above=0), unknown("tau", above=0)
    VdotO, EdotV = unknown("VdotO"), unknown("EdotV")
    with given(r**2 == L, VdotO <= L * e * v + tau * v, EdotV <= e * v):
        g = v * v + L * e * e
        return show(
            2 * VdotO + 2 * L * EdotV <= (2 * r + 1) * g + tau**2,
            using=[
                r * (v - r * e) ** 2 >= 0,
                (v - tau) ** 2 >= 0,
                L * e * e >= 0,
                e * v - EdotV >= 0,
                L * e * v + tau * v - VdotO >= 0,
            ],
        )


@theorem
def gronwall_lift():
    """The second half of the comparison: a scalar g with g' <= K g + c (a slack
    s = K g + c - g' >= 0 supplies the <=) and g < a at the start obeys g < a E + W, E' = K E,
    W' = c E.  Shown by the library rule `gronwall`.  This is the lift the comparison needs; with
    `lyapunov_change_with_tide` it mechanises the method."""
    g, K, c = unknown("g"), unknown("K"), unknown("c")
    s = unknown("s")
    a, E, W = unknown("a", above=0), unknown("E"), unknown("W")
    return gronwall(
        g,
        [(g, K * g + c - s)],
        grows_by=K,
        adds=c,
        starts_below=a,
        growth=E,
        total=W,
        throughout=[s >= 0],
    )


@theorem
def surrogate_comparison_constant():
    """The surface the mechanised comparison reaches: with tau_0 = (1024/9) m_k a_hi/S^3, rate
    2 r + 1, and E_G = e^{z + T_m/2} (the exponential of the lift at T_m), the mechanised bound is
    err <= C_G S^-3, C_G = (1024/9) m_k a_hi E_G / w, w = sqrt(2 sqrt(L) + 1).  Here `E_G` and `w`
    name the two numbers; the identity tau_0 E_G / w = C_G/S^3 is exact.  C_G is a second, explicit
    admissible constant, independent of delta, a_lo, R'(t0) and the trip index.  It is not
    comparable with the sharp C_T (each is smaller in part of the range); the sharp C_T is the one
    the parent uses."""
    mk, ahi = unknown("m_k", above=0), unknown("a_hi", above=0)
    EG, w = unknown("E_G", above=0), unknown("w", above=0)
    CG = unknown("C_G", above=0)
    tau0 = exact("1024") / 9 * mk * ahi / _S**3
    with given(exact("1024") / 9 * mk * ahi * EG / w == CG, w > 0, _S > 0):
        return show(tau0 * EG / w == CG / _S**3)


@theorem
def comparison_method_mechanised():
    """The comparison method, joined: the operator norms and the cone (sections 2, 3), the change
    inequality and its tide form, the Gronwall lift, and the surrogate constant.  The one step this
    assembly does not check is the instantiation of the pointwise bounds V.Om <= L e v + tau v,
    E.V <= e v for the true error (a join; the mean value inequality, section 6 step 4 of the
    markdown)."""
    return (
        cauchy_schwarz_general()
        and cone_geometry()
        and kepler_force_operator_norm()
        and lyapunov_change_inequality()
        and lyapunov_change_with_tide()
        and gronwall_lift()
        and surrogate_comparison_constant()
    )


# ---------------------------------------------------------------- 5. the converse at one launch


@theorem
def converse_gap_from_margin():
    """J >= j > 0, Q - d <= 2 a_hi, a >= a_lo > 0: (q_p - d)(Q - d) = J a/kappa >= j a_lo/kappa, so
    q_p - d >= j a_lo/(2 kappa a_hi).  Margin and strict floor are the same information at one
    launch, up to S^-3."""
    j = unknown("j", above=0)
    qd = unknown("q_p minus d")
    Qd = unknown("Q minus d", above=0)
    with given(
        _kappa > 0,
        _alo > 0,
        _ahi > 0,
        _a >= _alo,
        Qd > 0,
        Qd <= 2 * _ahi,
        qd * Qd * _kappa >= j * _a,
    ):
        return show(qd >= j * _alo / (2 * _kappa * _ahi))


# ---------------------------------------------------------------- 6. the named sorries


@theorem
def tide_bound_from_s1():
    """|T| <= 16 m_k r/R^3 (item 1 of s1-tidal-force-and-potential-bounds-general).

    Mechanised here: the operator norm (cauchy_schwarz_from_a_unit_vector,
    df_direction_norm_at_most_two, operator_norm_reduces_to_the_direction_bound), the cone geometry
    (cauchy_schwarz_general, cone_geometry) and the scalar chain (tide_scalar_chain).  What remains
    is the length-one interval integral T = -m_k int_{-l2}^{l1} DF(Y + s q) q ds: chemlean has no
    primitive for the norm of a line integral (no vector-valued integration, no integration of a
    normed quantity).  Shown by hand in the markdown."""
    return sorry(
        "T = -m_k int_{-l2}^{l1} DF(Y + s q) q ds over an interval of length 1 has "
        "|T| <= m_k (sup ||DF||) |q| (length) <= 16 m_k r/R^3.  The operator-norm direction bound "
        "and the cone geometry ||Y + s q|| >= R/2 are mechanised in this file; the interval "
        "integral is the one step chemlean cannot express, and is shown by hand in the markdown "
        "(Obstruction, item T)."
    )


@theorem
def volterra_comparison():
    """The sharp comparison |E(t)| <= tau_0 (cosh(sqrt(L)(t - t0)) - 1)/L for t - t0 <= T_m.

    Chemlean's `gronwall` is first-order and scalar; the sharp second-order comparison, and only
    its *constant*, needs a rule chemlean does not have.  What *is* mechanised is the whole method
    up to the constant: `lyapunov_change_with_tide` (the change of g = |V|^2 + L|E|^2),
    `gronwall_lift` (g' <= K g + c => g < a e^{K t} + (c/K)(e^{K t} - 1)) and
    `surrogate_comparison_constant` (an explicit surrogate C_G).  The sharp constant is by
    hand, by the Volterra integral inequality and iteration of the positive kernel (markdown)."""
    return sorry(
        "Sharp cosh comparison: the method (change inequality + Gronwall lift) is mechanised, "
        "giving the explicit surrogate constant C_G = (1024/9) m_k a_hi e^{z + T_m/2}/"
        "sqrt(2 sqrt(L) + 1).  The sharp constant C_T is a refinement needing a "
        "second-order/integral comparison rule; shown by hand in the markdown "
        "(Obstruction, item C)."
    )


@theorem
def kepler_comparison_existence():
    """Existence and continuation of the true pair motion and the osculating Kepler motion on
    [t0, t0 + T_in] under the gap floor r >= d + delta, together with the mean-value inequality
    |E''| <= L|E| + tau_0.

    Mechanised here: the operator norm ||Df(x)|| = 2 kappa/rho^3 <= 2 kappa/d^3 = L
    (kepler_force_operator_norm).  What remains is (i) the existence/continuation of the two ODEs —
    chemlean has no ODE existence rule — and (ii) the mean-value inequality.  Shown by hand in the
    markdown."""
    return sorry(
        "Existence/continuation of the true and the osculating Kepler motions on "
        "[t0, t0 + T_in] under r >= d + delta, and the mean-value inequality "
        "|E''| <= L|E| + tau_0.  The operator norm ||Df|| <= 2 kappa/d^3 is mechanised "
        "(kepler_force_operator_norm); the ODE existence and the mean value step are shown "
        "by hand in the markdown (Obstruction, item E)."
    )


# ---------------------------------------------------------------- 7. assemblies


@theorem
def tide_and_error_assembly():
    """The one-period error: the tide bound, the far-body radius, the cone, the cosh argument and
    the constant C_T, joined."""
    return (
        tide_bound_from_s1()
        and kepler_comparison_existence()
        and volterra_comparison()
        and tide_scalar_chain()
        and tide_constant_at_three_quarters_S()
        and tide_error_constant()
        and hyperbolic_argument_of_cosh()
        and far_body_stays_far()
        and pair_stays_inside_the_cone()
    )


@theorem
def launch_margin_assembly():
    """The launch margin: the floor becomes a pericentre gap (pericentre_from_period_floor,
    closing_gives_a_positive_gap), the exact factorisation turns it into J
    (margin_from_positive_pericentre_gap) with the apocentre factor floor, and the converse."""
    return (
        J_factorisation()
        and apocentre_factor_clears_d()
        and margin_from_positive_pericentre_gap()
        and simple_bound_fails_when_the_second_factor_is_negative()
        and pericentre_from_period_floor()
        and closing_gives_a_positive_gap()
        and the_strict_floor_gives_the_launch_margin()
        and converse_gap_from_margin()
    )


@theorem
def whole_leaf():
    return (
        tide_and_error_assembly()
        and launch_margin_assembly()
        and comparison_method_mechanised()
        and cauchy_schwarz_from_a_unit_vector()
        and df_direction_norm_at_most_two()
        and operator_norm_reduces_to_the_direction_bound()
    )
