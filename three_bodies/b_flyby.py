"""Enclose three first variations on two parabolic flybys using integer intervals.

The reference solutions, symmetry in time, tail integrals and joins from the
force to the derivatives are by hand in note 24. Only the limiting integrals
are enclosed here. No assumption about a finite mass threshold is checked.
The only elementary functions beyond integer square root are chemlean's
bounded sine and cosine at exact midpoints.
"""

from dataclasses import dataclass
from fractions import Fraction as F
from functools import cache
from math import ceil, floor, isqrt

from chemlean import cos, quantity, sin

_UNIT = 1 << 64
_H = F(8, 5)
_END = 6


@dataclass(frozen=True, slots=True)
class _Interval:
    """Closed interval with both endpoints in units of 2⁻⁶⁴."""

    lo: int
    hi: int

    def __post_init__(self):
        if self.lo > self.hi:
            raise ValueError("reversed interval")

    def __neg__(self):
        return _Interval(-self.hi, -self.lo)

    def __add__(self, other):
        return _Interval(self.lo + other.lo, self.hi + other.hi)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        if type(other) is int:
            return _Interval(self.lo * other, self.hi * other) if other >= 0 else -(self * (-other))
        values = self.lo * other.lo, self.lo * other.hi, self.hi * other.lo, self.hi * other.hi
        return _Interval(min(values) // _UNIT, -(-max(values) // _UNIT))

    def inverse(self):
        if self.lo <= 0:
            raise ValueError("a positive lower bound is needed")
        return _Interval(_UNIT**2 // self.hi, -(-(_UNIT**2) // self.lo))

    def root(self):
        return _Interval(isqrt(self.lo * _UNIT), isqrt(self.hi * _UNIT) + 1)


def _box(lo, hi):
    return _Interval(floor(lo * _UNIT), ceil(hi * _UNIT))


def _time(z):
    return _H**3 * (z + z**3 / 3) / 2


def _waves(left, right):
    t0, t1 = _time(left), _time(right)
    middle = (t0 + t1) / 2 * quantity("1")
    width = (t1 - t0) / 2
    return tuple(_box(q.least - width, q.most + width) for q in (cos(middle), sin(middle)))


def _responses(z, i, j):
    """dt/dz times the work phase derivative, outer apsis rate and inner eccentricity y-rate."""
    h = _box(_H, _H)
    r = h * h * (_box(1, 1) + z * z) * _box(F(1, 2), F(1, 2))
    x, y = h * h - r, h * h * z
    inv = r.inverse()
    vx, vy = -h * z * inv, h * inv
    dx, dy = x - i, y - j
    dinv = (dx * dx + dy * dy).root().inverse()
    ir3, id3 = inv * inv * inv, dinv * dinv * dinv
    u, v = dx * id3 - x * ir3, dy * id3 - y * ir3
    # Outer forcing A = F(Y) - DF(Y) q - F(Y-q).
    dot = (x * i + y * j) * 3 * ir3 * inv * inv
    p, q = -u - i * ir3 + x * dot, -v - j * ir3 + y * dot
    # dA/dphase = (DF(Y-q) - DF(Y)) Jq.
    far = (y * i - x * j) * 3 * ir3 * inv * inv
    near = (dy * i - dx * j) * 3 * id3 * dinv * dinv
    dp = -j * (id3 - ir3) + x * far - dx * near
    dq = i * (id3 - ir3) + y * far - dy * near
    dt = h * r
    return (
        dt * (vx * dp + vy * dq),
        dt * (-h * p - (x * q - y * p) * vx),
        dt * (-u + (i * v - j * u) * j),
    )


@cache
def enclosures(cells=6000):
    """Bound (M', C, D) at phases 0 and pi by integrating on the positive half."""
    if cells < 1:
        raise ValueError("no cells")
    totals = [[_Interval(0, 0)] * 3 for _ in range(2)]
    step = F(_END, cells)
    for k in range(cells):
        left, right = k * step, (k + 1) * step
        z = _box(left, right)
        i, j = _waves(left, right)
        for idx, sign in enumerate((1, -1)):
            for component, val in enumerate(_responses(z, i * sign, j * sign)):
                totals[idx][component] += val
    tails = F(256, 6 * _END**6), F(96, _END**4), F(8, _END**3)

    def bounds(a, tail):
        return 2 * step * a.lo / _UNIT - tail, 2 * step * a.hi / _UNIT + tail

    return tuple(tuple(bounds(a, t) for a, t in zip(row, tails, strict=True)) for row in totals)


def check():
    """Require both twists and the opposite signs needed for steering."""
    rows = enclosures()
    limits = (((1, 100), (20, 30), (-23, -15)), ((F(1, 2), 2), (1, 3), (F(1, 2), 2)))
    for row, boxes in zip(rows, limits, strict=True):
        for (lo, hi), (a, b) in zip(row, boxes, strict=True):
            if not a < lo <= hi < b:
                raise ValueError("flyby bounds insufficient")
    return rows


if __name__ == "__main__":
    for label, row in zip(("0", "pi"), check(), strict=True):
        print(label, [(floor(lo * 1000), ceil(hi * 1000)) for lo, hi in row], "in thousandths")
