"""Leaf r3-k8-topology-audit-global-extension: the scalar steps of the audit.

Joins by reading, not checked here (listed at the top of the .md file):
A1 and A2 of h41 on the whole extended cylinder (so the base map f is id + b on
the lift, b bounded and periodic, Lip b < 1); exactness E of h43 step 4 on graph
loops; the density a of one sign (h43 step 5, r2-g4-density-one-sign); the
statement of Herman 11.3 (translated graph) as read in r2-g4-herman-second-source,
with the pair c = 5, C2 = 0.154 of that leaf; graph separation (T1 to T3) as
proved by hand in r3-k8-topology-graph-separation.

Checked here: the end step of the global barrier, the uniqueness half of the
Banach step, the pointwise identity behind the graph flux formula, the sign of
the flux difference, and the strip margins of the translated-graph route.
The calculus of the graph flux formula, Banach existence, Herman's theorem
and graph separation are named sorries.
"""

from chemlean import *


# Part A: the global barrier from a bounded displacement (no topology but T1 to T3).


@theorem
def a_point_high_enough_is_mapped_above_the_circle():
    """c <= cmax, T > cmax + B, |T' - T| <= B give T' > c: f(U+) meets U+ (end step, h43 5(iii))."""
    c, cmax, B, T, T1 = unknown("c"), unknown("cmax"), unknown("B"), unknown("T"), unknown("T1")
    with given(c <= cmax, B >= 0, T > cmax + B, T1 >= T - B):
        return show(T1 > c)


@theorem
def a_point_low_enough_is_mapped_below_the_circle():
    """c >= cmin, T < cmin - B, |T' - T| <= B give T' < c: the same for U- and the low end."""
    c, cmin, B, T, T1 = unknown("c"), unknown("cmin"), unknown("B"), unknown("T"), unknown("T1")
    with given(c >= cmin, B >= 0, T < cmin - B, T1 <= T + B):
        return show(T1 < c)


@theorem
def a_contraction_has_at_most_one_fixed_point():
    """Uniqueness in Banach's step: e = |x1 - x2| with e <= k e and 0 <= k < 1 gives e = 0. Written (1-k) e <= 0."""
    e, k = unknown("e"), unknown("k")
    with given(e >= 0, k >= 0, k < 1, (1 - k) * e <= 0):
        return show(e <= 0)


@theorem
def the_extended_base_map_is_a_bijection_of_the_lift():
    """h41 Lemma B / h43 5(i): if b is bounded, periodic in lambda, Lip b <= k < 1, then x -> y - b(x) has one fixed point for each y."""
    return sorry(
        "Banach fixed point theorem on the complete space R^2 (existence half; uniqueness is the theorem above). "
        "Textbook, not read. The hypotheses are A1 and A2 of h41 on the whole extended cylinder, a join by reading"
    )


@theorem
def the_graph_of_a_continuous_function_cuts_the_cylinder_in_two():
    """U+ = {T > c(lambda)} and U- = {T < c(lambda)} are open, connected, disjoint, and cover Z minus C."""
    return sorry(
        "r3-k8-topology-graph-separation (a) and (b), proved by hand there from T1 to T3 "
        "(continuous images and products of connected sets are connected; a connected set in a disjoint union of two opens lies in one)"
    )


# Part B: mu = 0 from the flux, on graphs only (no Jordan theorem, no intersection property).


@theorem
def the_pointwise_identity_behind_the_graph_flux_formula():
    """d_r P + d_r Q psi' = (d_r P - d_theta Q) + (d_theta Q + d_r Q psi'); the last bracket is d/dtheta of Q(theta, psi + s)."""
    Pr, Qr, Qt, s1 = unknown("Pr"), unknown("Qr"), unknown("Qt"), unknown("s1")
    return show(Pr + Qr * s1 == (Pr - Qt) + (Qt + Qr * s1))


@theorem
def a_positive_density_and_a_nonzero_shift_give_a_nonzero_flux_difference_up():
    """mu > 0 and the mean density A(s) >= m > 0 on [0, mu]: Delta = -(integral of A) <= -m mu < 0. Written with W = integral of A >= m mu."""
    W, m, mu, Delta = unknown("W"), unknown("m"), unknown("mu"), unknown("Delta")
    with given(m > 0, mu > 0, W >= m * mu, Delta == -W):
        return show(Delta < 0)


