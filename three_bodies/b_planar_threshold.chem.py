"""Algebraic checks for the rational obstruction of note 59.

I read notes 15, 18 and 19. The modular descent and inequalities,
the relation to Jacobi coordinates and the orbital bounds are by hand.
No paper is used.
"""

from chemlean import *


@theorem
def the_mean_in_the_ray_frame():
    """Contract the mean tensor of note 19 with twice the axial projection minus transverse."""
    x, y, a = (unknown(s) for s in ("e axial", "e transverse", "axis"))
    part = a**2 * (1 - x**2 - y**2) / 2
    axial = part + 5 * a**2 * x**2 / 2
    other = part + 5 * a**2 * y**2 / 2
    return show(2 * (2 * axial - other) == a**2 * (1 + 9 * x**2 - 6 * y**2))


@theorem
def the_two_coefficients():
    """The eccentricity is (x-a/r, y-b/r) in the ray frame."""
    x, y, a, b = (unknown(s) for s in ("x", "y", "a", "b"))
    r = unknown("radius", above=0)
    constant = 1 + 9 * x**2 - 6 * y**2 + (9 * a**2 - 6 * b**2) / r**2
    return show(
        1 + 9 * (x - a / r) ** 2 - 6 * (y - b / r) ** 2 == constant + (12 * b * y - 18 * a * x) / r
    )


@theorem
def vanishing_radical_part():
    """Put x=2 b z and y=3 a z."""
    a, b, z = (unknown(s) for s in ("a", "b", "z"))
    x, y = 2 * b * z, 3 * a * z
    d = a**2 + b**2
    value = d * (1 + 9 * x**2 - 6 * y**2) + 9 * a**2 - 6 * b**2
    return show(12 * b * y == 18 * a * x) and show(
        value == 5 * (2 * a**2 - b**2) - 18 * d * (3 * a**2 - 2 * b**2) * z**2
    )


@theorem
def quadratic_norm():
    a, b, d = (unknown(s) for s in ("a", "b", "root"))
    return show((a + b * d) * (a - b * d) == a**2 - b**2 * d**2)


@theorem
def the_two_error_allowances():
    """In units of the uniform bound on the mean energy scale."""
    return (
        show(14400 + 43000 == 57400)
        and show(57400 / 100000 < 1)
        and show(14 * 4 / 3 < 20)
        and show(4 * 3 / 32 == 3 / 8)
    )
