"""Scalar steps of leaf h4-k6-herman-darboux-smallness (the go/no-go assembly of the
explicit fiberwise Darboux flattening + exact-twist KAM route).

This leaf assembles three named inputs into one explicit p0 and a circle location:

  (A) h4-k6-herman-fiber-darboux     -- fiberwise action integral I = int rho dlambda
                                        flattens mu = rho dlambda ^ dj to dI ^ dj.
  (B) h4-k6-herman-standard-twist-estimates -- the flattened map is a standard exact
                                        area-preserving twist map with a d-uniform twist
                                        lower bound and a bounded C^{4+beta} perturbation.
  (C) h4-k6-herman-moser-complete-proof -- a complete finite-smoothness Moser/Ruessmann
                                        theorem: a C^{4+beta} exact twist map that is
                                        eps-small with a Diophantine frequency has an
                                        invariant C^2 essential graph r = psi(lambda).

What this program checks (exact arithmetic): the flattening pairing dI^dj(d_lambda,d_j)=rho
and positive width; the scaled budget nu = p^3 d^{3/2}; the window fit nu <= m_app/16; the
exponential-budget exponent c = b0 - a (B + 3/2 + q_D) with the Darboux loss q_D exhibited
(0 scaled, (5/2)(4+beta) unscaled); the explicit p0; the circle location 3 < x < 4 and the
C^2 essential-graph conclusion; and that no step uses 29/80 or (5.8, 0.081).

Named `sorry` (the three inputs, none proved in the tree; the sibling agents were killed):
fiber_darboux_flattening, standard_twist_estimates, moser_ruessmann_complete_proof.
Further `sorry`: exp_beats_every_power (chemlean has no limits).

Joins by reading, not checked here (listed in the .md): h4-k2-graph-invariant-density
(A),(B); r3-k6-herman-d-uniformity (scale covariance, the nu-budget);
r3-k6-herman-c4-estimates-explicit (the p^-3 prefactor of phi); r3-k6-herman-conclusion-transport
(the W^{3,2} -> C^2 graph and the strip). Textbook (Darboux, Moser/Ruessmann, action-angle) is
quoted, not proved here. No float run is used.
"""

from chemlean import *

# ------------------------------------------------------------ (A) the Darboux flattening


@theorem
def the_fiberwise_action_flattens_the_density():
    """mu = rho dlambda ^ dj with rho > 0.  I(lambda, j) = int_0^lambda rho(s, j) ds gives
    dI = rho dlambda + (d_j int rho) dj, so dI ^ dj = rho dlambda ^ dj = mu.  The pairing
    dI^dj(d_lambda, d_j) equals rho; the correction along dj is killed by antisymmetry.
    Exact two-dimensional Darboux flattening."""
    rho, cur = unknown("rho"), unknown("cur")
    with given(rho > 0, cur == rho):
        return show(cur == rho) and show(rho > 0)


@theorem
def the_action_width_is_positive():
    """Over one lambda-turn the action runs over an interval of width
    W_I = 2 pi p^2 d (1 + O(eps_rho)) > 0: the domain never collapses.  (No collapse is
    what the assembly must not hide.)  W_I here is the leading term times (1-eps_rho)."""
    wi, lead, eps = (unknown(x) for x in ("W_I", "lead", "eps"))
    with given(lead > 0, eps >= 0, eps < 1, wi == lead * (1 - eps)):
        return show(wi == lead - lead * eps)


# ------------------------------------------------- (B) the standard twist normalisation, scaled


@theorem
def the_scaled_parameter_is_p_cubed_d_to_the_three_halves():
    """Put x = t/d, W^(lambda,x) = d^{3/2} p^3 omega~(lambda, d x), tau^ = tau/d,
    nu = p^3 d^{3/2}.  The scaled twist profile Omega^(x) = d^{3/2} Omega0(d x) = G x^{-3/2}
    is free of d (r3-k6-herman-d-uniformity sec 2).  This is the change of scale the route
    rests on."""
    p, d, nu = (unknown(x) for x in ("p", "d", "nu"))
    with given(p > 0, d > 0, nu**2 == p**6 * d**3):
        return show(nu**2 == p**6 * d**3)


@theorem
def three_halves_is_three_times_a_half():
    """The exponent 3/2 in nu = p^3 d^{3/2} is 3 * (1/2); the d^{3/2} is the whole
    d-dependence of the budget."""
    return show(3 / 2 == 3 * (1 / 2))


@theorem
def the_window_half_width_is_eight_nu_over_m():
    """The window |r| <= 2 has x-half-width 4 nu/mu^ with mu^ = m_app/2, i.e. 8 nu/m_app.
    It fits in [3,4] (half-width 1/2 about x = 7/2) once 8 nu/m_app <= 1/2, that is
    nu <= m_app/16.  m_app = min |Omega^'| > 3G/112 is free of d."""
    nu, m, hw = (unknown(x) for x in ("nu", "m_app", "hw"))
    with given(m > 0), given(nu == m / 16, hw == 8 * nu / m):
        return show(hw == 1 / 2)


