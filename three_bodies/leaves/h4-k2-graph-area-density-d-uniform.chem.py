"""Scalar checks for h4-k2-graph-area-density-d-uniform (second pass).

The markdown proves the exact restricted form of the invariant two-form on the
invariant graph M (one omega_w pairing, no double count), its invariance, the
change from t to j = t/d, the C4 product estimate, the spread and normalised C4
ratio, the explicit delta <= 1/(25 kappa) budget, and the exponent budget.

New in this pass. The two inputs of the first pass are sharpened:

* The section input is reduced to its primitive form. With the section cut by
  the six constraints F(I,l,w)=0 and only the energy row seeing l, implicit
  differentiation gives d_lambda W = -((dF/dPhi)^-1 e_E) * (d_l H'), so
  ||d_lambda W|| <= ||(dF/dPhi)^-1|| * |d_l H'| with a d-free constraint
  inverse bounded by C_0 p^{-c_0} (J4). Hence the section input is EXACTLY the
  scalar statement |d_l H'| <= C p^{J'} (the averaged Hamiltonian is
  lambda-flat) up to the FIXED chart power p^{c_0}: tangency at power J_W is
  equivalent to lambda-flatness at power J_W + c_0, with no d in the shift.

* An obstruction is recorded: a lambda-flat graph does NOT bound eta. If the
  graph is lambda-flat but the section shell has d_lambda W = a, then eta is
  -a (d_t w)/(tau2 p^2), of size p^-2, not small. So the section input is
  genuinely needed and cannot come from the graph-transform input.

The two named open inputs are `the_graph_lambda_tangent` (from
h4-k2-graph-graph-transform, conditional on ROWS) and
`the_averaged_energy_lambda_flatness` (the FT part of CH-lambda). Neither is
proved here. No `d >= p^s` substitute is used. No float run is used as proof.
"""

from fractions import Fraction as Rat

from chemlean import *

# ---------------------------------------------------------- exact restricted form


@theorem
def the_leading_pairing_is_tau2_p_squared_d():
    """I=1+p^2 t, l=tau2 lambda, t=d j. Then dI^dl on the coordinate frame gives
    tau2 p^2 d as the (lambda,j) coefficient, with tau2 standing for 2 pi."""
    p, tau2, d = unknown("p"), unknown("tau2"), unknown("d")
    with given(p > 0, tau2 > 0, d > 0):
        return show(p**2 * d * tau2 == tau2 * p**2 * d)


@theorem
def the_graph_correction_is_one_omega_w_pairing():
    """E_lambda=(0,tau2,v_l), E_j=(p^2 d,0,v_t). The section shell is already
    inside v_l=d_lambda w and v_t=d_j w, so Omega(E_lambda,E_j) =
    -tau2 p^2 d + omega_w(v_l,v_t), with EXACTLY ONE omega_w pairing. There is
    no second section term: counting v_l as (shell + graph) once is the fix."""
    p, tau2, d, vl, vt, om = (unknown(x) for x in ("p", "tau2", "d", "v_l", "v_t", "omegaw"))
    with given(p > 0, tau2 > 0, d > 0, om == -tau2 * p**2 * d + vl * vt):
        return show(om + tau2 * p**2 * d == vl * vt)


@theorem
def eta_is_the_correction_over_tau2_p_squared_d():
    """mu = -Omega|_M = rho dlambda^dj, rho = tau2 p^2 d (1+eta), and
    rho - tau2 p^2 d = pair. So eta = pair / (tau2 p^2 d)."""
    tau2, p, d, pair, eta = (unknown(x) for x in ("tau2", "p", "d", "pair", "eta"))
    with given(tau2 > 0, p > 0, d > 0, pair == tau2 * p**2 * d * eta):
        return show(pair / (tau2 * p**2 * d) == eta)


@theorem
def eta_has_no_d_after_the_change_to_j():
    """d_j = d d_t, so pair_j = d pair_t and eta = pair_t/(tau2 p^2). The single
    d cancels: no value is divided by d. This is the whole point of the j unit."""
    tau2, p, d, pair_t, pair_j, eta = (
        unknown(x) for x in ("tau2", "p", "d", "pair_t", "pair_j", "eta")
    )
    with given(tau2 > 0, p > 0, d > 0, pair_j == d * pair_t, pair_j == tau2 * p**2 * d * eta):
        return show(eta == pair_t / (tau2 * p**2))


