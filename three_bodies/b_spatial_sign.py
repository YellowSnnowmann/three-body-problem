"""Decide the first leg along a spatial family for sufficiently large N.

I read the polynomial primitive in note 18, moment and boundary formulas
in note 49, and the launch conditions of note 59. The zero-mean correction,
exclusion of the last cancellation, work error and joins to the dynamics
are by hand in notes 60 and 61. All inputs and comparisons here are exact.
"""

from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt

from b_planar_threshold import _dot, _exact


@dataclass(frozen=True)
class _Quad:
    """A + B sqrt(d) with rational entries, also allowing square d."""

    a: F
    b: F
    d: F

    def __neg__(self):
        return _Quad(-self.a, -self.b, self.d)

    def __add__(self, x):
        if isinstance(x, _Quad):
            if self.d != x.d:
                raise ValueError("different radicands")
            return _Quad(self.a + x.a, self.b + x.b, self.d)
        return _Quad(self.a + x, self.b, self.d)

    __radd__ = __add__

    def __sub__(self, x):
        return self + (-x)

    def __rsub__(self, x):
        return -self + x

    def __mul__(self, x):
        if isinstance(x, _Quad):
            if self.d != x.d:
                raise ValueError("different radicands")
            return _Quad(self.a * x.a + self.b * x.b * self.d, self.a * x.b + self.b * x.a, self.d)
        return _Quad(self.a * x, self.b * x, self.d)

    __rmul__ = __mul__

    def __truediv__(self, x):
        return self * (F(1) / x)

    def __abs__(self):
        return -self if self.sign() < 0 else self

    def sign(self):
        """Compare the two terms exactly when their signs differ."""
        a, b = self.a, self.b
        if a * b >= 0:
            return (a + b > 0) - (a + b < 0)
        norm = a * a - self.d * b * b
        return ((norm > 0) - (norm < 0)) * (1 if a > 0 else -1)


def _boundary(q, u, ray, direction, m, r, axis, ecc):
    """S⁴ N times Q':N₂, using the time-centred primitive from notes 18 and 60."""
    # Write Z = sqrt(a/m) z and g = sqrt(a/m) w in the notation of note 18.
    # Every term of P has a common factor sqrt(a/m), removed below.
    c = tuple(axis * t for t in ecc)
    x = tuple(t + s for t, s in zip(q, c, strict=True))
    z = tuple(r * t for t in u)
    h = _dot(u, u) * r / m - 1
    w = -_dot(q, u) * (2 * r / _dot(q, q) - _dot(u, u) / m)
    radial = _dot(ray, direction)

    def rate(p, v):
        dp, dv = _dot(ray, p), _dot(ray, v)
        return F(3, 2) * (
            radial * (_dot(p, v) - 5 * dp * dv) + dp * _dot(direction, v) + dv * _dot(direction, p)
        )

    xx, xz, zz = rate(x, x), rate(x, z), axis / m * rate(z, z)
    cc, cx, cz = rate(c, c), rate(c, x), rate(c, z)
    mean = (xx + zz) / 2 + 2 * cc
    part = -xz / 2 + 2 * cz + (cc - mean) * w - (cx * w + cz * h) / 2
    part += (w * xx + 2 * h * xz + 2 * w * zz) / 3
    # The time mean of the original P need not vanish.
    part += F(5, 4) * (h * cz - w * cx)
    return axis * axis / m * part


def _terms(q, u, ray, direction, m, skew, nu):
    """Ordered coefficients inside the bracket of note 60, stripping positive scale factors."""
    d, speed2, qu = _dot(q, q), _dot(u, u), _dot(q, u)
    r = _Quad(F(0), F(1), d)
    # Rationalize m r/(2m - r |u|²). The denominator is positive for an ellipse.
    axis = m * (2 * m * r + speed2 * d) / (4 * m**2 - speed2**2 * d)
    ecc = tuple((speed2 * x - qu * y) / m - x * r / d for x, y in zip(q, u, strict=True))
    e = _dot(ecc, ecc)
    y = _dot(ray, ecc)
    z = y * y
    # Squared length of the ray's projection into the binary plane.
    p, s = _dot(ray, q), _dot(ray, u)
    plane = (speed2 * p**2 - 2 * qu * p * s + d * s**2) / (d * speed2 - qu**2)
    t = (1 - e) * plane + z
    square = axis * axis
    yield F(3), square * (3 * t + 12 * z - 2 - 3 * e) / 4
    # This and the quartic expression use the vanishing of the quadrupole.
    yield F(4), skew * square * axis * F(5, 8) * y * (1 - 3 * e + 20 * z)
    yield F(9, 2), _boundary(q, u, ray, direction, m, r, axis, ecc)
    fourth = 45 * e * e + 180 * e * z + 60 * e - 1890 * z * z - 285 * z - 7
    yield F(5), (1 - 3 * nu) * square * square * fourth / 48


