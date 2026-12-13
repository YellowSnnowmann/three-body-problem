"""Exact initial Gram perturbations for the triangle flow in note 173.

The reduction from mass, energy and spin data to this Gram chart is a hand
join to note 173. All interval coordinates are directed and rational. No
outside source is used.
"""

from fractions import Fraction as F
from itertools import combinations

from b_clock_interval import Interval
from b_critical_energy import _fraction
from b_radical_sign import radical_sign


def _dot(left, right):
    return sum(a * b for a, b in zip(left, right, strict=True))


def _subtract(left, right):
    return tuple(a - b for a, b in zip(left, right, strict=True))


def _cross(left, right):
    if len(left) == 2:
        return left[0] * right[1] - left[1] * right[0]
    return (
        left[1] * right[2] - left[2] * right[1],
        left[2] * right[0] - left[0] * right[2],
        left[0] * right[1] - left[1] * right[0],
    )


def _zero(value):
    return value == 0 if isinstance(value, (int, F)) else not any(value)


def _prepare_rows(rows):
    try:
        rows = tuple(rows)
    except TypeError as error:
        raise TypeError("rows must contain three mass-position-velocity triples") from error
    if len(rows) != 3:
        raise ValueError("three bodies are required")
    dimensions = set()
    normalized = []
    for row in rows:
        if not isinstance(row, (tuple, list)) or len(row) != 3:
            raise ValueError("each row must contain mass, position, velocity")
        mass = _fraction(row[0])
        try:
            position, velocity = tuple(row[1]), tuple(row[2])
        except TypeError as error:
            raise TypeError("positions and velocities must be vectors") from error
        if len(position) not in (2, 3) or len(velocity) != len(position):
            raise ValueError("two- or three-dimensional matching vectors required")
        dimensions.add(len(position))
        normalized.append((mass, tuple(map(_fraction, position)), tuple(map(_fraction, velocity))))
    if len(dimensions) != 1:
        raise ValueError("all bodies must use the same dimension")
    return tuple(normalized), dimensions.pop()


def prepare(rows, gravity, floor, bits):
    """Validate a rational triangle launch and return masses and Gram offsets.

    Screen hits return ``None``. Inputs outside the mass or positive binding
    band raise ``ValueError``. The success result is ``(masses, x)`` where
    ``x`` contains the ten upper-triangular Gram entries minus the positive
    oriented equilateral base.
    """
    rows, dimension = _prepare_rows(rows)
    masses = tuple(row[0] for row in rows)
    positions = tuple(row[1] for row in rows)
    velocities = tuple(row[2] for row in rows)
    gravity, floor = _fraction(gravity), _fraction(floor)
    if min(*masses, gravity, floor) <= 0:
        raise ValueError("masses, gravity, and floor must be positive")
    if type(bits) is not int or bits < 0:
        raise ValueError("bits must be a nonnegative integer")

    total = sum(masses)
    pairs = tuple((i, j, masses[i] * masses[j]) for i, j in combinations(range(3), 2))
    pair_sum = sum(weight for _, _, weight in pairs)
    if 10 * min(weight for _, _, weight in pairs) < pair_sum or 5 * pair_sum < total**2:
        raise ValueError("outside the triangle mass band")

    speed_scale2 = floor / (gravity * total)
    delta = [(F(1), F(1))]
    inertia_numerator = F(0)
    for i, j, weight in pairs:
        displacement = _subtract(positions[j], positions[i])
        velocity = _subtract(velocities[j], velocities[i])
        distance2 = _dot(displacement, displacement)
        if distance2 < floor**2:
            return None
        inertia_numerator += weight * distance2
        delta.append((weight * speed_scale2 * _dot(velocity, velocity) / pair_sum, F(1)))
        delta.append((-2 * floor * weight / (pair_sum * distance2), distance2))

    if radical_sign(delta) <= 0:
        return None
    if radical_sign([*delta, (-F(1, 10**40), F(1))]) > 0:
        raise ValueError("outside the positive binding band")

    inertia = inertia_numerator / (pair_sum * floor**2)
    if radical_sign([(inertia - 1, F(1)), *((-5 * a, x) for a, x in delta)]) > 0:
        return None

    first = _subtract(positions[1], positions[0])
    second = _subtract(positions[2], positions[0])
    normal = _cross(first, second)
    if _zero(normal):
        return None

    centre_position = tuple(
        sum(mass * position[axis] for mass, position in zip(masses, positions, strict=True)) / total
        for axis in range(dimension)
    )
    centre_velocity = tuple(
        sum(mass * velocity[axis] for mass, velocity in zip(masses, velocities, strict=True))
        / total
        for axis in range(dimension)
    )
    angular = [F(0) for _ in range(3 if dimension == 3 else 1)]
    for mass, position, velocity in zip(masses, positions, velocities, strict=True):
        centered_position = _subtract(position, centre_position)
        centered_velocity = _subtract(velocity, centre_velocity)
        value = _cross(centered_position, centered_velocity)
        if dimension == 2:
            angular[0] += mass * value
        else:
            for axis, component in enumerate(value):
                angular[axis] += mass * component
    normal_spin = normal * angular[0] if dimension == 2 else _dot(normal, angular)
    if not normal_spin:
        return None
    if normal_spin < 0:
        rows = (rows[0], rows[2], rows[1])
        masses = tuple(row[0] for row in rows)
        positions = tuple(row[1] for row in rows)
        velocities = tuple(row[2] for row in rows)

    factor = (1 + inertia) / 2
    unit = factor * floor
    gm = gravity * total
    position_vectors = tuple(
        tuple(Interval(value / unit, bits) for value in _subtract(positions[index], positions[0]))
        for index in (1, 2)
    )
    velocity_scale = Interval(unit / gm, bits).root()
    velocity_vectors = tuple(
        tuple(velocity_scale * value for value in _subtract(velocities[index], velocities[0]))
        for index in (1, 2)
    )
    vectors = (*position_vectors, *velocity_vectors)
    gram = tuple(
        sum((vectors[i][axis] * vectors[j][axis] for axis in range(dimension)), Interval(0, bits))
        for i in range(4)
        for j in range(i, 4)
    )
    root3 = Interval(3, bits).root()
    half = Interval(F(1, 2), bits)
    zero, one = Interval(0, bits), Interval(1, bits)
    base = (one, half, zero, -root3 / 2, one, root3 / 2, zero, one, half, one)
    offsets = tuple(actual - expected for actual, expected in zip(gram, base, strict=True))
    return masses, offsets
