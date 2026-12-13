"""Scalar content of h4-k6-herman-c5-to-holder-reduction (see the markdown beside it).

Joins that no program here checks:

  (R)  R1 to R3 of h43-herman-normal-form, read there (from notes 184 sec 3 and 185 sec 4):
       W = p^3 omega~ is C^k on the band with norm <= M free of p and |W_t| >= mu > 0; the
       graph error h - z_* is BOUNDED in C^k (R3-lite); tau is O(p^sigma) in C^k (R1) and
       b = p^3[omega_m(t,h) - omega_m(t,z_*)] + p^3 omega_e is O(p^sigma) in C^k with
       sigma = 4 (R2's z-derivative O(p^4) times a bounded graph). This is the ONE read
       input, the program's only sorry, `R1_to_R3_of_h43_reduced`.
  (K)  the C^k calculus (markdown sec 4.2): the order-k composition bound (Lemma A, k = 4, 5),
       the inverse chart in C^k (Lemma B) and the mean value integral in C^k (Lemma C). Hand
       proofs in the markdown, from the chain rule, Leibniz and the parametrised inverse
       function theorem. JOINS, not sorries: a shown step is not a `sorry`. The program
       checks their scalar content only, named below.
  (T)  textbook: the chain rule and Leibniz rule for the recursive C^k norm; the mean value
       inequality on a convex set; the inverse function theorem with a parameter (C^1 form).
       Used, not re-proved.
  (N)  the norm conventions (markdown sec 2): recursive C^k norm, and
       Holder norm = C^k norm + [D^k .]_beta.
  (E)  d <= d^beta for 0 < d <= 1, 0 < beta <= 1 (real exponent, given).

Everything else below is exact arithmetic or a one-line implication. No float is used.
"""

from chemlean import *

# uv run chemlean three_bodies/leaves/h4-k6-herman-c5-to-holder-reduction.chem.py
#   -> not finished (16 theorems; resting 4 on sorry, 13 on assumptions)
# uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-c5-to-holder-reduction.chem.py
#   -> lists one gap, 'R1_to_R3_of_h43_reduced', waited for by 'the_displacement_is_small_in_c4',
#      'the_displacement_is_small_in_c5' and 'the_lemma_h4_k6_herman_c5_to_holder_reduction'.


# Part A (markdown sec 3): the Holder embedding. The scalar case split, for a general order;
# called for k = 4 (giving C^{4+beta}) and k = 3 (giving C^{3+beta}).


@theorem
def the_holder_seminorm_of_the_kth_derivative_is_bounded_by_the_c_k_plus_one_norm():
    """Let g = d^alpha phi, |alpha| = k, and d = |x - y| the distance of two points of A_1
    (periodic in lambda; joined by a segment in the convex lift). If d <= 1:
    |g(x) - g(y)| <= L d <= L d^beta, with L = sup|Dg| <= ||phi||_{C^{k+1}}; so it is at most
    L X with X = d^beta >= d. If d > 1: |g(x) - g(y)| <= 2 sup|g| <= 2 ||phi||_{C^k}
    <= 2 ||phi||_{C^{k+1}}, and d^beta >= 1, so it is at most 2 g0 X. The case split is shown
    in scalars; `d <= d^beta for 0 < d <= 1` is the only real-exponent fact (given, E)."""
    diff, L, g0, d, X = unknown("diff"), unknown("L"), unknown("g0"), unknown("d"), unknown("X")
    with given(d > 0, d <= 1, d <= X, L >= 0, diff >= 0, diff <= L * d):
        near = show(diff <= L * X)
    with given(d > 1, X >= 1, g0 >= 0, diff >= 0, diff <= 2 * g0):
        far = show(diff <= 2 * g0 * X)
    return near and far


@theorem
def the_c_k_plus_beta_norm_is_at_most_three_times_the_c_k_plus_one_norm():
    """||phi||_{C^{k+beta}} = ||phi||_{C^k} + [D^k phi]_beta, with
    ||phi||_{C^k} <= ||phi||_{C^{k+1}} and [D^k phi]_beta <= 2 ||phi||_{C^{k+1}}: at most
    3 ||phi||_{C^{k+1}}. For k = 4, C^5 is contained in C^{4+beta}; for k = 3, C^4 is
    contained in C^{3+beta}."""
    nk, nk1, semi = unknown("nk"), unknown("nk1"), unknown("semi")
    with given(nk >= 0, nk1 >= 0, nk <= nk1, semi >= 0, semi <= 2 * nk1):
        return show(nk + semi <= 3 * nk1)


