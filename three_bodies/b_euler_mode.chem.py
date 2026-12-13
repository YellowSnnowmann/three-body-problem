"""Scalar calculations for the local decision near Euler in note 65.

I read b_euler_exit. The matrix interpretation, irreducibility,
analytic estimates, enclosure and orbit joins are by hand.
"""

from chemlean import *


@theorem
def the_characteristic_equation():
    t, d = unknown("rate"), unknown("mode")
    det = (t**2 - 1 - 2 * d) * (t**2 - 1 + d) + 4 * t**2
    return show(det == t**4 + (2 - d) * t**2 + (1 + 2 * d) * (1 - d)) and show(
        4 * det == (2 * t**2 + 2 - d) ** 2 - (9 * d**2 - 8 * d)
    )


@theorem
def the_projector_numerator():
    t, d = unknown("rate"), unknown("mode")
    x, y, p, q = [unknown(c) for c in ("x", "y", "p", "q")]
    a2 = (1 + 2 * d) * x + 2 * q
    a3 = (1 + 2 * d) * p + 2 * ((1 - d) * y - 2 * p)
    w2 = t**2 + 2 - d
    return show(
        t * (a2 + w2 * x) + a3 + w2 * p
        == x * t**3 + p * t**2 + ((3 + d) * x + 2 * q) * t + (d - 1) * (p - 2 * y)
    )


@theorem
def the_square_of_the_second_force_derivative():
    c = unknown("cosine")
    a = -3 + 15 * c**2
    return show(a**2 - 12 * c**2 * a + 36 * c**2 == 9 - 18 * c**2 + 45 * c**4)


@theorem
def the_two_offsets():
    a, b, u = [unknown(c) for c in ("a", "b", "u")]
    step1, step2 = a + u * b, a / 2 + b
    return show(step2 - step1 / 2 == (1 - u / 2) * b) and show(step1 - u * b == a)
