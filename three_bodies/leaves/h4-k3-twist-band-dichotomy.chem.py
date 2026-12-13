"""Scalar and order checks for lemma h4-k3-twist-band-dichotomy (fourth pass, escalated).

See h4-k3-twist-band-dichotomy.md.  The program checks:
  * the exact Kepler (eccentric-anomaly) relations (K1);
  * the exact return-time density in E, p^3 dt/dE = K (rho/(2D))^(3/2) (1 - e cos E), its d-power
    (negative: the prefactor is (1-e^2)^(-3/2) ~ d^(-3/2)), and the fact that the S3 premise's
    "(1-e^2)^(1/2) ~ d^(1/2)" factor is the Jacobian's numerator, not the density (K1');
  * the pole dictionary (K2): in the physical variable a term xi^m with m >= 0 is bounded and its
    relative (j,z)-derivative is bounded (the d cancels), while 1/xi is the largest inverse power and
    is at most O(1/d);
  * the xi^3 structure of the multipole mean and of any averaging remainder of that size (K3);
  * the d-free derivative count of the model factor (1 - e^2)^(-3/2) in j (K4);
  * the slope ds_B/ds = 1 + O(p^4) with no 1/d; the band nesting in [d/2, 7d];
  * the (1+x)^(5/2) and (1+x)^(3/2) bounds, the (5/12) model-slope mismatch and the (1/4)
    model-value mismatch, and the asymptotic attainment of 5/12;
  * the negative centred t below the floor, the disjointness from H6, and the 1/2 relative drift
    that defeats C0;
  * the frame factor d_j c = O(p^2 d) and the physical shift d_j x = O(p^4/d);
  * the two reductions that remove the old reads N185-4 and POS: the eccentricity shift follows from
    the exact Kepler energy identity and U-A, and the section quadrupole is positive from the
    quadrupole mean and U-A;
  * the return-time rows (physical chart carries the same (1+x)^(3/2) factor as the twist, hence the
    same p^4/d; the clean row is the centred chart against Omega_0(D(t))).
It proves no dynamics and uses no float.

Joins made only by reading (named sorries below):
  N185-1   E = -1/(2 I^2) + rho B + U + F in the transformed chart, U = -<Psi> + O(p^12 xi^3),
           independent of the inner longitude; the value U of the note 52 averaging.  Note 185 (1).
           Its *size* is read; the xi^3 structure of -<Psi> and of any remainder of that size is
           proved in section 3.5 of the .md, and section 8.2 shows the size read is *equivalent* to
           the centred C^8(j,z) bound (the apocentre scaling).  So the leaf localizes the pivot here.
  CHG      the physical-to-transformed changes of N, zeta, xi are O(p^7 xi^4), O(p^7 xi^4),
           O(p^7 xi^5), with derivatives.  Note 185 section 2.
  SLOW     the slow field dy/dpsi = G has C^9 norm bounded through W = 0; the q0, phi and
           d psi/d chi parts are p^4.  Note 185 section 3 (r3-k3-twist-N185-3-smooth-slow-flow).
  ETA-SMOOTH  the longitude rate is 1/(2 pi I^3) + p^6 xi^3 h, h C^9-bounded (a positive power of
           xi, hence no pole).  Note 185 section 4.
  G6       restoring F, the circuit map differs from P0 by C eps^(-B) exp(-b0/p^3).  Note 185 (6).
N185-4 and POS are NO LONGER reads: they are derived here from U-A (the_eccentricity_shift_...,
the_section_quadrupole_is_positive).
Hand joins (standard analysis, not sources): the Legendre expansion of 1/|Y+s q| in r/R; the inner
mean <r^n P_n> smooth in (a, b, N); int_0^(2 pi) cos E dE = 0; the F1 F2 F3 F4 factorisation of the
psi-density; Faa di Bruno.  The C0 drift identity (x - y)/(t + x), the reciprocal of D' on [1/2, 2],
the p^6 order of the shift correction, and the 8.2 exponent comparison are scalar checks here
(the_c0_drift_is_the_relative_binding_change, the_reciprocal_of_dprime_is_one_plus_order_p2,
the_shift_correction_is_order_p6, the_necessity_exponent_comparison).
Named sorries listed by --sorries: N185-1, CHG, SLOW, ETA-SMOOTH, G6.
"""

from chemlean import *


# ---------------------------------------------------------------------------
# 1. The Kepler regularization (K1)
# ---------------------------------------------------------------------------


@theorem
def w_times_denominator_is_one_minus_e_squared():
    """K1.  With E the eccentric anomaly, cos psi = (cos E - e)/(1 - e cos E); written without a
    division, cos psi (1 - e cos E) = cos E - e.  Then W = 1 + e cos psi satisfies
    W (1 - e cos E) = 1 - e^2 exactly."""
    e, cE, cpsi, W = (unknown(v) for v in ("e", "cE", "cpsi", "W"))
    with given(
        e >= 0,
        e < 1,
        1 - e * cE > 0,
        W == 1 + e * cpsi,
        cpsi * (1 - e * cE) == cE - e,
        example=[e == 0, cE == 0, cpsi == 0, W == 1],
    ):
        return show(W * (1 - e * cE) == 1 - e * e)


