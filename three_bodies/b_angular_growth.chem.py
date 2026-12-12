"""Scalar checks for the angular growth calculations in notes 97 and 99.

The joins by reading are the vector derivation of the scalar rates and the
interpretation of the two Laplace primitives along the motion, plus the
reduction from note 99's energy and oscillation variables. No outside sources
are used.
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


@theorem
def the_scaled_angular_rate_has_the_stated_derivative():
    """Differentiate y/L using the angular energy relation and L' rate."""
    x, y, t, L = (unknown(name) for name in ("x", "y", "t", "L"))
    u = 1 - L**2
    acceleration = (3 - 5 * t**2 - 8 * u + 5 * x**2) * x
    with given(
        L > 0,
        y**2 == (1 - u) * (u - x**2) - t**2 * u,
        example=[L == 1, x == 0, y == 0, t == 0],
    ):
        rates = [(y, acceleration), (L, -5 * x * y / L)]
        return show(change(y / L, rates) == x * (3 * L - 5 * t**2 / L**3))


@theorem
def the_oscillation_amplitudes_satisfy_the_two_rate_identities():
    """Check the two amplitude identities with their exact definitions."""
    c, a, b, r, w, F, H = (unknown(name) for name in ("c", "a", "b", "r", "w", "F", "H"))
    with given(6 - 9 * c**2 > 0):
        A = -w * r * c * (2 * H + F) / (6 - 9 * c**2)
        B = (c * A + w * r * F) / 2
        rates = [(a, c * b), (b, -c * a)]
        return show(change(A * a, rates) == 2 * B * b - w * r * F * b) and show(
            change(B * b, rates) == (3 - 5 * c**2) * A * a + w * r * c * H * a
        )
