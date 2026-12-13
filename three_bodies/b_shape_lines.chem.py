"""Scalar determinant and shape identities for note 133.

The matrix expansion and the substitution of the prescribed B eigenvalues
are hand joins to note 133. Chemlean checks the denominator-cleared
determinant and exact polynomial factorization. No external sources are used.
"""

from chemlean import *

x, y, alpha, v1, v2 = (unknown(name) for name in ("x", "y", "alpha", "v1", "v2"))


@theorem
def the_denominator_cleared_determinant():
    """Multiplying each N(±alpha)v by xy gives the stated determinant."""
    plus1 = x * (y - 4) * v1 + 4 * alpha * x * v2
    plus2 = -4 * alpha * y * v1 + y * (x - 4) * v2
    minus1 = x * (y - 4) * v1 - 4 * alpha * x * v2
    minus2 = 4 * alpha * y * v1 + y * (x - 4) * v2
    return show(
        plus1 * minus2 - plus2 * minus1 == 8 * alpha * x * y * ((y - 4) * v1**2 + (x - 4) * v2**2)
    )


@theorem
def the_prescribed_shape_product_factors():
    """For rho^2=9t(1-t), the product is a positive completed square."""
    t, rho = unknown("t"), unknown("rho")
    x_shape = 3 * t + rho
    y_shape = 3 * (1 - t) + rho
    with given(rho**2 == 9 * t * (1 - t)):
        product = show((4 - x_shape) * (4 - y_shape) == 4 - 5 * rho + 2 * rho**2)
        square = show(4 - 5 * rho + 2 * rho**2 == 2 * (rho - 5 / 4) ** 2 + 7 / 8)
        positive = show(2 * (rho - 5 / 4) ** 2 + 7 / 8 > 0)
    return product and square and positive
