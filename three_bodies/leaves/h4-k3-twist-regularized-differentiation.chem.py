"""Scalar checks for lemma h4-k3-twist-regularized-differentiation.

See h4-k3-twist-regularized-differentiation.md.  This is the C^8 differentiated twist /
return-time error, decided in the eccentric-anomaly (Kepler-regularized) variable, and
re-expressed against the two centred prefactors Omega_0(D) and Omega_0(t).

Joins by reading, listed in the .md, NOT checked here (each a named sorry below):
* EPS_C8  : note 185 section 4 (read at source this pass): the correction eps to the
            return-time integrand is C8 in (j,z) at fixed psi (hence at fixed E), with
            || d^a eps || <= C p^4 through order 8, uniform in psi and d.  Section 3 of
            the .md DERIVES this from the four factors F1..F4, which rest on U_KAPPA, N185-4
            and the psi-rate (SLOW).  The 2 pi-periodicity in the note is not needed here.
* U_KAPPA : note 185 section 4 and section 3: u = 1 - e_f^2 = kappa(j,z) d with kappa smooth,
            bounded above and below, free of d; e_f >= 1/2; W_f >= c d on the circuit and
            W_f >= 1 at the two ends.
* PSI_DEF : note 185 section 4 and r3-k3-twist-N185-3 (e): the psi-defect of one section
            circuit is C8 in (j,z) with norm <= C p^4.
* FRAME   : r3-k3-twist-frame-term: the section-frame term is slope(nu_sec) times the
            apsidal defect, slope = u2^(3/2)/W^2.
* LEIBNIZ : differentiation under the integral sign with variable limits, Faa di Bruno,
            dominated convergence.  Hand-proved in section 9 of the .md; chemlean has no
            derivatives or integrals, so it stays a named step.

This file proves no dynamics.  Floats are not used.
"""

from chemlean import *


# ---------------------------------------------------------------- 1. the Kepler change of variable is exact


@theorem
def the_kepler_weight_is_exact_over_one_minus_e_squared():
    """cos psi = (cos E - e)/(1 - e cos E) is equivalent to W (1 - e cos E) = 1 - e^2 = u, with
    W = 1 + e cos psi.  So 1/W = (1 - e cos E)/u: a trigonometric polynomial over u, with no pole
    at the apocentre (E = pi, cos E = -1, where W = 1 - e = u/(1 + e) > 0)."""
    e, cE, W, u = (unknown(v) for v in ("e", "cE", "W", "u"))
    with given(u == 1 - e * e, W * (1 - e * cE) == u, W > 0, example=[e == 0, cE == 0, W == 1, u == 1]):
        return show(W * (1 - e * cE) == 1 - e * e) and show(1 - e * cE == u / W)


@theorem
def the_measure_is_the_eccentric_anomaly_jacobian():
    """W = u/(1 - e cos E) and dpsi/dE = W/s, s = sqrt u.  Then the frozen return integrand is
    (1/W^2) dpsi = 1/(W s) dE = (1 - e cos E)/s^3 dE, with s^3 = u^(3/2): the only degenerate
    factor is s = u^(1/2), and the (1 - e cos E) is entire."""
    e, cE, W, u, s = (unknown(v) for v in ("e", "cE", "W", "u", "s"))
    with given(
        s * s == u,
        W * (1 - e * cE) == u,
        s > 0,
        W > 0,
        example=[e == 0, cE == 0, W == 1, u == 1, s == 1],
    ):
        return show(1 / (W * s) == (1 - e * cE) / s**3) and show(s**3 * s**3 == u**3)


@theorem
def the_circle_mean_of_cos_in_the_eccentric_anomaly_is_zero():
    """The mean of cos E over one period is 0, so the mean of (1 - e cos E) is 1 and the full-period
    integral of the main term is 2 pi u^(-3/2).  Scalar form: 1 - e m = 1 when m = 0."""
    e, m = (unknown(v) for v in ("e", "m"))
    with given(m == 0, example=[e == 0, m == 0]):
        return show(1 - e * m == 1)


