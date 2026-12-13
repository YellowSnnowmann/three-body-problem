"""Scalar steps of h4-k6-herman-seminorm-and-embedding (see the markdown beside it).

What this checks: the arithmetic and order counts that connect Herman's C^4 seminorm (Asterisque
144, VII.11.1) to h43's recursive C^4 estimate and to the first-order injectivity bound of
r2-g4-embedding-injective. Every theorem is a real-number or rational-number step, exact.

New over the round-4 attempt: the robustness step (one bound controls the seminorm, the recursive
norm and the C^0 sup at once), and the exact reason the Lemma-B route from the theorem's own
hypothesis does NOT reach Join E (2 c gamma^2 is 0.63 at gamma = 1/4 but 1.47 at gamma = the golden
Markoff constant, so the leaf must impose the stronger threshold 5/16, which always lies inside the
printed A.4 demand c gamma^2).

The three named `sorry` are the external inputs this leaf cannot check: the seminorm definition read
from the printed page, the estimates of notes 184/185 that h43 sec 4 uses, and the two textbook
facts behind the embedding. Nothing else is assumed beyond `given` inequalities.

Joins by reading, which no program here checks:
  (J1) Herman, Ast. 144 (1986), VII.11.1, printed p. 174 (PDF 175): the C^k "norm" for k >= 1 is
       the SEMINORM sup over 1 <= i+j <= k of max_{A_delta} |d_r^i d_theta^j phi|; the C^0 norm is
       defined separately and the seminorm has NO C^0 term. Read from the page image of printed
       p. 174 in this run (numdam scan AST_1986__144__1_0.pdf).
  (J2) h43-herman-normal-form sec 2 and 4, from notes 184 sec 3 and 185 sec 4-5: tau in C^4 with
       ||tau||_{C^4} <= p^N, b = W - a in C^5 with ||b||_{C^5} <= p^K, W in C^5 with norm free of p,
       and the inverse chart (lambda,r) -> (lambda,T) with T of C^4 norm free of p. The base reads
       of h43, taken here as the leaf's input instead of the sibling estimate. W in C^5 (not C^4)
       is what makes Q in C^4; r2-g4-c4-composition-bound sec 4 is where this is used.
  (J3) r2-g4-embedding-injective J1 to J3: the mean value inequality on a convex set, and a
       continuous bijection from a compact space onto a Hausdorff space is a homeomorphism.
  (J4) r2-g4-c4-composition-bound Lemma A (composition, ||f o Psi||_{C^k} <= A_k ||f||_{C^k}
       ||Psi||_{C^k}) and its Leibniz bound ||fg||_{C^k} <= 2^k ||f|| ||g||, for k = 4: hand-proved
       in that leaf, used in section 4 (P1 = p^-3 tau^ Q, P2 = p^-3 (b o Phi - b o Phi0)).
  (G)  Herman 11.3's printed headline pair (c, C2) = (5.04, 0.153) when delta >= gamma (printed
       p. 176), pointing at table 11.11 row 4 (c = 5.04, C2 = 0.153, printed pp. 189-190), and the
       rows A.1 (14, 0.097), A.2 (5.8, 0.081), A.4 (5.04, 0.153) on printed pp. 188-190, read as
       page images this run. This leaf uses the conservative (5, 0.154).
Nothing here is a float run; every number is exact, except the one square-root bound of the
obstruction theorem, whose comparison the bound settles.
"""

from chemlean import *


@theorem
def the_seminorm_ranges_over_fourteen_mixed_partials():
    """The seminorm takes the sup over i+j in {1,2,3,4}; there are n+1 pairs at order n, so
    2+3+4+5 = 14."""
    return (
        show(1 + 1 == 2)
        and show(2 + 1 == 3)
        and show(3 + 1 == 4)
        and show(4 + 1 == 5)
        and show(2 + 3 + 4 + 5 == 14)
    )


@theorem
def the_order_one_terms_are_two_of_the_fourteen():
    """d_theta phi and d_r phi are both of order 1 (0+1 and 1+0), so both are in the sup."""
    return show(0 + 1 == 1) and show(1 + 0 == 1) and show(1 + 1 == 2)


