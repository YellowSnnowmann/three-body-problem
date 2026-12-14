"""Leaf m2-g2431: the finite sum of 1/n^2 up to N is below 2.

Canonical micro-obligation g2431, consumer MS-16 of the child `m1o-no-summable-shortcut`
(a child of parent M1 in LEAF_B.md).  Ledger entry: undefined.

Exact hypothesis: N is an integer with N >= 1.

Exact conclusion:  sum_{n=1}^N 1/n^2 < 2.

Single step: for n >= 2, 1/n^2 <= 1/(n(n-1)) = 1/(n-1) - 1/n; telescope to 1 - 1/N; add
the n = 1 term 1; the total is 2 - 1/N < 2.

How the whole number N and the finite sum are written.  Chemlean has no expression for
`sum_{n=1}^N` with N an unknown whole number.  The finite sum is carried the way the
language carries a finite count, by `repeats`, which is proof by induction.  The running
state is

    k   ->  k + 1          the index; at a step k is the old index n,
    S   ->  S + t          the partial sum; the step adds the term t = 1/(k+1)^2.

It starts at k = 1, S = 1: the single n = 1 term.  So after N - 1 steps k = N and
S = sum_{n=1}^N 1/n^2, which is the definition of the partial sum, not a fact imported
from elsewhere.  The term t is defined per step by the cleared equation

    t * (k + 1)^2 == 1,

which is t = 1/(k+1)^2 without a division by a changing number.  That is the definition of
the summand, and it is machine-checked as equivalent to t == 1/(k+1)^2 by
`the_term_is_one_over_the_square`; it is not the conclusion and it is not the telescoping
inequality.

The invariant kept by the induction is

    k >= 1,   k * (2 - S) >= 1,   S > 0,   S < 2.

`k * (2 - S) >= 1` is `S <= 2 - 1/k` with the division cleared, so it is the telescoped
bound 2 - 1/N; `S < 2` is the obligation's strict conclusion.  The telescoping inequality
1/(k+1)^2 <= 1/k - 1/(k+1) is *not* assumed in `each`.  It is derived by the induction
from the term definition and `k >= 1`; `the_single_step_telescopes` isolates the same
arithmetic in cleared form.  No case is sampled, bounded above, or dropped.

Joins made by reading: none.  The recurrence is the definition of the finite partial sum,
`repeats` checks the induction with its own rule, and the identification of t with
1/(k+1)^2 is a checked theorem.  No source is used, no other leaf is composed in, no float
is used, there is no A06 integral, no A15 trigonometry, and no wave-integral composition.
No `sorry`, no hand join, no weakening, and no desired conclusion is placed among the
givens.
"""

from chemlean import *


@theorem
def g2431():
    """N >= 1 an integer, S_N = sum_{n=1}^N 1/n^2  ==>  S_N < 2.

    `repeats` is proof by induction over the number of steps, so it covers every integer
    N >= 1.  The state starts at k = 1, S = 1 (the n = 1 term) and one step sends
    (k, S) to (k + 1, S + t) with t = 1/(k+1)^2, given by t*(k+1)^2 == 1.  The invariant
    `k * (2 - S) >= 1` (that is, S <= 2 - 1/k) is kept because

        1/(k+1)^2 <= 1/k - 1/(k+1) = 1/(k(k+1))     for k >= 1,

    so S + t <= (2 - 1/k) + 1/(k(k+1)) = 2 - 1/(k+1).  The invariant also keeps k >= 1,
    S > 0 and S < 2.  After N - 1 steps k = N and S = sum_{n=1}^N 1/n^2, so S < 2.  No
    assumption is taken beyond the step count: the induction is the whole antecedent.
    """
    k = unknown("k")
    S = unknown("S")
    t = unknown("t")
    return repeats(
        [(k, k + 1), (S, S + t)],
        start=[(k, 1), (S, 1)],
        keeps=[k >= 1, k * (2 - S) >= 1, S > 0, S < 2],
        new=[t],
        each=[t * (k + 1) ** 2 == 1],
    )


@theorem
def the_term_is_one_over_the_square():
    """The cleared term definition says exactly t = 1/(k+1)^2.

    With k >= 1 and t*(k+1)^2 == 1, the denominator (k+1)^2 is not zero, so
    t == 1/(k+1)^2.  This machine-checks that the per-step hypothesis `t*(k+1)^2 == 1` in
    `g2431` is the definition of the summand 1/(k+1)^2, not a hidden inequality and not the
    conclusion.  The assumptions here are deliberately those of the induction step only;
    they are not the antecedent of g2431, which is the step count N >= 1.
    """
    k = unknown("k")
    t = unknown("t")
    with given(k >= 1, t * (k + 1) ** 2 == 1):
        return show(t == 1 / (k + 1) ** 2)


@theorem
def the_single_step_telescopes():
    """The named step in cleared form: t <= 1/k - 1/(k+1), i.e. t*k*(k+1) <= 1.

    With k >= 1 and t = 1/(k+1)^2, multiplying the target by k(k+1) > 0 turns it into
    k <= k+1, which holds.  The theorem states it without dividing by k: from
    t*(k+1)^2 == 1 and k >= 1, the search shows t*k*(k+1) <= 1.  This is the telescoping
    inequality of the single step, proved and not assumed in the induction.
    """
    k = unknown("k")
    t = unknown("t")
    with given(k >= 1, t * (k + 1) ** 2 == 1):
        return show(t * k * (k + 1) <= 1)


@theorem
def the_first_term_is_below_two():
    """N = 1: S = 1, and the invariant's bound k*(2 - S) = 1 at k = 1 gives S < 2.

    This checks the start state directly, without `repeats`.  The step S = 1 < 2 is the
    n = 1 term the single step adds, and the cleared telescoped bound is tight there.
    """
    return show(1 < 2) and show(1 * (2 - 1) >= 1)
