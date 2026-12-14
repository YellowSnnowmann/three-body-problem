"""Micro-obligation g2032 for consumer MS-05 (child `m1o-no-summable-shortcut`).

Ledger entry: undefined. The row is MS-05 of
`m1-extract-m1o-no-summable-shortcut.md`, read only to copy the claim's exact words.

Exact hypotheses: `N >= 1`; `n0 >= 1`; `C > 0`.

Exact conclusion:

    sum_{n=N+1}^{2N} C / (n + n0)  >=  C / (2 (1 + n0)).

Single step: `n >= 1` gives `n + n0 <= (1 + n0) n`, so each term is at least
`C / ((1 + n0) n) >= C / ((1 + n0) 2N)`, and there are `N` terms.

How the finite sum is written.  Chemlean has no symbol for a sum whose length `N` is an
unknown whole number.  The sum is carried the way the language carries a finite count: by
`repeats`, which is proof by induction.  A block sum is a difference of two prefix sums,

    sum_{n=N+1}^{2N} C / (n + n0) = sum_{n=2}^{2N} C / (n + n0)
                                   - sum_{n=2}^{N}  C / (n + n0),

and each prefix sum is a literal accumulation of summands.  The running state is the block
index `N`, the upper prefix `T`, and the lower prefix `P`, stepping

    N  ->  N + 1,
    T  ->  T + p + q,     p = C / (2N + 1 + n0),  q = C / (2N + 2 + n0),
    P  ->  P + r,         r = C / (N + 1 + n0),

from `N = 1`, `T = C / (2 + n0)` (the single term `n = 2`) and `P = 0` (the empty sum).
So after `k` steps `N = 1 + k`, `T` is exactly `sum_{n=2}^{2N} C/(n+n0)`, and `P` is exactly
`sum_{n=2}^{N} C/(n+n0)`.  `T` and `P` are carried by adding their own summands, so each is a
partial sum by construction; the block sum is their difference, which is the definition of a
sum over an interval.  This is the language's way of carrying a finite sum, not a separate
mathematical premise.

The kept invariant is the crossed form

    (T - P) * (2 (1 + n0))  >=  C,

which is the obligation's conclusion with the block sum for `T - P`: dividing by the positive
`2 (1 + n0)` gives `T - P >= C / (2 (1 + n0))`.  The crossed form is used because a claim in
chemlean may not divide by an expression containing an unknown.  `repeats` checks the start
and that one step keeps the invariant, so it holds after any number of steps; `N = 1 + k`
then runs over every integer `N >= 1`, with no step count chosen.  This is the repair of the
earlier gap: the induction is over `N` itself, not over a term index inside a fixed block.

`g2032_the_two_added_terms_cover_the_one_removed` checks the only inequality a step needs:
the two terms the upper limit gains cover the one term the lower limit loses.  It is a
machine-checked arithmetic theorem and is passed to the induction in `using`.

Joins made by reading: none beyond the definitional identification of `T` and `P` with the
two prefix sums and of the block sum with their difference, which is how the language carries
a finite sum.  No source is used, no other leaf is composed in, and there is no float.  There
is no A06 integral, no A15 trigonometry, no wave-integral composition, and no `sorry`.
"""

from chemlean import *

# Fixed data of the obligation.
n0 = unknown("n0")
C = unknown("C")

# The running state: the block index N, the upper prefix T, and the lower prefix P.
N = unknown("N")
T = unknown("T")
P = unknown("P")

# The new numbers of a step: the two terms the upper limit gains, p and q, and the one term
# the lower limit loses, r.
p = unknown("p")
q = unknown("q")
r = unknown("r")


@theorem
def g2032_the_two_added_terms_cover_the_one_removed():
    """`N >= 1`, `n0 >= 1`, `C > 0`, `p (2N+1+n0) = C`, `q (2N+2+n0) = C`, `r (N+1+n0) = C`
    give `p + q - r >= 0`.

    `p`, `q` and `r` are the terms at the indices `2N+1`, `2N+2` and `N+1`.  Their quotient
    form is `p + q - r = C (N + 1 + 2 (N+1) n0 + n0^2) /
    ((2N+1+n0) (2N+2+n0) (N+1+n0))`, whose numerator and denominator are positive.  This is
    the arithmetic that one step of the block recurrence needs, checked as a theorem of its
    own so the induction can rest on it.
    """
    with given(
        N >= 1,
        n0 >= 1,
        C > 0,
        p * (2 * N + 1 + n0) == C,
        q * (2 * N + 2 + n0) == C,
        r * (N + 1 + n0) == C,
    ):
        return show(p + q - r >= 0)


@theorem
def g2032_the_block_sum_is_at_least_C_over_twice_one_plus_n0():
    """Under exactly `N >= 1`, `n0 >= 1`, `C > 0`: the invariant

        (T - P) * (2 (1 + n0))  >=  C

    holds at the start `N = 1`, `T = C/(2+n0)`, `P = 0` and is kept by one step that adds the
    two new upper terms `p`, `q` and the one removed lower term `r`.

    `each` gives the term relations `p (2N+1+n0) = C`, `q (2N+2+n0) = C`, `r (N+1+n0) = C`;
    they are the definition of the terms, and `repeats` assumes them at every step.  The
    helper theorem turns them into `p + q - r >= 0`, so the step adds a nonnegative amount to
    `T - P` and keeps the crossed bound.  `N >= 1` is kept too, as the helper and the positive
    denominators need it.  `repeats` checks the start and the step, hence the invariant holds
    after any number of steps; after `k` steps `N = 1 + k`, `T` and `P` are the two prefix sums
    at `2N` and `N`, and `T - P` is the block sum.  Since `N` is the step count, every integer
    `N >= 1` is covered and no step count is chosen.
    """
    with given(n0 >= 1, C > 0):
        return repeats(
            [(N, N + 1), (T, T + p + q), (P, P + r)],
            start=[(N, 1), (T, C / (2 + n0)), (P, 0)],
            keeps=[(T - P) * (2 * (1 + n0)) >= C, N >= 1],
            new=[p, q, r],
            each=[
                p * (2 * N + 1 + n0) == C,
                q * (2 * N + 2 + n0) == C,
                r * (N + 1 + n0) == C,
            ],
            using=[g2032_the_two_added_terms_cover_the_one_removed],
            example=[
                N == 1,
                n0 == 1,
                C == 1,
                T == 1 / 3,
                P == 0,
                p == 1 / 4,
                q == 1 / 5,
                r == 1 / 3,
            ],
        )
