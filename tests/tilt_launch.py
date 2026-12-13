"""Exact mixed-cancellation launch fixture; its construction joins by hand to note 170."""

import sys
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

from b_tilt_angle import rate_geometry
from b_tilt_shift import turn_coefficient


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def _cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _add(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def _scale(a, scalar):
    return tuple(scalar * x for x in a)


def launch(masses=(1, 2, 3), scale=F(1, 10**43), tilt=None, heights=(1, 0), rate_factor=1):
    """Return exact rows, gravity and floor for the note-170 cancellation family."""
    masses = tuple(map(F, masses))
    scale = F(scale)
    tilt = scale**2 if tilt is None else F(tilt)
    heights = tuple(map(F, heights))
    rate_factor = F(rate_factor)
    if len(masses) != 3 or len(heights) != 2 or any(mass <= 0 for mass in masses):
        raise ValueError("three positive masses and two heights are required")
    if scale <= 0 or tilt <= 0 or rate_factor == 0:
        raise ValueError("scale and tilt must be positive and rate_factor nonzero")

    denominator = scale.denominator**6
    floor = F(isqrt(2 * denominator**2), denominator * (1 + scale))
    gm = F(12, 1) / floor
    gravity = gm / sum(masses)

    inner, apply_b, _, rho2 = rate_geometry(masses)
    heights2 = (heights[0] ** 2, heights[1] ** 2, (heights[1] - heights[0]) ** 2)
    mean_height = inner(heights2, (1, 1, 1))
    centered_heights = tuple(value - mean_height for value in heights2)
    coefficient = 3 * (rho2 + 12) / (2 * rho2)
    forcing = tuple(
        -9 * (value - image) / (rho2 * coefficient)
        for value, image in zip(centered_heights, apply_b(centered_heights), strict=True)
    )
    a = (forcing[0] - forcing[1]) / 6
    b = (forcing[1] - forcing[2]) / 6
    x = (1, 1, 0)
    y = (1, 0, 1)
    p1 = _add(_scale(x, a), _scale(y, b))
    p2 = _add(_scale(x, a + b), _scale(y, -a))
    q1 = _add(x, _scale(p1, tilt**2))
    q2 = _add(y, _scale(p2, tilt**2))
    deformation = tuple(tilt**2 * value / floor**2 for value in forcing)
    target_input = tuple(
        9 * value / rho2 - correction
        for value, correction in zip(apply_b(deformation), deformation, strict=True)
    )
    targets = tuple(rate_factor * 6 * value for value in turn_coefficient(masses, target_input, 1))

    # Solve Q_i dot c_j = S_ij in the q1,q2 Gram basis.
    gram00, gram01, gram11 = _dot(q1, q1), _dot(q1, q2), _dot(q2, q2)
    determinant = gram00 * gram11 - gram01**2
    if determinant == 0:
        raise ValueError("the two shape directions must be independent")
    cross_target = (targets[0] + targets[1] - targets[2]) / 2

    def solve_column(first, second):
        return (
            (gram11 * first - gram01 * second) / determinant,
            (gram00 * second - gram01 * first) / determinant,
        )

    coefficients1 = solve_column(targets[0], cross_target)
    coefficients2 = solve_column(cross_target, targets[1])
    correction1 = _add(_scale(q1, coefficients1[0]), _scale(q2, coefficients1[1]))
    correction2 = _add(_scale(q1, coefficients2[0]), _scale(q2, coefficients2[1]))

    normal = (1, -1, -1)
    velocities = (
        (F(0), F(0), F(0)),
        _add(
            _add(
                _scale(_cross(normal, q1), 1 + scale / 2),
                _scale(normal, 2 * tilt * heights[0] / floor**2),
            ),
            correction1,
        ),
        _add(
            _add(
                _scale(_cross(normal, q2), 1 + scale / 2),
                _scale(normal, 2 * tilt * heights[1] / floor**2),
            ),
            correction2,
        ),
    )
    positions = ((F(0), F(0), F(0)), q1, q2)
    rows = tuple(
        (mass, position, velocity)
        for mass, position, velocity in zip(masses, positions, velocities, strict=True)
    )
    return rows, gravity, floor
