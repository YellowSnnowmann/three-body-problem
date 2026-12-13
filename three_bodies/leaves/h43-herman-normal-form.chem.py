"""Scalar steps of the lemma h43-herman-normal-form (see the markdown beside it).

Joins by reading, which no program here checks: R1, R2, R3 of the markdown, that is, (R1) the exact
return differs from the angle-free model by O(p^N) in C^8 in (lambda, t, z) for every fixed N (note
184 sec 3); (R2) p^3 omega tends in C^8 to Omega0(t) = K (rho/(2t))^(3/2), also in z (note 184 sec 3
and note 185 (5)); (R3) the invariant graph is within O(p^J) of z_*(t) in C^5, for every fixed J
(note 184 sec 3, last paragraph). Two textbook facts are named sorries: the C^5 bound of an inverse
function from bounds on the function, and the chain rule bound for compositions.
Each other theorem checks one real-number step of the markdown, and nothing about dynamics.
"""

from chemlean import *


@theorem
def the_twist_coefficient_is_one_by_construction():
    """If omega = r + n + g on the graph, the longitude after one return is lam + g + r, up to the integer n."""
    lam, r, n, g = (unknown(x) for x in ("lam", "r", "n", "g"))
    return show((lam + (r + n + g)) - n == lam + g + r)


@theorem
def the_growth_of_r_is_exactly_the_change_of_omega():
    """With r = omega - n - g at both ends, r_plus - r = omega_plus - omega."""
    w1, w2, n, g = (unknown(x) for x in ("w1", "w2", "n", "g"))
    return show((w2 - n - g) - (w1 - n - g) == w2 - w1)


@theorem
def the_increment_splits_into_a_time_part_and_a_longitude_part():
    """A = W(lam+, t+), B = W(lam+, T), C = W(lam, T): A - C = (A - B) + (B - C)."""
    A, B, C = (unknown(x) for x in ("A", "B", "C"))
    return show(A - C == (A - B) + (B - C))


@theorem
def the_longitude_part_does_not_see_the_averaged_rate():
    """W = a(t) + b(lam, t) at the same t: the a terms cancel in W(lam+, T) - W(lam, T)."""
    a, b1, b2 = (unknown(x) for x in ("a", "b1", "b2"))
    return show((a + b1) - (a + b2) == b1 - b2)


@theorem
def the_inverse_in_r_gains_p_cubed_per_derivative():
    """dT/dr = 1/(d omega/dt) = p^3 / W_t, and W_t >= mu > 0 gives dT/dr <= p^3 / mu."""
    p, Wt, mu = unknown("p"), unknown("Wt"), unknown("mu")
    with given(p > 0, mu > 0, Wt >= mu):
        omega_t = Wt / p**3
        return show(1 / omega_t == p**3 / Wt) and show(p**3 / Wt <= p**3 / mu)


@theorem
def the_window_of_the_strip_fits_in_the_band():
    """delta = 4 p^3 / mu is at most d/2 once p^3 <= mu d / 8; then [t* - delta, t* + delta] lies in [3d, 4d] for t* = 7d/2."""
    p, mu, d = unknown("p"), unknown("mu"), unknown("d")
    with given(p > 0, mu > 0, d > 0, p**3 <= mu * d / 8):
        return (
            show(4 * p**3 / mu <= d / 2)
            and show(exact("7/2") * d - d / 2 == 3 * d)
            and show(exact("7/2") * d + d / 2 == 4 * d)
        )


@theorem
def the_strip_edges_are_reached_inside_the_window():
    """|r(t*)| <= 11/10 and slope at least mu/p^3 over a distance 4 p^3/mu raise |r| to at least 29/10 > 2."""
    rstar, rend, p, mu = (unknown(x) for x in ("rstar", "rend", "p", "mu"))
    with given(p > 0, mu > 0, rstar <= exact("11/10"), rstar >= -exact("11/10")):
        gain = (mu / p**3) * (4 * p**3 / mu)
        with given(rend >= rstar + gain):
            return show(gain == 4) and show(rend >= exact("29/10")) and show(rend > 2)


@theorem
def the_error_budget_closes_with_o_p_nine_in_t():
    """p^-3 * p^9 = p^6, and p^6 <= p for 0 < p <= 1: the factor p^-3 of phi is paid once, not per derivative."""
    p = unknown("p")
    with given(p > 0, p <= 1):
        return show(p**9 / p**3 == p**6) and show(p**6 <= p)


