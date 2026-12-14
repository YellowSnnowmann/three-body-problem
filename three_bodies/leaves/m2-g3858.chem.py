"""Micro-obligation g3858: a finite run of terms each at least `e` sums to at least `N0 e`.

Canonical micro-obligation g3858, serving consumer M1O-A7 of child
`m1o-outside-band-lyapunov` (parent M1, LEAF_B.md).  The row is

    M1O-A7   eta_1,...,eta_N >= e, e > 0, N >= N0   ==>   sum_{n=1}^{N} eta_n >= N0 e
             the first N0 terms each contribute at least e, the rest are positive

of `three_bodies/leaves/m1-extract-m1o-outside-band-lyapunov.md`.  The runtime ledger entry for
g3858 in the workflow's `shard-1.json` carries the same hypotheses, conclusion and step; nothing
rests on text that was not read.

Exact hypotheses: eta_1, ..., eta_N >= e; e > 0; N >= N0.
Exact conclusion: sum_{n=1}^{N} eta_n >= N0 e.
Single step: the first N0 terms each contribute at least e, the rest are positive.

How the claim is carried.  Chemlean has no expression for `sum_{n=1}^{N}` with the count N an
unknown whole number, and no sequence type.  The finite sum is therefore carried the way the
language carries a finite count: by `repeats`, which is proof by induction.  The running state is

    S  ->  S + eta        the partial sum, one step adds the next term,
    k  ->  k - 1          the terms still to come; k starts at N,

starting from S = 0 (the empty sum) and k = N.  The next term `eta` is a new number at each step,
with exactly the obligation's per-term hypothesis `eta >= e` in `each`.  The induction's invariant
is

    S + k * e >= N0 * e,

which is what remains to be paid after `k` terms are still to come.  At the start k = N, so the
start check is `N * e >= N0 * e`, exactly the order comparison `N >= N0` under `e > 0`.  A step
adds a term at least `e` and lowers the remainder by exactly `e`, so the invariant is kept:

    (S + k e) + (eta - e) = (S + eta) + (k - 1) e >= N0 e.

After N steps k = 0 and the invariant reads `S >= N0 e`.  This is the literal micro-implication:
the first N0 terms each contribute at least e, and every remaining term is positive, so the total
is at least the floor N0 e.

What this program checks, exactly, under the stated assumptions:
  * `the_start_bound_is_at_least_the_floor`: from N >= N0 and e > 0 it shows N e >= N0 e, the
    start check of the induction, and the only place the order hypothesis is used.
  * `every_term_is_positive`: from eta >= e and e > 0 it shows eta > 0, the "rest are positive"
    half of the single step.
  * `g3858_partial_sum_reaches_the_floor`: the induction itself, from exactly N >= N0 and e > 0,
    with each step's new term under exactly eta >= e.  It shows the invariant after any number of
    steps, hence after N, where k = 0.
  * `the_endpoint_reads_as_the_obligation`: the invariant at k = 0, namely S >= N0 e.
  * `an_exact_instance_satisfies_the_hypotheses_and_conclusion`: one exact rational run of six
    terms, each at least e = 3, with N0 = 4 and N = 6, whose sum meets the floor.

What this program does NOT claim:
  * It does not prove the child `m1o-outside-band-lyapunov`, nor Theorem A, nor parent M1.  It
    supplies row M1O-A7 only.
  * No `sorry`, no hand join, no cited source, no A06 or A15 route, no wave-integral composition,
    no float, no hidden desired conclusion among the givens.  The antecedents are exactly
    `eta >= e` at each step, `e > 0`, and `N >= N0`; no case is weakened or dropped.

Joins by reading: none beyond reading the finite partial sum off the induction.  The recurrence
"start 0, add the next term at each step" is the definition of the finite partial sum
`sum_{n=1}^{N} eta_n`; `repeats` checks the induction with its own rule.  Every `eta_n` is one of
the numbers the fresh term `eta` stands for at a step, and all of them meet `eta >= e`.
"""

from fractions import Fraction as Q

from chemlean import *

# The fixed data of the obligation.  `N` is the number of terms and `N0` the floor count; both
# are counts, taken as plain nonnegative numbers.  `e` is the per-term floor.
N = unknown("N")
N0 = unknown("N0")
e = unknown("e")

# The running state: the partial sum `S` and the number `k` of terms still to come.
S = unknown("S")
k = unknown("k")

# The next term added by a step.  It is another number at each step.
eta = unknown("eta")


# --- The two halves of the single step -----------------------------------------------------------


@theorem
def the_start_bound_is_at_least_the_floor():
    """N >= N0 and e > 0  ==>  N e >= N0 e.

    Multiply the nonnegative difference N - N0 by the positive e.  This is the start check of
    the induction: with N terms still to come, N e is already at least the floor N0 e.
    """
    with given(N >= N0, e > 0):
        return show(N * e >= N0 * e)


@theorem
def every_term_is_positive():
    """eta >= e and e > 0  ==>  eta > 0.

    The "rest are positive" half of the single step: every term, not only the first N0, is at
    least e and so above zero.
    """
    with given(eta >= e, e > 0):
        return show(eta > 0)


# --- The micro-implication, by induction over the number of terms --------------------------------


@theorem
def g3858_partial_sum_reaches_the_floor():
    """eta_n >= e at every step, N >= N0, e > 0  ==>  after N steps the sum S >= N0 e.

    `repeats` is proof by induction over the number of steps, so it covers every N >= 0.  The
    state starts at the empty sum S = 0 with k = N terms still to come.  One step adds the next
    term `eta >= e` to S and lowers k by 1, so the invariant `S + k e >= N0 e` is kept:

        (S + k e) + (eta - e) = (S + eta) + (k - 1) e >= N0 e.

    At the start the invariant is N e >= N0 e, shown above from N >= N0 and e > 0.  After N
    steps k = 0, so S >= N0 e.  The only per-step hypothesis is exactly eta >= e; the only fixed
    hypotheses are exactly N >= N0 and e > 0.
    """
    with given(N >= N0, e > 0):
        return repeats(
            [(S, S + eta), (k, k - 1)],
            start=[(S, 0), (k, N)],
            keeps=[S + k * e >= N0 * e],
            new=[eta],
            each=[eta >= e],
        )


@theorem
def the_endpoint_reads_as_the_obligation():
    """S + k e >= N0 e and k = 0  ==>  S >= N0 e.

    The invariant after the last term, with no terms still to come, is the conclusion itself.
    """
    with given(S + k * e >= N0 * e, k == 0):
        return show(N0 * e <= S)


# --- Non-vacuity: an exact rational run of terms meeting the hypotheses and the conclusion -------


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """e = 3, N0 = 4, N = 6, terms 4, 3, 5, 3, 7, 5: every term >= 3, so the hypotheses hold,
    and the sum 27 is at least N0 e = 12."""
    e0, N00, N1 = Q(3), Q(4), Q(6)
    terms = (Q(4), Q(3), Q(5), Q(3), Q(7), Q(5))
    total = sum(terms, Q(0))
    return (
        all(term >= e0 for term in terms)
        and e0 > 0
        and N1 >= N00
        and len(terms) == int(N1)
        and total >= N00 * e0
    )


@main
def show_it():
    print("g3858 checked")
