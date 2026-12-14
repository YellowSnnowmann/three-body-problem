"""Leaf m2-g2141: canonical micro-obligation g2141, consumer S2CT-14.

Consumer child `s2-compact-tail-omega-limit`, under parent **S2** (the infinite
compact tail and its omega-limit set), `LEAF_B.md`.  Ledger: OMITTED-LEDGER;
the exact text is the one supplied with the leaf and is row S2CT-14 of
`three_bodies/leaves/m1-extract-s2-compact-tail-omega-limit.md`.

Exact hypotheses:

    g <= d;   d < d1.

Exact conclusion:

    g < d1.

Single step:

    g <= d < d1, so g < d1.

This is the same arithmetic step that the child program
`s2-compact-tail-omega-limit.chem.py` checks in
`a_sup_step_is_a_gap_of_one_more_than_d_at_the_witness`; the theorem below is a
standalone restatement of that step.  No other fact is used: the conclusion is
obtained by composing the two hypotheses through the order relation on the
reals.  Nothing else is assumed, and the conclusion is not among the givens.

Joins made by reading: none.  There is no flow, no pair geometry, no cited
source, no integral (A06), no trigonometry (A15), no wave-integral composition
and no other leaf.  Every step is exact real order arithmetic.  No float is
used, no `sorry` is used, no case is dropped, and no step is weakened.
"""

from chemlean import *

# The three real quantities of the micro-implication: `g` is a gap (or any real
# quantity) compared against the thresholds `d` and `d1`.
g = unknown("g")
d = unknown("d")
d1 = unknown("d1")


@theorem
def g_le_d_and_d_lt_d1_gives_g_lt_d1():
    """If `g <= d` and `d < d1`, then `g < d1`.

    Chain the two hypotheses: `g <= d` and `d < d1` give `g < d1` by
    transitivity of the order on the reals.  There is a single case, the pair of
    given inequalities; no case split is needed.
    """
    with given(g <= d, d < d1):
        return show(g < d1)
