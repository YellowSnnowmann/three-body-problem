"""Normalized Euler coordinates for the initial chart in note 138.

I read the coordinate construction in note 67 section 1 and the exact input
and geometric tests in ``b_euler_cone.py``. The orthonormal-frame formulas,
normalization, and radical error budget are hand joins to note 67. No external
sources are used.
"""

from fractions import Fraction as F
from math import isqrt

from b_euler_cone import _add, _cross, _dot, _geometry, _input, _square


def _root(value, bits):
    """Return a dyadic midpoint within 2**(-bits-3) of sqrt(value)."""
    value = F(value)
    if value < 0:
        raise ValueError("square root requires a nonnegative rational")
    if not value:
        return F(0)
    guard = bits + 2
    scale = 1 << guard
    numerator = value.numerator * scale**2
    floor = isqrt(numerator // value.denominator)
    if floor**2 * value.denominator == numerator:
        return F(floor, scale)
    return F(2 * floor + 1, 2 * scale)


def chart(rows, bits):
    """Return ``(d,P,x,y,p,q,Z,K,z,k)`` as exact rational approximations.

    Every returned coordinate is within ``2**-bits`` of the normalized
    coordinates in note 67 section 1. Inputs must pass both geometric tests
    of ``b_euler_cone._classify``; failures raise ``ValueError``.
    """
    if isinstance(bits, bool) or not isinstance(bits, int):
        raise TypeError("bits must be an integer")
    if bits < 1:
        raise ValueError("bits must be positive")

    geometry = _geometry(_input(rows))
    if geometry is None:
        raise ValueError("rows outside the Euler chart geometric domain")
    x, w, v, u, axis, s2 = geometry
    horizontal = _add(x, axis, -_dot(x, axis) / s2)
    transverse = _cross(axis, horizontal)
    h2 = _square(horizontal)

    def signed(coefficient, radicand):
        value = _root(coefficient**2 * radicand, bits)
        return -value if coefficient < 0 else value

    d = _root(h2 / s2**2, bits) - 1
    radial = signed(_dot(v, horizontal), s2 / h2)
    x_shape = signed(_dot(w, horizontal) / s2, 1 / h2)
    y_shape = signed(_dot(w, transverse) / s2, 1 / (s2 * h2))
    p = signed(_dot(u, horizontal), s2 / h2) + y_shape
    q = signed(_dot(u, transverse), 1 / h2) - x_shape
    height = signed(_dot(x, axis) / s2, 1 / s2)
    tilt = signed(_dot(w, axis) / s2, 1 / s2)
    return d, radial, x_shape, y_shape, p, q, height, _dot(v, axis), tilt, _dot(u, axis)
