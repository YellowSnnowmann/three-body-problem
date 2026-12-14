"""Companion to h7-shared-0-h-g-series-legendre-a2 (see the .md beside it).

Shared join G-series of h4-k4-cnew-mean-tide-bound, sections 4 and 9. The three facts are

  (L)  |P_n(x)| <= 1 for |x| <= 1 and every n >= 0;
  (G)  sum_{n>=2} w^{n-2} = 1/(1-w) <= 2 for 0 <= w <= 1/2;
  (M)  m1 beta^n + m2 alpha^n = mu (beta^{n-1} + alpha^{n-1}) <= mu for n >= 2;

and (T) the multipole tail of S is at most 2 mu r^2 / R^3.

WHAT THIS PROGRAM CHECKS (exact, every n, no float, no sorry).

  * the mass shares: with alpha = m1/M, beta = m2/M, M = m1 + m2, m1, m2 > 0, one has
    0 < alpha, beta < 1, alpha + beta = 1, mu = m1 beta = m2 alpha;
  * the mass-factor EQUALITY (M) for every n >= 2, by `repeats` on the two terms and their sums;
  * the mass-factor INEQUALITY (M) for every n >= 2, by `repeats` on m1 beta^n and m2 alpha^n,
    whose sum starts at mu and cannot rise because beta, alpha <= 1;
  * every finite geometric partial sum sum_{k=0}^{N} w^k <= 2 for 0 <= w <= 1/2, by the budget
    (1-w)S + p = 1, p = w^{N+1};
  * the finite WEIGHTED multipole tail, with the exact mass weights and ratio w:
    sum_{n=2}^{N} (m1 beta^n + m2 alpha^n) w^{n-2} <= 2 mu.
    This is stronger than the consumer's unweighted check: it carries the actual beta, alpha and
    w together, through the budget (1-w) sum + g <= mu with g = mu w^{n-2};
  * the low-degree Legendre bounds |P_0|, |P_1|, |P_2|, |P_3| <= 1 on |x| <= 1. These are spot
    checks only; the all-order (L) is not polynomial in n and is not checked here.

WHAT THIS PROGRAM DOES NOT CHECK, AND CANNOT. The all-order Legendre bound (L); the closed form
of the infinite geometric sum in (G); and the step from finite partial sums to the infinite tail.
Those are real analysis (a power series, differentiation and a limit), not exact polynomial
algebra. They are proved by hand in the .md: the Legendre bound by the ODE identity
A_n' = 2x P_n'^2 with A_n = (1-x^2)P_n'^2 + n(n+1)P_n^2, not by the Laplace integral of
h6-shared-join-29. The analysis base is what bars strict closure.
"""

from chemlean import *

m1_, m2_ = unknown("m1", above=0), unknown("m2", above=0)
M_ = m1_ + m2_
alpha_ = m1_ / M_
beta_ = m2_ / M_
mu_ = m1_ * m2_ / M_


@theorem
def mass_shares_are_in_the_unit_interval():
    """alpha = m1/M, beta = m2/M, M = m1 + m2, m1, m2 > 0: 0 < alpha, beta < 1,
    alpha + beta = 1, mu = m1 beta = m2 alpha. Exact algebra, no estimate."""
    with given(m1_ > 0, m2_ > 0):
        return (
            show(alpha_ > 0)
            and show(alpha_ < 1)
            and show(beta_ > 0)
            and show(beta_ < 1)
            and show(alpha_ + beta_ == 1)
            and show(mu_ == m1_ * beta_)
            and show(mu_ == m2_ * alpha_)
        )


@theorem
def mass_factor_equality_for_every_order():
    """(M), equality, for every n >= 2:

        m1 beta^n + m2 alpha^n = mu (beta^{n-1} + alpha^{n-1}).

    Carry r1 = m1 beta^n, s1 = mu beta^{n-1}, r2 = m2 alpha^n, s2 = mu alpha^{n-1}, and the two
    sums t = r1 + r2, u = s1 + s2. At n = 2 the pairs agree because mu beta = m1 beta^2 and
    mu alpha = m2 alpha^2; each step multiplies both sides of each pair by beta, resp. alpha, and
    rebuilds t, u from the products. `repeats` gives t = u at every n >= 2."""
    r1, s1, r2, s2, t, u = (
        unknown("r1"),
        unknown("s1"),
        unknown("r2"),
        unknown("s2"),
        unknown("t"),
        unknown("u"),
    )
    with given(
        m1_ > 0,
        m2_ > 0,
        example=[m1_ == 1, m2_ == 1],
    ):
        return repeats(
            [
                (r1, beta_ * r1),
                (s1, beta_ * s1),
                (r2, alpha_ * r2),
                (s2, alpha_ * s2),
                (t, beta_ * r1 + alpha_ * r2),
                (u, beta_ * s1 + alpha_ * s2),
            ],
            start=[
                (r1, m1_ * beta_**2),
                (s1, mu_ * beta_),
                (r2, m2_ * alpha_**2),
                (s2, mu_ * alpha_),
                (t, m1_ * beta_**2 + m2_ * alpha_**2),
                (u, mu_ * beta_ + mu_ * alpha_),
            ],
            keeps=[r1 == s1, r2 == s2, t == u],
        )