@theorem
def the_frozen_mean_of_one_over_W_squared_is_u_to_the_minus_three_halves():
    """mean(1/W^2) = mean(1/W)/(1 - e^2) (the identity (y/W)' = (x + e)/W^2, h63 section 2),
    mean(1/W) = u^(-1/2).  With S = mean(1/W^2) and mW = mean(1/W): S u = mW and mW^2 u = 1, so
    S^2 u^3 = 1.  This is the exact power -3/2 that the regularization exposes."""
    S, mW, u = unknown("S"), unknown("mW"), unknown("u")
    with given(S * u == mW, mW * mW * u == 1, u > 0, example=[S == 1, mW == 1, u == 1]):
        return show(S * S * u**3 == 1)


@theorem
def the_main_term_is_the_centred_kepler_period():
    """(q^(3/2)/sqrt K) 2 pi u^(-3/2) = 2 pi K (rho/(2 D))^(3/2), with u rho K = 2 q D and
    S = u^(-3/2) (S^2 u^3 = 1).  Squared, without 2 pi: (q^3/K) S^2 = K^2 (rho/(2 D))^3.  No q,
    no I: the outer Kepler period at the centred D."""
    q, K, rho, D, u, S = (unknown(v) for v in ("q", "K", "rho", "D", "u", "S"))
    with given(
        u * rho * K == 2 * q * D,
        S * S * u**3 == 1,
        q > 0,
        K > 0,
        rho > 0,
        D > 0,
        u > 0,
        S > 0,
        example=[q == 1, K == 1, rho == 1, D == exact("1/2"), u == 1, S == 1],
    ):
        return show((q**3 / K) * S**2 == K**2 * (rho / (2 * D)) ** 3)


# ---------------------------------------------------------------- 2. the no-1/d counting (Lemma A)


@theorem
def the_explicit_d_power_of_u_is_three_halves():
    """u = kappa d (U_KAPPA).  Then u^(-3/2) = kappa^(-3/2) d^(-3/2): the only (j, z)-dependence of
    the frozen integrand's size is through the d-free kappa.  Scalar form (S = u^(-3/2)):
    S^2 kappa^3 d^3 = 1."""
    u, kappa, d, S = (unknown(v) for v in ("u", "kappa", "d", "S"))
    with given(u == kappa * d, S * S * u**3 == 1, example=[u == 1, kappa == 1, d == 1, S == 1]):
        return show(S * S * kappa**3 * d**3 == 1)


@theorem
def every_derivative_of_u_is_order_d():
    """du = d dkappa with |dkappa| <= A, because u = kappa d exactly (U_KAPPA).  So a first
    (j, z)-derivative of u is O(d), not O(1): d / u = O(1) and d u / u = O(1)."""
    du, dk, d, A = (unknown(v) for v in ("du", "dk", "d", "A"))
    with given(du == d * dk, dk <= A, dk >= -A, d > 0, A > 0, example=[du == 0, dk == 0, d == 1, A == 1]):
        return show(du <= A * d) and show(du >= -A * d)


@theorem
def a_derivative_factor_of_d_over_u_is_bounded():
    """The Faa di Bruno bookkeeping: m derivative-factors each of size <= A d sit over u^m = (kappa d)^m,
    so u^(-3-m) (A d)^m = A^m kappa^(-3-m) d^(-3), of the same order d^(-3) as u^(-3/2)^2 = u^(-3).
    Scalar form for m = 1, 2, 4, 8: u^(-3-m) d^m = kappa^(-3-m) d^(-3)."""
    u, kappa, d = unknown("u"), unknown("kappa"), unknown("d")
    with given(u == kappa * d, u > 0, kappa > 0, d > 0, example=[u == 1, kappa == 1, d == 1]):
        return (
            show(u ** -4 * d**1 == kappa**-4 * d**-3)
            and show(u ** -5 * d**2 == kappa**-5 * d**-3)
            and show(u ** -7 * d**4 == kappa**-7 * d**-3)
            and show(u ** -11 * d**8 == kappa**-11 * d**-3)
        )


