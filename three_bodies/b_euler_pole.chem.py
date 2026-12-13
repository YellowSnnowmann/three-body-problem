"""Scalar identities for notes 144 and 145 on the Euler pole parametrization.

The joins from these identities to the geometry and dynamics are by hand.
No external sources were used.
"""

from chemlean import *


@theorem
def the_cyclotomic_pole_factorization():
    a, z = [unknown(name) for name in ("a", "z")]
    return show((1 + a**2) * z - a * (z**2 + 1) == (z - a) * (1 - a * z))


@theorem
def the_projection_determinant_factorization():
    x, y, D = [unknown(name) for name in ("x", "y", "D")]
    return show((x**2 + D - 1) * 2 * y - (y**2 + D - 1) * 2 * x == 2 * (x - y) * (x * y - D + 1))


@theorem
def the_quartic_characteristic_factorization():
    t, lam, D = [unknown(name) for name in ("t", "lambda", "D")]
    omega = unknown("omega")
    constant = (1 + 2 * D) * (1 - D)
    characteristic = lam**4 + (2 - D) * lam**2 + constant
    with given(lam**2 + 2 - D == omega**2):
        return show(
            (t**2 - lam**2) * (t**2 + omega**2) == t**4 + (2 - D) * t**2 + constant - characteristic
        )


@theorem
def the_reciprocal_quartic_factorization():
    x, s, t = [unknown(name) for name in ("x", "s", "t")]
    return show(
        (x**2 + s * x + 1) * (x**2 + t * x + 1)
        == x**4 + (s + t) * x**3 + (s * t + 2) * x**2 + (s + t) * x + 1
    )


@theorem
def the_quadratic_discriminant():
    s, t = [unknown(name) for name in ("s", "t")]
    return show((s + t) ** 2 - 4 * (s * t + 2) + 8 == (s - t) ** 2)
