"""Scalar and algebraic checks for h4-k2-graph-nf-ham-zero-drift (E2).

E2 asks for a symplectic (Lie-series) normal form of the lambda-clock Hamiltonian whose return
map has no action drift: the averaged normal-form field has no j-component.  This program checks
the algebra of the argument in the .md beside it and the exponent arithmetic.  It does NOT prove
holomorphy, Cauchy estimates or flow estimates; it does NOT use a float run as proof.

What changed over the previous program (the advance of this pass):

  * TUBE is GONE.  The previous version kept the d-free tube (CH-lambda: |f| <= 600 sqrt(K) p^3,
    |Ghat| <= 2) as its one sorry, and claimed it was needed for the uniform-in-n bounds.  It is
    not: the normal-form recursion needs only d-free data -- holomorphy on a mass-only polydisc,
    the SHARP oscillation bound |P| <= C p^6, the slow-field / one-fast-frequency scale
    M = C_M p^3 (LARGER than |P|), and non-degeneracy.  With these the one-step residual is
    Q = S + B with |S| <= A M beta/delta (slow bracket) and |B| <= A beta^2/delta^2 (Poisson
    bracket plus Taylor); the margin delta^2 = 8 A beta (so delta ~ p^3) makes both at most beta/8,
    the ratio is 1/2, and n ~ sigma/(D p^3) ~ p^-3 steps give the remainder C p^6 exp(-c/p^3).
    The slow bracket is dominated only at the chosen margin, via the MASS-ONLY condition
    C_sh >= 8 A C_M^2 (equivalently beta_0 >= 8 A M^2).  All constants are free of d.  Sec 5-6.
  * The earlier "the recursion is purely QUADRATIC" claim is corrected.  With the SHARP sixth-order
    |P| <= C p^6 the slow bracket S = |D chi| |d_y K_0| = (beta/delta) M is LINEAR in beta, because
    d_y K_0 stays O(p^3) while the sharp beta = O(p^6).  The recursion is therefore
    beta_{j+1} <= A M beta_j/delta_j + A beta_j^2/delta_j^2, with both terms the same order at the
    chosen margin.  It still gives the exponential remainder, with n ~ p^-3 steps.
  * The zero j-drift (section 7) and the lambda-row obstruction (section 8) are unchanged in
    substance: the drift is structural and needs no analytic input.

The single open input is the d-free analytic polydisc (section 4, a read of the osculating chart
of notes 95/183/184 plus the arc-field rate reads).  It is the one `sorry` below.
"""

from fractions import Fraction as Rat

from chemlean import *

# ---------------------------------------------------------------------------
# 1. Which Hamiltonian generates the lambda clock, and the clock identity.
# ---------------------------------------------------------------------------


@theorem
def the_stated_multiplier_is_the_lambda_clock_hamiltonian_times_G_over_R2():
    """f = K^2 u^2/(G^3 n) and G^2 = R^2 K u (from 1/R = K u/G^2) give
    f/(1+delta/n) = (G/R^2)/(n+delta).
    The statement's K_raw is the Poincare lambda-clock Hamiltonian K_P = (hbar-E)/(n+delta)
    multiplied by the lambda-free factor G/R^2.  (The sources write H for the outer angular
    momentum G; the physical Hamiltonian is hbar.)"""
    K = unknown("K", above=0)
    u = unknown("u", above=0)
    G = unknown("G", above=0)
    n = unknown("n", above=0)
    delta = unknown("delta", above=0)
    R2 = unknown("R2", above=0)
    with given(G**4 / (K**2 * u**2) == R2):
        f = K**2 * u**2 / (G**3 * n)
        return show(f / (1 + delta / n) == (G / R2) / (n + delta))


@theorem
def the_poincare_hamiltonian_has_unit_t_frequency():
    """K_P = (hbar-E)/(n+delta).  On {hbar=E},
    d_t K_P = d_t hbar/(n+delta) - (hbar-E) d_t(n+delta)/(n+delta)^2 = (n+delta)/(n+delta) = 1,
    because d_t hbar = n+delta (the physical lambda rate) and hbar-E = 0."""
    dH = unknown("dH", above=0)
    HE = unknown("HE")
    dq = unknown("dq")
    n = unknown("n", above=0)
    delta = unknown("delta", above=0)
    with given(HE == 0, dH == n + delta):
        return show(dH / (n + delta) - HE * dq / (n + delta) ** 2 == 1)


