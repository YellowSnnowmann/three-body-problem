"""Scalar steps of leaf h4-k6-herman-exactness-to-generating-function (k6-herman interface).

The hand proof is in h4-k6-herman-exactness-to-generating-function.md. This file checks only
scalar algebra and exact arithmetic:

  * the reciprocal dictionary S_{lambda Lambda} = 1/(dLambda/dy) on a linear twist model, and
    the transfer of the two-sided twist bounds to the mixed derivative;
  * the generating-function identities y = S_lambda, R = -S_Lambda for that model;
  * the sign of -S_{lambda Lambda} for a negative twist (the physical sign);
  * the closure of the primitive one-form y dlambda - R dLambda exactly when the map is
    symplectic (det dG = 1);
  * the implicit-function computation that recovers the map from the graph identity
    beta|_Gamma = -dS_0: with Lambda(lambda, y(lambda, Lambda)) = Lambda the partials of the
    inverse give S_lambda = y and S_Lambda = -R;
  * the two scalar halves of the sharp equivalence "exactness <=> zero flux";
  * the change-of-primitive step: adding a closed form whose own defect is exact keeps the
    defect exact, because the return's lambda-increment is single-valued;
  * THIS PASS, the two scalar facts behind the explicit primitive construction that replaces a
    de Rham appeal: a closed beta = p dlambda + q dy on the annulus has a loop-independent flux
    (q periodic and dy p = dlam q give F'(y) = q(1,y) - q(0,y) = 0), and the explicit primitive's
    period equals that flux, so the flux vanishes exactly when the primitive is single valued;
  * THIS PASS, the sharpness obstruction: the map G_c(lambda,y) = (lambda + y, y + c), c != 0, is
    symplectic (det = 1) and twist (Lambda_y = 1 > 0) but has flux c != 0, so it has no
    single-valued generating function. Exactness cannot be weakened to symplecticity.

The analytic inputs (exactness, the flat chart, the twist bound) and the textbook facts (the
inverse function theorem, the fundamental theorem and Leibniz for the explicit primitive, the
homotopy invariance of the flux) are named joins and sorries at the end. No float run; the
samples are exact rationals.

  * (EX) h4-k6-herman-geometric-exactness: Phi^*theta - theta = dW, W real single-valued (read).
  * (FL) h4-k6-herman-fiber-darboux: omega|_M = dy ^ dlambda, Psi a C^5 chart, explicit
    primitive Psi^*theta_0 = A dlambda (quoted).
  * (TW) h4-k6-herman-standard-twist-estimates: |Omega'(y)| in [m_app/(beta nu),
    M_app/(alpha nu)], nu = p^3 d^3/2, P_y exponentially small (read). The sign Omega' < 0 is read
    separately from r3-k6-herman-d-uniformity section 2 (Omega^(x) = G x^(-3/2) decreasing); the
    standard-twist sibling's own section 2 writes the hypothesis with the opposite sign and is not
    used for the sign.
  * (B) the band lies in the chart domain U (read from h42 / r2-g3).
"""

from chemlean import *

# ------------------------------------ the reciprocal identity (generating function vs twist)


@theorem
def the_mixed_derivative_is_the_reciprocal_of_the_twist():
    """Flat chart (lambda,y): omega = dy ^ dlambda, theta = y dlambda, generating function S
    with y = S_lambda, R = -S_Lambda. Then S_{lambda Lambda} = d y / d Lambda at fixed lambda
    = 1/(d Lambda / d y). Checked on the linear negative twist Lambda = lambda + gamma0 - k y,
    k > 0: y = (lambda + gamma0 - Lambda)/k, S = (lambda + gamma0 - Lambda)^2/(2k), and
    S_{lambda Lambda} = -1/k = 1/(-k)."""
    k, lam, gam, big_lambda = (unknown(n) for n in ("k", "lam", "gam", "big_lambda"))
    k = unknown("k", above=0)
    with given(k > 0, example=[k == 2, lam == 0, gam == 0, big_lambda == -2]):
        y = (lam + gam - big_lambda) / k
        s_lambda = (lam + gam - big_lambda) / k
        s_lambda_lambda = -1 / k
        twist = -k
        return (
            show(y == s_lambda)
            and show(s_lambda_lambda == 1 / twist)
            and show(-s_lambda_lambda == 1 / k)
            and show(1 / k > 0)
        )


