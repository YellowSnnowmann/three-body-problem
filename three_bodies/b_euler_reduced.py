"""Exact spatial launches in reduced Euler coordinates for note 153.

The coordinate reconstruction is joined by hand to the normalized geometry
of note 67. The local fate and precision joins are those of note 138, while
the reductions from the eight inputs to the spatial frame are joined by hand
in note 153. A ``None`` result means the fate is inconclusive. No external
sources are used.
"""

from fractions import Fraction as F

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


def _inputs(C, P, x, y, p, q, z, k):
    names = ("C", "P", "x", "y", "p", "q", "z", "k")
    return tuple(
        _fraction(value, name) for value, name in zip((C, P, x, y, p, q, z, k), names, strict=True)
    )


def launch(C, P, x, y, p, q, z, k):
    """Return exact ordered physical rows for eight rational inputs.

    Require positive common radius ``1/(1+C)`` and nonzero common transverse
    velocity ``j``. ``refine_rows`` later checks its local geometry
    domain when classifying these rows.
    """
    C, P, x, y, p, q, z, k = _inputs(C, P, x, y, p, q, z, k)
    denominator = 1 + C
    if denominator <= 0:
        raise ValueError("the common radius must be positive")
    r = 1 / denominator
    v = p - y
    t = q + x
    eta = SECOND_INERTIA / INERTIA
    j = (1 - eta * (x * t - y * v)) / r
    if not j:
        raise ValueError("the common transverse velocity must be nonzero")

    Z = eta * (y * k - z * t) / j
    K = (Z * P + eta * (z * v - x * k)) / r
    common_position = (r, F(0), Z)
    common_velocity = (P, j, K)
    shape_position = (x, y, z)
    shape_velocity = (v, t, k)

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


def classify(C, P, x, y, p, q, z, k):
    """Return the certified local fate, or ``None`` if refinement is open.

    Precision is the square of the largest numerator or denominator bit
    length among the eight normalized rational inputs. The geometric domain
    is checked by ``refine_rows``.
    """
    values = _inputs(C, P, x, y, p, q, z, k)
    bit_length = max(
        max(abs(value.numerator).bit_length(), value.denominator.bit_length()) for value in values
    )
    return refine_rows(launch(*values), bit_length**2)
