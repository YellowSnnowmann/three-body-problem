"""Exact spatial starts at the critical Euler energy, note 67.

I read b_euler_exit and b_euler_cone. The sum-of-two-squares construction,
the energy and spin identities, and the connection to the cone's outcome are
hand joins. The Euclidean calculation only verifies an integer identity. It
does not rely on a primality certificate.
"""

from fractions import Fraction as F
from math import isqrt

from b_euler_cone import INERTIA, SHAPE_INERTIA
from b_euler_exit import MASSES, _vectors

_N = {1: 526, -1: 838}


def _potential(offset):
    x, w = _vectors()
    return sum(
        MASSES[i]
        * MASSES[j]
        / abs((x[i] - x[j]) + (w[i] - w[j]) * offset)
        for i in range(3)
        for j in range(i + 1, 3)
    )


def _two_squares(modulus):
    """Find a²+b²=modulus by a modular root and Euclidean descent."""
    root = pow(3, (modulus - 1) // 4, modulus)
    if root * root % modulus != modulus - 1:
        raise ArithmeticError("the recorded modular root check failed")
    left, right = modulus, root
    while right * right > modulus:
        left, right = right, left % right
    other = isqrt(modulus - right * right)
    if right * right + other * other != modulus:
        raise ArithmeticError("the recorded two-square identity failed")
    return right, other


def critical(sign):
    """Return an exact critical-energy spatial start for sign ±1.

    In calculation units the offset is a=2r/(1−ηr²), with
    r=sign·10⁻⁴⁶ and η=SHAPE_INERTIA/INERTIA. The returned physical rows
    scale positions by 1/484 and velocities by 22. Their minimum physical
    gap exceeds .49/484, hence the requested floor .001.
    """
    if type(sign) is not int or sign not in (-1, 1):
        raise ValueError("sign must be -1 or 1")

    x, shape = _vectors()
    eta = SHAPE_INERTIA / INERTIA
    r = F(sign, 10**46)
    offset = 2 * r / (1 - eta * r * r)
    root_c = (1 + eta * r * r) / (1 - eta * r * r)
    c = 1 + eta * offset * offset
    if root_c * root_c != c:
        raise ArithmeticError("the rational square root check failed")

    potential = _potential(offset)
    target = (2 * potential / INERTIA - 1 - 1 / c) / eta
    denominator = target.denominator
    integer = target.numerator * denominator
    v_integer = (1 << 46) * _N[sign]
    remainder = integer - v_integer * v_integer
    if remainder <= 0 or remainder % (1 << 90):
        raise ArithmeticError("the recorded square decomposition failed")
    modulus = remainder // (1 << 90)
    a, b = _two_squares(modulus)
    u_integer, w_integer = (1 << 45) * a, (1 << 45) * b
    if v_integer**2 + u_integer**2 + w_integer**2 != integer:
        raise ArithmeticError("the three-square identity failed")

    v = F(v_integer, denominator)
    u = F(u_integer, denominator)
    z = F(w_integer, denominator)
    t = offset / c + u / root_c
    k = z / root_c

    rows = []
    for mass, position, weight in zip(MASSES, x, shape, strict=True):
        raw_position = position + weight * offset
        raw_velocity = (
            weight * v,
            position * (1 - eta * offset * t) + weight * t,
            -position * eta * offset * k + weight * k,
        )
        rows.append(
            (
                mass,
                (raw_position / 484, F(0), F(0)),
                tuple(22 * component for component in raw_velocity),
            )
        )

    return tuple(rows)
