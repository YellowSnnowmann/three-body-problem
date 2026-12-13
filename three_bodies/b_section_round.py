"""Exact rational rounding on the outer section.

Joins to note 142 are by reading: the Jacobi state conventions, the meaning of
L, and the section's physical interpretation. This module enforces algebraic
constraints only; it contains no physical proof. No outside source is used.
"""

from fractions import Fraction
from typing import TypeAlias

Scalar: TypeAlias = int | Fraction
Vector: TypeAlias = tuple[Fraction, Fraction, Fraction]


def _rational(value: object, name: str) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise TypeError(f"{name} must be an int or Fraction")
    return Fraction(value)


def _vector(value: object, name: str) -> Vector:
    if not isinstance(value, (tuple, list)) or len(value) != 3:
        raise ValueError(f"{name} must have three components")
    return _rational(value[0], name), _rational(value[1], name), _rational(value[2], name)


def _round_mesh(value: Fraction, denominator: int) -> Fraction:
    scaled = value * denominator
    integer = (2 * scaled.numerator + scaled.denominator) // (2 * scaled.denominator)
    return Fraction(integer, denominator)


def _dot(a: Vector, b: Vector) -> Fraction:
    return sum((x * y for x, y in zip(a, b, strict=True)), Fraction())


def _cross(a: Vector, b: Vector) -> Vector:
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _unit_mesh(direction: Vector, denominator: int) -> Vector:
    axis = max(range(3), key=lambda i: abs(direction[i]))
    if direction[axis] == 0:
        raise ValueError("N must be nonzero")
    sign = 1 if direction[axis] > 0 else -1
    # Stereographic coordinates from the antipodal pole, then mesh rounding.
    divisor = 1 + abs(direction[axis])
    params = [_round_mesh(direction[i] / divisor, denominator) for i in range(3) if i != axis]
    a, b = params
    norm = 1 + a * a + b * b
    result = [Fraction() for _ in range(3)]
    result[axis] = sign * (1 - a * a - b * b) / norm
    other = [i for i in range(3) if i != axis]
    result[other[0]] = 2 * a / norm
    result[other[1]] = 2 * b / norm
    return result[0], result[1], result[2]


def round_section(
    n: Scalar,
    f: Scalar,
    S: Scalar,
    L: object,
    q: object,
    u: object,
    N: object,
    v: Scalar,
    Q: int,
) -> tuple[Vector, Vector, Vector, Vector]:
    """Use mesh 1/Q and an exact correction to preserve L on |Y|=S.

    N approximates a unit vector. Closeness also requires a consistent
    target and a nonradial binary. A coarse mesh may erase the pivot.
    """
    n_value = _rational(n, "n")
    f_value = _rational(f, "f")
    radius = _rational(S, "S")
    radial_speed = _rational(v, "v")
    angular_momentum = _vector(L, "L")
    q_value = _vector(q, "q")
    u_value = _vector(u, "u")
    direction = _vector(N, "N")
    if n_value <= 0 or f_value <= 0 or radius <= 0:
        raise ValueError("n, f, and S must be positive")
    if isinstance(Q, bool) or not isinstance(Q, int) or Q <= 0:
        raise ValueError("Q must be a positive integer")

    new_direction = _unit_mesh(direction, Q)
    new_q = [_round_mesh(value, Q) for value in q_value]
    new_u = [_round_mesh(value, Q) for value in u_value]

    # Correct one rounded component by solving the linear constraint exactly.
    coefficients = [n_value * component for component in _cross(tuple(new_u), new_direction)] + [
        n_value * component for component in _cross(new_direction, tuple(new_q))
    ]
    index = max(range(6), key=lambda i: abs(coefficients[i]))
    coefficient = coefficients[index]
    if coefficient == 0:
        raise ValueError("cannot adjust q or u: all constraint coefficients are zero")
    current = n_value * _dot(_cross(tuple(new_q), tuple(new_u)), new_direction)
    target = _dot(angular_momentum, new_direction)
    values = new_q + new_u
    values[index] += (target - current) / coefficient
    new_q, new_u = values[:3], values[3:]
    q_cross_u = _cross(tuple(new_q), tuple(new_u))

    q_result: Vector = (new_q[0], new_q[1], new_q[2])
    u_result: Vector = (new_u[0], new_u[1], new_u[2])
    y_result: Vector = tuple(radius * component for component in new_direction)
    h = tuple((angular_momentum[i] - n_value * q_cross_u[i]) / f_value for i in range(3))
    h_cross = _cross(h, new_direction)
    velocity = tuple(radial_speed * new_direction[i] + h_cross[i] / radius for i in range(3))
    return q_result, u_result, y_result, velocity
