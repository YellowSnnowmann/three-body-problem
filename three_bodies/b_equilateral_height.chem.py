"""Scalar product checks for the equilateral-height argument in note 117.

Read notes 83 and 86. The norm arithmetic, shape-velocity identification and
dynamical estimates are joined by hand; this file checks the polynomial
products only. No outside sources are used.
"""

from chemlean import *


@theorem
def opposite_x_factors_reduce_to_a_quadratic_in_y():
    """Multiply the two x-sign choices for L=A+Bx+Cy+Dxy."""
    A, B, C, D, x, y = (unknown(name) for name in ("A", "B", "C", "D", "x", "y"))
    Lxy = A + B * x + C * y + D * x * y
    Lminus_x = A - B * x + C * y - D * x * y
    return show(Lxy * Lminus_x == (A + C * y) ** 2 - x**2 * (B + D * y) ** 2)


@theorem
def both_sign_products_give_the_stated_quartic():
    """Multiply the opposite-x factors at y and -y."""
    A, B, C, D, x, y = (unknown(name) for name in ("A", "B", "C", "D", "x", "y"))
    Lxy = A + B * x + C * y + D * x * y
    Lminus_x = A - B * x + C * y - D * x * y
    Lx_minus_y = A + B * x - C * y - D * x * y
    Lminus_x_minus_y = A - B * x - C * y + D * x * y
    centered = A**2 - x**2 * B**2 + (C**2 - x**2 * D**2) * y**2
    cross = 2 * y * (A * C - x**2 * B * D)
    product = Lxy * Lminus_x * Lx_minus_y * Lminus_x_minus_y
    return show(product == centered**2 - 4 * y**2 * (A * C - x**2 * B * D) ** 2) and show(
        (centered + cross) * (centered - cross)
        == centered**2 - 4 * y**2 * (A * C - x**2 * B * D) ** 2
    )


@theorem
def squared_complex_norm_is_multiplicative():
    """Check the norm of (a+ib)(c+id) by direct scalar expansion."""
    a, b, c, d = (unknown(name) for name in ("a", "b", "c", "d"))
    return show((a * c - b * d) ** 2 + (a * d + b * c) ** 2 == (a**2 + b**2) * (c**2 + d**2))
