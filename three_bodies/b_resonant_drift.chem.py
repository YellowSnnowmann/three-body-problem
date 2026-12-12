"""Scalar steps in the three-action argument of note 55.

I read the one-form and averaging steps in notes 20, 52 and 53.
Kepler geometry, canonical changes, analytic bounds, the local Fourier
lemma, Taylor estimates and continuation are by hand. No paper is used.
"""

from chemlean import *


@theorem
def reduce_the_two_pericentre_angles():
    """G, U are the two signed spins. Their sum is held fixed."""
    g, u, x, y = [unknown(s) for s in ("G", "U", "inner angle rate", "outer angle rate")]
    return show(g * x + u * y == g * (x - y) + (g + u) * y)


@theorem
def the_nonvanishing_cubic():
    """First two coefficients in the slow Hamiltonian after fixing the total spin."""
    x, a, b, c = [unknown(s) for s in ("spin", "constant", "quadratic", "factor")]
    quadratic = a + b * x**2
    cubic = c * x * quadratic
    rates = [(x, 1)]
    return show(change(change(quadratic, rates), rates) == 2 * b) and show(
        change(change(change(cubic, rates), rates), rates) == 6 * b * c
    )


@theorem
def coefficient_from_the_outer_spin():
    """Expand the inverse cubed outer spin with the sign fixed."""
    y = unknown("signed total spin", above=0)
    u, v = unknown("signed inner spin"), unknown("scale")
    return show(
        (1 + 3 * v * u / y) * (y - v * u) ** 3
        == y**3 + v**2 * u**2 * (-6 * y + 8 * v * u - 3 * v**2 * u**2 / y)
    )


@theorem
def a_double_resonance_inside_the_plane():
    """Cross product of the normal with the frequency is small for two small divisors."""
    a, b, c, x, y, z, p, q, r = [unknown(s) for s in ("a", "b", "c", "x", "y", "z", "p", "q", "r")]
    return show(
        (c * x - a * z) * r - (a * y - b * x) * q
        == x * (a * p + b * q + c * r) - a * (x * p + y * q + z * r)
    )


@theorem
def small_values_bound_the_directional_derivatives():
    """Differences along three equally spaced points isolate the cubic and lower terms."""
    a, b, c, t = [unknown(s) for s in ("slope", "second", "third", "step")]
    p = a * t + b * t**2 / 2 + c * t**3 / 6
    q = 2 * a * t + 2 * b * t**2 + 4 * c * t**3 / 3
    r = 3 * a * t + 9 * b * t**2 / 2 + 9 * c * t**3 / 2
    return (
        show(3 * p - 3 * q + r == c * t**3)
        and show(-5 * p + 4 * q - r == b * t**2)
        and show(18 * p - 9 * q + 2 * r == 6 * a * t)
    )