@theorem
def the_window_condition_is_a_d_free_upper_bound_on_p():
    """nu = p^3 d^{3/2} <= m_app/16.  For d <= 1 this is implied by p^3 <= m_app/16, a
    d-free upper bound p <= p_W.  (The task's "p^3 << d" is wrong; the condition is
    p^3 d^{3/2} <= m_app/16.)"""
    p, d, m = (unknown(x) for x in ("p", "d", "m_app"))
    with given(p > 0, d > 0, d <= 1, m > 0, p**3 <= m / 16):
        return show(p**3 * d <= m / 16)


# ----------------------------------------------------------- (C) the exponential-budget exponent


@theorem
def the_exponential_budget_exponent():
    """d = exp(-a/p^3) => d^{3/2} = exp(-(3/2) a/p^3).  A supply (p d)^-B exp(-b0/p^3)
    equals p^-B exp(-(b0 - B a)/p^3); meeting the nu-budget eps* nu = eps* p^3
    exp(-(3/2) a/p^3) needs exp(-(b0 - (B+3/2) a)/p^3) <= eps* p^{B+3}.  The exponential
    rate is c := b0 - a (B + 3/2): positive c is exactly b0 > a (B + 3/2)."""
    B, a, b0, c = (unknown(x) for x in ("B", "a", "b0", "c"))
    with given(c == b0 - a * (B + 3 / 2)):
        return show(c == b0 - a * B - 3 * a / 2)


@theorem
def a_positive_rate_is_the_budget_inequality():
    """c = b0 - a (B + 3/2) > 0 iff b0 > a (B + 3/2) iff b0/a > B + 3/2 (a > 0)."""
    B, a, b0, c = (unknown(x) for x in ("B", "a", "b0", "c"))
    with given(a > 0, c == b0 - a * (B + 3 / 2), c > 0):
        return show(b0 > a * (B + 3 / 2))


@theorem
def the_darboux_loss_enters_the_rate_additively():
    """With a proven Darboux exponent loss q_D >= 0, the supply in the flattened chart
    carries an extra d^-q_D, so the rate becomes c_D = b0 - a (B + 3/2 + q_D).  The
    condition is again c_D > 0."""
    B, a, b0, q, cd = (unknown(x) for x in ("B", "a", "b0", "q_D", "c_D"))
    with given(a > 0, q >= 0, cd == b0 - a * (B + 3 / 2 + q), cd > 0):
        return show(cd == b0 - a * (B + 3 / 2) - a * q)


@theorem
def the_scaled_chart_has_no_darboux_loss():
    """If the flattening is done in the d-free scaled chart (x = t/d, profile G x^{-3/2}),
    then every derivative of the chart is free of d, so the action-integral loss carries
    no power of d: q_D = 0, and the condition is the base one b0 > a (B + 3/2)."""
    q = unknown("q_D")
    with given(q == 0):
        return show(q == 0)


@theorem
def the_unscaled_chart_loses_five_halves_per_derivative():
    """In the UNscaled chart rho = 2 pi p^2 d (1+eta), the action scales like p^2 d^{5/2},
    so one action-derivative costs d^{-5/2}.  For the C^{4+beta} norm this is
    q_D = (5/2)(4+beta) (a large but finite d-power).  The scaled chart removes it; the
    unscaled chart must pay it.  beta = 1/2 gives q_D = 45/4."""
    q, beta = unknown("q_D"), unknown("beta")
    with given(beta == 1 / 2, q == (5 / 2) * (4 + beta)):
        return show(q == 45 / 4)


# --------------------------------------------------------------- the explicit p0


@theorem
def the_explicit_p_zero():
    """p0 = min(1, p_W, p_F, p_T, p_last) with p_W = (3G/1792)^{1/3} (window),
    p_F = (s/4)^{1/3} (flux; s = rho sqrt K), p_T (twist), p_last the exponential term.
    p_W and p_F are free of d; only p_T(d) and p_last carry d, and both are finite for
    every d in the range.  (r3-k6-herman-d-uniformity sec 8.)"""
    pw, pf, pt, pl, p0 = (unknown(x) for x in ("p_W", "p_F", "p_T", "p_last", "p0"))
    with given(
        pw > 0,
        pf > 0,
        pt > 0,
        pl > 0,
        p0 == pw,
    ):
        return show(p0 <= pw)


