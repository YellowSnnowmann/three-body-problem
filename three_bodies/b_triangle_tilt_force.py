"""Signed tilt obstruction and spatial survivor count, notes 166 and 167.

The force expansion, integrated unstable equation and error are hand joins
to notes 84 and 167. The root count on an invariant level uses the graph of
note 166. All comparisons here use rational bounds. No external sources used.
"""

from fractions import Fraction as F

from b_clock_interval import Interval
from b_critical_energy import _fraction
from b_triangle_coordinates import basis
from b_triangle_graph import _stable
from b_triangle_tilt import section
from b_triangle_tilt_rates import rates


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def _multiply(left, right):
    return tuple(tuple(_dot(row, col) for col in zip(*right, strict=True)) for row in left)


def _response(masses, orientation, heights, bits):
    """Enclose the shape velocity divided by squared tilt at leading order."""
    weights, xi, eta = basis(masses, orientation, bits)
    linear = tuple((x * a + y * b, y * a - x * b) for (x, y), (a, b) in zip(xi, eta, strict=True))
    forcing = tuple(
        F(3, 2) * sum(p * z * row[j] for p, z, row in zip(weights, heights, linear, strict=True))
        for j in range(2)
    )
    _, stable = _stable(masses, orientation, bits)
    unstable = tuple(tuple(-v for v in col) for col in zip(*stable, strict=True))
    cube = _multiply(_multiply(unstable, unstable), unstable)
    (a, b), (c, d) = (tuple(cube[i][j] + 4 * unstable[i][j] for j in range(2)) for i in range(2))
    determinant = a * d - b * c
    x, y = forcing
    velocity = 2 * (b * y - d * x) / determinant, 2 * (c * x - a * y) / determinant
    return velocity, tuple(_dot(row, velocity) for row in linear)


def _scale(data):
    radius2, transverse2, radial2, tilt2, shape2 = data
    a = min(F(1, 10**41), (radius2 - 1) / 2)
    if a <= 0 or not (1 + F(999, 1000) * a) ** 2 <= radius2 <= (1 + F(1001, 1000) * a) ** 2:
        return None
    if abs(transverse2 - 1 + a) > a / 1000 or tilt2 > (a / 100) ** 2:
        return None
    if radial2 + shape2 > (F(14, 100) * a) ** 2:
        return None
    return a


def _target(rows, gravity, floor):
    masses = tuple(_fraction(m) for m, _, _ in rows)
    orientation, heights, squares, signs = rates(rows, gravity, floor)
    bits = 192
    while True:
        try:
            velocity, expected = _response(masses, orientation, heights, bits)
        except ZeroDivisionError:
            bits *= 2
            continue
        actual = tuple(s * Interval(t, bits).root() for s, t in zip(signs, squares, strict=True))
        return _dot(velocity, velocity).root(), expected, actual


def violation(rows, gravity, floor):
    """Require note 84's domain and nonzero tilt. Return a sufficient hit test."""
    data = section(rows, gravity, floor)
    a = _scale(data)
    error = F(1, 10**6) if a is None else 10**10 * a
    magnitude, expected, actual = _target(rows, gravity, floor)
    observed2 = data[4] / data[3] ** 2
    if not max(F(0), magnitude.lo - error) ** 2 <= observed2 <= (magnitude.hi + error) ** 2:
        return True
    return any(
        meas.hi < pred.lo - 4 * error or meas.lo > pred.hi + 4 * error
        for meas, pred in zip(actual, expected, strict=True)
    )


def survivor_count(rows, gravity, floor):
    """Return 0 or 2 real surviving velocities at fixed positions, energy and spin.

    Require the spatial equilateral domain of note 166 with nonzero tilt.
    Return None if the threshold comparison is inconclusive.
    """
    masses = tuple(_fraction(m) for m, _, _ in rows)
    if len(masses) != 3:
        raise ValueError("three masses required")
    m, n, k = masses
    products = m * n, n * k, k * m
    if min(products) * 10 < sum(products) or sum(masses) ** 2 > 5 * sum(products):
        raise ValueError("outside the mass band")
    data = section(rows, gravity, floor)
    a = _scale(data)
    if a is None or not data[3]:
        raise ValueError("outside the tilted triangle range")
    error = 10**10 * a
    magnitude, _, _ = _target(rows, gravity, floor)
    ratio = (data[2] + data[4]) / data[3] ** 2
    if ratio < max(F(0), magnitude.lo - error) ** 2:
        return 0
    if ratio > (magnitude.hi + error) ** 2:
        return 2
    return None
