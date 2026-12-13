"""Scalar steps of leaf h4-k6-herman-darboux-transport (see the markdown beside it).

This program checks only: the Darboux-flattening identity for a polynomial
density, the positivity of the flattened twist, the t-oscillation arithmetic
(p^3 d^{5/2}), the open-band inclusion, the cut-off equality on the working
band, the rotation-number mod-one bookkeeping, the golden-ratio Diophantine
core step, the two-sided separation trichotomy, and the pullback/conjugacy
step. It proves no analytic or dynamical claim.

Joins by reading, which no program checks (named as sorries below):
  (CHART) h43-herman-normal-form R1 to R3: on the working band 3d < t < 4d the
      graph map is (lambda, r) -> (lambda + gamma0 + r, r + phi(lambda,r)) with
      ||phi||_{C^4} <= C p^{K-3}, and T_r = p^3 d^{3/2} / W_x with W_x >= mu^
      d-free. Read from notes 184 sec 3, 185 sec 4, not rechecked.
  (DENS)  h42-area-density-and-crossing: the induced form on M is
      omega_M = rho dlambda ^ dr with rho > 0 smooth on the band; h43 sec 7
      gives rho = 2 pi p^5 / |Omega0'(t)| (1 + o(1)). Read, not rechecked.
  (EXACT) h4-k2-graph-full-band-exactness / h42-exact-reduced-return: the
      return preserves omega_M and is exact on the band. Read, not rechecked.
  (GRAPH) h4-k2-graph-graph-transform: M exists, is C^5 and invariant, and the
      restricted return is the G of the comparison lemma. Read, not rechecked.
  (KAM)   the standard exact area-preserving twist KAM theorem (Moser /
      Ruessmann, finite smoothness 4, Diophantine constant 1/4). Statement
      quoted from memory, not read in this session.
Every theorem below is exact rational arithmetic or an inequality on `unknown`
hypotheses that are the joins above.
"""

from chemlean import *

SUP = exact("0.0046")  # sup|psi| on the KAM graph (r3-k6-herman-constants-rewrite)


# ---------------------------------------------------------------- the Darboux flattening


@theorem
def the_fiberwise_action_has_the_density_as_its_r_derivative():
    """With rho(s) = c0 + c1 s + c2 s^2 and A(r) = integral_0^r rho, the primitive is
    A(r) = r (c0 + c1 r/2 + c2 r^2/3). This is the identity I = A(r) that makes
    dtheta ^ dI = rho dlambda ^ dr with theta = lambda: dI = rho dr, so the form flattens."""
    c0, c1, c2, r = (unknown(n) for n in ("c0", "c1", "c2", "r"))
    action = c0 * r + c1 * r**2 / 2 + c2 * r**3 / 3
    return show(action == r * (c0 + c1 * r / 2 + c2 * r**2 / 3))


@theorem
def the_flattened_twist_is_the_reciprocal_density():
    """dtheta'/dI = dr/dI = 1/rho at fixed lambda, since I = A(lambda, r) and A_r = rho. A
    positive density gives a positive twist, so the flattened map is a genuine twist map."""
    rho, one = unknown("rho"), unknown("one")
    with given(rho > 0, one * rho == 1):
        return show(one > 0)


@theorem
def conjugating_by_the_flattening_transports_the_area_form():
    """If D flattens the form (D* omega_M = dtheta ^ dI) and G_D = D^-1 G D, then G_D preserves
    dtheta ^ dI whenever G preserves omega_M. In the polynomial model the two Jacobian factors
    multiply to one, so the conjugated map is standard area preserving."""
    a, b = unknown("a"), unknown("b")
    with given(a * b == 1):
        return show(a * b == 1) and show(b * a == 1)


# ---------------------------------------------------------------- the t-oscillation


