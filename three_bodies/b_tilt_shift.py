"""Exact mixed spatial obstruction for notes 169 to 172.

The transport of the quarter turn, the sign of the orientation and the
survival inequality are hand joins to those notes. No external sources.
"""

from fractions import Fraction as F

from b_clock_interval import Interval
from b_critical_energy import _fraction
from b_tilt_angle import rate_geometry
from b_tilt_radical import Scalar
from b_tilt_triples import triples


def turn_coefficient(masses, v, orientation):
    """Return J v / sqrt(3) on the weighted mean-zero plane in pair order 01,02,12."""
    a, b, c = map(_fraction, masses)
    if orientation not in (-1, 1):
        raise ValueError("expected a nonzero orientation sign")
    _, _, metric, _ = rate_geometry((a, b, c))
    factor = orientation * (a * b + a * c + b * c) / (2 * (a + b + c) * a)
    first = -factor * metric((0, 1, -a / b), v)
    second = factor * metric((1, 0, -a / c), v)
    return first, second, -a / c * first - a / b * second


def residual(masses, g, raw_k, y, orientation, gm, floor):
    """Return (3/2+rho) times the vector on the left of note 169 (1)."""
    _, apply_b, _, rho2 = rate_geometry(masses)
    rho = Scalar.root(rho2, rho2)
    alpha = Scalar.alpha(rho2)
    root3 = Scalar.root(3, rho2)
    scale = Scalar.root(1 / (_fraction(gm) * _fraction(floor)), rho2)
    bg = apply_b(g)
    xg = tuple(9 / rho2 * b - a for b, a in zip(bg, g, strict=True))
    jx = turn_coefficient(masses, xg, orientation)
    k = tuple(scale * r - root3 * j for r, j in zip(raw_k, jx, strict=True))
    correction = 3 * (rho2 + 12) / (2 * rho2)
    shifted = tuple(a + correction * b for a, b in zip(y, bg, strict=True))
    pk = tuple((9 + 3 * rho) * b - rho2 * a for a, b in zip(k, apply_b(k), strict=True))
    qk = tuple(p - (9 + 6 * rho) * a for p, a in zip(pk, k, strict=True))
    jq = turn_coefficient(masses, qk, orientation)
    return tuple(
        alpha * p + root3 * j + 3 * (F(3, 2) + rho) * b
        for p, j, b in zip(pk, jq, apply_b(shifted), strict=True)
    )


def violation(masses, positions, velocities, gm, floor, delta):
    """Test the strict reverse of note 169 (1) inside its mass and binding band."""
    _, _, _, rho2 = rate_geometry(masses)
    error = sum(a * Scalar.root(x, rho2) for a, x in delta)
    return _exceeds(masses, positions, velocities, gm, floor, 10**40 * error * error)


def _exceeds(masses, positions, velocities, gm, floor, tolerance2):
    g, raw_k, y, orientation = triples(masses, positions, velocities, gm, floor)
    if not orientation:
        return True
    _, _, metric, rho2 = rate_geometry(masses)
    value = residual(masses, g, raw_k, y, orientation, gm, floor)
    s2 = max(metric(g, g), metric(y, y))
    denominator = F(3, 2) + Scalar.root(rho2, rho2)
    return (metric(value, value) - s2 * denominator * denominator * tolerance2).sign() > 0


def local_violation(masses, q, v, gm, floor, inertia, variance, normal2):
    """Apply note 172 at the rational approximation (1+I)/2 to the size.

    q,v must be centred. The caller checks the original high-binding band
    and 1 <= I <= 1+5 delta. The new length unit need not be a safe floor.
    """
    factor = (1 + inertia) / 2
    unit = factor * floor
    a, b, c = masses
    scale = _fraction(a + b + c) / (a * b + b * c + c * a)
    speed2 = (
        scale * unit / gm * sum(m * sum(x * x for x in u) for m, u in zip(masses, v, strict=True))
    )
    rate = scale * sum(
        m * sum(x * y for x, y in zip(r, u, strict=True))
        for m, r, u in zip(masses, q, v, strict=True)
    )
    eta2 = (
        (inertia / factor**2 - 1) ** 2
        + rate**2 / (gm * unit)
        + (speed2 - 1) ** 2
        + variance / factor**4
        + (normal2 * factor) ** 2
    )
    return _exceeds(masses, q, v, gm, unit, 10**44 * eta2)


def floor_factor(delta, spin_product, variance):
    """Lower bound the minimum future gap under survival in the band of note 171.

    Requires 0 < delta <= 10^-40 and K <= 1. Use the original floor as unit.
    """

    def enclose(terms, bits):
        return sum(a * Interval(x, bits).root() for a, x in terms)

    bits = 256
    while True:
        error = enclose(delta, bits)
        defect = 1 - enclose(spin_product, bits)
        upper = defect.hi + variance
        if (
            error.lo > 0
            and max(error.hi - error.lo, defect.hi - defect.lo) <= max(upper, error.lo**4) / 2
        ):
            radius = Interval(max(upper, error.lo**4), bits).root().hi
            return max(F(1), Interval(1 / (1 - error.lo) - 16 * radius, bits).lo)
        bits *= 2
