"""Scalar coefficient identities for the rotating Euler reduction.

The relation of these identities to the reduced equations and the exit
estimates is joined by hand in note 70.
"""

from chemlean import *


@theorem
def the_resolvent_numerators():
    tau, alpha, beta, x, y = [unknown(name) for name in ("tau", "alpha", "beta", "x", "y")]
    r = alpha * x - 2 * tau * y
    s = 2 * tau * x + beta * y
    determinant = alpha * beta + 4 * tau**2
    return show(determinant * x == beta * r + 2 * tau * s) and show(
        determinant * y == alpha * s - 2 * tau * r
    )


@theorem
def the_triangle_double_area_identity():
    radius, gap, x, y = [unknown(name) for name in ("r", "g", "x", "y")]
    return show((radius + gap * x) * y - (radius / 2 + x) * gap * y == (1 - gap / 2) * radius * y)


@theorem
def the_common_radial_term():
    radius, eta, x, t, y, v = [unknown(name) for name in ("r", "eta", "x", "t", "y", "v")]
    with given(radius > 0):
        j = (1 - eta * (x * t - y * v)) / radius
        return show((1 - eta * (x * t - y * v)) ** 2 / radius**3 == j**2 / radius)


@theorem
def the_eliminated_right_hand_side():
    tau, mode, x, y, p, q = [unknown(name) for name in ("tau", "D", "x", "y", "p", "q")]
    c, d = tau * x - p, tau * y - q
    e = tau * p - (1 + 2 * mode) * x - 2 * q
    f = tau * q - (1 - mode) * y + 2 * p
    return show(e + tau * c - 2 * d == (tau**2 - 1 - 2 * mode) * x - 2 * tau * y) and show(
        f + tau * d + 2 * c == 2 * tau * x + (tau**2 - 1 + mode) * y
    )
