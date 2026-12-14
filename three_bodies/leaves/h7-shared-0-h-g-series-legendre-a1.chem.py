"""Exact checks for the shared join h7-shared-0-h-g-series-legendre-a1 (see the .md beside it).

The join G-series of h4-k4-cnew-mean-tide-bound asks for three facts and their consequence:

  (L)  |P_n(x)| <= 1 for |x| <= 1 and every n >= 0;
  (G)  sum_{n>=2} w^{n-2} = 1/(1-w) <= 2 for 0 <= w <= 1/2;
  (M)  m1 beta^n + m2 alpha^n = mu (beta^{n-1} + alpha^{n-1}) <= mu for n >= 2;
  (T)  the multipole tail is at most 2 mu r^2 / R^3.

This program machine-checks, for every case, the exact algebraic and finite content:

  1. the mass shares 0 < alpha, beta < 1 and alpha + beta = 1, and mu = m1 beta = m2 alpha
     (the_mass_shares_are_positive_and_add_to_one,
      the_reduced_mass_is_each_mass_times_the_other_share);
  2. the mass-factor equality term by term: with b = beta^{n-1} and a = alpha^{n-1} any two
     numbers standing for the powers, mu (b + a) = m1 beta b + m2 alpha a, since mu = m1 beta
     and mu = m2 alpha (the_mass_factor_identity_holds_for_every_power);
  3. the mass-factor inequality for every n >= 2, by induction on the exponent: beta^n and
     alpha^n stay at or below their squares for n >= 2, so m1 beta^n + m2 alpha^n <= mu
     (the_mass_factor_is_at_most_mu);
  4. the finite geometric partial sums for every number of terms: (1 - w) S + p = 1 with
     p = w^{N+1}, so S <= 1/(1-w) <= 2 (the_geometric_partial_sums_are_at_most_two);
  5. the finite multipole tail for every number of terms, scaled by budget = mu r^2/R^3,
     is at most 2 budget (the_finite_multipole_tail_is_at_most_two_budget);
  6. the low-degree Legendre bounds |P_0| = 1, |P_1(x)| = |x| <= 1, |P_2(x)| <= 1,
     |P_3(x)| <= 1 on |x| <= 1, the finite instances of (L) (the low-degree theorems).

The all-order Legendre bound (L), the closed form of the infinite sum in (G), and the infinite
limit of the tail are real analysis, not exact algebra; chemlean cannot check them. They are
proved in the .md, by Laplace's integral representation. This program therefore checks the
algebraic core under them; it does not close the join on its own. There is no sorry and no
float.

The consumer's own program already checks P_2 and the ratio 1/(1-w) <= 2
(the_quadrupole_angular_factor_is_bounded, the_multipole_ratio_is_at_most_a_half). They are
restated here so this file stands alone.
"""

from chemlean import *

m1, m2 = unknown("m1", above=0), unknown("m2", above=0)
M = m1 + m2
alpha, beta = m1 / M, m2 / M
mu = m1 * m2 / M


@theorem
def the_mass_shares_are_positive_and_add_to_one():
    """alpha = m1/M, beta = m2/M with m1, m2 > 0. Then 0 < alpha, beta < 1 and alpha+beta = 1."""
    with given(m1 > 0, m2 > 0):
        return (
            show(alpha > 0)
            and show(alpha < 1)
            and show(beta > 0)
            and show(beta < 1)
            and show(alpha + beta == 1)
        )


@theorem
def the_reduced_mass_is_each_mass_times_the_other_share():
    """mu = m1 m2/M obeys mu = m1 beta and mu = m2 alpha, with beta = m2/M and alpha = m1/M."""
    with given(m1 > 0, m2 > 0):
        return show(mu == m1 * beta) and show(mu == m2 * alpha)


