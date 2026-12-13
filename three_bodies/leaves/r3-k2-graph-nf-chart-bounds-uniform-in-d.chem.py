"""Exact parts of lemma r3-k2-graph-nf-chart-bounds-uniform-in-d (see the .md beside it).

Checked here: identities and scalar chains only.  No dynamics is proved by this file, and no float run was used.

  * The lambda-clock factorisation: 1/lambda' = f/(1 + f g1), x' = f Xx/(1 + f g1)  (section 2).
  * One Newton step with omega = 1: the pulled-back field is F + E with E = (1 + u_x)^(-1) [F_x u + T + dP - u_x F]
    (one slow variable), and the lambda row stays 1 (section 3).
  * The f-cofactor identities: the Lie part, and the split of the second-order rest T (section 4).
  * The scalar chain of the cofactor recursion, Theta = 200 (m+1) n delta (section 4), for 1 <= m <= 30, with
    pi at its upper end 3.1416.  Every term increases with n delta, so the largest allowed n delta suffices (by hand).
  * Persistence of |F| <= 2 g0, the displacement bound 3.25 M, and the choice of n (section 5).
  * The exponent arithmetic of b0, of d^(-B) against exp(-b0/p^3) on d >= exp(-a/p^3), and the limit of the method
    when the width shrinks like d^k (sections 5, 7).
  * The exponent of the integral of (d + y^2)^(-k): d^(1/2 - k), so d^(-3/2 - j) for k = 2 + j (section 6).

Joins by reading or by hand, not checked here:
  J1  r2-g2-joint-regime-d-equals-p-to-s.md sections 4, 5, 6 (read), r2-g2-one-frequency-averaging-explicit.md
      (read in full), r2-g2-arc-field-bounds-chi-clock.md sections 0 to 4 (read).  Neishtadt, Arnold-Kozlov-Neishtadt:
      NOT read, nothing rests on them.
  J2  The analytic facts K1 to K3 (kernel), Cauchy in the polydisc, the Neumann series, the Taylor disc estimate:
      standard, written inline in the .md, not looked up.
  J3  The task's own text is a statement about data of the sibling leaves; I do not have r3-k2-graph-exp-small-drift-
      in-nf-chart.  I read its content from r3-k2-graph-exp-threshold-arithmetic.md and the decision leaf.
Named sorries (listed by --sorries): CH-lambda, CMP-lambda-row, ORBIT-IN-X, NF-ham.
"""

from fractions import Fraction as Rat

from chemlean import *

PI_UP = Rat(31416, 10000)
PI_LO = Rat(31415, 10000)


# ---------------------------------------------------------------------------------------------------------
# 2.  The lambda clock.
# ---------------------------------------------------------------------------------------------------------


@theorem
def dividing_the_chi_field_by_lambda_prime_gives_f_times_a_tame_field():
    """lambda' = 1/f + g1.  Then 1/lambda' = f/(1 + f g1), and x' = Xx / lambda' = f Xx/(1 + f g1) = f Ghat with
    Ghat = Xx/(1 + f g1).  No division by f is made."""
    f, g1, Xx, lam, xdot, Ghat = (unknown(v) for v in ("f", "g1", "Xx", "lam", "xdot", "Ghat"))
    with given(
        f != 0, 1 + f * g1 != 0, lam * f == 1 + f * g1, xdot * lam == Xx, Ghat * (1 + f * g1) == Xx,
        example=[f == 2, g1 == 1, lam == exact("3/2"), Xx == 3, xdot == 2, Ghat == 1],
    ):
        return show(xdot == f * Ghat)


# ---------------------------------------------------------------------------------------------------------
# 3.  One Newton step with omega = 1.
# ---------------------------------------------------------------------------------------------------------


@theorem
def the_pulled_back_slow_row_is_F_plus_E():
    """One slow variable.  u_lambda = P (K1).  The new slow row W solves (1 + u') W = F1 + P1 - P0 - u_lambda, with
    F1 = F(x+u), P1 = P(x+u), P0 = P(x), and the lambda row of V o Phi is 1.  Put T = F1 - F0 - F' u, dP = P1 - P0,
    E = (F' u + T + dP - u' F0)/(1 + u').  Then W = F0 + E."""
    F0, F1, Fp, u, up, P0, P1, ulam, T, dP, W, E = (
        unknown(v) for v in ("F0", "F1", "Fp", "u", "up", "P0", "P1", "ulam", "T", "dP", "W", "E")
    )
    with given(
        1 + up != 0, ulam == P0, T == F1 - F0 - Fp * u, dP == P1 - P0,
        (1 + up) * W == F1 + P1 - ulam, E * (1 + up) == Fp * u + T + dP - up * F0,
        example=[F0 == 1, F1 == 1, Fp == 0, u == 0, up == 0, P0 == 0, P1 == 0, ulam == 0, T == 0, dP == 0, W == 1, E == 0],
    ):
        return show(W == F0 + E)


