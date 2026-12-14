"""Leaf b4-s1-excursions-b4-compact-j-peri: J-peri, with explicit constants.

Group s1-excursions, strategy B (compactness and exact rational instances). Covers residual
s1-excursions-r26 = the named sorry `actual_gap_reaches_the_osculating_periapsis` of
c1-a2-uniform-margin-iff-bounded-with-strict-floor: within one inner period after a launch the
actual pair gap comes within eta(S) -> 0 of the osculating pericentre.

Statement (J-peri). Let t0 be a launch of the inner pair (i,j), far body k, hit distance d > 0, with
osculating elements a in [a_lo, a_hi] (d <= a_lo), e in [0,1), pericentre q_p = a(1-e), apocentre
Q = a(1+e), inner period T_in = 2 pi sqrt(a^3/kappa) <= T_m. Suppose

    (H1) the motion exists on [t0, t0 + T_in];
    (H2) every pair gap on [t0, t0 + T_in] is >= d            (NOHIT on the period);
    (H3) R(t) >= S/2 on [t0, t0 + T_in];
    (H4) S >= S_0 := max(12 a_hi, (4 C/d)^(1/3), 2 V T_in),
         C = 24 m_k a_hi d^3 (cosh z - 1)/kappa,  z = 8 pi (a_hi/d)^(3/2).

Then some t_p in [t0, t0 + T_in] has  |r(t_p) - q_p| <= C S^-3  (the two-sided reading),  and in
particular  min_{[t0,t0+T_in]} r <= q_p + C S^-3   and   q_p >= d - C S^-3.

Two-sided: the true gap passes within C S^-3 of the osculating pericentre, above or below. This is
stronger than the one-sided `min r <= q_p + eta` the previous version of this leaf proved, and it
is what the a2 step `(ii) => (i-b)` reads off (only the `q_p >= d - C S^-3` half is used there).

Improvement over the previous version of this leaf:
  (a) the operator-norm input `||DF(z)|| = 2/|z|^3` is now MECHANISED (three theorems:
      cauchy_schwarz_from_a_unit_vector, df_direction_norm_at_most_two,
      operator_norm_reduces_to_the_direction_bound), as in the sibling
      b4-s1-excursions-b4-compact-launch-j-from-floor; only the length-one interval integral and
      the cone geometry remain the named sorry `tide_bound_from_s1`;
  (b) the volterra comparison is stated with the CORRECT iterated-kernel proof (the previous
      version's monotone-iteration argument had no base case -- see the markdown, section 4);
  (c) the segment-distance theorem is now the true implication |z_s| >= d - err >= d/2, not the
      vacuous restatement of the previous version.

This program checks the scalar algebra only (chemlean has no vectors, integrals, or cosh). The three
analytic inputs are named sorries at the end and are proved by hand in the .md.

Joins made by reading (no program checks them; the .md lists them in full):
  J-set    q'' = -kappa q/r^3 + T, T = m_k[F(Y - l_2 q) - F(Y + l_1 q)], F(z) = z/|z|^3.
  J-op     ||DF(z)|| = 2/|z|^3 (direction bound mechanised), ||Df(x)|| = 2 kappa/|x|^3.
  J-kepler x_K the osculating Kepler arc: r_K <= Q, the minimum over a period is q_p, T_in <= T_m.
  J-osc    r(t) lies on its osculating ellipse: r >= a(t)(1-e(t)), r <= Q(t) < 2 a_hi.
  J-inst   chemlean does not link unknowns across theorems; the assemblies join with `and`.
Sources (read status in the .md): c1-a2-uniform-margin-iff-bounded-with-strict-floor (read),
b4-s1-excursions-jperi-and-launch (read), b4-s1-excursions-b4-compact-launch-j-from-floor (read),
s1-tidal-force-and-potential-bounds-general (read), s1-far-gaps-and-pair-identity (read),
CORE-c1-drift (read). No float run. No outside paper.
"""

from chemlean import *

# ------------------------------------------------------------------ symbols
_kappa = unknown("kappa", above=0)
_d = unknown("d", above=0)
_alo = unknown("a_lo", above=0)
_ahi = unknown("a_hi", above=0)
_a = unknown("a", above=0)
_e = unknown("e")
_mk = unknown("m_k", above=0)
_R = unknown("R", above=0)
_r = unknown("r", above=0)
_S = unknown("S", above=0)
_T = unknown("T")
_z = unknown("z", above=0)
_err = unknown("err", above=0)
_cz = unknown("cosh z", above=1)
_pi = unknown("pi", above=0)
_C = unknown("C", above=0)