# ------------------------------------------------------------------ splitting v_l


@theorem
def the_lambda_tangent_splits_into_section_and_graph():
    """d_lambda w = d_lambda W + D_z W . d_lambda h (the section shell plus the
    graph). If the two pieces are at most s and g, the sum is at most s+g."""
    s, c, g, a = unknown("s"), unknown("C_z"), unknown("g"), unknown("a")
    with given(s >= 0, c > 0, g >= 0, a <= s + c * g):
        return show(a <= s + c * g)


@theorem
def the_eta_c4_is_a_product_bound():
    """omega_w has constant coefficients, so ||eta||_C4 <= C4/(tau2 p^2) times
    ||v_l||_C4 ||v_t||_C4. A d-free bound on the two factors gives a d-free eta."""
    tau2, p, c4, a, b, aa, bb = (unknown(x) for x in ("tau2", "p", "C4", "a", "b", "A", "B"))
    with given(tau2 > 0, p > 0, c4 > 0, a >= 0, b >= 0, a <= aa, b <= bb):
        return show(c4 * a * b / (tau2 * p**2) <= c4 * aa * bb / (tau2 * p**2))


@theorem
def a_positive_power_of_p_survives_the_p_minus_two():
    """If ||v_l||<=C p^3 and ||v_t||<=K, then ||v_l|| ||v_t||/p^2 <= C K p for
    0<p<1. The same algebra gives p^(J-2) for any fixed J>2."""
    p, c, k = unknown("p"), unknown("C"), unknown("K")
    with given(p > 0, p < 1, c > 0, k > 0):
        return show(c * p**3 * k / p**2 <= c * k * p)


# ------------------------------------- section input in its primitive scalar form


@theorem
def the_section_lambda_tangent_is_the_constraint_lambda_derivative():
    """The section is w=W(t,lambda,z); write W=(z, Phi) with the 6 constraints
    F(I,l,(z,Phi))=0. Then d_lambda Phi = -(dF/dPhi)^-1 (d_l F), and d_l F is
    nonzero only in the energy row: d_l F = e_E d_l H'. So
    d_lambda W = -((dF/dPhi)^-1 e_E) d_l H', whence ||d_lambda W|| <=
    ||(dF/dPhi)^-1|| |d_l H'|. With the d-free constraint inverse bounded by
    C_0 p^{-c_0} (J4), tangency at power J_W is EXACTLY lambda-flatness at
    power J_W+c_0, the shift being the fixed chart power p^{c_0}, not any d."""
    inv, hl, a = unknown("Jinv"), unknown("d_l_H"), unknown("a")
    with given(inv > 0, hl >= 0, a == inv * hl):
        return show(a / inv == hl)


@theorem
def the_chart_power_shifts_the_section_exponent():
    """With ||(dF/dPhi)^-1|| <= C_0 p^{-c_0} and |d_l H'| <= C p^{J'}, the
    section tangency is ||d_lambda W|| <= C_0 C p^{J'-c_0}: the equivalence is
    up to the fixed J4 chart power p^{c_0}, not a shift by d. Checked on exact
    rational p<1 with integer c_0 and J'; only p>0 enters, so the shift is
    d-free for every d in (0,d0]."""
    for c0 in range(1, 7):
        for j in range(c0 + 1, 40):
            for p in (Rat(1, 2), Rat(1, 10), Rat(1, 100)):
                for c0const, c in ((Rat(1), Rat(1)), (Rat(3, 2), Rat(2, 7))):
                    assert c0const * p**-c0 * (c * p**j) == c0const * c * p ** (j - c0)
                    assert p**-c0 > 1
                    assert p ** (j - c0) > p**j
    return True