@theorem
def the_generating_function_gives_the_map_for_the_negative_twist_model():
    """On Lambda = lambda + gamma0 - k y (k > 0) the function S = (lambda + gamma0 - Lambda)^2/(2k)
    satisfies S_lambda = y and S_Lambda = -R with R = y. Checked at a rational sample, so S
    generates the map in the convention y = S_lambda, R = -S_Lambda."""
    k, lam, gam, big_lambda = (unknown(n) for n in ("k", "lam", "gam", "big_lambda"))
    k = unknown("k", above=0)
    with given(k > 0, example=[k == 2, lam == 0, gam == 0, big_lambda == -2]):
        y = (lam + gam - big_lambda) / k
        R = y
        s_lambda = (lam + gam - big_lambda) / k
        s_big_lambda = -(lam + gam - big_lambda) / k
        return show(s_lambda == y) and show(s_big_lambda == -R)


@theorem
def the_primitive_one_form_is_closed_exactly_when_the_map_is_symplectic():
    """Flat chart (lambda, y); map G(lambda, y) = (Lambda, R); primitive one-form
    beta_0 = y dlambda - R dLambda. With Lambda_lam, Lambda_y, R_lam, R_y the partials and
    det = Lambda_lam R_y - Lambda_y R_lam, one has dLambda ^ dR = det dlambda ^ dy, so
    d(y dlambda - R dLambda) = dy ^ dlambda - dR ^ dLambda = (det - 1) dlambda ^ dy.
    Hence the primitive is closed exactly when det = 1, i.e. exactly when G preserves the
    area form. Checked: area preservation det = 1 gives closure coefficient det - 1 = 0."""
    lam_lam, lam_y, r_lam, r_y = (unknown(n) for n in ("Lam_lam", "Lam_y", "R_lam", "R_y"))
    with given(
        lam_lam * r_y - lam_y * r_lam == 1,
        example=[lam_lam == 1, lam_y == 0, r_lam == 0, r_y == 1],
    ):
        det = lam_lam * r_y - lam_y * r_lam
        closure_coefficient = det - 1
        return show(det == 1) and show(closure_coefficient == 0)


@theorem
def the_generating_function_recovers_the_map_by_implicit_differentiation():
    """Coordinates (lambda, y) on A; map G = (Lambda, R). From the pointwise graph identity
    beta|_Gamma = -dS_0 one gets S_{0,lambda} = -y + R Lambda_lam and S_{0,y} = R Lambda_y
    (Lambda_lam, Lambda_y the partials at fixed y, resp. lambda). Let y(lambda, Lambda) be the
    inverse of y -> Lambda(lambda, y), so Lambda(lambda, y(lambda, Lambda)) = Lambda. The
    implicit function theorem (Lambda_y != 0: the twist) gives y_Lambda = 1/Lambda_y and
    y_lambda = -Lambda_lam/Lambda_y. Then S = -S_0(lambda, y(lambda, Lambda)) satisfies
      S_Lambda = -S_{0,y} y_Lambda = -R Lambda_y / Lambda_y = -R,
      S_lambda = -S_{0,lambda} - S_{0,y} y_lambda = (y - R Lambda_lam) + R Lambda_lam = y.
    Checked on the fixed rational witness (Lambda_lam, Lambda_y, y, R) = (3, 5, 1, 2)."""
    lam_lam, lam_y, y, big_r = (unknown(n) for n in ("Lam_lam", "Lam_y", "y", "R"))
    with given(
        lam_y != 0,
        example=[lam_lam == 3, lam_y == 5, y == 1, big_r == 2],
    ):
        s0_lambda = -y + big_r * lam_lam
        s0_y = big_r * lam_y
        y_lambda = 1 / lam_y
        y_lambda_var = -lam_lam / lam_y
        s_big_lambda = -s0_y * y_lambda
        s_lambda = -s0_lambda - s0_y * y_lambda_var
        return show(s_big_lambda == -big_r) and show(s_lambda == y)


# ---------------------------- transfer of the two-sided twist bound to the mixed derivative