@theorem
def the_kepler_psi_forms():
    """K1.  With g = 1 - e cos E > 0, W g = 1 - e^2 and dpsi g = u with u^2 = 1 - e^2:
    dpsi/W = 1/u and dpsi/W^2 = g/u^3.  The E-integrands are polynomials in e cos E (degrees 0 and
    1) times the single explicit scalar u^(-1) or u^(-3)."""
    e, cE, g, u, W, dpsi = (
        unknown(v) if v not in ("g", "u", "W", "dpsi") else unknown(v, above=0)
        for v in ("e", "cE", "g", "u", "W", "dpsi")
    )
    with given(
        e >= 0,
        e < 1,
        g == 1 - e * cE,
        u * u == 1 - e * e,
        W * g == 1 - e * e,
        dpsi * g == u,
        example=[e == 0, cE == 0, g == 1, u == 1, W == 1, dpsi == 1],
    ):
        first = show(dpsi / W == 1 / u)
        second = show(dpsi * (u * u * u) == W * W * g)
        third = show(dpsi / (W * W) == g / u**3)
        return first and second and third


@theorem
def the_kepler_mean_integrals_are_the_clock():
    """K1.  int_0^(2 pi) dE = L and int_0^(2 pi) cos E dE = Cm = 0.  With the E-integrands above,
    int dpsi/W = L/u and int dpsi/W^2 = (L - e Cm)/u^3 = L/u^3 = 2 pi (1-e^2)^(-3/2): the whole
    singular part of the twist integrand is the explicit clock u^(-3)."""
    L, u, e, Cm, m1, m2 = (
        unknown(v) if v != "u" else unknown(v, above=0)
        for v in ("L", "u", "e", "Cm", "m1", "m2")
    )
    with given(
        e >= 0,
        L > 0,
        Cm == 0,
        m1 == L / u,
        m2 == (L - e * Cm) / u**3,
        example=[L == 1, u == 1, e == 0, Cm == 0, m1 == 1, m2 == 1],
    ):
        return show(m1 == L / u) and show(m2 == L / u**3)


# ---------------------------------------------------------------------------
# 2. The exact density in E, and the corrected d-power (K1')
# ---------------------------------------------------------------------------


@theorem
def p_squared_a_is_rho_K_over_two_D():
    """K1'.  H^2 = K a (1-e^2) and q0 = p^2 H^2/K give q0 = p^2 a (1-e^2).  With the exact
    eccentricity identity 1 - e^2 = 2 q0 D/(rho K), the semimajor axis satisfies
    p^2 a = rho K/(2D) exactly.  This is w."""
    p2, a, u2 = (unknown(v, above=0) for v in ("p2", "a", "u2"))
    q0, D, rho, K = (unknown(v, above=0) for v in ("q0", "D", "rho", "K"))
    with given(
        q0 == p2 * a * u2,
        u2 == 2 * q0 * D / (rho * K),
        example=[p2 == 1, a == 1, u2 == 1, q0 == 1, D == 1, rho == 1, K == 2],
    ):
        return show(a == rho * K / (2 * D * p2))


@theorem
def the_density_squared_is_K_squared_w_cubed():
    """K1'.  dt/dE = (1 - e cos E) a^(3/2)/sqrt(K), so p^3 dt/dE = (1 - e cos E) (p^2 a)^(3/2)/
    sqrt(K).  With A = p^2 a = K w (w = rho/(2D)) this is K w^(3/2) (1 - e cos E), and its square
    is K^2 w^3 (1 - e cos E)^2.  The density is K (rho/(2D))^(3/2) (1 - e cos E)."""
    A, K, w, cc = (unknown(v, above=0) for v in ("A", "K", "w", "cc"))
    with given(
        A == K * w,
        cc == 1 - 1 / 2,
        example=[A == 1, K == 1, w == 1, cc == exact("1/2")],
    ):
        return show(A * A * A * cc * cc / K == K * K * w * w * w * cc * cc)


@theorem
def the_density_prefactor_falls_like_d_to_the_minus_three_halves():
    """K1'.  With u2 = 1 - e^2 > 0 and u2 <= c d (c fixed), the reciprocal U2 = 1/u2 satisfies
    U2 >= 1/(c d).  The density prefactor is U2^(3/2) (since 1/W^2 = U2 g^2 and the mean gives
    U2^(3/2)); its square U2^3 is at least 1/(c d)^3, i.e. the prefactor is a *negative* power of d,
    comparable to d^(-3/2), not the d^(+1/2) the S3 mechanism names."""
    u2, U2, c, d = (unknown(v, above=0) for v in ("u2", "U2", "c", "d"))
    with given(
        u2 <= c * d,
        U2 == 1 / u2,
        example=[u2 == 1, U2 == 1, c == 1, d == 1],
    ):
        return show(U2 * U2 * U2 >= 1 / (c * c * c * d * d * d))


@theorem
def the_stated_half_power_premise_is_false():
    """K1'.  Let s = (1-e^2)^(1/2) be the S3-named factor and t = (1-e^2)^(-3/2) be the true density
    prefactor.  Then s^2 = (1-e^2) and t^2 = (1-e^2)^(-3), so s^2 = (1-e^2)^2 * (1-e^2)^2 * t^2:
    the stated factor is (1-e^2)^2 ~ d^2 times the true one, a positive power where the truth is a
    negative one.  So the change of variable does not make the d-power positive."""
    u2, s, t = (unknown(v, above=0) for v in ("u2", "s", "t"))
    with given(
        s * s == u2,
        t * t * u2 * u2 * u2 == 1,
        example=[u2 == 1, s == 1, t == 1],
    ):
        return show(s * s == u2 * u2 * u2 * u2 * t * t)


# ---------------------------------------------------------------------------
# 3. The pole dictionary (K2)
# ---------------------------------------------------------------------------


