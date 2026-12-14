"""Micro-obligation g1142: the telescoping difference (A - C) = (A - B) + (B - C).

Consumers: child `H4`, row H4-50, and child `h43-herman-normal-form`, row H43NF-13.
Ledger entry: undefined.

The micro-implication is over the three reals A, B, C and nothing else:

    hypotheses:  A, B, C reals
    conclusion:  A - C = (A - B) + (B - C)
    step:        expand

The right side expands to A - B + B - C; the -B and +B cancel, leaving A - C.  This is a
universal identity in the three reals, and they are exactly the antecedents of the
micro-implication.  Nothing else is assumed: no positivity, no distinctness, no ordering.

Joins made by reading (no program checks them): none.  The program checks the identity for
every triple of reals by exact rational algebra.  No source is used, no float is used, there
is no definite integral (A06), no trigonometry (A15), and no composition with another leaf.
No `sorry`.
"""

from chemlean import *


@theorem
def the_difference_telescopes():
    """For all reals A, B, C: A - C = (A - B) + (B - C).

    The two unknown declarations leave A, B, C as arbitrary reals.  Expanding the right
    side cancels the -B with the +B and leaves A - C, so the identity holds for every
    triple, with no case split and no case dropped.
    """
    A = unknown("A")
    B = unknown("B")
    C = unknown("C")
    return show(A - C == (A - B) + (B - C))


@theorem
def the_sum_rearranges_to_the_difference():
    """The same identity read the other way: (A - B) + (B - C) = A - C.

    A cross-check on the encoding, not a different or weaker claim.  Collecting the right
    side of the previous theorem, or the left side of this one, gives the same statement.
    """
    A = unknown("A")
    B = unknown("B")
    C = unknown("C")
    return show((A - B) + (B - C) == A - C)
