"""Scalar Laplace-Runge-Lenz identities for the triangle margin, note 159.

The relation of these planar identities to the planar three-body dynamics is
a hand join in note 159. This file checks only polynomial differentiation.
No outside sources are used.
"""

from chemlean import *


@theorem
def the_planar_eccentricity_dot_radius_identity():
    x, y, u, v, w = (unknown(name) for name in ("x", "y", "u", "v", "w"))
    angular = x * v - y * u
    e1, e2 = v * angular - w * x, -u * angular - w * y
    n1, n2 = w * x, w * y
    return show(e1 * n1 + e2 * n2 + 1 == w * angular**2 + 1 - w**2 * (x**2 + y**2))


@theorem
def the_planar_eccentricity_square_identity():
    x, y, u, v, w = (unknown(name) for name in ("x", "y", "u", "v", "w"))
    angular = x * v - y * u
    e1, e2 = v * angular - w * x, -u * angular - w * y
    square = 1 + (u**2 + v**2 - 2 * w) * angular**2 + w**2 * (x**2 + y**2) - 1
    return show(e1**2 + e2**2 == square)


@theorem
def the_angular_rate_has_only_perturbing_torque():
    x, y, u, v, w, f, g = (unknown(name) for name in ("x", "y", "u", "v", "w", "f", "g"))
    angular = x * v - y * u
    rates = [
        (x, u),
        (y, v),
        (u, -(w**3) * x + f),
        (v, -(w**3) * y + g),
        (w, -(w**3) * (x * u + y * v)),
    ]
    return show(change(angular, rates) == x * g - y * f)


@theorem
def the_eccentricity_vector_rates_follow_the_perturbing_force():
    x, y, u, v, w, f, g = (unknown(name) for name in ("x", "y", "u", "v", "w", "f", "g"))
    angular = x * v - y * u
    e1, e2 = v * angular - w * x, -u * angular - w * y
    torque = x * g - y * f
    rates = [
        (x, u),
        (y, v),
        (u, -(w**3) * x + f),
        (v, -(w**3) * y + g),
        (w, -(w**3) * (x * u + y * v)),
    ]
    radius_square = x**2 + y**2
    expected1 = g * angular + v * torque + w * u * (w**2 * radius_square - 1)
    expected2 = -f * angular - u * torque + w * v * (w**2 * radius_square - 1)
    return show(change(e1, rates) == expected1) and show(change(e2, rates) == expected2)
