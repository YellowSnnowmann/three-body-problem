"""Scalar polynomial identities for the grazing end in note 91.

The links to the dynamics and squared direction cosines are hand joins to note 91.
No outside source is used.
"""

from chemlean import *


@theorem
def grazing_integral_identity():
    e = unknown("e")
    integral = (1 + e**2) * (1 - 1 / 2) / 2 - e * (1 + e / 2) - e * (1 + 3 * e / 8) / 3
    return show(integral == (6 - 32 * e - 9 * e**2) / 24)


@theorem
def grazing_H_identity():
    e, x, y = [unknown(name) for name in ("e", "x", "y")]
    integral = (6 - 32 * e - 9 * e**2) / 24
    H = 6 * (1 - e**2) * (y - x) * integral - (1 - e) ** 2 * (
        (3 * x - 1) * (1 / 2 + 2 * e**2 - (1 - e) ** 2) + (3 * y - 1) * (1 - e**2) / 2
    )
    return show(
        e
        * (1 - e)
        / 4
        * (2 * (1 - e) * (e + 4) + (21 * e**2 + 53 * e - 4) * x - 5 * (1 + e) * (3 * e + 4) * y)
        == H
    )


@theorem
def grazing_H_radial_specialization():
    e = unknown("e")
    integral = (6 - 32 * e - 9 * e**2) / 24
    H = 6 * (1 - e**2) * (0 - 1) * integral - (1 - e) ** 2 * (
        (3 * 1 - 1) * (1 / 2 + 2 * e**2 - (1 - e) ** 2) + (3 * 0 - 1) * (1 - e**2) / 2
    )
    return show(e * (1 - e) * (19 * e**2 + 47 * e + 4) / 4 == H)


@theorem
def grazing_H_transverse_specialization():
    e = unknown("e")
    integral = (6 - 32 * e - 9 * e**2) / 24
    H = 6 * (1 - e**2) * (1 - 0) * integral - (1 - e) ** 2 * (
        (3 * 0 - 1) * (1 / 2 + 2 * e**2 - (1 - e) ** 2) + (3 * 1 - 1) * (1 - e**2) / 2
    )
    return show(-e * (1 - e) * (17 * e**2 + 41 * e + 12) / 4 == H)


@theorem
def grazing_positive_factor_identity():
    e, mu = unknown("e"), unknown("mu")
    return show(
        17 * e**2 + 41 * e + 12 - 20 * mu * e * (1 + e)
        == (1 - mu) * 20 * e * (1 + e) + 12 + 18 * e + 3 * e * (1 - e)
    )
