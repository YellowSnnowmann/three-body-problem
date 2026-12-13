"""Rational angle obstruction for spatial tilt, note 168.

The metric is joined to note 86 by hand. The eigenvalue calculation,
nonvanishing over the mass field and dynamical bound are hand joins to
notes 118, 167 and 168. No external sources are used.
"""

from b_critical_energy import _fraction, _rational_sqrt


def rate_geometry(masses):
    """Return the gap metric and operators of note 86 section 1."""
    masses = tuple(map(_fraction, masses))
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
            ((total - m) / total) * a + (m / (2 * total)) * (sum(y) - a)
            for m, a in zip(missing, y, strict=True)
        )

    def metric(y, z):
        return (1 / x) * inner(y, tuple(a - b for a, b in zip(z, apply_b(z), strict=True)))

    return inner, apply_b, metric, 9 * x


def obstruction(masses, heights, rates):
    """Return F for rational triples in pair order 10,20,21.

    Heights are squared normal velocity differences. Rates are pair dot
    products of displacement and velocity. Require the mass band of note
    80 and nonconstant triples. Independent common factors are immaterial.
    """
    inner, apply_b, metric, rho2 = rate_geometry(masses)

    def center(values):
        v = tuple(map(_fraction, values))
        mean = inner(v, (1, 1, 1))
        if all(x == mean for x in v):
            raise ValueError("nonconstant triples required")
        return tuple(x - mean for x in v)

    d = apply_b(center(heights))
    k = center(rates)
    bk = apply_b(k)
    dd, kk = metric(d, d), metric(k, k)
    # P k = p + rho * t, Q k = P k - (9+6rho) k.
    p = tuple(9 * x - rho2 * y for x, y in zip(bk, k, strict=True))
    t = tuple(3 * x for x in bk)
    a, b, c = metric(p, d), metric(t, d), metric(k, d)
    area0 = (metric(p, p) + rho2 * metric(t, t)) * dd - a**2 - rho2 * b**2
    area1 = 2 * (metric(p, t) * dd - a * b)
    x, y = a - 9 * c, b - 6 * c
    # Multiply the area square by alpha squared, then subtract [Qk,d]^2.
    f0 = ((2 * rho2 * area1 - area0) / 4 - x**2 - rho2 * y**2) / (dd * kk)
    f1 = ((2 * area0 - area1) / 4 - 2 * x * y) / (dd * kk)
    rho = _rational_sqrt(rho2)
    return f0 + rho * f1 if rho is not None else f0**2 - rho2 * f1**2
