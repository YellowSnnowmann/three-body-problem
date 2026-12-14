"""Micro-obligation g3675: the real parts of the fifth-order pole equations give a1 + c1 = 0.

Canonical micro-obligation g3675, consumer H773-08 of
`h773-fifth-pole-determinant-independence`.
Ledger: undefined in this worktree; the claim is transcribed from the shard task exactly.

Exact hypotheses:
  x**2 > 0;
  x*a1 - y*a2 + x*c1 + y*c2 = 0;
  x*a1 + y*a2 + x*c1 - y*c2 = 0.
Exact conclusion: a1 + c1 = 0.
Single step: H773-04 gives the sum of the two equations = 2*x*(a1 + c1) = 0; divide by
2*x, which is nonzero since x**2 > 0.

Joins made by reading (no program checks them): none.  Every step is exact rational
algebra over the real unknowns below.  There is no flow, no hand join, no cited source,
no integral (A06), no trigonometry (A15) and no wave composition.  No float is used:
the unknowns are symbolic and every coefficient is an exact integer.  The antecedents
are exactly those of the micro-implication; no `given` carries a fact that is not one
of the three hypotheses, and the conclusion a1 + c1 = 0 is not among the givens.
"""

from chemlean import *

x = unknown("x")
y = unknown("y")
a1 = unknown("a1")
a2 = unknown("a2")
c1 = unknown("c1")
c2 = unknown("c2")


@theorem
def h773_04_the_two_real_parts_add_to_twice_x_times_the_sum():
    """(L1) + (L3) = 2*x*(a1 + c1), the H773-04 identity, for every real value.

    L1 = x*a1 - y*a2 + x*c1 + y*c2 and L3 = x*a1 + y*a2 + x*c1 - y*c2.  Adding them
    cancels -y*a2 with +y*a2 and +y*c2 with -y*c2, leaving 2*x*a1 + 2*x*c1.
    """
    l1 = x * a1 - y * a2 + x * c1 + y * c2
    l3 = x * a1 + y * a2 + x * c1 - y * c2
    return show(l1 + l3 == 2 * x * (a1 + c1))


@theorem
def x_squared_positive_gives_x_squared_nonzero():
    """x**2 > 0  =>  x**2 != 0.

    A square above zero is not zero; this is the fact behind x != 0.
    """
    with given(x**2 > 0):
        return show(x**2 != 0)


@theorem
def the_two_equations_add_to_twice_x_times_the_sum():
    """The two hypotheses add to 2*x*(a1 + c1) = 0.

    Adding the equations cancels the y terms, leaving 2*x*a1 + 2*x*c1 on one side and
    0 on the other, that is 2*x*(a1 + c1) = 0.
    """
    with given(
        x * a1 - y * a2 + x * c1 + y * c2 == 0,
        x * a1 + y * a2 + x * c1 - y * c2 == 0,
    ):
        return show(2 * x * (a1 + c1) == 0)


@theorem
def g3675():
    """Under the exact antecedents: a1 + c1 = 0.

    From the two equations the sum is 2*x*(a1 + c1) = 0, and x**2 > 0 makes 2*x
    nonzero, so the factor a1 + c1 is zero.  This is the exact conclusion of g3675.
    """
    with given(
        x**2 > 0,
        x * a1 - y * a2 + x * c1 + y * c2 == 0,
        x * a1 + y * a2 + x * c1 - y * c2 == 0,
    ):
        return show(
            a1 + c1 == 0,
            using=[
                x_squared_positive_gives_x_squared_nonzero,
                the_two_equations_add_to_twice_x_times_the_sum,
            ],
        )
