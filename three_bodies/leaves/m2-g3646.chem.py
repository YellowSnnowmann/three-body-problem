"""Micro-obligation g3646: the averaged rate `a` cancels in a difference of two sums.

Consumers: child `H4`, row H4-51, and child `h43-herman-normal-form`, row H43NF-14.
Ledger entry: undefined.

The micro-implication is over the three reals a, b1, b2 and nothing else:

    hypotheses:  a, b1, b2 reals
    conclusion:  (a + b1) - (a + b2) = b1 - b2
    step:        expand

The left side expands to a + b1 - a - b2; the two `a` terms cancel, leaving b1 - b2.  This is
a universal identity in the three reals, and they are exactly the antecedents of the
micro-implication.  Nothing else is assumed: no positivity, no ordering, no distinctness.

Joins made by reading (no program checks them): none.  The program checks the identity for
every triple of reals by exact rational algebra.  No source is used, no float is used, there
is no definite integral (A06), no trigonometry (A15), and no composition with another leaf.
No `sorry`.
"""

from chemlean import *


@theorem
def the_averaged_rate_cancels():
    """For all reals a, b1, b2: (a + b1) - (a + b2) = b1 - b2.

    The three unknown declarations leave a, b1, b2 arbitrary reals.  Expanding the left
    side cancels the +a with the -a and leaves b1 - b2, so the identity holds for every
    triple, with no case split and no case dropped.
    """
    a = unknown("a")
    b1 = unknown("b1")
    b2 = unknown("b2")
    return show((a + b1) - (a + b2) == b1 - b2)


@theorem
def the_difference_rebuilds_the_cancelled_sums():
    """The same identity read the other way: b1 - b2 = (a + b1) - (a + b2).

    A cross-check on the encoding, not a different or weaker claim.  Both sides are the
    same difference once the common `a` is put back on each term.
    """
    a = unknown("a")
    b1 = unknown("b1")
    b2 = unknown("b2")
    return show(b1 - b2 == (a + b1) - (a + b2))
