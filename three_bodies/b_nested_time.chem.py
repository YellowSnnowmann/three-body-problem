"""Scalar checks for long confinement of nested triples in note 53.

I read the Jacobi variables in note 37 and the anomaly formulas in
note 50. The periodic Kepler flows, analytic averaging, changes of
coordinates, angular integrals and continuation are hand joins.
No external source is used.
"""

from chemlean import *


@theorem
def splitting_the_mass_form():
    """Pair arbitrary components, including position against velocity for spin."""
    m, c = unknown("pair mass", above=0), unknown("third mass", above=0)
    q, u, y, v = [unknown(s) for s in ("inner x", "inner y", "outer x", "outer y")]
    a = unknown("first share")
    b = 1 - a
    total = m + c
    first = m * a * (-b * q - c * y / total) * (-b * u - c * v / total)
    second = m * b * (a * q - c * y / total) * (a * u - c * v / total)
    third = c * m**2 * y * v / total**2
    return show(first + second + third == m * a * b * q * u + m * c * y * v / total)


@theorem
def the_three_weighted_offsets():
    """The offsets in the two outer gaps are b q and -a q."""
    a = unknown("first share")
    b = 1 - a
    return (
        show(a * b + b * (-a) == 0)
        and show(a * b**2 + b * (-a) ** 2 == a * b)
        and show(a * b**3 + b * (-a) ** 3 == a * b * (b - a))
    )


@theorem
def four_directions_of_the_outer_radius():
    """Quadrupole numerator times the true anomaly weight, at quarter turns."""
    x, y, u, v, e = [unknown(s) for s in ("x", "y", "cos", "sin", "outer eccentricity")]
    r2 = x**2 + y**2
    first = (3 * (u * x + v * y) ** 2 - r2) / 2
    second = (3 * (-v * x + u * y) ** 2 - r2) / 2
    total = first * (1 + e * u) + second * (1 - e * v)
    total += first * (1 - e * u) + second * (1 + e * v)
    return show(total / 4 - r2 / 4 == 3 * r2 * (u**2 + v**2 - 1) / 4)


@theorem
def four_directions_of_the_inner_anomaly():
    """Squared radius with its time weight, divided by the semimajor axis squared."""
    u, v, e = [unknown(s) for s in ("cos", "sin", "inner eccentricity")]
    total = (1 - e * u) ** 3 + (1 + e * v) ** 3 + (1 + e * u) ** 3 + (1 - e * v) ** 3
    return show(total / 4 - (1 + 3 * e**2 / 2) == 3 * e**2 * (u**2 + v**2 - 1) / 2)


@theorem
def detecting_a_change_of_inner_spin():
    """Separate the semimajor axis error from the spin error in the inner mean."""
    m = unknown("pair mass", above=0)
    a, b, h, k = [unknown(s) for s in ("first axis", "last axis", "first spin", "last spin")]
    first = (5 * a**2 - 3 * a * h**2 / m) / 2
    last = (5 * b**2 - 3 * b * k**2 / m) / 2
    drift = (b - a) * (5 * (b + a) - 3 * h**2 / m) / 2
    return show(last - first == drift - 3 * b * (k + h) * (k - h) / (2 * m))


@theorem
def absorbing_the_outer_spin_change():
    """Write the absolute change of inner spin as x and the allowed error as b."""
    x, b, q = unknown("x"), unknown("b"), unknown("coefficient")
    with given(x >= 0, 2 * q <= 1, x <= b + q * x):
        return show(x <= 2 * b)


@theorem
def the_kepler_angle_in_scaled_time():
    """Let g = sqrt(K/b) and u = xi.zeta. Time runs at speed w."""
    k, r, g = [unknown(s, above=0) for s in ("total mass", "radius", "speed")]
    u, w = unknown("dot"), unknown("clock speed")
    x, z = 1 - r * g**2 / k, u * g / k
    rates = [(r, w * u / r), (u, w * (k / r - g**2))]
    return show(change(x, rates) == -w * g * z / r) and show(change(z, rates) == w * g * x / r)


@theorem
def the_unequal_mass_example():
    """Both directions of the outer velocity give the same radii and margin."""
    m, c, speed2 = 2 / 3, 1 / 3, (4 / 5) ** 2
    total, f = m + c, m * c / (m + c)
    a = m / (2 * m - speed2)
    b = total / (2 * total - speed2)
    e, outer = 1 / 25, 9 / 25
    return (
        show(e**2 == 1 - speed2 / (m * a))
        and show(outer**2 == 1 - speed2 / (total * b))
        and show(a * (1 - e) == 12 / 13)
        and show(12 / 13 > 9 / 10)
        and show(b * (1 - outer) == 8 / 17)
        and show(8 / 17 < 3 / 4)
        and show(b * (1 + outer) == 1)
        and show(f * total / (2 * b) == 34 / 225)
    )


@theorem
def the_section_discriminant():
    """The square removes the linear dependence on W at W = 2k²."""
    w, k2, mass = [unknown(s, above=0) for s in ("W", "spin squared", "mass")]
    sigma = 2 * w / mass
    return show((w - k2) / (2 * sigma**2) == mass**2 / (32 * k2) * (1 - (w - 2 * k2) ** 2 / w**2))


@theorem
def the_two_section_signs():
    """Leading terms for S1/S and S Phi when scaled radius is one at launch."""
    x, y = (2 / 5) ** 2, (1 / 10) ** 2
    first, last = x / 2 - 1 + 1 / (32 * x), y / 2 - 1 + 1 / (32 * y)
    return (
        show(x / (2 - x) == 2 / 23)
        and show(y / (2 - y) == 1 / 199)
        and show(4 * x > 2 / 23)
        and show(4 * x == 16 / 25)
        and show(4 * y > 1 / 199)
        and show(4 * y == 1 / 25)
        and show(first == -23 / 25 + 25 / 128)
        and show(first < -7 / 10)
        and show(last == 213 / 100)
        and show(last > 2)
    )