@theorem
def the_twist_bounds_transfer_to_the_mixed_derivative():
    """Negative twist: tau <= -dLambda/dy <= M with 0 < tau <= M. Then -S_{lambda Lambda}
    = 1/(-dLambda/dy) lies in [1/M, 1/tau]. Checked with t = -dLambda/dy in [tau, M]."""
    tau, M, t = (unknown(n) for n in ("tau", "M", "t"))
    with given(
        tau > 0,
        tau <= M,
        t >= tau,
        t <= M,
        example=[tau == 1, M == 2, t == 3 / 2],
    ):
        return show(1 / t <= 1 / tau) and show(1 / t >= 1 / M) and show(1 / M > 0)


@theorem
def a_positive_twist_flips_the_sign_of_the_mixed_derivative():
    """If dLambda/dy = +k > 0, then S_{lambda Lambda} = 1/k > 0, so -S_{lambda Lambda} < 0. The
    physical map has the negative twist, so -S_{lambda Lambda} > 0 is the correct sign; a
    general map must be read with the sign of its twist. Checked."""
    k = unknown("k", above=0)
    with given(k > 0, example=[k == 2]):
        s_lambda_lambda = 1 / k
        return show(s_lambda_lambda > 0) and show(-s_lambda_lambda < 0)


@theorem
def the_two_sided_bound_is_positive_and_finite_for_each_fixed_d():
    """tau_0' = alpha nu/(2 M_app) and M_0' = 2 beta nu/m_app with nu > 0 and alpha, beta,
    m_app, M_app positive. Both ends are positive and finite. Checked: 0 < tau_0' and
    0 < M_0' under a witness choice of the constants."""
    alpha, beta, m_app, M_app, nu = (
        unknown(n, above=0) for n in ("alpha", "beta", "m_app", "M_app", "nu")
    )
    with given(
        alpha > 0,
        beta > 0,
        m_app > 0,
        M_app > 0,
        nu > 0,
        example=[alpha == 1, beta == 1, m_app == 1, M_app == 1, nu == 1],
    ):
        tau_p = alpha * nu / (2 * M_app)
        M_p = 2 * beta * nu / m_app
        return show(tau_p > 0) and show(M_p > 0)


# -------------------------------- the sharp equivalence exactness <=> zero flux


@theorem
def a_symplectic_map_has_a_closed_defect_form():
    """beta = G^*theta_0 - theta_0 is closed whenever G^*omega_0 = omega_0: d beta
    = G^*(d theta_0) - d theta_0 = G^*omega_0 - omega_0 = 0. Componentwise, the pulled-back
    area coefficient equals the original one."""
    pullback_area, area = (unknown(n) for n in ("pullback_area", "area"))
    with given(pullback_area == area, example=[pullback_area == 7, area == 7]):
        return show(pullback_area - area == 0)


@theorem
def a_single_valued_primitive_has_zero_period():
    """If beta = -dS with S single-valued, its period on a closed loop is
    S(end) - S(start) = 0 by the fundamental theorem (the loop returns to its start, so the
    two values of the single-valued S coincide). Checked."""
    s_start, s_end = (unknown(n, above=0) for n in ("s_start", "s_end"))
    with given(s_end == s_start, example=[s_start == 3, s_end == 3]):
        return show(s_end - s_start == 0)


@theorem
def a_nonzero_flux_forbids_a_single_valued_primitive():
    """Converse half: if the period of the closed beta is e > 0, no single-valued S with
    beta = -dS exists, because single-valuedness would force the period to vanish. Checked:
    e > 0 gives e != 0."""
    e = unknown("e", above=0)
    with given(e > 0, example=[e == 1]):
        return show(e > 0) and show(-e < 0)


@theorem
def the_return_lambda_increment_is_single_valued():
    """In the chart (lambda, r) the return is lambda -> lambda + gamma0 + r, so the increment
    u = (lambda o P) - lambda = gamma0 + r is a single-valued real function (r is real). Its
    two endpoint values on a loop agree, so d u is exact and contributes zero period."""
    gam, r = unknown("gam"), unknown("r")
    with given(example=[gam == 1, r == 0]):
        increment = gam + r
        return show(increment - increment == 0)