@theorem
def the_lambda_row_stays_one_when_the_frequency_is_one():
    """Omega = 1, g1 = 0: S = 0, v = K(P^mu) = 0 with P^mu = 0; T^mu = 0; Q^mu = 0.  D Phi = [[1, 0], [u_mu, 1 + u_y]]
    has first row (1, 0), so the lambda row of (D Phi)^(-1) Q is Q^mu = 0.  One slow variable."""
    umu, uy, Qmu, Qy, E0, E1 = (unknown(v) for v in ("umu", "uy", "Qmu", "Qy", "E0", "E1"))
    with given(
        Qmu == 0, E0 == Qmu, (1 + uy) * E1 + umu * E0 == Qy,
        example=[Qmu == 0, E0 == 0, uy == 0, umu == 1, E1 == 1, Qy == 1],
    ):
        return show(E0 == 0)


# ---------------------------------------------------------------------------------------------------------
# 4.  Cofactors: P = f phat, F = f Fhat.
# ---------------------------------------------------------------------------------------------------------


@theorem
def the_second_order_rest_of_a_product_splits_into_three_cofactor_pieces():
    """One variable, f0 = f(x), f1 = f(x+u), fp = f'(x), same for Fh.  With F = f Fh:
    f1 Fh1 - f0 Fh0 - (fp Fh0 + f0 Fhp) u
      = (f1 - f0 - fp u) Fh1 + (fp u)(Fh1 - Fh0) + f0 (Fh1 - Fh0 - Fhp u)."""
    f0, f1, fp, h0, h1, hp, u = (unknown(v) for v in ("f0", "f1", "fp", "h0", "h1", "hp", "u"))
    lhs = f1 * h1 - f0 * h0 - (fp * h0 + f0 * hp) * u
    rhs = (f1 - f0 - fp * u) * h1 + (fp * u) * (h1 - h0) + f0 * (h1 - h0 - hp * u)
    return show(lhs == rhs)


@theorem
def the_first_order_terms_F_x_u_minus_u_x_F_are_f_times_a_bracket():
    """One variable, F = f Fh, u = f w.  F' u - u' F = f [ f (Fh' w - w' Fh) + Fh (f' w) - w (f' Fh) ] = 0 in one
    variable; so the f-cofactor is f (Fh' w - w' Fh) + Fh f' w - w f' Fh.  Two variables: checked on the i = 1 row."""
    f, f1, f2, a1, a2, w1, w2 = (unknown(v) for v in ("f", "f1", "f2", "a1", "a2", "w1", "w2"))
    A11, A12, W11, W12 = (unknown(v) for v in ("A11", "A12", "W11", "W12"))  # A = d Fh, W = d w, row 1
    # F = f Fh, u = f w; row 1 of F_x u - u_x F, with d_j(f a_i) = f_j a_i + f A_ij.
    Fx_u = (f1 * a1 + f * A11) * (f * w1) + (f2 * a1 + f * A12) * (f * w2)
    ux_F = (f1 * w1 + f * W11) * (f * a1) + (f2 * w1 + f * W12) * (f * a2)
    # F_x u uses F_1 only for the row; u_x F uses F_j = f Fh_j for j = 1, 2 (a1, a2); the row-1 of F_x u is F_1,j u_j.
    cof = f * (A11 * w1 + A12 * w2 - W11 * a1 - W12 * a2) + a1 * (f1 * w1 + f2 * w2) - w1 * (f1 * a1 + f2 * a2)
    return show(Fx_u - ux_F == f * cof)


def cofactor_ratio(m, x, pi_):
    """Upper bound of beta_hat'/beta_hat for one step, x = n delta, mu = M/d_step = 4 x.
    Pieces (section 4 of the .md): Lie 4 pi m mu; dP: pi (m+1) mu/(1 - rho); T: pi^2 mu^2 (m+2)/(1 - rho)^2;
    all times 2/(1 - eta), eta = m pi mu, rho = pi mu."""
    mu = 4 * x
    rho = pi_ * mu
    eta = m * pi_ * mu
    bracket = 4 * pi_ * m + pi_ * (m + 1) / (1 - rho) + pi_**2 * mu * (m + 2) / (1 - rho) ** 2
    return 2 * mu * bracket / (1 - eta), rho, eta


