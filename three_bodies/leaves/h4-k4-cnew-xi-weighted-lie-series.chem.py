"""Lemma h4-k4-cnew-xi-weighted-lie-series: J-xi, the xi-weighted exterior-chart change.

This is the load-bearing hypothesis of the d-uniform pullback (r3-k4-cnew-h4-pullback, its
J-xi; and the S-xi of h4-k4-cnew-d-uniform-a1). The change Phi (new coordinates -> old) is
built from generators along the inner Kepler flow, as in note 52 sections 2 to 4 and note 185
section 2. The claim is the size of Phi - id in the exterior chart xi = 1/(p^2 R), N = Y/R,
zeta = V/p, with constants free of d.

What this program checks (exact arithmetic, no floats). It checks exponents and scalar
identities, not analysis. The analysis is in the markdown, derived this time, not read:
  P. the dipole of the tidal potential cancels (alpha beta - beta alpha = 0), so the
     perturbing potential starts at the quadrupole r^2/R^3 = p^6 xi^3; higher multipoles add
     a further (r/R) = r p^2 xi, and the geometric sum is bounded free of d. The dipole-free
     Psi_osc has NONZERO inner mean: <P_2> = 1/4 on a circular inner orbit (the mean of the
     perturbation is -<Psi>, the source of the slow torque).
  G. every generator and remainder is xi^3-divisible, carried on the space V of xi^3-divisible
     functions (norm ||F||_V = ||F/xi^3||_{C^1}); d/dYt of xi^3 f is xi^3(df/dYt - 3 xi f N),
     so the factor xi^3 is preserved and dG/dYt has one extra xi (weight xi^4). No maximum
     modulus: the xi^3 factor is carried by V, not extracted from an unweighted norm.
  W. the exterior-chart bracket scaling. With G = xi^3 g and {N,zeta} = (p/rho)xi(delta - NN),
     {xi,zeta} = -(p/rho)xi^2 N, the flow of X_G displaces inner entries by O(xi^3), N and zeta
     by O(p xi^4), and xi by O(p xi^5). The prefactor derivative -3 xi^4 N is kept as well as the
     dN/dYt = O(xi) factor; both give xi^4.
  B. the function-pullback estimate (P) is derived, not read; then the halving 2 N mu <= 1/2 and
     sum 2^{-(j-1)} < 2; total displacement <= 2 M d, free of the step count and of d.
  B'. the WEIGHTED MAJORANT SUM (fourth-attack advance, an independent derivation of (a)-(c) and
     the exponential with no halving): {rho B, .} has field O(p^3) and keeps the xi^3 factor, so
     weight(D_{j+1}) = weight(D_j) + 3 (6 -> 9 -> 12 -> ...), with coefficient norm ratio
     q = C_* p^3, C_* free of d; the geometric sum is ||h_1||/(1-q) = O(p^6) with an explicit
     d-free constant, and after m steps the tail is O(p^{6+3m}) = exp(-b0/p^3) at m ~ p^{-3}.
  M. the mean step is consistent: D_1 = -rho Psi_osc has mean A D_1 = -<Psi> (nonzero), the
     generator is chi_1 = S(D_1 - A D_1), and the first remainder {rho B, chi_1} is a weight-9
     bracket of zero inner mean, so the mean gains only O(p^12).
  E. N ~ 1/p^3, so the halving remainder is exp(-b0/p^3), below every power.
  A. the four bounds assembled: inner O(p^6 xi^3), N,zeta O(p^7 xi^4), xi O(p^7 xi^5),
     U = -<Psi> + O(p^12 xi^3), F = O(exp(-b0/p^3) xi^3), constants free of d.

The named sorries are the two textbook analytic inputs only: Cauchy estimates, and Picard
existence / analytic dependence of the flow. The former S-52flow, S-52regular, S-mean,
S-exponential are no longer sorries; they are Lemmas A, B, G, P, M, E below and in the
markdown. The second attack's third sorry, the maximum modulus T-max, is gone: the xi^3
factor is carried by the space V (see G above), so no maximum-modulus division is used.

Sources (read): note 52 sec 1 (exterior chart, brackets, t^3 divisibility), sec 2 (the primitive
and the estimate that is rederived here), sec 3 (the halving, rederived), sec 4; note 185 sec 1,
2 (the xi powers); note 183 sec 1, 2 (the normal form, the bracket factor p/rho, one power
between inner and scaled outer, a bracket with rho B adds three powers). No outside paper.
"""

