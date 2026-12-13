"""Finite rotating triangle test for note 158.

The spin sign and distance and velocity bounds are joined by hand to notes
79 and 82. The complex time disc, error accumulation and exceptional set
are by hand in note 158. The time step uses the coefficient balls of note
138. No outside sources are used.
"""

from fractions import Fraction as F
from itertools import combinations
from math import isqrt

from b_critical_energy import _fraction
from b_radical_sign import radical_sign
from b_triangle_time import endpoint


def _difference(a, b):
    return a[0] - b[0], a[1] - b[1]


def _square(a):
    return a[0] ** 2 + a[1] ** 2


def _prepare(rows, gravity, floor):
    if len(rows) != 3 or any(len(q) != 2 or len(v) != 2 for _, q, v in rows):
        raise ValueError("three planar bodies required")
    mass = tuple(_fraction(m) for m, _, _ in rows)
    q = tuple(tuple(map(_fraction, x)) for _, x, _ in rows)
    v = tuple(tuple(map(_fraction, x)) for _, _, x in rows)
    g, d = _fraction(gravity), _fraction(floor)
    if min(*mass, g, d) <= 0:
        raise ValueError("positive masses, gravity and floor required")
    total = sum(mass)
    pairs = tuple((i, j, mass[i] * mass[j]) for i, j in combinations(range(3), 2))
    pair_sum = sum(m for _, _, m in pairs)
    if 5 * pair_sum < total**2 or any(10 * m < pair_sum for _, _, m in pairs):
        raise ValueError("outside the triangle mass band")

    speed_scale2 = d / (g * total)
    delta = [(F(1), F(1))]
    spin = F(0)
    for i, j, m in pairs:
        dx, dv = _difference(q[j], q[i]), _difference(v[j], v[i])
        distance2 = _square(dx)
        if distance2 < d**2:
            return None
        spin += m * (dx[0] * dv[1] - dx[1] * dv[0])
        delta.append((m * speed_scale2 * _square(dv) / pair_sum, F(1)))
        delta.append((-2 * d * m / (pair_sum * distance2), distance2))
    if radical_sign(delta) <= 0:
        return None
    if radical_sign([*delta, (-F(1, 10**40), F(1))]) > 0:
        raise ValueError("outside the triangle binding band")
    if not spin:
        return None

    # Find H = 2^(-exponent) with delta <= H < 2 delta.
    def above(n):
        return radical_sign([*delta, (-F(1, 1 << n), F(1))]) > 0

    lo, hi = 0, 256
    while not above(hi):
        lo, hi = hi, 2 * hi
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if above(mid):
            hi = mid
        else:
            lo = mid

    def relative(vectors, scale):
        x, y = (_difference(vectors[j], vectors[0]) for j in (1, 2))
        return tuple(a * scale for a in (x[0], x[1], y[0], y[1]))

    positions = relative(q, 1 / d)
    velocities = relative(v, 1)
    weights = tuple(m / total for m in mass)
    return positions, velocities, speed_scale2, (1 if spin > 0 else -1), weights, lo


def _initial(positions, velocities, speed_scale2, sign, bits):
    def scaled(x):
        a = x * x * speed_scale2
        y = isqrt((a.numerator << (2 * bits)) // a.denominator)
        return F(y if x >= 0 else -y, 1 << bits)

    # Reflect all second coordinates if spin is negative, then subtract J X.
    x, y, z, w = positions
    a, b, c, e = map(scaled, velocities)
    return x, sign * y, z, sign * w, a + sign * y, sign * b - x, c + sign * w, sign * e - z


def _outside(state, upper):
    x, y, v, w = (state[i : i + 2] for i in range(0, 8, 2))
    return any(
        not -upper / 100 <= _square(q) - 1 <= 100 * upper for q in (x, y, _difference(y, x))
    ) or any(abs(u) > 1000 * upper for u in (*v, *w, *_difference(w, v)))


def _advance(state, weights, accuracy):
    # The tail beyond order n is below 2^(-48-2n). Check arithmetic separately.
    order = max(1, (accuracy + 2 - 48) // 2)
    bits = 3 * order + 128
    while True:
        end, error = endpoint(state, weights, order, bits)
        if error <= F(1, 1 << (accuracy + 1)):
            return end
        bits *= 2


def refine_rows(rows, steps, gravity=1, floor=F(1, 1000)):
    """Return 'hit' for a proved strict floor violation or None if undecided.

    Use three rational planar rows (mass, position, velocity). Require the
    mass and high-binding band in note 157. Each step is one unit of scaled
    time. A hit can occur later than the last tested endpoint.
    """
    if type(steps) is not int or steps < 0:
        raise ValueError("nonnegative integer step count required")
    prepared = _prepare(rows, gravity, floor)
    if prepared is None:
        return "hit"
    positions, velocities, scale2, sign, weights, exponent = prepared
    upper = F(1, 1 << exponent)
    count = min(4, steps)
    while True:
        accuracy = exponent + 16 * count + 12
        state = _initial(positions, velocities, scale2, sign, accuracy)
        if _outside(state, upper):
            return "hit"
        for _ in range(count):
            state = _advance(state, weights, accuracy)
            if _outside(state, upper):
                return "hit"
        if count == steps:
            return None
        count = min(steps, 2 * count)