@theorem
def a_positive_order_derivative_of_e_f_is_order_d():
    """u = kappa d and u = 1 - e^2 give de (2 e) = -du, so de = -du/(2 e).  With |du| <= A d and
    e >= 1/2, |de| <= A d.  This is the step h63 3b used as a read; it is exact algebra here."""
    e, du, de, d, A = (unknown(v) for v in ("e", "du", "de", "d", "A"))
    with given(
        de * (2 * e) == -du,
        du <= A * d,
        du >= -A * d,
        e >= exact("1/2"),
        d > 0,
        A > 0,
        example=[e == 1, du == 0, de == 0, d == 1, A == 1],
    ):
        return show(de <= A * d) and show(de >= -A * d)


@theorem
def the_product_rule_keeps_one_over_W_f_order_one_over_W_f():
    """g = 1/W and g W = 1, so dg W + g dW = 0 and dg = -(dW/W) g.  With |dW| <= A W and g > 0,
    |dg| <= A g: one derivative does not lose a power of W (this is h63 3c, shown here)."""
    g, W, dg, dW, A = (unknown(v) for v in ("g", "W", "dg", "dW", "A"))
    with given(
        g * W == 1,
        dg * W + g * dW == 0,
        dW <= A * W,
        dW >= -A * W,
        g > 0,
        W > 0,
        A > 0,
        example=[g == 1, W == 1, dg == 0, dW == 0, A == 1],
    ):
        return show(dg <= A * g) and show(dg >= -A * g)


@theorem
def the_derivative_of_the_frozen_integrand_is_order_d_to_the_minus_three_halves():
    """Lemma A, order counts, given U_KAPPA (u = kappa d, |dkappa| <= A) and |e_f'| <= B d.
    The integrand (1 - e_f cos E) u^(-3/2) has value and every derivative bounded by C d^(-3/2):
      d[u^(-3/2)] = -(3/2) u^(-5/2) du, so (d[u^(-3/2)])^2 = (9/4) u^(-5) (du)^2 <= (9/4) u^(-5) A^2 d^2
      = (9/4) A^2 kappa^(-5) d^(-3), the same order d^(-3) as u^(-3);
      d[(1 - e_f cos E) u^(-3/2)] picks up -cos E e_f' u^(-3/2), of size B d u^(-3/2) = B kappa^(-3/2) d^(-1/2),
      below the peak."""
    u, kappa, d, A = (unknown(v) for v in ("u", "kappa", "d", "A"))
    with given(u == kappa * d, u > 0, kappa > 0, d > 0, A > 0, example=[u == 1, kappa == 1, d == 1, A == 1]):
        first = show(u ** -5 * d**2 == kappa**-5 * d**-3)
        second = show(u ** -3 * d**2 == kappa**-3 * d**-1)
        return first and second


@theorem
def the_four_factor_correction_is_order_p4():
    """eps = F1 F2 F3 F4 - 1 with each Fi = 1 + Xi, |Xi| <= X.  For X <= 1/8,
    |eps| <= (1 + X)^4 - 1 <= 8 X.  So the correction to the return-time integrand is O(p^4) with
    X = C p^4 (this is the size half of EPS_C8, shown from the four factors)."""
    X, p4, C = (unknown(v) for v in ("X", "p4", "C"))
    with given(
        X == C * p4,
        p4 > 0,
        C > 0,
        C * p4 <= exact("1/8"),
        example=[X == exact("1/8"), p4 == 1, C == exact("1/8")],
    ):
        return show((1 + X) ** 4 - 1 <= 8 * X)


# ---------------------------------------------------------------- 3. RD1: the differentiated error


