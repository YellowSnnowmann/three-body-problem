"""Leaf m2-g2358: a scaled speed T above a positive floor mu is positive.

Micro-obligation g2358, for consumers H71-E14 (child H71, "Reach any fixed power of
the launch radius in one circuit", under parent H7) and H73-14 (child H73, "Exclude
their simultaneous vanishing by height descent", under parent H7).  Ledger entry:
undefined in this worktree; the exact hypotheses and conclusion are the ones the task
states and the ones recorded in rows H71-E14 of m1-extract-h71.md and H73-14 of
m1-extract-h73.md.

Exact hypotheses, exactly those of the micro-implication:

  mu > 0,   mu <= T.

Exact conclusion:

  T > 0.

Single step, the one in both rows (H71-E14 "order chain 0 < mu <= T", H73-14
"transitivity T >= mu > 0"):

  0 < mu <= T, so T > 0.

There are no cases to split: the claim is one implication in two free reals, and its
two hypotheses are a conjunction of strict and non-strict inequalities.  Either both
hold, or the implication is vacuous.  When they hold, mu > 0 and mu <= T place mu
strictly above zero and no higher than T, so T is strictly above zero by transitivity
of the order.  The program checks the conclusion T > 0 under exactly the two givens.

Joins made by reading (no program here checks them): none.  The symbols mu and T are
read as two reals; the meaning of T elsewhere (the scaled transverse speed) and of mu
(a positive lower bound) is not used, and nothing rests on it.  No source is used, no
float is used, no A06 integral or A15 trigonometry is used, and this file does not lean
on another leaf or on a composition.  No `sorry`.
"""

from chemlean import *


@theorem
def g2358():
    """mu > 0 and mu <= T give T > 0.

    The single step of rows H71-E14 and H73-14: the order chain 0 < mu <= T puts T
    strictly above zero.  The two givens are exactly the antecedents of the
    micro-implication; the conclusion T > 0 is not among them.
    """
    mu = unknown("mu")
    T = unknown("T")
    with given(mu > 0, mu <= T):
        return show(T > 0)


@main
def run():
    print("m2-g2358: mu > 0 and mu <= T give T > 0; checked.")