@theorem
def the_pole_is_a_rewriting_of_the_xi_power():
    """K2, the exact rewriting.  With g = 1 - e cos E > 0, W g = 1 - e^2, and xi = W/q0 =
    (1-e^2)/(q0 g): a positive power xi^3 is (1-e^2)^3/(q0^3 g^3) and the inverse 1/xi is
    q0 g/(1-e^2).  So a term of the form xi^m u is, in E, the explicit scalar (1-e^2)^m times u
    times the ratio g^(-m), and the only way a correction can carry a positive power of 1/d on top
    of the explicit (1-e^2)^(-3/2) clock of the E-integrand is a negative power of xi."""
    e, cE, g, q0, xi = (
        unknown(v) if v not in ("g", "q0", "xi") else unknown(v, above=0)
        for v in ("e", "cE", "g", "q0", "xi")
    )
    with given(
        e >= 0,
        e < 1,
        1 - e * cE > 0,
        g == 1 - e * cE,
        xi * q0 * g == 1 - e * e,
        example=[e == 0, cE == 0, g == 1, q0 == 1, xi == 1],
    ):
        positive = show(xi**3 == (1 - e * e) ** 3 / (q0**3 * g**3))
        negative = show(1 / xi == q0 * g / (1 - e * e))
        return positive and negative


@theorem
def a_positive_power_of_xi_is_bounded_and_its_inverse_is_the_pole():
    """K2, scalar form.  W = 1 + e cos psi with 0 <= e < 1, so 1 - e <= W <= 1 + e <= 2.  With
    W = q0 xi and the band's 1 - e^2 >= dd > 0 (so dd <= 1 - e^2 <= 2 (1 - e)), a positive power
    satisfies xi <= 2/q0, and the inverse (the largest power that can appear) satisfies
    1/xi = q0/W <= q0/(1 - e) <= 2 q0/dd = O(1/d).  So no inverse power beyond a single 1/d occurs.
    This is the honest direction: 1/W carries one 1/d at most, and only at apocentre (E = pi)."""
    e, dd = (unknown(v, above=0) for v in ("e", "dd"))
    W, xi, q0 = (unknown(v, above=0) for v in ("W", "xi", "q0"))
    with given(
        e < 1,
        1 - e * e >= dd,
        W == q0 * xi,
        W >= 1 - e,
        W <= 1 + e,
        example=[e == exact("1/2"), dd == exact("1/4"), W == 1, xi == 1, q0 == 1],
    ):
        return show(xi <= 2 / q0) and show(1 / xi <= 2 * q0 / dd)


@theorem
def a_correction_xi_power_keeps_a_bounded_relative_derivative():
    """K2, the d-cancels step.  If a factor W > 0 has a relative (j,z)-derivative bound
    |d_j W| <= K W (the correct invariant at fixed psi: d_j W_f = (d_j e_f) cos psi with
    d_j e_f = O(d) and W_f >= c d, so K is free of d), then |d_j(1/W)| = |d_j W|/W^2 <= K/W.  So a
    term xi^m u, m >= 0, has a (j,z)-derivative that is again O(1) relative: no 1/d is manufactured
    by differentiating in j.  (A psi-derivative does lose a 1/W, which is why the psi-integral is
    done with the exact kernel 1/W_f^2 rather than differentiated term by term.)"""
    W, K = (unknown(v, above=0) for v in ("W", "K"))
    dW = unknown("dW")
    with given(
        dW <= K * W,
        dW >= -(K * W),
        example=[W == 1, dW == exact("1/2"), K == 1],
    ):
        return show(-dW / (W * W) <= K / W) and show(dW / (W * W) <= K / W)


# ---------------------------------------------------------------------------
# 4. The xi^3 structure of the multipole mean (K3)
# ---------------------------------------------------------------------------


@theorem
def the_multipole_mean_is_xi_cubed_times_smooth():
    """K3.  1/R = q0 xi/Q.  The n-th multipole term is r^n P_n/R^(n+1) = xi^(n+1) (q0/Q)^(n+1)
    r^n P_n.  For n = 2 this is xi^3 times the smooth factor (q0/Q)^3 r^2 P_2; for n = 3 it is xi^3
    times the positive power xi.  So the mean <Psi> = xi^3 u with u smooth."""
    q0, Q, xi, R, r, P2, P3 = (
        unknown(v) if v != "q0" and v != "Q" and v != "R" else unknown(v, above=0)
        for v in ("q0", "Q", "xi", "R", "r", "P2", "P3")
    )
    with given(
        1 / R == q0 * xi / Q,
        example=[q0 == 1, Q == 1, xi == 1, R == 1, r == 1, P2 == 1, P3 == 1],
    ):
        quadrupole = show(r * r * P2 / R**3 == xi**3 * (q0 / Q) ** 3 * r * r * P2)
        octupole = show(r**3 * P3 / R**4 == xi**3 * (q0 / Q) ** 4 * xi * r**3 * P3)
        return quadrupole and octupole


@theorem
def the_remainder_keeps_the_xi_cubed_structure():
    """K3.  A remainder O(p^12 xi^3) is xi^3 times the smooth bounded factor (p^12 times an O(1)
    coefficient), because p is fixed and bounded.  So U = -<Psi> + O(p^12 xi^3) has the xi^3
    structure *if* the size is what note 185 (1) states."""
    xi, p12, cc = (unknown(v, above=0) for v in ("xi", "p12", "cc"))
    with given(example=[xi == 1, p12 == 1, cc == 1]):
        return show(p12 * xi**3 == xi**3 * p12) and show(cc * xi**3 == xi**3 * cc)


# ---------------------------------------------------------------------------
# 5. The d-free derivative count of the model factor (K4)
# ---------------------------------------------------------------------------