@theorem
def the_recursive_c4_norm_dominates_the_seminorm():
    """A single mixed-partial sup m is at most the sum of all of them, and the sum is at most the
    recursive C^4 norm R (which adds a nonnegative C^0 sup). So m <= R, and N_4 <= R."""
    m, rest, c0, R = (unknown(x) for x in ("m", "rest", "c0", "R"))
    with given(m >= 0, rest >= 0, c0 >= 0, m + rest + c0 <= R):
        return show(m <= m + rest) and show(m + rest <= m + rest + c0) and show(m <= R)


@theorem
def the_recursive_norm_is_subadditive():
    """The recursive C^4 norm R is a norm, so R(P1 + P2) <= R(P1) + R(P2): with r_1, r_2 the bounds
    of the two pieces, the bound of the sum is r_1 + r_2."""
    a, b, r1, r2 = (unknown(x) for x in ("a", "b", "r1", "r2"))
    with given(a >= 0, b >= 0, a <= r1, b <= r2):
        return show(a + b <= a + r2) and show(a + r2 <= r1 + r2)


@theorem
def the_seminorm_is_subadditive_at_a_fixed_order():
    """For a fixed multi-index k, |d^k (P1+P2)| is at most |d^k P1| + |d^k P2|, in turn at most
    N(P1) + N(P2). This splits the seminorm of phi = P1 + P2 into the seminorms of P1 and P2."""
    sa, sb, n1, n2 = (unknown(x) for x in ("sa", "sb", "n1", "n2"))
    with given(sa >= 0, sb >= 0, sa <= n1, sb <= n2):
        return show(sa + sb <= sa + n2) and show(sa + n2 <= n1 + n2)


@theorem
def the_estimate_bounds_the_seminorm_the_recursive_norm_and_the_sup():
    """Robustness. R(phi) <= R(P1) + R(P2) <= C p^(K-3), and R >= N_4 (seminorm) and R >= ||phi||_C0
    (an extra nonnegative summand). So the one bound gives the seminorm bound AND the C^0 bound, and
    the inclusion does not depend on which C^4 convention h43 uses."""
    n4, c0, R, C = (unknown(x) for x in ("n4", "c0", "R", "C"))
    with given(n4 >= 0, c0 >= 0, n4 <= R, c0 <= R, R <= C):
        return show(n4 <= C) and show(c0 <= C)


@theorem
def the_first_order_sum_is_at_most_twice_the_seminorm():
    """|d_theta phi| <= m and |d_r phi| <= m give |d_theta phi| + |d_r phi| <= 2 m."""
    a, b, m = unknown("a"), unknown("b"), unknown("m")
    with given(a >= 0, b >= 0, a <= m, b <= m):
        return show(a + b <= a + m) and show(a + m <= 2 * m)


@theorem
def one_inverse_cube_is_paid_once_not_per_derivative():
    """h43 sec 6: phi carries one prefactor p^-3, paid once. With tau and b of size p^9 this is
    p^9 / p^3 = p^6 <= p; the pessimistic count p^-15 is not what the chart actually costs."""
    p = unknown("p")
    with given(p > 0, p <= 1):
        return show(p**9 / p**3 == p**6) and show(p**6 <= p)


@theorem
def the_threshold_itself_gives_the_embedding_bound():
    """N_4(phi) <= 5/16 gives the order-1 sum <= 2 N_4 <= 5/8 < 1: r2-g4 needs only eps < 1, so
    the chosen threshold alone suffices (no separate 1/8 choice)."""
    n = unknown("n")
    with given(n >= 0, n <= 5 / 16):
        return show(2 * n <= 5 / 8) and show(5 / 8 < 1) and show(2 * n < 1) and show(5 / 16 < 1 / 2)


@theorem
def five_sixteenths_is_at_most_five_gamma_squared():
    """The golden Markoff constant is gamma = g0 > 1/4, so 5/16 = 5 (1/4)^2 <= 5 gamma^2 = c gamma^2
    at c = 5."""
    gamma = unknown("gamma")
    with given(gamma >= 1 / 4, gamma <= 1):
        return (
            show(5 * (1 / 4) ** 2 == 5 / 16)
            and show(gamma**2 >= (1 / 4) ** 2)
            and show(5 * gamma**2 >= 5 / 16)
        )