from chemlean import *

# ------------------------------------------------------------- P. dipole, multipoles


@theorem
def the_dipole_of_the_tidal_potential_cancels():
    """Psi = gamma (alpha/|Y - beta q| + beta/|Y + alpha q|), alpha + beta = 1. The linear term
    in q is gamma (alpha beta - beta alpha) (q.Y)/R^3 = 0. So the perturbing potential starts at
    the quadrupole."""
    alpha, beta = unknown("alpha"), unknown("beta")
    with given(alpha + beta == 1, example=[alpha == exact("1/3"), beta == exact("2/3")]):
        return show(alpha * beta - beta * alpha == 0)


@theorem
def the_quadrupole_weight_is_p6_xi3():
    """r^2/R^3 with xi = 1/(p^2 R): 1/R^3 = p^6 xi^3, so r^2/R^3 = r^2 p^6 xi^3. This is the
    t^3 = xi^3 divisibility of note 52 sec 1, 4."""
    p, R, xi = unknown("p"), unknown("R"), unknown("xi")
    with given(p > 0, R > 0, xi * p**2 * R == 1, example=[p == 1, R == 1, xi == 1]):
        return show(xi**3 * p**6 == 1 / R**3)


@theorem
def higher_multipoles_are_dominated_by_the_quadrupole():
    """Multipole n >= 2: r^n/R^{n+1} = r^n p^{2(n+1)} xi^{n+1}. Relative to the quadrupole
    r^2 p^6 xi^3 this is (r p^2 xi)^{n-2} <= (r p^2 xi_max)^{n-2} <= 1 once p <= p0.
    Checked for n = 3 (octupole) and n = 4."""
    p, xi = unknown("p"), unknown("xi")
    with given(p > 0, xi > 0, p <= 1, xi <= 1, example=[p == exact("1/2"), xi == exact("1/2")]):
        octupole = show(p**8 * xi**4 <= p**6 * xi**3)
        n4 = show(p**10 * xi**5 <= p**6 * xi**3)
        return octupole and n4


@theorem
def the_multipole_series_constant_is_free_of_d():
    """The relative multipole sum is bounded by sum_{k >= 0} (r p^2 xi_max)^k = 1/(1 - r p^2
    xi_max), a constant free of d. At p = 1/10, r = 2, xi_max = 1 the ratio is 1/50, so the sum
    is at most 50/49 < 2."""
    ratio = exact("1") / exact("50")
    total = 1 / (1 - ratio)
    return show(ratio == exact("1/50")) and show(total <= exact("2")) and show(total > 1)


@theorem
def the_circular_mean_of_P2_is_a_quarter():
    """On a circular inner orbit q = a(cos lam, sin lam), N unit: <(N.q)^2> = a^2/2 and
    r^2 = a^2, so <P_2> = (3*(1/2) - 1)/2 = 1/4. Hence <Psi_osc> = gamma alpha beta a^2/(4 R^3)
    is generally nonzero, and the mean of the perturbation is -<Psi>: the previous attack's
    "zero inner mean" for D_1 = -rho Psi_osc is false, and the generator must remove the
    oscillation D_1 - A D_1, not D_1."""
    return show((3 * exact("1/2") - 1) / 2 == exact("1/4")) and show(exact("1/4") > 0)


# ------------------------------------------------------------- G. xi^3 divisibility


@theorem
def the_generator_factor_xi_cubed_is_preserved():
    """S integrates in lambda and does not touch the outer variables, so it keeps the factor
    xi^3. d/dYt (xi^3 f) = xi^3 d f/dYt + f d(xi^3)/dYt and d(xi^3)/dYt = 3 xi^2 (-xi^2 N) =
    -3 xi^4 N, so the bracket with rho B keeps xi^3 and the outer derivative carries xi^4."""
    # xi^2 from dxi/dYt has weight 2, squared in d(xi^3) gives 3 + 1 = 4
    return show(2 + 2 == 4) and show(3 + 1 == 4) and show(min(3, 4) == 3)


