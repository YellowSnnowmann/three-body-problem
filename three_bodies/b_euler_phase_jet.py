"""Second-order exit test at fixed Euler energy and spin, note 114.

I read the projector in note 65, radial equations in note 67, cutoff graph
in note 68, forces in note 72 and launch in note 113. The integral formula,
error bound, time evolution and interpretation of both exits are hand joins.
Only rational and quartic field arithmetic is used. No outside sources.
"""

from fractions import Fraction as F
from functools import cache
from itertools import combinations_with_replacement

from b_euler_exit import MODE
from b_euler_field import RATE, ZERO
from b_euler_jet import _GROWING, _row
from b_euler_phase import INERTIA, SECOND_INERTIA, _fraction
from b_euler_resolvent import solve
from b_euler_space import BETA

_MATRIX = (
    (0, 1, 0, 0, 0, 0),
    (-1, 0, 0, 0, 0, 0),
    (0, 0, 0, 0, 1, 0),
    (0, 0, 0, 0, 0, 1),
    (0, 0, 1 + 2 * MODE, 0, 0, 2),
    (0, 0, 0, 1 - MODE, -2, 0),
)
_PAIRS = tuple(combinations_with_replacement(range(6), 2))


def _forcing(state):
    d, _, x, y, p, q = state
    return _row(
        (
            -2 * d * y,
            2 * d * x,
            -6 * MODE * d * x + BETA * (-3 * x * x + F(3, 2) * y * y) - 2 * d * q,
            3 * MODE * d * y + 3 * BETA * x * y + 2 * d * p,
        )
    )


@cache
def _weights():
    basis = tuple(tuple(int(i == j) for j in range(6)) for i in range(6))
    diagonal = tuple(map(_forcing, basis))
    coeffs = []
    for i, j in _PAIRS:
        if i == j:
            coeffs.append(diagonal[i])
        else:
            both = tuple(a + b for a, b in zip(basis[i], basis[j], strict=True))
            coeffs.append(_forcing(both) - diagonal[i] - diagonal[j])
    return solve(_MATRIX, tuple(coeffs))


def _quadratic(c):
    return sum(
        (w * c[i] * c[j] for w, (i, j) in zip(_weights(), _PAIRS, strict=True)),
        ZERO,
    )


def margin(e, t, h, s):
    """Enclose the signed graph difference divided by P*h, returning centre and error."""
    e, t, h, s = (
        _fraction(value, name)
        for value, name in zip((e, t, h, s), ("e", "t", "h", "s"), strict=True)
    )
    if not (0 < e <= F(1, 10**40) and F(1, 2) <= t <= 1 and 0 < h <= F(1, 100) and -2 <= s <= 2):
        raise ValueError("outside the small elliptic family of note 113")
    r = 1 / (1 + e * (1 - t**2) / (1 + t**2))
    radial = 2 * e * t / (1 + t**2)
    a = SECOND_INERTIA / INERTIA * h**2 * (1 + s**2)
    factor = radial * h
    shape = (0, 0, 2 * factor * s / (1 + a), 2 * factor / (1 + a))
    growing = _row(shape)
    projected = tuple(u - growing * v for u, v in zip(shape, _GROWING, strict=True))
    c = (r - 1, radial * (1 - a) / (1 + a), *projected)
    return (growing + _quadratic(c)) / factor, 10**40 * e**2


def quadratic_exit(e, t, h, s):
    """Give the certified exit for b_euler_phase.launch or None if unresolved."""
    signed, error = margin(e, t, h, s)
    if (signed - error).sign() > 0:
        return "escape"
    if (signed + error).sign() < 0:
        return "hit"
    return None


def critical_slope(e):
    """Approximate the circular separating slope from below to within e²."""
    e = _fraction(e, "e")
    if not 0 < e <= F(1, 10**60):
        raise ValueError("the phase reversal requires 0 < e <= 10^-60")

    target = -2 * RATE / (RATE**2 + MODE - 1)
    lo, hi = F(-1), F(0)
    while hi - lo > e**2:
        mid = (lo + hi) / 2
        if (target - mid).sign() > 0:
            lo = mid
        else:
            hi = mid
    return lo
