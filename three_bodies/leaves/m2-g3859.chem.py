"""Micro-obligation g3859 for consumer M1O-B5 under child `m1o-outside-band-lyapunov`.

Ledger: OMITTED-LEDGER: exact text in shard-1.json at gid g3859.  The same row is
transcribed in `m1-extract-m1o-outside-band-lyapunov.md`, Group B, row M1O-B5.

Exact hypotheses: a_0 - a_N <= m/2, 0 <= m/2 <= m.
Exact conclusion: a_0 - a_N <= m.
Single step: transitivity of <=.

The obligation is the chain

    a_0 - a_N <= m/2 <= m,

so `a_0 - a_N <= m`.  The middle quantity `m/2` is the same real on both sides of
its two bounds; writing `b = m/2`, the claim is `a_0 - a_N <= b` and `b <= m`
give `a_0 - a_N <= m`, which is the order rule for `<=` stated once.  The lower
bound `0 <= m/2` is part of the ledger's antecedent `0 <= m/2 <= m`; it is kept
among the givens exactly as stated.  It is not needed for the chain itself, and
nothing is derived from it.

The ledger writes the antecedent `0 <= m/2 <= m` as one chained comparison.  A
chained comparison is the conjunction of its two links, so the program states
the two links `0 <= m/2` and `m/2 <= m` as givens.  This is the same antecedent
written out, not a stronger or weaker one.

Joins made by reading (no program checks them): none of mathematics.  The
inequality is exact order arithmetic on the three real unknowns.  There is no
`sorry`, no hand join, no cited source, no A06 integral, no A15 trigonometry, no
wave-integral composition, and no float.  The desired conclusion is not among
the givens: the givens are `a_0 - a_N <= m/2`, `0 <= m/2` and `m/2 <= m`, and
`a_0 - a_N <= m` is derived from the first and the last.
"""

from chemlean import *

# a_0 and a_N are the two values of the family the row names; m is the margin.  All
# three are arbitrary reals, as in the micro-obligation.  The middle quantity m/2 is
# written out wherever it occurs; it is not a new unknown.
a_0 = unknown("a_0")
a_N = unknown("a_N")
m = unknown("m")

# A case meeting the hypotheses: a_0 - a_N = 1, m = 2, so m/2 = 1 and 0 <= 1 <= 2.
A_CASE_MEETING_THE_HYPOTHESES = [a_0 == 2, a_N == 1, m == 2]


@theorem
def transitivity_of_the_two_bounds():
    """Under a_0 - a_N <= m/2 and m/2 <= m, conclude a_0 - a_N <= m.

    This is the single order step of the row, with the lower bound 0 <= m/2 kept
    as a given.  The two links share the middle real m/2, so the outer terms are
    ordered.  It holds for every real a_0, a_N and m, with no sign or bound
    beyond the stated ones.
    """
    with given(
        a_0 - a_N <= m / 2,
        m / 2 >= 0,
        m / 2 <= m,
        example=A_CASE_MEETING_THE_HYPOTHESES,
    ):
        return show(a_0 - a_N <= m)


@theorem
def g3859():
    """g3859 exactly as the ledger states it.

    Hypotheses: a_0 - a_N <= m/2 and 0 <= m/2 <= m.  Conclusion: a_0 - a_N <= m.
    The middle quantity m/2 is bounded above by m and below by a_0 - a_N, so by
    transitivity a_0 - a_N <= m.
    """
    with given(
        a_0 - a_N <= m / 2,
        m / 2 >= 0,
        m / 2 <= m,
        example=A_CASE_MEETING_THE_HYPOTHESES,
    ):
        return show(a_0 - a_N <= m)


@main
def show_it():
    print("g3859 checked")