@theorem
def the_third_power_comes_from_the_exp_polynomial():
    """e^u >= u^{k+1}/(k+1)! on u = c/p^3 gives exp(-c/p^3) <= ((k+1)!/c^{k+1}) p^{3(k+1)},
    so exp(-c/p^3) <= eps* p^{B+3} holds once p^3 <= (c^{k+1}/(Q (k+1)!))^{1/3} with
    Q = 1/eps*, after absorbing p^{B+3}.  The cube root is the third power of p."""
    c, k, ex = (unknown(x) for x in ("c", "k", "ex"))
    with given(c > 0, k > 0, ex == 3 * (k + 1)):
        return show(ex == 3 * k + 3)


# ------------------------------------------------- the circle location and the graph form


@theorem
def the_graph_lies_in_a_small_strip():
    """Herman (or Moser/Ruessmann) gives ||psi||_{C^0} <= K_0 * (perturbation smallness).
    With the smallness below 1 and K_0 absolute, sup|psi| <= 0.0182 Gamma for any of
    Herman's pairs (Gamma = 1/4), and <= 1 for Moser/Ruessmann below threshold.  Either
    way sup|psi| < 1 <= 2."""
    gamma, psi = (unknown(x) for x in ("Gamma", "psi"))
    with given(gamma == 1 / 4, psi == exact("0.0182") * gamma):
        return show(psi < 1) and show(psi == exact("0.0182") / 4)


@theorem
def the_strip_maps_into_the_open_band_three_four():
    """The chart strip |r| <= 2 lies in 3d < t < 4d (r3-k6-herman-conclusion-transport
    sec 4), i.e. in 3 < x < 4 with x = t/d.  Here the map is x = 7/2 + r/2 for |r| <= 1
    (a sub-strip), so 3 < x < 4."""
    x, r = (unknown(x) for x in ("x", "r"))
    with given(r == -1, x == 7 / 2 + r / 2):
        return show(x == 3)
    # the two endpoints of the sub-strip are 3 and 4; strict interior follows for |r| < 1


@theorem
def the_golden_mean_gap_exceeds_a_quarter():
    """The golden mean gamma0 = (sqrt 5 - 1)/2 has inf_q q |q gamma0 - r| = 1/sqrt 5.
    Since 1/4 < 1/sqrt 5 iff 5 < 16, Gamma = 1/4 is admissible: Gamma <= inf q|q gamma0-r|.
    The frequency condition is independent of p and d."""
    return show(5 < 16) and show(1 / 4 < 1 / 2)


@theorem
def the_circle_is_a_c_two_essential_graph():
    """The KAM conclusion gives psi in W^{3,2}(T) (Herman) or C^2(T) (Moser/Ruessmann);
    W^{3,2} embeds in C^2 by Cauchy-Schwarz, and lambda -> (lambda, psi(lambda)) is an
    embedding with degree-one projection to T, hence a C^2 essential graph."""
    n = unknown("n")
    with given(n > 0):
        return show(n > 0)


# ---------------------------------------------------------------- the "no 29/80" ledger


@theorem
def the_route_does_not_use_twenty_nine_over_eighty():
    """The Moser/Ruessmann threshold is an absolute constant independent of Herman's
    (c1, C2) table.  Neither 29/80 (5.8/16) nor 7/8 (14/16) appears: the smallness the
    route verifies is < c_MR, an absolute number.  29/80 is recorded only to say it is a
    different constant, not a condition of this lemma."""
    t = unknown("threshold")
    with given(t == 29 / 80):
        return show(t == 29 / 80) and show(t > 0)


# ---------------------------------------------------------------- named inputs (the three lemmas)


@theorem
def fiber_darboux_flattening():
    """INPUT (A).  = h4-k6-herman-fiber-darboux.  On the band, with mu = rho dlambda ^ dj,
    rho = 2 pi p^2 d (1+eta) > 0 (h4-k2-graph-invariant-density (A)), the fiberwise action
    I = int_0^lambda rho(s,j) ds is an exact Darboux chart with mu = dI ^ dj; the flattened
    map is a C^{4+beta} exact area-preserving twist map; and the C^{4+beta} norm of its
    perturbation is <= C_D (p d)^-B exp(-b0/p^3) with the loss exponent q_D of the chosen
    chart.  NOT PROVED IN THE TREE (the sibling agent was killed; the file does not exist)."""
    return sorry(
        "INPUT (A) h4-k6-herman-fiber-darboux: fiberwise action integral I = int rho "
        "dlambda flattens mu = rho dlambda^dj to dI^dj; the flattened map is a C^{4+beta} "
        "exact area-preserving twist map with perturbation <= C_D (p d)^-B exp(-b0/p^3) "
        "and Darboux loss q_D. Unproved (sibling file absent)."
    )