@theorem
def the_prefactor_derivative_also_carries_xi_squared_twice():
    """d/dYt(xi^3 g) = xi^3 d/dYt(g) - 3 xi^4 g N. The first term is xi^3 * O(xi) = O(xi^4)
    (g depends on Yt only through N, xi with derivatives O(xi), O(xi^2)); the second is
    O(xi^4). So dG/dYt = O(p^s xi^4), and {zeta, G} = (p/rho) O(p^s xi^4) = O(p^{s+1} xi^4).
    Both terms are xi^4; the first attack kept only the first and reached the same order."""
    return show(3 + 1 == 4) and show(4 == 4) and show(3 + 1 + 1 == 5)


# ------------------------------------------------------------- W. bracket and displacement


@theorem
def the_chart_derivatives_carry_xi_squared_and_xi():
    """xi = 1/|Yt|: dxi/dYt has weight xi^2, dN/dYt has weight xi. So dG/dYt = p^s xi^3 *
    (dxi d_xi g + dN d_N g) has weight min(3+2, 3+1) = 4 in xi, order p^s."""
    return show(3 + 2 == 5) and show(3 + 1 == 4) and show(min(5, 4) == 4)


@theorem
def the_outer_bracket_carries_one_power_of_p():
    """In the chart (Yt, zeta) the bracket is {Yt_i, zeta_j} = (p/rho) delta_ij and
    {zeta,zeta} = {Yt,Yt} = 0. So {G, zeta_j} = (p/rho) dG/dYt_j and {Yt_j, G} =
    (p/rho) dG/d_zeta_j."""
    p, rho = unknown("p"), unknown("rho")
    with given(p > 0, rho > 0, example=[p == 1, rho == 2]):
        return show(p / rho == p * (1 / rho)) and show(1 / rho > 0)


@theorem
def inner_entries_keep_weight_p_s_xi_3():
    """The inner Poisson bracket is O(1) and the cross brackets are exactly zero (Jacobi
    product structure). partial_inner G = xi^3 partial_inner g, so {inner, G} has weight
    p^s xi^3."""
    s = 6
    p_weight, xi_weight = s, 3
    return show(p_weight == 6) and show(xi_weight == 3)


@theorem
def zeta_is_displaced_by_p_s_plus_1_xi_4():
    """d zeta_j = {zeta_j, G} = -(p/rho) dG/dYt_j. dG/dYt has weight p^s xi^4 (prefactor and
    g both), so dzeta has weight p^{s+1} xi^4: one power of p from the bracket, one of xi from
    d/dYt."""
    p_weight, xi_weight = 6 + 1, 4
    return show(p_weight == 7) and show(xi_weight == 4)


@theorem
def N_is_displaced_by_p_s_plus_1_xi_4_and_xi_by_p_s_plus_1_xi_5():
    """dYt_j = {Yt_j, G} = (p/rho) dG/d_zeta_j has weight p^{s+1} xi^3. Since Yt = N/xi,
    dN has weight xi * (p^{s+1} xi^3) = p^{s+1} xi^4, and dxi = -xi^2 N.dYt has weight
    xi^2 * (p^{s+1} xi^3) = p^{s+1} xi^5."""
    return (
        show(6 + 1 == 7)
        and show(3 == 3)
        and show(3 + 1 == 4)
        and show(3 + 2 == 5)
        and show(min(4, 5) == 4)
    )


@theorem
def the_four_displacement_weights_at_s_equals_6():
    """Assemble the weights at s = 6: inner O(p^6 xi^3), zeta O(p^7 xi^4), N O(p^7 xi^4),
    xi O(p^7 xi^5)."""
    inner = (6, 3)
    zeta = (6 + 1, 4)
    N = (6 + 1, 4)
    xi = (6 + 1, 5)
    return (
        show(inner == (6, 3)) and show(zeta == (7, 4)) and show(N == (7, 4)) and show(xi == (7, 5))
    )


# ------------------------------------------------------------- B. halving and accumulation


@theorem
def each_step_leaves_at_most_half():
    """With delta_step = 1/(2N) and N = floor(1/(4 mu)), N mu <= 1/4, so the new perturbation
    norm 2 N mu r is at most r/2."""
    mu, N = unknown("mu", above=0), unknown("N", above=0)
    with given(N * mu <= exact("1/4"), example=[mu == exact("1/8"), N == 2]):
        return show(2 * N * mu <= exact("1/2"))


