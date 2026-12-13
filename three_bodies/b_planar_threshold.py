"""Decide a distant first excursion under the rational conditions of note 59.

I read notes 15, 18 and 19. The modular descent, orbital inequalities,
and joins from those hand arguments to the comparisons below are by
reading. No paper is used. All computations are on rational numbers.
"""

from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def _exact(values):
    if not all(type(x) in (int, F) for x in values):
        raise TypeError("integers or fractions required")
    return tuple(map(F, values))


def _dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def _cross(x, y):
    return x[0] * y[1] - x[1] * y[0]


def _radical(a, b, d):
    """Return the sign and a positive lower bound on |a + b sqrt(d)|."""
    if d <= 0:
        raise ValueError("positive radicand required")
    root = F(isqrt(d.numerator * d.denominator), d.denominator)
    if root**2 == d:
        value = a + b * root
        if not value:
            raise ArithmeticError("unexpected cancellation")
        return (1 if value > 0 else -1), abs(value)
    norm = a**2 - b**2 * d
    if not norm:
        raise ArithmeticError("unexpected zero norm")
    dominant = a if norm > 0 else b
    return (1 if dominant > 0 else -1), abs(norm) / (abs(a) + abs(b) * (1 + d))


def _shape(q, u, ray, m):
    """Compute 1 + 9 e_parallel² - 6 e_perp² in the quadratic field of |q|."""
    d = _dot(q, q)
    a, b = _dot(ray, q), _cross(ray, q)
    spin = _cross(q, u)
    x, y = spin * _cross(ray, u) / m, -spin * _dot(ray, u) / m
    constant = 1 + 9 * x**2 - 6 * y**2 + (9 * a**2 - 6 * b**2) / d
    radical = (12 * b * y - 18 * a * x) / d
    return _radical(constant, radical, d)


@dataclass(frozen=True)
class Threshold:
    """Uniform for large radii on one ray and one fixed inner state."""

    radius: F
    sign: int
    shape_lower: F
    total: F
    axis_upper: F
    nu: F
    ray: tuple[F, F]

    def first_trip(self, radius, velocity):
        """Return 'escape' or 'return' with safety until escape or re-entry.

        Coordinates are the outer displacement radius and the velocity
        relative to the pair centre. Positions are radius times self.ray.
        Refuse shots outside the proved range.
        """
        s, x, y = _exact((radius, *velocity))
        if s < self.radius:
            raise ValueError("below distance threshold")
        if _dot(self.ray, (x, y)) <= 0:
            raise ValueError("outward shot required")
        if 32 * s * _cross(self.ray, (x, y)) ** 2 > 3 * self.total:
            raise ValueError("outer spin too large")
        ratio = s * (x**2 + y**2) / (2 * self.total)
        if ratio > 2:
            raise ValueError("speed outside the comparison range")
        if ratio == 1:
            return "return" if self.sign > 0 else "escape"
        if abs(ratio - 1) <= 4 * self.nu * (self.axis_upper / s) ** 2:
            raise ValueError("speed too close to critical band")
        return "escape" if ratio > 1 else "return"

    def clears_band(self, radius, denominator):
        """Check if every off-speed vector of this common denominator clears the band."""
        s, q = _exact((radius, denominator))
        if s <= 0 or q <= 0 or q.denominator != 1:
            raise ValueError("positive radius and positive integer denominator required")
        return 8 * self.total.numerator * s.denominator * q**2 * self.nu * self.axis_upper**2 < s**2


def threshold(masses, q, u, ray, floor=F(1, 1000)):
    """Find a sufficient section radius for a planar binary and rational unit ray."""
    first, second, third = _exact(masses)
    q, u, ray = map(_exact, (q, u, ray))
    (floor,) = _exact((floor,))
    if any(len(v) != 2 for v in (q, u, ray)):
        raise ValueError("planar vectors required")
    if min(first, second, third, floor) <= 0 or _dot(ray, ray) != 1:
        raise ValueError("positive masses and floor and unit direction required")
    m = first + second
    total, product = m + third, first * second
    n, f = product / m, m * third / total
    d = _dot(q, q)
    speed = _dot(u, u) / (2 * m)
    spin = n * abs(_cross(q, u))
    gap2 = spin**2 - 2 * n * product * floor
    if d == 0 or d * speed**2 >= 1 or gap2 <= 0:
        raise ValueError("elliptic pair with enough spin required")
    sign, shape = _shape(q, u, ray, m)
    binding = product * (1 - d * speed**2) / (4 * (1 + d))
    axis = product / binding
    size = 2 * axis
    outer = m * third
    h = (spin + 1 + n * product**2 / binding) / f
    unit = n * third * size**2 / min(1, total)
    radius = max(
        1,
        size + 2 * outer / binding,
        size + floor + 1,
        32 * h**2 / (3 * total),
        80 * unit * spin / gap2,
        100000 * axis,
        total * axis / m,
        2 * 57400 * axis**3 * 16 / (d * shape),
    )
    return Threshold(radius, sign, shape, total, axis, n / m, ray)
