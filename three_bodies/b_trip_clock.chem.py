"""Scalar checks of the clock of note 49.

I read notes 18 and 37. Kepler geometry, contraction with arbitrary
directions, bounds on the moments, analytic estimates, and the joins to
b_trip_clock's intervals and note 50's phase are by hand.
"""

from chemlean import *

x, z, e = (unknown(name) for name in ("first axis", "second axis", "eccentricity"))
c = e * x


@theorem
def two_time_means_in_pericentre_axes():
    """Use <p²>=d/2, <cos p>=x/2, <cos p³>=3xd/8 for p=x cos+z sin."""
    d = x**2 + z**2
    second = d / 2 + c**2 - e * (-c * x)
    third = -3 * c * d / 2 - c**3 - e * (3 * x * d / 8 + 3 * c**2 * x / 2)
    return show(second == d / 2 + 2 * c**2) and show(third == -15 * c * d / 8 - 5 * c**3 / 2)


@theorem
def one_period_primitive_of_the_quadrupole():
    """Take the derivative in eccentric anomaly and reduce modulo cos²+sin²=1."""
    u, v = unknown("cos"), unknown("sin")
    h = -(c**2)
    a1, b1, a2, b2 = -2 * c * x, -2 * c * z, (x**2 - z**2) / 2, x * z
    p = (a1 - e * (h + a2 / 2)) * v - (b1 - e * b2 / 2) * (u + e / 2)
    p += ((a2 - e * a1 / 2) * 2 * u * v - (b2 - e * b1 / 2) * (2 * u**2 - 1)) / 2
    p -= e * (a2 * (4 * u**2 - 1) * v - b2 * (4 * u**3 - 3 * u)) / 6
    mean = (x**2 + z**2) / 2 + 2 * c**2
    target = (1 - e * u) * ((u * x + v * z - c) ** 2 - mean)
    coef = -(a2 - e * a1 / 2) + 4 * e * u * a2 / 3 - (1 - e * u) * z**2
    return show(change(p, [(u, -v), (v, u)]) - target == coef * (u**2 + v**2 - 1))


@theorem
def two_integrations_by_parts():
    """p' = q - m + a and r' = p + b. These a,b are perturbations."""
    w, dw, d2w, d3w = [unknown(s) for s in ("tide", "rate", "second", "third")]
    m, dm, p, r, q, a, b = [
        unknown(s) for s in ("mean", "dm", "first", "next", "instant", "a", "b")
    ]
    rates = [(w, dw), (dw, d2w), (d2w, d3w), (m, dm), (p, q - m + a), (r, p + b)]
    value = w * m + dw * p - d2w * r
    return show(change(value, rates) == dw * q + w * dm + dw * a - d2w * b - d3w * r)


@theorem
def the_kernel_for_two_primitives():
    """The second kernel agrees at the endpoints and has derivative minus the first."""
    t, p = unknown("angle"), unknown("pi")
    kernel = -(t**2) / 2 + p * t - p**2 / 3
    return show(change(kernel, [(t, 1)]) == -(t - p)) and show(-((2 * p) ** 2) / 2 + 2 * p**2 == 0)


@theorem
def clock_comparison_integral():
    """w=√(1/R-1/M), from the current radius to the maximum."""
    radius, w = unknown("R", above=0), unknown("w", above=0)
    return show(change(2 * w, [(w, -1 / (2 * w * radius**2))]) == -1 / (radius**2 * w))
