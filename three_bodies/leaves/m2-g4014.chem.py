"""Leaf m2-g4014: a1 + c1 = 0 and a1 - c1 = 0 force a1 = 0 and c1 = 0.

Canonical micro-obligation g4014, consumer H773-12 of
`h773-fifth-pole-determinant-independence`.
Ledger: undefined in this worktree; the claim is transcribed from the task exactly.

Exact hypotheses (both of them, and nothing else):

    a1 + c1 == 0;
    a1 - c1 == 0.

Exact conclusion:

    a1 == 0 and c1 == 0.

Single step (as in the ledger row H773-12): add the two equations to get
2*a1 = 0, subtract them to get 2*c1 = 0, and use 2 != 0.

WHAT THIS FILE PROVES
  * `the_two_equations_add_to_twice_a1`: under both hypotheses, 2*a1 == 0.
  * `the_two_equations_subtract_to_twice_c1`: under both hypotheses, 2*c1 == 0.
  * `g4014_a1_plus_c1_zero_and_a1_minus_c1_zero_give_both_zero`: the exact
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

a1 = unknown("a1")
c1 = unknown("c1")

# The third part of the single step: the factor 2 being cancelled is not zero.
assert 2 != 0


@theorem
def the_two_equations_add_to_twice_a1():
    """Adding a1 + c1 = 0 and a1 - c1 = 0 gives 2*a1 = 0.

    The +c1 and -c1 cancel, leaving a1 + a1 = 2*a1 on the left and 0 + 0 = 0 on
    the right.  Exact linear algebra on the two givens.
    """
    with given(a1 + c1 == 0, a1 - c1 == 0):
        return show(2 * a1 == 0)


@theorem
def the_two_equations_subtract_to_twice_c1():
    """Subtracting a1 - c1 = 0 from a1 + c1 = 0 gives 2*c1 = 0.

    The a1 terms cancel, leaving c1 - (-c1) = 2*c1 on the left and 0 - 0 = 0 on
    the right.  Exact linear algebra on the two givens.
    """
    with given(a1 + c1 == 0, a1 - c1 == 0):
        return show(2 * c1 == 0)


@theorem
def g4014_a1_plus_c1_zero_and_a1_minus_c1_zero_give_both_zero():
    """Under the exact antecedents: a1 = 0 and c1 = 0.

    Adding the two hypotheses gives 2*a1 = 0, and subtracting them gives
    2*c1 = 0.  Since 2 != 0, each factor is zero.  Each conjunct is shown from
    the two givens alone; the conclusion is not given.
    """
    with given(a1 + c1 == 0, a1 - c1 == 0):
        return show(a1 == 0) and show(c1 == 0)