@theorem
def mass_factor_is_at_most_mu_for_every_order():
    """(M), inequality, for every n >= 2: m1 beta^n + m2 alpha^n <= mu.

    Carry b = m1 beta^n and a = m2 alpha^n from n = 2, where b + a = mu exactly. Each step
    multiplies b by beta and a by alpha, with 0 <= alpha, beta <= 1, so the sum cannot rise."""
    b, a = unknown("b"), unknown("a")
    with given(
        m1_ > 0,
        m2_ > 0,
        alpha_ >= 0,
        alpha_ <= 1,
        beta_ >= 0,
        beta_ <= 1,
        example=[m1_ == 1, m2_ == 1],
    ):
        return repeats(
            [(b, beta_ * b), (a, alpha_ * a)],
            start=[(b, m1_ * beta_**2), (a, m2_ * alpha_**2)],
            keeps=[b >= 0, a >= 0, b + a <= mu_],
        )


@theorem
def finite_geometric_partial_sums_are_at_most_two():
    """(G), finite form: for 0 <= w <= 1/2 and every N, S = 1 + w + ... + w^N <= 2.

    Keep the budget (1 - w) S + p = 1 with p = w^{N+1}: one more term moves S to S + p and p to
    p w, which leaves the budget at 1; p >= 0 gives (1 - w) S <= 1, and 1 - w >= 1/2."""
    w, total, p = unknown("w"), unknown("total"), unknown("p")
    with given(w >= 0, w <= 1 / 2):
        return repeats(
            [(total, total + p), (p, p * w)],
            start=[(total, 1), (p, w)],
            keeps=[total >= 0, p >= 0, (1 - w) * total + p == 1, total <= 2],
        )


@theorem
def finite_weighted_multipole_tail_is_at_most_two_mu():
    """The finite weighted tail sum_{n=2}^{N} (m1 beta^n + m2 alpha^n) w^{n-2} <= 2 mu,
    for every N >= 2, 0 <= w <= 1/2. The induction's first state is n = 2, so N - 1 steps
    reach the upper limit N.

    Carry the current term split as x = m1 beta^n w^{n-2}, y = m2 alpha^n w^{n-2}, its budget
    g = mu w^{n-2}, and the sum S of the terms already taken. One step takes
    (x, y, g) -> (beta w x, alpha w y, w g) and S -> S + x + y. The kept claims are x, y, g >= 0,
    S >= 0, x + y <= g, (1 - w) S + g <= mu, and S <= 2 mu. The first two survive because
    beta w, alpha w <= w and x + y <= g; the budget survives because
    (1 - w)(S + x + y) + w g = ((1 - w)S + g) + (1 - w)(x + y - g) <= mu; and
    S + x + y <= S + g = ((1 - w)S + g) + w S <= mu + (1/2)(2 mu) = 2 mu."""
    w, x, y, g, S = (unknown("w"), unknown("x"), unknown("y"), unknown("g"), unknown("S"))
    with given(
        m1_ > 0,
        m2_ > 0,
        alpha_ >= 0,
        alpha_ <= 1,
        beta_ >= 0,
        beta_ <= 1,
        w >= 0,
        w <= 1 / 2,
        mu_ > 0,
        example=[m1_ == 1, m2_ == 1, w == 0],
    ):
        return repeats(
            [(x, beta_ * w * x), (y, alpha_ * w * y), (g, w * g), (S, S + x + y)],
            start=[
                (x, m1_ * beta_**2),
                (y, m2_ * alpha_**2),
                (g, mu_),
                (S, 0),
            ],
            keeps=[
                x >= 0,
                y >= 0,
                g >= 0,
                S >= 0,
                x + y <= g,
                (1 - w) * S + g <= mu_,
                2 * mu_ >= S,
            ],
        )


@theorem
def low_degree_legendre_bounds():
    """Spot checks for (L), not its proof: P_0 = 1, P_1 = x, P_2 = (3x^2-1)/2,
    P_3 = (5x^3-3x)/2 obey |P_n(x)| <= 1 on |x| <= 1. The all-order bound is analytic."""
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
#     G-series a2 exact checks: mass share, mass-factor equality and decay for every n, finite
#     geometric and weighted multipole tails at most 2. Legendre all-order bound is analytic.
@main
def g_series_legendre_a2():
    print(
        "G-series a2 exact checks: mass share, mass-factor equality and decay for every n, finite"
        " geometric and weighted multipole tails at most 2. Legendre all-order bound is analytic."
    )