# Scalar content of the C^k calculus (join J2 in the markdown).


@theorem
def composition_constants_recursion_a_k():
    """The composition constant of Lemma A (markdown sec 4.2):
    A_k = 1 + m n 2^(k-1) A_(k-1) with m = n = 2: A_1..A_5 = 5, 41, 657, 21025, 1345601. The
    sharper convention A'_k = 1 + 2^(k-1) A'_(k-1) gives A'_1..A'_5 = 2, 5, 21, 169, 2705.
    Both are finite and free of p; only finiteness is used."""
    return (
        show(1 + 4 * 1 * 1 == 5)
        and show(1 + 4 * 2 * 5 == 41)
        and show(1 + 4 * 4 * 41 == 657)
        and show(1 + 4 * 8 * 657 == 21025)
        and show(1 + 4 * 16 * 21025 == 1345601)
        and show(1 + 1 * 1 == 2)
        and show(1 + 2 * 2 == 5)
        and show(1 + 4 * 5 == 21)
        and show(1 + 8 * 21 == 169)
        and show(1 + 16 * 169 == 2705)
    )


@theorem
def leibniz_count_for_a_product_in_c5():
    """Leibniz at k = 5: ||fg||_{C^5} <= 2^5 ||f||_{C^5} ||g||_{C^5}. The factor 2^5 = 32 is
    what a product of two C^5 functions costs (and 2^4 = 16 at k = 4); it is free of p."""
    return show(2**5 == 32) and show(2**4 == 16)


@theorem
def the_inverse_chart_gains_p_cubed_per_r_derivative():
    """Lemma B (markdown sec 4.2): d_lambda^j d_r^m T = p^(3m) (d_lambda^j d_s^m u), so each
    r-derivative brings p^3 and nothing else; for 0 < p <= 1 each p^(3m), m = 1..5, is at
    most p^3, and p^3 <= 1."""
    p = unknown("p")
    with given(p > 0, p <= 1):
        return (
            show(p**3 <= 1)
            and show(p**6 <= p**3)
            and show(p**9 <= p**3)
            and show(p**12 <= p**3)
            and show(p**15 <= p**3)
        )


@theorem
def the_three_pieces_add_to_four_b_power_k():
    """Markdown sec 4.3: P_a is O(p^sigma) in C^k and P_b1, P_b2 are each O(p^sigma) in C^k,
    so the bracket in phi = p^-3 (P_a + P_b1 + P_b2) is O(p^sigma) with the split count 2 + 2
    = 4 for the two b-pieces (each a difference of two b-compositions). The single factor p^-3
    then gives p^{sigma-3}."""
    tb1, tb2 = unknown("tb1"), unknown("tb2")
    with given(tb1 >= 0, tb2 >= 0, tb1 <= 2, tb2 <= 2):
        return show(tb1 + tb2 <= 4)


# Part B (markdown sec 4): the smallness, and the SHARPENING that the needed power is sigma = 4,
# not sigma = 9. Two extra facts: the sup norm of phi is exactly p^-3 times the lambda-jump of b
# (the necessity of the graph input), and a bounded graph already supplies sigma = 4.


@theorem
def the_displacement_power_sigma_minus_three_is_at_most_p():
    """Markdown sec 4.4: ||phi_p||_{C^k} <= C' p^{sigma-3} whenever ||tau||_{C^k},
    ||b||_{C^k} <= C p^sigma. For sigma = 4 (a BOUNDED C^k graph, sec 4.1) this is C' p; for
    sigma = 9 it is C' p^6. Both are <= C' p for 0 < p <= 1, so the weaker demand sigma = 4 is
    enough. (The earlier round-4 text used sigma = 9 via an O(p^J) refinement that is not
    needed.)"""
    p = unknown("p")
    with given(p > 0, p <= 1):
        return show(p**1 <= p) and show(p**6 <= p)