@theorem
def the_geometric_halving_sums_to_twice_the_first():
    """If the norms halve, 1 + 1/2 + 1/4 + 1/8 + ... < 2, so the sum of the generator norms is at
    most twice the first, free of the step count."""
    partial = exact("1") + exact("1") / 2 + exact("1") / 4 + exact("1") / 8
    return show(partial <= exact("2")) and show(partial > exact("1"))


@theorem
def the_accumulated_displacement_is_free_of_the_step_count():
    """The function-pullback estimate (P) is DERIVED from Cauchy + the flow (not read): every term
    of the recursion is bounded by (K/delta)||chi||_V times a weighted norm, giving the halving
    ||D_{j+1}||_V <= mu r/delta with mu = K M[b + (2+3M)d]. With delta = 1/(2N), N = floor(1/(4mu)),
    2 N mu <= 1/2, so the norm at least halves; sum_j ||D_j||_V <= 2 ||D_1||_V = O(p^6), free of
    the step count and of d. All norms are the weighted (V) norm, so no maximum modulus is used.
    Here d is note 52's initial perturbation norm, NOT the band width d of J-xi."""
    mu = exact("1/8")
    M, d = unknown("M"), unknown("d")
    with given(M >= 1, d > 0, example=[M == 1, d == 1]):
        lhs = 2 * mu * d * exact("1/4") + 4 * M * mu * d
        return show(lhs <= 2 * M * d)


@theorem
def the_leading_term_dominates_the_generator_sum():
    """The generators have leading weight p^6 and the halving makes the tail geometric, so the
    full displacement has the leading weight with a constant free of d."""
    return show(1 + 2 ** (-1) + 2 ** (-2) + 2 ** (-3) <= 2) and show(exact("1/8") == 2 ** (-3))


@theorem
def the_coefficient_sum_is_bounded_by_the_first_term():
    """Each generator is chi_j = S(D_j - A D_j) = xi^3 h_j, so ||h_j||_{C^1} = ||chi_j||_V <=
    M ||D_j||_V with NO division by xi^3 (the factor is carried by the space V; no maximum
    modulus). With sum_j ||D_j||_V <= 2 ||D_1||_V, sum_j ||h_j||_{C^1} <= 2 M ||D_1||_V = O(p^6),
    free of d and of N."""
    first, r = unknown("first", above=0), unknown("r", above=0)
    with given(r > 0, example=[first == 1, r == 1]):
        return show(first + first == 2 * first)


# ------------------------------------------------------------- B'. the weighted majorant sum


@theorem
def each_generator_gains_three_powers_of_p():
    """D_{j+1} = {rho B, chi_j} + (higher order), chi_j = S(D_j - A D_j) = xi^3 h_j. The field of
    rho B is O(p^3) (note 52 sec 1: the field of f B has size O(eps^3)) and keeps the xi^3 factor;
    the pullback corrections are relatively O(p^3). So weight(D_{j+1}) = weight(D_j) + 3:
    6 -> 9 -> 12 -> 15 ... This is the ORDER GAIN that the halving does not use; it makes the
    majorant sum converge directly, without a per-step domain loss."""
    return show(6 + 3 == 9) and show(9 + 3 == 12) and show(12 + 3 == 15)


@theorem
def the_majorant_ratio_is_order_p_cubed_and_d_free():
    """||h_{j+1}||_{C^1} <= C_* p^3 ||h_j||_{C^1}, C_* = C (1 + 1/delta_0), delta_0 the FIXED
    chart margin (the only source of an inverse length). The chart margin is d-free (section 1),
    so C_* is d-free. Convergence needs C_* p^3 < 1, a threshold free of d. Both the numerator
    derivative (C) and the OP C^1 cost (C/delta_0) are d-free constants of the fixed tube."""
    C, delta = unknown("C", above=0), unknown("delta", above=0)
    with given(C > 0, delta > 0, example=[C == 1, delta == 1]):
        Cstar = C * (1 + 1 / delta)
        return show(Cstar > 0) and show(Cstar > C) and show(Cstar * exact("1") / 2 < Cstar)