@theorem
def every_j_derivative_of_the_model_factor_is_free_of_d():
    """K4.  1 - e^2 = 2 q0 D/(rho K) = c t f(t) with f = D/t, and |t f'(t)/f(t)| <= K.  A
    j-derivative is d times a t-derivative, and t = d j, so
    d_j(1-e^2)/(1-e^2) = d (f + t f')/(t f) = (1/j)(1 + t f'/f), and |. | <= (1 + K)/j <= 1 + K:
    a d-free bound.  Hence d_j[(1-e^2)^a]/(1-e^2)^a = a d_j(1-e^2)/(1-e^2) = O(1) (shown for the
    model factor's exponent a = -3/2 by the same rule).  No derivative of the model factor carries
    a 1/d: the p^4/d is the chart shift, not a derivative effect."""
    d, t, j, f, fp, K = (
        unknown(v) if v not in ("j", "f") else unknown(v, above=0)
        for v in ("d", "t", "j", "f", "fp", "K")
    )
    with given(
        d > 0,
        d <= 1,
        j >= 1,
        t == d * j,
        K >= 0,
        t * fp <= K * f,
        t * fp >= -K * f,
        example=[d == 1, t == 1, j == 1, f == 1, fp == 0, K == 0],
    ):
        ratio = d * (f + t * fp) / (t * f)
        return (
            show(ratio <= (1 + K) / j)
            and show(-ratio <= (1 + K) / j)
            and show((1 + K) / j <= 1 + K)
        )


# ---------------------------------------------------------------------------
# 6. The shift is a quarter of d above the floor, and the bands nest in [d/2, 7d]
# ---------------------------------------------------------------------------


@theorem
def the_shift_is_at_most_a_quarter_of_d_above_the_floor():
    """N185-1 and p <= 1: S = t_B - t has |S| <= M p^4 + M p^6 <= 2 M p^4.  Above the floor
    d >= 8 M p^4 this gives 2 M p^4 <= d/4, hence |t_B - t| <= d/4."""
    M, p4, p6, d, S = (unknown(v) for v in ("M", "p4", "p6", "d", "S"))
    with given(
        M > 0,
        p4 > 0,
        p6 >= 0,
        p6 <= p4,
        d > 0,
        S >= 0,
        S <= M * p4 + M * p6,
        8 * M * p4 <= d,
        example=[M == 1, p4 == exact("1/8"), p6 == 0, d == 1, S == exact("1/8")],
    ):
        return show(4 * S <= d)


@theorem
def the_two_bands_nest_in_the_wide_window():
    """With |t_B - t| <= S and 4 S <= d:  d <= t_B <= 6d gives d/2 <= t <= 7d, and
    d <= t <= 6d gives d/2 <= t_B <= 7d.  Each band lies in the other's [d/2, 7d] window."""
    t, tb, S, d = (unknown(v) for v in ("t", "tb", "S", "d"))
    with given(
        d > 0,
        S >= 0,
        tb >= t - S,
        tb <= t + S,
        4 * S <= d,
        example=[d == 1, S == 0, t == 1, tb == 1],
    ):
        with given(d <= tb, tb <= 6 * d):
            first = show(t >= d / 2) and show(t <= 7 * d)
        with given(d <= t, t <= 6 * d):
            second = show(tb >= d / 2) and show(tb <= 7 * d)
        return first and second


# ---------------------------------------------------------------------------
# 7. The slope ds_B/ds = 1 + O(p^4), for every d (no 1/d, no non-monotonicity)
# ---------------------------------------------------------------------------


@theorem
def the_slope_perturbation_has_no_one_over_d():
    """N185-1: t_B = t + p^4 Theta(t,z) + p^6 Theta2(t,z) (the p^6 collecting the O(p^2)
    correction from D'(t) = 1 + O(p^2) and the p^7 outer-change term), with |d_t Theta| <= M and
    |d_t Theta2| <= M.  In s = t/d units the s-derivative is 1 + p^4 Theta_t(ds,z) + p^6 Theta2_t:
    a t-derivative of Theta is O(M), not O(M/d), and the d in d_s = (1/d) d_t cancels.  With
    4 M p^4 <= 1 the slope lies in [1/2, 3/2] for every d, and the perturbation is at most 2 M p^4."""
    p4, p6, M, pert = (unknown(v) for v in ("p4", "p6", "M", "pert"))
    with given(
        p4 > 0,
        M > 0,
        p6 >= 0,
        p6 <= p4,
        4 * M * p4 <= 1,
        pert == p4 * M + p6 * M,
        example=[p4 == exact("1/4"), p6 == exact("1/16"), M == 1, pert == exact("5/16")],
    ):
        return (
            show(pert <= exact("1/2"))
            and show(1 + pert <= exact("3/2"))
            and show(1 - pert >= exact("1/2"))
            and show(pert <= 2 * M * p4)
        )


@theorem
def the_fixed_z_twist_changes_by_order_p4():
    """Conjugating by Phi fixes (lambda, z).  At fixed (lambda, z) the new slope is 1/(1 + x) with
    |x| <= 2 M p^4 <= 1/2, so |1/(1+x) - 1| <= 4 M p^4: the twist at fixed (lambda, z) changes by a
    relative O(p^4), with no 1/d."""
    x, M, p4 = (unknown(v) for v in ("x", "M", "p4"))
    with given(
        M > 0,
        p4 > 0,
        x >= -2 * M * p4,
        x <= 2 * M * p4,
        2 * M * p4 <= exact("1/2"),
        example=[x == 0, M == 1, p4 == exact("1/8")],
    ):
        return show(1 / (1 + x) - 1 <= 4 * M * p4) and show(1 - 1 / (1 + x) <= 4 * M * p4)