@theorem
def the_bracket_of_phi_is_pinned_by_the_lambda_jump_of_b():
    """Markdown sec 5, the sharp C^0 sandwich. The exact bracket U = W(lambda_+,
    T + tau^) - W(lambda, T) of phi = p^-3 U satisfies
        Delta_b - (delta_a + delta_tau) <= U <= Delta_b + (delta_a + delta_tau),
    where Delta_b = sup|b(lambda + gamma0 + r, T) - b(lambda, T)| is the lambda-jump of b, delta_a
    bounds the lambda-free jump a(T + tau^) - a(T), and delta_tau bounds
    b(lambda_+, T + tau^) - b(lambda_+, T). So |U - Delta_b| <= delta_a + delta_tau, i.e.
    sup|phi_p| = p^-3 Delta_b + O(p^{N-3}). Only the lambda-jump of b enters the leading term;
    sup|b|, the size of W and the smallness of tau do not."""
    u, db, da, dt = unknown("u"), unknown("db"), unknown("da"), unknown("dt")
    with given(u >= 0, db >= 0, da >= 0, dt >= 0, u >= db - (da + dt), u <= db + (da + dt)):
        return show(u - db <= da + dt) and show(db - u <= da + dt)


@theorem
def the_lambda_jump_of_b_is_forced_below_by_the_sup_norm_of_phi():
    """Markdown sec 5, necessity. If ||phi_p||_{C^0} <= K p then the lambda-jump of b obeys
    Delta_b <= K p^4 + O(p^{N-3}): the graph term b must be lambda-free to order p^4. So the
    graph input is not optional: a lambda-dependent b of size O(1) makes sup|phi_p| blow up
    like p^-3. p^4 <= p for 0 < p <= 1 pins the rate."""
    K, p = unknown("K"), unknown("p")
    with given(K > 0, p > 0, p <= 1):
        return show(K * p**4 <= K * p)


@theorem
def a_bounded_graph_gives_the_power_four_in_b():
    """Markdown sec 4.1, sufficiency. b = p^3[omega_m(t,h) - omega_m(t,z_*)] + p^3 omega_e. By
    R2 the z-derivative of p^3 omega_m is O(p^4), so the first term is O(p^4) times the graph
    error, i.e. its exponent is sigma_delta + 4. A merely BOUNDED graph error (sigma_delta >= 0)
    gives sigma_b >= 4, so sigma = 4 in the previous theorem. No O(p^J) refinement is needed."""
    sd = unknown("sd")
    with given(sd >= 0):
        return show(sd + 4 >= 4)


@theorem
def the_c3_plus_beta_route_uses_only_the_order_four_input():
    """The C^{3+beta} route (markdown sec 6): phi in C^4 with ||phi||_{C^4} <= C' p (sigma = 4
    gives p^{sigma-3} = p), and ||phi||_{C^{3+beta}} <= 3 ||phi||_{C^4}. So 3 C p is the
    C^{3+beta} bound; no order-5 step is used."""
    M, C, p = unknown("M"), unknown("C"), unknown("p")
    with given(C > 0, p > 0, p <= 1, M >= 0, C * p**4 >= M):
        return show(3 * C * p >= 3 * M)


@theorem
def the_threshold_meets_eps0():
    """Lemma Q of r3-k6-herman-qualitative-suffices: if ||phi_p||_X <= 3 C p (the C^{4+beta}
    bound of this leaf) and 0 < p <= min(1, eps0 / (3 C)), then ||phi_p||_X <= eps0. Only the
    positivity of eps0 is used."""
    M, C, p, e0 = unknown("M"), unknown("C"), unknown("p"), unknown("e0")
    with given(C > 0, e0 > 0, p > 0, p <= 1, 3 * C * p <= e0, M >= 0, 3 * C * p >= M):
        return show(e0 >= M)


# The one read input, in its REDUCED form: R3 needs only a BOUNDED C^k graph, and R1/R2 supply
# tau, b = O(p^4). The program's only sorry.