@theorem
def the_differentiated_relative_error_is_order_p4_with_no_inverse_d():
    """Given the error and its derivatives bound by E p^4 d^(-3/2) and the main term bounded below by
    c d^(-3/2) (c > 0), the relative error r = err/main satisfies |r| <= (E/c) p^4: the p^4 with no
    factor 1/d.  Dm stands for d^(-3/2) > 0."""
    err, main, r, E, c, p4, Dm = (unknown(v) for v in ("err", "main", "r", "E", "c", "p4", "Dm"))
    with given(
        err == r * main,
        err <= E * p4 * Dm,
        err >= -E * p4 * Dm,
        main >= c * Dm,
        c > 0,
        E > 0,
        p4 > 0,
        Dm > 0,
        example=[err == 0, main == 1, r == 0, E == 1, c == 1, p4 == 1, Dm == 1],
    ):
        return show(r <= (E / c) * p4) and show(r >= -(E / c) * p4)


# ---------------------------------------------------------------- 4. the two centred prefactors (new)


@theorem
def the_centred_error_against_omega_zero_of_t_reduces_to_rho_D_and_r():
    """Against Omega_0(t) instead of Omega_0(D(t)): R = Mt (1 + rhoD)(1 + r), where Mt = 2 pi Omega_0(t),
    rhoD = (t/D)^(3/2) - 1 is the exact conversion defect.  Then r0 = R/Mt - 1 = rhoD + r(1 + rhoD):
    the error against Omega_0(t) is rhoD plus the prefactor-normalised error r."""
    R, Mt, rhoD, r, r0 = (unknown(v) for v in ("R", "Mt", "rhoD", "r", "r0"))
    with given(
        Mt > 0,
        R == Mt * (1 + rhoD) * (1 + r),
        R == Mt * (1 + r0),
        example=[R == 1, Mt == 1, rhoD == 0, r == 0, r0 == 0],
    ):
        return show(r0 == rhoD + r * (1 + rhoD))


@theorem
def the_conversion_defect_has_j_derivative_order_p2_d():
    """rhoD = (t/D)^(3/2) - 1 = c^(3/2) - 1 with c = t/D = I_inf^3 (1 + O(p^2 d)).  So its norm and
    every derivative are O(p^2 d): d(rhoD)/dj = (3/2) c^(1/2) dc/dj, and dc/dj = O(p^2 d) with
    c^(1/2) <= 2.  Scalar form: (3/2) s dc <= 3 B p2d with s^2 = c, s <= 2, dc <= B p2d."""
    s, c, dc, B, p2d = (unknown(v) for v in ("s", "c", "dc", "B", "p2d"))
    with given(
        s * s == c,
        s > 0,
        s <= 2,
        dc <= B * p2d,
        dc >= -B * p2d,
        B > 0,
        p2d > 0,
        example=[s == 1, c == 1, dc == 0, B == 1, p2d == 1],
    ):
        return show(exact("3/2") * s * dc <= 3 * B * p2d) and show(exact("3/2") * s * dc >= -3 * B * p2d)


# ---------------------------------------------------------------- 5. the only d^(-1/2): the section frame


@theorem
def the_apocentric_section_slope_is_d_to_the_minus_one_half():
    """The section-frame term is slope(nu_sec) times the apsidal defect, with slope dM/dnu =
    u2^(3/2)/W^2 (FRAME).  At an apocentric section W = 1 - e and u2 = 1 - e^2 = (1 - e)(1 + e), so
    slope = (1 + e)^(3/2)/(1 - e)^(1/2), of size d^(-1/2).  Scalar form: slope^2 = (1 + e)^3/(1 - e),
    and with (1 - e^2) = (1 - e)(1 + e) = u this is (1 + e)^3 (1 + e)/u = (1 + e)^4/u."""
    e, u = (unknown(v) for v in ("e", "u"))
    with given(u == 1 - e * e, u > 0, example=[e == 0, u == 1]):
        return show((1 + e) ** 4 / u == (1 + e) ** 4 / (1 - e * e))