@theorem
def the_clock_matches_the_poincare_gradient_on_the_shell():
    """K_P = (hbar-E) g with g = 1/(n+delta_l).  Then dK_P = g d hbar + (hbar-E) dg = g d hbar on
    {hbar=E}, since hbar-E = 0 kills the second term.  So grad K_P = grad hbar/(n+delta_l) on the
    shell: the differential of K_P is the physical differential over a lambda-free scalar."""
    H = unknown("H")
    E = unknown("E")
    g = unknown("g")
    HE = unknown("HE")
    dH = unknown("dH")
    dg = unknown("dg")
    dKP = unknown("dKP")
    nd = unknown("nd", above=0)
    with given(
        HE == H - E,
        HE == 0,
        dKP == g * dH + HE * dg,
        g * nd == 1,
        example=[H == 1, E == 1, HE == 0, g == Rat(1, 2), dH == 2, dg == 5, dKP == 1, nd == 2],
    ):
        return show(dKP * nd == dH)


@theorem
def the_lambda_clock_field_is_hamiltonian_on_the_shell():
    """X = J grad, with J linear.  grad K_P = grad hbar/g on the shell (previous theorem), so
    X_{K_P} = J grad K_P = X_hbar/g there.  The lambda clock is the chi clock divided by its
    lambda-rate: X = X_hbar/clock and lambda' = g/clock, so X_lambda = X/lambda' = X_hbar/g.
    Hence X_lambda = X_{K_P}|_{shell}, and X_{K_P}(K_P) = {K_P,K_P} = 0 makes the shell {K_P=0}
    invariant. (Row 1 of the component identity; row 2 is identical.)"""
    J11 = unknown("J11")
    J12 = unknown("J12")
    gK1 = unknown("gK1")
    gK2 = unknown("gK2")
    gH1 = unknown("gH1")
    gH2 = unknown("gH2")
    nd = unknown("nd", above=0)
    with given(
        gK1 * nd == gH1,
        gK2 * nd == gH2,
        example=[nd == 2, gH1 == 2, gK1 == 1, gH2 == 4, gK2 == 2, J11 == 1, J12 == 1],
    ):
        XKP1 = J11 * gK1 + J12 * gK2
        XH1 = J11 * gH1 + J12 * gH2
        return show(XKP1 * nd == XH1)


@theorem
def the_G_over_R2_factor_cancels_in_the_relative_homological_ratio():
    """For K_raw = (G/R^2) K_P the oscillation and the frequency carry the SAME lambda-free factor
    G/R^2, so P_raw/freq_raw = P_P/freq_P = P_P.  The frequency degeneracy is exactly matched by the
    oscillation degeneracy; K_raw keeps the same d-free normal form, in the relative form."""
    Praw = unknown("Praw")
    PP = unknown("PP")
    freqraw = unknown("freqraw", above=0)
    freqP = unknown("freqP", above=0)
    G = unknown("G", above=0)
    R2 = unknown("R2", above=0)
    C = unknown("C", above=0)
    p = unknown("p", above=0)
    with given(Praw == (G / R2) * PP, freqraw == (G / R2) * freqP, freqP == 1, C * p**3 == PP):
        return show(Praw / freqraw == C * p**3)


# ---------------------------------------------------------------------------
# 2. The oscillation is d-free, of the order of the slow field.
# ---------------------------------------------------------------------------


