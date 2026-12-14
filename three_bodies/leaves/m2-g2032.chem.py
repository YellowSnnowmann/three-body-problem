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
`repeats`, which is proof by induction.  The running state is the term index `n` and the
partial sum `S`, stepping

    n  ->  n + 1,        S  ->  S + t,

from `n = N + 1` and `S = 0`, with `t = C / (n + n0)` the term at the old index.  The kept
invariant is the crossed form

    S * (2 N (1 + n0))  >=  (n - (N + 1)) * C,

which says: the terms already passed sum to at least their number times the per-term lower
bound `C / (2 N (1 + n0))`.  The crossed form is used because a claim in chemlean may not
divide by an expression containing an unknown.  At the terminal index `n = 2N + 1`, where the
`N` terms `n = N+1, ..., 2N` have all been added, it reads `S * (2 N (1 + n0)) >= N * C`,
which is `S >= C / (2 (1 + n0))`: the obligation's conclusion, with `S` the block sum.

Joins made by reading: none that a program could check are claimed as checked.  The
identification of the block sum with the running partial sum at the terminal index is the
definition of the finite sum, not a separate premise; but see the md, which states plainly
that the terminal specialization of the induction is not itself a separate chemlean rule.
No source is used, no other leaf is composed in, and there is no float. There is no A06
integral, no A15 trigonometry, no wave-integral composition, and no `sorry`.
"""

from chemlean import *

N = unknown("N")
n0 = unknown("n0")
C = unknown("C")
n = unknown("n")
S = unknown("S")
t = unknown("t")


@theorem
def g2032_the_term_is_at_least_the_lower_bound():
    """`N >= 1`, `n0 >= 1`, `C > 0`, `1 <= n <= 2N`, `t (n + n0) = C` give
    `t * (2 N (1 + n0)) >= C`, that is `t >= C / (2 N (1 + n0))`.

    The equality gives `t = C / (n + n0)`.  Since `n <= 2N` and `n0 <= 2N n0`, the
    denominator `n + n0` is at most `2N (1 + n0)`; with `C > 0` the quotient is therefore at
    least `C / (2 N (1 + n0))`.  This is the single `each term >= C / ((1+n0) 2N)` step.
    """
    with given(
        N >= 1,
        n0 >= 1,
        C > 0,
        n >= 1,
        n <= 2 * N,
        t * (n + n0) == C,
        example=[N == 1, n0 == 1, C == 1, n == 2, t == 1 / 3],
    ):
        return show(t * (2 * N * (1 + n0)) >= C)


@theorem
def g2032_the_block_sum_is_at_least_its_term_count_times_the_bound():
    """Under exactly `N >= 1`, `n0 >= 1`, `C > 0`: the invariant

        S * (2 N (1 + n0))  >=  (n - (N + 1)) * C

    holds at the start `S = 0, n = N+1` and is kept by one step `n -> n+1`, `S -> S + t`.

    `each` gives the term `t (n + n0) = C` and the range `1 <= n <= 2N`; it is the definition
    of the term and the index range, and `repeats` assumes it at every step.  The step turns
    it into `t * (2 N (1 + n0)) >= C`, exactly the per-term bound checked by
    `g2032_the_term_is_at_least_the_lower_bound`, so adding `t` raises the right side by `C`.
    `repeats` checks the start and the step, hence the invariant holds after any number of
    steps, that is for every prefix `n = N+1, ..., 2N+1`.
    """
    with given(N >= 1, n0 >= 1, C > 0):
        return repeats(
            [(n, n + 1), (S, S + t)],
            start=[(n, N + 1), (S, 0)],
            keeps=[
                S * (2 * N * (1 + n0)) >= (n - (N + 1)) * C,
                n >= N + 1,
                n + n0 > 0,
            ],
            new=[t],
            each=[t * (n + n0) == C, n <= 2 * N, n >= 1],
            example=[N == 1, n0 == 1, C == 1, n == 2, t == 1 / 3, S == 0],
        )


@theorem
def g2032_at_the_block_end_the_sum_clears_the_bound():
    """`N >= 1`, `n0 >= 1`, `C > 0`, `S * (2 N (1 + n0)) >= N C` give `S * (2 (1 + n0)) >= C`,
    that is `S >= C / (2 (1 + n0))`.

    This is the terminal index `n = 2N + 1` of the invariant: `n - (N + 1) = N`.  Dividing the
    given by `N > 0` is the last step to the obligation's exact conclusion, written crossed.
    The given is the invariant at the end of the block, supplied by the induction; this
    theorem is the checked arithmetic that turns it into the conclusion.
    """
    with given(
        N >= 1,
        n0 >= 1,
        C > 0,
        S * (2 * N * (1 + n0)) >= N * C,
        example=[N == 1, n0 == 1, C == 1, S == 1 / 4],
    ):
        return show(S * (2 * (1 + n0)) >= C)
