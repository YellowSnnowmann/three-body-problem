"""Exact centered pair triples for the tilt conditions of note 170.

The weighted centering and the normal projections are hand joins to the
formulas in note 169. No external sources are used.
"""

from b_critical_energy import _fraction


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def _cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _subtract(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


def _center(values, weights):
    mean = sum(weight * value for weight, value in zip(weights, values, strict=True))
    return tuple(value - mean for value in values)


def triples(masses, positions, velocities, gm, floor):
    """Return centered gap squares, gap rates, normal speeds, and orientation.

    The three output triples use pair order 01, 02, 12. ``gm`` is ``G*M``;
    all inputs are exact integers or fractions, and all outputs are Fractions
    except for the orientation sign.
    """
    if len(masses) != 3 or len(positions) != 3 or len(velocities) != 3:
        raise ValueError("three masses, positions and velocities are required")
    masses = tuple(_fraction(mass) for mass in masses)
    if any(mass <= 0 for mass in masses):
        raise ValueError("masses must be positive")
    positions = tuple(tuple(_fraction(x) for x in point) for point in positions)
    velocities = tuple(tuple(_fraction(x) for x in speed) for speed in velocities)
    if any(len(point) != 3 for point in positions) or any(len(speed) != 3 for speed in velocities):
        raise ValueError("positions and velocities must be three-dimensional")
    gm, floor = _fraction(gm), _fraction(floor)
    if gm <= 0 or floor <= 0:
        raise ValueError("gm and floor must be positive")

    pairs = ((0, 1), (0, 2), (1, 2))
    products = tuple(masses[i] * masses[j] for i, j in pairs)
    product_sum = sum(products)
    weights = tuple(product / product_sum for product in products)
    q = tuple(_subtract(positions[j], positions[i]) for i, j in pairs)
    v = tuple(_subtract(velocities[j], velocities[i]) for i, j in pairs)
    normal = _cross(q[0], q[1])
    normal2 = _dot(normal, normal)
    if normal2 == 0:
        raise ValueError("positions must be noncollinear")

    gaps = tuple(_dot(edge, edge) / floor**2 for edge in q)
    raw_products = tuple(_dot(edge, speed) for edge, speed in zip(q, v, strict=True))
    normal_speeds = tuple(_dot(normal, speed) ** 2 / normal2 * floor / gm for speed in v)
    orientation_value = sum(
        weight * _dot(_cross(normal, edge), speed)
        for weight, edge, speed in zip(weights, q, v, strict=True)
    )
    orientation = (orientation_value > 0) - (orientation_value < 0)
    return (
        _center(gaps, weights),
        _center(raw_products, weights),
        _center(normal_speeds, weights),
        orientation,
    )
