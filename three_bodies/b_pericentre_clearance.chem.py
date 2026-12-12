"""Scalar checks for the pericentre clearance calculation in note 103.

The joins by reading are the projection of the moving Kepler ellipse onto the
circle plane, the relation of the radial values to pericentre clearance, and
the cancellation of the free eccentricity in opposite radial samples. No
outside sources are used.
"""

from chemlean import *


@theorem
def the_projected_primitives_have_the_stated_derivatives():
    """Differentiate both projected primitives under c'=-s and s'=c."""
    x, c, s = (unknown(name) for name in ("x", "c", "s"))
    D1 = c + x**2 * c**3
    D2 = (1 - 3 * x**2) * s - x**2 * s**3
    rates = [(c, -s), (s, c)]
    return show(change(D1, rates) == -s - 3 * x**2 * s * c**2) and show(
        change(D2, rates) == (1 - 3 * x**2) * c - 3 * x**2 * c * s**2
    )


@theorem
def the_radial_average_has_the_circle_plane_expression():
    """Use c^2+s^2=1 to simplify the projected radial combination."""
    x, c, s = (unknown(name) for name in ("x", "c", "s"))
    D1 = c + x**2 * c**3
    D2 = (1 - 3 * x**2) * s - x**2 * s**3
    with given(c**2 + s**2 == 1, example=[x == 0, c == 1, s == 0]):
        expression = 3 * x**2 * (c**2 - s**2) / 2 - (D1 * c + D2 * s)
        reduced = -1 + 3 * x**2 / 2 - x**2 * (c**2 - s**2)
        return show(expression == reduced) and show(3 * x**2 / 2 - (1 + x**2) == -1 + x**2 / 2)


@theorem
def opposite_radial_values_cancel_the_free_eccentricity():
    """Average opposite samples to remove h and retain the clearance term."""
    E, h, g, x = (unknown(name) for name in ("E", "h", "g", "x"))
    radial_average = (2 * E - h + g * (-1 + x**2 / 2) + 2 * E + h + g * (-1 + x**2 / 2)) / 2
    return show(radial_average == 2 * E - g * (1 - x**2 / 2))
