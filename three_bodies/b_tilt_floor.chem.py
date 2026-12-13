"""Scalar identities for notes 170 and 171.

Hand joins include the Gram representation, the shape and tilt operators,
the spin defect estimate, and the dynamical implications of the floor.
No external sources are used.
"""

from chemlean import *


def norm2(u, v):
    """Squared norm in the two physical edges with Gram entries 2,1,2."""
    return 2 * (u**2 + u * v + v**2)


@theorem
def all_three_quadratic_deformations_have_equal_length():
    a, b = unknown("a"), unknown("b")
    return show(norm2(a, b) == norm2(a + b, -a)) and show(norm2(a, b) == norm2(b, -a - b))


@theorem
def squared_length_differences_have_no_quartic_correction():
    a, b, t = unknown("a"), unknown("b"), unknown("t")
    x = norm2(1 + a * t**2, b * t**2)
    y = norm2((a + b) * t**2, 1 - a * t**2)
    z = norm2(b * t**2 - 1, 1 - (a + b) * t**2)
    return show(x - y == 6 * a * t**2) and show(y - z == 6 * b * t**2)


@theorem
def determinant_of_the_weighted_planar_covariance():
    x, y, u, v = unknown("x"), unknown("y"), unknown("u"), unknown("v")
    a, b, c = unknown("a"), unknown("b"), unknown("c")
    xx = a * x**2 + b * u**2 + c * (u - x) ** 2
    yy = a * y**2 + b * v**2 + c * (v - y) ** 2
    xy = a * x * y + b * u * v + c * (u - x) * (v - y)
    return show(xx * yy - xy**2 == (a * b + b * c + c * a) * (x * v - y * u) ** 2)


@theorem
def change_of_floor_for_a_mixed_residual():
    t, a, b, c = unknown("t"), unknown("a"), unknown("b"), unknown("c")
    return show(t * a + b + t**2 * c == t * (a + b + c) + (t - 1) * (t * c - b))
