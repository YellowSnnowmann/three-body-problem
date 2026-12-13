"""Exact direct launches in radial and shape coordinates for note 146.

The asymptotic separation estimate of note 146 and its connection to the
physical scaling of note 113 are hand joins. The certified local fate and
the choice of finite precision are hand joins to note 138. No outside
sources are used. A returned ``None`` means the fate remains inconclusive.
"""

from fractions import Fraction as F

from b_euler_phase import (
    LENGTH_SCALE,
    MASSES,
    SHAPE,
    VELOCITY_SCALE,
    XI,
    _fraction,
)
from b_euler_refine import refine_rows


def launch(x, y, u, w):
    """Return exact ordered physical rows from normalized ``(x,y,u,w)``."""
    x, y, u, w = (
        _fraction(value, name)
        for value, name in zip((x, y, u, w), ("x", "y", "u", "w"), strict=True)
    )
    if 1 + x <= 0:
        raise ValueError("the common radius must be positive")

    position = (1 / (1 + x), F(0))
    velocity = (y, 1 + x)
    shape_position = (F(0), F(0))
    shape_velocity = (u, w)
    rows = []
    for mass, xi, shape in zip(MASSES, XI, SHAPE, strict=True):
        body_position = tuple(
            (xi * common + shape * mode) / LENGTH_SCALE
            for common, mode in zip(position, shape_position, strict=True)
        )
        body_velocity = tuple(
            VELOCITY_SCALE * (xi * common + shape * mode)
            for common, mode in zip(velocity, shape_velocity, strict=True)
        )
        rows.append((mass, body_position, body_velocity))
    return tuple(rows)


def classify(x, y, u, w):
    """Return hit, escape, stay, or ``None`` for the exact planar launch.

    Refinement precision is the square of the largest numerator or
    denominator bit length among normalized ``x,y,u,w``. The geometric
    guard of note 138 raises ValueError outside the local domain.
    """
    values = tuple(
        _fraction(value, name)
        for value, name in zip((x, y, u, w), ("x", "y", "u", "w"), strict=True)
    )
    bits = max(
        max(abs(value.numerator).bit_length(), value.denominator.bit_length()) for value in values
    )
    return refine_rows(launch(*values), bits**2)
