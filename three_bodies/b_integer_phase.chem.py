"""Scalar checks for the integer launch family of note 63.

I read notes 19, 23, 24, 26 and 49. The asymptotic expansions, endpoint
maps, limits, distribution argument and joins to the rational generator
and passage estimates are by hand. No external paper is used.
"""

from chemlean import *


@theorem
def at_the_kepler_speed():
    k = unknown("total mass", above=0)
    x = unknown("N", above=0)
    h = unknown("outer spin")
    s = (x**2 + h**2) / (2 * k)
    return show((x / s) ** 2 + (h / s) ** 2 == 2 * k / s) and show(s * (h / s) == h)


@theorem
def the_total_spin_level():
    n, f = unknown("inner reduced mass", above=0), unknown("outer reduced mass", above=0)
    w, t = unknown("inner rate"), unknown("target outer spin")
    h = t + n / f * (1 - w)
    return show(n * w + f * h == n + f * t)


@theorem
def the_leading_period_coefficient_squared():
    k, nu, inner = [unknown(s, above=0) for s in ("total", "mass fraction product", "inner")]
    b = k * nu * (2 * k) ** 3 / 4
    return show(inner * k**2 / (8 * b**3) == inner / (64 * k**10 * nu**3))


@theorem
def a_regular_integrand_at_the_lower_turn():
    low, k, b, z = [unknown(s) for s in ("low", "mass", "binding", "root")]
    spin = 2 * low * (k - b * low)
    r = low + z**2
    return show(2 * k * r - 2 * b * r**2 - spin == 2 * z**2 * (k - b * (r + low)))


@theorem
def cancelling_the_two_half_periods():
    w, p, a, b, c = [unknown(s) for s in ("frequency", "period", "short arc", "angle", "limit")]
    outgoing = b + w * (p / 2 - a)
    incoming = c - w * p / 2
    return show(outgoing - incoming == b + w * (p - a) - c)
