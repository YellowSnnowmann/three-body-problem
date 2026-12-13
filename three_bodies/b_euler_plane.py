"""Exact launches in rational planes of the Euler shape coordinates.

The degree test uses the unique quadratic subfield argument in note 147.
Its proof and the joins from the rotating launch coordinates to the physical
three-body rows are by hand. ``classify`` inherits the local domain and fate
joins of note 138 through ``refine_rows``. No external sources were used.
"""

from fractions import Fraction as F

from b_euler_jet import _row
from b_euler_phase import (
    INERTIA,
    LENGTH_SCALE,
    MASSES,
    SECOND_INERTIA,
    SHAPE,
    VELOCITY_SCALE,
    XI,
    _fraction,
)
from b_euler_refine import refine_rows


def _vector(values, name):
    if not isinstance(values, (tuple, list)) or len(values) != 4:
        raise ValueError(f"{name} must have four rational entries")
    if any(type(value) not in (int, F) for value in values):
        raise TypeError(f"{name} must have exact rational entries")
    return tuple(F(value) for value in values)


def _inputs(x, y, u, w, a, b):
    scalars = tuple(
        _fraction(value, name)
        for value, name in zip((x, y, u, w), ("x", "y", "u", "w"), strict=True)
    )
    return (*scalars, _vector(a, "a"), _vector(b, "b"))


def degree_four(a, b):
    """Whether ``-l(b)/l(a)`` has degree four in the Euler quartic field.

    The inputs are rational four-vectors. A zero denominator vector returns
    ``False``. Other vectors are tested by the odd coefficients of the exact
    field ratio.
    """
    a = _vector(a, "a")
    b = _vector(b, "b")
    if not any(a):
        return False
    denominator = _row(a)
    if not denominator:
        raise ValueError("the growing projection of a must be nonzero")
    ratio = -_row(b) / denominator
    return bool(ratio.coeffs[1] or ratio.coeffs[3])


def launch(x, y, u, w, a, b):
    """Return exact physical rows from normalized values and plane ``(a,b)``.

    The basis vectors give ``u*a+w*b=(r,s,p,q)`` in rotating coordinates.
    Require positive common radius ``1/(1+x)``. Plane dependence is allowed.
    """
    x, y, u, w, a, b = _inputs(x, y, u, w, a, b)
    if 1 + x <= 0:
        raise ValueError("the common radius must be positive")

    r, s, p, q = (u * first + w * second for first, second in zip(a, b, strict=True))
    common_position = (1 / (1 + x), F(0))
    shape_position = (r, s)
    shape_velocity = (p - s, q + r)
    eta = SECOND_INERTIA / INERTIA
    angular = (1 - eta * (r * (q + r) - s * (p - s))) * (1 + x)
    common_velocity = (y, angular)

    rows = []
    for mass, xi, coefficient in zip(MASSES, XI, SHAPE, strict=True):
        position = tuple(
            (xi * common + coefficient * deviation) / LENGTH_SCALE
            for common, deviation in zip(common_position, shape_position, strict=True)
        )
        velocity = tuple(
            VELOCITY_SCALE * (xi * common + coefficient * deviation)
            for common, deviation in zip(common_velocity, shape_velocity, strict=True)
        )
        rows.append((mass, position, velocity))
    return tuple(rows)


def classify(x, y, u, w, a, b):
    """Return the exact local fate or ``None`` for this rational plane launch.

    The precision is the square of the largest numerator or denominator bit
    length among all normalized inputs, including both plane vectors. The
    local geometry and refinement assumptions are those checked by
    ``refine_rows``. Exceptional planes are still tested directly.
    """
    values = _inputs(x, y, u, w, a, b)
    bit_length = max(
        max(abs(value.numerator).bit_length(), value.denominator.bit_length())
        for value in (*values[:4], *values[4], *values[5])
    )
    return refine_rows(launch(*values), bit_length**2)