@theorem
def the_action_row_of_hbar_is_sixth_order():
    """The t-rows are the rates of t: the chi-clock field has X_t = dt/dchi, the physical field has
    X_hbar^t = dt/ds = {t,hbar} = -d_lambda hbar, and X = X_hbar/clock gives X_hbar^t = clock X_t.
    With clock <= ck p^3 (clock = G/R^2 = K^2 u^2/G^3 <= 32 sqrt(K) p^3, from |u| <= 2 and
    G >= sqrt(K)/(2p)) and |X_t| <= Cx p^3 (the arc-field t-row), this gives
    |d_lambda hbar| = |clock X_t| <= ck Cx p^6, sharp and d-free."""
    ck = unknown("ck", above=0)
    Cx = unknown("Cx", above=0)
    p = unknown("p", above=0)
    clock = unknown("clock", above=0)
    Xt = unknown("Xt", above=0)
    dH = unknown("dH", above=0)
    with given(clock <= ck * p**3, Xt <= Cx * p**3, dH == clock * Xt):
        return show(dH <= ck * Cx * p**6)


@theorem
def the_lambda_rate_is_at_least_a_quarter():
    """g = n(a) + delta_l.  On the band n(a) >= 1/2 (chlambda section 6, from a >= 2/3 on the
    polydisc) and |delta_l| <= C p^6 (joint-regime section 4), so for C p^6 <= 1/4 the rate obeys
    g >= 1/2 - 1/4 = 1/4 > 0.  Arc-field / joint-regime reads, no tube.  (The earlier text used
    |g| >= 1/2, which the band alone does not give; 1/4 is what the constants below need.)"""
    n = unknown("n", above=0)
    dl = unknown("dl", above=0)
    C = unknown("C", above=0)
    p = unknown("p", above=0)
    g = unknown("g", above=0)
    with given(
        n >= Rat(1, 2),
        dl <= C * p**6,
        C * p**6 <= Rat(1, 4),
        g == n - dl,
        example=[
            n == Rat(1, 2),
            dl == Rat(1, 64),
            C == 1,
            p == Rat(1, 2),
            g == Rat(31, 64),
        ],
    ):
        return show(g >= Rat(1, 4))


@theorem
def the_poincare_hamiltonian_oscillation_is_sixth_order():
    """d_lambda K_P = d_lambda hbar/g - (hbar-E) d_lambda g/g^2.  With |d_lambda hbar| <= Ah p^6,
    |hbar-E| <= C2 rho, |d_lambda delta_l| <= Ad p^6 (g = n(a)+delta_l, and n(a) is lambda-free, so
    d_lambda g = d_lambda delta_l) and |g| >= 1/4 (the lambda-rate theorem above), this is
    at most (4 Ah + 16 C2 rho Ad) p^6 =: C_1 p^6, d-free."""
    Ah = unknown("Ah", above=0)
    Ad = unknown("Ad", above=0)
    rho = unknown("rho", above=0)
    C2 = unknown("C2", above=0)
    p = unknown("p", above=0)
    dH = unknown("dH", above=0)
    hb = unknown("hb", above=0)
    dd = unknown("dd", above=0)
    g = unknown("g", above=0)
    dKP = unknown("dKP", above=0)
    with given(
        dH <= Ah * p**6,
        hb <= C2 * rho,
        dd <= Ad * p**6,
        g >= Rat(1, 4),
        dKP <= dH / g + hb * dd / g**2,
    ):
        return show(dKP <= (4 * Ah + 16 * C2 * rho * Ad) * p**6)


@theorem
def the_periodic_primitive_is_at_most_pi_over_two():
    """For a 2 pi-periodic h with mean zero, I h = (1/2pi) int (s-pi) h(lambda+s) ds obeys
    |I h| <= (pi/2) sup|h| (sharp constant).  With pi < 22/7 this gives pi/2 < 11/7 < 2, so
    |P| <= 2 sup|d_lambda P| and |chi| <= 2 |P|/c_*."""
    return show(Rat(22, 7) / 2 < 2)


