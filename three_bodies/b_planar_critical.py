"""Exact planar critical-energy starts outside the degree-four arc, note 70.

I read note 67 and the coordinate and arc checks in b_euler_cone and
b_euler_arc. The rational triangle construction, spin and energy identities,
and the link from the area invariant to arc exclusion are hand joins. No
papers are used.
"""

from fractions import Fraction as F
from math import isqrt

from b_euler_cone import INERTIA, SHAPE_INERTIA, _coordinates
from b_euler_exit import MASSES, _vectors
from b_euler_twins import _two_squares

_CASES = {
    1: (-1, 2, 44, 38367, 89, 2271847665701117, 3, 2175747, 67371815, 1),
    -1: (1, 1, 45, 49021, 91, 55410918675637, 7, 451535, 10517507, -1),
}


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def _add(a, b):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def _scale(c, a):
    return tuple(c * x for x in a)


def _length(a):
    square = _dot(a, a)
    numerator, denominator = isqrt(square.numerator), isqrt(square.denominator)
    if numerator**2 != square.numerator or denominator**2 != square.denominator:
        raise ArithmeticError("triangle side is not rational")
    return F(numerator, denominator)


def planar_critical(sign):
    """Return an exact planar critical-energy witness for sign ±1.

    The returned rows use the repository's physical scaling: divide positions
    by 484 and multiply velocities by 22. The positive sign is classified as
    escape and the negative sign as hit by the arc test.
    """
    if type(sign) is not int or sign not in (-1, 1):
        raise ValueError("sign must be -1 or 1")
    sig, j, h, n, e0, rest, base, x2, y2, direction = _CASES[sign]
    inertia, shape_inertia = INERTIA, SHAPE_INERTIA
    eta = shape_inertia / inertia
    u = F(1, 10**46)
    v = (3 + sig * F(j, 10**43)) * u
    triangle = (
        (F(0), F(0)),
        (F(1), F(0)),
        (
            v * (1 - u * u) / ((v - u) * (1 + u * v)),
            2 * u * v / ((v - u) * (1 + u * v)),
        ),
    )
    x, w = _vectors()
    common, shape = _coordinates(triangle)
    moment = _dot(common, common) + eta * _dot(shape, shape)
    potential = sum(
        MASSES[i]
        * MASSES[jj]
        / _length(
            (
                triangle[i][0] - triangle[jj][0],
                triangle[i][1] - triangle[jj][1],
            )
        )
        for i in range(3)
        for jj in range(i + 1, 3)
    )
    target = (potential / inertia) ** 2 - 1 / moment
    target /= eta * moment
    denominator = target.denominator
    integer = target.numerator * denominator

    # p = eta.numerator * 2**h * n / denominator.
    p_numerator = eta.numerator * (1 << h) * n
    correction = eta.numerator * eta.denominator * ((1 << h) * n) ** 2
    remainder = integer - correction
    two_power = 1 << e0
    modulus, residue = divmod(remainder, two_power * rest)
    if residue:
        raise ArithmeticError("the recorded critical-energy factorization failed")

    a, b = _two_squares(modulus, base)
    if x2 * x2 + y2 * y2 != 2 * rest:
        raise ArithmeticError("the recorded two-square factorization failed")
    t = F((x2 * a - y2 * b) * (1 << (e0 // 2)), denominator)
    k = F((x2 * b + y2 * a) * (1 << (e0 // 2)), denominator)
    t *= direction
    k *= direction
    p = F(p_numerator, denominator)

    if moment * p * p + eta * moment * (t * t + k * k) != target * eta * moment:
        raise ArithmeticError("the recorded critical-energy identity failed")

    def common_velocity(position, weight):
        px, py = position
        wx, wy = weight
        return (
            -py / moment + p * px - eta * (t * wx + k * wy),
            px / moment + p * py - eta * (-t * wy + k * wx),
        )

    common_speed = common_velocity(common, shape)
    shape_speed = (
        -shape[1] / moment + p * shape[0] + t * common[0] + k * common[1],
        shape[0] / moment + p * shape[1] - t * common[1] + k * common[0],
    )
    scale = potential / inertia
    rows = []
    for mass, position, weight, vertex in zip(MASSES, x, w, triangle, strict=True):
        location = _scale(scale, vertex)
        speed = _add(_scale(position, common_speed), _scale(weight, shape_speed))
        rows.append(
            (
                mass,
                (location[0] / 484, location[1] / 484),
                (22 * speed[0] / scale, 22 * speed[1] / scale),
            )
        )
    return tuple(rows)
