"""Micro-obligation g1251 for consumer M1O-B2 under child `m1o-outside-band-lyapunov`.

Ledger: OMITTED-LEDGER: exact text in shard-1.json at gid g1251.

Exact hypotheses: a_0 - a_N <= m.
Exact conclusion: a_N >= a_0 - m.
Single step: add a_N - m to both sides.

The obligation is the scalar rearrangement

    a_0 - a_N <= m   implies   a_N >= a_0 - m

for every triple of reals a_0, a_N and m.  Adding the same real a_N - m to both
sides of the hypothesis gives a_0 - a_N + (a_N - m) <= m + (a_N - m), that is
a_0 - m <= a_N, which is the conclusion read the other way round.

Joins made by reading (no program checks them): none.  Every step is exact
rational arithmetic on the three real unknowns and the order rule that adding a
number to both sides of an inequality keeps it.  No source is read, no float is
used, and nothing is composed with another leaf.

The antecedents are exactly those of the micro-implication: the one inequality
a_0 - a_N <= m, with no sign, bound or non-degeneracy fact added.  The desired
conclusion a_N >= a_0 - m is not among the givens.  No case is dropped: the
implication is unconditional over the reals and has no disjunction to split.
"""

from chemlean import *

a_0 = unknown("a_0")
a_N = unknown("a_N")
m = unknown("m")


@theorem
def g1251():
    """a_0 - a_N <= m gives a_N >= a_0 - m, for real a_0, a_N, m.

    Add a_N - m to both sides of the hypothesis.  The left side becomes
    a_0 - m and the right side becomes a_N, so the hypothesis turns into
    a_0 - m <= a_N, the conclusion.
    """
    with given(a_0 - a_N <= m):
        return show(a_N >= a_0 - m)
