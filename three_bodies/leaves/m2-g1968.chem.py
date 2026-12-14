"""Leaf m2-g1968: a2 + c2 = 0 and a2 - c2 = 0 force a2 = 0 and c2 = 0.

Canonical micro-obligation g1968, consumer H773-13 of
`h773-fifth-pole-determinant-independence`.
Ledger: undefined in this worktree; the claim is transcribed from the task exactly.

Exact hypotheses (both of them, and nothing else):

    a2 + c2 == 0;
    a2 - c2 == 0.

Exact conclusion:

    a2 == 0 and c2 == 0.

Single step (as in the ledger row H773-13): add the two equations to get
2*a2 = 0, subtract them to get 2*c2 = 0, and use 2 != 0.

WHAT THIS FILE PROVES
  * `the_two_equations_add_to_twice_a2`: under both hypotheses, 2*a2 == 0.
  * `the_two_equations_subtract_to_twice_c2`: under both hypotheses, 2*c2 == 0.
  * `g1968_a2_plus_c2_zero_and_a2_minus_c2_zero_give_both_zero`: the exact
    obligation, under the same two hypotheses and nothing else.
  * an `assert` that 2 != 0, the third part of the single step.

Joins made by reading (no program checks them): none.  Every step is exact
linear algebra over the two symbolic unknowns.  The prover takes the
hypotheses as given and solves the 2-by-2 linear system directly; there is no
division by an unknown and no case split to close.  No `sorry`, no hand join,
no cited source, no A06, no A15, no composition with another leaf, no float,
and no desired conclusion hidden in the givens.  The antecedents are exactly
those of the micro-implication: the two equations, with no `example` and no
extra fact.
"""

from chemlean import *

a2 = unknown("a2")
c2 = unknown("c2")

# The third part of the single step: the factor 2 being cancelled is not zero.
assert 2 != 0


@theorem
def the_two_equations_add_to_twice_a2():
    """Adding a2 + c2 = 0 and a2 - c2 = 0 gives 2*a2 = 0.

    The +c2 and -c2 cancel, leaving a2 + a2 = 2*a2 on the left and 0 + 0 = 0 on
    the right.  Exact linear algebra on the two givens.
    """
    with given(a2 + c2 == 0, a2 - c2 == 0):
        return show(2 * a2 == 0)


@theorem
def the_two_equations_subtract_to_twice_c2():
    """Subtracting a2 - c2 = 0 from a2 + c2 = 0 gives 2*c2 = 0.

    The a2 terms cancel, leaving c2 - (-c2) = 2*c2 on the left and 0 - 0 = 0 on
    the right.  Exact linear algebra on the two givens.
    """
    with given(a2 + c2 == 0, a2 - c2 == 0):
        return show(2 * c2 == 0)


@theorem
def g1968_a2_plus_c2_zero_and_a2_minus_c2_zero_give_both_zero():
    """Under the exact antecedents: a2 = 0 and c2 = 0.

    Adding the two hypotheses gives 2*a2 = 0, and subtracting them gives
    2*c2 = 0.  Since 2 != 0, each factor is zero.  The prover checks both
    conjuncts from the two givens alone; it is not given the conclusion.
    """
    with given(a2 + c2 == 0, a2 - c2 == 0):
        return show(a2 == 0 and c2 == 0)
