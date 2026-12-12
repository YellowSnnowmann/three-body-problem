"""Exact full-phase bounds for the work integral in note 24.

The parabolic parametrization, the scalar formula for M and M', the
improper-integral tail bound, and M(0)=M(pi)=0 by reflection and time
reversal are hand joins from notes 24 and 31 section 5.
The finite integrals use outward integer intervals and chemlean's
sine and cosine bounds. Together with the hand joins these cover all
phases in [0, pi] and give three simple zeros on that half-period.
"""

from __future__ import annotations

from fractions import Fraction as F
from functools import cache
from itertools import pairwise

from b_flyby import _H, _UNIT, _box, _Interval, _waves
from b_return_code import _exact_fraction
from chemlean import cos, pi, quantity, sin

_H2 = _box(_H**2, _H**2)
_H2_HALF = _box(_H**2 / 2, _H**2 / 2)
_ONE = _box(1, 1)
_TAIL = F(256, 6 * 6**6)
_PI = pi * quantity("1")
_PI_LO, _PI_HI = _PI.least, _PI.most


@cache
def _cells():
    """Precompute both signs of the anomaly on a nonuniform [0,6] mesh."""
    out = []
    for left_end, right_end, count in ((0, 1, 300), (1, 2, 150), (2, 4, 100), (4, 6, 60)):
        step = F(right_end - left_end, count)
        for k in range(count):
            left = F(left_end) + k * step
            right = left + step
            i, j = _waves(left, right)
            for sign in (1, -1):
                u = _box(left, right) * sign
                radius = _H2_HALF * (_ONE + u * u)
                x, y = _H2 - radius, _H2 * u
                inv = radius.inverse()
                inv3 = inv * inv * inv
                inv4u3 = u * inv3 * inv * 3
                ur = u * radius
                width = _box(step, step) * _H2
                out.append((u, x, y, i, j * sign, inv3, inv4u3, ur, width))
    return tuple(out)


def _phase_box(left: F, right: F) -> tuple[_Interval, _Interval]:
    """Bound cos and sin on an exact phase interval."""
    center = (left + right) / 2 * quantity("1")
    half_width = (right - left) / 2
    c, s = cos(center), sin(center)
    return (
        _box(c.least - half_width, c.most + half_width),
        _box(s.least - half_width, s.most + half_width),
    )


def enclose(left: int | F, right: int | F) -> tuple[tuple[F, F], tuple[F, F]]:
    """Enclose M and M' for every phase in the closed interval [left,right]."""
    left = _exact_fraction(left, "left phase")
    right = _exact_fraction(right, "right phase")
    if not 0 <= left <= right <= F(3142, 1000):
        raise ValueError("phase interval must lie in [0, 3.142]")
    c, s = _phase_box(left, right)
    work = _Interval(0, 0)
    work_prime = _Interval(0, 0)
    for u, x, y, ci, si, inv3, inv4u3, ur, width in _cells():
        i, j = ci * c - si * s, si * c + ci * s
        dx, dy = x - i, y - j
        distance2 = dx * dx + dy * dy
        inv_distance = distance2.root().inverse()
        inv_distance3 = inv_distance * inv_distance * inv_distance
        delta = inv3 - inv_distance3
        dot = x * i + y * j
        dot_phase = y * i - x * j
        factor = ur - (j - u * i)
        transverse_phase = i + u * j

        # M = H²[(uR - (j-u i))(R^-3 - |Y-q|^-3) + 3uR(q·Y)R^-5].
        work += width * (factor * delta + inv4u3 * dot)
        # Differentiate the scalar integrand with q' = Jq.
        work_prime += width * (
            (inv4u3 - factor * inv_distance3 * inv_distance * inv_distance * 3) * dot_phase
            - transverse_phase * delta
        )

    return (
        (F(work.lo, _UNIT) - _TAIL, F(work.hi, _UNIT) + _TAIL),
        (F(work_prime.lo, _UNIT) - _TAIL, F(work_prime.hi, _UNIT) + _TAIL),
    )


def phase_grid() -> tuple[int, ...]:
    """Milliradian endpoints used by the certified full-phase cover."""
    return (0, 50, 100, 200, 350, 550, 750, *range(850, 3051, 100), 3142)


def certify_zeros() -> tuple[tuple[int, int, tuple[F, F], tuple[F, F]], ...]:
    """Check the signs for three simple zeros on the closed half-period."""
    edges = phase_grid()
    if (
        edges[0] != 0
        or edges[-1] != 3142
        or any(a >= b for a, b in pairwise(edges))
        or not {50, 950, 1650, 2550}.issubset(edges)
    ):
        raise ArithmeticError("phase cover must include each sign region")
    rows = tuple((a, b, *enclose(F(a, 1000), F(b, 1000))) for a, b in pairwise(edges))
    for a, b, value, slope in rows:
        if b <= 50 and slope[0] <= 20:
            raise ArithmeticError("M' is not bounded below by 20 near phase zero")
        if a >= 50 and b <= 950 and value[0] <= F(1, 4):
            raise ArithmeticError("M is not bounded below by 1/4 on the first sign region")
        if a >= 950 and b <= 1650 and slope[1] >= F(-1, 4):
            raise ArithmeticError("M' is not bounded above by -1/4 around the interior zero")
        if a >= 1650 and b <= 2550 and value[1] >= F(-1, 10):
            raise ArithmeticError("M is not bounded above by -1/10 on the second sign region")
        if a >= 2550 and slope[0] <= F(1, 4):
            raise ArithmeticError("M' is not bounded below by 1/4 near phase pi")
    if not F(3141, 1000) < _PI_LO < _PI_HI < F(3142, 1000):
        raise ArithmeticError("the certified pi interval must lie in the final phase cell")
    return rows