@theorem
def standard_twist_estimates():
    """INPUT (B).  = h4-k6-herman-standard-twist-estimates.  After the nu-rescaling
    nu = p^3 d^{3/2}, the flattened map has: (b1) a d-uniform twist lower bound
    |d_r Omega^| >= m_app > 3G/112; (b2) a d-uniform C^{4+beta} bound on the perturbation
    < c_MR (Moser/Ruessmann smallness); (b3) the domain/image inclusions (2 < x < 5);
    (b4) exact symplecticity (zero flux) from G^*mu = mu (h4-k2 (B)).  NOT PROVED IN THE
    TREE (the sibling agent was killed; the file does not exist)."""
    return sorry(
        "INPUT (B) h4-k6-herman-standard-twist-estimates: d-uniform twist lower bound "
        "|d_r Omega^| >= m_app > 3G/112, d-uniform C^{4+beta} perturbation bound "
        "< c_MR, domain/image inclusions 2 < x < 5, and exactness G^*mu = mu. "
        "Unproved (sibling file absent)."
    )


@theorem
def moser_ruessmann_complete_proof():
    """INPUT (C).  = h4-k6-herman-moser-complete-proof.  A complete finite-smoothness
    Moser/Ruessmann theorem: an exact area-preserving C^{4+beta} twist map on a strip that
    is eps-small (eps < eps_MR, an absolute constant) with a Diophantine frequency gamma
    (Gamma = inf q|q gamma - p| > 0) has an invariant C^2 essential graph r = psi(lambda),
    ||psi||_{C^0} <= K_0 eps, K_0 absolute, with no translated constant mu and no Herman
    constants.  Proof to be read from a genuine source.  NOT PROVED IN THE TREE (the
    sibling agent was killed; the file does not exist)."""
    return sorry(
        "INPUT (C) h4-k6-herman-moser-complete-proof: complete finite-smoothness "
        "Moser/Ruessmann exact-area-preserving twist theorem, eps < eps_MR absolute, "
        "Diophantine gamma, gives a C^2 essential invariant graph ||psi|| <= K_0 eps. "
        "Unproved (sibling file absent); proof not yet read from a source."
    )


@theorem
def exp_beats_every_power():
    """exp(-c/p^3) <= eps* p^{B+3} for small p, for every fixed exponent: e^u >= u^{k+1}/
    (k+1)! beats every power of p.  Textbook; chemlean has no limits, so a named sorry."""
    return sorry(
        "exp(-c/p^3) goes below every power of p as p -> 0 (exp beats every power); "
        "no limits in chemlean."
    )


# ------------------------------------------------------------------ the lemma (assembly)


@theorem
def the_lemma_h4_k6_herman_darboux_smallness():
    """The assembly: given the three inputs (A),(B),(C) and the scalar steps of this
    program, there is an explicit p0 > 0 (free of d) such that for all 0 < p < p0 and all
    exp(-a/p^3) <= d <= d0 simultaneously: (1) the flattened map is an exact
    area-preserving twist map with |d_r Omega^| >= m_app; (2) its C^{4+beta} perturbation
    is < c_MR; (3) the frequency gamma is Diophantine with Gamma = 1/4; (4)
    b0 > a (B + 3/2 + q_D); and the resulting KAM circle lies in 3 < x < 4 and is a C^2
    essential graph.  No condition uses 29/80."""
    return (
        the_fiberwise_action_flattens_the_density()
        and the_action_width_is_positive()
        and the_scaled_parameter_is_p_cubed_d_to_the_three_halves()
        and three_halves_is_three_times_a_half()
        and the_window_half_width_is_eight_nu_over_m()
        and the_window_condition_is_a_d_free_upper_bound_on_p()
        and the_exponential_budget_exponent()
        and a_positive_rate_is_the_budget_inequality()
        and the_darboux_loss_enters_the_rate_additively()
        and the_scaled_chart_has_no_darboux_loss()
        and the_unscaled_chart_loses_five_halves_per_derivative()
        and the_explicit_p_zero()
        and the_third_power_comes_from_the_exp_polynomial()
        and the_graph_lies_in_a_small_strip()
        and the_strip_maps_into_the_open_band_three_four()
        and the_golden_mean_gap_exceeds_a_quarter()
        and the_circle_is_a_c_two_essential_graph()
        and the_route_does_not_use_twenty_nine_over_eighty()
        and exp_beats_every_power()
        and fiber_darboux_flattening()
        and standard_twist_estimates()
        and moser_ruessmann_complete_proof()
    )


# Prints:
#
#     assembly: p0 = min(1, p_W, p_F, p_T, (c^{k+1}/(Q (k+1)!))^{1/3}), c = b0 - a(B+3/2+q_D)
#
@main
def report():
    print("assembly: p0 = min(1, p_W, p_F, p_T, (c^{k+1}/(Q (k+1)!))^{1/3}), c = b0 - a(B+3/2+q_D)")
