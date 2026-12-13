"""Limit directions compatible with the initial floor in note 175.

Interpolation, the limiting necessary conditions and the application of
the centre identity are hand joins to notes 170, 173, 174 and 175.
No external sources are used.
"""

from fractions import Fraction as F

from b_clock_interval import Interval
from b_gram_family import coefficients
from b_tilt_angle import rate_geometry


def _interpolate(values):
    """Coefficients in ascending powers at consecutive nodes symmetric about zero."""
    radius = len(values) // 2
    nodes = range(-radius, radius + 1)
    result = [0] * len(values)
    for j, v in zip(nodes, values, strict=True):
        basis = [1]
        den = 1
        for k in nodes:
            if j == k:
                continue
            den *= j - k
            basis = [a - k * b for a, b in zip([0, *basis], [*basis, 0], strict=True)]
        for i, x in enumerate(basis):
            result[i] += v * F(x, den)
    return tuple(result)


def _polynomials(masses, bits):
    inner, apply_b, _, rho2 = rate_geometry(masses)
    b, c = [], []
    lengths = []
    for j in range(-2, 3):
        u, v = coefficients(masses, (1, j), bits)
        c.append(v[0])
        if abs(j) <= 1:
            b.append(u[0])
            squares = (1, j * j, (j - 1) ** 2)
            mean = inner(squares, (1, 1, 1))
            h = tuple(x - mean for x in squares)
            w = tuple(6 * (x - y) / (rho2 + 12) for x, y in zip(apply_b(h), h, strict=True))
            lengths.append(tuple(x - sum(w) / 3 for x in w))
    return (
        _interpolate([x.real for x in b]),
        _interpolate([x.imag for x in b]),
        _interpolate([x.real for x in c]),
        _interpolate([x.imag for x in c]),
        *(_interpolate(y) for y in zip(*lengths, strict=True)),
    )


def _evaluate(poly, z):
    value = poly[-1]
    for c in reversed(poly[:-1]):
        value = z * value + c
    return value


def _excluded(polys, z):
    x, y, u, v, *lengths = (_evaluate(p, z) for p in polys)
    margin = F(1, 10**16)
    if max(max(abs(i.lo), abs(i.hi)) for i in (u, v, *lengths)) > 10**5:
        return False
    cross = x * v - y * u
    if cross.lo > margin or cross.hi < -margin:
        return True
    dot = x * u + y * v
    if dot.lo > margin:
        return True
    size = u.square() + v.square()
    return any((4 * size - dot * length).hi < -margin for length in lengths)


def cover(masses=(1, 2, 3), bits=160, max_depth=24):
    """Return the leaf counts and depths for both complete charts, or None."""
    polys = _polynomials(masses, bits)
    result = []
    for chart in (polys, tuple(p[::-1] for p in polys)):
        stack = [(F(-1), F(1), 0)]
        count = depth = 0
        while stack:
            a, b, n = stack.pop()
            z = Interval._from_scaled(int(a * 2**bits), int(b * 2**bits), bits)
            if _excluded(chart, z):
                count += 1
                depth = max(depth, n)
                continue
            if n >= max_depth or n >= bits:
                return None
            m = (a + b) / 2
            stack.extend(((a, m, n + 1), (m, b, n + 1)))
        result.append((count, depth))
    return tuple(result)
