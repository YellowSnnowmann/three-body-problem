"""Leaf m2-g1672: the negative-side Kepler upper bound in action.

Canonical micro-obligation g1672 for the consumer `H16-04` of the child
`h16-action-coordinate-identity` under parent H1.  The ledger row is
`three_bodies/leaves/m1-extract-h16-action-coordinate-identity.md`, section H16-04 (also
recorded in the shard ledger at `gid = g1672`).

Exact hypotheses (exactly the antecedents of the micro-implication):

    -1/2 <= x <= 0.

Exact conclusion:

    (1+x)^2 * (1 - 2x + 12x^2) >= 1.

Single step: expand

    (1+x)^2 * (1 - 2x + 12x^2) = 1 + x^2 (9 + 22x + 12x^2);

on this interval `9 + 22x + 12x^2 >= 1`, so the added term is nonnegative.

This is the sharper lower-side bound on the negative branch.  It is what turns
`1 - 2x <= I^-2` into `I^-2 <= 1 - 2x + 12x^2` for `-1/2 <= x <= 0`, and so carries the
`|e1| <= 6 x^2` error estimate in part (A) of the child.  It proves only this scalar
inequality: it says nothing about the dynamical claim, the H21 normal form, or the joins
of the child.

Joins made by reading (no program checks them): none.  Every step is exact rational
algebra on the single unknown below.  No source is cited, no float is used, there is no
definite integral (A06), no trigonometry (A15), no wave-integral composition, and no
dependency on another leaf.  The desired conclusion is not an antecedent: the only givens
are the two interval bounds.  No `sorry`.
"""

from chemlean import *


@theorem
def the_product_expands_to_one_plus_x_squared_times_the_quadratic():
    """(1+x)^2 (1 - 2x + 12x^2) = 1 + x^2 (9 + 22x + 12x^2), for every real x.

    This is the expansion named in the single step, checked as an exact polynomial
    identity with no hypothesis on x.  Multiplying out: the constant and linear terms
    cancel, leaving 1 + (12 - 4 + 1) x^2 + (24 - 2) x^3 + 12 x^4.
    """
    x = unknown("x")
    return show((1 + x) ** 2 * (1 - 2 * x + 12 * x**2) == 1 + x**2 * (9 + 22 * x + 12 * x**2))


@theorem
def the_quadratic_is_at_least_one_on_the_interval():
    """-1/2 <= x <= 0 gives 9 + 22x + 12x^2 >= 1.

    9 + 22x + 12x^2 = 1 + 2(2x + 1)(3x + 4), and both factors are nonnegative here: 2x + 1 >= 0
    from x >= -1/2, and 3x + 4 >= 5/2 > 0 from x >= -1/2.  This is the size step of the single
    step: it is what makes the added term x^2 (9 + 22x + 12x^2) nonnegative.
    """
    x = unknown("x")
    with given(x >= -1 / 2, x <= 0):
        return show(9 + 22 * x + 12 * x**2 >= 1)


@theorem
def g1672():
    """The full micro-implication: -1/2 <= x <= 0 gives (1+x)^2 (1 - 2x + 12x^2) >= 1.

    Expand the product as 1 + x^2 (9 + 22x + 12x^2); on the interval the quadratic is at
    least 1, and x^2 >= 0, so the added term is nonnegative and the product is at least 1.
    The proof checks the product directly from the two interval bounds.  No case is split
    off and none is dropped.
    """
    x = unknown("x")
    with given(x >= -1 / 2, x <= 0):
        return show((1 + x) ** 2 * (1 - 2 * x + 12 * x**2) >= 1)


@main
def run():
    print("m2-g1672: negative-side Kepler upper bound in action; checked.")
