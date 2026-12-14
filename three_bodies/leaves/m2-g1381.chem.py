"""Micro-obligation g1381, ledger row M1O-B1 for consumer child m1o-outside-band-lyapunov.

The exact claim (shard-1.json, gid g1381):

    H: reals a_0, ..., a_N.
    C: sum_{n=0}^{N-1} (a_n - a_{n+1}) = a_0 - a_N.
    Step: the telescoping sum cancels all inner terms.

The hypothesis is only that the a_n are reals, which is what an `unknown` is in chemlean; the
program adds no `given` of its own.  The conclusion is a sum of any length N, which is exactly
what `repeats` states: what holds before the first step and is kept by every step holds after any
number of steps.

How the sum is carried.  chemlean has no summation notation, so a finite sum of any length is
carried by a running total, which is the rule `repeats` exists for.  The state is a pair

    S    the running total, which starts at 0 and is the sum of the steps so far;
    a    the current term a_n.

One step adds the current difference and moves to the next term:

    S' = S + (a - a'),     a' = a_{n+1},     with a' a fresh real at every step.

The kept invariant is S == a_0 - a: the running total equals the first term minus the current
one.  It holds before the first step, where S = 0 and a = a_0 (the empty sum, 0 = a_0 - a_0,
which is the N = 0 case), and it is kept, because

    S' + a' = (S + a - a') + a' = S + a = a_0.

After N steps the running total S is sum_{n=0}^{N-1} (a_n - a_{n+1}) and a is a_N, so the
invariant reads sum_{n=0}^{N-1} (a_n - a_{n+1}) = a_0 - a_N.  The fresh next term a' is an
arbitrary real at each step, so every sequence a_0, ..., a_N of reals is covered, and `repeats`
covers every length N at once, including N = 0.

JOINS MADE BY READING: none.  The single step is the telescoping cancellation, which the ledger
assigns to this micro-obligation, and the program carries it out.  The running-total encoding is
the definition of a finite sum for `repeats`, not a join: `repeats` is the language's rule for a
sum of any length.  No A06 integral, no A15 trigonometry, no composition, no cited source, no
float, no `sorry`, and no desired conclusion is assumed -- S == a_0 - a is the invariant that
the program proves at the start and keeps, not a hypothesis.

The concrete theorem at the end is a check, not the proof: it sums a fixed exact rational
sequence of one length, so it cannot see an arbitrary length or an arbitrary real sequence.  The
`repeats` theorem is what proves the micro-obligation for every N.
"""

from fractions import Fraction

from chemlean import *


@theorem
def g1381_the_telescoping_sum_cancels_to_the_outer_difference():
    """sum_{n=0}^{N-1} (a_n - a_{n+1}) = a_0 - a_N for reals a_0, ..., a_N, at every length N.

    The state is the running total S and the current term a.  Each step replaces a by a fresh
    real a' and adds a - a' to S.  The invariant S == a_0 - a holds at the start (S = 0,
    a = a_0) and after every step, since (S + a - a') + a' = S + a = a_0.  After N steps S is
    the sum of the N differences and a is a_N, which is the claim.  `repeats` proves it for
    every number of steps, so every N and every real sequence is covered; the hypothesis is
    only that the terms are reals.
    """
    total = unknown("S")
    term = unknown("a_n")
    following = unknown("a_next")
    first = unknown("a_0")
    return repeats(
        [(total, total + term - following), (term, following)],
        start=[(total, 0), (term, first)],
        keeps=[total == first - term],
        new=[following],
    )


@theorem
def a_concrete_run_cancels_to_the_outer_difference():
    """A check, not the proof: the telescoping sum of five exact rational differences.

    The values are exact fractions, so this is an exact computation and not a float run.  It
    confirms the cancellation 3/7 - 8/7 = (3/7) - (8/7) at one length, but it ranges over one
    sequence only; the `repeats` theorem above is what covers every N and every real sequence.
    """
    values = [Fraction(k, 7) for k in (3, -2, 5, 1, -4, 8)]
    total = sum(values[n] - values[n + 1] for n in range(len(values) - 1))
    return total == values[0] - values[-1] and total == Fraction(-5, 7)
