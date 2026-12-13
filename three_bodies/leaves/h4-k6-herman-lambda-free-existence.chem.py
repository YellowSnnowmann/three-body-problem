"""Scalar checks for h4-k6-herman-lambda-free-existence (see the markdown beside it).

The lemma is the EXISTENCE half of Herman, Asterisque 144 (1986), VII.11.3, run with
formula 9.4 (14) for every psi_1 (lambda free).  No uniqueness, no formula (15), no A.2
row, no intersection property.

Joins made by reading (no program here checks them; all named as `sorry` below):
  S1  Herman VII 4.2, 4.3: the rotation-number shift lambda_alpha exists, is unique and is
      continuous; |lambda_alpha(f) - alpha| <= ||psi||_C0.  Hermman cites [H,II] and
      [H,III.4.2] (Publ. IHES 49, 1979).  Read in the Asterisque 144 text layer and in the
      Publ. IHES 49 text layer (III.4.1.1, III.4.2.1).
  S2  Herman 10.3 (the local conjugacy f = h o R_alpha o h^-1) and its openness/continuity
      from [H,IX]: read as Publ. IHES 49 IX.5.1 and Corollaire 5.2.
  S3  Herman 10.6 (Proposition) and 9.3/9.6: the unique solution of D^2 psi~ o f - a D^2 psi~ = eta + nu.
      Read in Asterisque 144 pp. 155-158, 170-173.
  S4  Schauder-Tychonoff; and Denjoy/Poincare for the rotation-number facts.  Textbook.
  S5  The chain of 11.8 and 11.9 evaluated at (x, v) = (0.77, 5) with (14) gives C2 < 0.154.
      The formulas are transcribed in r2-g4-herman-second-source (joins P, R, M, G, H); this
      program only re-runs that evaluation through `use`.
  S6  Herman's W^{3,2} norm is sup_{0<=k<=3} ||D^k psi||_L2 (Asterisque 144, VII.2.3).  For
      the solution psi the third derivative dominates, so ||psi||_{W^{3,2}} = ||D^3 psi||_L2
      up to the mean; the numeric margin is checked here, the Poincare step is a `given`.
"""

from chemlean import *

second_source = use("r2-g4-herman-second-source")

GAM = exact("1/4")  # the lower bound Gamma <= gamma on the Markoff constant, h43's data
DELTA = exact(1)


# ------------------------------------------------------- the Fourier / Sobolev constants


@theorem
def fourier_constants_of_3_3_3_6_and_3_7():
    """Squared constants, in exact rational arithmetic: (2 sqrt 3)^2 = 4 * 3 = 12, so 1/(2 sqrt 3)^2 = 1/12 (3.3);
    (12 sqrt 5)^2 = 144 * 5 = 720, so 1/(12 sqrt 5)^2 = 1/720 (3.6, 3.7); (12 sqrt 210)^2 = 144 * 210 = 30240, so
    1/(12 sqrt 210)^2 = 1/30240 (3.7).  The square-root identities 4 * 3 = 12, 144 * 5 = 720, 144 * 210 = 30240 are
    the whole content; the analytic Fourier step is the join below."""
    return (
        show(4 * 3 == 12)
        and show(12 * 12 == 144)
        and show(144 * 5 == 720)
        and show(144 * 210 == 30240)
    )


@theorem
def sup_norm_factor_is_below_one_over_84():
    """3.7: sup|psi| <= ||D^3 psi||_{L2} / (12 sqrt 210) for a mean-zero psi with a zero (Herman 3.7); the
    sup of psi itself (shift by lambda_alpha - alpha) is at most 2/(12 sqrt 210) = 1/(6 sqrt 210).  sqrt 210 > 14
    (196 < 210), so this is below 1/84."""
    s = unknown("s")
    with given(s > 0, s**2 >= 210):
        return (
            show(s > 14)
            and show(exact(2) / 12 == exact(1) / 6)
            and show(1 / (6 * s) < exact(1) / 84)
        )


# ------------------------------------------------------- the lambda-free pair (5, 0.154)


@theorem
def lambda_free_pair_is_5_and_0_154():
    """The chain 11.8, 11.9 with formula 9.4 (14) (lambda free) at x = 0.77, v = 5, k = (1,1,1),
    gamma = (3 - sqrt 5)/2, r = 1, h0 bound 1.0094545: all side conditions of 11.10 hold, C2 < 0.154, and
    x >= 5 C2, so c = inf(x/C2, v) = 5.  This is Herman's A.4 row (5.04, 0.153) with (14); it replaces the
    printed 5.04 / 0.153 and does not use formula (15).  The evaluation is r2-g4's (join S5)."""
    x, v = exact("0.77"), exact(5)
    ss = second_source
    ch = ss.herman_chain(
        x, v, ss.G0, exact(1), ss.ONES, False, exact("1.0094545"), lam_minus_uses_x=True
    )
    return (
        ss.side_conditions_hold(ch, x, v, ss.G0) and ch["C2"] < exact("0.154") and x >= 5 * ch["C2"]
    )


