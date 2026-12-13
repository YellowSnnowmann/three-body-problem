"""Scalar steps of the lemma r2-g4-c4-composition-bound (see the markdown beside it).

Joins by reading, which no program checks: (J1) the hypotheses on W, tau, b (W in C^5 with
||W||_{C^5} <= M, W_t >= mu, ||tau||_{C^4}, ||b||_{C^4} <= p^K) are those of h43-herman-normal-form
sec 2 and notes 184 sec 3, 185 sec 4, read there and not re-derived. (J2) The norm C^k is the recursive one of the markdown J3 (sup plus the sum of the C^(k-1)
norms of the first partials), and the Leibniz and chain
rules hold pointwise. (J4) The step from these pointwise formulas to the C^k bounds, by induction on
the order, is the hand proof of the markdown (sec 1, 2); the program checks only the real-number
steps, and the induction is a named sorry.
"""

from chemlean import *


@theorem
def inverse_first_derivative_in_s_is_one_over_wt():
    """u(s) = t with W(t) = s has u' = 1/W_t, so u' * W_t = 1 and 0 < u' <= 1/mu."""
    wt, mu = unknown("wt"), unknown("mu")
    with given(mu > 0, wt >= mu):
        up = 1 / wt
        return show(up * wt == 1) and show(up > 0) and show(up <= 1 / mu)


@theorem
def inverse_lambda_derivative_is_bounded():
    """u_lambda = -W_lambda / W_t, so |u_lambda| <= M / mu when |W_lambda| <= M."""
    wl, wt, mu, M = (unknown(x) for x in ("wl", "wt", "mu", "M"))
    with given(mu > 0, wt >= mu, M > 0, wl <= M, wl >= -M):
        ul = -wl / wt
        return show(ul <= M / mu) and show(ul >= -M / mu)


@theorem
def inverse_second_derivative_formula():
    """d/ds (1/W_t(u(s))) = -W_tt u' / W_t^2 = -W_tt / W_t^3, using u' = 1/W_t."""
    wt, wtt = unknown("wt"), unknown("wtt")
    with given(wt > 0):
        return show(-(wtt / wt**2) * (1 / wt) == -wtt / wt**3)


@theorem
def inverse_second_derivative_is_bounded():
    """|u_ss| = |W_tt| / W_t^3 <= M / mu^3 when |W_tt| <= M and W_t >= mu > 0."""
    wt, wtt, mu, M = (unknown(x) for x in ("wt", "wtt", "mu", "M"))
    with given(mu > 0, wt >= mu, M > 0, wtt <= M, wtt >= -M):
        return show(wt**3 >= mu**3) and show(M / wt**3 <= M / mu**3) and show(wtt / wt**3 <= M / mu**3)


@theorem
def the_s_argument_is_linear_in_r_with_slope_p_cubed():
    """s = p^3 (r + c) has ds/dr = p^3 and d^2 s/dr^2 = 0, so each r-derivative of u(lam, s(r)) brings exactly one p^3."""
    p, r, c, h = (unknown(x) for x in ("p", "r", "c", "h"))
    return show((p**3 * ((r + h) + c) - p**3 * (r + c)) == p**3 * h)


@theorem
def r_derivatives_of_T_are_small_not_large():
    """For 0 < p <= 1 and k >= 1: p^(3k) <= p^3 <= 1 (k = 1, 2, 3, 4, 5 here), so the factor in front of d_s^k u is a gain."""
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
def the_prefactor_costs_p_to_the_minus_three_once():
    """phi = p^-3 (tau Q + b-difference). With tau, b = O(p^K): p^K / p^3 = p^(K-3) <= p for K = 4, 5, 9."""
    p = unknown("p")
    with given(p > 0, p <= 1):
        return (
            show(p**4 / p**3 == p)
            and show(p**5 / p**3 == p**2)
            and show(p**2 <= p)
            and show(p**9 / p**3 == p**6)
            and show(p**6 <= p)
        )


@theorem
def the_pessimistic_count_would_need_K_at_least_19():
    """If each of 4 derivatives lost p^-3 and the prefactor p^-3 too, the loss is p^-15; K = 19 still leaves p^4 -> 0.
    The sharp count needs only K >= 4. This is why the 'fixed K' of the statement is enough."""
    p = unknown("p")
    with given(p > 0, p <= 1):
        return show(p**19 / p**15 == p**4) and show(p**4 <= p)


@theorem
def the_composition_map_is_not_a_contraction_in_lambda():
    """Phi = (lam + g0 + r, T) has D(first slot) = (1, 1) in (lam, r): the constant is 1, not small, and not large."""
    lam, r, g0, a, b = (unknown(x) for x in ("lam", "r", "g0", "a", "b"))
    return show(((lam + a) + g0 + (r + b)) - (lam + g0 + r) == a + b)


@theorem
def leibniz_count_for_a_product_in_c4():
    """Pointwise Leibniz: ||fg||_{C^k} <= 2^k ||f||_{C^k} ||g||_{C^k}; for k = 4 the constant is 16."""
    return show(2**4 == 16)


@theorem
def composition_bound_by_induction_on_the_order():
    """||f o Psi||_{C^k} <= A_k ||f||_{C^k} (1 + ||Psi||_{C^k})^k for f, Psi in C^k, with A_k depending only on k and the dimension.

    Not shown here. Hand proof in the markdown, sec 1: D(f o Psi) = sum_i (d_i f o Psi) D Psi_i,
    then the case k-1 on d_i f and Leibniz. Textbook (Faa di Bruno); the program has no C^k norms.
    """
    return sorry("C^k composition bound with explicit power k of (1 + ||Psi||_{C^k}), by induction on k")


@theorem
def inverse_has_c5_norm_depending_only_on_M_and_mu():
    """u in C^5 with ||u||_{C^5} <= C(M, mu, d), by induction on k = 1..4 using u_s = 1/W_t o Psi, u_lambda = -(W_lambda / W_t) o Psi.

    Not shown here. Hand proof in the markdown, sec 2, built on the sorry above and on the C^4 norm
    of 1/W_t and W_lambda / W_t, bounded from W in C^5 and W_t >= mu by the same composition bound
    (the map x -> 1/x on [mu, M] and the Leibniz rule).
    """
    return sorry("induction on k for the C^k norm of the t-inverse; uses the composition bound above")