@theorem
def the_frame_term_at_apocentre_is_below_p4_over_d_at_C8():
    """Section-frame term in C8: slope O(d^(-1/2)) times the apsidal defect O(p^4) (PSI_DEF), i.e.
    O(p^4 d^(-1/2)).  With s = sqrt d, p^4/s <= p^4/d iff s <= 1.  So it is below p^4/d."""
    p4, s, d = (unknown(v) for v in ("p4", "s", "d"))
    with given(d == s * s, s <= 1, s > 0, p4 > 0, example=[p4 == 1, s == 1, d == 1]):
        return show(p4 / s <= p4 / d)


@theorem
def the_frame_term_at_apocentre_is_below_p4_over_d_at_C0():
    """Section-frame term at C0: the apsidal defect is O(p^5) (the lock, FRAME), so the term is
    O(p^5 d^(-1/2)).  With s = sqrt d and p <= 1, p^5/s <= p^4/d iff p s <= 1.  Below p^4/d."""
    p, p4, s, d = (unknown(v) for v in ("p", "p4", "s", "d"))
    with given(d == s * s, s <= 1, s > 0, p <= 1, p > 0, p4 == p**4, example=[p == 1, p4 == 1, s == 1, d == 1]):
        return show(p**5 / s <= p4 / d)


@theorem
def the_periapsal_section_frame_term_is_even_smaller():
    """At a periapsis section W = 1 + e cos psi >= 1, so slope = u2^(3/2)/W^2 <= u2^(3/2) = O(d^(3/2)),
    and the frame term is O(p^4 d^(3/2)): far below p^4/d.  Scalar form d^(3/2) <= d^(-1/2) for d <= 1.
    With s = sqrt d, s^3 <= 1/s iff s <= 1."""
    s, p4 = unknown("s"), unknown("p4")
    with given(s <= 1, s > 0, p4 > 0, example=[s == 1, p4 == 1]):
        return show(s**3 <= 1 / s)


# ---------------------------------------------------------------- 6. named inputs (joins by reading)


@theorem
def input_eps_c8_the_correction_is_order_p4_in_c8():
    """EPS_C8: the correction eps to the return-time integrand is C8 in (j, z) at fixed psi
    (hence at fixed E), with || d^a eps || <= C p^4 through order 8, uniform in psi and d
    (note 185 section 4, read at source; derived in .md section 3 from F1..F4).  The 2 pi-
    periodicity in the note's statement is used by its psi argument; the E-variable bulk step of
    .md section 4(a) does not need it (only g's periodicity)."""
    return sorry("EPS_C8: note 185 section 4, read; F1..F4 reduction in .md section 3")


@theorem
def input_u_kappa_the_eccentricity_weight_is_kappa_times_d():
    """U_KAPPA: u = 1 - e_f^2 = kappa(j, z) d, kappa smooth and bounded above and below, free of d;
    e_f >= 1/2; W_f >= c d on the circuit and W_f >= 1 at the two ends (note 185 (3), (4))."""
    return sorry("U_KAPPA: note 185 (3),(4) and section 4, read; not reproved")


@theorem
def input_psi_defect_is_order_p4_in_c8():
    """PSI_DEF: delta = psi_end - psi_0 - 2 pi is C8 in (j, z) with norm <= C p^4
    (note 185 section 4; r3-k3-twist-N185-3 (e))."""
    return sorry("PSI_DEF: note 185 section 4 / N185-3 (e), read; not reproved")


@theorem
def input_frame_the_section_frame_slope():
    """FRAME: the section-frame term is slope(nu_sec) times the apsidal defect, slope = u2^(3/2)/W^2
    (r3-k3-twist-frame-term, read); the apsidal defect is O(p^5) at C0 (the lock) and O(p^4) in C8."""
    return sorry("FRAME: r3-k3-twist-frame-term, read; the section decomposition, not reproved")


@theorem
def input_leibniz_differentiation_under_the_integral():
    """LEIBNIZ: differentiation under the integral sign with variable limits, Faa di Bruno, and
    dominated convergence, for a C8 integrand on a C8 family of compact intervals.  Hand-proved in
    .md section 9; chemlean has no derivatives or integrals, so it stays a named step."""
    return sorry("LEIBNIZ: hand-proved in .md section 9; chemlean cannot check analysis")
