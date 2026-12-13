"""Scalar steps of h4-k6-herman-moser-complete-proof (see the markdown beside it).

Joins by reading, which no program here checks:

  (M)  Theorem M, the Moser-Ruessmann finite-smoothness exact twist theorem. The STATEMENT was read from
       Liu & Wang, "Moser's twist theorem revisited", arXiv:2502.10969v3 (Theorem 1 and its hypotheses;
       attribution there to Ruessmann 1970 (C^{4+beta}) and Ruessmann-Herman 1983 (C^{3+beta}), Moser 1962
       (C^{333})). The PROOF was NOT read. Named sorry `moser_ruessmann_finite_smoothness_twist_theorem`.
  (D)  `constant_type_implies_a_diophantine_bound`: bounded partial quotients <=> |q alpha - p| >= gamma/q.
       Read from Liu-Wang (their set C) and r3-k6-herman-qualitative-suffices section 2 (Herman's Markoff
       constant gamma = inf_q q^2 |alpha - p/q|).
  (G)  `exactness_gives_a_generating_function`: an exact area-preserving twist map of the annulus is defined
       by a single S(x,X) with y = S_x, Y = -S_X. Implicit function theorem plus closedness of the primitive;
       plain calculus, from memory, not looked up.
  (P)  `d <= d^beta` for 0 < d <= 1, 0 < beta <= 1: supplied as the `given` of the two Holder-seminorm
       theorems below (the prover wants rational cases), as in the sibling qualitative-suffices leaf.

Everything else below is exact arithmetic or a one-line implication. No float literal is compared anywhere.
"""

from chemlean import *

# ---------------------------------------------------------------- section 5: regularity embeddings


@theorem
def c5_norm_dominates_c4_norm():
    """B1. The recursive C^m norm is a sum of non-negative terms, and every term of ||g||_{C^4} is a term of
    ||g||_{C^5}; so ||g||_{C^4} <= ||g||_{C^5}. Scalar form: a <= a + b for a, b >= 0."""
    a, b = unknown("a"), unknown("b")
    with given(a >= 0, b >= 0):
        return show(a <= a + b)


@theorem
def third_derivative_holder_seminorm_bounded_by_c4_norm():
    """B2. g in C^4, L = sup|D^4 g| <= ||g||_{C^4}. For two points at distance d, |D^3 g(x) - D^3 g(y)| <= L d.
    If d <= 1 and 0 < beta <= 1 then d <= d^beta, so the difference is <= L d^beta; if d > 1 it is
    <= 2 sup|D^3 g| <= 2 ||g||_{C^4} d^beta. Hence the beta-Holder seminorm of D^3 g is <= 2 ||g||_{C^4}.
    The proxy X plays the role of d^beta (the prover wants rational cases, so d^beta is not written)."""
    diff, L, g4, d, X = unknown("diff"), unknown("L"), unknown("g4"), unknown("d"), unknown("X")
    with given(d > 0, d <= 1, d <= X, L >= 0, g4 >= L, g4 >= 0, diff >= 0, diff <= L * d):
        near = show(diff <= L * X) and show(g4 * X >= L * X)
    with given(d > 1, X >= 1, g4 >= 0, diff >= 0, diff <= 2 * g4):
        far = show(diff <= 2 * g4 * X)
    return near and far


@theorem
def fourth_derivative_holder_seminorm_bounded_by_c5_norm():
    """B3. Same one order up: D^4 g is Lipschitz with constant sup|D^5 g| <= ||g||_{C^5}, so the beta-Holder
    seminorm of D^4 g is <= 2 ||g||_{C^5}. Hence C^5 ⊂ C^{4+beta} and C^5 ⊂ C^{3+beta}, each with constant 1
    on the top Holder part and 1 on the sup part (sum <= 3 ||g||_{C^5})."""
    diff, L, g5, d, X = unknown("diff"), unknown("L"), unknown("g5"), unknown("d"), unknown("X")
    with given(d > 0, d <= 1, d <= X, L >= 0, g5 >= L, g5 >= 0, diff >= 0, diff <= L * d):
        near = show(diff <= L * X) and show(g5 * X >= L * X)
    with given(d > 1, X >= 1, g5 >= 0, diff >= 0, diff <= 2 * g5):
        far = show(diff <= 2 * g5 * X)
    return near and far