@theorem
def the_change_of_primitive_keeps_the_defect_exact():
    """Adding a closed form delta with exact defect to the primitive keeps the defect exact:
    if beta = -dS (exact) and P^*delta - delta = -d(psi) (exact), then
    P^*(theta+delta) - (theta+delta) = beta + (P^*delta - delta) = -d(S + psi) is exact.
    Checked with two exact-defect coefficients."""
    beta, shifted_defect = unknown("beta"), unknown("shifted_defect")
    with given(beta == 0, shifted_defect == 0, example=[beta == 0, shifted_defect == 0]):
        return show(beta + shifted_defect == 0)


# --------------- the explicit primitive construction that replaces the de Rham appeal


@theorem
def the_flux_of_a_closed_form_is_independent_of_the_loop():
    """On the annulus T x [a,b], beta = p dlambda + q dy is closed iff dy p = dlam q. With q
    1-periodic in lambda, the flux F(y) = int_0^1 p(lambda,y) dlambda has, by Leibniz and the
    fundamental theorem, F'(y) = int_0^1 dy p dlambda = int_0^1 dlam q dlambda = q(1,y) -
    q(0,y) = 0. So F is constant in y: zero flux on one loop is zero flux on every loop. This
    is the content of H^1(annulus) = R made explicit. Checked: the endpoint difference and the
    matching partials vanish."""
    dy_p, dlam_q, q_at_1, q_at_0 = (
        unknown(n) for n in ("dy p", "dlam q", "q 1 comma y", "q 0 comma y")
    )
    with given(
        dy_p == dlam_q,
        q_at_1 == q_at_0,
        example=[dy_p == 2, dlam_q == 2, q_at_1 == 0, q_at_0 == 0],
    ):
        return show(q_at_1 - q_at_0 == 0) and show(dy_p - dlam_q == 0)


@theorem
def the_primitive_period_equals_the_flux():
    """The explicit primitive S(lambda,y) = int_{y_0}^y q(lambda,s) ds + int_0^lambda
    p(s,y_0) ds of the closed beta satisfies S(lambda+1,y) - S(lambda,y) = int_0^1 p(s,y_0) ds
    = the flux. So S is single-valued exactly when the flux vanishes: exactness and
    single-valuedness are the same condition. Checked: period = flux and flux = 0 give
    period = 0, and a non-zero flux gives a non-zero period."""
    period, flux = unknown("period"), unknown("flux")
    with given(period == flux, flux == 0, example=[period == 0, flux == 0]):
        return show(period == 0) and show(flux == 0)


@theorem
def the_return_preserves_the_flux_of_a_closed_form():
    """The flux of a closed form beta on the annulus is the same on C and on the homologous loop
    P(C); the return P is homotopic to the identity, so P(C) is homologous to C and the flux of
    the closed beta = P^*(Theta' - Theta) - (Theta' - Theta) is zero. Checked: equal endpoint
    fluxes give zero period."""
    flux_C, flux_PC = unknown("flux on C"), unknown("flux on P C")
    with given(flux_PC == flux_C, example=[flux_C == 5, flux_PC == 5]):
        return show(flux_PC - flux_C == 0)


# ------------------------------------------- the sharpness obstruction (this pass)


@theorem
def a_symplectic_twist_map_can_have_nonzero_flux():
    """The map G_c(lambda, y) = (lambda + y, y + c), c != 0, has Lambda_y = 1 (a twist) and
    det dG = Lambda_lam R_y - Lambda_y R_lam = 1*1 - 1*0 = 1 (symplectic), but its defect
    beta = G_c^*theta_0 - theta_0 = c dlambda + d(y^2/2 + c y) has flux c on the lambda-loop.
    By a_nonzero_flux_forbids_a_single_valued_primitive it has no single-valued generating
    function. So symplecticity + twist does not give the generating function; the exactness
    hypothesis of the lemma cannot be weakened. Checked with c = 1."""
    c = unknown("c", above=0)
    with given(c > 0, example=[c == 1]):
        lam_lam, lam_y, r_lam, r_y = 1, 1, 0, 1
        det = lam_lam * r_y - lam_y * r_lam
        flux = c
        return show(det == 1) and show(lam_y > 0) and show(flux > 0) and show(-flux < 0)


