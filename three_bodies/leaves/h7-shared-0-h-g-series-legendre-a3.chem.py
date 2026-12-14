"""Companion to h7-shared-0-h-g-series-legendre-a3. Exact scalar checks for shared join G-series.

The shared statement (consumer h4-k4-cnew-mean-tide-bound, sections 4 and 9) rests on three facts:

  (i)   |P_n(x)| <= 1 for |x| <= 1, every n;
  (ii)  sum_{n>=2} w^{n-2} = 1/(1-w) <= 2 for 0 <= w <= 1/2;
  (iii) m1 beta^n + m2 alpha^n = mu (beta^{n-1} + alpha^{n-1}) <= mu for every n >= 2.

This program checks with chemlean's induction rule `repeats` the parts that are exact algebra for
every n, with no float and no case split:

  * mass_factor_identity_for_every_n: the EQUALITY of (iii), for every n >= 1, by carrying both
    sides as two recursively scaled sequences (r = m1 beta^n, s = mu beta^{n-1}, and the alpha pair)
    and keeping r == s, plus the sum t == u. The induction step multiplies by the fixed beta, alpha.
  * power_decay_for_every_n_at_least_two: the INEQUALITY of (iii), beta^{n-1} <= beta and
    alpha^{n-1} <= alpha for n >= 2, hence the sum <= alpha + beta = 1.
  * geometric_partial_sums_stay_below_two: every FINITE partial sum sum_{k=0}^{N} w^k is at most 2
    for 0 <= w <= 1/2, by the invariant (1-w) S + p = 1 with (S,p) -> (S+p, w p).

What this program does NOT check, and cannot: the all-order Legendre bound (i), the infinite limit
sum_{k>=0} w^k = 1/(1-w) in (ii), and the step from the finite partial sums to that infinite sum.
Those are analytic facts (a power series and a limit), not exact polynomial algebra; they are
proved by hand in the markdown and are the analysis base that bars strict closure. The finitely
many polynomial pieces (P_2 bounded, w <= 1/2, 1/(1-w) <= 2) are already checked in the consumer's
program; this file does not repeat them.
"""

from chemlean import *

# Fixed mass data for the multipole coefficients: alpha = m1/M, beta = m2/M, mu = m1 m2/M.
m1_, m2_, M_, mu_, alpha_, beta_ = (
    unknown("m1"),
    unknown("m2"),
    unknown("M", above=0),
    unknown("mu"),
    unknown("alpha"),
    unknown("beta"),
)


@theorem
def mass_ratios_are_in_the_unit_interval_and_sum_to_one():
    """From alpha = m1/M, beta = m2/M, M = m1 + m2, m1, m2 > 0: alpha + beta = 1 and
    0 < alpha, beta < 1. Exact algebra; no estimate. This shows the ratio facts used in the
    proofs below follow from the mass definitions, rather than being extra hypotheses; the two
    induction theorems carry the definitions themselves as `given`."""
    with given(
        m1_ > 0,
        m2_ > 0,
        m1_ + m2_ == M_,
        alpha_ == m1_ / M_,
        beta_ == m2_ / M_,
        example=[m1_ == 1, m2_ == 1, M_ == 2, alpha_ == 1 / 2, beta_ == 1 / 2],
    ):
        return (
            show(alpha_ + beta_ == 1)
            and show(alpha_ > 0)
            and show(beta_ > 0)
            and show(alpha_ < 1)
            and show(beta_ < 1)
        )


@theorem
def mass_factor_identity_for_every_n():
    """(iii), equality, for every n >= 1:

        m1 beta^n + m2 alpha^n = mu (beta^{n-1} + alpha^{n-1}).

    Carry r1 = m1 beta^n, s1 = mu beta^{n-1}, r2 = m2 alpha^n, s2 = mu alpha^{n-1}, and their
    sums t = r1 + r2, u = s1 + s2. At n = 1 all three kept equalities hold from the definitions
    of alpha, beta, mu. Each step multiplies r1, s1 by beta and r2, s2 by alpha, so the equalities
    r1 = s1 and r2 = s2 are kept; t and u follow the same products term by term, so t = u is kept.
    `repeats` then gives all three at every n >= 1, in particular every n >= 2.
    """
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
        m1_ + m2_ == M_,
        alpha_ == m1_ / M_,
        beta_ == m2_ / M_,
        mu_ == m1_ * m2_ / M_,
        example=[
            m1_ == 1,
            m2_ == 1,
            M_ == 2,
            alpha_ == 1 / 2,
            beta_ == 1 / 2,
            mu_ == 1 / 2,
        ],
    ):
        return repeats(
            [
                (r1, r1 * beta_),
                (s1, s1 * beta_),
                (r2, r2 * alpha_),
                (s2, s2 * alpha_),
                (t, r1 * beta_ + r2 * alpha_),
                (u, s1 * beta_ + s2 * alpha_),
            ],
            start=[
                (r1, m1_ * beta_),
                (s1, mu_),
                (r2, m2_ * alpha_),
                (s2, mu_),
                (t, m1_ * beta_ + m2_ * alpha_),
                (u, 2 * mu_),
            ],
            keeps=[r1 == s1, r2 == s2, t == u],
        )