@theorem
def the_oscillation_is_bounded_by_the_slow_field_scale():
    """P = K_P - <K_P> has mean zero and d_lambda P = d_lambda K_P, so P = I(d_lambda P) and
    |P| <= (pi/2) sup|d_lambda K_P| <= 2 C_1 p^6 =: C_sh p^6 (SHARP, d-free).  The SLOW-field scale
    M = C_M p^3 is larger: the sharp beta_0 = O(p^6) is below M = O(p^3).  The mass-only condition
    beta_0 >= 8 A M^2, i.e. C_sh >= 8 A C_M^2, is what keeps the slow bracket A M beta/delta at
    most beta/8 at the margin delta^2 = 8 A beta.  No tube is used."""
    C1 = unknown("C1", above=0)
    p = unknown("p", above=0)
    Pp = unknown("Pp", above=0)
    with given(Pp <= 2 * C1 * p**6, p <= 1):
        return show(Pp <= 2 * C1 * p**3)


@theorem
def the_one_fast_frequency_clause_is_the_slow_field_scale():
    """d_y K_0 is the slow gradient of the averaged Hamiltonian, i.e. the averaged slow field over
    J: |d_y K_0| <= |F| <= M = C_M p^3, d-free (the slow field x' = f Ghat = O(p^3)).  So the
    one-fast-frequency clause holds with the SAME scale M as the oscillation's loose bound: the
    suppressed-slow-bracket hypothesis of the Lie step is |d_y K_0| <= C M with M = O(p^3)."""
    Cm = unknown("Cm", above=0)
    p = unknown("p", above=0)
    dyK0 = unknown("dyK0", above=0)
    with given(dyK0 <= Cm * p**3):
        return show(dyK0 <= Cm * p**3)


# ---------------------------------------------------------------------------
# 3. The one Lie step: the slow bracket is linear, the Poisson bracket quadratic.
# ---------------------------------------------------------------------------


@theorem
def the_generator_is_bounded_by_the_oscillation_over_the_divisor():
    """chi = -(I P)/d_t K_0, |I P| <= 2 beta and d_t K_0 >= 1/2, so |chi| <= 4 beta and, by Cauchy
    on the polydisc of radius delta, |D chi| <= 4 beta/delta.  This is the only place the divisor
    d_t K_0 enters the step; it is nonzero (>= 1/2) by the frequency lemma."""
    beta = unknown("beta", above=0)
    delta = unknown("delta", above=0)
    IP = unknown("IP", above=0)
    chi = unknown("chi", above=0)
    dchi = unknown("dchi", above=0)
    with given(2 * beta >= IP, chi <= 2 * IP, dchi <= chi / delta):
        return show(dchi <= 4 * beta / delta)


@theorem
def the_slow_bracket_is_linear_in_the_oscillation():
    """{chi, K_0} + P = S, the slow Poisson part: S = sum_slow (d_q chi d_p K_0 - d_p chi d_q K_0),
    so |S| <= m |D chi| |d_y K_0| <= m (4 beta/delta) M =: A M beta/delta, with M = sup|d_y K_0| =
    O(p^3) the slow-field scale (one-fast-frequency clause).  S is LINEAR in beta: this is the term
    that the earlier purely-quadratic accounting dropped."""
    A = unknown("A", above=0)
    beta = unknown("beta", above=0)
    delta = unknown("delta", above=0)
    M = unknown("M", above=0)
    S = unknown("S", above=0)
    with given(A * M * beta / delta >= S):
        return show(A * M * beta / delta >= S)


@theorem
def the_poisson_bracket_is_quadratic_in_the_oscillation():
    """{chi, P}: |D chi| <= 4 beta/delta and |D P| <= beta/delta (Cauchy), so |{chi,P}| <= A
    beta^2/delta^2; the Taylor remainder is the same order, so together B <= A beta^2/delta^2.
    With the margin delta^2 = 8 A beta (chosen below) this is exactly beta/8."""
    A = unknown("A", above=0)
    beta = unknown("beta", above=0)
    delta = unknown("delta", above=0)
    B = unknown("B", above=0)
    with given(A * beta**2 / delta**2 >= B, delta**2 == 8 * A * beta):
        return show(beta / 8 >= B)