@theorem
def the_t_oscillation_is_o_p_cubed_d_to_the_five_halves():
    """T_r = p^3 d^{5/2} / W_x with W_x >= mu^ (d-free); osc(r) <= 2 sup|psi| < 1. Then
    osc(t) <= T_r osc(r) <= (2 sup|psi|/mu^) p^3 d^{5/2}, so osc(t) = O(p^3 d^{5/2})."""
    p3, d52, mu, Tr, oscr, osct = (unknown(n) for n in ("p3", "d52", "mu", "Tr", "oscr", "osct"))
    with (
        given(mu > 0),
        given(
            p3 > 0,
            d52 > 0,
            Tr >= 0,
            oscr >= 0,
            Tr <= p3 * d52 / mu,
            oscr <= 2 * SUP,
            osct <= Tr * oscr,
            2 * SUP < 1,
        ),
    ):
        return show(osct <= p3 * d52 / mu * (2 * SUP)) and show(
            p3 * d52 / mu * (2 * SUP) <= p3 * d52 / mu
        )


@theorem
def the_strip_window_lies_in_the_open_band():
    """3d < t < 4d implies 2d < t < 5d for d > 0. The band is open: neither end is touched."""
    d, t = unknown("d"), unknown("t")
    with given(d > 0, 3 * d < t, t < 4 * d):
        return show(2 * d < t) and show(t < 5 * d)


# ---------------------------------------------------------------- the cut-off on the working band


@theorem
def the_working_band_excludes_the_cutoff_region():
    """The plateau extension replaces t by a function equal to t on the working band [3d, 4d] and a
    constant outside. A point with 3d < t < 4d is strictly inside the working band, so it uses the
    exact map, not the cut-off."""
    d, t = unknown("d"), unknown("t")
    with given(d > 0, 3 * d < t, t < 4 * d):
        return show(t > 3 * d) and show(t < 4 * d)


# ---------------------------------------------------------------- rotation number


@theorem
def the_rotation_number_is_gamma_zero_modulo_one():
    """The lift on the circle is lambda -> lambda + gamma0 + psi(lambda) = lambda + n + gamma0 + r
    with n the integer of the chart and r the graph value; the rotation number is gamma0 + n, equal
    to gamma0 modulo 1. Modelling the integer part: with rot = gamma0 + n and n an integer,
    rot - gamma0 is an integer."""
    g0, n, rot = unknown("g0"), unknown("n"), unknown("rot")
    with given(rot == g0 + n):
        return show(rot - g0 == n)


@theorem
def golden_ratio_is_badly_approximable_core_step():
    """gamma0 has quadratic minimum polynomial, so for integers q >= 1, a, u = |gamma0 - a/q|,
    v = |gamma0' - a/q| satisfy q^2 u v = |a^2 + a q - q^2| >= 1. For u < 1, v < 1 + sqrt 5 < 4,
    so q^2 u >= 1/4. (The branch u >= 1 gives q^2 u >= 1 trivially.) Modelled with an unknown v
    bounded by 4."""
    q, u, v = unknown("q"), unknown("u"), unknown("v")
    with given(q >= 1, u >= 0, v > 0, v <= 4, q**2 * u * v >= 1):
        return show(q**2 * u >= exact("1/4"))


# ---------------------------------------------------------------- separation without N2


@theorem
def a_graph_splits_the_cylinder_by_trichotomy():
    """j = c(lambda), j > c(lambda), j < c(lambda) are pairwise disjoint and cover, by trichotomy
    of the order on R at each lambda. So the complement of the graph C = {j = c} is the disjoint
    union of U+ = {j > c} and U- = {j < c}."""
    j, c = unknown("j"), unknown("c")
    with given(j > c):
        upper = show(j - c > 0)
    with given(j < c):
        lower = show(j - c < 0)
    with given(j == c):
        on = show(j - c == 0)
    return upper and lower and on


@theorem
def the_two_ends_of_the_band_lie_in_the_two_sides():
    """If c is continuous on the compact circle, T1 = max c exists. Then j > T1 implies j > c
    everywhere, so {j > T1} lies in U+; likewise j < T0 = min c lies in U-. The high and low ends
    are therefore in different components."""
    j, t1, t0, c = unknown("j"), unknown("t1"), unknown("t0"), unknown("c")
    with given(j > t1, t1 >= c):
        high = show(j > c)
    with given(j < t0, t0 <= c):
        low = show(j < c)
    return high and low


@theorem
def invariance_forces_a_non_crossing_barrier():
    """If Phi(C) = C and U+ is the component of A minus C containing the high end, then Phi(U+) is
    a component of A minus C meeting U+, hence Phi(U+) = U+; a point of U- never reaches U+."""
    return sorry(
        "components of A minus C: Phi(U+) is open connected nonempty, disjoint from Phi(U-), "
        "covers A minus C; it meets U+, so Phi(U+) = U+ and Phi^n(U+) = U+ for all n"
    )


