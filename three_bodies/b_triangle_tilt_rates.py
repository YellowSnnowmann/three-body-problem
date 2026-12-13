"""Exact pair weights and rate data for tilted equilateral starts, note 167.

The weighted projections and the separation of plane rates from normal tilt
are joined by hand to note 167 and the section decomposition in note 84. No
external sources are used.
"""

from b_critical_energy import _fraction
from b_triangle_tilt import _cross, _dot, _subtract, section


def rates(rows, gravity, floor):
    """Return orientation, normalized tilt weights, rate squares, and signs.

    All values are exact Fractions except the orientation and rate signs.
    Pair order is 10, 20, 21 (indices 01, 02, 12).
    """
    _, _, _, tilt2, _ = section(rows, gravity, floor)
    if tilt2 <= 0:
        raise ValueError("positive tilt is required")

    masses = tuple(_fraction(row[0]) for row in rows)
    positions = tuple(tuple(_fraction(x) for x in row[1]) for row in rows)
    velocities = tuple(tuple(_fraction(x) for x in row[2]) for row in rows)
    gravity, floor = _fraction(gravity), _fraction(floor)
    pairs = ((0, 1), (0, 2), (1, 2))
    products = tuple(masses[i] * masses[j] for i, j in pairs)
    product_sum = sum(products)
    weights = tuple(product / product_sum for product in products)
    q = tuple(_subtract(positions[j], positions[i]) for i, j in pairs)
    dv = tuple(_subtract(velocities[j], velocities[i]) for i, j in pairs)
    normal = _cross(q[0], q[1])
    normal2 = _dot(normal, normal)
    scale2 = floor / (gravity * sum(masses))

    spin = sum(
        weight * _dot(_cross(normal, edge), speed)
        for weight, edge, speed in zip(weights, q, dv, strict=True)
    )
    orientation = (spin > 0) - (spin < 0)
    tilt_weights = tuple(scale2 * _dot(normal, speed) ** 2 / normal2 / tilt2 for speed in dv)

    rate_numerators = tuple(_dot(edge, speed) / floor for edge, speed in zip(q, dv, strict=True))
    mean = sum(weight * value for weight, value in zip(weights, rate_numerators, strict=True))
    centered = tuple(value - mean for value in rate_numerators)
    side2 = _dot(q[0], q[0]) / floor**2
    rate_squares = tuple(scale2 * value**2 / (side2 * tilt2**2) for value in centered)
    signs = tuple((value > 0) - (value < 0) for value in centered)
    return orientation, tilt_weights, rate_squares, signs