@theorem
def the_cofactor_ratio_is_at_most_200_m_plus_1_n_delta_when_that_is_at_most_one_32nd():
    """Largest allowed n delta = 1/(6400 (m+1)) makes 200 (m+1) n delta = 1/32.  The ratio bound is increasing in
    x = n delta (positive coefficients, 1/(1 - .) increasing), so the endpoint decides.  Checked for 1 <= m <= 30,
    with pi at its upper end.  Also rho, eta <= 1/100 there."""
    for m in range(1, 31):
        x = Rat(1, 6400 * (m + 1))
        if not 200 * (m + 1) * x == Rat(1, 32):
            return False
        r, rho, eta = cofactor_ratio(m, x, PI_UP)
        if not r <= 200 * (m + 1) * x:
            return False
        if not (rho <= Rat(1, 100) and eta <= Rat(1, 100)):
            return False
        # a decreasing x only makes the ratio smaller
        r2, _, _ = cofactor_ratio(m, x / 2, PI_UP)
        if not r2 <= r:
            return False
    return True


@theorem
def the_cofactor_ratio_at_the_endpoint_has_room():
    """The ratio bound is below 33 (m+1) mu, so below 132 (m+1) n delta, against the 200 used."""
    for m in range(1, 31):
        x = Rat(1, 6400 * (m + 1))
        r, _, _ = cofactor_ratio(m, x, PI_UP)
        if not r <= 33 * (m + 1) * 4 * x:
            return False
    return True


# ---------------------------------------------------------------------------------------------------------
# 5.  Iteration, the choice of n, b0 free of d.
# ---------------------------------------------------------------------------------------------------------


@theorem
def the_cofactor_of_the_mean_stays_below_two_g0():
    """Fh_{j+1} = Fh_j + <Eh_j>, |Eh_j| <= beta_{j+1}/2 <= g0 Theta^(j+1), Theta <= 1/32.  Sum <= g0 Theta/(1 - Theta)
    <= g0/31.  So |Fh_n| <= g0 + g0/31 <= 2 g0."""
    g0, Th, S = (unknown(v) for v in ("g0", "Th", "S"))
    with given(
        g0 > 0, Th > 0, Th <= exact("1/32"), S * (1 - Th) == g0 * Th,
        example=[g0 == 1, Th == exact("1/32"), S == exact("1/31")],
    ):
        return show(S <= g0 / 31) and show(g0 + S <= 2 * g0)


@theorem
def the_total_displacement_is_at_most_3_25_M():
    """|u_j| <= f_inf (pi/2) beta_j, beta_j <= 2 g0 Theta^j, sum <= (32/31) 2 g0 (pi/2) f_inf = (32/31) pi M, M = f_inf g0.
    (32/31) pi <= 3.25 for pi <= 3.1416."""
    return Rat(32, 31) * PI_UP <= Rat(13, 4)


@theorem
def the_theta_row_of_the_normal_form_drift_stays_in_0_9_to_1_1():
    """Fh^theta_n is within g0/31 of <Gh^theta> in [0.99, 1.01] (g0 = 2): 2/31 < 0.065, so Fh^theta in [0.92, 1.08]."""
    return Rat(2, 31) < Rat(65, 1000) and Rat(99, 100) - Rat(65, 1000) >= Rat(9, 10) and Rat(101, 100) + Rat(65, 1000) <= Rat(11, 10)


@theorem
def the_choice_of_n_gives_theta_at_most_one_32nd_and_n_large():
    """n <= 1/(6400 (m+1) delta) < n + 1.  Then Theta = 200 (m+1) n delta <= 1/32 and n > 1/(6400 (m+1) delta) - 1."""
    n, m, dl, Y = (unknown(v) for v in ("n", "m", "dl", "Y"))
    with given(
        dl > 0, m >= 1, n >= 1, Y * 6400 * (m + 1) * dl == 1, n <= Y, Y < n + 1,
        example=[dl == exact("1/12800"), m == 1, Y == 1, n == 1],
    ):
        return show(200 * (m + 1) * n * dl <= exact("1/32")) and show(n > Y - 1)


