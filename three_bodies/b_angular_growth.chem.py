"""Scalar checks for the angular growth calculation in note 97.

The joins by reading are the vector derivation of the scalar rates and the
interpretation of the two Laplace primitives along the motion. No outside
sources are used.
"""

from chemlean import *


@theorem
def the_angular_acceleration_simplifies():
    """Collect the scalar terms in the expression for y'."""
    x, t, u = (unknown(name) for name in ("x", "t", "u"))
    expression = (
        -(t**2) * x - 5 * x * (u - x**2) - 2 * (1 - u) * x + t**2 * x - 5 * x * (t**2 - 1 + u)
    )
    return show(expression == (3 - 5 * t**2 - 8 * u + 5 * x**2) * x)


@theorem
def the_two_angular_quantities_are_conserved():
    """Differentiate the stated first integral and energy under the scalar rates."""
    x, y, u, t = (unknown(name) for name in ("x", "y", "u", "t"))
    acceleration = (3 - 5 * t**2 - 8 * u + 5 * x**2) * x
    rates = [(x, 2 * y), (y, acceleration), (u, 10 * x * y), (t, 0)]
    angular_constant = u - 5 * x**2 / 2
    energy = 4 * y**2 - (6 - 10 * t**2 - 16 * angular_constant) * x**2 + 15 * x**4
    return show(change(angular_constant, rates) == 0) and show(change(energy, rates) == 0)


@theorem
def the_laplace_primitives_have_the_stated_derivatives():
    """Differentiate both decaying primitives under the oscillator rates."""
    a, b, c, h, d = (unknown(name) for name in ("a", "b", "c", "h", "d"))
    rates = [(a, c * b), (b, -c * a), (d, -h * d)]
    first = d * (h * a + c * b)
    second = d * (h * b - c * a)
    return show(change(first, rates) == -(h**2 + c**2) * d * a) and show(
        change(second, rates) == -(h**2 + c**2) * d * b
    )