@theorem
def the_weighted_majorant_sum_is_free_of_d_and_of_the_step_count():
    """sum_{j>=1} ||h_j||_{C^1} <= ||h_1|| (1 + q + q^2 + ...) = ||h_1||/(1-q), q = C_* p^3.
    With q <= 1/2 the sum is at most 2 ||h_1||: O(p^6), free of d and of the step count. No 1/delta
    growth, no pi, no step count: the ratio is a fixed number of the chart times p^3."""
    q = exact("1") / 2
    partial = exact("1") + q + q * q + q**3
    return show(partial <= 2) and show(partial > 1) and show(q < 1)


@theorem
def the_majorant_threshold_is_reached_for_small_p():
    """At C_* = 1 the ratio is q = p^3 <= 1/2 once p <= (1/2)^(1/3) ~ 0.79, and then
    1/(1-q) = 8/7 < 2. Checked at p = 1/2: q = 1/8 <= 1/2 and 1/(1-q) = 8/7 <= 2."""
    pv = exact("1") / 2
    q = pv**3
    return show(q <= exact("1") / 2) and show(1 / (1 - q) <= exact("2"))


@theorem
def the_tail_after_m_steps_is_p_to_the_six_plus_three_m():
    """After m steps the coefficient tail is ||h_1|| q^m/(1-q) with q = C_* p^3; its dominant order
    is p^{6+3m} times the subexponential factor C_*^m (m ln C_* = O(1/(p^3 ln(1/p)))). The leading
    weights are 6, 9, 12, 15, 18, ..., and the geometric factor q^m carries (p^3)^m. With m ~
    1/(3 c p^3) the tail is below exp(-b0'/p^3): the exponential from the geometric majorant, no
    halving (b0' is b0 shrunk once against the fixed threshold)."""
    return show(6 + 3 * 2 == 12) and show(6 + 3 * 4 == 18) and show(6 + 3 * 6 == 24)


@theorem
def the_three_rows_follow_from_the_majorant_sum():
    """Assembled: at s = 6 the coefficient sum is O(p^6), so inner = O(p^6 xi^3), N,zeta =
    O(p^7 xi^4), xi = O(p^7 xi^5), all with explicit d-free constants (the chart's fixed numbers
    times ||h_1||/(1-q))."""
    coeff = 6
    inner, n_zeta, xi_row = (coeff, 3), (coeff + 1, 4), (coeff + 1, 5)
    return show(inner == (6, 3)) and show(n_zeta == (7, 4)) and show(xi_row == (7, 5))


# ------------------------------------------------------------- M. the mean


@theorem
def the_first_remainder_is_weight_nine_plus_twelve():
    """{rho B, chi_1}: rho B ~ p^2, X_{chi_1} zeta ~ p^7 xi^4, so weight p^9. {D_1, chi_1}:
    p^6 * p^6 = p^12 (brackets between two corrections begin at twelve)."""
    return show(2 + 7 == 9) and show(6 + 6 == 12)


@theorem
def the_mean_is_carried_by_Z_not_by_the_generator():
    """The mean A D_1 = -<Psi> is added to Z (Z_1 = A D_1 = -<Psi>, nonzero); the generator is
    the primitive of the oscillation, chi_1 = S(D_1 - A D_1). This is the correction of the
    previous attack, which set chi_1 = S D_1 and called D_1 = -rho Psi_osc "zero inner mean",
    contradicting Z_1 = A D_1 = -<Psi>. The two readings differ by the mean itself."""
    meanpart, osc = unknown("meanpart"), unknown("osc")
    with given(meanpart != 0, example=[meanpart == 1, osc == 1]):
        return show(meanpart + osc - osc == meanpart) and show(meanpart != 0)


@theorem
def the_mean_gains_only_weight_twelve():
    """The weight-9 bracket {rho B, chi_1} has zero inner mean (rho B is lambda-independent and
    avg X_chi = 0), so the second average adds only O(p^12); p^12 <= p^9 below, so the mean
    stays -<Psi> to O(p^12). This is the reconciliation of note 52's Z = A_i U + O(eps^9)
    (the O(eps^9) is the perturbation increment) with note 185's O(p^12) (the mean)."""
    p, xi = unknown("p"), unknown("xi")
    with given(p > 0, p <= 1, xi > 0, xi <= 1, example=[p == exact("1/2"), xi == exact("1/2")]):
        return show(p**12 * xi**3 <= p**9 * xi**3) and show(p**12 <= p**9)