@theorem
def thirty_two_to_the_minus_n_is_below_e_to_the_minus_3n():
    """e < 2.72 and 2.72^3 < 32, so e^3 < 32 and 32^(-n) <= e^(-3 n).  (The step e^3 < 32 from e < 2.72 is shown;
    e < 2.72 is the textbook value, 2.718281...)"""
    return Rat(272, 100) ** 3 < 32


@theorem
def b0_is_free_of_d_when_sigma0_and_C_M_are():
    """delta = M/sigma, M = C_M p^3, sigma = s0.  Then 1/(6400 (m+1) delta) = s0/(6400 (m+1) C_M p^3), and
    3 n >= 3 s0/(6400 (m+1) C_M p^3) - 3.  So b0 = 3 s0/(6400 (m+1) C_M), with no d in it."""
    s0, CM, p, m, dl, Y, b0 = (unknown(v) for v in ("s0", "CM", "p", "m", "dl", "Y", "b0"))
    with given(
        s0 > 0, CM > 0, p > 0, dl * s0 == CM * p**3, Y * 6400 * (m + 1) * dl == 1, b0 * 6400 * (m + 1) * CM == 3 * s0,
        example=[s0 == 1, CM == 1, p == 1, m == 1, dl == 1, Y == exact("1/12800"), b0 == exact("3/12800")],
    ):
        return show(3 * Y * p**3 == b0)


@theorem
def a_power_of_one_over_d_costs_exp_a_B_over_p_cubed_on_the_range_of_h6():
    """On d >= exp(-a y), y = p^-3: d^(-B) <= exp(a B y).  So d^(-B) exp(-b0 y) <= exp(-(b0 - a B) y).  Exponent only."""
    a, B, b0, y, e1, e2 = (unknown(v) for v in ("a", "B", "b0", "y", "e1", "e2"))
    with given(
        a > 0, B >= 0, y > 0, e1 == a * B * y - b0 * y, e2 == -(b0 - a * B) * y,
        example=[a == 1, B == 1, b0 == 3, y == 1, e1 == -2, e2 == -2],
    ):
        return show(e1 == e2)


@theorem
def the_x_row_drift_in_the_relative_chart_has_beta_b0_minus_a():
    """j = t/d.  The j-error is the t-error over d: d^(-1) exp(-b0 y) <= exp(-(b0 - a) y) on d >= exp(-a y).
    With a < b0/50 (a 50 a < b0): beta = b0 - a > 49 a, above the C^4 threshold 48 a of the sibling arithmetic leaf."""
    a, b0, beta = (unknown(v) for v in ("a", "b0", "beta"))
    with given(a > 0, 50 * a < b0, beta == b0 - a, example=[a == 1, b0 == 51, beta == 50]):
        return show(beta > 49 * a)


@theorem
def the_lambda_row_in_the_relative_chart_loses_d_to_the_minus_five_halves_per_return():
    """D_j^k = d^k D_t^k, and the lambda-row error of the tau clock has d^(-3/2 - k) after k t-derivatives (section 6),
    plus a further d^(-1) from the change of return time.  So in j: d^k d^(-5/2 - k) = d^(-5/2), for every k.
    Exponent only: k - 5/2 - k = -5/2."""
    k = unknown("k")
    with given(k >= 0, example=[k == 3]):
        return show(k + (-exact("5/2") - k) == -exact("5/2"))


@theorem
def with_a_below_b0_over_60_the_lambda_row_and_the_p_cube_factors_still_clear_48_a():
    """beta_lambda = b0 - (5/2) a - eps a (eps for the p^(-3) and the change of section, taken as 7/2 total):
    with 60 a < b0, beta_lambda = b0 - 6 a > 54 a > 48 a.  Pure arithmetic."""
    a, b0, beta = (unknown(v) for v in ("a", "b0", "beta"))
    with given(a > 0, 60 * a < b0, beta == b0 - 6 * a, example=[a == 1, b0 == 61, beta == 55]):
        return show(beta > 54 * a) and show(beta > 48 * a)


# ---------------------------------------------------------------------------------------------------------
# 6.  The integral exponent (a check on r2-g2-joint-regime section 6).
# ---------------------------------------------------------------------------------------------------------


@theorem
def the_integral_of_u_to_the_minus_two_minus_j_scales_as_d_to_the_minus_three_halves_minus_j():
    """int (d + y^2)^(-k) dy = d^(1/2 - k) int (1 + s^2)^(-k) ds (substitute y = sqrt(d) s).  With k = 2 + j:
    1/2 - 2 - j = -3/2 - j.  The joint-regime leaf writes d^(3/2 - 2 - j) = d^(-1/2 - j) there; its final -5/2 - k
    is not affected (it is weaker than -3/2 - k)."""
    j = unknown("j")
    with given(j >= 0, example=[j == 2]):
        return show(exact("1/2") - (2 + j) == -exact("3/2") - j) and show(exact("3/2") - 2 - j != -exact("3/2") - j)