# ---------------------------------------------------------------- section 4: the twist survives


@theorem
def twist_survives_a_small_P():
    """A(i). dX/dy = Omega'(y) + P_y with Omega' >= tau_0 > 0 and |P_y| <= ||P||_{C^r} <= eps_0. When
    eps_0 <= tau_0/2 the twist stays above tau_0/2."""
    tau0, eps, py = unknown("tau0"), unknown("eps"), unknown("py")
    with given(tau0 > 0, eps > 0, eps <= tau0 / 2, py >= -eps, py <= eps):
        return show(tau0 + py >= tau0 / 2) and show(tau0 / 2 > 0)


# ---------------------------------------------------------------- section 6: constants


@theorem
def the_square_root_of_five_is_pinned():
    """s = sqrt 5 satisfies 2.236 < s < 2.237 (2.236^2 = 4.999696 < 5 < 5.004169 = 2.237^2)."""
    return show(exact("2236/1000") ** 2 < 5) and show(exact("2237/1000") ** 2 > 5)


@theorem
def golden_markoff_constant_is_positive():
    """gamma0 = (3 - s)/2 with s = sqrt 5. Since s < 2.237 < 5/2, gamma0 > (3 - 5/2)/2 = 1/4 > 0.
    (The exact value gamma0 = inf_q q^2 |gamma0 - p/q| is proved in the two sibling leaves; not repeated.)"""
    s = unknown("s")
    with given(s > exact("2236/1000"), s < exact("2237/1000")):
        return show(3 - s > 0) and show((3 - s) / 2 > 0) and show((3 - s) / 2 > exact("1/4"))


@theorem
def the_moser_threshold_is_positive_for_our_data():
    """C3. eps_0 = eps_0(gamma, tau, tau_0, M0, a, b, r) depends only on its arguments and is positive for
    positive gamma; for our data gamma = g0 > 0, tau_0 = M0 = 1, r = 4, so eps_0 > 0. Only positivity is
    used (no numeric value is known)."""
    g, e0 = unknown("g"), unknown("e0")
    with given(g > 0, e0 > 0):
        return show(e0 > 0) and show(g > 0)


@theorem
def a_c5_threshold_in_p():
    """Lemma Q of r3-k6-herman-qualitative-suffices, with the factor 3 of B3: if ||phi_p||_{C^5} <= K p with K
    free of p and 3 K p <= eps_0, then ||phi_p||_{C^{3+beta}} <= 3 ||phi_p||_{C^5} <= eps_0, so Theorem M
    applies at rotation number alpha for all p <= p0 = min(1, eps_0 / (3 K))."""
    M, K, p, e0 = unknown("M"), unknown("K"), unknown("p"), unknown("e0")
    with given(K > 0, e0 > 0, p > 0, p <= 1, 3 * K * p <= e0, M >= 0, K * p >= M):
        return show(K * p >= M) and show(e0 >= 3 * M) and show(e0 >= M)


# ---------------------------------------------------------------- section 7: generating function


@theorem
def the_pure_twist_map_has_generating_function():
    """S_0(x,X) = -(X - x - alpha)^2 / 2. Then S_x = X - x - alpha =: y, so X = x + alpha + y, and
    Y = -S_X = X - x - alpha = y. This is the integrable twist-1 map."""
    x, X, alpha = unknown("x"), unknown("X"), unknown("alpha")
    y = X - x - alpha
    s_x = X - x - alpha
    s_X = -(X - x - alpha)
    return show(y == s_x) and show(-s_X == y) and show(x + alpha + y == X)


@theorem
def twist_is_the_reciprocal_of_the_mixed_derivative():
    """S_{xX} = d/dX (X - x - alpha) = 1, and dX/dy = 1 / S_{xX} = 1; nonzero mixed derivative = twist."""
    s_xX, dxdy = unknown("s_xX"), unknown("dxdy")
    with given(s_xX == 1, dxdy * s_xX == 1):
        return show(s_xX != 0) and show(dxdy == 1)


