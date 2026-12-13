"""Outward interval coordinates for planar triangle starts in note 161.

The mass-weighted complex decomposition is joined by hand to notes 158 and
160. Its relation to the convergent graph and clearance test is also a hand
join. This module computes coordinates only; it does not decide survival.
"""

from fractions import Fraction as F

from b_clock_interval import Interval


def _fraction(value, name):
    if type(value) not in (int, F):
        raise TypeError(f"{name} must be an integer or Fraction")
    return F(value)


def _complex_sub(left, right):
    return left[0] - right[0], left[1] - right[1]


def _complex_mul(left, right):
    return (
        left[0] * right[0] - left[1] * right[1],
        left[0] * right[1] + left[1] * right[0],
    )


def _complex_conjugate(value):
    return value[0], -value[1]


def _complex_norm2(value):
    return value[0].square() + value[1].square()


def _complex_divide(numerator, denominator):
    norm = _complex_norm2(denominator)
    return (
        (numerator[0] * denominator[0] + numerator[1] * denominator[1]) / norm,
        (numerator[1] * denominator[0] - numerator[0] * denominator[1]) / norm,
    )


def _divide_by_real(value, denominator):
    return value[0] / denominator, value[1] / denominator


def _dot(left, right):
    return left[0] * right[0] + left[1] * right[1]


def _cross(left, right):
    return left[0] * right[1] - left[1] * right[0]


def _project(weights, basis_vectors, vectors):
    bits = vectors[0][0].bits
    real, imaginary = Interval(0, bits), Interval(0, bits)
    for weight, basis_vector, vector in zip(weights, basis_vectors, vectors, strict=True):
        term = _complex_mul(_complex_conjugate(basis_vector), vector)
        real = real + weight * term[0]
        imaginary = imaginary + weight * term[1]
    return real, imaginary


def basis(masses, orientation, bits):
    """Return pair weights and orthonormal complex shape vectors.

    ``masses`` has three exact rational entries and ``orientation`` is +1 or
    -1. Values in the complex vectors are outward intervals at ``bits``.
    """
    try:
        masses = tuple(_fraction(value, "mass") for value in masses)
    except TypeError as error:
        raise TypeError("masses must contain three exact rationals") from error
    if len(masses) != 3:
        raise ValueError("three masses are required")
    if type(orientation) is not int or orientation not in (-1, 1):
        raise ValueError("orientation must be -1 or 1")
    if type(bits) is not int or bits < 0:
        raise ValueError("bits must be a nonnegative integer")

    products = (masses[0] * masses[1], masses[0] * masses[2], masses[1] * masses[2])
    total = sum(products)
    weights = tuple(product / total for product in products)

    zero, one = Interval(0, bits), Interval(1, bits)
    half = Interval(F(1, 2), bits)
    imaginary = Interval(3, bits).root() * (F(orientation, 2))
    xi = (
        (one, zero),
        (half, imaginary),
        (-half, imaginary),
    )

    companion = ((F(0), F(0)), (F(1), F(0)), (F(1), F(0)))
    overlap = (zero, zero)
    for weight, vector, value in zip(weights, xi, companion, strict=True):
        term = _complex_mul(
            _complex_conjugate(vector), (Interval(value[0], bits), Interval(value[1], bits))
        )
        overlap = overlap[0] + weight * term[0], overlap[1] + weight * term[1]

    norm2 = Interval(0, bits)
    for weight, value in zip(weights, companion, strict=True):
        norm2 = norm2 + weight * (value[0] ** 2 + value[1] ** 2)
    norm2 = norm2 - _complex_norm2(overlap)
    length = norm2.root()
    eta = tuple(
        _divide_by_real(
            _complex_sub(
                (Interval(value[0], bits), Interval(value[1], bits)),
                _complex_mul(overlap, vector),
            ),
            length,
        )
        for value, vector in zip(companion, xi, strict=True)
    )
    return weights, xi, eta


