"""Leaf m2-g0235: the halving ledger adds up to one.

Micro-obligation g0235, serving consumer H61-13 under parent H61
(note 185 section 2, "One exponentially accurate coordinate"), child of H6
(note 185 section 1). Ledger entry: undefined.

The claim is the scalar identity of the note-52 domain ledger: one first loss
delta_1 = 1/2 and N further losses delta_j = 1/(2N) total

    1/2 + N * (1/(2*N)) = 1,

a fixed constant for every N > 0. The single step is N/(2N) = 1/2, then add.

Joins made by reading (no program checks them): none. Every step is exact
rational algebra on the one positive unknown below. No source is used, no
float is used, and no earlier theorem, A06 integral, A15 trigonometry or
wave composition enters.
"""

from fractions import Fraction

from chemlean import *

# The one antecedent as a domain: exactly N > 0.  Nothing else is assumed.
# `above=0` is chemlean's way of saying "a number above 0", which also makes
# the division by 2*N well defined.
N = unknown("N", above=0)


@theorem
def the_single_halving_loss_is_one_half():
    """N * (1/(2*N)) = 1/2: one of the N halving losses, at the stated size."""
    return show(Fraction(1, 2) == N * (1 / (2 * N)))


@theorem
def the_halving_ledger_adds_up_to_one():
    """1/2 + N * (1/(2*N)) = 1 for every N > 0.

    The first loss is 1/2, the remaining N losses are N copies of 1/(2N),
    whose product collapses to 1/2.  Their sum is 1/2 + 1/2 = 1.
    """
    return show(Fraction(1, 2) + N * (1 / (2 * N)) == 1)


# The same claim written as the literal implication, with the antecedent in a
# `given` rather than in the domain.  This is a cross-check on the encoding,
# not a different claim.
N_ = unknown("N_")


@theorem
def the_halving_ledger_adds_up_to_one_under_the_stated_hypothesis():
    """The same claim as an implication: N > 0 implies 1/2 + N*(1/(2*N)) = 1."""
    with given(N_ > 0):
        return show(Fraction(1, 2) + N_ * (1 / (2 * N_)) == 1)