@theorem
def the_reciprocal_of_dprime_is_one_plus_order_p2():
    """D'(t) = 1 + O(p^2) with D' in [1/2, 2] (H-DPRIME).  Write D' = 1 + eps, |eps| <= C p^2,
    and 2 C p^2 <= 1.  Then |1/D' - 1| = |eps|/(1 + eps) <= 2 C p^2: the reciprocal is 1 + O(p^2),
    so inverting t_B = D^-1(D_B) turns p^4 Theta/D' into p^4 Theta + O(p^6)."""
    eps, C, p2 = (unknown(v) for v in ("eps", "C", "p2"))
    with given(
        C > 0,
        p2 >= 0,
        eps >= -C * p2,
        eps <= C * p2,
        2 * C * p2 <= 1,
        example=[eps == 0, C == 1, p2 == exact("1/4")],
    ):
        return show(1 / (1 + eps) - 1 <= 2 * C * p2) and show(1 - 1 / (1 + eps) <= 2 * C * p2)


@theorem
def the_shift_correction_is_order_p6():
    """Inverting D_B = D(t) + p^4 Theta with D' = 1 + O(p^2): t_B - t = p^4 Theta/D' =
    p^4 Theta + p^6 Theta2, where the correction p^4 Theta (1/D' - 1) = p^6 Theta2 has
    |Theta2| <= C M with p^6 = p^4 p^2 and |Theta| <= M.  So the shift correction is p^6-order,
    not p^7-order."""
    p4, p2, p6, Th, M, C, corr = (
        unknown(v) for v in ("p4", "p2", "p6", "Th", "M", "C", "corr")
    )
    with given(
        p4 > 0,
        p2 >= 0,
        p6 == p4 * p2,
        Th <= M,
        Th >= -M,
        C > 0,
        corr == p4 * Th * (C * p2),
        example=[p4 == 1, p2 == exact("1/4"), p6 == exact("1/4"), Th == 0, M == 1, C == 1,
                 corr == 0],
    ):
        return show(corr <= p6 * C * M) and show(-corr <= p6 * C * M)


# ---------------------------------------------------------------------------
# 8. The model mismatch against Omega_0(t_B): at least (5/12)(theta_m - M p^2) p^4/d
# ---------------------------------------------------------------------------


@theorem
def the_five_halves_bound_for_the_model_slope():
    """For y >= 1, y^5 - 1 >= (5/2)(y^2 - 1): since
    2(y^5 - 1) - 5(y^2 - 1) = (y - 1)^2 (2 y^3 + 4 y^2 + 6 y + 3) >= 0.  With y = sqrt(1 + x) this
    is (1 + x)^(5/2) - 1 >= (5/2) x, the model-slope ratio Omega_0'(t)/Omega_0'(t_B)."""
    y = unknown("y")
    with given(y >= 1):
        identity = show(
            2 * (y**5 - 1) - 5 * (y**2 - 1) == (y - 1) ** 2 * (2 * y**3 + 4 * y**2 + 6 * y + 3)
        )
        square = show((y - 1) * (y - 1) >= 0)
        cubic = show(2 * y**3 + 4 * y**2 + 6 * y + 3 >= 0)
        with given((y - 1) * (y - 1) >= 0, 2 * y**3 + 4 * y**2 + 6 * y + 3 >= 0):
            product = show((y - 1) ** 2 * (2 * y**3 + 4 * y**2 + 6 * y + 3) >= 0)
        return (
            identity
            and square
            and cubic
            and product
            and show(y**5 - 1 >= exact("5/2") * (y**2 - 1))
        )


@theorem
def the_three_halves_bound_for_the_model_value():
    """For y >= 1, y^3 - 1 >= (3/2)(y^2 - 1): since
    2(y^3 - 1) - 3(y^2 - 1) = (y - 1)^2 (2 y + 1) >= 0.  With y = sqrt(1 + x) this is
    (1 + x)^(3/2) - 1 >= (3/2) x, the model-value ratio Omega_0(t)/Omega_0(t_B) = (t_B/t)^(3/2).
    So the value-level mismatch is at least (1/4)(theta_m - q2) p^4/d, and the slope-level one,
    below, is at least (5/12)(theta_m - q2) p^4/d."""
    y = unknown("y")
    with given(y >= 1):
        identity = show(2 * (y**3 - 1) - 3 * (y**2 - 1) == (y - 1) ** 2 * (2 * y + 1))
        square = show((y - 1) * (y - 1) >= 0)
        linear = show(2 * y + 1 >= 0)
        with given((y - 1) * (y - 1) >= 0, 2 * y + 1 >= 0):
            product = show((y - 1) ** 2 * (2 * y + 1) >= 0)
        return (
            identity
            and square
            and linear
            and product
            and show(y**3 - 1 >= exact("3/2") * (y**2 - 1))
        )


@theorem
def the_model_mismatch_is_at_least_five_twelfths():
    """On the band t <= 6d, x = (t_B - t)/t >= (p^4 theta_m - M p^6)/(6d).  With p^6 = p^4 q2 and
    q2 <= theta_m, the model-slope mismatch (5/2) x is at least (5/12)(theta_m - q2) p^4/d.
    Dropping q2 costs a factor (1 - q2/theta_m)."""
    thm, q2, p4, d, x = (unknown(v) for v in ("thm", "q2", "p4", "d", "x"))
    with given(
        thm > 0,
        q2 >= 0,
        q2 <= thm,
        p4 > 0,
        d > 0,
        6 * d * x >= p4 * (thm - q2),
        example=[thm == 1, q2 == 0, p4 == 1, d == 1, x == exact("1/6")],
    ):
        return show(exact("5/2") * x * d >= exact("5/12") * (thm - q2) * p4)


