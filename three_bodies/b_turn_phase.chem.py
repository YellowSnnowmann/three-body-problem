"""Scalar polynomial identities for the turn phase in note 90.

The links to the dynamics, integrals and examples are hand joins to note 90.
No outside source is used.
"""

from chemlean import *


@theorem
def turn_phase_polynomial_identity():
    a, e, x, y = [unknown(name) for name in ("a", "e", "x", "y")]
    u = -5 * a**3 * e * (3 + 4 * e**2) / 8
    v = -5 * a**3 * e * (1 - e**2) / 8
    return show(
        y * (15 * (x**2 * (u - 2 * v) + y**2 * v) - 3 * (u + v))
        == 15
        * a**3
        * e
        * y
        / 8
        * (4 + 3 * e**2 - 5 * x**2 * (1 + 6 * e**2) - 5 * y**2 * (1 - e**2))
    )


@theorem
def turn_phase_integral_identity():
    e, i = [unknown(name) for name in ("e", "i")]
    h = -6 * (1 - e**2) * i - 8 * e * (1 - e) ** 2
    with given(i == -8 * e / 3):
        return show(h == 8 * e * (1 - e) * (1 + 3 * e))


@theorem
def turn_phase_quadratic_identity():
    a, ell, b, z = [unknown(name) for name in ("a", "ell", "b", "z")]
    q = a + ell * z + b * z**2 / 2
    return show(2 * b * q == 2 * b * a - ell**2 + (ell + b * z) ** 2)
