"""Exact canonical launch positions for note 77.

I read AGENTS.md and note 74. The canonical-coordinate formulas and their
joins to the binary dynamics are hand joins; this module expands the stated
formulas by finite exact Fourier-Taylor arithmetic.
"""

from fractions import Fraction as F

import b_launch_algebra as algebra


def _add(limit, *polynomials):
    return algebra.trim(algebra.add(*polynomials), limit)


def _scale(limit, polynomial, factor):
    return algebra.trim(algebra.scale(polynomial, factor), limit)


def _mul(limit, left, right):
    return algebra.mul(left, right, limit)


def _power(limit, polynomial, exponent):
    if type(exponent) is not int or exponent < 0:
        raise ValueError("series exponent must be a nonnegative integer")
    result = algebra.constant(1)
    factor = algebra.trim(polynomial, limit)
    while exponent:
        if exponent & 1:
            result = _mul(limit, result, factor)
        exponent >>= 1
        if exponent:
            factor = _mul(limit, factor, factor)
    return result


def _inverse(limit, polynomial, constant):
    """Invert a scalar-constant series whose remainder has positive weight."""
    if not constant:
        raise ZeroDivisionError("series constant must be nonzero")
    tail = _add(limit, polynomial, algebra.scale(algebra.constant(1), -constant))
    ratio = _scale(limit, tail, F(1, 1) / constant)
    result = algebra.constant(1)
    term = algebra.constant(1)
    for _order in range(1, limit // 6 + 1):
        term = _scale(limit, _mul(limit, term, ratio), -1)
        result = _add(limit, result, term)
    return _scale(limit, result, F(1, 1) / constant)


def _sqrt_one(limit, polynomial):
    """Expand the square root of a series with constant one."""
    tail = _add(limit, polynomial, algebra.constant(-1))
    result = algebra.constant(1)
    term = algebra.constant(1)
    coefficient = F(1)
    for order in range(1, limit // 6 + 1):
        term = _mul(limit, term, tail)
        coefficient *= F(3 - 2 * order, 2 * order)
        result = _add(limit, result, _scale(limit, term, coefficient))
    return result


def _sin_cos_zero(limit, angle):
    """Return sin(angle), cos(angle) when angle has positive weight."""
    square = _mul(limit, angle, angle)
    sine = algebra.trim(angle, limit)
    cosine = algebra.constant(1)
    sine_term = algebra.trim(angle, limit)
    cosine_term = algebra.constant(1)
    for order in range(1, limit // 6 + 1):
        sine_term = _scale(
            limit,
            _mul(limit, sine_term, square),
            F(-1, (2 * order) * (2 * order + 1)),
        )
        cosine_term = _scale(
            limit,
            _mul(limit, cosine_term, square),
            F(-1, (2 * order - 1) * (2 * order)),
        )
        sine = _add(limit, sine, sine_term)
        cosine = _add(limit, cosine, cosine_term)
    return sine, cosine


def _circle():
    positive = algebra.harmonic(1)
    negative = algebra.harmonic(-1)
    cosine = algebra.scale(algebra.add(positive, negative), F(1, 2))
    sine = algebra.scale(
        algebra.add(algebra.harmonic(-1, 1), algebra.scale(algebra.harmonic(1, 1), -1)),
        F(1, 2),
    )
    return cosine, sine


def _kepler_plane(limit, eccentricity):
    cosine_theta, sine_theta = _circle()
    ex, ey = eccentricity
    cosine_f, sine_f = cosine_theta, sine_theta
    for _ in range(limit // 6 + 2):
        anomaly = _add(
            limit,
            _scale(limit, _mul(limit, ey, cosine_f), -1),
            _mul(limit, ex, sine_f),
        )
        sine_anomaly, cosine_anomaly = _sin_cos_zero(limit, anomaly)
        cosine_f = _add(
            limit,
            _mul(limit, cosine_theta, cosine_anomaly),
            _scale(limit, _mul(limit, sine_theta, sine_anomaly), -1),
        )
        sine_f = _add(
            limit,
            _mul(limit, sine_theta, cosine_anomaly),
            _mul(limit, cosine_theta, sine_anomaly),
        )
    anomaly = _add(
        limit,
        _scale(limit, _mul(limit, ey, cosine_f), -1),
        _mul(limit, ex, sine_f),
    )
    return cosine_f, sine_f, anomaly


def _cross_with_tilt(limit, normal, vector):
    """Apply C v=(e3 cross n) cross v for a near-e3 unit normal."""
    nx, ny, _ = normal
    vx, vy, vz = vector
    return (
        _mul(limit, nx, vz),
        _mul(limit, ny, vz),
        _add(
            limit,
            _scale(limit, _mul(limit, ny, vy), -1),
            _scale(limit, _mul(limit, nx, vx), -1),
        ),
    )


def position(limit):
    """Return the three exact Fourier-Taylor position polynomials.

    The five variables are Lambda-1, x, y, z and t, in that order. Terms above
    the requested Taylor weight are discarded at every operation.
    """
    if type(limit) is not int or limit < 0:
        raise ValueError("weight limit must be a nonnegative integer")

    zero = algebra.constant(0)
    one = algebra.constant(1)
    lam = _add(limit, one, algebra.variable(0))
    ex0, ey0 = algebra.variable(1), algebra.variable(2)
    z, t = algebra.variable(3), algebra.variable(4)

    e_square = _add(
        limit,
        _mul(limit, ex0, ex0),
        _mul(limit, ey0, ey0),
    )
    inverse_lam = _inverse(limit, lam, 1)
    inverse_lam_square = _mul(limit, inverse_lam, inverse_lam)
    eccentric_scale = _sqrt_one(
        limit,
        _add(
            limit,
            inverse_lam,
            _scale(limit, _mul(limit, e_square, inverse_lam_square), F(-1, 4)),
        ),
    )
    eccentricity = (
        _mul(limit, ex0, eccentric_scale),
        _mul(limit, ey0, eccentric_scale),
    )
    ex, ey = eccentricity
    cosine_f, sine_f, anomaly = _kepler_plane(limit, eccentricity)
    je_dot_r = anomaly

    eccentricity_square = _add(
        limit,
        _mul(limit, ex, ex),
        _mul(limit, ey, ey),
    )
    kepler_root = _sqrt_one(limit, _add(limit, one, _scale(limit, eccentricity_square, -1)))
    correction_denominator = _inverse(limit, _add(limit, one, kepler_root), 2)
    along_je = _mul(limit, je_dot_r, correction_denominator)
    plane_x = _mul(
        limit,
        _power(limit, lam, 2),
        _add(limit, cosine_f, _scale(limit, ex, -1), _mul(limit, ey, along_je)),
    )
    plane_y = _mul(
        limit,
        _power(limit, lam, 2),
        _add(limit, sine_f, _scale(limit, ey, -1), _scale(limit, _mul(limit, ex, along_je), -1)),
    )

    radius_shape = _add(limit, _mul(limit, z, z), _mul(limit, t, t))
    g = _add(limit, lam, _scale(limit, e_square, F(-1, 2)))
    inverse_g = _inverse(limit, g, 1)
    inverse_g_square = _mul(limit, inverse_g, inverse_g)
    normal_scale = _sqrt_one(
        limit,
        _add(
            limit,
            inverse_g,
            _scale(limit, _mul(limit, radius_shape, inverse_g_square), F(-1, 4)),
        ),
    )
    normal = (
        _mul(limit, t, normal_scale),
        _scale(limit, _mul(limit, z, normal_scale), -1),
        _add(limit, one, _scale(limit, _mul(limit, radius_shape, inverse_g), F(-1, 2))),
    )

    plane = (plane_x, plane_y, zero)
    first_cross = _cross_with_tilt(limit, normal, plane)
    second_cross = _cross_with_tilt(limit, normal, first_cross)
    tilt_inverse = _inverse(limit, _add(limit, one, normal[2]), 2)
    return tuple(
        _add(
            limit,
            component,
            first,
            _mul(limit, second, tilt_inverse),
        )
        for component, first, second in zip(plane, first_cross, second_cross, strict=True)
    )