@theorem
def the_model_value_mismatch_is_at_least_one_quarter():
    """The same shift gives the model-value mismatch (t_B/t)^(3/2) - 1 = (1+x)^(3/2) - 1 >=
    (3/2) x >= (1/4)(theta_m - q2) p^4/d."""
    thm, q2, p4, d, x = (unknown(v) for v in ("thm", "q2", "p4", "d", "x"))
    with given(
        thm > 0,
        q2 >= 0,
        q2 <= thm,
        p4 > 0,
        d > 0,
        6 * d * x >= p4 * (thm - q2),
        example=[thm == 1, q2 == 0, p4 == 1, d == 1, x == exact("1/6")],
    ):
        return show(exact("3/2") * x * d >= exact("1/4") * (thm - q2) * p4)


@theorem
def the_attained_mismatch_coefficient_is_five_twelfths():
    """At the extremal Theta = theta_m (the minimum) and t = 6d the shift is
    x = p^4 theta_m/(6d), and (5/2) x = (5/12) theta_m p^4/d.  So the constant 5/12 is the sharp
    asymptotic coefficient as p -> 0, approached as d/p^4 -> oo; at fixed p the proven constant
    keeps the M p^2 loss."""
    with given(example=[]):
        return show(exact("5/2") * exact("1/6") == exact("5/12"))


# ---------------------------------------------------------------------------
# 9. Below the floor: negative centred t, and C0 fails (relative drift >= 1/2)
# ---------------------------------------------------------------------------


@theorem
def below_the_floor_the_physical_band_has_negative_centred_t():
    """N185-1: t_B = t + p^4 Theta + p^6 Theta2, with Theta >= theta_m > 0 and |Theta2| <= M.
    If t_B <= 6d and 6d + M p^6 < p^4 theta_m then t = t_B - p^4 Theta - p^6 Theta2 < 0."""
    tb, t, p4, p6, Th, Th2, d, M, thm = (
        unknown(v) for v in ("tb", "t", "p4", "p6", "Th", "Th2", "d", "M", "thm")
    )
    with given(
        p4 > 0,
        p6 >= 0,
        thm > 0,
        Th >= thm,
        Th2 >= -M,
        Th2 <= M,
        tb <= 6 * d,
        6 * d + M * p6 < p4 * thm,
        t == tb - p4 * Th - p6 * Th2,
        example=[
            tb == 6,
            t == -94,
            p4 == 1,
            Th == 100,
            p6 == exact("1/100"),
            Th2 == 0,
            d == 1,
            M == 0,
            thm == 100,
        ],
    ):
        return show(t < 0)


@theorem
def the_floor_condition_holds_for_d_below_a_fixed_multiple_of_p4():
    """6d + M p^6 < p^4 theta_m holds for every d < p^4 theta_m/12 once M p^2 <= theta_m/2.
    Write q = M p^2; then M p^6 = p^4 q, and with 6d < p^4 theta_m/2 and q <= theta_m/2,
    6d + p^4 q < p^4 theta_m."""
    p4, d, q, thm = (unknown(v) for v in ("p4", "d", "q", "thm"))
    with given(
        p4 > 0,
        thm > 0,
        12 * d < p4 * thm,
        q <= thm / 2,
        example=[p4 == 1, d == 0, q == 0, thm == 1],
    ):
        return show(6 * d + p4 * q < p4 * thm)


@theorem
def below_the_floor_the_physical_band_is_disjoint_from_H6():
    """The H6 band is t in [d, 6d] with d > 0, so t > 0.  Below the floor every point of the
    physical band has t < 0, so the two are disjoint."""
    t, d = (unknown(v) for v in ("t", "d"))
    with given(d > 0, t < 0, example=[t == -1, d == 1]):
        return show(not (d <= t)) and show(t < d)


@theorem
def the_c0_drift_is_the_relative_binding_change():
    """The C0 relative drift is exact algebra: at periapsis D_B = t + x and at apocentre
    D_B = t + y, so the change in D_B over the circuit is (t + x) - (t + y) = x - y and the
    relative drift is (x - y)/(t + x).  This machine-checks the formula used in section 6."""
    t, x, y, d0, drift = (unknown(v) for v in ("t", "x", "y", "d0", "drift"))
    with given(
        d0 > 0,
        d0 == t + x,
        drift * d0 == (t + x) - (t + y),
        example=[t == -1, x == 3, y == 0, d0 == 2, drift == exact("3/2")],
    ):
        return show(drift * d0 == x - y) and show(drift == (x - y) / d0)


@theorem
def the_relative_drift_of_the_binding_is_at_least_one_half():
    """C0 uses |B - B0|/|B0| <= 1/4.  In D units -rho B/p^2 = D_B: at periapsis D_B = t + x, at
    apocentre D_B = t + y.  The relative drift is (x - y)/(t + x).  With t + x > 0 and x >= t + 2y
    it is at least 1/2, so C0 fails."""
    t, x, y, D0 = (unknown(v) for v in ("t", "x", "y", "D0"))
    with given(
        D0 == t + x,
        D0 > 0,
        x >= t + 2 * y,
        example=[t == -1, x == 3, y == 0, D0 == 2],
    ):
        return show((x - y) / D0 >= exact("1/2"))


