"""Leaf m2-g0729: the transversal exit section is the interval [Rb, Ra].

Canonical micro-obligation g0729, consumer S2X-05 (child `s2-transversal-exit-section`,
under parent S2).  Ledger entry: the text in shard-1.json at gid g0729.

The obligation is the real implication

    S1 > 0,  Rb <= S1,  S1 <= S,  S <= 2 S1,  Ra >= 2 S1   =>   Rb <= S  and  S <= Ra.

The single step is the chain Rb <= S1 <= S <= 2 S1 <= Ra: its first two links give
Rb <= S, and its last two links give S <= Ra.

Joins made by reading (no program checks them): none.  Every step below is exact order
arithmetic on real unknowns.  No source is used, no float is used, and nothing is composed
with another leaf or with A06 or A15.
"""

from chemlean import *

# Exactly the antecedents of the micro-implication: four real unknowns, with the sign of S1
# and the four order relations supplied as the theorem's `given`s below.  No other fact about
# them is assumed, and no bound is built into a declaration.
S1 = unknown("S1")
Rb = unknown("Rb")
Ra = unknown("Ra")
S = unknown("S")


@theorem
def g0729_transversal_exit_section_is_the_interval():
    """S1 > 0, Rb <= S1, S1 <= S, S <= 2 S1 and Ra >= 2 S1 give Rb <= S and S <= Ra.

    The five antecedents are exactly those of the micro-implication.  The single step is the
    chain Rb <= S1 <= S <= 2 S1 <= Ra.  Its left part Rb <= S1 <= S gives Rb <= S; its right
    part S <= 2 S1 <= Ra gives S <= Ra.  The claim is shown directly from the givens; neither
    conclusion is assumed.  There is no case split to make and none is dropped: the implication
    holds for every four reals S1, Rb, Ra, S satisfying the five hypotheses.
    """
    with given(S1 > 0, Rb <= S1, S1 <= S, S <= 2 * S1, Ra >= 2 * S1):
        return show(Rb <= S) and show(Ra >= S)