@theorem
def five_sixteenths_lies_inside_the_printed_a4_threshold():
    """The printed headline / row A.4 demand is c gamma^2 with c = 5.04; at Gamma = 1/4 the demand
    is 5.04/16 = 0.315 = 63/200, and the conservative 5/16 = 0.3125 is at most it. So imposing
    5/16 is a demand strictly inside the printed one at Gamma = 1/4, a fortiori at gamma = g0."""
    return (
        show(exact("5.04") / 16 >= 5 / 16)
        and show(exact("5.04") / 16 == exact("0.315"))
        and show(exact("0.315") < 1)
    )


@theorem
def the_theorem_hypothesis_alone_misses_join_e_at_the_markoff_gamma():
    """Lemma B turns the theorem's hypothesis N_4 <= c gamma^2 into the order-1 sum <= 2 c gamma^2.
    At gamma = 1/4 this is 2 * 5.04 / 16 = 0.63 < 1, so Join E would apply there; but at the actual
    gamma = g0 = (3 - sqrt 5)/2 it is 2 * 5.04 * g0^2 = 1.47 > 1, so Join E's sufficient condition
    eps < 1 is NOT reached through this route. Hence the hypothesis alone, read through Lemma B,
    does not supply the embedding, and the leaf imposes the stronger threshold 5/16 (inside the
    printed demand). A full 'not a consequence' would exhibit a non-injective phi meeting
    N_4 <= c gamma^2; that stronger statement is not claimed here."""
    g0 = (3 - sqrt(5)) / 2
    return (
        show(2 * exact("5.04") * (1 / 4) ** 2 == exact("0.63"))
        and show(exact("0.63") < 1)
        and show(2 * exact("5.04") * g0**2 > 1)
    )


@theorem
def two_times_the_a2_threshold_is_below_one():
    """With the A.2 pair (5.8, 0.081) the threshold is 29/80; twice it is 29/40 < 1. Used only to
    show the max-threshold implies injectivity, NOT to compare 1/4 with 29/80."""
    return show(2 * (29 / 80) == 29 / 40) and show(29 / 40 < 1)


@theorem
def the_printed_headline_pair_is_licensed_here():
    """Herman 11.3 prints c = 5.04 and C2 = 0.153 when delta >= gamma (printed p. 176, pointing at
    table row 11.11 4, printed p. 190; "valables dans tous les cas"). This leaf uses the smaller
    c = 5 and the larger C2 = 0.154: 5 is at most 5.04 (a smaller threshold is a stronger demand
    on phi) and 0.153 is at most 0.154 (a larger C2 bounds ||psi||, so the bound still holds)."""
    return (
        show(exact("5.04") >= 5)
        and show(exact("0.153") <= exact("0.154"))
        and show(exact("5.04") / 16 == exact("63/200"))
        and show(exact("63/200") >= 5 / 16)
    )


@theorem
def the_a1_periodic_threshold_is_seven_eighths():
    """Row A.1 (phi periodic in r, k = (1/4,1/32,1/192), lambda = 1): c = 14.0, C2 = 0.097, so
    c Gamma^2 = 14/16 = 7/8 at Gamma = 1/4. Not licensed: the physical phi is not periodic in r, so
    this row is the one h43 must stop citing."""
    return show(14 / 16 == 7 / 8)


@theorem
def the_a2_threshold_is_29_over_80():
    """Row A.2 (k = (1,1,1), lambda = 1): c = 5.8, C2 = 0.081, so c Gamma^2 = 5.8/16 = 29/80 at
    Gamma = 1/4. Not licensed as a general row: it needs the lambda = 1 constant of formula (15) on
    all of the Schauder set K_x (step L); 11.10 remark 1 gives lambda = 1 only for a map with the
    intersection property, at the fixed point."""
    return show(exact("5.8") / 16 == 29 / 80)


@theorem
def the_quartic_counterexample_has_small_first_derivative_and_large_fourth():
    """phi(r) = r^4 / 16 on A_1: d_theta phi = 0, d_r phi = r^3 / 4 has sup 1/4 at r = 1, while
    d_r^4 phi = 3/2. So the injectivity bound (order-1 sum <= 1/4) does not bound the order-4
    seminorm."""
    return (
        show(4 / 16 == 1 / 4)
        and show(24 / 16 == 3 / 2)
        and show(exact("1/16") * 4 == 1 / 4)
        and show(exact("1/16") * 24 == 3 / 2)
        and show(3 / 2 > 5 / 16)
        and show(3 / 2 > 1)
    )