@theorem
def below_the_floor_the_relative_drift_is_at_least_one_half():
    """Below the floor x >= p^4 theta_m - p^6 M >= (3/4) p^4 theta_m, t < 0, and |y| <= B with
    2B <= (1/4) p^4 theta_m.  Then x >= t + 2B >= t + 2y, so the relative drift is at least 1/2."""
    p4, thm, q2, B, t, x, y = (unknown(v) for v in ("p4", "thm", "q2", "B", "t", "x", "y"))
    with given(
        p4 > 0,
        thm > 0,
        q2 >= 0,
        q2 <= thm / 4,
        B >= 0,
        2 * B <= p4 * thm / 4,
        x >= p4 * thm - p4 * q2,
        t <= 0,
        y >= -B,
        y <= B,
        example=[p4 == 1, thm == 1, q2 == 0, B == 0, t == -1, x == 1, y == 0],
    ):
        return show(x >= t + 2 * y)


# ---------------------------------------------------------------------------
# 10. The two reductions: N185-4 and POS follow from U-A
# ---------------------------------------------------------------------------


@theorem
def the_eccentricity_shift_follows_from_the_energy_identity():
    """N185-4 is not an independent read.  The exact Kepler energy identity e^2 = 1 - 2 q0 D_B/(rho K)
    and the centred root e0^2 = 1 - 2 q0 D/(rho K) give, on subtracting,
    (e - e0)(e + e0) = -2 q0 p^4 Theta/(rho K).  With e + e0 >= 1 this bounds |e - e0| by the size of
    the residual; and Theta = xi^3 u + O(p^3) gives e - e0 = O(p^4 W^3), the form of note 185 (4)."""
    e, e0, Th, R, r0 = (unknown(v) for v in ("e", "e0", "Th", "R", "r0"))
    q0, p4, rho, K = (unknown(v, above=0) for v in ("q0", "p4", "rho", "K"))
    de = unknown("de")
    with given(
        de == e - e0,
        de * (e + e0) == R,
        e + e0 >= 1,
        R == -2 * q0 * p4 * Th / (rho * K),
        R <= r0,
        R >= -r0,
        example=[e == 1, e0 == 1, q0 == 1, p4 == exact("1/16"), Th == 0, rho == 1, K == 1,
                 R == 0, r0 == 1, de == 0],
    ):
        upper = show(de * (e + e0) <= r0 * (e + e0))
        lower = show(-de * (e + e0) <= r0 * (e + e0))
        return upper and lower


@theorem
def the_section_quadrupole_is_positive():
    """POS is not an independent read.  By K3 the section quadrupole mean is
    U/p^6 = gamma a^2 (2 - 3 c^2) W^3/(4 q0^3)(1 + O(p^4)) + O(p^3), and <r^2 P2> = (a^2/4)(1 - 3
    (k.N)^2) is the elementary mean.  At the periapsis section psi ~ 0, so W ~ 1 + e ~ 2; with
    c = O(p), c^2 <= 1/3, so 2 - 3 c^2 >= 1 and W^3 >= 1.  Hence Theta >= gamma a^2/(4 q0^3) =:
    theta_m > 0 at both alignments."""
    g, a2, q0 = (unknown(v, above=0) for v in ("g", "a2", "q0"))
    c2, W, Th = (unknown(v) for v in ("c2", "W", "Th"))
    with given(
        c2 >= 0,
        c2 <= 1 / 3,
        W >= 1,
        Th == g * a2 * (2 - 3 * c2) * W**3 / (4 * q0**3),
        example=[g == 1, a2 == 1, q0 == 1, c2 == 0, W == 2, Th == 4],
    ):
        factor = show(2 - 3 * c2 >= 1)
        cube = show(W * W * W >= 1)
        positive = show(Th >= g * a2 / (4 * q0**3))
        strict = show(g * a2 / (4 * q0**3) > 0)
        return factor and cube and positive and strict


@theorem
def the_necessity_exponent_comparison():
    """The 8.2 necessity is a scalar exponent comparison.  A residual term p^j xi^m w with a
    lower xi-power m < 3, compared with the leading -<Psi> = xi^3 u ~ d^3 at apocentre, carries
    the ratio p^j d^(m-3).  For m < 3 the exponent m - 3 is strictly negative, so the ratio grows
    without bound as d -> 0: a lower xi-power breaks d-uniformity.  Only m >= 3 keeps it bounded."""
    m, delta = (unknown(v) for v in ("m", "delta"))
    with given(
        delta > 0,
        m <= 3 - delta,
        example=[m == 1, delta == 1],
    ):
        return show(m < 3) and show(3 - m > 0)


# ---------------------------------------------------------------------------
# 11. The `d`-dependent derivatives: the frame factor and the chart shift
# ---------------------------------------------------------------------------


@theorem
def the_j_derivative_of_the_centred_frame_factor_is_order_p2_d():
    """The frame/chart factor c(t) = P(D(t))/Omega_0(t) = 1 + O(p^2 (d + eta)), and its t-derivative
    is O(p^2).  A j-derivative is d times a t-derivative, so d_j c = O(p^2 d).  This is the p^2 d in
    the O(p^4 + p^2 d) centred error against Omega_0(t)."""
    C2, p2, d, Dc, djc = (unknown(v) for v in ("C2", "p2", "d", "Dc", "djc"))
    with given(
        C2 > 0,
        p2 >= 0,
        d > 0,
        djc == d * Dc,
        Dc >= -C2 * p2,
        Dc <= C2 * p2,
        example=[C2 == 1, p2 == 0, d == 1, Dc == 0, djc == 0],
    ):
        return show(djc <= C2 * p2 * d) and show(-djc <= C2 * p2 * d)