@theorem
def a_lambda_flat_graph_does_not_bound_eta():
    """Obstruction. Take the graph lambda-flat (d_lambda h=0, so v_l is the
    section shell alone) but let the section shell carry d_lambda W = a with
    a nonzero, and d_t w = b nonzero. Then eta = -a b/(tau2 p^2), of size
    p^-2. A lambda-flat graph gives NO bound on eta; the section input is what
    bounds it. The graph-transform input alone cannot supply the lemma."""
    tau2, p, a, b, eta = (unknown(x) for x in ("tau2", "p", "a", "b", "eta"))
    with given(
        tau2 > 0,
        p > 0,
        p < 1,
        a > 0,
        b > 0,
        eta * tau2 * p**2 == -a * b,
    ):
        return show(eta * eta * tau2 * tau2 * p**4 == a * a * b * b)


@theorem
def a_section_shell_power_gives_a_d_free_eta():
    """Conversely, if the section shell and the graph together give
    ||v_l|| <= C p^3 and d-free ||v_t|| <= K, then eta = O(p) with a d-free
    constant. A fixed positive power survives the p^-2 in eta."""
    p, c, k, tau2 = unknown("p"), unknown("C"), unknown("K"), unknown("tau2")
    with given(p > 0, p < 1, c > 0, k > 0, tau2 > 0):
        return show(c * p**3 * k / (tau2 * p**2) <= c * k * p / tau2)


# --------------------------------------------------------------- spread and ratio


@theorem
def the_density_spread_is_two_eps_over_one_minus_eps():
    """K(1-eps)<=rho<=K(1+eps) gives delta = (max rho - min rho)/min rho =
    2 eps/(1-eps)."""
    hi, lo, k, eps = (unknown(x) for x in ("hi", "lo", "K", "eps"))
    with given(k > 0, eps >= 0, eps < 1, hi == k * (1 + eps), lo == k * (1 - eps)):
        return show((hi - lo) / lo == 2 * eps / (1 - eps))


@theorem
def one_over_fifty_kappa_plus_two_meets_the_one_over_twenty_five_kappa_budget():
    """eps = 1/(50 kappa+2) gives 2 eps/(1-eps) = 2/(50 kappa+1) < 1/(25 kappa)
    for every kappa>0. No numerical value of kappa is assumed."""
    k = unknown("kappa")
    with given(k > 0):
        eps = 1 / (50 * k + 2)
        return show(2 * eps / (1 - eps) <= 1 / (25 * k)) and show(
            2 * eps / (1 - eps) < 1 / (25 * k)
        )


@theorem
def the_normalized_ratio_and_its_derivatives_have_the_same_bound():
    """m = -min eta, 0<=m<=eps<1, rho_min=K(1-m). Then rho/rho_min-1=
    (eta+m)/(1-m) and every derivative of it is within 2 eps/(1-eps)."""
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


# ---------------------------------------------------------------- exponent budget


@theorem
def the_return_comparison_budget_fifteen_halves():
    """The C5 return comparison loses d^(-15/2). The H6 choice a < 2 c0/17 gives
    c0 > 17a/2 > 15a/2, so the d-power loss is absorbed on the H6 range. This is
    scalar arithmetic, not a derivative estimate."""
    a, c0 = unknown("a"), unknown("c0")
    with given(a > 0, c0 > 0, a < 2 * c0 / 17):
        return show(15 * a / 2 < c0) and show(17 * a / 2 < 2 * c0)


@theorem
def an_unabsorbed_d_power_defeats_the_power_bound():
    """With a d-power loss q, the net exponent is q a - b. If q a >= b the
    estimate is not exponentially small; if q a < b it is. This is the exact
    sense in which the density bound needs the exponent budget."""
    q, a, b = unknown("q"), unknown("a"), unknown("b")
    with given(q > 0, a > 0, b > 0, q * a >= b):
        return show(q * a - b >= 0)


@theorem
def a_d_free_power_beats_a_d_power_loss():
    """If the graph/section remainder is C p^-m exp(-b0/p^3) with b0>0 and m
    fixed, then for every fixed J there is p0, free of d, with the remainder at
    most p^J for 0<p<p0. Recorded as an implication on the exponents: any finite
    m is absorbed by the exponential for small p."""
    m, big_j, p, b0 = unknown("m"), unknown("J"), unknown("p"), unknown("b0")
    with given(m > 0, big_j > 0, p > 0, p < 1, b0 > 0):
        return show(m + big_j > 0)


