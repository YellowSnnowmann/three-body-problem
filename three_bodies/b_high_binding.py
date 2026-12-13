"""Orbit tests on the high binding side, notes 79 to 86, 117, 118, 133, 159 and 167 to 172.

I read the virial identity in note 15 and the radical comparison in
b_critical_energy. The differential inequality, shape estimates and
connections to strict hits and Kepler motion are hand joins. The expressions here are
evaluated in exact rational square classes. The limiting pericentre
comparison is joined by hand to note 159. The signed tilt test uses
the spatial velocity graph and estimates of notes 166 and 167, and the direction test of note 168.
The mixed residual and improved floor use the hand arguments of notes 169 to 172.
"""

from fractions import Fraction as F

from b_critical_energy import _fraction, _rational_sqrt
from b_equilateral_height import violation as _grid_violation
from b_radical_sign import radical_sign as _sign
from b_shape_lines import violation as _signed_violation
from b_tilt_angle import obstruction as _tilt_angle
from b_tilt_angle import rate_geometry as _rate_geometry
from b_tilt_shift import floor_factor as _floor_factor
from b_tilt_shift import local_violation as _local_violation
from b_tilt_shift import violation as _mixed_violation
from b_triangle_tilt_force import violation as _tilt_violation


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


def _clearance_violation(delta, k, variance):
    """Exclude insufficient limiting pericentre clearance for a planar shape.

    Require the high-binding band, positive squared-gap variance and K <= 1.
    Compare delta - sqrt(variance)/5000 with sqrt(1-K) by exact signs.
    """
    left = [*delta, (-F(1, 5000), variance)]
    if _sign(left) <= 0:
        return True
    squared = [(a * b, x * y) for a, x in left for b, y in left]
    return _sign(squared + _linear(k, 1, -1)) <= 0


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


def _angle_obstruction(masses, g, k):
    """Nonzero rational residual independent of both scales, note 118."""
    _, apply_b, metric, rho2 = _rate_geometry(masses)
    u = tuple(3 * x for x in apply_b(g))
    gg, kk, ug = metric(g, g), metric(k, k), metric(u, g)
    uk, gk = metric(u, k), metric(g, k)

    # Represent a + rho*b by (a,b), reducing rho² exactly.
    ww = (metric(u, u) + rho2 * gg, 2 * ug)
    wk2 = (uk**2 + rho2 * gk**2, 2 * uk * gk)
    area = (ww[0] * kk - wk2[0], ww[1] * kk - wk2[1])
    a = (2 * rho2 * area[1] - area[0] - 4 * wk2[0]) / (4 * gg * kk)
    b = (2 * area[0] - area[1] - 4 * wk2[1]) / (4 * gg * kk)
    rho = _rational_sqrt(rho2)
    return a + rho * b if rho is not None else a**2 - rho2 * b**2


def _rate_obstruction(masses, g, k, omega2):
    """Rational residual using unscaled mean-zero gap and rate triples, note 86."""
    inner, apply_b, metric, rho2 = _rate_geometry(masses)
    den = metric(k, k)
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
    angle = _angle_obstruction(masses, g, k)
    if _sign(_linear(delta, 10**24, -abs(angle))) < 0:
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
    if dims == {2} and _grid_violation(q, v, g * total, d, delta):
        return "hit"
    equilateral = len({r2 for _, r2 in pairs}) == 1
    normal = _cross(_diff(q[1], q[0]), _diff(q[2], q[0]))
    if not _dot(normal, spin):
        return "hit"
    shape2, normal2 = _plane_speeds(q, v, masses, pair_sum, g, d)
    if equilateral:
        if not (normal2**2 / 10**8 <= shape2 <= 10**4 * normal2**2):
            return "hit"
        if not normal2:
            # Only the Kepler motion remains. Equality at rational d is impossible.
            return "stay" if _sign(_linear(binding, beta**2, ratio - 2 * beta)) > 0 else "hit"
        if _tilt_violation(rows, g, d):
            return "hit"
        edges = ((0, 1), (0, 2), (1, 2))
        heights = tuple(_dot(normal, _diff(v[j], v[i])) ** 2 for i, j in edges)
        rates = tuple(_dot(_diff(q[j], q[i]), _diff(v[j], v[i])) for i, j in edges)
        angle = _tilt_angle(masses, heights, rates)
        if _sign(_linear(delta, 10**28, -abs(angle))) < 0:
            return "hit"
    elif _variance_violation(q, v, pairs, pair_sum, inertia, normal2, g * total, d):
        return "hit"
    variance = sum(m * (r2 / d**2 - inertia) ** 2 for m, r2 in pairs) / pair_sum
    if not equilateral and _mixed_violation(masses, q, v, g * total, d, delta):
        return "hit"
    factor = _floor_factor(delta, k, variance)
    if factor > 1:
        raised_delta = _linear(delta, factor, 1 - factor)
        if _mixed_violation(masses, q, v, g * total, d * factor, raised_delta):
            return "hit"
    if _sign(_linear(delta, 5, 1 - inertia)) < 0:
        return "hit"
    if _local_violation(masses, q, v, g * total, d, inertia, variance, normal2):
        return "hit"
    if all(not _dot(x, spin) for x in q + v):
        # K <= 1-delta², after division by positive binding.
        endpoint = _sign(_linear(binding, beta**2, ratio - 2 * beta))
        if endpoint <= 0 or _shape_velocity(q, v):
            return "hit"
        if _clearance_violation(delta, k, variance):
            return "hit"
        if _rate_violation(masses, q, v, pairs, spin, delta):
            return "hit"
        if _signed_violation(masses, q, v, spin, g * total / d**3, delta):
            return "hit"
        return None

    vertical = sum(
        m * (total * _dot(r, spin) ** 2 / d**2 + d * _dot(u, spin) ** 2 / g)
        for m, r, u in zip(masses, q, v, strict=True)
    ) / (pair_sum * spin2)
    slack = F(1000001, 1000000)
    return "hit" if _sign(_linear(k, slack, vertical - slack)) > 0 else None