@theorem
def R1_to_R3_of_h43_reduced():
    """The reduced read input (markdown sec 4.1). On the band and for k = 4, 5: W = p^3 omega~
    is C^k with norm <= M free of p and |W_t| >= mu > 0 (h43's twist); tau in C^k with
    ||tau||_{C^k} <= C p^sigma; b in C^k with ||b||_{C^k} <= C p^sigma; a(t) = p^3 omega_m
    (t, z_*(t)) is C^{k+1}; all with sigma = 4. Supplied by R1 (tau), R2 (the z-derivative
    O(p^4) of p^3 omega_m) and R3-lite (the graph error h - z_* BOUNDED in C^k, no O(p^J)
    refinement). Read from h43-herman-normal-form sec 2, 4 and notes 184 sec 3, 185 sec 4; not
    re-derived here."""
    return sorry("R1 to R3 of h43-herman-normal-form, in reduced form (read; not re-derived)")


# The displacement lemmas (markdown sec 4.3). Their analytic content is the C^k calculus (join
# J2, shown by hand at markdown sec 4.2); the program records only that the bound follows from
# the reduced read input and the scalar facts above.


@theorem
def the_displacement_is_small_in_c4():
    """Markdown sec 4, k = 4: given the reduced input at order 4 (so the graph bounded in C^4),
    ||phi_p||_{C^4} <= C' p^{sigma-3} = C' p. The three pieces of the split (sec 4.3) are each
    O(p^{sigma-3}) in C^4: the a-part by the mean value integral (Lemma C), the two b-parts
    because b in C^4 is O(p^sigma). Uses the reduced read input and the k = 4 calculus."""
    return (
        R1_to_R3_of_h43_reduced()
        and the_three_pieces_add_to_four_b_power_k()
        and leibniz_count_for_a_product_in_c5()
        and the_inverse_chart_gains_p_cubed_per_r_derivative()
        and the_displacement_power_sigma_minus_three_is_at_most_p()
    )


@theorem
def the_displacement_is_small_in_c5():
    """Markdown sec 4, k = 5: given the reduced input at order 5 (so the graph bounded in C^5),
    ||phi_p||_{C^5} <= C' p^{sigma-3} = C' p. Same three pieces at order 5. This is the input
    the C^{4+beta} route needs. Uses the reduced read input and the k = 5 calculus."""
    return (
        R1_to_R3_of_h43_reduced()
        and composition_constants_recursion_a_k()
        and leibniz_count_for_a_product_in_c5()
        and the_inverse_chart_gains_p_cubed_per_r_derivative()
        and a_bounded_graph_gives_the_power_four_in_b()
        and the_displacement_power_sigma_minus_three_is_at_most_p()
    )


@theorem
def the_lemma_h4_k6_herman_c5_to_holder_reduction():
    """The lemma: C^5(A_1) is contained in C^{4+beta}(A_1) and C^{3+beta}(A_1), and C^4(A_1)
    in C^{3+beta}(A_1), with explicit constants; and the h43 displacement phi_p is small in
    C^5 (hence in both Holder classes), and in C^4 (hence in C^{3+beta}, with no order-5
    step). The sup norm of phi_p is exactly p^-3 times the lambda-jump of b, which shows the
    graph input is necessary as well as sufficient."""
    return (
        the_holder_seminorm_of_the_kth_derivative_is_bounded_by_the_c_k_plus_one_norm()
        and the_c_k_plus_beta_norm_is_at_most_three_times_the_c_k_plus_one_norm()
        and composition_constants_recursion_a_k()
        and leibniz_count_for_a_product_in_c5()
        and the_inverse_chart_gains_p_cubed_per_r_derivative()
        and the_three_pieces_add_to_four_b_power_k()
        and the_displacement_power_sigma_minus_three_is_at_most_p()
        and the_bracket_of_phi_is_pinned_by_the_lambda_jump_of_b()
        and the_lambda_jump_of_b_is_forced_below_by_the_sup_norm_of_phi()
        and a_bounded_graph_gives_the_power_four_in_b()
        and the_c3_plus_beta_route_uses_only_the_order_four_input()
        and the_threshold_meets_eps0()
        and the_displacement_is_small_in_c4()
        and the_displacement_is_small_in_c5()
    )
