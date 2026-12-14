"""Micro-obligation g3797 for what_is_left_is_open (consumer WLO-01; see m2-g3797.md).

The claim is the algebraic step that lets one exact fraction be compared with another by clearing
denominators. For exact numbers a, b, c, d with b and d nonzero,

    a / b == c / d  if and only if  a * d == b * c.

An "if and only if" is shown as its two implications, one theorem each:

  * forward: from a / b == c / d, clear the denominators and get a * d == b * c;
  * backward: from a * d == b * c, divide by the nonzero product b * d and get a / b == c / d.

The single step is the one the obligation names: multiply the equality by the nonzero product
b * d. In the forward direction the program multiplies the given fraction equality by b * d, which
gives b * d (a * d - b * c) == 0, and then uses that b * d is nonzero to conclude a * d == b * c.
The backward direction divides a * d == b * c by b * d directly.

The four names are chemlean unknowns, which are exact real numbers. The obligation asks about exact
rational numbers; every rational is real, so showing the claim for all reals covers the rational
case, adds no antecedent, and weakens nothing.

Joins made by reading: none. The whole claim is field arithmetic: b != 0 and d != 0 rule out the
only divisions, and multiplying or dividing an equality by a nonzero number keeps it. There is no
flow, no join, no cited source, no integral (A06), no trigonometry (A15) and no wave composition.
No float run is used; every number is exact.
"""

from chemlean import *

a, b, c, d = (unknown(n) for n in ("a", "b", "c", "d"))
EXAMPLE = [a == 1, b == 2, c == 2, d == 4]


@theorem
def an_equal_fraction_clears_to_an_equal_cross_product():
    """a / b == c / d gives a * d == b * c, for b and d nonzero (the forward implication).

    Multiplying by the nonzero product b * d clears both denominators. The program says b and d
    are nonzero first, so each fraction has a value; then it gives the equality of the fractions;
    then it multiplies that equality by b * d, giving b * d (a * d - b * c) == 0; then, because
    b * d is nonzero, the cross-product difference is zero, a * d == b * c.
    """
    with given(b != 0, d != 0, example=EXAMPLE), given(a / b == c / d, example=EXAMPLE):
        return show(
            a * d == b * c,
            using=[
                b * d * (a * d - b * c) == 0,
                b * d != 0,
            ],
        )


@theorem
def an_equal_cross_product_clears_to_an_equal_fraction():
    """a * d == b * c gives a / b == c / d, for b and d nonzero (the backward implication).

    Dividing the equality by the nonzero product b * d is multiplying a / b by d and c / d by b,
    so the two fractions are equal. A plain `given` of b != 0 and d != 0 makes both divisions
    defined; the equality a * d == b * c is the antecedent of this direction.
    """
    with given(b != 0, d != 0, a * d == b * c, example=EXAMPLE):
        return show(a / b == c / d)
