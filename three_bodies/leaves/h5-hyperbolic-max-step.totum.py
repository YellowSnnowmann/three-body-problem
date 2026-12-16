"""Scalar checks for lemma h5-hyperbolic-max-step (see h5-hyperbolic-max-step.md).

Setting (all in weighted max norm, M = max_i |y_i|): row i has rate a in [g, G] with
0 < g <= G <= 1/8, theta in (0, 1/8], eps <= theta g mu, mu < M, and the one-step
perturbation d of row i obeys |d| <= theta a M_source + eps.

Joins by reading, not checked here (named sorries at the end):
  J1  the exact return map has this row form with these constants (notes 183, 184 section 3);
  J2  every node of the traverse lies in the neighbourhood M <= r0 (H3);
  J3  the induction that turns the one-step claims into the structure of {j : M_j > mu}.
      (Its other half, ln(1+x) >= x/2 on (0,1], is now shown below from the rate.)
Only inequalities are checked here. No float is used.
"""

from totum import *


@theorem
def a_priori_forward_lower_bound_for_a_stable_row():
    """Stable row holding the maximum: next value is at least (1-2G) M - eps."""
    a, G, th, M, eps = (unknown(n) for n in ("a", "G", "th", "M", "eps"))
    with given(a > 0, a <= G, G <= 1 / 8, th > 0, th <= 1 / 8, M > 0, eps >= 0,
               example=[a == 1 / 8, G == 1 / 8, th == 1 / 8, M == 1, eps == 0]):
        low = (1 - a) * M - th * a * M - eps
        return show(low >= (1 - 2 * G) * M - eps)


@theorem
def a_priori_forward_lower_bound_for_an_unstable_row():
    """Unstable row holding the maximum: next value is at least (1-2G) M - eps."""
    a, G, th, M, eps = (unknown(n) for n in ("a", "G", "th", "M", "eps"))
    with given(a > 0, a <= G, G <= 1 / 8, th > 0, th <= 1 / 8, M > 0, eps >= 0,
               example=[a == 1 / 8, G == 1 / 8, th == 1 / 8, M == 1, eps == 0]):
        low = (1 + a) * M - th * a * M - eps
        return show(low >= (1 - 2 * G) * M - eps)


@theorem
def forward_growth_of_an_unstable_row():
    """|y_i| = M > mu, eps <= th g mu: next value >= (1 + g/2) M (in fact 1 + (1-2 th) g)."""
    a, g, th, M, mu, eps = (unknown(n) for n in ("a", "g", "th", "M", "mu", "eps"))
    with given(g > 0, g <= a, a <= 1 / 8, th > 0, th <= 1 / 8, mu > 0, M > mu, eps >= 0, eps <= th * g * mu,
               example=[g == 1 / 8, a == 1 / 8, th == 1 / 8, mu == 1, M == 2, eps == 0]):
        low = (1 + a) * M - th * a * M - eps
        return show(low >= (1 + (1 - 2 * th) * g) * M) and show((1 - 2 * th) * g >= g / 2)


@theorem
def comparability_of_consecutive_maxima():
    """From M_next >= (1-2G) M_prev - eps and eps < th a M_next: M_prev <= (7/5) M_next."""
    G, th, a, Mn, Mp, eps = (unknown(n) for n in ("G", "th", "a", "Mn", "Mp", "eps"))
    with given(a > 0, G >= a, G <= 1 / 8, th > 0, th <= 1 / 8, Mn > 0, eps >= 0, eps <= th * a * Mn,
               Mn >= (1 - 2 * G) * Mp - eps,
               example=[a == 1 / 8, G == 1 / 8, th == 1 / 8, Mn == 1, Mp == 1, eps == 0]):
        # (1 - 2G) >= 3/4 and eps <= Mn/64: Mp <= (Mn + eps) * 4/3 <= (65/64)(4/3) Mn < 7/5 Mn
        return show(Mp <= 7 * Mn / 5)


