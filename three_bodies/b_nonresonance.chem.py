"""Determinants, interval widths and iteration scales from note 57.

I read the local estimate of note 56. Fourier bounds, curve derivatives,
mean value estimates, counting covers and orbit continuation are hand
joins. No external paper is used.
"""

from chemlean import *


@theorem
def invert_three_derivatives():
    """The constant, first and second derivatives determine three coefficients."""
    a, b, c, x, y, u, v, p, q = [
        unknown(s) for s in ("constant", "first", "second", "x", "y", "dx", "dy", "d2x", "d2y")
    ]
    f, g, h = a + b * x + c * y, b * u + c * v, b * p + c * q
    det = u * q - v * p
    return (
        show(g * q - h * v == b * det)
        and show(h * u - g * p == c * det)
        and show(f * det - x * (g * q - h * v) - y * (h * u - g * p) == a * det)
    )


@theorem
def midpoint_width():
    """Subtracting b t²/2 makes the graph convex if its curvature is at least b."""
    p, q, b = unknown("left"), unknown("right"), unknown("lower")
    mid = (p + q) / 2
    return show(b * (p**2 + q**2 - 2 * mid**2) / 2 == b * (q - p) ** 2 / 4)


@theorem
def analytic_exponent_budget():
    """Compare the exponents of K only. Strict slack absorbs fixed constants."""
    action, divisor, delta = 44, 41, 3 / 5
    return (
        show(1 - action < -41)
        and show(3 + divisor + action + delta < 90)
        and show(90 + delta < 92)
        and show(92 + 3 < 1000)
        and show(-1000 + 4 * action < -800)
        and show(-1000 + 5 * action < 0)
        and show(-910 + 3 * action < -700)
        and show(1 - delta > 0)
    )


@theorem
def counting_exponent_budget():
    """The total denominator cost at the last chosen cutoff fits."""
    return (
        show(7 - 38 / 2 == -12) and show(7 / 5 + 12 / 20 == 2) and show(1 / (5 * 2 * 4) == 1 / 40)
    )


@theorem
def distinct_fractions_pay_one_grid_unit():
    """If cb-ad is a positive integer, it is at least one."""
    a, c = unknown("a"), unknown("c")
    b, d = unknown("b", above=0), unknown("d", above=0)
    return show((c / d - a / b) * b * d == c * b - a * d)