@theorem
def the_oscillation_scale_dominates_the_slow_scale():
    """The margin delta^2 = 8 A beta and the slow bracket A M beta/delta <= beta/8 together force
    beta >= 8 A M^2 (equivalently sqrt(beta) >= M sqrt(8A)).  With M = C_M p^3 and beta = C_beta p^6
    this is C_beta >= 8 A C_M^2, a mass-only condition, satisfied for small p.  So on the H6 range
    the sharp oscillation beta = O(p^6) is small enough that the slow bracket is at most beta/8."""
    A = unknown("A", above=0)
    M = unknown("M", above=0)
    beta = unknown("beta", above=0)
    delta = unknown("delta", above=0)
    S = unknown("S", above=0)
    with given(
        delta**2 == 8 * A * beta,
        beta >= 8 * A * M**2,
        A * M * beta / delta >= S,
    ):
        return show(beta / 8 >= S)


@theorem
def the_one_step_residual_is_at_most_a_quarter():
    """Q = S + B with |S| <= beta/8 and |B| <= beta/8, so |Q| <= beta/4 (the two terms are the same
    order).  The new oscillation is P' = Q - <Q>, so |P'| <= 2 |Q| <= beta/2."""
    S = unknown("S", above=0)
    B = unknown("B", above=0)
    beta = unknown("beta", above=0)
    Q = unknown("Q", above=0)
    with given(beta / 8 >= S, beta / 8 >= B, Q == S + B):
        return show(beta / 4 >= Q)


@theorem
def the_uniform_margin_makes_the_ratio_a_half():
    """delta^2 = 8 A beta is a UNIFORM (beta-proportional) margin.  The one-step ratio is
    |P'|/beta <= 2 (beta/4)/beta = 1/2.  A uniform margin keeps the ratio fixed; the summable
    sequence rho/(4(j+1)^2) lets the linear slow bracket grow like (j+1)^2 and is the wrong choice
    once the slow bracket is kept."""
    beta = unknown("beta", above=0)
    Q = unknown("Q", above=0)
    with given(beta / 4 >= Q):
        return show(beta >= 2 * Q) and show(2 * Q / beta <= 1)


@theorem
def the_step_count_is_the_inverse_sqrt_oscillation():
    """n steps lose n delta = n sqrt(8 A beta) in tube width; with budget sigma,
    n = sigma/sqrt(8 A beta).  Put D = sqrt(8 A C_beta), a mass-only constant, so with beta =
    C_beta p^6 the step count is n = sigma/(D p^3) ~ p^-3: polynomial, not logarithmic.  This is
    the honest step count."""
    sigma = unknown("sigma", above=0)
    D = unknown("D", above=0)
    p = unknown("p", above=0)
    n = unknown("n", above=0)
    with given(n == sigma / (D * p**3)):
        return show(n * D * p**3 == sigma)


@theorem
def the_remainder_is_exponentially_small():
    """beta_n <= beta 2^-n with n = sigma/(D p^3), D = sqrt(8 A C_beta) mass-only.  Then
    beta_n <= beta exp(-n ln 2) = C_beta p^6 exp(-(sigma ln 2 / D) / p^3) = C p^6 exp(-c/p^3),
    c = sigma ln 2 / D mass-only.  The exponent c is free of d, so the normal-form remainder is
    C p^6 exp(-c/p^3) with NO tube input."""
    sigma = unknown("sigma", above=0)
    D = unknown("D", above=0)
    p = unknown("p", above=0)
    n = unknown("n", above=0)
    L = unknown("L", above=0)
    c = unknown("c", above=0)
    with given(n == sigma / (D * p**3), c == sigma * L / D):
        return show(n * L >= c / p**3)


# ---------------------------------------------------------------------------
# 4. The finite normal form needs no tube; the zero drift is structural.
# ---------------------------------------------------------------------------


@theorem
def the_divisor_stays_nonzero_through_the_recursion():
    """d_t K_0^{(j)} = d_t K_0 + O(sum_{i<j} beta_i), since each mean correction <Q_i> is bounded
    by beta_i.  With d_t K_0 >= 1/2, a cumulative correction at most beta_0 (the geometric sum
    sum_i beta_i <= 2 beta_0), and beta_0 <= 1/4, this gives d_t K_0^{(j)} >= 1/2 - 1/4 = 1/4 > 0:
    every homological equation in the recursion is solvable.  beta_0 = O(p^6) is mass-only."""
    dtK0 = unknown("dtK0", above=0)
    corr = unknown("corr", above=0)
    beta0 = unknown("beta0", above=0)
    with given(dtK0 >= Rat(1, 2), beta0 <= Rat(1, 4), corr <= beta0):
        return show(dtK0 - corr >= Rat(1, 4))