@theorem
def a_positive_density_and_a_nonzero_shift_give_a_nonzero_flux_difference_down():
    """mu < 0: Delta = integral of A over [mu, 0] >= m |mu| > 0. Written with W >= m (-mu)."""
    W, m, mu, Delta = unknown("W"), unknown("m"), unknown("mu"), unknown("Delta")
    with given(m > 0, mu < 0, W >= m * (0 - mu), Delta == W, example=[m == 1, mu == -1, W == 1, Delta == 1]):
        return show(Delta > 0)


@theorem
def a_negative_density_gives_the_same_conclusion():
    """If a <= -m < 0 instead, Delta = -W with W <= -m mu for mu > 0, so Delta >= m mu > 0. The sign of a is not needed."""
    W, m, mu, Delta = unknown("W"), unknown("m"), unknown("mu"), unknown("Delta")
    with given(m > 0, mu > 0, W <= -(m * mu), Delta == -W, example=[m == 1, mu == 1, W == -1, Delta == 1]):
        return show(Delta > 0)


@theorem
def the_graph_flux_formula():
    """I(mu) - I(0) = - int_0^mu int_0^1 a(theta, psi(theta) + s) dtheta ds, for alpha = P dtheta + Q dr of class C^1, d alpha = a dtheta ^ dr, psi C^1 and periodic."""
    return sorry(
        "calculus, proved by hand in section 4 of the .md: differentiation under the integral sign "
        "(continuous s-derivative on a compact set), the identity above, and the fundamental theorem of calculus for the "
        "periodic function theta -> Q(theta, psi(theta) + s). Textbook, not read"
    )


@theorem
def the_image_loop_has_the_same_integral_as_the_shifted_graph():
    """int over theta -> (f(theta), psi(f(theta)) + mu) equals I(mu) when the lift of f is C^1 and f(theta + 1) = f(theta) + 1."""
    return sorry(
        "substitution rule: int_0^1 g(f(theta)) f'(theta) dtheta = G(f(0) + 1) - G(f(0)) = int_0^1 g, for g periodic and G' = g. "
        "Textbook, not read. Monotonicity of f is not used"
    )


@theorem
def herman_translated_graph_theorem():
    """Herman, Asterisque 144, VII 11.3: a C^4-small phi gives a pair (mu, psi) with F(theta, psi) = (f(theta), psi(f(theta)) + mu)."""
    return sorry(
        "Herman 11.3, statement read (page images) in r2-g4-herman-second-source; proof not read (its join P). "
        "No intersection property and no area form are assumed in 11.3. Constants c = 5, C2 = 0.154 of that leaf (join R)"
    )


@theorem
def the_threshold_without_the_intersection_property():
    """With Gamma = 1/4 and c = 5 the smallness threshold is c Gamma^2 = 5/16 (r2-g4-herman-second-source)."""
    return show(5 * (1 / 4) ** 2 == 5 / 16)


@theorem
def the_translated_graph_is_far_inside_the_strip():
    """|psi| <= C2 c Gamma/(6 sqrt 210) < C2 c Gamma/84 with sqrt 210 > 14; at C2 = 0.154, c = 5, Gamma = 1/4 this is below 1/400."""
    s = unknown("s")
    with given(s * s >= 210, s > 0, example=[s == 15]):
        sq = show(s > 14)
    num = (154 / 1000) * 5 * (1 / 4)
    return sq and show(num < 84 / 400) and show(14 * 14 < 210)


@theorem
def the_shifted_graphs_stay_in_the_chart():
    """|psi| < 1/400 and |mu| <= |phi|_C0 <= 1/2 (h43 Fix 1): every psi + s, s between 0 and mu, has |r| < 1, where alpha, a and E are used."""
    ps, sv, mu = unknown("ps"), unknown("sv"), unknown("mu")
    with given(ps < 1 / 400, ps > -1 / 400, mu <= 1 / 2, mu >= -1 / 2, sv <= 1 / 2, sv >= -1 / 2):
        return show(ps + sv < 1) and show(ps + sv > -1)


# Prints:
#
#     global barrier: Banach + bounded displacement + graph separation
#     mu = 0: translated graph + exactness on graph loops + one-signed density
#
@main
def summary():
    print("global barrier: Banach + bounded displacement + graph separation")
    print("mu = 0: translated graph + exactness on graph loops + one-signed density")