# ----------------------------------- Part 0a. the operator norm of DF, mechanised
# The direction bound |h - 3(n.h) n| <= 2 |h| for a unit n is a polynomial inequality:
# with DF(z) = (Id - 3 n n^T)/|z|^3 it is |DF(z) h| <= 2 |h| / |z|^3, the operator norm 2/|z|^3
# (eigenvalues 1, 1, -2). This closes the previous version's named sorry
# `operator_norm_of_the_force_gradient` down to the interval integral below.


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
    bound. Homogeneity only, so ||DF(z)|| = 2/|z|^3 (the largest eigenvalue of DF is -2/|z|^3 in
    modulus, since I - 3 n n^T has eigenvalues -2, 1, 1)."""
    nn = unknown("|h minus 3 n dot h n|^2")
    hh = unknown("|h|^2")
    rho = unknown("rho", above=0)
    with given(nn <= 4 * hh, rho > 0):
        return show(nn / rho**6 <= 4 * hh / rho**6)


# ------------------------------------------ Part 0b. the tide, geometry, Lipschitz


@theorem
def tide_bound_scalar_chain():
    """|T| <= m_k (2/rho^3) r with rho >= R/2 gives |T| <= 16 m_k r / R^3.

    T = m_k int_{[-l_2,l_1]} DF(Y + s q) q ds over an interval of length l_1 + l_2 = 1, and
    |DF h| <= 2|h|/rho^3 with rho the least distance to the origin, so |T| <= m_k (2/rho^3) r."""
    with given(_mk >= 0, _R > 0, _r >= 0, _mk * 2 * _r / (_R / 2) ** 3 >= _T):
        return show(16 * _mk * _r / _R**3 >= _T)


@theorem
def the_segment_stays_at_least_half_d_from_the_origin():
    """Every point of the segment from x_K(t) to q(t) has |z_s| >= d - err (from the q-endpoint,
    NOHIT |q| >= d), and err <= d/2 gives |z_s| >= d/2 > 0.

    |z_s| >= |q(t)| - (1-s) err >= d - err and |z_s| >= |x_K(t)| - s err >= q_p - err; the larger
    lower bound is max(d, q_p) - err >= d - err. So with the running bound err <= d/2 the segment
    never reaches the origin and ||Df|| <= 2 kappa/(d/2)^3 = 16 kappa/d^3 = L on it."""
    with given(_d > 0, _err <= _d / 2, _z >= _d - _err):
        return show(_z >= _d / 2) and show(_z > 0)


@theorem
def the_lipschitz_constant_on_the_period():
    """||Df|| = 2 kappa/|z|^3 and |z| >= d/2 give L = 16 kappa/d^3 >= 2 kappa/|z|^3."""
    L = unknown("L")
    with given(_kappa > 0, _d > 0, _z > 0, _z >= _d / 2, 16 * _kappa / _d**3 == L):
        return show(2 * _kappa / _z**3 <= L)


@theorem
def the_pair_stays_inside_the_cone():
    """r <= 3 a_hi, R >= S/2, S >= 12 a_hi give r <= R/2, so |Y + s q| >= R - r >= R/2 for
    |s| <= 1."""
    with given(_ahi > 0, _r >= 0, _r <= 3 * _ahi, _R >= _S / 2, 12 * _ahi <= _S):
        return show(_r <= 3 * _ahi) and show(_r <= _R / 2)


@theorem
def the_tide_constant_at_half_S():
    """r <= 3 a_hi and R >= S/2 give 16 m_k r/R^3 <= 384 m_k a_hi/S^3 = tau_0."""
    tau0 = unknown("tau_0")
    with given(
        _mk >= 0,
        _ahi > 0,
        _S > 0,
        _r >= 0,
        _r <= 3 * _ahi,
        _R >= _S / 2,
        tau0 == exact("384") * _mk * _ahi / _S**3,
    ):
        return show(16 * _mk * _r / _R**3 <= tau0)


# ------------------------------------------------- Part 1. the comparison error constant


@theorem
def the_comparison_error_constant():
    """tau_0 (cosh z - 1)/L = C S^-3 with tau_0 = 384 m_k a_hi/S^3, L = 16 kappa/d^3,
    C = 24 m_k a_hi d^3 (cosh z - 1)/kappa."""
    tau0 = unknown("tau_0")
    L = unknown("L")
    Cv = unknown("C")
    with given(
        _mk >= 0,
        _ahi > 0,
        _d > 0,
        _kappa > 0,
        _S > 0,
        _cz >= 1,
        tau0 == exact("384") * _mk * _ahi / _S**3,
        16 * _kappa / _d**3 == L,
        Cv == 24 * _mk * _ahi * _d**3 * (_cz - 1) / _kappa,
    ):
        return show(tau0 * (_cz - 1) / L == Cv / _S**3)


@theorem
def the_hyperbolic_argument_of_cosh():
    """L T_m^2 = (16 kappa/d^3)(4 pi^2 a_hi^3/kappa) = 64 pi^2 (a_hi/d)^3, so sqrt(L) T_m = z with
    z = 8 pi (a_hi/d)^(3/2). `pi` is a symbol here, not the library constant, so the identity is
    exact."""
    with given(_kappa > 0, _d > 0, _ahi > 0):
        Tm2 = 4 * _pi**2 * _ahi**3 / _kappa
        return show(16 * _kappa / _d**3 * Tm2 == 64 * _pi**2 * (_ahi / _d) ** 3)


# ------------------------------------------------------------------ Part 2. closing the bootstrap


@theorem
def the_error_at_S0_is_below_a_quarter_d():
    """S^3 >= 4 C/d gives C S^-3 <= d/4 < d/2: the running error stays strictly below eps = d/2,
    so the segment distance d - err stays above d/2 with room and the bootstrap closes."""
    with given(_C >= 0, _d > 0, _S > 0, 4 * _C / _d <= _S**3):
        return show(_d / 4 >= _C / _S**3)


@theorem
def the_error_tends_to_zero():
    """For any tolerance tol > 0, S^3 >= C/tol gives C S^-3 <= tol, so eta(S) = C S^-3 -> 0."""
    tol = unknown("tol", above=0)
    with given(_C >= 0, tol > 0, _S > 0, _C / tol <= _S**3):
        return show(tol >= _C / _S**3)


# ----------------------------------------- Part 3. the two-sided pericentre assembly


@theorem
def the_true_gap_meets_the_osculating_pericentre():
    """At the pericentre time t_p, q_p = r_K(t_p) and the position error is <= err, so the true
    radius r(t_p) = |q(t_p)| obeys |r(t_p) - q_p| <= err: the reverse triangle inequality
    ||q| - |x_K|| <= |q - x_K|. This is the honest two-sided reading of `reaches the pericentre`."""
    qp = unknown("q_p")
    rK = unknown("r_K equals r_K t_p")
    rtrue = unknown("r t_p")
    with given(qp == rK, _err >= 0, rtrue >= rK - _err, rtrue <= rK + _err):
        return show(rtrue <= qp + _err) and show(rtrue >= qp - _err)


@theorem
def the_period_minimum_is_at_most_the_osculating_pericentre_plus_the_error():
    """r at the pericentre time is <= q_p + err with err <= C S^-3, and the period minimum is at
    most that r: min r <= q_p + C S^-3."""
    qp = unknown("q_p")
    rtrue = unknown("r at the pericentre time")
    minr = unknown("min over the period of r")
    with given(_err >= 0, rtrue <= qp + _err, minr <= rtrue, _err <= _C / _S**3):
        return show(minr <= qp + _C / _S**3)


@theorem
def the_nohit_floor_becomes_a_pericentre_gap():
    """min r >= d and min r <= q_p + C S^-3 give q_p >= d - C S^-3: NOHIT keeps the osculating
    pericentre within C S^-3 of the floor."""
    qp = unknown("q_p")
    minr = unknown("min over the period of r")
    with given(_err >= 0, minr >= _d, minr <= qp + _err, _err <= _C / _S**3):
        return show(qp >= _d - _C / _S**3)


@theorem
def the_strict_floor_becomes_a_pericentre_gap():
    """min r >= d + delta, delta > 0, and min r <= q_p + C S^-3 give q_p >= d + delta - C S^-3.
    This is the form the a2 equivalence uses."""
    qp = unknown("q_p")
    minr = unknown("min over the period of r")
    delta = unknown("delta", above=0)
    with given(_err >= 0, delta > 0, minr >= _d + delta, minr <= qp + _err, _err <= _C / _S**3):
        return show(qp >= _d + delta - _C / _S**3)


# --------------------------------------- Part 4. discharging R >= S/2 by a speed bound

_V = unknown("V", above=0)
_Tin = unknown("T_in", above=0)
_mi = unknown("m_i", above=0)
_mj = unknown("m_j", above=0)
_muo = unknown("mu_o", above=0)


@theorem
def the_far_body_stays_at_half_S_from_the_launch_speed():
    """R(t0) = S, |Y'(s)| <= V on [t0, t], S >= 2 V T_in, 0 <= t - t0 <= T_in:
    R(t) >= S - V (t - t0) >= S - V T_in >= S/2."""
    el = unknown("t minus t0", above=0)
    with given(_V >= 0, _S > 0, el <= _Tin, _Tin >= 0, 2 * _V * _Tin <= _S, _S - _V * el <= _R):
        a1 = show(_S - _V * _Tin <= _R)
        a2 = show(_S - _V * _Tin >= _S / 2)
        return a1 and a2


@theorem
def the_speed_bound_reduces_to_two_pair_terms():
    """(mu_o/2) V^2 <= -E + m_i m_j/d + m_k kappa/d_min, E = -epos <= 0, d_min >= S/4,
    4 m_k kappa/S <= m_i m_j/d give (mu_o/2) V^2 <= 2 m_i m_j/d."""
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
    """(mu_o/2) V^2 <= 2 m_i m_j/d gives V^2 <= 4 m_i m_j/(mu_o d)."""
    with given(_muo > 0, _mi > 0, _mj > 0, _d > 0, _muo / 2 * _V**2 <= 2 * _mi * _mj / _d):
        return show(4 * _mi * _mj / (_muo * _d) >= _V**2)


# ------------------------------------------------ Part 5. the launch margin corollary


@theorem
def the_pericentre_gap_gives_the_launch_margin():
    """a in [a_lo, a_hi], a <= a_hi, e in [0,1), q_p = a(1-e), Q = a(1+e), q_p - d >= delta/2 > 0
    give J = kappa (q_p - d)(Q - d)/a >= kappa (delta/2)^2/a_hi."""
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


@theorem
def the_osculating_pericentre_gap_above_half_delta():
    """q_p >= d + delta - C S^-3 and C S^-3 <= delta/2 give q_p - d >= delta/2 > 0, so the
    pericentre gap used by `the_pericentre_gap_gives_the_launch_margin` holds."""
    qp = unknown("q_p")
    delta = unknown("delta", above=0)
    with given(delta > 0, _C >= 0, _S > 0, delta / 2 >= _C / _S**3, qp >= _d + delta - _C / _S**3):
        return show(qp - _d >= delta / 2)


# ------------------------------------------------------------------ Part 6. the named sorries


@theorem
def tide_bound_from_s1():
    """|T| <= 16 m_k r/R^3 when r <= R/2 (item 1 of s1-tidal-force-and-potential-bounds-general).

    The pointwise direction bound |DF(z) h| <= 2|h|/|z|^3 is MECHANISED above
    (cauchy_schwarz_from_a_unit_vector, df_direction_norm_at_most_two,
    operator_norm_reduces_to_the_direction_bound), and the scalar chain (tide_bound_scalar_chain).
    What remains is the length-one interval integral T = -m_k int_{-l2}^{l1} DF(Y + s q) q ds and
    the cone geometry |Y + s q| >= R/2, shown by hand in the .md, section 4."""
    return sorry(
        "T = -m_k int_{-l2}^{l1} DF(Y + s q) q ds over an interval of length l_1 + l_2 = 1, with "
        "|DF(z) h| <= 2 |h|/|z|^3 and |Y + s q| >= R/2, so |T| <= 16 m_k r/R^3. The direction "
        "bound is mechanised in this file; the interval integral and the cone geometry are shown "
        "by hand in the markdown, section 4."
    )


@theorem
def volterra_comparison():
    """E = q - x_K obeys E'' = f(q) - f(x_K) + T, E(t0) = E'(t0) = 0, and |E''| <= L |E| + tau on
    the period; then |E(t)| <= tau (cosh(sqrt L (t - t0)) - 1)/L."""
    return sorry(
        "E(t) = int_{t0}^t (t - s) E''(s) ds, so with w = |E|, w <= int_{t0}^t (t - s)(L w + tau) "
        "ds. Let u = tau (cosh(sqrt L (t - t0)) - 1)/L, the solution of u'' = L u + tau with "
        "u(t0) = u'(t0) = 0; then u = Phi(u) with Phi(w) = int (t-s)(L w + tau) ds. The difference "
        "d = w - u obeys d <= Phi_lin(d), Phi_lin(d) = int (t-s) L d(s) ds, so its positive part "
        "d_+ obeys d_+(t) <= M L^n (t-t0)^{2n}/(2n)! for every n (iterating the positive kernel), "
        "hence d_+ = 0 and w <= u. Shown by hand in the .md, section 4."
    )


@theorem
def the_osculating_kepler_arc_reaches_the_pericentre():
    """The osculating Kepler arc x_K exists on [t0, t0 + T_in], is the Kepler ellipse with elements
    (a, e), r_K <= Q, and r_K = q_p = a(1 - e) at some time in [t0, t0 + T_in]; T_in <= T_m."""
    return sorry(
        "The osculating Kepler orbit at t0 has the same position and velocity as the pair and "
        "elements (a, e), a Kepler ellipse that exists for all time (a > 0, 0 <= e < 1, so "
        "q_p = a(1 - e) > 0 and no collision). Its radial distance runs between q_p and Q = a(1+e) "
        "once per period T_in, so some t_p in [t0, t0 + T_in] has r_K(t_p) = q_p; "
        "T_in = 2 pi sqrt(a^3/kappa) <= T_m. Textbook; shown by hand in the .md, section 3."
    )


# ------------------------------------------------------------------ Part 7. assemblies


@theorem
def J_peri_assembly():
    """J-peri, assembled: over one inner period at R >= S/2 with the NOHIT floor, the actual gap
    comes within eta(S) = C S^-3 of the launch osculating pericentre, |r(t_p) - q_p| <= C S^-3,
    so min r <= q_p + C S^-3 and q_p >= d - C S^-3. Rests on the three named sorries and the
    scalars."""
    return (
        operator_norm_reduces_to_the_direction_bound()
        and df_direction_norm_at_most_two()
        and cauchy_schwarz_from_a_unit_vector()
        and tide_bound_from_s1()
        and volterra_comparison()
        and the_osculating_kepler_arc_reaches_the_pericentre()
        and tide_bound_scalar_chain()
        and the_segment_stays_at_least_half_d_from_the_origin()
        and the_lipschitz_constant_on_the_period()
        and the_pair_stays_inside_the_cone()
        and the_tide_constant_at_half_S()
        and the_comparison_error_constant()
        and the_hyperbolic_argument_of_cosh()
        and the_error_at_S0_is_below_a_quarter_d()
        and the_error_tends_to_zero()
        and the_true_gap_meets_the_osculating_pericentre()
        and the_period_minimum_is_at_most_the_osculating_pericentre_plus_the_error()
        and the_nohit_floor_becomes_a_pericentre_gap()
    )


@theorem
def the_strict_floor_launch_margin_assembly():
    """The corollary the a2 equivalence uses: a strict floor d + delta on one period gives
    q_p >= d + delta - C S^-3 >= d + delta/2 and then J >= kappa (delta/2)^2/a_hi."""
    return (
        J_peri_assembly()
        and the_strict_floor_becomes_a_pericentre_gap()
        and the_error_at_S0_is_below_a_quarter_d()
        and the_osculating_pericentre_gap_above_half_delta()
        and the_pericentre_gap_gives_the_launch_margin()
    )


@theorem
def the_speed_route_assembly():
    """The R >= S/2 hypothesis is discharged by the launch speed bound: E < 0 and a bounded pair
    give V^2 <= 4 m_i m_j/(mu_o d), and S >= 2 V T_in keeps R >= S/2."""
    return (
        the_speed_bound_reduces_to_two_pair_terms()
        and the_speed_constant()
        and the_far_body_stays_at_half_S_from_the_launch_speed()
    )


@theorem
def whole_leaf():
    return (
        J_peri_assembly()
        and the_strict_floor_launch_margin_assembly()
        and the_speed_route_assembly()
    )