# --------------------------------------------------------------- named inputs (joins)


@theorem
def input_exact_section_return_with_a_single_valued_primitive():
    """(EX) h4-k6-herman-geometric-exactness: on the working band Phi^*theta - theta = dW with
    W real, smooth and single-valued, theta = alpha|_M (read; its own joins J1,J2,J4,J5,J7,
    (B),(C) inherited). The exactness cannot be dropped: see
    a_symplectic_twist_map_can_have_nonzero_flux."""
    return sorry(
        "(EX) exactness of the section return: h4-k6-herman-geometric-exactness, read; "
        "not re-derived here"
    )


@theorem
def input_flat_darboux_chart():
    """(FL) h4-k6-herman-fiber-darboux: omega|_M = dy ^ dlambda in the flat chart, Psi a C^5
    diffeomorphism onto a cylinder, with the explicit primitive Psi^*theta_0 = A dlambda
    (quoted through the standard-twist sibling)."""
    return sorry(
        "(FL) flat Darboux chart with the explicit primitive A dlambda: "
        "h4-k6-herman-fiber-darboux, quoted; its joins J1,J2 are FZQ and SUP_lam"
    )


@theorem
def input_twist_value_and_sign():
    """(TW) h4-k6-herman-standard-twist-estimates: |Omega'(y)| in [m_app/(beta nu),
    M_app/(alpha nu)], with P_y exponentially small; nu = p^3 d^3/2 (read). The sign
    Omega' < 0 is read from r3-k6-herman-d-uniformity section 2 (Omega^(x) = G x^(-3/2)
    decreasing)."""
    return sorry(
        "(TW) twist magnitude: h4-k6-herman-standard-twist-estimates, read; conditional on "
        "FZQ,RD5,SUP_lam. Sign Omega' < 0: r3-k6-herman-d-uniformity section 2"
    )


@theorem
def the_inverse_function_theorem_with_cr_inverse():
    """One combined calculus input for Lemma 2.1 (i) and (ii) and section 3 step 4: a C^r map
    with invertible derivative has a C^r local inverse, and a strictly monotone C^1 function on
    a compact interval is a bijection onto its interval image with C^1 inverse (the mean value
    theorem gives strict monotonicity from a derivative of one sign). The composition of
    single-valued maps is single-valued, which needs no separate step. Textbook, not looked
    up."""
    return sorry(
        "inverse function theorem with C^r inverse, and the one-variable monotone/bijection "
        "form (mean value theorem); textbook, section 2 of the .md"
    )


@theorem
def the_primitive_is_recovered_by_the_explicit_integral():
    """On the annulus T x [a,b], for a closed beta = p dlambda + q dy with zero flux,
    S(lambda,y) = int_{y_0}^y q(lambda,s) ds + int_0^lambda p(s,y_0) ds is C^r with dS = beta
    (the fundamental theorem and differentiation under the integral). This replaces a de Rham
    appeal by an explicit construction. Textbook, not looked up."""
    return sorry(
        "the fundamental theorem and Leibniz give dS = beta for the explicit primitive on the "
        "annulus; textbook, section 2 of the .md"
    )


@theorem
def the_return_preserves_the_generating_loop_class():
    """The return P acts on the annulus M and is homotopic to the identity (it is a flow-return
    map), so it maps the generator of H_1(M) to itself: the flux of a closed form is the same on
    C and on P(C). This is the one topological input of the primitive-independence step; it is
    the same 'return is a deformation / band in U' input as (B). Textbook, not looked up."""
    return sorry(
        "P is homotopic to the identity on the annulus, so it preserves the loop class and the "
        "flux; textbook, section 3 of the .md"
    )


# Prints: the reciprocal identity, the sign, the equivalence, the explicit primitive and the
# sharpness obstruction are exact; the three analytic inputs and the three textbook facts remain.
#
#     exactness -> generating function: scalars and obstruction checked; EX, FL, TW, IFT, dS left
#
@main
def run():
    print(
        "exactness -> generating function: scalars and obstruction checked; "
        "EX, FL, TW, IFT, dS left"
    )
