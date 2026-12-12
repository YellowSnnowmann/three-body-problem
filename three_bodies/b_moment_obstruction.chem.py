"""Algebra for the two mean moments in note 60.

I read the ellipse averages in notes 18, 19 and 49. The choice of
anomaly, trigonometric averages, modular argument, conjugation, order
estimates and application to distant orbits are hand joins.
"""

from chemlean import *


@theorem
def the_second_moment_condition():
    e, z, t = [unknown(s) for s in ("eccentricity squared", "projection squared", "width")]
    return show(3 * (t / 2 + 2 * z) - (1 + 3 * e / 2) == (3 * t - 2 - 3 * e + 12 * z) / 2)


@theorem
def eliminate_the_width():
    e, z, h = [unknown(s) for s in ("eccentricity squared", "projection squared", "squared cosine")]
    t = (1 - e) * (1 - h) + z
    return show(3 * t - 2 - 3 * e + 12 * z == 15 * z - (6 - 3 * h) * e - 3 * h + 1)


@theorem
def the_fourth_moment_when_the_second_vanishes():
    e, z = unknown("eccentricity squared"), unknown("projection squared")
    t = 2 / 3 + e - 4 * z
    axial = 3 * t**2 / 8 + 9 * z * t / 2 + 3 * z**2
    mixed = t / 2 + z + 3 * z + 3 * (e * t + 2 * z) / 8 + 3 * e * z / 2 + 3 * e * z / 4
    full = 1 + 5 * e + 15 * e**2 / 8
    poly = 45 * e**2 + 180 * e * z + 60 * e - 1890 * z**2 - 285 * z - 7
    return show(6 * (35 * axial - 30 * mixed + 3 * full) == poly)


@theorem
def discriminant_obstruction():
    e, z = unknown("eccentricity squared"), unknown("projection squared")
    poly = 45 * e**2 + 180 * e * z + 60 * e - 1890 * z**2 - 285 * z - 7
    return show((90 * e + 180 * z + 60) ** 2 - 180 * poly == 18**2 * 5 * (230 * z**2 + 45 * z + 3))


@theorem
def between_two_conjugate_roots():
    h = unknown("squared cosine")
    z = (6 - 3 * h) / 15 + (3 * h - 1) / 15
    return show(45 + 180 * z + 60 - 1890 * z**2 - 285 * z - 7 == -147)


@theorem
def the_leading_coefficient_decreases():
    d = unknown("slope excess")
    t = 1 / 3 + d
    return show(45 + 180 * t - 1890 * t**2 == -105 - 1080 * d - 1890 * d**2)


@theorem
def the_primitive_in_the_current_frame():
    """Reduction of the constant added to P. Here x,z are fixed ellipse axes."""
    u, v, x, z, e = [unknown(s) for s in ("cos", "sin", "x", "z", "eccentricity")]
    first, second = u * x + v * z, -v * x + u * z
    h, g = e * u, -e * v
    return show(h * second - g * first == e * z * (u**2 + v**2))