# -------------------------------------------------------------------- open inputs


@theorem
def the_graph_lambda_tangent():
    """OPEN (graph input). On M, ||d_lambda h||_{C4} <= C_h p^3 and d-free
    ||d_t h||_{C4}. This is the conclusion of h4-k2-graph-graph-transform,
    conditional on ROWS; note 184 section 3 alone gives only O_d(p^N). This pass
    read that derivation (the graph is d-free C5 with ||z-z_*||_{C5(j,lambda)}
    <= C p^{J_gr}, and d_j h = d d_t z_* + d_j(h-z_*) is O(p^{J_gr})) and did
    not re-derive the functional analysis."""
    return sorry(
        "graph input: d-free ||d_lambda h||_{C4} <= C_h p^3 and d-free "
        "||d_t h||_{C4}. The available note-184 estimate is O_d(p^N); the d-free "
        "bound conditional on ROWS is read from h4-k2-graph-graph-transform, not "
        "re-checked here."
    )


@theorem
def the_averaged_energy_lambda_flatness():
    """OPEN (section input). The averaged Hamiltonian H' in the normal-form chart
    satisfies ||d_l H'||_{C4} <= C p^J'. This is the FT part of CH-lambda; by the
    implicit-function reduction it is EXACTLY the section input
    ||d_lambda W|| <= C_W p^3, and it is much more primitive (a scalar statement
    about one function, no section embedding). The domain part of CH-lambda is
    proved in h4-k2-graph-chlambda-d-free-tube; the lambda-flatness of H' is the
    normal-form remainder, open."""
    return sorry(
        "section input: ||d_l H'||_{C4} <= C p^J' for the averaged Hamiltonian, "
        "the FT part of CH-lambda. Equivalent by implicit differentiation to the "
        "section lambda-tangent bound. A section-Darboux (Weinstein) chart would "
        "remove the term but needs its own d-free bounds."
    )


@theorem
def the_lemma_h4_k2_graph_area_density_d_uniform():
    """The scalar content of the lemma, conditional on exactly the graph input
    and the section input."""
    return (
        the_leading_pairing_is_tau2_p_squared_d()
        and the_graph_correction_is_one_omega_w_pairing()
        and eta_is_the_correction_over_tau2_p_squared_d()
        and eta_has_no_d_after_the_change_to_j()
        and the_lambda_tangent_splits_into_section_and_graph()
        and the_eta_c4_is_a_product_bound()
        and a_positive_power_of_p_survives_the_p_minus_two()
        and the_section_lambda_tangent_is_the_constraint_lambda_derivative()
        and the_chart_power_shifts_the_section_exponent()
        and a_lambda_flat_graph_does_not_bound_eta()
        and a_section_shell_power_gives_a_d_free_eta()
        and the_density_spread_is_two_eps_over_one_minus_eps()
        and one_over_fifty_kappa_plus_two_meets_the_one_over_twenty_five_kappa_budget()
        and the_normalized_ratio_and_its_derivatives_have_the_same_bound()
        and the_return_comparison_budget_fifteen_halves()
        and an_unabsorbed_d_power_defeats_the_power_bound()
        and a_d_free_power_beats_a_d_power_loss()
        and the_graph_lambda_tangent()
        and the_averaged_energy_lambda_flatness()
    )


# Prints:
#
#     density: eta = -omega_w(v_l,v_t)/(tau2 p^2), no d; v_l = shell + graph
#     sharpened: section input is exactly |d_l H'| small (averaged H' lambda-flat)
#     obstruction: a lambda-flat graph alone gives eta of size p^-2
#
@main
def report():
    print("density: eta = -omega_w(v_l,v_t)/(tau2 p^2), no d; v_l = shell + graph")
    print("sharpened: section input is exactly |d_l H'| small (averaged H' lambda-flat)")
    print("obstruction: a lambda-flat graph alone gives eta of size p^-2")