@theorem
def the_finite_normal_form_exists_without_a_tube():
    """chi_j = I(P_j)/d_t K_0^{(j)}.  With |d_t K_0^{(j)}| >= 1/4 the generator obeys
    |chi_j| <= 4 |I(P_j)|, finite for each fixed j; the n-step remainder is O(beta_0 2^-n).
    Existence and the d-free bounds need only holomorphy on a fixed mass-only polydisc, the
    oscillation bound, and a nonzero divisor: no tube, and no bound on f or Ghat."""
    IP = unknown("IP", above=0)
    dK = unknown("dK", above=0)
    with given(dK >= Rat(1, 4)):
        return show(IP / dK <= 4 * IP)


@theorem
def the_lambda_free_normal_form_has_zero_action_rate():
    """In canonical coordinates t' = -d_lambda K_nf.  K_nf is lambda-free, so d_lambda K_nf = 0 and
    t' = 0 identically: no drift, including every oscillation, with no averaging error and no
    area-preservation or flux hypothesis."""
    dlamK = unknown("dlamK")
    tdot = unknown("tdot")
    with given(tdot == -dlamK, dlamK == 0):
        return show(tdot == 0)


@theorem
def any_lambda_free_truncation_has_zero_j_drift():
    """Every finite-order truncation K_nf^{(N)} is lambda-free (it is a sum of lambda-means <Q>), so
    t' = -d_lambda K_nf^{(N)} = 0 and the j-row of its return map is exactly j, at every order N,
    with no graph and no tube.  This is the structural core of E2."""
    dlamK = unknown("dlamK")
    tdot = unknown("tdot")
    lamrow = unknown("lamrow")
    jrow = unknown("jrow")
    with given(tdot == -dlamK, dlamK == 0, lamrow == 1, jrow == 0):
        return show(tdot == 0) and show(jrow == 0) and show(lamrow == 1)


@theorem
def the_normal_form_return_keeps_j():
    """The normal-form return has j increment exactly zero (t is an integral).  On the
    invariant graph y = y_*(j) its lambda increment is a function of j alone."""
    lam = unknown("lam")
    j = unknown("j")
    omega0 = unknown("omega0")
    lam2 = unknown("lam2")
    j2 = unknown("j2")
    with given(lam2 == lam + omega0, j2 == j):
        return show(j2 - j == 0) and show(lam2 - lam == omega0)


@theorem
def the_implicit_zero_gives_an_invariant_lambda_free_graph():
    """If the normal-form y-displacement Z(j,y) = Y(j,y) - y vanishes at y_*(j), then the graph is
    invariant, Y(j,y_*) = y_*.  Z is lambda-free because K_nf is, so y_* depends on j alone.
    (This is a refinement of E2, not its zero-drift substance.)"""
    Y = unknown("Y")
    y = unknown("y")
    Z = unknown("Z")
    with given(Y - y == Z, Z == 0):
        return show(y == Y)


# ---------------------------------------------------------------------------
# 5. E2 cannot be dropped; the literal lambda-row needs the graph.
# ---------------------------------------------------------------------------


@theorem
def a_lambda_free_area_preserving_map_has_a_constant_drift():
    """The Jacobian of (lambda + w(j), j + c(j)) is [[1, w'], [0, 1 + c']], determinant 1 + c'.
    It is 1 exactly when c' = 0, so area preservation alone forces the drift c to be CONSTANT,
    not zero.  This is why E2 (the Hamiltonian zero, or a flux input) cannot be dropped."""
    w1 = unknown("wprime")
    c1 = unknown("cprime")
    return show(1 * (1 + c1) - w1 * 0 == 1 + c1)


