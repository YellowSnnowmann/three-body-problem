"""Strict hit within seven inner time units from a point or box, note 89.

I read the interval arithmetic in what_could_be_kept_map, the Jacobi
coordinates in b_departure and the force estimate in note 41.
The scalar identities in b_binary_clock.totum.py, the angle estimate,
time integration, and provenance of any input box are joined by hand.
No external paper is used.
"""

from fractions import Fraction as F

from b_critical_energy import _fraction
from b_departure import _relative
from what_could_be_kept_map import _cross_square, _dot, _Iv, _up


def _interval(x):
    if isinstance(x, tuple | list):
        lo, hi = x
        return _Iv(_fraction(lo), _fraction(hi))
    return _Iv(_fraction(x))


def hit_within_orbit(rows, floor=F(1, 1000), gravity=1):
    """True guarantees a strict hit. False leaves the question open.

    Use bodies 0,1 as the binary. Positions and velocities may contain
    exact coordinates or closed (lower, upper) intervals. For each state
    the deadline is 7 sqrt(a³/(G (m₀+m₁))) for its initial inner axis a.
    """
    dims = {len(x) for _, p, v in rows for x in (p, v)}
    if len(rows) != 3 or dims not in ({2}, {3}):
        raise ValueError("expected three bodies in two or three dimensions")
    first, second, third = (_fraction(m) for m, _, _ in rows)
    floor, gravity = _fraction(floor), _fraction(gravity)
    if min(first, second, third, floor, gravity) <= 0:
        raise ValueError("positive masses, floor and gravity required")
    pair = first + second
    alpha, beta, gamma = first / pair, second / pair, third / pair
    kappa = gravity * pair

    def jacobi(index):
        box = [[_interval(x) for x in row[index]] for row in rows]
        return _relative(box, 0, 1, 2, alpha, beta)

    q, y = jacobi(1)
    u, v = jacobi(2)
    r, radius = _dot(q, q).root(), _dot(y, y).root()
    if min(r.lo, radius.lo) <= 0:
        return False
    inverse = 2 / r - _dot(u, u) / kappa
    if inverse.lo <= 0:
        return False
    d = floor * inverse
    if d.lo <= 0:
        return False

    # Normalize to a = kappa = 1. Bound approach along the initial
    # outer direction, allowing the worst acceleration over seven units.
    unit_speed = (kappa * inverse).root()
    if unit_speed.lo <= 0:
        return False
    radial = (_dot(y, v) / radius / unit_speed).lo
    free = (radius * inverse).lo + 7 * min(0, radial) - F(51, 25) * max(alpha, beta)
    cost = 49 * (1 + gamma) / 2
    if free <= 0 or 4 * free**3 <= 27 * cost:
        return False
    distance = free - 9 * cost / (4 * free**2)
    tide = _up(2 * gamma / distance**3)
    if tide > F(1, 1000):
        return False
    spin = (_cross_square(q, u) * inverse / kappa).root().hi
    if d.hi <= F(1, 2):
        return (spin + 29 * tide) ** 2 < d.lo * (2 - (1 + 15 * tide) * d.lo)

    # A separate oscillator estimate also covers circular motion.
    eccentricity = _Iv(max(0, 1 - spin**2)).root().lo
    return 1 - eccentricity + 157 * tide < d.lo