@dataclass(frozen=True)
class LeadingTerm:
    """Exponent in S^(-order) and sign of the corrected outer energy."""

    order: F
    sign: int

    @property
    def fate(self):
        """First-leg outcome for all sufficiently large N with these data."""
        return "escape" if self.sign > 0 else "return"


def _launch(masses, q, u, ray, direction, floor):
    first, second, third = _exact(masses)
    q, u, ray, direction = map(_exact, (q, u, ray, direction))
    (floor,) = _exact((floor,))
    if min(first, second, third, floor) <= 0:
        raise ValueError("positive masses and floor required")
    if any(len(x) != 3 for x in (q, u, ray, direction)):
        raise ValueError("three-dimensional vectors required")
    if _dot(ray, ray) != 1 or _dot(direction, direction) != 1:
        raise ValueError("unit ray and velocity direction required")
    radial = _dot(ray, direction)
    if radial <= 0 or 64 * (1 - radial**2) > 3:
        raise ValueError("outward shot with limited transverse speed required")
    m = first + second
    d, speed2 = _dot(q, q), _dot(u, u)
    spin2 = d * speed2 - _dot(q, u) ** 2
    if d * speed2**2 >= 4 * m**2 or spin2 <= 2 * m * floor:
        raise ValueError("elliptic binary with spin slack required")
    return (first, second, third), q, u, ray, direction, floor


def _coefficients(masses, q, u, ray, direction):
    first, second, _ = masses
    m = first + second
    return _terms(q, u, ray, direction, m, (first - second) / m, first * second / m**2)


def first_trip(masses, q, u, ray, direction, floor=F(1, 1000)):
    """Decide asymptotically for Y = S ray, V = direction/N, S = 2 sum(masses) N².

    The first two masses form the binary. The vectors q and u are the
    second body's position and velocity relative to the first. Return
    concerns the next inward crossing only. Use threshold for a cutoff.
    """
    launch = _launch(masses, q, u, ray, direction, floor)
    terms = _coefficients(*launch[:-1])
    for order, value in terms:
        # The correction has a common negative prefactor -K nu.
        sign = -value.sign()
        if sign:
            return LeadingTerm(order, sign)
    raise ArithmeticError("unexpected cancellation through fourth order")


def _exterior(masses, q, u, floor):
    """Lower bound on S and upper bound on a from note 59, before the sign test."""
    first, second, third = masses
    m, product, total = first + second, first * second, sum(masses)
    n, f = product / m, m * third / total
    d, speed2 = _dot(q, q), _dot(u, u)
    spin2 = n**2 * (d * speed2 - _dot(q, u) ** 2)
    spin_upper = isqrt(spin2 // 1) + 1
    gap2 = spin2 - 2 * n * product * floor
    # Bound sqrt(d) by the arithmetic mean of p and d/p.
    p = F(isqrt(d.numerator * d.denominator - 1) + 1, d.denominator)
    upper = (p + d / p) / 2
    binding = product * (1 - d * (speed2 / (2 * m)) ** 2) / (4 * upper)
    axis = product / binding
    size = 2 * axis
    # Square the allowance (s + sqrt(n P²/W))/f before rounding.
    h2 = 2 * (spin2 + n * product**2 / binding) / f**2
    unit = n * third * size**2 / min(1, total)
    radius = max(
        1,
        size + 2 * m * third / binding,
        size + floor + 1,
        32 * h2 / (3 * total),
        80 * unit * spin_upper / gap2,
        100000 * axis,
        total * axis / m,
    )
    return radius, axis


def _dominates(coefficients, axis, total, m, number):
    """Check dominance at N by comparisons in the quadratic field of |q|."""
    s = 2 * total * number**2
    second, third, boundary, fourth = coefficients
    if second.sign():
        # The next moment formulas require second = 0. Use note 18 directly.
        return (s * abs(second) - 57400 * axis**3).sign() > 0
    # Multiply by S⁵. The boundary has denominator N S⁴, not S⁴.
    values = [s * third, 2 * total * number * boundary, fourth]
    nonzero = [abs(x) for x in values if x.sign()]
    if not nonzero:
        raise ArithmeticError("unexpected cancellation through fourth order")
    margin = nonzero[0] - sum(nonzero[1:])
    tail = 10**9 * (total / m) * axis**4 * (1 + axis)
    return margin.sign() > 0 and (s * margin * margin - tail**2).sign() > 0


def threshold(masses, q, u, ray, direction, floor=F(1, 1000)) -> int:
    """Give a sufficient positive integer N for first_trip, valid for all larger N."""
    masses, q, u, ray, direction, floor = _launch(masses, q, u, ray, direction, floor)
    total, m = sum(masses), masses[0] + masses[1]
    radius, axis = _exterior(masses, q, u, floor)
    coefficients = tuple(x for _, x in _coefficients(masses, q, u, ray, direction))

    def enough(number):
        return 2 * total * number**2 >= radius and _dominates(coefficients, axis, total, m, number)

    lo, hi = 0, 1
    while not enough(hi):
        lo, hi = hi, 2 * hi
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if enough(mid):
            hi = mid
        else:
            lo = mid
    return hi