@theorem
def backward_growth_of_a_stable_row():
    """Stable row holds M_k = |y_{k,i}| > mu.  y_k = (1-a) y_{k-1} + d, |d| <= th a Mp + eps,
    Mp <= (7/5) M_k, eps < th a M_k.  Then |y_{k-1,i}| >= (1 + a/2) M_k."""
    a, th, M, Mp, eps, v, d = (unknown(n) for n in ("a", "th", "M", "Mp", "eps", "v", "d"))
    # v = |y_{k-1,i}| >= 0, (1-a) v >= M - |d| from the row identity, abs d bounded by dd
    dd = unknown("dd")
    with given(a > 0, a <= 1 / 8, th > 0, th <= 1 / 8, M > 0, Mp > 0, Mp <= 7 * M / 5, eps >= 0, eps <= th * a * M,
               dd >= 0, dd <= th * a * Mp + eps, v >= 0, (1 - a) * v >= M - dd,
               example=[a == 1 / 8, th == 1 / 8, M == 1, Mp == 1, eps == 0, dd == 0, v == 8 / 7]):
        # (1-a) v >= M - dd >= (1 - 12/5 th a) M ; and (1-a)(1+a/2) <= 1 - a/2 <= 1 - 12/5 th a
        return show(v >= (1 + a / 2) * M)


@theorem
def two_one_step_claims_cannot_reverse():
    """No reversal: x >= c y and y >= c x with c > 1, x > 0, y > 0 is impossible."""
    x, y, c = unknown("x"), unknown("y"), unknown("c")
    with given(c > 1, x > 0, y > 0, x >= c * y, example=[x == 2, y == 1, c == 2]):
        return show(c * x > y) and show(x > y)


@theorem
def node_count_from_geometric_growth():
    """(1+k)^m >= 1 + m k for k > 0 and whole m >= 0 is Bernoulli; here only the algebra
    that a growth factor q > 1 per step with q^m * mu < r0 forces q^m < r0/mu."""
    q, qm, mu, r0 = (unknown(n) for n in ("q", "qm", "mu", "r0"))
    with given(q > 1, qm > 0, mu > 0, qm * mu < r0, example=[q == 2, qm == 1, mu == 1, r0 == 2]):
        return show(qm < r0 / mu)


@theorem
def induction_closed_forward_for_unstable_type():
    """Named step, not shown by the prover: the set A_U of nodes whose maximum sits in an
    unstable row is closed under j -> j+1, and A_S under j -> j-1; M grows geometrically along both."""
    return sorry("induction on the segment, shown by hand in h5-hyperbolic-max-step.md section 4")


@theorem
def ln_one_plus_x_at_least_half_x():
    """ln(1+x) >= x/2 on (0,1].

    Shown from the rate: f(u) = ln(1+u) - u/2 is 0 at u = 0, and its rate 1/(1+u) - 1/2 is not
    below zero for 0 <= u <= x <= 1, so f(x) >= f(0) = 0 (`increases`, ADR 58). Used only to turn
    the node count into 4 ln(r0/mu)/g.
    """
    x, u = unknown("x"), unknown("u")
    with given(x > 0, x <= 1):
        # u is between the ends only to write ln(1 + u), as a log needs its argument above zero.
        with given(u >= 0, u <= x):
            f = log(1 + u) - u / 2
        grows = increases(f, by=u, start=0, end=x)
        return show(grows) and show(log(1 + x) >= x / 2, using=[grows])


@theorem
def exact_return_map_has_the_row_form():
    """J1: the exact return map in the weighted tube coordinates has the row form with small theta."""
    return sorry("dynamical input of note 184 section 3 and 5: derivative bounds of the return map, persistence of z_*(t); no machine check")


@theorem
def traverse_stays_in_the_neighbourhood():
    """J2: all nodes of a traverse lie in the weighted neighbourhood M <= r0."""
    return sorry("H3 (notes 184 section 2): a long safe crossing is forced into the local neighbourhood")