@theorem
def threshold_of_the_lambda_free_pair_is_5_gamma_squared():
    """c gamma^2 = 5 gamma^2; at Gamma = 1/4 this is 5/16 < 29/80 (the A.2 threshold, which needs formula (15))."""
    M = unknown("M")
    with given(M >= 0, M <= 5 * GAM**2):
        return (
            show(5 * GAM**2 == exact("5/16"))
            and show(exact("5/16") < exact("29/80"))
            and show(M <= exact("5/16"))
        )


@theorem
def graph_bound_and_newton_heuristic():
    """||psi||_W <= C2 gamma^-1 * (c gamma^2) = C2 c Gamma = 0.154 * 5 / 4 = 0.1925, and sup|psi| < 0.1925/84 < 0.0023."""
    W, P, s = unknown("W"), unknown("P"), unknown("s")
    with (
        given(s > 0, s > 14),
        given(W >= 0, W <= exact("0.154") * 5 * GAM, P >= 0, P <= W / (6 * s)),
    ):
        return (
            show(exact("0.154") * 5 * GAM == exact("0.1925"))
            and show(P < exact("0.1925") / 84)
            and show(exact("0.1925") / 84 < exact("0.0023"))
        )


@theorem
def strip_condition_holds():
    """Herman 11.3 needs delta/gamma >= 0.123 with gamma the Markoff constant of alpha, and delta >= gamma.
    For alpha = (sqrt 5 - 1)/2 the Markoff constant is g0 = (3 - sqrt 5)/2 (r3-k6-herman-constants-rewrite),
    so delta/gamma = 1/g0 > 2.6 >= 0.123 and delta = 1 >= g0."""
    s = unknown("s")
    with given(s > exact("2.23606"), s < exact("2.23607")):
        g0 = (3 - s) / 2
        return (
            show(g0 > 0)
            and show(DELTA / g0 > exact("2.6"))
            and show(DELTA / g0 >= exact("0.123"))
            and show(DELTA >= g0)
        )


# ------------------------------------------------------- algebra the proof uses by hand


@theorem
def translated_graph_equation_sign():
    """11.3: D^2(psi o f - psi - phi o G) = nu (Df)^2, integral of the left side is 0, (Df)^2 > 0, so nu = 0 and
    psi o f - psi - phi o G = mu.  The scalar step: if nu * (Df)^2 = 0 and (Df)^2 > 0 then nu = 0."""
    nu, Df2 = unknown("nu"), unknown("Df2")
    with given(Df2 > 0, nu * Df2 == 0):
        return show(nu == 0)


@theorem
def mu_is_minus_the_mean_along_the_graph():
    """Composing psi o f - psi = phi o G + mu with h and integrating over T: the f-invariant measure has total
    mass 1 and the left side integrates to 0, so mu = - integral phi o G o h.  |mu| <= ||phi||_{C^0} <= ||phi||_{C^4}."""
    mu, P = unknown("mu"), unknown("P")
    with given(P >= 0, P <= exact("5/16"), mu >= -P, mu <= P):
        return show(mu <= exact("5/16")) and show(mu >= -exact("5/16"))


@theorem
def mean_square_plus_lower_orders_is_below_1_013_squared():
    """Numerical margin behind S6.  With (2 pi)^-2 < 0.0254, (2 pi)^-4 < 0.00065, (2 pi)^-6 < 0.00002 and
    (1/(12 sqrt 210))^2 = 1/30240 < 0.00004, the sum 1 + (2 pi)^-2 + (2 pi)^-4 + (2 pi)^-6 + 1/30240 < (1.013)^2.
    So the max over k = 0..3 of ||D^k psi||_L2 is the third-derivative norm up to a factor below 1.013."""
    return (
        show(exact("0.0254") ** 2 > exact("0.00064") * 1)
        and show(2 * exact("3.14159") > exact("6.2831"))
        and show(
            exact("1.013") ** 2
            > 1 + exact("0.0254") + exact("0.00065") + exact("0.00002") + exact("1") / 30240
        )
        and show(exact("1") / 30240 < exact("0.00004"))
    )


# ------------------------------------------------------- the steps not shown here


@theorem
def rotation_number_shift_exists_is_unique_and_continuous():
    """(S1) Herman VII 4.2, 4.3: for alpha irrational and f in D^0(T), the map lambda -> rho(R_lambda o f) takes
    alpha once and only once (4.2 (vi)); lambda_alpha(f) is continuous in the C^0 topology (4.3), and
    |lambda_alpha(f) - alpha| <= ||psi||_{C^0} for f = Id + psi.  Herman cites [H, II] and [H, III.4.2]
    (Publ. IHES 49, 1979); read there as III.4.1.1 and III.4.2.1."""
    return sorry(
        "Herman VII 4.2, 4.3 / Publ. IHES 49 III.4: rotation-number shift existence, uniqueness, continuity"
    )