def coordinates(rows, gravity, floor, bits):
    """Return ``(orientation,h,X,Y,w,p)`` for exact planar mass-position-velocity rows.

    Positions are scaled by ``1/floor`` and velocities by
    ``sqrt(floor/(gravity*total_mass))``. Spin is made positive by reflecting
    the second coordinate when needed. No mass or binding-band checks occur
    here; the caller is responsible for those domains.
    """
    try:
        rows = tuple(rows)
    except TypeError as error:
        raise TypeError("rows must contain three mass-position-velocity triples") from error
    if len(rows) != 3:
        raise ValueError("three planar rows are required")
    normalized = []
    for row in rows:
        if len(row) != 3 or len(row[1]) != 2 or len(row[2]) != 2:
            raise ValueError("each row needs a mass and planar position and velocity")
        normalized.append(
            (
                _fraction(row[0], "mass"),
                tuple(_fraction(value, "position") for value in row[1]),
                tuple(_fraction(value, "velocity") for value in row[2]),
            )
        )
    gravity, floor = _fraction(gravity, "gravity"), _fraction(floor, "floor")
    if type(bits) is not int or bits < 0:
        raise ValueError("bits must be a nonnegative integer")

    pair_spin = sum(
        normalized[i][0]
        * normalized[j][0]
        * _cross(
            (normalized[j][1][0] - normalized[i][1][0], normalized[j][1][1] - normalized[i][1][1]),
            (normalized[j][2][0] - normalized[i][2][0], normalized[j][2][1] - normalized[i][2][1]),
        )
        for i, j in ((0, 1), (0, 2), (1, 2))
    )
    if not pair_spin:
        raise ValueError("nonzero spin is required")
    reflect = -1 if pair_spin < 0 else 1
    total_mass = sum(mass for mass, _, _ in normalized)
    speed_scale2 = floor / (gravity * total_mass)

    position_pairs = tuple(
        (
            Interval((normalized[j][1][0] - normalized[i][1][0]) / floor, bits),
            Interval(
                reflect * (normalized[j][1][1] - normalized[i][1][1]) / floor,
                bits,
            ),
        )
        for i, j in ((0, 1), (0, 2), (1, 2))
    )

    def scaled_component(value):
        magnitude = Interval(value**2 * speed_scale2, bits).root()
        return magnitude if value >= 0 else -magnitude

    velocity_pairs = tuple(
        (
            scaled_component(normalized[j][2][0] - normalized[i][2][0]),
            reflect * scaled_component(normalized[j][2][1] - normalized[i][2][1]),
        )
        for i, j in ((0, 1), (0, 2), (1, 2))
    )

    area = reflect * _cross(
        (
            normalized[1][1][0] - normalized[0][1][0],
            normalized[1][1][1] - normalized[0][1][1],
        ),
        (
            normalized[2][1][0] - normalized[0][1][0],
            normalized[2][1][1] - normalized[0][1][1],
        ),
    )
    if not area:
        raise ValueError("noncollinear positions are required")
    orientation = 1 if area > 0 else -1

    masses = tuple(mass for mass, _, _ in normalized)
    weights, xi, eta = basis(masses, orientation, bits)
    Z = _project(weights, xi, position_pairs)
    W = _project(weights, eta, position_pairs)
    Zdot = _project(weights, xi, velocity_pairs)
    Wdot = _project(weights, eta, velocity_pairs)

    r = _complex_norm2(Z).root()
    h = _cross(Z, Zdot)
    radial = _dot(Z, Zdot) / r
    X = h.square() / r - 1
    Y = h * radial
    shape = _complex_divide(W, Z)
    shape_rate = _complex_divide(_complex_sub(Wdot, _complex_mul(Zdot, shape)), Z)
    factor = r.square() / h
    p = (shape_rate[0] * factor, shape_rate[1] * factor)
    return orientation, h, X, Y, shape, p
