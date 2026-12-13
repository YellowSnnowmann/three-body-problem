"""Polynomial checks for the level divisors in note 112.

The joins by reading are the signed-direction geometry, the stereographic
coordinate map, the quadric model in its Laurent coordinates, and the use of
the product rule for divisor derivatives. No outside sources are used.
"""

from chemlean import *


@theorem
def the_signed_direction_distance_difference_factors():
    """Factor the difference of the two squared distance expressions."""
    z, t, c = (unknown(name) for name in ("z", "t", "c"))
    return show((1 + z * t) ** 2 - (1 + t**2 - 2 * c * t) == t * (2 * (z + c) + (z**2 - 1) * t))


@theorem
def stereographic_coordinates_have_the_stated_norm():
    """Expand the squared norm of (1-x^2-y^2, 2x, 2y)."""
    x, y = unknown("x"), unknown("y")
    return show((1 - x**2 - y**2) ** 2 + (2 * x) ** 2 + (2 * y) ** 2 == (1 + x**2 + y**2) ** 2)


@theorem
def the_laurent_quadric_parametrization_satisfies_its_identity():
    """Check the polynomial identity following from UW=1-T^2."""
    U, T = unknown("U"), unknown("T")
    return show((U**2 + 1 - T**2) ** 2 - (U**2 - 1 + T**2) ** 2 + 4 * U**2 * T**2 == 4 * U**2)


@theorem
def the_cleared_logarithmic_product_derivative_is_the_product_rule():
    """Clear FG from D(FG)/(FG)=DF/F+DG/G and differentiate the product."""
    F, G, DF, DG = (unknown(name) for name in ("F", "G", "DF", "DG"))
    derivative = change(F * G, [(F, DF), (G, DG)])
    return show(derivative == G * DF + F * DG)