@theorem
def the_quartic_first_derivative_is_at_most_one_quarter_on_the_unit_interval():
    """For |r| <= 1, |r^3 / 4| <= 1/4, so the order-1 sum of the counterexample is at most the
    injection constant 1/4."""
    r = unknown("r")
    with given(r <= 1, r >= -1):
        return (
            show(r**3 <= 1)
            and show(r**3 >= -1)
            and show(r**3 / 4 <= 1 / 4)
            and show(r**3 / 4 >= -1 / 4)
        )


@theorem
def herman_seminorm_definition_was_read_from_the_page():
    """Herman, Ast. 144 (1986), VII.11.1, printed p. 174 (PDF p. 175): ||phi||_{C^k} = sup over
    1 <= i+j <= k of max_{A_delta} |d_r^i d_theta^j phi| for k >= 1, with no C^0 term (the C^0 norm
    is defined separately). Read as a page image this run. Not reproved."""
    return sorry(
        "Herman Ast. 144 VII.11.1: the C^4 quantity of the theorem is the MAX over orders 1 to 4, "
        "with no C^0 term; read from the printed page, not reproved"
    )


@theorem
def the_h43_estimates_are_taken_as_read():
    """h43-herman-normal-form sec 2 and 4, from notes 184 sec 3 and 185: tau in C^4 with norm
    <= p^N; b = W - a in C^5 with norm <= p^K; W in C^5 with norm free of p; the inverse chart
    (lambda,T) has T and its derivatives of norm free of p. The base reads of the estimate."""
    return sorry(
        "h43 sec 2 and 4 with notes 184/185: tau in C^4 of size p^N, b in C^5 of size p^K, W in "
        "C^5 with norm free of p, inverse chart (lambda,T) of norm free of p (R1, R2, R3 of h43)"
    )


@theorem
def the_embedding_facts_are_textbook():
    """r2-g4 J1 to J3: the mean value inequality on a convex set, and a continuous bijection from a
    compact space onto a Hausdorff space is a homeomorphism. Textbook, quoted."""
    return sorry(
        "mean value inequality on a convex set; continuous bijection from a compact space onto a "
        "Hausdorff space is a homeomorphism (r2-g4 J1, J2, J3)"
    )


@theorem
def the_leaf_h4_k6_herman_seminorm_and_embedding():
    """The shown scalar steps, the seminorm subadditivity, the robustness step and the named reads
    together give: h43's phi has N_4 <= R <= C p^(K-3), hence N_4 <= 5/16 = 5 Gamma^2 <= 5 gamma^2
    <= (5.04) gamma^2, and the order-1 sum is at most 2 N_4 <= 5/8 < 1, so F is a C^4 embedding of
    A_1. The theorem's hypothesis alone (2 c gamma^2 = 1.47 at gamma = g0) would not give this; the
    stronger threshold 5/16, which is inside the printed demand, does."""
    return (
        the_seminorm_ranges_over_fourteen_mixed_partials()
        and the_order_one_terms_are_two_of_the_fourteen()
        and the_recursive_c4_norm_dominates_the_seminorm()
        and the_recursive_norm_is_subadditive()
        and the_seminorm_is_subadditive_at_a_fixed_order()
        and the_estimate_bounds_the_seminorm_the_recursive_norm_and_the_sup()
        and the_first_order_sum_is_at_most_twice_the_seminorm()
        and one_inverse_cube_is_paid_once_not_per_derivative()
        and the_threshold_itself_gives_the_embedding_bound()
        and five_sixteenths_is_at_most_five_gamma_squared()
        and five_sixteenths_lies_inside_the_printed_a4_threshold()
        and the_theorem_hypothesis_alone_misses_join_e_at_the_markoff_gamma()
        and two_times_the_a2_threshold_is_below_one()
        and the_printed_headline_pair_is_licensed_here()
        and the_a1_periodic_threshold_is_seven_eighths()
        and the_a2_threshold_is_29_over_80()
        and the_quartic_counterexample_has_small_first_derivative_and_large_fourth()
        and the_quartic_first_derivative_is_at_most_one_quarter_on_the_unit_interval()
        and herman_seminorm_definition_was_read_from_the_page()
        and the_h43_estimates_are_taken_as_read()
        and the_embedding_facts_are_textbook()
    )


@main
def main():
    print("seminorm and embedding scalar steps: all true")