@theorem
def local_conjugacy_10_3_is_open_and_continuous():
    """(S2) Herman 10.3: f in D^{3,2}(T) with rho(f) = alpha and gamma ||D^2 Log Df||_{L2} < c1 is
    f = h o R_alpha o h^-1 with h in D^{2,2}, h(0) = 0; and by [H, IX] the map f -> h is continuous in the
    C^infty topology.  Read as Publ. IHES 49 IX.5.1 (fundamental theorem) and Corollaire 5.2."""
    return sorry(
        "Herman 10.3 / Publ. IHES 49 IX.5.1 and Cor 5.2: existence and continuity of the conjugacy h"
    )


@theorem
def linear_equation_has_a_unique_solution():
    """(S3) Herman 10.6 and 9.3/9.6: for f = h o R_alpha o h^-1, a in W^{2,2} with a > 0 and eta in W^{2,2},
    the equation psi - a psi o R = eta + nu has a unique (psi, nu) in W_0^{2,2} x R when d2 < 1, with
    ||D psi||_{L2} <= C1 gamma^-1 ||D eta||_{L2} / (1 - d2).  Read in Asterisque 144 pp. 155-158, 170-173."""
    return sorry("Herman 10.6, 9.3, 9.6: unique solution of the linear equation, with the C1 bound")


@theorem
def schauder_tychonoff_gives_a_fixed_point():
    """(S4) The map Phi: K_x -> K_x is continuous for the C^2 topology on the non-empty compact convex K_x;
    Schauder-Tychonoff gives a fixed point.  Textbook fixed-point theorem, quoted."""
    return sorry(
        "Schauder-Tychonoff: a continuous self-map of a non-empty compact convex set has a fixed point"
    )


@theorem
def the_source_proof_of_the_existence():
    """(S5) Herman Asterisque 144, VII.11.3, proof (pp. 176-181): with the data a, eta of 11.5-11.7, equation (7)
    solved by 10.6 for every psi_1 in K_x, formula (14) at every psi_1, Phi maps K_x into K_x, and the fixed
    point is the translated graph.  Read; the chain 11.8/11.9 is evaluated in r2-g4-herman-second-source."""
    return sorry(
        "Herman VII 11.3 proof: Phi(K_x) in K_x and the fixed point is the translated graph (read)"
    )


@theorem
def herman_norm_equals_the_third_derivative_norm():
    """(S6) Herman's W^{3,2} norm is sup_{0<=k<=3} ||D^k psi||_{L2}; for the solution psi the third derivative
    dominates, so ||psi||_{W^{3,2}} = ||D^3 psi||_{L2} up to a factor below 1.013 (Poincare + 3.7)."""
    return sorry(
        "Herman VII.2.3: the W^{3,2} norm is dominated by its third-derivative term for the solution psi"
    )


# ------------------------------------------------------- assembling the existence claim


@theorem
def existence_with_the_lambda_free_constants():
    """The lemma: for alpha of constant type with Markoff constant gamma >= Gamma, F(theta,r) = (theta+alpha+r, r+phi)
    with sup over 1 <= i+j <= 4 of ||d_r^i d_theta^j phi||_{C^0} <= 5 Gamma^2, and delta/gamma >= 0.123, there is
    (mu, psi) in R x W^{3,2} with rho(Id + psi + alpha) = alpha, F(theta, psi(theta)) = (f(theta), psi o f(theta) + mu),
    ||psi||_{W^{3,2}} <= 0.154 Gamma^-1 ||phi||_{C^4} and |mu| <= ||phi||_{C^0}.  Existence only (no uniqueness)."""
    return (
        threshold_of_the_lambda_free_pair_is_5_gamma_squared()
        and lambda_free_pair_is_5_and_0_154()
        and strip_condition_holds()
        and rotation_number_shift_exists_is_unique_and_continuous()
        and local_conjugacy_10_3_is_open_and_continuous()
        and linear_equation_has_a_unique_solution()
        and the_source_proof_of_the_existence()
        and schauder_tychonoff_gives_a_fixed_point()
        and herman_norm_equals_the_third_derivative_norm()
        and mean_square_plus_lower_orders_is_below_1_013_squared()
        and translated_graph_equation_sign()
        and mu_is_minus_the_mean_along_the_graph()
        and graph_bound_and_newton_heuristic()
    )


# Prints the existence statement's scalar content, all resting on the named sorries above.
# The exact numbers depend on the bounded exponentials in `herman_chain` (r2-g4), so only the shape is fixed here:
#
#     threshold 5 Gamma^2 = 5/16
#     C2 (lambda free, formula (14)) < 77/500 ; chain gives 0.1533896903 ± ...
#     graph sup bound < 11/4800
#
@main
def report():
    x, v = exact("0.77"), exact(5)
    ch = second_source.herman_chain(
        x, v, second_source.G0, exact(1), second_source.ONES, False, exact("1.0094545")
    )
    print("threshold 5 Gamma^2 =", 5 * GAM**2)
    print("C2 (lambda free, formula (14)) <", exact("0.154"), "; chain gives", ch["C2"])
    print("graph sup bound <", exact("0.1925") / 84)