@theorem
def the_perturbed_map_from_a_generating_function():
    """S = S_0 - V(x,X) with V small. Then y = S_x = (X - x - alpha) - V_x, so X = x + alpha + y + V_x; and
    Y = -S_X = (X - x - alpha) + V_X = y + V_X. The displacement (P, Q) of section 4 is (V_x, V_X)."""
    x, X, alpha, vx, vX = unknown("x"), unknown("X"), unknown("alpha"), unknown("vx"), unknown("vX")
    y = X - x - alpha - vx
    return show(x + alpha + y + vx == X) and show(y + vX == X - x - alpha - vx + vX)


# ---------------------------------------------------------------- the read theorem and the read joins


@theorem
def moser_ruessmann_finite_smoothness_twist_theorem():
    """Theorem M. A = T x [a,b], alpha Diophantine of type (gamma, tau), F : A -> T x R an exact symplectic
    diffeomorphism onto its image of twist form (tau_0 <= dX/dy <= M0), displacement delta from the integrable
    (x + alpha + y, y) in C^r. There is eps_0 = eps_0(gamma, tau, tau_0, M0, a, b, r) > 0 such that
    delta <= eps_0 gives an essential invariant circle, graph of a C^{r-1+beta} function, rotation number
    alpha. Printed cases: Ruessmann 1970 r = 4 (C^{4+beta}); Ruessmann-Herman 1983 r = 3 (C^{3+beta}).
    Statement read (Liu-Wang arXiv:2502.10969v3); proof NOT read."""
    return sorry(
        "Moser-Ruessmann finite-smoothness exact twist theorem: statement read from Liu-Wang "
        "arXiv:2502.10969v3 (Ruessmann 1970 C^{4+beta}; Ruessmann-Herman 1983 C^{3+beta}); proof not read"
    )


@theorem
def constant_type_implies_a_diophantine_bound():
    """C1. alpha of constant type with partial quotients bounded by A admits gamma = gamma(A) > 0 with
    |q alpha - p| >= gamma / q for all integers p and all q >= 1 (Legendre: bounded partial quotients <=>
    |alpha - p/q| >= gamma/q^2). Read from Liu-Wang and r3-k6-herman-qualitative-suffices section 2."""
    return sorry(
        "bounded partial quotients <=> |q alpha - p| >= gamma/q (Legendre); read, not re-proved"
    )


@theorem
def exactness_gives_a_generating_function():
    """D. An exact area-preserving twist map of the annulus is defined by a single-valued S(x,X) with
    y = S_x, Y = -S_X, whence Y dX - y dx = -dS is exact, and dX/dy = 1/S_{xX}. Implicit function theorem
    plus closedness of the primitive; plain calculus, from memory, not looked up."""
    return sorry(
        "exact twist map on the annulus is defined by one S(x,X) (implicit function theorem; closed primitive)"
    )


@theorem
def the_lemma_h4_k6_herman_moser_complete_proof():
    """Collects the scalar steps. The lemma itself is conditional on the read Theorem M and the two read
    joins; the markdown states the reduction and the honest status (proved-conditional, strict closure no)."""
    return (
        c5_norm_dominates_c4_norm()
        and third_derivative_holder_seminorm_bounded_by_c4_norm()
        and fourth_derivative_holder_seminorm_bounded_by_c5_norm()
        and twist_survives_a_small_P()
        and the_square_root_of_five_is_pinned()
        and golden_markoff_constant_is_positive()
        and the_moser_threshold_is_positive_for_our_data()
        and a_c5_threshold_in_p()
        and the_pure_twist_map_has_generating_function()
        and twist_is_the_reciprocal_of_the_mixed_derivative()
        and the_perturbed_map_from_a_generating_function()
        and moser_ruessmann_finite_smoothness_twist_theorem()
        and constant_type_implies_a_diophantine_bound()
        and exactness_gives_a_generating_function()
    )
