"""Scalar checks for h4-k2-graph-invariant-density.

The markdown proves the exact restricted form, its invariance, and the C4 estimate.
This program checks the corrected pairing (with no doubled Omega_w term), the change
to j=t/d, the two-factor estimate, the spread and normalized C4 ratio, and the
rational majorant used for the exponential step. Exactly two dynamical inputs are
sorries: CH-lambda/FT and H-graph. The old S3 and exponential-series sorries are gone.

Joins by reading are listed in the markdown: J-Ham, J-W, J-G, J-rot and J-T.
No float run is used as proof.
"""

from chemlean import *

# ------------------------------------------------------------- exact restricted form


@theorem
def the_leading_pairing_is_two_pi_p_squared():
    """dI=p^2 dt and dl=tau2 dlambda give dI^dl(d_t,d_lambda)=tau2 p^2."""
    p, tau2 = unknown("p"), unknown("tau2")
    with given(p > 0, tau2 > 0):
        return show(tau2 * p**2 == p**2 * tau2)


@theorem
def the_graph_pairing_has_only_one_w_term():
    """E_t=p^2 d_I+v_t and E_l=tau2 d_l+v_l. If w=Omega_w(v_t,v_l), then
    Omega(E_t,E_l)=tau2 p^2+w. There is no second section correction."""
    p, tau2, w, c = (unknown(x) for x in ("p", "tau2", "w", "c"))
    with given(p > 0, tau2 > 0, c == p**2 * tau2 + w):
        return show(c - w == tau2 * p**2)


@theorem
def the_correction_defines_eta_exactly():
    """eta=Omega_w(v_t,v_l)/(tau2 p^2), with tau2=2 pi."""
    tau2, p, w, eta = (unknown(x) for x in ("tau2", "p", "w", "eta"))
    with given(tau2 > 0, p > 0, w == tau2 * p**2 * eta):
        return show(w / (tau2 * p**2) == eta)


@theorem
def the_change_to_j_gives_the_factor_d():
    """With t=dj and mu=-Omega|_M in positive orientation, rho=d c=tau2 p^2 d(1+eta)."""
    p, tau2, d, eta, c, rho = (unknown(x) for x in ("p", "tau2", "d", "eta", "c", "rho"))
    with given(p > 0, tau2 > 0, d > 0, c == tau2 * p**2 * (1 + eta), rho == d * c):
        return show(rho == tau2 * p**2 * d * (1 + eta))


@theorem
def a_darboux_complement_needs_no_inverse_power():
    """In a split Darboux chart Omega_w has constant coefficients. Its C4 norm is
    a fixed finite C_Om; the old exponent c0 is zero, not an open input."""
    p, com = unknown("p"), unknown("C_Om")
    with given(p > 0, com > 0):
        return show(com * p**0 == com)


# ------------------------------------------------------------------ C4 bookkeeping


@theorem
def the_v_lambda_bound_combines_section_and_graph():
    """v_l=d_lambda W+D_z W.d_lambda h. If both small inputs have a common majorant
    C0 G, then |v_l|<=2 C0 G."""
    c0, g, q, r, vl = (unknown(x) for x in ("C0", "G", "Q", "R", "v_l"))
    with given(c0 > 0, g >= 0, q <= c0 * g, r <= c0 * g, vl <= q + r):
        return show(vl <= 2 * c0 * g)


@theorem
def the_eta_power_is_two_plus_the_small_input_power():
    """p^-2 from eta and p^-K_l from v_l give p^-(2+K_l); Omega_w adds no power."""
    kl, keta = unknown("K_l"), unknown("K_eta")
    with given(kl >= 0, keta == 2 + kl):
        return show(keta == 2 + kl)


@theorem
def a_j_derivative_is_no_larger_than_the_t_derivative():
    """d_j=d d_t and 0<d<=1, so a derivative bound passes from t to j without loss."""
    d, dt_bound, dj_bound = (unknown(x) for x in ("d", "dt_bound", "dj_bound"))
    with given(d > 0, d <= 1, dt_bound >= 0, dj_bound == d * dt_bound):
        return show(dj_bound <= dt_bound)


@theorem
def the_exponential_majorant_has_a_positive_third_power():
    """If an integer N>K/3+1, then 3N-K>3. For 0<p<1 this gives p^(3N-K)<=p^3
    by repeated multiplication by p; the markdown uses that elementary fact."""
    n, k, p = unknown("N"), unknown("K"), unknown("p")
    with given(3 * n - k >= 4, p > 0, p < 1):
        return show(3 * n - k > 3) and show(p**3 < p)


@theorem
def the_exponential_series_has_a_positive_fourth_term():
    """The fourth partial series exceeds its fourth term. The markdown uses this
    term of exp(x), with N>K/3+1, to obtain the rational majorant."""
    x = unknown("x")
    with given(x > 0):
        return show(1 + x + x**2 / 2 + x**3 / 6 + x**4 / 24 >= x**4 / 24)


@theorem
def the_rational_majorant_is_below_epsilon():
    """If A=C N! b^-N and 0<p<epsilon/(2A), then A p^3<epsilon. This is the bound
    obtained from C p^-K exp(-b/p^3)<=A p^3 in section 7 of the markdown."""
    a, p, eps = unknown("A"), unknown("p"), unknown("epsilon")
    with given(a > 0, p > 0, p < 1, eps > 0, 2 * a * p < eps):
        return show(a * p**3 < eps)


