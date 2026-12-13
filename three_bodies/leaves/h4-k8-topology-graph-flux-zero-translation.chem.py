"""Leaf h4-k8-topology-graph-flux-zero-translation: the scalar steps of the graph-flux package
(Lemma G) and the zero-translation conclusion.

Joins by reading, not checked here (listed at the top of the .md file):
  E  exactness of the return map on the graph loop (h42-exact-reduced-return, its theorem);
  D  the one-signed density d alpha = a d theta ^ dr with |a| >= m > 0 on |r| < 1
     (note 184 section 4; h42-area-density; r2-g4-density-one-sign);
  H  Herman 11.3, translated-graph form, pair c1 = 5, C2 = 0.154 (proof not read).

Checked here: the pointwise identity behind the flux formula, the sign arithmetic that turns a
one-signed density into a nonzero flux difference, the graph-loop substitution identity, the
margins that keep every shifted graph psi + s inside |r| < 1, and the threshold arithmetic.
The calculus of Lemma G and the substitution rule are named sorries; each is proved by hand in
the .md file.
"""

from chemlean import *


# Part 1. Lemma G, the graph flux formula (calculus; proved by hand in section 2 of the .md).


@theorem
def the_pointwise_identity_behind_the_graph_flux_formula():
    """P_r + Q_r psi' = (P_r - Q_theta) + (Q_theta + Q_r psi'); the last bracket is d/dtheta of Q(theta, psi + s)."""
    Pr, Qr, Qt, s1 = unknown("Pr"), unknown("Qr"), unknown("Qt"), unknown("s1")
    return show(Pr + Qr * s1 == (Pr - Qt) + (Qt + Qr * s1))


@theorem
def the_density_coefficient_is_minus_the_radial_derivative():
    """alpha = P d theta + Q dr, d alpha = (Q_theta - P_r) d theta ^ dr = a d theta ^ dr, so P_r - Q_theta = -a."""
    Pr, Qt, a = unknown("Pr"), unknown("Qt"), unknown("a")
    with given(a == Qt - Pr):
        return show(Pr - Qt == -a)


@theorem
def the_graph_flux_formula():
    """I(mu) - I(0) = - int_0^mu int_0^1 a(theta, psi(theta) + s) dtheta ds for C^1 alpha and C^1 periodic psi."""
    return sorry(
        "calculus, proved by hand in section 2 of the .md: differentiation under the integral sign "
        "(the s-derivative is continuous on the compact rectangle), the identity above, and the fundamental "
        "theorem of calculus for the periodic C^1 function theta -> Q(theta, psi(theta) + s). Textbook, not read"
    )


@theorem
def the_image_loop_has_the_same_integral_as_the_shifted_graph():
    """int over F o gamma equals I(mu) for gamma = graph(psi), when the lift of f is C^1 and f(theta + 1) = f(theta) + 1."""
    return sorry(
        "substitution rule: int_0^1 h(f(theta)) f'(theta) dtheta = H(f(0) + 1) - H(f(0)) = int_0^1 h for periodic h with "
        "H' = h; proved by hand in section 3 of the .md. Monotonicity of f is not used. Textbook, not read"
    )


# Part 2. The one-signed density gives a nonzero flux difference (sign arithmetic).


@theorem
def a_one_signed_density_gives_a_one_signed_mean():
    """a(theta) >= m > 0 for every theta gives the mean A = int_0^1 a >= m > 0. Modelled by A >= m."""
    A, m = unknown("A"), unknown("m")
    with given(m > 0, A >= m):
        return show(A > 0)


@theorem
def a_positive_shift_gives_a_negative_flux_difference():
    """mu > 0 and mean A >= m > 0 give D = -int_0^mu A <= -m mu < 0. Modelled with W = int_0^mu A >= m mu, D = -W."""
    m, mu, W, D = unknown("m"), unknown("mu"), unknown("W"), unknown("D")
    with given(m > 0, mu > 0, W >= m * mu, D == -W):
        return show(D < 0)


@theorem
def a_negative_shift_gives_a_positive_flux_difference():
    """mu < 0 and mean A >= m > 0 give D = int_mu^0 A >= m (-mu) > 0."""
    m, mu, W, D = unknown("m"), unknown("mu"), unknown("W"), unknown("D")
    with given(
        m > 0, mu < 0, W >= m * (0 - mu), D == W, example=[m == 1, mu == -1, W == 1, D == 1]
    ):
        return show(D > 0)


@theorem
def a_negative_density_gives_a_positive_flux_difference():
    """If a <= -m < 0 instead, the mean A <= -m and D = -int A has the opposite sign. Modelled with W <= -(m mu), D = -W."""
    m, mu, W, D = unknown("m"), unknown("mu"), unknown("W"), unknown("D")
    with given(m > 0, mu > 0, W <= -(m * mu), D == -W, example=[m == 1, mu == 1, W == -1, D == 1]):
        return show(D > 0)


