"""Micro-obligation g3676: the imaginary parts of the fifth-order pole equations give a1 - c1 = 0.

Canonical micro-obligation g3676, consumer H773-11 of
`h773-fifth-pole-determinant-independence`.
Ledger: undefined in this worktree; the claim is transcribed from the shard task exactly.

Exact hypotheses:
  y**2 > 0;
  x*a2 + y*a1 + x*c2 - y*c1 = 0;   (L2)
  x*a2 - y*a1 + x*c2 + y*c1 = 0.   (L4)
Exact conclusion: a1 - c1 = 0.
Single step: H773-07 gives L2 - L4 = 2*y*(a1 - c1) = 0; divide by 2*y, which is
nonzero since y**2 > 0.

Joins made by reading (no program checks them): none.  Every step is exact rational
algebra over the real unknowns below.  There is no flow, no hand join, no cited source,
no integral (A06), no trigonometry (A15) and no wave composition.  No float is used:
the unknowns are symbolic and every coefficient is an exact integer.  The antecedents
are exactly those of the micro-implication; no `given` carries a fact that is not one
of the three hypotheses, and the conclusion a1 - c1 = 0 is not among the givens.
"""

from chemlean import *

x = unknown("x")
y = unknown("y")
a1 = unknown("a1")
a2 = unknown("a2")
c1 = unknown("c1")
c2 = unknown("c2")


@theorem
def h773_07_the_two_imaginary_parts_subtract_to_twice_y_times_the_difference():
    """(L2) - (L4) = 2*y*(a1 - c1), the H773-07 identity, for every real value.

    L2 = x*a2 + y*a1 + x*c2 - y*c1 and L4 = x*a2 - y*a1 + x*c2 + y*c1.  Subtracting cancels
    x*a2 with x*a2 and x*c2 with x*c2, and y*a1 - (-y*a1) = 2*y*a1, -y*c1 - y*c1 = -2*y*c1,
    leaving 2*y*a1 - 2*y*c1.
    """
    l2 = x * a2 + y * a1 + x * c2 - y * c1
    l4 = x * a2 - y * a1 + x * c2 + y * c1
    return show(l2 - l4 == 2 * y * (a1 - c1))


@theorem
def y_squared_positive_gives_y_squared_nonzero():
    """y**2 > 0  =>  y**2 != 0.

    A square above zero is not zero; this is the fact behind y != 0.
    """
    with given(y**2 > 0):
        return show(y**2 != 0)


@theorem
def the_two_equations_subtract_to_twice_y_times_the_difference():
    """L2 - L4 = 2*y*(a1 - c1) = 0 under the two hypotheses.

    Subtracting the equations cancels the x*a2 and x*c2 terms, leaving
    2*y*a1 - 2*y*c1 on one side and 0 on the other, that is 2*y*(a1 - c1) = 0.
    """
    with given(
        x * a2 + y * a1 + x * c2 - y * c1 == 0,
        x * a2 - y * a1 + x * c2 + y * c1 == 0,
    ):
        return show(2 * y * (a1 - c1) == 0)


@theorem
def g3676():
    """Under the exact antecedents: a1 - c1 = 0.

    From the two equations the difference is 2*y*(a1 - c1) = 0, and y**2 > 0 makes 2*y
    nonzero, so the factor a1 - c1 is zero.  This is the exact conclusion of g3676.
    """
    with given(
        y**2 > 0,
        x * a2 + y * a1 + x * c2 - y * c1 == 0,
        x * a2 - y * a1 + x * c2 + y * c1 == 0,
    ):
        return show(
            a1 - c1 == 0,
            using=[
                y_squared_positive_gives_y_squared_nonzero,
                the_two_equations_subtract_to_twice_y_times_the_difference,
            ],
        )
