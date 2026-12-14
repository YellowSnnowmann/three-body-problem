"""Micro-obligation g1105: (X - Y)(X + Y) = A - B when X^2 = A and Y^2 = B.

Consumer R3G-14 of child `r3-grid-approximation` (child under parent R, LEAF_B.md).

Exact hypotheses: reals X, Y, A, B with X^2 = A, Y^2 = B.
Exact conclusion: (X - Y)(X + Y) = A - B.
Single step: expand the product and substitute X^2, Y^2.

The product expands as X^2 + XY - YX - Y^2 = X^2 - Y^2 by commutativity of the
product, and the two givens replace X^2 by A and Y^2 by B.  This is exact rational
polynomial algebra on the four unknowns.  Nothing else is assumed: the givens are
exactly the two squares X^2 = A and Y^2 = B, and no equation restating the
conclusion is used.

Joins made by reading (no program checks them): none.  No source is used, no float
is used, there is no definite integral (A06), no trigonometry (A15), and no
wave-integral composition.  Every case is covered: the identity holds for all four
reals subject only to the two square equations.  No `sorry`.
"""

from chemlean import *


@theorem
def the_product_expands_to_the_difference_of_squares():
    """(X - Y)(X + Y) = X^2 - Y^2, for all reals X and Y.

    Expand the product: X^2 + XY - YX - Y^2.  The cross terms XY and YX cancel by
    commutativity of the product, leaving X^2 - Y^2.  This is the first half of the
    single step.
    """
    X, Y = (unknown(n) for n in ("X", "Y"))
    return show((X - Y) * (X + Y) == X**2 - Y**2)


@theorem
def the_squares_substitute():
    """X^2 = A and Y^2 = B imply X^2 - Y^2 = A - B.

    The second half of the single step: replace the square of X by A and the square
    of Y by B in the difference of squares.  This is the substitution named in the
    obligation.
    """
    X, Y, A, B = (unknown(n) for n in ("X", "Y", "A", "B"))
    with given(X**2 == A, Y**2 == B):
        return show(X**2 - Y**2 == A - B)


@theorem
def g1105():
    """The micro-obligation g1105, exactly.

    For all reals X, Y, A, B with X^2 = A and Y^2 = B:

        (X - Y)(X + Y) = A - B.

    Expand the product to X^2 - Y^2 (the cross terms cancel), then substitute
    X^2 = A and Y^2 = B.  The antecedents are exactly the two square equations;
    the conclusion is the exact identity asked for.  This is row R3G-14 of the
    child `r3-grid-approximation`.  No case is split off or dropped, because the
    claim is an identity holding for every assignment of the four reals under the
    two givens.
    """
    X, Y, A, B = (unknown(n) for n in ("X", "Y", "A", "B"))
    with given(X**2 == A, Y**2 == B):
        return show((X - Y) * (X + Y) == A - B)