@theorem
def a_zero_flux_difference_forces_a_zero_shift():
    """|D| = |int_0^mu A| >= m |mu| with m > 0; D = 0 then gives m^2 mu^2 <= D^2 = 0, so mu^2 <= 0, hence mu = 0."""
    m, mu, D = unknown("m"), unknown("mu"), unknown("D")
    with given(m > 0, D == 0, m * m * mu * mu <= D * D, example=[m == 1, mu == 0, D == 0]):
        return show(mu * mu <= 0) and show(mu * mu >= 0)


# Part 3. Margins: every shifted graph psi + s stays inside |r| < 1 (so D and E apply).


@theorem
def the_translated_graph_is_far_inside_the_strip():
    """|psi| <= C2 c1 Gamma/(6 sqrt 210) < C2 c1 Gamma/84 with sqrt 210 > 14; at C2 = 0.154, c1 = 5, Gamma = 1/4, below 1/400."""
    s = unknown("s")
    with given(s * s >= 210, s > 0, example=[s == 15]):
        sq = show(s > 14)
    num = (154 / 1000) * 5 * (1 / 4)
    return sq and show(num < 84 / 400) and show(14 * 14 < 210)


@theorem
def the_shifted_graphs_stay_in_the_chart():
    """|psi| < 1/400 and |mu| <= |phi|_C0 <= 1/2: every psi + s, s between 0 and mu, has |psi + s| < 1."""
    ps, sv, mu = unknown("ps"), unknown("sv"), unknown("mu")
    with given(ps < 1 / 400, ps > -1 / 400, mu <= 1 / 2, mu >= -1 / 2, sv <= 1 / 2, sv >= -1 / 2):
        return show(ps + sv < 1) and show(ps + sv > -1)


@theorem
def the_graph_loop_and_its_image_lie_in_the_same_strip():
    """gamma = graph(psi) and F o gamma = graph(psi(f(.)) + mu) both lie in |r| < 3/4 < 1, the strip of D and E; |r| <= 3/2 is unused."""
    ps, mu = unknown("ps"), unknown("mu")
    with given(ps < 1 / 400, ps > -1 / 400, mu <= 1 / 2, mu >= -1 / 2):
        return show(ps + mu < 3 / 4) and show(ps + mu > -3 / 4)


# Part 4. The named joins E, D, H and the conclusion.


@theorem
def exactness_of_the_return_on_graph_loops():
    """E: for the graph loop gamma = graph(psi) in |r| < 1, int over F o gamma of alpha = int over gamma of alpha."""
    return sorry(
        "h42-exact-reduced-return, theorem (Phi*theta - theta = dF): the integral of theta over F(gamma) equals that over gamma "
        "for every loop gamma of the working band that holds the graph. Its joins J1, J4, J5, J6 and three textbook facts are read"
    )


@theorem
def the_one_signed_density_on_the_strip():
    """D: on |r| < 1, d alpha = a d theta ^ dr with a continuous, of one sign, |a| >= m > 0."""
    return sorry(
        "note 184 section 4 and h42-area-density (A): the restricted two-form of the section is 2 pi p^2 (1 + o(1)) dt ^ d lambda, "
        "nowhere zero with one fixed sign on the working band (read, not re-derived); in (theta, r) it is a d theta ^ dr"
    )


@theorem
def herman_translated_graph_theorem():
    """H: Herman 11.3: a C^4-small phi gives psi in W^{3,2}(T) and a real mu with F(theta, psi) = (f(theta), psi(f(theta)) + mu), |mu| <= |phi|_C0."""
    return sorry(
        "Herman, Asterisque 144, VII 11.3, statement read (page images) in r2-g4-herman-second-source; proof not read (join P). "
        "No intersection property and no area form are assumed. Constants c1 = 5, C2 = 0.154 of that leaf (join R)"
    )


@theorem
def the_translated_herman_graph_is_invariant():
    """E and H give int over F o gamma = I(mu), E gives it equals I(0), Lemma G forces mu = 0; then F(C) = C."""
    return (
        the_graph_flux_formula()
        and the_image_loop_has_the_same_integral_as_the_shifted_graph()
        and exactness_of_the_return_on_graph_loops()
        and the_one_signed_density_on_the_strip()
        and herman_translated_graph_theorem()
        and a_zero_flux_difference_forces_a_zero_shift()
        and the_shifted_graphs_stay_in_the_chart()
    )


# Prints:
#
#     graph flux package: Lemma G by hand from one-signed density
#     mu = 0 from exactness on the single graph loop; the Herman graph is invariant
#
@main
def summary():
    print("graph flux package: Lemma G by hand from one-signed density")
    print("mu = 0 from exactness on the single graph loop; the Herman graph is invariant")
