"""Leaf m2-g0714: a negated negative is positive.

Canonical micro-obligation g0714, consumers B-04 (child `B (Safe and bounded)`,
child of Q), CB-02 (child `m0-confinement-bound`, under parent M0) and M0-P2
(child M0).  Ledger entry: the text in shard-1.json at gid g0714.

The obligation is the real implication

    E < 0  and  e = -E   =>   e > 0.

The single step is that negating a negative is positive: E < 0 says -E is
positive, and e is the same real as -E.

Joins made by reading (no program checks them): none.  Every step below is
exact order arithmetic on two real unknowns.  No source is used, no float is
used, and nothing is composed with another leaf or with A06 or A15.
"""

from chemlean import *

# Exactly the antecedents of the micro-implication: two real unknowns E and e,
# with no bound and no sign assumed.
E = unknown("E")
e = unknown("e")


@theorem
def g0714_the_negated_negative_energy_is_positive():
    """E < 0 and e = -E give e > 0.

    The two antecedents are exactly those of the micro-implication.  E < 0
    makes -E positive (the single step: negating a negative is positive), and
    e = -E identifies e with -E, so e > 0.  The claim is shown directly from
    the two givens; it does not assume e > 0.  There is no case split to make
    and none is dropped: the implication holds for every pair of reals E, e
    satisfying the two hypotheses.
    """
    with given(E < 0, e == -E):
        return show(e > 0)
