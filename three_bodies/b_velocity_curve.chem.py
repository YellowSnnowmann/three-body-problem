"""Scalar identities and bounds on the fixed-level velocity curve in note 58.

I read the mass splitting, section estimate and frequency formulas in
notes 53 and 55. The joins to the rational generator, Kepler elements,
analytic transformations, small divisor estimates and counts are by hand.
No external paper is used.
"""

from chemlean import *

m, c, n, f = 2 / 3, 1 / 3, 1 / 8, 2 / 9
a, b, k = 1 / 5, 4 / 5, 1 / 10
ratio = n / f


@theorem
def simultaneous_spin_and_kinetic_constraints():
    """The kinetic form is twice the kinetic energy divided by n."""
    e, t, w = [unknown(s) for s in ("epsilon", "parameter", "displacement")]
    d = -b / a + e**3 * k / a + t
    x, y = a + d * w, b + w
    u, v = -k + e * ratio * w, w
    cost = d**2 + 1 + e**2 / ratio * (1 + e**2 * ratio**2)
    delta = x**2 + y**2 - a**2 - b**2 + e**2 / ratio * (u**2 + v**2 - k**2)
    return show(e * n * y - f * u == e * n * b + f * k) and show(
        delta == w * (2 * a * t + cost * w)
    )


@theorem
def the_second_intersection():
    t, cost = unknown("parameter"), unknown("positive cost", above=0)
    w = -2 * a * t / cost
    return show(2 * a * t + cost * w == 0)


@theorem
def limiting_displacement_and_derivative():
    t = unknown("parameter")
    cost = (t - 4) ** 2 + 1
    w = -2 * a * t / cost
    return show(change(w, [(t, 1)]) == -2 * a * (17 - t**2) / cost**2) and show(
        2 * a / 10 / ((39 / 10) ** 2 + 1) < 1 / 400
    )


@theorem
def limiting_elements():
    axis = m / (2 * m - a**2 - b**2)
    return (
        show(axis == 50 / 49)
        and show(1 - (b + 1 / 400) ** 2 / (m * axis) > (1 / 5) ** 2)
        and show(1 - (b - 1 / 400) ** 2 / (m * axis) < (13 / 50) ** 2)
        and show(axis * (1 - 13 / 50) > 3 / 4)
        and show(1 - k**2 * (2 - k**2) > 15 / 16)
        and show(1 - k**2 * (2 - k**2 - (1 / 400) ** 2) < 1)
        and show(3 * f * axis / (4 * m**2 * k**3) == 18750 / 49)
    )


@theorem
def determinant_in_the_displacement_coordinate():
    """r² = 2 - k² - w². Remove the two positive frequency scale factors."""
    w, r = unknown("displacement"), unknown("root", above=0)
    rates = [(w, 1), (r, -w / r)]
    x, y = r**3, (b + w) * r**3
    dx, dy = change(x, rates), change(y, rates)
    return show(dx * change(dy, rates) - dy * change(dx, rates) == 3 * r**2 * (r**2 + 5 * w**2))


@theorem
def determinant_under_a_change_of_parameter():
    u, v, x, y, p, q = [unknown(s) for s in ("X1", "Y1", "X2", "Y2", "rate", "acceleration")]
    return show(u * p * (y * p**2 + v * q) - v * p * (x * p**2 + u * q) == (u * y - v * x) * p**3)


@theorem
def the_two_margins():
    w = unknown("limiting displacement")
    outer = 2 - k**2 - w**2
    return (
        show(-outer / 2 + 1 / (32 * k**2) == 213 / 100 + w**2 / 2)
        and show(213 / 100 > 2)
        and show(f * (2 - k**2 - (1 / 400) ** 2) / 2 > 1 / 5)
    )
