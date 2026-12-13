"""Scalar steps of leaf r3-k2-graph-faa-di-bruno-exponent-improvement (serves r3-k2-graph-decision-relative-hypothesis).

Joins by reading, not checked here (listed in the .md file): the monomial form of
D^k J (induction on words in A, B), the Faa di Bruno sum over partitions, the bounds
||D^n F|| <= C eps M^n, and the use of the sum of exponents as a bound on the product.
Checked here: the exponent bookkeeping, and the new threshold arithmetic.
Sorries: the analytic claims, named, so that --sorries lists them.
"""

from chemlean import *


@theorem
def a_a_block_of_size_b_contributes_b_minus_one_to_the_exponent():
    """Blocks b1..bn of a partition of k slots: sum (b_l - 1) = k - n."""
    k, n = unknown("k"), unknown("n")
    with given(k > 0, n > 0):
        return show(k - n + n == k)


@theorem
def a_a_term_with_n_outer_slots_has_exponent_n_plus_k_minus_n_equal_k():
    """||D^n F|| ~ M^n and the product of the blocks ~ M^(k-n): total exponent k, independent of n."""
    k, n = unknown("k"), unknown("n")
    return show(n + (k - n) == k)


@theorem
def b_the_weight_of_D_k_J_is_at_most_k_minus_one_at_each_order_up_to_four():
    """Weight w_k <= k - 1 with w_1 = 0 and w_(k+1) <= w_k + 1: w_2 <= 1, w_3 <= 2, w_4 <= 3."""
    w1 = unknown("w1")
    w2, w3, w4 = unknown("w2"), unknown("w3"), unknown("w4")
    with given(w1 <= 0, w2 <= w1 + 1, w3 <= w2 + 1, w4 <= w3 + 1):
        return show(w2 <= 1) and show(w3 <= 2) and show(w4 <= 3)


@theorem
def c_the_old_exponent_two_k_squared_at_four_is_thirty_two():
    """The leaf's crude q: k + k (2k - 1) at k = 4."""
    return show(4 + 4 * (2 * 4 - 1) == 32)


@theorem
def c_the_new_exponent_at_four_is_four():
    """q = k at k = 4, against 32."""
    return show(4 < 32)


@theorem
def d_the_net_exponent_at_the_new_q_is_b0_minus_7a():
    """(b0 - a) - 4 (3a/2) = b0 - 7 a."""
    a, b0 = unknown("a"), unknown("b0")
    return show((b0 - a) - 4 * (3 * a / 2) == b0 - 7 * a)


@theorem
def d_the_c4_condition_is_a_below_b0_over_7():
    """b0 - 7 a > 0 and a > 0 give a < b0/7."""
    a, b0 = unknown("a"), unknown("b0")
    with given(a > 0, b0 - 7 * a > 0):
        return show(b0 / 7 > a)


@theorem
def d_the_cutoff_b0_over_N_meets_it_when_N_exceeds_seven():
    """With b0 = N a: b0 - 7 a = (N - 7) a > 0 iff N > 7."""
    a, n = unknown("a"), unknown("N")
    with given(a > 0, n > 7):
        return show((n - 7) * a > 0)


@theorem
def d_N_equals_B_plus_J_plus_11_exceeds_seven_with_no_condition_on_J():
    """B, J >= 0 give B + J + 11 >= 11 > 7: the J >= large demand of H6 for the C^4 claim is gone."""
    b, j = unknown("B"), unknown("J")
    with given(b >= 0, j >= 0):
        return show(b + j + 11 > 7)


@theorem
def e_the_general_q_threshold_is_b0_minus_one_plus_three_q_over_two_a():
    """(b0 - a) - q (3a/2) = b0 - (1 + 3q/2) a."""
    a, b0, q = unknown("a"), unknown("b0"), unknown("q")
    return show((b0 - a) - q * (3 * a / 2) == b0 - (1 + 3 * q / 2) * a)


@theorem
def f_j0_for_c4_is_four_c_plus_b_s_plus_one_and_lower_than_before():
    """J0 = q c + b s + 1: with q = 4 against 32, the drop is 28 c for c > 0."""
    c = unknown("c")
    with given(c > 0):
        return show(32 * c - 4 * c == 28 * c) and show(28 * c > 0)


@theorem
def g_the_inverse_derivative_weight_count_is_an_induction_over_words():
    return sorry("D^k J is a sum of r_j^-s * prod d^alpha r with |alpha|>=1, alpha != (0,1), weight sum(|alpha|-1) <= k-1: induction in the .md section 3")


@theorem
def g_the_faa_di_bruno_formula_for_F_after_phi_chart():
    return sorry("D^k(F o Phi) = sum over partitions of the k slots of D^|pi| F (blocks D^|B| Phi): textbook, from memory")


@theorem
def g_F_has_c_n_norm_at_most_c_eps_M_n():
    return sorry("||D^n F|| <= C_n eps M^n for 1 <= n <= 4: Leibniz and Faa di Bruno on e2*int omega0' and e1 o G; .md section 4")