@theorem
def the_mass_factor_identity_holds_for_every_power():
    """For any b, a (standing for beta^{n-1}, alpha^{n-1}),
    mu (b + a) = m1 beta b + m2 alpha a, because mu = m1 beta and mu = m2 alpha.

    This is the equality in (M), term by term. It holds for every n >= 2 by putting b and a to
    the two powers; the identity itself does not depend on n."""
    b, a = unknown("b"), unknown("a")
    with given(m1 > 0, m2 > 0):
        return show(mu * (b + a) == m1 * beta * b + m2 * alpha * a)


@theorem
def the_mass_factor_is_at_most_mu():
    """For every n >= 2, m1 beta^n + m2 alpha^n <= mu.

    Induct on the exponent from n = 2: keep the two powers at or below beta^2 and alpha^2. At
    n = 2 the sum is m1 beta^2 + m2 alpha^2 = mu, and each step multiplies by beta <= 1 and
    alpha <= 1, so it cannot rise."""
    b, a = unknown("b", above=0), unknown("a", above=0)
    with given(m1 > 0, m2 > 0, beta >= 0, beta <= 1, alpha >= 0, alpha <= 1):
        return repeats(
            [(b, b * beta), (a, a * alpha)],
            start=[(b, beta**2), (a, alpha**2)],
            keeps=[b >= 0, a >= 0, m1 * b + m2 * a <= mu],
        )


@theorem
def the_geometric_partial_sums_are_at_most_two():
    """For 0 <= w <= 1/2 and every N, S = 1 + w + ... + w^N <= 2.

    Keep the budget (1 - w) S + p = 1 with p = w^{N+1}: it is 1 at N = 0, and one more term
    moves S to S + p and p to p w, which leaves the budget at 1. As p >= 0, (1 - w) S <= 1,
    and 1 - w >= 1/2, so S <= 2."""
    w, total, p = unknown("w"), unknown("total", above=0), unknown("p", above=0)
    with given(w >= 0, w <= 1 / 2):
        return repeats(
            [(total, total + p), (p, p * w)],
            start=[(total, 1), (p, w)],
            keeps=[total >= 0, p >= 0, (1 - w) * total + p == 1, total <= 2],
        )


@theorem
def the_finite_multipole_tail_is_at_most_two_budget():
    """For budget = mu r^2/R^3 >= 0 and 0 <= w <= 1/2, every finite tail
    budget (1 + w + ... + w^N) is at most 2 budget.

    Same budget identity, scaled: (1 - w) total + p = budget with p the next term."""
    w = unknown("w")
    budget, total, p = (
        unknown("budget", above=0),
        unknown("total", above=0),
        unknown("p", above=0),
    )
    with given(w >= 0, w <= 1 / 2, budget >= 0):
        return repeats(
            [(total, total + p), (p, p * w)],
            start=[(total, budget), (p, budget * w)],
            keeps=[total >= 0, p >= 0, (1 - w) * total + p == budget, total <= 2 * budget],
        )


@theorem
def the_first_legendre_polynomials_are_bounded():
    """P_0 = 1, P_1(x) = x, P_2(x) = (3x^2 - 1)/2, P_3(x) = (5x^3 - 3x)/2. On |x| <= 1 each
    is at most 1 in modulus. These are the finite instances of (L) that exact algebra reaches;
    the all-order bound is in the .md."""
    x = unknown("x")
    with given(x >= -1, x <= 1):
        return (
            show(1 >= -1)
            and show(1 <= 1)
            and show(x >= -1)
            and show(x <= 1)
            and show((3 * x**2 - 1) / 2 >= -1)
            and show((3 * x**2 - 1) / 2 <= 1)
            and show((5 * x**3 - 3 * x) / 2 >= -1)
            and show((5 * x**3 - 3 * x) / 2 <= 1)
        )


# Prints:
#
#     the mass shares, the reduced mass, and the mass-factor identity: ok
#     the mass factor is at most mu for every n >= 2, and the finite tails are at most 2 budget
@main
def g_series_legendre():
    print("the mass shares, the reduced mass, and the mass-factor identity: ok")
    print(
        "the mass factor is at most mu for every n >= 2, and the finite tails are at most 2 budget"
    )