@theorem
def even_four_derivatives_at_p_cubed_each_need_only_a_fixed_power():
    """A pessimistic count p^-3 per derivative, five of them, on a bound p^N with N >= 18, still gives p^3."""
    p = unknown("p")
    with given(p > 0, p <= 1):
        return show(p**18 / p**15 == p**3) and show(p**3 <= 1)


@theorem
def golden_ratio_is_badly_approximable_core_step():
    """q >= 1, u = |gamma - a/q| < 1, v = |gamma' - a/q| <= u + 3, and u v q^2 >= 1 give q^2 u >= 1/4.

    Here gamma' = -(1+sqrt 5)/2, |gamma - gamma'| = sqrt 5 < 3, and u v q^2 = |a^2 + a q - q^2| >= 1.
    """
    q, u, v = unknown("q"), unknown("u"), unknown("v")
    with given(q >= 1, u > 0, u < 1, v > 0, v <= u + 3, u * v * q**2 >= 1):
        return show(v < 4) and show(q**2 * u >= exact("1/4"))


@theorem
def r_derivative_in_t_has_the_size_of_the_period_gradient():
    """If W_t = a' + b_t with |a' - w| <= w/4 and |b_t| <= w/4, then W_t >= w/2 for w > 0."""
    a1, bt, w = unknown("a1"), unknown("bt"), unknown("w")
    with given(w > 0, a1 >= w - w / 4, a1 <= w + w / 4, bt >= -w / 4, bt <= w / 4):
        return show(a1 + bt >= w / 2) and show(a1 + bt <= 3 * w / 2)


@theorem
def inverse_function_bounds_from_bounds_on_the_function():
    """If W is C^5 with bounded norm and W_t >= m > 0, its inverse in t is C^5 with a norm depending only on both.

    Not shown. Textbook: the implicit function theorem with parameters and the formula for the
    derivatives of an inverse. The lemma needs only that the bound is independent of p.
    """
    return sorry(
        "C^5 bound for the inverse of t -> W(lam, t), depending only on ||W||_{C^5} and 1/min W_t"
        " (implicit function theorem with parameter lam; Faa di Bruno for the inverse)"
    )


@theorem
def compositions_are_bounded_by_the_chain_rule():
    """||g o (f1, f2)||_{C^k} <= C(k) ||g||_{C^k} (1 + ||f||_{C^k})^k.

    Not shown. Textbook Faa di Bruno bound, used for b(lam + g + r, T(lam, r)) and tau(lam, T(lam, r)).
    """
    return sorry("Faa di Bruno bound for the C^k norm of a composition, with C(k) independent of p")


@theorem
def the_borrowed_estimates_of_note_184():
    """R1, R2, R3 of the markdown: the three hand estimates that this lemma takes from notes 184 and 185.

    Not shown. They are hand arguments in those notes, with no machine check.
    """
    return sorry(
        "R1: exact return = model + O(p^N) in C^8 for all N; R2: p^3 omega -> Omega0 in C^8, also in z;"
        " R3: invariant graph within O(p^J) of z_*(t) in C^5 for all J (notes 184 sec 3, 185 (5))"
    )


@theorem
def the_lemma_h43_herman_normal_form():
    """The shown scalar steps and the named sorries together give the lemma of the markdown, parts (i) to (iv)."""
    return (
        the_twist_coefficient_is_one_by_construction()
        and the_growth_of_r_is_exactly_the_change_of_omega()
        and the_increment_splits_into_a_time_part_and_a_longitude_part()
        and the_longitude_part_does_not_see_the_averaged_rate()
        and the_inverse_in_r_gains_p_cubed_per_derivative()
        and the_window_of_the_strip_fits_in_the_band()
        and the_strip_edges_are_reached_inside_the_window()
        and the_error_budget_closes_with_o_p_nine_in_t()
        and even_four_derivatives_at_p_cubed_each_need_only_a_fixed_power()
        and golden_ratio_is_badly_approximable_core_step()
        and r_derivative_in_t_has_the_size_of_the_period_gradient()
        and inverse_function_bounds_from_bounds_on_the_function()
        and compositions_are_bounded_by_the_chain_rule()
        and the_borrowed_estimates_of_note_184()
    )
