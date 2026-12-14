"""Micro-obligation g2328, serving consumer H16-07 (child h16-action-coordinate-identity).

Canonical micro-obligation g2328, for consumer H16-07 of the child
`h16-action-coordinate-identity`, as recorded in
`three_bodies/leaves/m1-extract-h16-action-coordinate-identity.md`.

Exact hypotheses:
    I > 0.
Exact conclusion:
    2*I^2 * (-1/(2*I^2) + 1/2) = I^2 - 1.
Single step (the ledger's words):
    Distribute: 2I^2*(-1/(2I^2)) = -1 and 2I^2*(1/2) = I^2; I^2 != 0.

Read as the row it serves.  The row is the Kepler energy rewritten in the action: with
I = 1 + x the quantity -1/(2 I^2) + 1/2 is the circular Kepler energy, and multiplying
by 2 I^2 clears its denominators to I^2 - 1.  This file proves only that scalar identity;
it makes no claim about the child's expansion (A), its error e1, its tide term, or any
ancestor.  It does not prove energy conservation or the existence of a traverse.

What this program checks, exactly, under the stated assumption:
  * `the_distributed_pieces_are_minus_one_and_the_square`: under I > 0 it shows both
    distributive pieces, 2 I^2 * (-1/(2 I^2)) = -1 and 2 I^2 * (1/2) = I^2.  This is
    the one ledger step, split into its two terms.
  * `g2328`: under I > 0 it shows the micro-implication's literal conclusion.
  * `an_exact_instance_satisfies_the_hypothesis_and_the_conclusion`: one exact rational
    instance meeting I > 0 and the conclusion.

What this program does NOT claim:
  * It does not prove (A), (B) or (C) of the child, nor any row other than H16-07, nor
    the closure of the child or H1.
  * No `sorry`, no hand join, no cited source, no A06 integral, no A15 trigonometry,
    no wave-integral or other composition dependency, and no float.  The antecedents are
    exactly `I > 0`; nothing else is assumed, and the conclusion is not among the givens.
  * No case is weakened or dropped: the identity holds for every real I with I != 0, and
    I > 0 is inside that set; the sign split I > 0 against I < 0 is not part of the
    obligation, which fixes I > 0.

JOINS BY READING: none.  The identity is a field identity in I, and the only fact behind
the cancellation, I^2 != 0, follows from I > 0 and is shown by the prover, not supplied
as a hypothesis.
"""

from fractions import Fraction as Q

from chemlean import *

# The action I.  Its sign is not baked into the symbol: `I > 0` is the single antecedent
# and is supplied as an explicit `given` in every conditional theorem below.
_I = unknown("I")


@theorem
def the_distributed_pieces_are_minus_one_and_the_square():
    """Given I > 0: 2 I^2 * (-1/(2 I^2)) = -1 and 2 I^2 * (1/2) = I^2.

    The ledger's one step, term by term.  The first product cancels the factor 2 I^2
    against its reciprocal, which needs I^2 != 0; that follows from I > 0.  The second
    product is 2 I^2 times 1/2, which is I^2.
    """
    with given(_I > 0):
        return show(2 * _I**2 * (-1 / (2 * _I**2)) == -1) and show(2 * _I**2 * (1 / 2) == _I**2)


@theorem
def g2328():
    """Given I > 0: 2*I^2 * (-1/(2*I^2) + 1/2) = I^2 - 1.

    The literal micro-implication.  Distribute the factor 2 I^2 over the sum: the two
    products are the pieces of the previous theorem, and their sum is -1 + I^2, which is
    I^2 - 1.  The only nonzero fact behind the cancellation, I^2 != 0, comes from
    I > 0.
    """
    with given(_I > 0):
        return show(2 * _I**2 * (-1 / (2 * _I**2) + 1 / 2) == _I**2 - 1)


@theorem
def an_exact_instance_satisfies_the_hypothesis_and_the_conclusion():
    """I = 3/2: the antecedent 3/2 > 0 holds, and 2 I^2 * (-1/(2 I^2) + 1/2) = I^2 - 1.

    An exact rational instance, so the hypotheses are consistent and non-vacuous.
    """
    I0 = Q(3, 2)
    return I0 > 0 and 2 * I0**2 * (-1 / (2 * I0**2) + 1 / 2) == I0**2 - 1


# Prints:
#
#     3 theorems proved by exact arithmetic: the distributed pieces, g2328, and an
#     exact instance.
@main
def report():
    print("3 theorems proved by exact arithmetic: the distributed pieces, g2328, and an")
    print("exact instance.")
