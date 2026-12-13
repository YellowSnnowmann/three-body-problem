"""Enclose three complex return matrices for note 145.

The Taylor error, contours, ODE and implication for the slope are joined by
reading to note 145. All arithmetic uses integers. No external source is used.
"""

import itertools
from fractions import Fraction as F
from math import isqrt
from typing import NamedTuple

from b_euler_words import charpoly, poly_product_roots, resultant

BITS = 1024
UNIT = 1 << BITS
ORDER = BITS + 32


class Disk(NamedTuple):
    """Centre (x+iy)/UNIT, Euclidean radius r/UNIT."""

    x: int
    y: int = 0
    r: int = 0

    def __add__(self, b):
        """Add two enclosures."""
        if isinstance(b, int):
            return Disk(self.x + b * UNIT, self.y, self.r)
        return Disk(self.x + b.x, self.y + b.y, self.r + b.r)

    __radd__ = __add__

    def __neg__(self):
        """Negate the centre."""
        return Disk(-self.x, -self.y, self.r)

    def __sub__(self, b):
        """Subtract two enclosures."""
        return self + (-b)

    def __rsub__(self, b):
        """Subtract a disk from a scalar."""
        return -self + b

    def __mul__(self, b):
        """Bound the cross terms by the triangle inequality."""
        x, y, r = self
        if isinstance(b, int):
            return Disk(b * x, b * y, abs(b) * r)
        u, v, s = b
        err = (abs(x) + abs(y) + r) * s + (abs(u) + abs(v)) * r
        return Disk((x * u - y * v) >> BITS, (x * v + y * u) >> BITS, (err >> BITS) + 3)

    __rmul__ = __mul__

    def excludes_zero(self):
        """Check strict separation."""
        return self.x**2 + self.y**2 > self.r**2


def product(a, b):
    """Multiply square matrices."""
    return [
        [sum(x * y for x, y in zip(row, col, strict=True)) for col in zip(*b, strict=True)]
        for row in a
    ]


def _divide_step(z, delta, pole):
    # Multiply by delta/(z-pole). Precompute the Gaussian rational.
    x, y = z
    u, v = delta
    x -= pole
    norm = x * x + y * y
    re, im = (x * u + y * v) / norm, (x * v - y * u) / norm
    d = re.denominator * im.denominator
    a, b = int(re * d), int(im * d)
    if 16 * (a * a + b * b) > d * d:
        raise ValueError("step too large")
    return a, b, d


def _step(z, delta):
    factors = [_divide_step(z, delta, p) for p in (0, F(1, 2), 2)]
    # Row-major entries of a complex matrix are adjacent pairs of integers.
    y = [UNIT if i % 10 == 0 else 0 for i in range(32)]
    total = y.copy()
    sy = [[0] * 32 for _ in factors]
    for n in range(1, ORDER + 1):
        for (a, b, d), s in zip(factors, sy, strict=True):
            for j in range(0, 32, 2):
                u, v = y[j] - s[j], y[j + 1] - s[j + 1]
                s[j] = (a * u - b * v) // d
                s[j + 1] = (b * u + a * v) // d
        c, left, r = sy
        for j in range(0, 8, 2):
            # Multiply the four rows by the residues of note 145.
            for k, sign in ((j, 1), (j + 1, -1)):
                i = k + sign
                y[k] = sign * c[i + 16] // n
                y[k + 8] = sign * c[i + 24] // n
                y[k + 16] = (
                    sign * (2 * 83025 * c[i + 24] + 5 * 148123 * (left[i] - r[i])) // (83025 * n)
                )
                y[k + 24] = (
                    sign
                    * (-2 * 83025 * c[i + 16] - 5 * 32549 * (left[i + 8] - r[i + 8]))
                    // (83025 * n)
                )
        for j in range(32):
            total[j] += y[j]
    err = 1 + (ORDER * 100 << 12)
    return [
        [Disk(total[k], total[k + 1], err) for k in range(i, i + 8, 2)] for i in range(0, 32, 8)
    ]


def _segments(z, w):
    delta = (w[0] - z[0], w[1] - z[1])
    if all(
        16 * (delta[0] ** 2 + delta[1] ** 2) <= (z[0] - p) ** 2 + z[1] ** 2 for p in (0, F(1, 2), 2)
    ):
        yield z, delta
    else:
        mid = ((z[0] + w[0]) / 2, (z[1] + w[1]) / 2)
        yield from _segments(z, mid)
        yield from _segments(mid, w)


def square(center, radius, start):
    """Return around a positive square from the midpoint of its vertical edge."""
    vertices = [(1, 0), (1, 1), (-1, 1), (-1, -1), (1, -1), (1, 0)]
    vertices = [(center + start * radius * x, start * radius * y) for x, y in vertices]
    m = [[int(i == j) for j in range(4)] for i in range(4)]
    for z, w in itertools.pairwise(vertices):
        for point, delta in _segments(z, w):
            m = product(_step(point, delta), m)
    return m


def inverse(m):
    """Use the preserved skew pairing for (u,u')."""
    j = [[0, -2, 1, 0], [2, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]]
    ji = [[0, 0, -1, 0], [0, 0, 0, -1], [1, 0, 0, -2], [0, 1, 2, 0]]
    return product(ji, product(list(zip(*m, strict=True)), j))


def _split(p):
    # For reciprocal quartics take out X^2 and solve for X + 1/X.
    b, c = p[3], p[2]
    disc = b * b - 4 * c + 8
    if disc.x <= 0:
        raise ValueError("expected a positive real part")
    x = isqrt(disc.x * UNIT)
    root = Disk(x, 0, 2 + UNIT * (abs(disc.y) + disc.r) // x)
    return [[1, Disk(v.x // 2, v.y // 2, v.r // 2 + 2), 1] for v in (b + root, b - root)]


def compare(o, u, d):
    """Exclude the possible spectral products for either sense of the twist."""
    p = _split(charpoly(product(o, u)))
    q = _split(charpoly(d))
    for a, b in ((d, inverse(d)), (inverse(d), d)):
        twisted = charpoly(product(o, product(a, product(u, b))))
        for f in p:
            yield resultant(twisted, f)
            for j, g in enumerate(q):
                fg = poly_product_roots(f, g)
                yield resultant(twisted, fg)
                for h in q[j:]:
                    yield resultant(twisted, poly_product_roots(h, fg))


def verify():
    """Check the 24 resultants at a=1/2."""
    o = square(F(0), F(1, 4), 1)
    u = square(F(1, 2), F(1, 4), -1)
    d = square(F(5, 4), F(1), -1)
    return [value.excludes_zero() for value in compare(o, u, d)]


if __name__ == "__main__":
    print(verify())
