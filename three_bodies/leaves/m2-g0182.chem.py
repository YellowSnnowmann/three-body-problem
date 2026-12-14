"""Micro-obligation g0182, consumer CB-17 under child m0-confinement-bound (parent M0). See
m2-g0182.md.

The exact claim, from shard-1.json at gid g0182 (the ledger text is carried there, marked
OMITTED-LEDGER in the worktree):

    H: g < a;  S1 > 0.
    C: S1 + g < S1 + a.
    Step: add S1 to both sides of g < a; commutativity of +.

The antecedents are exactly the two above: one strict order and one strict positivity. The step is
the single implication `g < a  =>  S1 + g < S1 + a`, which holds for every real `g, a, S1`: adding
the same number to both sides preserves a strict order, and `S1 + g = g + S1`,
`S1 + a = a + S1`. The program proves it directly with the existing chemlean proof search
(`show`); no new or laxer rule is proposed.

`S1 > 0` is one of the exact antecedents even though the implication `g < a => S1 + g < S1 + a`
holds for every real `S1`. It is carried as given, not used to weaken the claim and not dropped
from the hypothesis list; the conclusion is proved for all points meeting both hypotheses.

JOINS MADE BY READING: none. The single step is addition of a common term to a strict order and
commutativity of `+`, both carried out by the existing proof search. There is no `sorry`, no hand
join, no cited source, no integral (A06), no trigonometry (A15), no wave-integral composition, and
no float run. The desired conclusion `S1 + g < S1 + a` does not appear among the givens.
"""

from chemlean import *

g = unknown("g")
a = unknown("a")
S1 = unknown("S1")


@theorem
def adding_the_same_term_preserves_the_strict_order():
    """From g < a: S1 + g < S1 + a, for every real S1.

    The difference of the two sides is (S1 + a) - (S1 + g) = a - g, which the first hypothesis
    makes positive; the two `S1` terms cancel by commutativity and associativity of `+`. No case
    is taken by hand and none is dropped.
    """
    with given(g < a, S1 > 0):
        return show(S1 + g < S1 + a)
