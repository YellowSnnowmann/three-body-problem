"""Exact scale and Euclidean invariants for Euler-chart input rows.

I read notes 67 and 68 and the input normalization in b_euler_cone. The
identification of these Gram data with the geometric invariants used in note
69 is a hand join; this module only computes the stated rational formulas.
"""

from dataclasses import dataclass
from fractions import Fraction as F

from b_euler_cone import (
    INERTIA,
    SHAPE_INERTIA,
    _coordinates,
    _cross,
    _dot,
    _input,
    _square,
)


@dataclass(frozen=True)
class Signature:
    """Normalized Gram data for common and shape position and velocity."""

    position_gram: tuple[F, F, F]
    velocity_gram: tuple[F, F, F]
    mixed_signed_squares: tuple[F, F, F, F]
    gap_12_squared: F
    difference_area_squared: F


def signature(rows):
    """Return exact normalized invariants for planar or spatial Euler rows.

    Rows have the masses and physical position/velocity tuples accepted by
    ``b_euler_cone._input``. Floats are rejected by that input checker.
    """
    data = _input(rows)
    positions = [position for _, position, _ in data]
    velocities = [velocity for _, _, velocity in data]
    common_position, shape_position = _coordinates(positions)
    common_velocity, shape_velocity = _coordinates(velocities)
    vectors = (common_position, shape_position, common_velocity, shape_velocity)

    eta = SHAPE_INERTIA / INERTIA
    axis = tuple(
        a + eta * b
        for a, b in zip(
            _cross(common_position, common_velocity),
            _cross(shape_position, shape_velocity),
            strict=True,
        )
    )
    spin_squared = _square(axis)
    if spin_squared == 0:
        raise ValueError("nonzero spin required")

    first, second, third, fourth = vectors
    position_gram = (
        _dot(first, first) / spin_squared**2,
        _dot(first, second) / spin_squared**2,
        _dot(second, second) / spin_squared**2,
    )
    velocity_gram = (
        _dot(third, third) * spin_squared,
        _dot(third, fourth) * spin_squared,
        _dot(fourth, fourth) * spin_squared,
    )

    def signed_square(value):
        return (1 if value > 0 else -1 if value < 0 else 0) * value**2 / spin_squared

    mixed = tuple(
        signed_square(_dot(position, velocity))
        for position in (first, second)
        for velocity in (third, fourth)
    )

    gap = tuple(a - b for a, b in zip(positions[1], positions[2], strict=True))
    first_difference = tuple(a - b for a, b in zip(positions[1], positions[0], strict=True))
    second_difference = tuple(a - b for a, b in zip(positions[2], positions[0], strict=True))
    area_vector = _cross(first_difference, second_difference)
    gap_squared = _square(gap) / spin_squared**2
    area_squared = _square(area_vector) / spin_squared**4
    return Signature(position_gram, velocity_gram, mixed, gap_squared, area_squared)
