"""Exact velocity decomposition for equilateral starts, joined by hand to note 84 and note 166.

The mass-weighted projections onto dilation, rotation and the plane normal,
and the residual shape component, are the vector joins in note 84. No external
sources are used.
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


def _scale(a, factor):
    return tuple(factor * x for x in a)


def section(rows, gravity, floor):
    """Return ``(radius2, transverse2, radial2, tilt2, shape2)`` exactly.

    Rows are ``(mass, position, velocity)`` triples in three dimensions.
    The pair norm uses weights ``m_i*m_j / sum(m_i*m_j)``. Speeds are in the
    units of note 84, with squared scale ``floor / (gravity * total_mass)``.
    """
    if len(rows) != 3:
        raise ValueError("three spatial rows are required")
    masses, positions, velocities = [], [], []
    for row in rows:
        if len(row) != 3 or len(row[1]) != 3 or len(row[2]) != 3:
            raise ValueError("each row needs a mass and spatial position and velocity")
        mass = _fraction(row[0])
        if mass <= 0:
            raise ValueError("masses must be positive")
        masses.append(mass)
        positions.append(tuple(_fraction(value) for value in row[1]))
        velocities.append(tuple(_fraction(value) for value in row[2]))
    gravity, floor = _fraction(gravity), _fraction(floor)
    if gravity <= 0 or floor <= 0:
        raise ValueError("gravity and floor must be positive")

    pair_products = (masses[0] * masses[1], masses[0] * masses[2], masses[1] * masses[2])
    pair_sum = sum(pair_products)
    weights = tuple(value / pair_sum for value in pair_products)
    pairs = ((0, 1), (0, 2), (1, 2))
    q = tuple(_subtract(positions[j], positions[i]) for i, j in pairs)
    dv = tuple(_subtract(velocities[j], velocities[i]) for i, j in pairs)
    side2 = _dot(q[0], q[0])
    if side2 == 0 or any(_dot(edge, edge) != side2 for edge in q[1:]):
        raise ValueError("positions must form a nondegenerate equilateral triangle")

    normal = _cross(q[0], q[1])
    normal2 = _dot(normal, normal)
    if normal2 == 0:
        raise ValueError("positions must be noncollinear")

    def pair_norm(values):
        return sum(
            weight * _dot(value, value) for weight, value in zip(weights, values, strict=True)
        )

    radial_coefficient = (
        sum(weight * _dot(edge, speed) for weight, edge, speed in zip(weights, q, dv, strict=True))
        / side2
    )
    rotated_q = tuple(_cross(normal, edge) for edge in q)
    transverse_coefficient = sum(
        weight * _dot(edge, speed)
        for weight, edge, speed in zip(weights, rotated_q, dv, strict=True)
    ) / (normal2 * side2)
    if transverse_coefficient == 0:
        raise ValueError("normal spin must be nonzero")
    normal_velocity = tuple(_scale(normal, _dot(normal, speed) / normal2) for speed in dv)
    scale2 = floor / (gravity * sum(masses))
    radial2 = scale2 * radial_coefficient**2 * side2
    transverse2 = scale2 * transverse_coefficient**2 * normal2 * side2
    tilt2 = scale2 * pair_norm(normal_velocity)
    total_speed2 = scale2 * pair_norm(dv)
    shape2 = total_speed2 - radial2 - transverse2 - tilt2
    return side2 / floor**2, transverse2, radial2, tilt2, shape2
