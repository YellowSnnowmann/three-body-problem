"""Formal outer energy for a circular binary at fixed spin, notes 75 to 77.

I read the finite averaging scheme of notes 19 and 74, and the powers
used in note 75. The canonical coordinates, truncation estimates, motion
bounds and identification of the series with the physical threshold
are hand joins. A coefficient alone never certifies a particular trip.
"""

from fractions import Fraction as F
from functools import cache

import b_launch_algebra as alg
from b_launch_coordinates import position

DIRECTION = (0, F(3, 5), F(4, 5))
TANGENT = (0, F(4, 5), F(-3, 5))
ALPHA, GAMMA = F(1, 4), F(3, 4)
NU = ALPHA * GAMMA
# The third mass is one. K=2, outer reduced mass=1/2.
_INNER = ((11, 0), (1, 2), (3, 4))
_OUTER = ((5, 8), (6, 9), (7, 10))


def _shift(index, value):
    return alg.add(alg.variable(index), alg.constant(value))


def _dot(a, b, limit):
    return alg.add(*(alg.mul(x, y, limit) for x, y in zip(a, b, strict=True)))


def _power_at_one(offset, exponent, limit):
    # offset starts at weight three or above.
    total = term = alg.constant(1)
    for k in range(1, limit // 3 + 1):
        term = alg.scale(alg.mul(term, offset, limit), (exponent + 1 - k) / k)
        total = alg.add(total, term)
    return total


def _initial(m):
    """Return f B and the individual multipoles through energy order m."""
    x = tuple(_shift(5 + i, d) for i, d in enumerate(DIRECTION))
    v = tuple(_shift(8 + i, 2 * d) for i, d in enumerate(DIRECTION))
    offset = alg.add(_dot(x, x, m - 2), alg.constant(-1))
    radius_inv = _power_at_one(offset, F(-1, 2), m - 2)
    result = {2: alg.add(alg.scale(_dot(v, v, m - 2), F(1, 4)), alg.scale(radius_inv, -1))}
    if m < 6:
        return result
    limit = m - 6
    q = position(limit)
    xq, qq = _dot(x, q, limit), _dot(q, q, limit)
    inv2 = _power_at_one(offset, F(-1), limit)
    prev = alg.trim(radius_inv, limit)
    curr = alg.mul(xq, alg.mul(prev, inv2, limit), limit)
    for degree in range(2, m // 2):
        order = 2 * degree + 2
        limit = m - order
        combined = alg.add(
            alg.scale(alg.mul(xq, curr, limit), 2 * degree - 1),
            alg.scale(alg.mul(qq, prev, limit), 1 - degree),
        )
        prev, curr = curr, alg.scale(alg.mul(inv2, combined, limit), F(1, degree))
        mass = ALPHA * (-GAMMA) ** degree + GAMMA * ALPHA**degree
        result[order] = alg.scale(curr, -mass)
    return result


def _gradient(poly, pairs):
    return tuple((alg.deriv(poly, a), alg.deriv(poly, b)) for a, b in pairs)


def _bracket(poly, pairs, gradient, limit):
    terms = []
    for (a, b), (da, db) in zip(pairs, gradient, strict=True):
        if db:
            terms.append(alg.mul(alg.deriv(poly, a), db, limit))
        if da:
            terms.append(alg.scale(alg.mul(alg.deriv(poly, b), da, limit), -1))
    return alg.add(*terms) if terms else {}


def _accumulate(series, j, value):
    if value:
        series[j] = alg.add(series.get(j, {}), value)


def _exponential(series, degree, generator, m, oscillation=None):
    """Apply the Lie series. In forward order include the bracket with H_i."""
    inner = _gradient(generator, _INNER)
    outer = _gradient(generator, _OUTER)
    result = dict(series)
    term = series
    for power in range(1, m // degree + 1):
        next_term = {}
        if power == 1 and oscillation:
            _accumulate(next_term, degree, alg.scale(oscillation, -1))
        for index, poly in term.items():
            j = index + degree
            if j <= m and index != 2:
                value = _bracket(poly, _INNER, inner, m - j)
                _accumulate(next_term, j, alg.scale(value, 1 / (NU * power)))
            if j + 1 <= m:
                value = _bracket(poly, _OUTER, outer, m - j - 1)
                _accumulate(next_term, j + 1, alg.scale(value, F(2, power)))
        if not next_term:
            break
        for index, poly in next_term.items():
            _accumulate(result, index, poly)
        term = next_term
    return result


def _average(m):
    series = _initial(m)
    changes = []
    for degree in range(6, m + 1):
        current = series.get(degree, {})
        oscillation = alg.add(current, alg.scale(alg.mean(current), -1))
        if not oscillation:
            continue
        limit = m - degree
        axis = _shift(0, 1)
        cube = alg.mul(axis, alg.mul(axis, axis, limit), limit)
        generator = alg.mul(cube, alg.primitive(oscillation), limit)
        series = _exponential(series, degree, generator, m, oscillation)
        changes.append((degree, generator))
    return series, changes


def _energy(m):
    series, changes = _average(m)
    for degree, generator in reversed(changes):
        series = _exponential(series, degree, alg.scale(generator, -1), m)
    return {degree: alg.scale(poly, 2) for degree, poly in series.items()}


def _launch(series):
    """Restrict to the exact binary and direction, keeping velocity deviations."""
    real, imaginary = {}, {}
    for j, poly in series.items():
        for key, value in poly.items():
            if any(key[:8]):
                continue
            dest = imaginary if key[12] else real
            index = (j - 2, *key[8:11])
            dest[index] = dest.get(index, F(0)) + value
    if any(imaginary.values()):
        raise ArithmeticError("the launch energy must be real")
    return {k: v for k, v in real.items() if v}


def _forcing(launch, coefficients, spin):
    """Compute the next coefficient of J/s² with the unknown set to zero."""
    n = len(coefficients)
    velocity = [
        [F(0)] + [d * a + (spin * t if i == 1 else 0) for i, a in enumerate(coefficients[1:], 1)]
        for d, t in zip(DIRECTION, TANGENT, strict=True)
    ]
    for v, t in zip(velocity, TANGENT, strict=True):
        v.append(spin * t if n == 1 else F(0))

    @cache
    def product(degrees, index):
        if index < sum(degrees):
            return F(0)
        if not any(degrees):
            return F(index == 0)
        i = next(i for i, k in enumerate(degrees) if k)
        lower = tuple(k - (r == i) for r, k in enumerate(degrees))
        return sum(
            (a * product(lower, index - j) for j, a in enumerate(velocity[i]) if a and j <= index),
            F(0),
        )

    return sum(
        (a * product((x, y, z), n - j) for (j, x, y, z), a in launch.items() if j <= n),
        F(0),
    )


def speed_series(order, spin=F(1, 4)):
    """Formal W through given order for masses 1/4,3/4,1 and the indicated spin h."""
    if type(order) is not int or order < 0:
        raise ValueError("nonnegative integer order required")
    if type(spin) not in (F, int):
        raise TypeError("rational spin required")
    launch = _launch(_energy(order + 2))
    coefficients = [F(2)]
    for _ in range(order):
        coefficients.append(-_forcing(launch, coefficients, spin) / 2)
    return tuple(coefficients)