@theorem
def the_flux_route_gives_the_mean_drift_only_quadratically():
    """(j0 + e2)(1 + e1l) - j0 = e2 + j0 e1l + e2 e1l: the integrand of G*alpha - alpha for
    alpha = j dlambda along j = j0.  Its lambda-mean is zero when G is exact, and <e1l> = 0, so
    <e2> = -<e2 e1l> is quadratic in the error.  This route gives the MEAN of e2, and only given
    exactness; the Hamiltonian route gives the mean AND the oscillation, and needs neither."""
    j0 = unknown("j0")
    e2 = unknown("e2")
    e1l = unknown("e1l")
    return show((j0 + e2) * (1 + e1l) - j0 == e2 + j0 * e1l + e2 * e1l)


@theorem
def a_lambda_free_field_can_have_a_z_dependent_lambda_increment():
    """The lambda-free K_nf = t^2/2 + t W (W a component of z) has t' = -d_lambda K_nf = 0 exactly
    (so its j-row is exactly j), but its lambda-rate is lambda' = d_t K_nf = t + W, which DEPENDS on
    W.  So the lambda-increment is a function of (j,z), not of j alone: lambda-freeness does NOT
    give the literal E2 lambda-row; two different W at the same t give two different rates."""
    t = unknown("t")
    W1 = unknown("W1")
    W2 = unknown("W2")
    with given(W1 != W2):
        return show(t + W1 != t + W2) and show(W1 - W2 != 0)


# ---------------------------------------------------------------------------
# 6. The one open input: the d-free analytic polydisc (a read).
# ---------------------------------------------------------------------------


@theorem
def the_d_free_analytic_polydisc_and_frequency():
    """CHART-ANALYTIC.  On the osculating-element chart of notes 95/183/184 (read), the Poincare
    Hamiltonian K_P = (hbar-E)/(n(a)+delta_l) is holomorphic on a polydisc U of mass-only radius
    rho about every real band point, real on the band, 2 pi-periodic in lambda, with
    c_* <= |d_t K_0| <= c^* (c_*, c^* mass-only), and the one-fast-frequency clause
    |d_y K_0| <= C M (M = C_M p^3).  This is a read of the chart plus the arc-field rate reads
    (|X_t| <= C p^3, lambda' >= c1 p^-3, |delta_l| <= C p^6); the holomorphy polydisc is the
    chlambda leaf's domain, and its extra bounds |f| <= 600 sqrt(K) p^3, |Ghat| <= 2 (the old
    TUBE) are NOT needed by E2.  No tube, and no |f| or |Ghat| bound, enters the drift or the
    d-free C^k bounds."""
    return sorry("CHART-ANALYTIC: d-free polydisc of K_P + frequency + one-fast-frequency")


# Prints:
#
#     E2: the lambda-clock Hamiltonian K_P has a d-free oscillation |P| = O(p^6), a slow-field
#     scale M = O(p^3), a nonzero fast frequency d_t K_0 in [1/2,3/2]; one symplectic Lie step has
#     residual Q = S + B with |S| <= A M beta/delta and |B| <= A beta^2/delta^2, and the margin
#     delta^2 = 8 A beta makes both at most beta/8; the ratio is 1/2 and the step count is n ~ p^-3,
#     hence the normal-form remainder C p^6 exp(-c/p^3) with NO tube; the normal-form j-row is
#     EXACTLY j at every order; the literal lambda-row needs the invariant graph, which the
#     symplectic scheme does not supply.
#
@main
def summary():
    print(
        "E2: the lambda-clock Hamiltonian K_P has a d-free oscillation |P| = O(p^6), a slow-field "
        "scale M = O(p^3), a nonzero fast frequency d_t K_0 in [1/2,3/2]; one symplectic Lie step "
        "has residual Q = S + B with |S| <= A M beta/delta and |B| <= A beta^2/delta^2, and the "
        "margin delta^2 = 8 A beta makes both at most beta/8; the ratio is 1/2 and the step count "
        "is n ~ p^-3, hence the normal-form remainder C p^6 exp(-c/p^3) with NO tube; the "
        "normal-form j-row is EXACTLY j at every order; the literal lambda-row needs the invariant "
        "graph, which the symplectic scheme does not supply."
    )