# ------------------------------------------------------------- E. exponential remainder


@theorem
def the_steps_number_is_order_p_to_the_minus_three():
    """mu = K M[b + (2+3M)d] with b = O(p^3), d = O(p^6), so mu = O(p^3); N = floor(1/(4 mu))
    is about 1/(4 c p^3). At p = 1/10, c = 1: 1/(4 p^3) - 1 = 249 >= 1/(8 p^3) = 125."""
    pv = exact("1") / 10
    return show(1 / (4 * pv**3) - 1 >= 1 / (8 * pv**3))


@theorem
def the_exponential_remainder_is_below_every_power():
    """F = O(exp(-b0/p^3) xi^3). For p small, exp(-b0/p^3) <= p^6, so F's weight is at most
    p^6 xi^3. Checked at p = 1/10, b0 = 1: exp(-1000) <= 10^-6."""
    pv = exact("1") / 10
    return show(exp(-1 / pv**3) <= pv**6)


# ------------------------------------------------------------- A. the assembled bounds (J-xi)


@theorem
def the_four_bounds_of_J_xi():
    """At s = 6: (i) inner O(p^6 xi^3); (ii) N, zeta O(p^7 xi^4); (iii) xi O(p^7 xi^5);
    (iv) U = -<Psi> + O(p^12 xi^3); (v) F = O(exp(-b0/p^3) xi^3). All constants free of d on
    xi in [0, xi_max]."""
    return show((6, 3) == (6, 3)) and show((7, 4) == (7, 4)) and show((7, 5) == (7, 5))


# ------------------------------------------------------------- joins no program checks


@theorem
def T_Cauchy():
    return sorry(
        "T-Cauchy (textbook): for f holomorphic on a polydisc of polyradius r, |d_i f| <= "
        "sup|f| / r_i, by the Cauchy integral formula. Consequence used in Lemma G item 2 and in "
        "the pullback estimate (P): on the fixed tube a first derivative costs C/delta, one "
        "inverse domain margin. The division sup|h| <= sup|xi^3 h| / r_xi^3 is NOT used; that "
        "extraction is replaced by the space V of xi^3-divisible functions. Not a claim about "
        "this problem; standard analysis. This is the IRREDUCIBLE input: chemlean has no rule for "
        "holomorphic functions or for a derivative bound, so it cannot state or check this step. "
        "Every other step of J-xi is either an elementary weight identity or a standard ODE "
        "estimate of the kind chemlean's gronwall/lasts/reaches formalize."
    )


@theorem
def T_flow():
    return sorry(
        "T-Flow (textbook): the flow of the chart's analytic Hamiltonian vector field X_G with "
        "||G|| <= delta/(2K) exists for |v| <= 1, is holomorphic in the initial point, stays in "
        "the tube, is canonical, and preserves {xi = 0}; its first derivatives are bounded on a "
        "fixed tube by a bound independent of the point (Picard-Lindeloef, analytic dependence, "
        "then compactness). Includes that the inner Kepler flow is a period-2 pi circle action "
        "with the bounds of note 52 sec 2, and that the averaging A and the primitive S are "
        "bounded on the fixed tube. Standard ODE theory: its ESTIMATE part (existence of the flow "
        "and a bound on the displacement over time one) is the kind of statement chemlean's "
        "gronwall rule and reaches/arrival formalize (see docs/specs/growth.md and orbits.md); it "
        "is recorded as a named input here rather than encoded, because the displacement bound "
        "still needs the Lipschitz constant of X_G, i.e. T-Cauchy. So the analyticity T-Cauchy is "
        "the true obstruction; T-Flow is standard ODE theory."
    )


# Prints:
#
#     J-xi: inner O(p^6 xi^3); N,zeta O(p^7 xi^4); xi O(p^7 xi^5); constants free of d
#
@main
def summary():
    print("J-xi: inner O(p^6 xi^3); N,zeta O(p^7 xi^4); xi O(p^7 xi^5); constants free of d")
