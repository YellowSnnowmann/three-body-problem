"""Exclude convergence by a finite stable-curve expansion, note 70.

I read the rotating equations of note 67, the observable construction
in note 69 and the series and field helpers. Analyticity, convergence
bounds, implicit inversion, and joins to the dynamics and two exit
checks are by hand. The coefficients use the positive growing root.
"""

from fractions import Fraction as F
from functools import cache

import b_euler_series as series
from b_euler_cone import INERTIA, SHAPE_INERTIA, _classify
from b_euler_exit import GAP, MASSES, MODE, _vectors
from b_euler_field import ONE, RATE, ZERO
from b_euler_signature import signature

ETA = SHAPE_INERTIA / INERTIA
RADIUS = F(1, 10**19)
_X, _W = _vectors()
_G = _W[1] - _W[0]


def _forces(r, x, y, n):
    """Project the three planar forces onto the two mass modes."""
    forces = [[(F(0),), (F(0),)] for _ in MASSES]
    for i, j in ((0, 1), (0, 2), (1, 2)):
        a = _X[j] - _X[i]
        b = _W[j] - _W[i]
        dx = series.add(series.scale(r, a, n), series.scale(x, b, n), n)
        dy = series.scale(y, b, n)
        norm2 = series.add(series.mul(dx, dx, n), series.mul(dy, dy, n), n)
        gap = series.root(norm2, a, n)
        weight = series.inv(series.mul(gap, norm2, n), n)
        for k, offset in enumerate((dx, dy)):
            pull = series.mul(weight, offset, n)
            forces[i][k] = series.add(forces[i][k], series.scale(pull, MASSES[j], n), n)
            forces[j][k] = series.subtract(forces[j][k], series.scale(pull, MASSES[i], n), n)

    def project(column):
        a, b, c = column
        left = series.subtract(b, a, n)
        right = series.subtract(c, b, n)
        numerator = series.subtract(right, series.scale(left, GAP, n), n)
        shape = series.scale(numerator, 1 / (1 - GAP * _G), n)
        common = series.subtract(left, series.scale(shape, _G, n), n)
        return common, shape

    (common, f), (_, g) = (project(col) for col in zip(*forces, strict=True))
    return common, f, g


def _velocities(state, n):
    d, _, x, y, p, q = state
    r = series.add((ONE,), d, n)
    v = series.subtract(p, y, n)
    t = series.add(q, x, n)
    spin = series.subtract(series.mul(x, t, n), series.mul(y, v, n), n)
    j = series.mul(series.add((ONE,), series.scale(spin, -ETA, n), n), series.inv(r, n), n)
    return r, v, t, j


def _rhs(state, n):
    """Order n in the chart derivative, with unspecified coefficients zero."""
    _, radial, x, y, _, _ = state
    r, v, t, j = _velocities(state, n)
    omega = series.mul(j, series.inv(r, n), n)
    common, f, g = _forces(r, x, y, n)
    dx = series.add(v, series.mul(omega, y, n), n)
    dy = series.subtract(t, series.mul(omega, x, n), n)
    dp = series.add(series.add(f, series.mul(omega, t, n), n), dy, n)
    dq = series.subtract(series.subtract(g, series.mul(omega, v, n), n), dx, n)
    acc = series.add(common, series.mul(j, omega, n), n)
    return (radial[n] if len(radial) > n else ZERO, acc[n], dx[n], dy[n], dp[n], dq[n])


def _solve(rate, forcing):
    """Invert rate times the identity minus the linearization."""
    a, b, c, d, e, f = forcing
    radial = (b + rate * a) / (1 + rate**2)
    alpha, beta = rate**2 - 1 - 2 * MODE, rate**2 - 1 + MODE
    det = alpha * beta + 4 * rate**2
    r, s = e + rate * c - 2 * d, f + rate * d + 2 * c
    x, y = (beta * r + 2 * rate * s) / det, (alpha * s - 2 * rate * r) / det
    return radial, rate * radial - a, x, y, rate * x - c, rate * y - d


@cache
def _arc(n):
    """Return the chart series through order n in the decaying parameter."""
    if type(n) is not int or n < 1:
        raise ValueError("positive integer order required")
    if n == 1:
        h = 2 * RATE / (RATE**2 - 1 + MODE)
        return tuple((ZERO, z) for z in (ZERO, ZERO, ONE, h, -RATE, -RATE * h))
    state = _arc(n - 1)
    term = _solve(-n * RATE, _rhs(state, n))
    return tuple((*poly, z) for poly, z in zip(state, term, strict=True))


@cache
def observables(n):
    """Area squared, two Gram blocks, then mixed entries in the gap variable."""
    state = _arc(n)
    _, radial, x, y, _, _ = state
    r, v, t, j = _velocities(state, n)

    def dot(a, b):
        return series.add(series.mul(a[0], b[0], n), series.mul(a[1], b[1], n), n)

    common, shape, speed, drift = (r, (ZERO,)), (x, y), (radial, j), (v, t)
    gap = (series.add(series.scale(r, GAP, n), x, n), y)
    offset = series.subtract(dot(gap, gap), (GAP**2,), n)
    inverse = series.revert(offset, n)
    area = series.scale(series.mul(r, y, n), 1 - GAP * _G, n)
    values = [series.mul(area, area, n)]
    for a, b in ((common, shape), (speed, drift)):
        values.extend((dot(a, a), dot(a, b), dot(b, b)))
    values.extend(dot(a, b) for a in (common, shape) for b in (speed, drift))
    return tuple(series.compose(poly, inverse, n) for poly in values)


def _value(poly, offset):
    value = ZERO
    for coefficient in reversed(poly):
        value = value * offset + coefficient
    return value


def excludes(data, n):
    """Does the signature disagree with the necessary arc intervals?"""
    offset = data.gap_12_squared - GAP**2
    if abs(offset) > RADIUS / 2:
        raise ValueError("outside the arc comparison radius")
    tol = 200 * (abs(offset) / RADIUS) ** (n + 1)
    values = (
        data.difference_area_squared,
        *data.position_gram,
        *data.velocity_gram,
        *data.mixed_signed_squares,
    )
    for i, (poly, actual) in enumerate(zip(observables(n), values, strict=True)):
        centre = _value(poly, offset)
        low, high = centre - tol, centre + tol
        if i >= 7:
            low, high = low.sign() * low**2, high.sign() * high**2
        if (low - actual).sign() > 0 or (high - actual).sign() < 0:
            return True
    return False


def classify(rows, order=4):
    """Apply the local test of note 67 with an optional higher-order exclusion."""
    if type(order) is not int or order < 1:
        raise ValueError("positive integer order required")
    return _classify(rows, lambda data: excludes(signature(data), order))
