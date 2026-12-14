"""Leaf m2-g0353: the imaginary parts of the fifth-order pole equations give a2 + c2 = 0.

Canonical micro-obligation g0353, consumer H773-09 of
`h773-fifth-pole-determinant-independence`.
Ledger: undefined in this worktree; the claim is transcribed from the shard task exactly.

Exact hypotheses:
  x**2 > 0;
  x*a2 + y*a1 + x*c2 - y*c1 = 0;
  x*a2 - y*a1 + x*c2 + y*c1 = 0.
Exact conclusion: a2 + c2 = 0.
Single step: H773-05 gives the sum 2*x*(a2 + c2) = 0; divide by 2*x != 0.

Joins made by reading (no program checks them): none.  Every step is exact rational
algebra over the real unknowns below.  There is no flow, no hand join, no cited source,
no integral (A06), no trigonometry (A15) and no wave composition.  No float is used:
the unknowns are symbolic and every coefficient is an exact integer.  The antecedents
are exactly those of the micro-implication; no `given` carries a fact that is not one
of the three hypotheses, and the conclusion a2 + c2 = 0 is not among the givens.
"""

from chemlean import *

x = unknown("x")
y = unknown("y")
a1 = unknown("a1")
a2 = unknown("a2")
c1 = unknown("c1")
c2 = unknown("c2")


@theorem
def x_squared_positive_gives_x_squared_nonzero():
    """x**2 > 0  =>  x**2 != 0.

    A square above zero is not zero; this is the fact the division step uses.
    """
    with given(x**2 > 0):
        return show(x**2 != 0)


@theorem
def the_two_equations_add_to_twice_x_times_the_sum():
    """The two hypotheses add to 2*x*(a2 + c2) = 0.

    The single step's first half: adding the equations cancels y*a1 and y*c1, leaving
    x*a2 + x*c2 on one side and 0 on the other, that is 2*x*(a2 + c2) = 0.
    """
    with given(
        x * a2 + y * a1 + x * c2 - y * c1 == 0,
        x * a2 - y * a1 + x * c2 + y * c1 == 0,
    ):
        return show(2 * x * (a2 + c2) == 0)


@theorem
def g0353():
    """Under the exact antecedents: a2 + c2 = 0.

    From the two equations the sum is 2*x*(a2 + c2) = 0, and x**2 > 0 makes 2*x
    nonzero, so the factor a2 + c2 is zero.  This is the exact conclusion of g0353.
    """
    with given(
        x**2 > 0,
        x * a2 + y * a1 + x * c2 - y * c1 == 0,
        x * a2 - y * a1 + x * c2 + y * c1 == 0,
    ):
        return show(
            a2 + c2 == 0,
            using=[
                x_squared_positive_gives_x_squared_nonzero,
                the_two_equations_add_to_twice_x_times_the_sum,
            ],
        )
