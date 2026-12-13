"""Scalar and algebraic checks for h4-k2-graph-nf-ham-zero-drift (E2).

E2 asks for a symplectic (Lie-series) normal form of the lambda-clock Hamiltonian whose return
map has no action drift: the averaged normal-form field has no j-component.  This program checks
the algebra of the argument in the .md beside it and the exponent arithmetic.  It does NOT prove
holomorphy, Cauchy estimates or flow estimates; it does NOT use a float run as proof.

The structure checked here:

  * the stated Hamiltonian K_raw = (hbar-E) f/(1+delta_l/n) equals the Poincare Hamiltonian
    K_P = (hbar-E)/(n+delta_l) times the lambda-free factor G/R^2  (section 3 of the .md);
  * on the shell {hbar=E}, d_t K_P = 1 and grad K_P = grad hbar/g, so the lambda-clock field is
    X_{K_P} restricted to the shell (the clock identity, section 4);
  * THE FIX: the oscillation of K_P is SIXTH order, |d_lambda K_P| <= C_1 p^6 and |P| <= C p^6,
    from the reduced equations alone -- |X_t| <= C p^3, lambda' >= c1 p^-3, and the exact identity
    d_lambda hbar = -clock X_t -- with NO tube (section 5a);
  * the fast frequency d_t K_0 lies in [1/2,3/2], also tube-free (section 5b);
  * one Lie step cancels the whole oscillation; the summable shrinking gives the geometric gain
    and the uniform-in-n bounds, whose only tube use is the every-step smallness (section 6);
  * the finite normal form exists on a fixed mass-only polydisc from the sixth-order gamma alone
    (Lemma 6.1), and a lambda-free Hamiltonian has t'=0 EXACTLY, at every finite order (section 7);
  * E2 cannot be dropped: a lambda-free area-preserving map may carry a nonzero constant drift; and
    lambda-freeness does NOT give the literal lambda-row (a lambda-free field can have a
    z-dependent lambda-increment), which needs the invariant graph (section 8).

The one open input is the d-free tube TUBE (= CH-lambda), needed only for the uniform-in-n bounds
(Theorem A), NOT for the zero drift.  It is the single `sorry` below.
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
def the_G_over_R2_factor_degenerates_at_apocentre():
    """G/R^2 = f n = K^2 u^2/G^3.  With G <= 2 sqrt(K)/p and u >= c d at apocentre,
    f n >= sqrt(K) c^2 d^2 p^3/8: the absolute frequency hypothesis 1/2 <= d_t K_raw <= 3/2
    is false for K_raw, so the clean absolute form is the K_P case."""
    K = unknown("K", above=0)
    u = unknown("u", above=0)
    G = unknown("G", above=0)
    p = unknown("p", above=0)
    d = unknown("d", above=0)
    c = unknown("c", above=0)
    sK = unknown("sK", above=0)
    fn = unknown("fn", above=0)
    with given(sK**2 == K, 2 * sK / p >= G, u >= c * d, fn == K**2 * u**2 / G**3):
        return show(fn >= sK * c**2 * d**2 * p**3 / 8)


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
# 2. THE FIX: the oscillation is sixth order, from the reduced equations, no tube.
# ---------------------------------------------------------------------------


@theorem
def the_action_row_of_hbar_is_sixth_order():
    """The t-rows are the rates of t: the chi-clock field has X_t = dt/dchi, the physical field has
    X_hbar^t = dt/ds = {t,hbar} = -d_lambda hbar, and X = X_hbar/clock gives X_hbar^t = clock X_t.
    With clock <= ck p^3 (clock = G/R^2 = K^2 u^2/G^3 <= 32 sqrt(K) p^3, from |u| <= 2 and
    G >= sqrt(K)/(2p)) and |X_t| <= Cx p^3, this gives
    |d_lambda hbar| = |clock X_t| <= ck Cx p^6."""
    ck = unknown("ck", above=0)
    Cx = unknown("Cx", above=0)
    p = unknown("p", above=0)
    clock = unknown("clock", above=0)
    Xt = unknown("Xt", above=0)
    dH = unknown("dH", above=0)
    with given(
        clock <= ck * p**3,
        Xt <= Cx * p**3,
        dH == clock * Xt,
    ):
        return show(dH <= ck * Cx * p**6)


@theorem
def x_t_over_lambda_prime_is_sixth_order():
    """The t-row of the lambda-clock field is X_t/lambda' = f Ghat^t.  With |X_t| <= Cx p^3 and
    lambda' >= c1 p^-3 this is at most (Cx/c1) p^6.  This is the row that gives d_lambda P, and it
    is the sharp sixth-order bound: the previous |f| |Ghat| <= 2 C_f p^3 used the WHOLE |Ghat|,
    dominated by the theta row (~1), and was a factor p^3 too weak at the t-row."""
    Cx = unknown("Cx", above=0)
    c1 = unknown("c1", above=0)
    p = unknown("p", above=0)
    Xt = unknown("Xt", above=0)
    lam = unknown("lam", above=0)
    row = unknown("row", above=0)
    with given(
        Xt <= Cx * p**3,
        lam >= c1 / p**3,
        row == Xt / lam,
    ):
        return show(row <= Cx / c1 * p**6)


@theorem
def the_poincare_hamiltonian_oscillation_is_sixth_order():
    """d_lambda K_P = d_lambda hbar/g - (hbar-E) d_lambda g/g^2.  With |d_lambda hbar| <= Ah p^6,
    |hbar-E| <= C2 rho, |d_lambda delta_l| <= Ad p^6 (g = n(a)+delta_l, and n(a) is lambda-free, so
    d_lambda g = d_lambda delta_l) and |g| >= 1/2, this is at most (2 Ah + 4 C2 rho Ad) p^6."""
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
        g >= Rat(1, 2),
        dKP <= dH / g + hb * dd / g**2,
    ):
        return show(dKP <= (2 * Ah + 4 * C2 * rho * Ad) * p**6)


@theorem
def the_reciprocal_of_the_divisor_is_at_most_two():
    """g = n(a) + delta_l >= 1/2 on the polydisc (Lemma 4.5), so 1/g <= 2 and 1/g^2 <= 4.  These are
    the two division facts the sixth-order oscillation step uses; no tube datum enters."""
    g = unknown("g", above=0)
    with given(g >= Rat(1, 2)):
        return show(1 / g <= 2) and show(1 / g**2 <= 4)


@theorem
def the_periodic_primitive_is_at_most_pi_over_two():
    """For a 2 pi-periodic h with mean zero, I h = (1/2pi) int (s-pi) h(lambda+s) ds obeys
    |I h| <= (pi/2) sup|h| (sharp constant).  With pi < 22/7 this gives pi/2 < 11/7 < 2, so the
    oscillation is at most 2 sup|d_lambda P|."""
    return show(Rat(22, 7) / 2 < 2)


@theorem
def the_oscillation_is_sixth_order_without_a_tube():
    """P = K_P - <K_P> has mean zero and d_lambda P = d_lambda K_P, so P = I(d_lambda P) and
    |P| <= (pi/2) sup|d_lambda P| <= (pi/2) C1 p^6 <= 2 C1 p^6.  Hence there is a mass-only p_1
    with gamma := sup|P| <= 2 C1 p^6 <= 1/8 for p < p_1: the smallness Lemma 6.1
    needs, with NO tube."""
    C1 = unknown("C1", above=0)
    p = unknown("p", above=0)
    dP = unknown("dP", above=0)
    P = unknown("P", above=0)
    with given(
        dP <= C1 * p**6,
        Rat(2) * dP >= P,
    ):
        return show(2 * C1 * p**6 >= P)


@theorem
def the_frequency_of_K_0_is_between_a_half_and_three_halves():
    """d_t K_P = d_t hbar/g - (hbar-E) d_t g/g^2 = 1 + O(hbar-E), so
    d_t K_0 = 1 + O(rho)
    lies in [1/2, 3/2] for a mass-only small polydisc radius rho.  With |d_t K_0 - 1| <= 1/2,
    1/d_t K_0 <= 2 and d_t K_0 >= 1/2.  No TUBE datum is used."""
    dtK0 = unknown("dtK0", above=0)
    with given(dtK0 >= Rat(1, 2), dtK0 <= Rat(3, 2)):
        return show(1 / dtK0 <= 2) and show(dtK0 >= Rat(1, 2))


@theorem
def the_unit_frequency_has_no_resonant_mode():
    """The single fast angle lambda has frequency omega = d_t K_0 in [1/2,3/2].  For every Fourier
    integer k with |k| >= 1 the divisor i k omega is nonzero, since |k omega| >= omega >= 1/2.
    No lambda-mode is resonant, so the homological equation removes the WHOLE oscillation P
    (K_nf = <K> is lambda-free), not only its mean.  No flux/exactness input is needed."""
    k = unknown("k", above=0)
    om = unknown("omega", above=0)
    with given(k >= 1, om >= Rat(1, 2)):
        return show(k * om >= Rat(1, 2))


@theorem
def the_oscillation_of_K_P_is_bounded_by_the_tube_datum():
    """The LOOSER tube bound, kept for comparison.  Using the whole |Ghat| <= 2 gives
    |f Ghat| <= 2 C_f p^3,
    hence |P| <= 4 C_f p^3.  This is a factor p^3 weaker than the sharp sixth-order
    bound above; it is
    what the previous version wrongly used for gamma."""
    Cf = unknown("Cf", above=0)
    p = unknown("p", above=0)
    Gabs = unknown("Gabs", above=0)
    fG = unknown("fG", above=0)
    q = unknown("q", above=0)
    Pmax = unknown("Pmax", above=0)
    with given(
        Gabs <= 2,
        fG <= Cf * p**3 * Gabs,
        Pmax <= q * fG,
        q <= 2,
        example=[Cf == 1, p == 1, Gabs == 2, fG == 2, q == 2, Pmax == 4],
    ):
        return show(Pmax <= 4 * Cf * p**3)


@theorem
def the_slow_gradient_of_the_mean_is_bounded_by_the_tube_datum():
    """The slow rows of X_{K_P}|_{shell} are the slow rows of the lambda clock, f Ghat^w, bounded by
    |f||Ghat| <= 2 C_f p^3.  Those rows are the symplectic gradient of K_P in the slow variables, so
    |grad_slow K_P| <= 2 C_f p^3, and the mean K_0 obeys |d_y K_0| <= 2 C_f p^3.  This one-fast-
    frequency clause uses the same loose tube datum; the drift itself (section 7) does not."""
    Cf = unknown("Cf", above=0)
    p = unknown("p", above=0)
    Gabs = unknown("Gabs", above=0)
    srow = unknown("srow", above=0)
    gK = unknown("gK", above=0)
    dyK0 = unknown("dyK0", above=0)
    with given(
        Gabs <= 2,
        srow <= Cf * p**3 * Gabs,
        gK <= srow,
        dyK0 <= gK,
        example=[Cf == 1, p == 1, Gabs == 2, srow == 2, gK == 2, dyK0 == 2],
    ):
        return show(dyK0 <= 2 * Cf * p**3)


# ---------------------------------------------------------------------------
# 3. One Lie step, the summable shrinking and the geometric gain (uniform bounds).
# ---------------------------------------------------------------------------


@theorem
def the_homological_step_cancels_the_whole_oscillation():
    """With {chi,K_0} = P + S (flow sign chosen so that d_t K_0 d_lambda chi = P) the P term cancels
    exactly and the first surviving term is the slow-bracket residual S.  Unlike a mean-only
    averaging, this cancels every lambda-mode of P, because K_0 is lambda-free and d_t K_0 has no
    zero."""
    K0 = unknown("K0")
    P = unknown("P")
    S = unknown("S")
    XP = unknown("XP")
    hK0 = unknown("hK0")
    with given(hK0 == P + S):
        return show(K0 + P - hK0 + XP == K0 - S + XP)


@theorem
def the_slow_bracket_residual_is_quadratic():
    """|d_y K_0| <= C mu and |D chi| <= C mu/delta give |S| <= C^2 mu^2/delta: the slow brackets are
    second order, not an uncancelled first-order term."""
    C = unknown("C", above=0)
    mu = unknown("mu", above=0)
    delta = unknown("delta", above=0)
    dyK = unknown("dyK", above=0)
    dchi = unknown("dchi", above=0)
    S = unknown("S", above=0)
    with given(dyK <= C * mu, dchi <= C * mu / delta, dyK * dchi >= S):
        return show(C**2 * mu**2 / delta >= S)


@theorem
def the_one_step_residual_is_second_order():
    """|S| <= mu^2/delta, |{chi,P}| <= mu^2/delta^2 and the quadratic remainder <= mu^2/delta^2.
    For delta <= 1 the total is at most 3 mu^2/delta^2."""
    mu = unknown("mu", above=0)
    delta = unknown("delta", above=0)
    with given(delta <= 1):
        return show(mu**2 / delta + mu**2 / delta**2 + mu**2 / delta**2 <= 3 * mu**2 / delta**2)


@theorem
def the_flow_side_condition_keeps_the_taylor_paths_in_the_tube():
    """If A mu/delta^2 <= 1/4 and delta <= 1 then the time-one flow moves by A mu/delta <= delta/4,
    so every Taylor path stays in the intermediate tube."""
    A = unknown("A", above=0)
    mu = unknown("mu", above=0)
    delta = unknown("delta", above=0)
    with given(A * mu / delta**2 <= Rat(1, 4), delta <= 1):
        return show(A * mu / delta <= delta / 4)


@theorem
def the_frequency_correction_is_cubic():
    """|<Q>| <= A mu^2/delta^2 and one Cauchy derivative costs 1/delta, so the drift of the
    frequency is at most A mu^2/delta^3 per step; the frequency stays in [1/2,3/2]."""
    A = unknown("A", above=0)
    mu = unknown("mu", above=0)
    delta = unknown("delta", above=0)
    Qm = unknown("Qm", above=0)
    dQm = unknown("dQm", above=0)
    with given(Qm <= A * mu**2 / delta**2, dQm <= Qm / delta):
        return show(dQm <= A * mu**2 / delta**3)


@theorem
def the_summable_margins_leave_a_fixed_tube():
    """delta_j = rho/(4(j+1)^2).  The first ten terms plus the tail bound sum_{k>10} k^-2 < 1/10
    total below rho/2, so the tube stays wider than rho/2."""
    rho = unknown("rho", above=0)
    return show(
        rho * (sum(Rat(1, 4) / (j + 1) ** 2 for j in range(10)) + Rat(1, 4) * Rat(1, 10)) < rho / 2
    )


@theorem
def the_geometric_recursion_preserves_the_decay():
    """mu_{j+1} <= A mu_j^2/delta_j^2.  With delta_j = rho/(4(j+1)^2) and mu_j = mu m, the
    hypothesis 16 A rho^-2 mu (j+1)^4 m <= q gives mu_{j+1} <= q mu_j."""
    A = unknown("A", above=0)
    rho = unknown("rho", above=0)
    mu = unknown("mu", above=0)
    q = unknown("q", above=0)
    j = unknown("j", above=0)
    muj = unknown("muj", above=0)
    m = unknown("m", above=0)
    with given(muj == mu * m, 16 * A * rho**-2 * mu * (j + 1) ** 4 * m <= q):
        return show(A * muj**2 * 16 * (j + 1) ** 4 / rho**2 <= q * muj)


@theorem
def the_quartic_geometric_peak_is_81_halves():
    """max_{j>=0} (j+1)^4 2^-j is attained at j = 5 and equals 81/2."""
    return show(6**4 * Rat(1, 2) ** 5 == Rat(81, 2))


@theorem
def the_smallness_condition_covers_the_peak():
    """The worst step is j = 5.  mu <= q rho^2/(1296 A) gives 16 A rho^-2 mu (81/2) <= q/2 <= q, so
    the geometric decay holds for every j; the same bound gives the flow side condition."""
    A = unknown("A", above=0)
    rho = unknown("rho", above=0)
    mu = unknown("mu", above=0)
    q = unknown("q", above=0)
    with given(q == Rat(1, 2), mu <= q * rho**2 / (1296 * A)):
        return show(16 * A * rho**-2 * mu * Rat(81, 2) <= q) and show(
            16 * A * rho**-2 * mu * Rat(81, 2) <= Rat(1, 4)
        )


@theorem
def the_chart_derivative_series_converges():
    """The C^k chart sum is mu sum_j q^j (4(j+1)^2/rho)^{k+1}.  For q = 1/2 the ratio test holds
    already at k = 9 from j = 100; the markdown gives the limit."""
    q = Rat(1, 2)
    return show(all(q * Rat(j + 2, j + 1) ** 18 < 1 for j in range(100, 110)))


@theorem
def the_geometric_remainder_has_a_d_free_rate():
    """With n >= kappa/p^3 and q = 1/2, q^n = exp(-n log 2) <= exp(-c0/p^3) for c0 = kappa log2/2.
    The algebraic step n log 2 >= c0/p^3 is checked; q^n = exp(-n log 2) is the definition of the
    exponential.  This is the rate of E1, and it has no d."""
    kappa = unknown("kappa", above=0)
    p = unknown("p", above=0)
    n = unknown("n", above=0)
    L = unknown("L", above=0)
    c0 = unknown("c0", above=0)
    with given(c0 == kappa * L / 2, n >= kappa / p**3):
        return show(n * L >= c0 / p**3)


# ---------------------------------------------------------------------------
# 4. The finite normal form needs no tube; the zero drift is structural.
# ---------------------------------------------------------------------------


@theorem
def the_divisor_stays_nonzero_through_a_finite_recursion():
    """d_t K_0^{(j)} = d_t K_0 + O(gamma^2).  With d_t K_0 >= 1/2, the correction at
    most gamma^2,
    and gamma <= 1/2, this gives d_t K_0^{(j)} >= 1/2 - gamma^2 >= 1/4 > 0: every homological
    equation in the finite recursion is solvable.  gamma <= 1/2 is mass-only (Corollary 5.1' gives
    gamma <= 2 C1 p^6 -> 0 with no tube)."""
    dtK0 = unknown("dtK0", above=0)
    corr = unknown("corr", above=0)
    gamma = unknown("gamma", above=0)
    with given(dtK0 >= Rat(1, 2), gamma <= Rat(1, 2), corr <= gamma**2):
        return show(dtK0 - corr >= Rat(1, 4))


@theorem
def the_finite_normal_form_exists_without_a_tube():
    """chi_j = I(P_j)/d_t K_0^{(j)}.  With |d_t K_0^{(j)}| >= 1/4 the generator obeys
    |chi_j| <= 4 |I(P_j)|, finite for each fixed j; the N-step remainder is O(gamma^(N+1)) with an
    N-dependent constant.  Existence and the d-free bounds for each fixed N need only holomorphy on
    a fixed neighbourhood, the sixth-order gamma, and a nonzero divisor."""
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
    invariant graph
    y = y_*(j) its lambda increment is a function of j alone."""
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
    W.  So the lambda-increment is a function of (j,z), not of j alone:
    lambda-freeness does NOT give
    the literal E2 lambda-row.  Two different W at the same t give two different lambda-rates."""
    t = unknown("t")
    W1 = unknown("W1")
    W2 = unknown("W2")
    with given(W1 != W2):
        return show(t + W1 != t + W2) and show(W1 - W2 != 0)


# ---------------------------------------------------------------------------
# 6. The one open input: the d-free tube (uniform-in-n bounds only).
# ---------------------------------------------------------------------------


@theorem
def the_d_free_tube_and_the_bounds():
    """TUBE (= the chlambda leaf's CH-lambda: CHART-FIELD + IC).  For every d in (0,d0] there is a
    complex tube of mass-only widths around the real band on which f = K^2 u^2/(G^3 n(a)) and
    Ghat = X_x/(1 + delta_l/n) are holomorphic, real on the band, 2 pi-periodic in lambda, with
    |f| <= C_f p^3 and |Ghat| <= 2, C_f and the widths free of d.  Open in the chlambda leaf on
    CHART-FIELD (the explicit reduced field, read) and IC (the true section coordinates).  Needed
    ONLY for the uniform-in-n bounds (Theorem A, the every-step smallness), NOT for the zero drift
    (sections 5a and 7)."""
    return sorry("TUBE: chlambda CH-lambda (CHART-FIELD + IC): d-free tube of f, Ghat")


# Prints:
#
#     E2: the oscillation of the Poincare Hamiltonian is sixth order (|P| <= C p^6) from the
#     reduced equations alone, with NO tube; the fast frequency lies in [1/2,3/2]; the finite
#     symplectic normal form exists on a fixed mass-only polydisc and its j-row is EXACTLY j at
#     every order; the literal lambda-row needs the invariant graph, which the symplectic scheme
#     does not supply.  TUBE is needed only for the uniform-in-n bounds.
#
@main
def summary():
    print(
        "E2: the oscillation of the Poincare Hamiltonian is sixth order (|P| <= C p^6) from "
        "the reduced equations alone, with NO tube; the fast frequency lies in [1/2,3/2]; the "
        "finite symplectic normal form exists on a fixed mass-only polydisc and its j-row is "
        "EXACTLY j at every order; the literal lambda-row needs the invariant graph, which the "
        "symplectic scheme does not supply.  TUBE is needed only for the uniform-in-n bounds."
    )
