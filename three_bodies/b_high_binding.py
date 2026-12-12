"""Orbit tests on the high binding side, notes 79 to 86.

I read the virial identity in note 15 and the radical comparison in
b_critical_energy. The differential inequality, shape estimates and
connections to strict hits and Kepler motion are hand joins. The expressions here are
evaluated in exact rational square classes.
"""

from fractions import Fraction as F
from math import isqrt

from b_critical_energy import _fraction, _rational_sqrt


def _sign(terms):
    """Sign of a sum of coefficients times positive square roots."""
    combined = {}
    for a, x in terms:
        if not a or not x:
            continue
        for rep in combined:
            factor = _rational_sqrt(x / rep)
            if factor is not None:
                combined[rep] += a * factor
                break
        else:
            combined[x] = a
    terms = [(a, x) for x, a in combined.items() if a]
    if not terms:
        return 0
    bits = 16
    while True:
        value = sum(a * isqrt((x.numerator << (2 * bits)) // x.denominator) for a, x in terms)
        if abs(value) > sum(abs(a) for a, _ in terms):
            return 1 if value > 0 else -1
        bits *= 2


def _linear(x, a, b=0):
    return [(a * coefficient, radicand) for coefficient, radicand in x] + [(F(b), F(1))]


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def _diff(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


def _cross(a, b):
    x, y, z = a
    u, v, w = b
    return y * w - z * v, z * u - x * w, x * v - y * u


def _shape_velocity(q, v):
    """When planar and noncollinear, equal fractional length rates fix the shape."""
    rates = set()
    for i, j in ((0, 1), (0, 2), (1, 2)):
        a, u = _diff(q[i], q[j]), _diff(v[i], v[j])
        rates.add(_dot(a, u) / _dot(a, a))
    return len(rates) == 1


def _velocity_violation(q, v, gm, d, delta, p):
    """Quarter-turn bounds from note 82 in physical units."""
    for i, j in ((0, 1), (0, 2), (1, 2)):
        a, u = _diff(q[i], q[j]), _diff(v[i], v[j])
        if _sign(_linear(delta, 21 / p, -abs(d * _dot(u, u) / gm - 1))) < 0:
            return True
        radial = (abs(_dot(a, u)), 1 / (gm * d))
        if _sign([*_linear(delta, -29 / p), radial]) > 0:
            return True
    return False


def _plane_speeds(q, v, masses, pair_sum, g, d):
    """Squared shape speed and squared normal speed in the initial plane frame."""
    normal = _cross(_diff(q[1], q[0]), _diff(q[2], q[0]))
    n2 = _dot(normal, normal)
    inertia = radial = angular = vertical = speed = F(0)
    for m, r, u in zip(masses, q, v, strict=True):
        inertia += m * _dot(r, r)
        radial += m * _dot(r, u)
        angular += m * _dot(_cross(normal, r), u)
        vertical += m * _dot(normal, u) ** 2 / n2
        speed += m * _dot(u, u)
    common = (radial**2 + angular**2 / n2) / inertia
    scale = d / (g * pair_sum)
    return scale * (speed - common - vertical), scale * vertical


def _variance_violation(q, v, pairs, pair_sum, inertia, normal2, gm, d):
    """Check the contraction rate of the variance of squared gaps (note 85)."""
    variance = covariance = mean = second = F(0)
    for (i, j), (weight, r2) in zip(((0, 1), (0, 2), (1, 2)), pairs, strict=True):
        deviation = r2 / d**2 - inertia
        variance += weight * deviation**2 / pair_sum
        product = _dot(_diff(q[i], q[j]), _diff(v[i], v[j]))
        covariance += weight * deviation * product / pair_sum
        mean += weight * product / pair_sum
        second += weight * product**2 / pair_sum
    if not variance or variance < 10**12 * normal2**2:
        return False
    rate2 = covariance**2 / (gm * d * variance**2)
    if covariance >= 0 or not (F(1, 2000**2) <= rate2 <= 400):
        return True
    # The component perpendicular to the gap deviations must also be large.
    area2 = variance * (second - mean**2) - covariance**2
    return 10000 * area2 < gm * d * variance**2


def _rate_obstruction(masses, g, k, omega2):
    """Rational residual using unscaled mean-zero gap and rate triples, note 86."""
    total = sum(masses)
    # Pair order 01,02,12. Missing masses are 2,1,0 respectively.
    missing = masses[::-1]
    products = tuple(masses[0] * masses[1] * masses[2] / m for m in missing)
    pair_sum = sum(products)
    weights = tuple(p / pair_sum for p in products)
    x = 3 * pair_sum / (4 * total**2)

    def inner(y, z):
        return sum(w * a * b for w, a, b in zip(weights, y, z, strict=True))

    def apply_b(y):
        return tuple(
            ((total - m) * a + m * (sum(y) - a) / 2) / total
            for m, a in zip(missing, y, strict=True)
        )

    def metric(y, z):
        return inner(y, _diff(z, apply_b(z))) / x

    den = metric(k, k)
    rho2 = 9 * x
    rho = _rational_sqrt(rho2)
    if rho is not None:
        w = tuple(3 * a + rho * b for a, b in zip(apply_b(g), g, strict=True))
        return omega2 * (metric(w, w) / den - (metric(k, w) / den) ** 2) - 16
    p = 3 * inner(k, g) / den
    r = metric(k, g) / den
    return (omega2 * (p**2 + rho2 * r**2) + 4) ** 2 - rho2 * (2 * omega2 * p * r - 8) ** 2


def _rate_violation(masses, q, v, pairs, spin, delta):
    """Physical squared gaps and rates divided by a common angular frequency."""
    weights = tuple(m for m, _ in pairs)
    pair_sum = sum(weights)
    squares = tuple(r2 for _, r2 in pairs)
    products = tuple(
        _dot(_diff(q[i], q[j]), _diff(v[i], v[j])) for i, j in ((0, 1), (0, 2), (1, 2))
    )
    omega2 = _dot(spin, spin) * (sum(masses) / _dot(weights, squares)) ** 2
    if not omega2:
        return True
    mean_gap = _dot(weights, squares) / pair_sum
    mean_rate = _dot(weights, products) / pair_sum
    g = tuple(x - mean_gap for x in squares)
    k = tuple(x - mean_rate for x in products)
    if not any(k):
        return True
    residual = _rate_obstruction(masses, g, k, omega2)
    return _sign(_linear(delta, 10**32, -abs(residual))) < 0


def classify(rows, gravity=1, floor=F(1, 1000)):
    """Prove a strict hit or an equilateral stay for exact data, or return None."""
    dims = {len(a) for _, q, v in rows for a in (q, v)}
    if len(rows) != 3 or dims not in ({2}, {3}):
        raise ValueError("three bodies in a common dimension two or three required")
    g, d = _fraction(gravity), _fraction(floor)
    masses = tuple(_fraction(m) for m, _, _ in rows)
    if min(*masses, g, d) <= 0:
        raise ValueError("positive masses, gravity and floor required")
    total = sum(masses)

    def centered(index):
        vectors = [
            tuple(map(_fraction, row[index])) + (F(0),) * (3 - len(row[index])) for row in rows
        ]
        centre = tuple(
            sum(m * x for m, x in zip(masses, column, strict=True)) / total
            for column in zip(*vectors, strict=True)
        )
        return tuple(_diff(v, centre) for v in vectors)

    q, v = centered(1), centered(2)
    pairs = [
        (masses[i] * masses[j], _dot(a, a))
        for i, j in ((0, 1), (0, 2), (1, 2))
        for a in [_diff(q[i], q[j])]
    ]
    if any(r2 < d**2 for _, r2 in pairs):
        return "hit"
    pair_sum = sum(m for m, _ in pairs)
    p = min(m for m, _ in pairs) / pair_sum
    kinetic = sum(m * _dot(u, u) for m, u in zip(masses, v, strict=True)) / 2
    binding = [(g * m / r2, r2) for m, r2 in pairs] + [(-kinetic, F(1))]
    beta = 2 * d / (g * pair_sum)
    delta = _linear(binding, -beta, 1)
    if _sign(delta) < 0:
        return "hit"
    if _sign(_linear(delta, 1, -p)) >= 0:
        return None

    inertia = sum(m * r2 for m, r2 in pairs) / (pair_sum * d**2)
    t2 = 1 + (inertia - 1) / p
    barrier = [(a, x * t2) for a, x in _linear(delta, -1, p)] + _linear(delta, -1, -p)
    if _sign(barrier) > 0:
        return "hit"
    if not _sign(delta):
        return "hit"  # A rational equilateral triangle cannot have rational side d.
    if _sign(_linear(delta, 410, -p)) > 0:
        return None
    angular = [_cross(r, u) for r, u in zip(q, v, strict=True)]
    spin = tuple(
        sum(m * x for m, x in zip(masses, col, strict=True)) for col in zip(*angular, strict=True)
    )
    spin2 = _dot(spin, spin)
    ratio = 2 * total * spin2 / (g**2 * pair_sum**3)
    k = _linear(binding, ratio)
    if _sign(k + _linear(delta, 200 / p, -1)) < 0:
        return "hit"
    if _velocity_violation(q, v, g * total, d, delta, p):
        return "hit"
    if p < F(1, 10) or pair_sum < total**2 / 5 or _sign(_linear(delta, 1, -F(1, 10**40))) > 0:
        return None
    if _sign(_linear(k, 1, -1)) > 0:
        return "hit"
    equilateral = len({r2 for _, r2 in pairs}) == 1
    shape2, normal2 = _plane_speeds(q, v, masses, pair_sum, g, d)
    if equilateral:
        if not (normal2**2 / 10**8 <= shape2 <= 10**4 * normal2**2):
            return "hit"
        if not normal2:
            # Only the Kepler motion remains. Equality at rational d is impossible.
            return "stay" if _sign(_linear(binding, beta**2, ratio - 2 * beta)) > 0 else "hit"
    elif _variance_violation(q, v, pairs, pair_sum, inertia, normal2, g * total, d):
        return "hit"
    if all(not _dot(x, spin) for x in q + v):
        # K <= 1-delta², after division by positive binding.
        endpoint = _sign(_linear(binding, beta**2, ratio - 2 * beta))
        if endpoint <= 0 or _shape_velocity(q, v):
            return "hit"
        if _rate_violation(masses, q, v, pairs, spin, delta):
            return "hit"
        return None

    vertical = sum(
        m * (total * _dot(r, spin) ** 2 / d**2 + d * _dot(u, spin) ** 2 / g)
        for m, r, u in zip(masses, q, v, strict=True)
    ) / (pair_sum * spin2)
    slack = F(1000001, 1000000)
    return "hit" if _sign(_linear(k, slack, vertical - slack)) > 0 else None