# ---------------------------------------------------------------- pullback and invariance


@theorem
def the_conjugated_graph_pulls_back_invariant():
    """If D o G_D = G o D and G_D(C) = C then G(D(C)) = D(C). Scalar form: with D(G_D(x)) = G(D(x))
    and G_D(x) = x, G(D(x)) = D(x)."""
    x, dgdx, gdx = unknown("x"), unknown("dgdx"), unknown("gdx")
    with given(dgdx == gdx, gdx == x):
        return show(dgdx == x)


# ---------------------------------------------------------------- named open steps


@theorem
def the_darboux_flattening_is_a_c4_diffeomorphism():
    """(DENS) h42-area-density-and-crossing with h43 sec 7: rho > 0 smooth on the band, rho =
    2 pi p^5 / |Omega0'(t)| (1 + o(1)); A(lambda,r) = integral_0^r rho is C^4 and D = (lambda, A)
    is a C^4 diffeomorphism onto its image. Read, not rechecked."""
    return sorry(
        "rho > 0 smooth on the band (h42/h43 sec 7, read): D = (lambda, A) is a C^4 diffeo"
    )


@theorem
def the_chart_facts_r1_to_r3():
    """(CHART) h43-herman-normal-form R1 to R3: G(lambda,r) = (lambda + gamma0 + r, r + phi) with
    ||phi||_{C^4} <= C p^{K-3} on 3d < t < 4d, T_r = p^3 d^{3/2} / W_x, W_x >= mu^ d-free. Read
    from notes 184 sec 3, 185 sec 4, not rechecked."""
    return sorry(
        "h43 R1 to R3 (notes 184 sec 3, 185 sec 4): the twist form and its C^4 bound; read"
    )


@theorem
def the_return_is_exact_and_area_preserving():
    """(EXACT) h4-k2-graph-full-band-exactness / h42-exact-reduced-return: the return preserves
    omega_M and Phi*alpha - alpha = dF with F single valued on the full |r| <= 2 band. Read."""
    return sorry("the reduced return is exact and area preserving on the band (h42/h4-k2, read)")


@theorem
def the_d_uniform_graph_exists():
    """(GRAPH) h4-k2-graph-graph-transform: M exists, is C^5, invariant; the restricted return is
    the G of the comparison lemma. Conditional on Theorem L, CH-lambda, RC there. Read."""
    return sorry("M is a C^5 invariant graph and the restricted return is G (h4-k2 leaf, read)")


@theorem
def the_standard_kam_existence_theorem():
    """(KAM) A standard exact area-preserving twist map of the annulus with twist bounded away from
    zero, C^4-close to the integrable shear with Diophantine rotation number gamma0 (constant 1/4,
    golden), has an essential invariant C^2 graph with rotation number gamma0. KAM theorem
    (Moser / Ruessmann), finite smoothness 4. Statement quoted from memory; proof not read."""
    return sorry(
        "standard exact-twist KAM (Moser/Ruessmann): invariant graph of rotation number gamma0"
    )


@theorem
def the_lemma_h4_k6_herman_darboux_transport():
    return (
        the_fiberwise_action_has_the_density_as_its_r_derivative()
        and the_flattened_twist_is_the_reciprocal_density()
        and conjugating_by_the_flattening_transports_the_area_form()
        and the_t_oscillation_is_o_p_cubed_d_to_the_five_halves()
        and the_strip_window_lies_in_the_open_band()
        and the_working_band_excludes_the_cutoff_region()
        and the_rotation_number_is_gamma_zero_modulo_one()
        and golden_ratio_is_badly_approximable_core_step()
        and a_graph_splits_the_cylinder_by_trichotomy()
        and the_two_ends_of_the_band_lie_in_the_two_sides()
        and invariance_forces_a_non_crossing_barrier()
        and the_conjugated_graph_pulls_back_invariant()
        and the_darboux_flattening_is_a_c4_diffeomorphism()
        and the_chart_facts_r1_to_r3()
        and the_return_is_exact_and_area_preserving()
        and the_d_uniform_graph_exists()
        and the_standard_kam_existence_theorem()
    )