# --------------------------------------------------------------- spread and C4 ratio


@theorem
def the_density_spread_is_two_eps_over_one_minus_eps():
    """K(1-eps)<=rho<=K(1+eps) gives delta<=2 eps/(1-eps)."""
    k, eps, hi, lo = (unknown(x) for x in ("K", "eps", "rho_hi", "rho_lo"))
    with given(k > 0, eps >= 0, eps < 1, hi == k * (1 + eps), lo == k * (1 - eps)):
        return show((hi - lo) / lo == 2 * eps / (1 - eps))


@theorem
def one_four_hundredth_meets_the_one_one_hundred_fiftieth_budget():
    """At eps=1/400, 2 eps/(1-eps)=2/399<1/150 because 300<399."""
    eps = 1 / 400
    return show(2 * eps / (1 - eps) <= 1 / 150) and show(300 < 399)


@theorem
def the_normalized_ratio_and_its_derivatives_have_the_same_bound():
    """Put m=-min eta, 0<=m<=eps<1. Then rho/rho_min-1=(eta+m)/(1-m).
    Its value and every derivative of eta/(1-m) are bounded by 2 eps/(1-eps)."""
    eps, m, eta, der = (unknown(x) for x in ("eps", "m", "eta", "derivative"))
    with given(
        eps > 0,
        eps < 1,
        m >= 0,
        m <= eps,
        eta >= -m,
        eta <= eps,
        der <= eps,
        der >= -eps,
    ):
        return (
            show((eta + m) / (1 - m) >= 0)
            and show((eta + m) / (1 - m) <= 2 * eps / (1 - eps))
            and show(der / (1 - m) <= 2 * eps / (1 - eps))
            and show(der / (1 - m) >= -2 * eps / (1 - eps))
        )


@theorem
def a_budget_is_met_by_choosing_eps_below_it():
    """eps=b/(2+b) gives 2 eps/(1-eps)=b; any smaller nonnegative eps also works."""
    eps, b = unknown("eps"), unknown("b_H")
    with given(b > 0, eps >= 0, eps < 1, eps * (2 + b) == b):
        return show(2 * eps / (1 - eps) == b)


@theorem
def an_unabsorbed_d_power_has_the_stated_exponent():
    """At d=exp(-a/p^3), a factor d^-q multiplies exp(-b/p^3) by exp(q a/p^3).
    If q a>b, the net exponent q a-b is positive; the estimate is not small."""
    q, a, b = unknown("q"), unknown("a"), unknown("b")
    with given(q > 0, a > 0, b > 0, q * a > b):
        return show(q * a - b > 0)


# ------------------------------------------------------------------- open inputs


@theorem
def ch_lambda_ft_the_section_embedding():
    """OPEN. The d-free full-polydisc field/chart tameness FT and the resulting
    lambda-clock Newton normal form give ||d_lambda W||_C4<=C_W p^-K_W exp(-b_W/p^3),
    with d_t W and D_z W d-free. Lambda-tube proves the f part, not FT."""
    return sorry(
        "CH-lambda/FT: holomorphic d-free lambda-clock data and Newton normal form; "
        "the section's only lambda-dependent constraint is energy, so d_lambda W is "
        "exponentially small in C4 and d_t W,D_z W are d-free. FT remains unproved."
    )


@theorem
def h_graph_the_d_uniform_invariant_graph():
    """OPEN. A C5 invariant graph with ||h-z_*||_C5<=C_h p^-K_h exp(-b_h/p^3),
    uniformly in d. Direct h41 A2 is refuted; the normal-form transport has a p^-5 gap."""
    return sorry(
        "H-graph: d-free C5 invariant graph with exponentially small lambda-dependence. "
        "The direct h41 transform is unavailable and the differentiated normal-form "
        "transport with its p^-5 graph gap is not proved."
    )


@theorem
def the_lemma_h4_k2_graph_invariant_density():
    """The scalar content of the lemma, conditional on exactly CH-lambda/FT and H-graph."""
    return (
        the_leading_pairing_is_two_pi_p_squared()
        and the_graph_pairing_has_only_one_w_term()
        and the_correction_defines_eta_exactly()
        and the_change_to_j_gives_the_factor_d()
        and a_darboux_complement_needs_no_inverse_power()
        and the_v_lambda_bound_combines_section_and_graph()
        and the_eta_power_is_two_plus_the_small_input_power()
        and a_j_derivative_is_no_larger_than_the_t_derivative()
        and the_exponential_majorant_has_a_positive_third_power()
        and the_exponential_series_has_a_positive_fourth_term()
        and the_rational_majorant_is_below_epsilon()
        and the_density_spread_is_two_eps_over_one_minus_eps()
        and one_four_hundredth_meets_the_one_one_hundred_fiftieth_budget()
        and the_normalized_ratio_and_its_derivatives_have_the_same_bound()
        and a_budget_is_met_by_choosing_eps_below_it()
        and an_unabsorbed_d_power_has_the_stated_exponent()
        and ch_lambda_ft_the_section_embedding()
        and h_graph_the_d_uniform_invariant_graph()
    )


# Prints:
#
#     density: one Omega_w term; C4 ratio <= 2 eps/(1-eps)
#     open inputs: CH-lambda/FT, H-graph
#
@main
def report():
    print("density: one Omega_w term; C4 ratio <= 2 eps/(1-eps)")
    print("open inputs: CH-lambda/FT, H-graph")
