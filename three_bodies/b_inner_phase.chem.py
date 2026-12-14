"""Scalar identities for the phase enclosure of note 50.

Derivation of the vector equations, the choice of argument, integration,
force bounds and connection to the stored boxes are hand joins. I read
the scalar work estimates in b_transit and used no external papers.
"""

from chemlean import *


def _state():
    m, r, g = [unknown(name, above=0) for name in ("pair mass", "radius", "Kepler speed")]
    p = unknown("q dot u")
    x, z = 1 - r * g**2 / m, p * g / m
    return m, r, g, p, x, z


@theorem
def the_coordinates_have_length_eccentricity():
    m, r, g, p, x, z = _state()
    speed2 = 2 * m / r - g**2
    spin2 = r**2 * speed2 - p**2
    return show(x**2 + z**2 == 1 - spin2 * g**2 / m**2)


@theorem
def kepler_rotation_plus_two_tidal_terms():
    m, r, g, p, x, z = _state()
    work, radial = unknown("u dot U"), unknown("q dot U")
    rates = [(r, p / r), (g, -work / g), (p, m / r - g**2 + radial)]
    return show(change(x, rates) == -g * z / r + 2 * r * work / m) and show(
        change(z, rates) == g * x / r + (g * radial - p * work / g) / m
    )


@theorem
def the_unforced_mean_anomaly_rate():
    m, r, g, _, x, _ = _state()
    return show(g / r - g * x / r == g**3 / m) and show(
        change(g**3 / m, [(g, -1 / g)]) == -3 * g / m
    )


@theorem
def the_forcing_costs_at_most_two_after_scaling():
    """The residual is nonnegative for |x| <= 1, s² + t² = 1."""
    x, s, t, u, v = [unknown(name) for name in ("x", "cos", "sin", "parallel", "normal")]
    dx2 = 4 * (1 - x**2) * u**2
    dz = -2 * x * s * u + (1 - x) * t * v
    residue = (2 * x * t * u + (1 - x) * s * v) ** 2 + (4 - (1 - x) ** 2) * v**2
    defect = (1 - s**2 - t**2) * (4 * x**2 * u**2 + (1 - x) ** 2 * v**2)
    return show(4 * (u**2 + v**2) - dx2 - dz**2 == residue + defect)


@theorem
def the_integral_to_the_turn_has_a_uniform_bound():
    """Put y² = 1/R - 1/M, w = 1/M and z = S/M."""
    y, w, z = unknown("y"), unknown("w"), unknown("z")
    return show(change(y**3 / 3 + w * y, [(y, 1)]) == y**2 + w) and show(
        2 - (1 - z) * (1 + 2 * z) ** 2 == (1 + z) * (1 - 2 * z) ** 2
    )
