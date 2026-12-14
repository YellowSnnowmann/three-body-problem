"""Leaf m2-g3907: the squared scaled product is positive when both squares are.

Canonical micro-obligation g3907, for consumer H773-14 of the child
`h773-fifth-pole-determinant-independence`, parent H7, in the extraction ledger
`m1-extract-h773-fifth-pole-determinant-independence.md` (row H773-14, route
"rule . positive product").  The mechanical micro-ledger of this worktree places
this obligation at `undefined`; the claim below is transcribed from the task and
from the extraction ledger row, which agree.

Exact hypotheses, exactly those of the micro-implication:
  - x^2 > 0;
  - y^2 > 0.

Exact conclusion:
  (4*x*y)^2 > 0.

Single step, the one in the row:
  (4*x*y)^2 = 16*x^2*y^2; 16 > 0, x^2 > 0, y^2 > 0.

The step has two halves, and both are checked here.  The identity
(4*x*y)^2 = 16*x^2*y^2 is polynomial in x and y and holds for every pair of
reals, so it uses no hypothesis.  The product 16*x^2*y^2 of the three positive
factors 16, x^2 and y^2 is positive, and the identity carries that positivity to
(4*x*y)^2.

JOINS MADE BY READING: none.  "16 > 0", "a product of positive reals is
positive" and "(4*x*y)^2 = 16*x^2*y^2" are the arithmetic of the single step, not
extra facts; each is restated and checked in the program below.  No source is
used, no float is used, no A06/A15 step is used, and nothing is imported from
another leaf or from the consumer's program.  The statement is the real shadow of
the child's determinant `det = 4*i*x*y != 0`: this file proves only the real
positivity of its square, and makes no claim about `det`, about `i`, or about the
fifth-order pole.

Every case is covered by one symbolic proof over arbitrary real unknowns.  There
is no case split: the identity is unconditional, and the product is positive
whenever x^2 and y^2 are, with no vanishing or sign case excluded.
"""

from chemlean import *

# Real unknowns.  Their only constraints are the two exact antecedents of the
# micro-implication, supplied below as `given(x**2 > 0, y**2 > 0)`; neither sign
# of x or y is assumed, and neither is assumed nonzero.  `u` is a temporary
# unknown used only to state the equality-to-positivity rewrite of the step.
x = unknown("x")
y = unknown("y")
u = unknown("u")


@theorem
def the_square_of_the_scaled_product_is_sixteen_times_the_squares():
    """(4*x*y)^2 = 16*x^2*y^2, the identity of the single step.

    The identity is polynomial in x and y, so it holds for every pair of reals.
    No hypothesis on x or y is used.
    """
    return show((4 * x * y) ** 2 == 16 * x**2 * y**2)


@theorem
def sixteen_is_positive():
    """16 > 0, the constant factor of the step."""
    return show(16 > 0)


@theorem
def a_product_of_positive_squares_is_positive():
    """16 > 0, x^2 > 0 and y^2 > 0 give 16*x^2*y^2 > 0.

    A product of finitely many positive reals is positive.
    """
    with given(x**2 > 0, y**2 > 0):
        return show(16 * x**2 * y**2 > 0)


@theorem
def a_number_equal_to_a_positive_number_is_positive():
    """If (4*x*y)^2 = u and u > 0 then (4*x*y)^2 > 0.

    This is the rewrite half of the step: the identity carries the positivity of
    16*x^2*y^2 across to the squared scaled product.
    """
    with given(u == (4 * x * y) ** 2, u > 0):
        return show((4 * x * y) ** 2 > 0)


@theorem
def g3907():
    """x^2 > 0, y^2 > 0  ==>  (4*x*y)^2 > 0.

    The exact micro-obligation: by the identity (4*x*y)^2 = 16*x^2*y^2 and the
    positivity of 16, x^2 and y^2, the squared scaled product is positive.
    """
    with given(x**2 > 0, y**2 > 0):
        return show((4 * x * y) ** 2 > 0)
