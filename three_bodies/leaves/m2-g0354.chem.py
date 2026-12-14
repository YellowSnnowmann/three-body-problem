"""Leaf m2-g0354: the real parts of the fifth-order pole equations give a2 - c2 = 0.

Canonical micro-obligation g0354, consumer H773-10 of
`h773-fifth-pole-determinant-independence`.
Ledger: undefined in this worktree; the claim is transcribed from the shard task exactly.

Exact hypotheses:
  y**2 > 0;
  x*a1 - y*a2 + x*c1 + y*c2 = 0;
  x*a1 + y*a2 + x*c1 - y*c2 = 0.
Exact conclusion: a2 - c2 = 0.
Single step: H773-06 gives the third form minus the first = 2*y*(a2 - c2) = 0; divide by
2*y, nonzero since y**2 > 0.

Joins made by reading (no program checks them): none.  Every step is exact rational
algebra over the real unknowns below.  There is no flow, no hand join, no cited source,
no integral (A06), no trigonometry (A15) and no wave composition.  No float is used:
the unknowns are symbolic and every coefficient is an exact integer.  The antecedents
are exactly those of the micro-implication; no `given` carries a fact that is not one
of the three hypotheses, and the conclusion a2 - c2 = 0 is not among the givens.
"""

from chemlean import *

x = unknown("x")
y = unknown("y")
a1 = unknown("a1")
a2 = unknown("a2")
c1 = unknown("c1")
c2 = unknown("c2")


@theorem
def y_squared_positive_is_nonzero():
    """y**2 > 0  =>  y**2 != 0.

    The divisor in the single step is 2*y.  A square that is above zero is not zero, so
    the factor 2*y is not zero either; this is the fact the division uses.
    """
    with given(y**2 > 0):
        return show(y**2 != 0)


@theorem
def the_two_equations_subtract_to_twice_y_times_the_difference():
    """The second hypothesis minus the first gives 2*y*(a2 - c2) = 0.

    The single step's first half: subtracting the first equation from the third form
    cancels x*a1 and x*c1, leaving y*a2 - y*c2 on one side twice over, that is
    2*y*(a2 - c2) = 0.
    """
    with given(
        x * a1 - y * a2 + x * c1 + y * c2 == 0,
        x * a1 + y * a2 + x * c1 - y * c2 == 0,
    ):
        return show(2 * y * (a2 - c2) == 0)


@theorem
def g0354():
    """Under the exact antecedents: a2 - c2 = 0.

    From the two equations the difference is 2*y*(a2 - c2) = 0, and y**2 > 0 makes 2*y
    nonzero, so the factor a2 - c2 is zero.  This is the exact conclusion of g0354.
    """
    with given(
        y**2 > 0,
        x * a1 - y * a2 + x * c1 + y * c2 == 0,
        x * a1 + y * a2 + x * c1 - y * c2 == 0,
    ):
        return show(
            a2 - c2 == 0,
            using=[
                y_squared_positive_is_nonzero,
                the_two_equations_subtract_to_twice_y_times_the_difference,
            ],
        )
