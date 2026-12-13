"""Certified first-leg comparisons in Jacobi coordinates, with G = 1.

I read the exterior inequalities of notes 15, 59 and 61. The bounds for the
Lie series and the passage to a physical outcome are hand joins in note 122.
The radius, time and order search arguments are by hand in note 131.
The comparison uses interval arithmetic on rational inputs. No external sources.
"""

from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations

from b_clock_interval import Interval
from b_eccentric_clock import Clock


@dataclass(frozen=True)
class Comparison:
    """An enclosure of the initial clock polynomial and a drift bound."""

    low: F
    high: F
    error: F
    order: int | None = None
    bits: int | None = None
    radius_bound: F | None = None
    time_bound: F | None = None

    @property
    def outcome(self):
        """Return a proved first-leg outcome, or None on overlap."""
        if self.low > self.error:
            return "escape"
        if self.high < -self.error:
            return "return"
        return None


def _dot(left, right):
    return sum(x * y for x, y in zip(left, right, strict=True))


def _norm(v):
    return sum(x.square() for x in v).root()


def _spin(q, u):
    return [q[i] * u[j] - q[j] * u[i] for i, j in combinations(range(len(q)), 2)]


def _terms(series, s, point):
    total = 0
    for order, poly in series.items():
        value = 0
        for monomial, c in poly.items():
            term = c
            for key in monomial:
                term = term * point[key]
            value += term
        for _ in range(order):
            value *= s
        total += value
    return total


@lru_cache(maxsize=8)
def _prepare(first, second, third, size, order):
    clock = Clock(first, second, third, 1, size)
    series = clock.energy(order)
    a = 4 * clock.m
    M = 1 + 5 * clock.total
    rho = 1 / (4 * (1 + a))
    weight = tail = F(0)
    for j, poly in series.items():
        for key, c in poly.items():
            bound = abs(c) * M ** len(key) * rho**j
            weight += (j + 3 * len(key) + 1) * bound
            if j >= 4:
                tail += bound / rho**4
    rate = weight * (2 + (5 + 18 * a) * clock.m * third / clock.n + a * (3 * M + 6 * clock.total))
    factor = 4 * rate / (min(1, clock.total) * rho ** (order + 1))
    return series, tail, factor


def _initial_point(q, u, r, e, z):
    speed2 = sum(x.square() for x in u)
    dot = _dot(q, u)
    point = {"A": r * (1 + speed2) / 2, "r": r, "D": dot}
    for i in range(len(q)):
        point[f"q{i}"] = q[i]
        point[f"P{i}"] = r * u[i]
        point[f"C{i}"] = (1 - speed2) * q[i] / 2 + dot * u[i]
        point[f"e{i}"] = e[i]
        point[f"z{i}"] = z[i]
    for i, j in combinations(range(len(q)), 2):
        point[f"L{i}{j}"] = q[i] * u[j] - q[j] * u[i]
    return point


def comparison(masses, q, u, outer, velocity, floor, *, order=9, bits=512):
    """Enclose one outward comparison or return None if a hypothesis is unproved.

    q and u are second body minus first. Outer data are third minus the
    pair centre. All four vectors use the same two or three coordinates.
    A return certifies safety only up to re-entry at the starting radius.
    """
    if type(order) is not int or order < 5:
        raise ValueError("order must be an integer at least five")
    if type(bits) is not int or bits < 8:
        raise ValueError("bits must be an integer at least eight")
    first, second, third = masses
    if any(type(x) not in (int, F) for x in (first, second, third, floor)):
        raise TypeError("expected integer or Fraction parameters")
    if floor <= 0:
        raise ValueError("floor must be positive")
    q, u, outer, velocity = ([Interval(x, bits) for x in v] for v in (q, u, outer, velocity))
    size = len(q)
    if size not in (2, 3) or any(len(v) != size for v in (u, outer, velocity)):
        raise ValueError("vectors must have matching dimension two or three")
    clock = Clock(first, second, third, 1, size)
    m, n, f, K = clock.m, clock.n, clock.f, clock.total
    r, R = _norm(q), _norm(outer)
    left = _norm([x + second / m * y for x, y in zip(outer, q, strict=True)])
    right = _norm([x - first / m * y for x, y in zip(outer, q, strict=True)])
    if min(r.lo, R.lo, left.lo, right.lo) <= 0:
        return None
    energy = (
        n * (_dot(u, u) / 2 - m / r)
        + f * _dot(velocity, velocity) / 2
        - third * (first / left + second / right)
    )
    lam = (-2 / n) * energy
    if lam.lo <= 0 or lam.root().lo <= 0:
        return None
    # Normalize the actual total energy to -n/2.
    d = lam * floor
    e = [x / R for x in outer]
    z = [x * R.root() for x in velocity]
    q = [lam * x for x in q]
    u = [x / lam.root() for x in u]
    r, R = lam * r, lam * R
    if min(d.lo, R.lo, R.root().lo) <= 0:
        return None
    s = 1 / R.root()
    radial = _dot(e, z)
    a = 4 * m
    if (
        s.lo <= 0
        or s.hi > 1 / (4 * (1 + a))
        or radial.lo <= 0
        or radial.hi**2 > 4 * K
        or r.hi >= a
        or R.lo < max(4 * a, a + 4 * m * third / n, a + d.hi)
    ):
        return None
    inner = _spin(q, u)
    L = _norm([n * x + f * y / s for x, y in zip(inner, _spin(e, z), strict=True)])
    H = (L.hi + 2 * n * m) / f
    if 3 * K * R.lo < 8 * H**2:
        return None
    loss = F(56, 3) * n * third * a**2 * s.hi**3 / min(1, K)
    if n * _norm(inner).lo <= (2 * n * n * m * d).root().hi + loss:
        return None
    series, tail, factor = _prepare(clock.first, clock.second, clock.third, size, order)
    if tail * s.hi**2 >= d.lo * K / (4 * m):
        return None
    value = _terms(series, s, _initial_point(q, u, r, e, z))
    error = factor * s.hi ** (order - 2) / d.lo
    gap = max(value.lo, -value.hi) - error
    if gap <= 0:
        return Comparison(value.lo, value.hi, error, order, bits)
    radius = 6 * K / gap
    duration = 6 * s.hi * radius**2 / min(1, K)
    return Comparison(
        value.lo,
        value.hi,
        error,
        order,
        bits,
        radius / lam.lo,
        duration / (lam.lo * lam.root().lo),
    )


def certify(masses, q, u, outer, velocity, floor, *, max_order=None):
    """Try successive outward tests and return a strict certificate or None.

    The default ceiling grows with input length. Set max_order for a fixed
    budget. Radius is measured from the binary centre. The time and radius
    bounds in original units end at the fast escape test or safe re-entry.
    None is inconclusive, including when a domain check fails.
    """
    if max_order is not None and (type(max_order) is not int or max_order < 5):
        raise ValueError("max_order must be an integer at least five")
    data = tuple(map(tuple, (masses, q, u, outer, velocity)))
    width = 1
    for group in (*data, (floor,)):
        for x in group:
            if type(x) not in (int, F):
                raise TypeError("expected integer or Fraction inputs")
            width = max(width, x.numerator.bit_length(), x.denominator.bit_length())
    if max_order is None:
        max_order = max(9, width.bit_length())
    for order in range(5, max_order + 1):
        bits = max(128, (order + 2) * width)
        result = comparison(*data, floor, order=order, bits=bits)
        if result is not None and result.outcome is not None:
            return result
    return None