@theorem
def power_decay_for_every_n_at_least_two():
    """(iii), inequality, for every n >= 2: beta^{n-1} + alpha^{n-1} <= 1.

    Carry p = beta^{n-1} and q = alpha^{n-1} from n = 2, where p = beta, q = alpha and
    p + q = alpha + beta = 1. Each step multiplies p by beta and q by alpha. With
    0 <= alpha, beta <= 1, p <= beta and q <= alpha are kept, and so is p + q <= 1.
    """
    p, q = unknown("p"), unknown("q")
    with given(
        m1_ > 0,
        m2_ > 0,
        m1_ + m2_ == M_,
        alpha_ == m1_ / M_,
        beta_ == m2_ / M_,
        example=[m1_ == 1, m2_ == 1, M_ == 2, alpha_ == 1 / 2, beta_ == 1 / 2],
    ):
        return repeats(
            [(p, p * beta_), (q, q * alpha_)],
            start=[(p, beta_), (q, alpha_)],
            keeps=[p <= beta_, q <= alpha_, p + q <= 1],
            example=[
                m1_ == 1,
                m2_ == 1,
                M_ == 2,
                alpha_ == 1 / 2,
                beta_ == 1 / 2,
                p == 0,
                q == 0,
            ],
        )


@theorem
def geometric_partial_sums_stay_below_two():
    """(ii) for every finite partial sum: with 0 <= w <= 1/2,
    S_N = sum_{k=0}^{N} w^k obeys S_N <= 2 for every N >= 0.

    Carry S = S_N and p = w^{N+1} from S = 1, p = w. Each step takes S -> S + p, p -> w p, which
    keeps (1-w) S + p = 1 and p >= 0; from these S <= 1/(1-w), and 1/(1-w) <= 2 because
    w <= 1/2. So every finite partial sum is below 2. The limit sum_{k>=0} w^k = 1/(1-w) is not
    checked here.
    """
    w, S, p = unknown("w"), unknown("S"), unknown("p")
    with given(
        w >= 0,
        w <= 1 / 2,
        example=[w == 1 / 2],
    ):
        return repeats(
            [(S, S + p), (p, p * w)],
            start=[(S, 1), (p, w)],
            keeps=[(1 - w) * S + p == 1, p >= 0, S <= 2],
            example=[w == 1 / 2, S == 3 / 2, p == 1 / 4],
        )


@theorem
def the_two_checked_inequalities_compose_to_the_mass_bound():
    """The exact algebra of the mass bound: given the equality of (iii) at one n and the decay
    inequalities beta^{n-1} <= beta, alpha^{n-1} <= alpha, the sum is at most mu. This is the
    order step that the two inductions above feed; it is plain addition and multiplication by
    mu > 0."""
    n1, n2, n3 = unknown("b_"), unknown("a_"), unknown("m_")
    with given(
        mu_ > 0,
        n1 <= beta_,
        n2 <= alpha_,
        beta_ + alpha_ == 1,
        n3 == mu_ * (n1 + n2),
        example=[
            mu_ == 1 / 2,
            n1 == 0,
            n2 == 0,
            beta_ == 1 / 2,
            alpha_ == 1 / 2,
            n3 == 0,
        ],
    ):
        return show(n3 <= mu_)


# Prints:
#
#     G-series exact checks: mass factor identity and decay hold for every n; finite geometric
#     partial sums are at most 2. The Legendre bound and the infinite geometric limit are the
#     hand analysis base.
#
@main
def report_checks():
    print(
        "G-series exact checks: mass factor identity and decay hold for every n; finite geometric"
        " partial sums are at most 2. The Legendre bound and the infinite geometric limit are the"
        " hand analysis base."
    )
