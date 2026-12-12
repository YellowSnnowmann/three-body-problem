"""Polynomial checks for the turn sextic in note 106, sections 7 and 8.

The joins by reading are the choice of the turn coordinate and the reduction
of the radial action to the displayed polynomials. This file checks their
derivatives, coefficients, and completed square only. No outside sources are
used.
"""

from chemlean import *


@theorem
def the_turn_polynomial_has_the_stated_derivative():
    """Differentiate P and collect its terms as Z times the cubic forcing."""
    x, a, b, d, g, r, p, t = (unknown(name) for name in ("x", "a", "b", "d", "g", "r", "p", "t"))
    Z = t + x**2 / 2
    L = t * x + x**3 / 6
    B = t * x**2 / 2 + x**4 / 8
    D = t * x**3 / 3 + x**5 / 10
    P = p + a * L + b * B + d * D + g * L**2 / 2 + r * (Z**3 - t**3)
    return change(P, [(x, 1)]) == Z * (a + b * x + d * x**2 + g * L) + 3 * r * x * Z**2


@theorem
def the_turn_polynomial_has_the_stated_full_expansion():
    """Display every coefficient from degree zero through degree six."""
    x, a, b, d, g, r, p, t = (unknown(name) for name in ("x", "a", "b", "d", "g", "r", "p", "t"))
    Z = t + x**2 / 2
    L = t * x + x**3 / 6
    B = t * x**2 / 2 + x**4 / 8
    D = t * x**3 / 3 + x**5 / 10
    P = p + a * L + b * B + d * D + g * L**2 / 2 + r * (Z**3 - t**3)
    expansion = (
        p
        + a * t * x
        + t * (b + (g + 3 * r) * t) * x**2 / 2
        + (a / 6 + d * t / 3) * x**3
        + (b / 8 + t * (g / 6 + 3 * r / 4)) * x**4
        + d * x**5 / 10
        + (g / 72 + r / 8) * x**6
    )
    return show(expansion == P)


@theorem
def the_completed_square_identity_is_exact():
    """Expand the completed square used for the sextic discriminant."""
    k, j, C, f, x = (unknown(name) for name in ("k", "j", "C", "f", "x"))
    return 144 * k * (j + C * f * x**3 / 6 + k * x**6) == (
        (12 * k * x**3 + C * f) ** 2 + 144 * k * j - C**2 * f**2
    )


@theorem
def the_even_part_factors_at_its_interior_minimum():
    """Set w = b + g + 3r = -12 k u, with y = x squared."""
    y, u, k = (unknown(name) for name in ("y", "u", "k"))
    w = -12 * k * u
    cost = w * y / 2 + (w / 8 + 3 * k) * y**2 + k * y**3
    return cost + k * u**2 * (3 + u / 2) == k * (y - u) ** 2 * (y + 3 + u / 2)
