"""Leaf m2-g2362: a time past twice the positive action scale h_* is positive.

Micro-obligation g2362, for consumer H74-A01 (child H74, "Deduce the all-time
alternatives under NOHIT", under parent H7).  Ledger entry: undefined.

Exact hypotheses, exactly those of the micro-implication:

  t > 2 h_*,   h_* > 0.

Exact conclusion:

  t > 0.

Single step, the one in the row H74-A01 of m1-extract-h74.md:

  2 h_* > 0, so t > 2 h_* > 0.

There are no cases to split: the claim is one implication, and the two inequalities
hold for every assignment of the two reals that satisfies the givens.  The program
checks the intermediate step 2 h_* > 0 and then the conclusion t > 0, both under
exactly the two givens above.

Joins made by reading (no program here checks them): none.  The symbols t and h_*
are read as two reals; the meaning of h_* elsewhere (the exponential scale
exp(-a/p^3) of note 186) is not used, and nothing rests on it.  No source is used,
no float is used, no A06 integral or A15 trigonometry is used, and this file does
not lean on another leaf or on a composition.  No `sorry`.
"""

from chemlean import *

t = unknown("t")
h_star = unknown("h_star")


@theorem
def g2362():
    """Micro-obligation g2362: t > 2 h_* and h_* > 0 give t > 0.

    The single step of row H74-A01: from h_* > 0 the double 2 h_* is positive, and
    then t > 2 h_* > 0.  Both the intermediate inequality and the conclusion are
    checked under exactly the two givens.
    """
    with given(t > 2 * h_star, h_star > 0):
        show(2 * h_star > 0)
        return show(t > 0)
