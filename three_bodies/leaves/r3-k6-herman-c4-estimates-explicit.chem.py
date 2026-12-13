"""Scalar steps of r3-k6-herman-c4-estimates-explicit (see the markdown beside it).

Joins by reading, which no program checks: (J1) the C^k norm is the recursive one of the markdown
(sup plus the sum of the C^(k-1) norms of the first partials). (J2) The hypotheses on W (C^4 or C^5,
W_t >= mu, norm <= M free of p) and tau (C^4, <= p^N) are those of h43 and r2-g4, read there.
(J3) The four inductions on the order (Leibniz, composition, reciprocal, inverse recursion) are
shown by hand in the markdown. Here they are named sorries; the program checks only real-number steps.
"""

from chemlean import *


@theorem
def composition_constants_recursion_a_k():
    """A_k = 1 + 2^(k-1) A_(k-1), A_0 = 1: A_1 = 2, A_2 = 5, A_3 = 21, A_4 = 169."""
    return (
        show(1 + 2**0 * 1 == 2)
        and show(1 + 2**1 * 2 == 5)
        and show(1 + 2**2 * 5 == 21)
        and show(1 + 2**3 * 21 == 169)
    )


@theorem
def leibniz_last_step_sup_term_is_absorbed():
    """In the Leibniz induction the sup term f0 g0 is at most 2^(k-1) (f0 gk + fk g0) for k >= 1, since gk >= g0, fk >= f0."""
    f0, g0, fk, gk = (unknown(x) for x in ("f0", "g0", "fk", "gk"))
    with given(f0 >= 0, g0 >= 0, gk >= g0, fk >= f0):
        return show(f0 * gk + fk * g0 >= 2 * f0 * g0) and show(2 * f0 * g0 >= f0 * g0)


@theorem
def inverse_matrix_determinant_is_at_least_a_quarter():
    """If the singular values s1, s2 of I + E lie in [1/2, 3/2] (||E||_op <= 1/2), then det = s1 s2 >= 1/4."""
    s1, s2 = unknown("s1"), unknown("s2")
    with given(s1 >= 1 / 2, s2 >= 1 / 2):
        return show(s1 * s2 >= (1 / 2) * s2) and show((1 / 2) * s2 >= 1 / 4)


@theorem
def inverse_matrix_norm_is_at_most_two():
    """Neumann series: ||(I+E)^-1||_op <= 1 / (1 - 1/2) = 2, so each entry is at most 2 and the four entries sum to at most 8."""
    return show(1 / (1 - 1 / 2) == 2) and show(4 * 2 == 8)


@theorem
def determinant_c3_norm_bound():
    """det = a d - b c with each entry of C^3 norm <= M: Leibniz with 2^3 = 8 gives 8 M^2 per product, 16 M^2 in all."""
    M = unknown("M")
    return show(2 * 8 * M**2 == 16 * M**2)


@theorem
def reciprocal_recursion_first_values():
    """R_k = rho + 4^(k-1) R_(k-1)^2 H with R_0 = rho. For rho = 4: R_1 = 4 + 16 H."""
    H = unknown("H")
    return show(4 + 4**0 * 4**2 * H == 4 + 16 * H)


@theorem
def reciprocal_derivative_identity():
    """d(1/h) = -(1/h)^2 dh: (1/h)^2 * dh = dh / h^2, for h > 0."""
    h, dh = unknown("h"), unknown("dh")
    with given(h > 0):
        return show((1 / h) ** 2 * dh == dh / h**2)


@theorem
def chart_inverse_first_row_is_bounded():
    """For the chart (lam, t) -> (lam, omega~): u_s = 1/W_t <= 1/mu, |u_lam| = |W_lam|/W_t <= M/mu; the entry sum is at most 2 + (1+M)/mu."""
    wt, wl, mu, M = (unknown(x) for x in ("wt", "wl", "mu", "M"))
    with given(mu > 0, wt >= mu, M > 0, wl <= M, wl >= -M):
        return show(1 / wt <= 1 / mu) and show(wl / wt <= M / mu) and show(1 + 1 + 1 / mu + M / mu == 2 + (1 + M) / mu)


@theorem
def pulling_back_through_the_inverse_chart_loses_no_power_of_p():
    """tau o (lam, T) has C^4 norm <= C p^N (T has C^4 norm free of p); only the prefactor of the r-displacement costs p^-3: p^N / p^3 = p^(N-3)."""
    p = unknown("p")
    with given(p > 0, p <= 1):
        return show(p**9 / p**3 == p**6) and show(p**6 <= p)


@theorem
def naive_composition_through_the_chart_would_cost_p_to_the_minus_twelve():
    """Using DChi of size p^-3 in (1+M)^4 would cost (p^-3)^4 = p^-12. With the inverse chart this does not occur."""
    p = unknown("p")
    with given(p > 0):
        return show((1 / p**3) ** 4 == 1 / p**12)


@theorem
def leibniz_induction_two_to_the_k():
    """||fg||_{C^k} <= 2^k ||f||_{C^k} ||g||_{C^k}. Hand proof, markdown sec 1."""
    return sorry("Leibniz bound for the recursive C^k norm, by induction on k")


@theorem
def composition_bound_from_derivatives_only():
    """||f o Psi||_{C^k} <= A_k ||f||_{C^k} (1 + ||DPsi||_{C^(k-1)})^k. Hand proof, markdown sec 1."""
    return sorry("composition bound using only the derivatives of Psi, by induction on k")


@theorem
def reciprocal_bound_c3():
    """||1/h||_{C^3} <= R_3(rho, H) when h >= 1/rho and ||h||_{C^3} <= H. Hand proof, markdown sec 2."""
    return sorry("reciprocal recursion R_k, by induction on k with d(1/h) = -(1/h)^2 dh and Leibniz")


@theorem
def inverse_derivative_recursion():
    """||DPsi||_{C^k} <= 4 A_k K (1 + ||DPsi||_{C^(k-1)})^k for k = 1, 2, 3. Hand proof, markdown sec 3."""
    return sorry("recursion for the derivative of the inverse, three steps, using DPsi = N o Psi")