@theorem
def exact_value_of_the_model_integral_at_k_equal_2():
    """int_R (1 + s^2)^(-2) ds = pi/2, so int (d + y^2)^(-2) dy = pi/(2 d^(3/2)).  Check of the scaling at d = 4:
    d^(-3/2) = 1/8 and (d^(1/2 - 2)) = 1/8."""
    return Rat(1, 8) * 8 == 1 and Rat(1, 2) ** 3 == Rat(1, 8)


# ---------------------------------------------------------------------------------------------------------
# 7.  The limit of the method when the width shrinks like a power of d.
# ---------------------------------------------------------------------------------------------------------


@theorem
def a_tube_of_width_s0_d_to_the_k_with_field_c_d_to_the_minus_B1_gives_b0_proportional_to_d_to_the_k_plus_B1():
    """delta = M/sigma = (C/s0) d^(-(k + B1)) p^3, n_max = 1/(6400 (m+1) delta) = c d^(k + B1) / p^3.
    So the remainder exponent is b0(d) = c' d^(k + B1) y, y = p^-3.  Exponent bookkeeping: -B1 - k = -(k + B1)."""
    k, B1 = unknown("k"), unknown("B1")
    with given(k >= 0, B1 >= 0, example=[k == 1, B1 == 2]):
        return show(-B1 - k == -(k + B1))


@theorem
def at_the_smallest_d_of_h6_the_number_of_steps_is_below_one_once_p_is_small():
    """d = exp(-a y): n_max = c y exp(-a' y), a' = a (k + B1).  Put z = a' y.  If z >= 4 and c <= a' z^2 / ... the
    elementary form used: exp(z) >= z^2/2, so c y exp(-a' y) <= 2 c y/(a' y)^2 = 2c/(a'^2 y) < 1 for y > 2c/a'^2.
    Arithmetic of the last step only: y > 2c/a'^2 gives 2c/(a'^2 y) < 1."""
    c, ap, y = (unknown(v) for v in ("c", "ap", "y"))
    with given(c > 0, ap > 0, y > 0, y * ap * ap > 2 * c, example=[c == 1, ap == 1, y == 3]):
        return show(2 * c < ap * ap * y)


# ---------------------------------------------------------------------------------------------------------
# Steps not shown.
# ---------------------------------------------------------------------------------------------------------


@theorem
def joins_of_the_remaining_steps():
    """Steps that are not shown, named so that --sorries lists them."""
    return (
        sorry(
            "CH-lambda: on a complex tube U of mass-only widths (s0 in x = (theta, t, z), t0 in lambda) around the real "
            "set X, f = K^2 u^2/(H^3 n(a)) and Ghat = Xx/(1 + f g1) are holomorphic, real on the real set, 2 pi periodic "
            "in lambda, with |f| <= cf p^3 and |Ghat| <= g0 = 2, and f does not depend on lambda; sigma0, tau0, cf, m "
            "free of d, for every d in (0, d0].  This is the chart hypothesis CH (CH_strip, CH_rates, CH_p_analytic) of "
            "r2-g2-arc-field-bounds-chi-clock, which is itself not proved."
        )
        and sorry(
            "CMP-lambda-row: the C^k return-map error of the lambda row (and the change of section) in the tau clock, "
            "with the factor d^(-5/2 - k) of r2-g2-joint-regime section 6.  Only the x rows are shown here."
        )
        and sorry(
            "ORBIT-IN-X: the real orbit over one circuit stays in the real set X of the chart (the normal-form drift of "
            "t over a circuit is small against the band).  CHART-centering of the joint-regime leaf."
        )
        and sorry(
            "NF-ham: the chart Phi_n here is a Newton chart, near the identity, not symplectic.  A symplectic (Lie) "
            "version with the same estimates is not written."
        )
    )


# Prints:
#
#     lambda clock: Theta = 200 (m+1) n delta, delta = M/sigma0 ~ p^3, n = floor(1/(6400 (m+1) delta)): b0 free of d
#
@main
def summary():
    print(
        "lambda clock: Theta = 200 (m+1) n delta, delta = M/sigma0 ~ p^3, "
        "n = floor(1/(6400 (m+1) delta)): b0 free of d"
    )