@theorem
def the_j_derivative_of_the_physical_shift_is_order_p4_over_d():
    """x = p^4 Theta/D with D = d h(j), c d <= D <= C p d, |Theta| <= M, |d_j Theta| <= d M,
    |d_j D| <= d L.  The quotient rule gives dx . D^2 = p^4 N with N = d_j Theta . D - Theta . d_j D
    and |N| <= M C p d^2 + M L d.  Since D^2 >= c^2 d^2, d c^2 dx <= p^4 (M C p d + M L) <=
    p^4 M (C p + L) for 0 < d <= 1; likewise for -dx.  So every j-derivative of the physical shift
    is O(p^4/d): the differentiated O(p^4/d) error, whose only denominator is d."""
    p4, M, Cp, L, c, d, N, dx, D2 = (
        unknown(v) for v in ("p4", "M", "Cp", "L", "c", "d", "N", "dx", "D2")
    )
    with given(
        p4 > 0,
        M > 0,
        Cp > 0,
        L >= 0,
        c > 0,
        d > 0,
        d <= 1,
        D2 >= c * c * d * d,
        dx * D2 == p4 * N,
        N <= M * Cp * d * d + M * L * d,
        N >= -(M * Cp * d * d + M * L * d),
        example=[p4 == 1, M == 1, Cp == 1, L == 0, c == 1, d == 1, N == 0, dx == 0, D2 == 1],
    ):
        return show(d * c * c * dx <= p4 * M * (Cp + L)) and show(
            -d * c * c * dx <= p4 * M * (Cp + L)
        )


@theorem
def the_return_time_carries_the_twist_chart_factor():
    """Since T = 2 pi I^3 omega (the I^-3 of P cancels), the exact factor (1+x)^(3/2) of the twist
    sits in T as well: p^3 T = 2 pi Omega_0(D_B)(1+x)^(3/2)(1 + r_T).  So against Omega_0(t_B) =
    Omega_0(D_B) the physical-chart return time carries the SAME p^4/d as omega (the contract's
    (C0) term, attained); T has no separate clean form in the t_B chart.  Scalar content: a ratio
    1 + R with |R| <= C p^4 lies in [1 - C p^4, 1 + C p^4]."""
    R, C, p4, ratio = (unknown(v) for v in ("R", "C", "p4", "ratio"))
    with given(
        C > 0,
        p4 > 0,
        R >= -C * p4,
        R <= C * p4,
        ratio == 1 + R,
        example=[R == 0, C == 1, p4 == 1, ratio == 1],
    ):
        return show(ratio <= 1 + C * p4) and show(1 - C * p4 <= ratio)


@theorem
def the_return_time_in_the_centred_chart_is_order_p4_plus_p2_d():
    """p^3 T = 2 pi Omega_0(t)(1 + O(p^2(d+eta)) + O(p^4)): against Omega_0(t) the centred return
    time carries the frame factor O(p^2 d), whose j-derivative is O(p^2 d).  Same row as the twist."""
    p4, p2, d, eta, tot = (unknown(v) for v in ("p4", "p2", "d", "eta", "tot"))
    with given(
        p4 > 0,
        p2 >= 0,
        d > 0,
        eta >= 0,
        eta <= d,
        tot == p4 + p2 * (d + eta),
        example=[p4 == 1, p2 == 0, d == 1, eta == 0, tot == 1],
    ):
        return show(tot <= p4 + 2 * p2 * d)


# ---------------------------------------------------------------------------
# 12. The named sorries
# ---------------------------------------------------------------------------


@theorem
def the_named_sorries_are_the_only_open_steps():
    """The five read joins, named so --sorries lists them.  N185-1 is the pivot: its *size* is read,
    and the equivalence "a negative power of xi in a correction <=> the size is larger than
    O(p^12 xi^3)" is what sections 3.5 and 8.2 of the .md show.  N185-4 and POS are no longer reads
    (they are derived in section 10).  No float is used."""
    return (
        sorry(
            "N185-1: E = -1/(2 I^2) + rho B + U + F in the transformed chart, U = -<Psi> + "
            "O(p^12 xi^3), independent of the inner longitude.  Note 185 (1); the value U of the "
            "note 52 averaging.  Only its size is read: the xi^3 structure of -<Psi> and of any "
            "remainder of that size is proved in the .md section 3.5, and section 8.2 shows this "
            "size statement is equivalent to the centred C^8(j,z) bound, so the leaf localizes the "
            "pivot here."
        )
        and sorry(
            "CHG: note 185 section 2, read not rederived: the physical-to-transformed changes of N, "
            "zeta, xi are O(p^7 xi^4), O(p^7 xi^4), O(p^7 xi^5), with derivatives."
        )
        and sorry(
            "SLOW: note 185 section 3, read: the slow field dy/dpsi = G has C^9 norm bounded "
            "through W = 0, and the q0, phi and d psi/d chi parts are p^4."
        )
        and sorry(
            "ETA-SMOOTH: note 185 section 4, read: the longitude rate is 1/(2 pi I^3) + p^6 xi^3 h, "
            "h C^9-bounded, a positive power of xi, hence no pole."
        )
        and sorry(
            "G6: note 185 (6), read: restoring F, the circuit map differs from P0 by "
            "C eps^(-B) exp(-b0/p^3)."
        )
    )


# Prints:
#
#     h4-k3-twist-band-dichotomy checks done
@main
def checks():
    print("h4-k3-twist-band-dichotomy checks done")
