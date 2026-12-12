"""Whole exterior hit and clearance tests for an eccentric binary, notes 87 and 88.

I read the moment and acceleration bounds in notes 18 and 41. The joins
to Newton's equations, averaging, error bounds and periapse passages in
notes 87 and 88 are by hand. A clear return gives no verdict after re-entry.
No floating arithmetic or integration is used.
"""

from fractions import Fraction as F
from math import isqrt

from b_critical_energy import _fraction, _rational_sqrt
from b_high_binding import _cross, _diff, _dot


def _scale(x, v):
    return tuple(x * a for a in v)


def _minimum(inv_radius, speed2, c0, c1, end):
    """Minimize on the interval where P(z) = inv_radius - speed2*z*(1-z/2) >= 0."""

    def value(z):
        i0 = inv_radius * z - speed2 * z**2 / 2 + speed2 * z**3 / 6
        i1 = inv_radius * z**2 / 2 - speed2 * z**3 / 3 + speed2 * z**4 / 8
        return c0 * i0 + c1 * i1

    trial = [F(0), value(end)]
    if c1 and 0 < -c0 / c1 < end:
        trial.append(value(-c0 / c1))
    return min(trial)


def _escape_end(radius, speed2):
    """Round down the smaller root of P to within 1/radius."""
    x = 1 - 2 / (radius * speed2)
    scale = 1 << radius.numerator.bit_length()
    n = isqrt(x.numerator * scale**2 // x.denominator)
    if n**2 * x.denominator < x.numerator * scale**2:
        n += 1
    return 1 - F(n, scale)


def classify(rows, floor=F(1, 1000), gravity=1):
    """Use bodies 0,1 as binary. Return 'hit', 'clear return', 'clear escape' or None.

    A hit is strict. A clear escape is permanent with no hit. A clear
    return is safe only until the third body's inbound crossing of its
    original radius. The fast exact test needs rational initial Jacobi
    lengths. None means the test did not decide this input.
    """
    dims = {len(x) for _, q, v in rows for x in (q, v)}
    if len(rows) != 3 or dims not in ({2}, {3}):
        raise ValueError("three rows in a common dimension two or three required")
    m1, m2, m3 = (_fraction(m) for m, _, _ in rows)
    gravity, floor = _fraction(gravity), _fraction(floor)
    if min(m1, m2, m3, gravity, floor) <= 0:
        raise ValueError("positive masses, gravity and hit distance required")
    pair = m1 + m2
    total = pair + m3
    kappa, mu = pair / total, m3 / total

    def relative(index):
        p, q, third = (
            tuple(map(_fraction, row[index])) + (F(0),) * (3 - len(row[index])) for row in rows
        )
        return _diff(q, p), _diff(
            third, tuple((m1 * a + m2 * b) / pair for a, b in zip(p, q, strict=True))
        )

    q, y = relative(1)
    u, v = relative(2)
    r = _rational_sqrt(_dot(q, q))
    distance = _rational_sqrt(_dot(y, y))
    if not r or not distance:
        return None
    inverse_axis = 2 / r - _dot(u, u) / (gravity * pair)
    if inverse_axis <= 0:
        return None
    radius, d = distance * inverse_axis, floor * inverse_axis
    if radius < 10**12 or d > F(19, 20) or kappa < F(1, 4):
        return None

    # The normalized velocity, spins and radial speed have a common
    # factor sqrt(lam). It cancels from all comparisons and products.
    lam = 1 / (inverse_axis * gravity * total)
    normal = _scale(1 / distance, y)
    speed = _dot(v, normal)
    speed2 = lam * speed**2
    if speed <= 0 or speed2 * radius > 4 or speed2 * radius**4 < 2000**2:
        return None
    h = _scale(inverse_axis, _cross(y, v))
    if lam * _dot(h, h) > 16:
        return None
    spin = _scale(inverse_axis, _cross(q, u))
    spin2 = lam * _dot(spin, spin)
    ecc = _diff(_scale(lam / kappa, _cross(u, spin)), _scale(1 / r, q))
    if not F(1, 100) <= _dot(ecc, ecc) <= F(81, 100):
        return None

    # In the transition strip use the mean potential of note 18.
    # Even without a sign we can sometimes prove a hit on ascent.
    polynomial_speed2 = speed2
    if speed2 * radius < 2 * (1 - 26 / radius):
        outcome, end = "clear return", F(2)
    elif speed2 * radius > 2 * (1 + 26 / radius):
        outcome, end = "clear escape", _escape_end(radius, speed2)
    else:
        nu = m1 * m2 / pair**2
        mean = (
            1 - _dot(ecc, ecc) - lam * _dot(spin, normal) ** 2 / kappa + 5 * _dot(ecc, normal) ** 2
        ) / 2
        trace = 1 + 3 * _dot(ecc, ecc) / 2
        energy = (speed2 + lam * _dot(h, h) / radius**2) / 2 - 1 / radius
        corrected = energy - nu * (3 * mean - trace) / (2 * radius**3)
        error = 120000 * nu / radius**4
        polynomial_speed2 = min(speed2, 2 / radius)
        if corrected < -error:
            outcome, end = "clear return", F(2)
        elif corrected > error:
            outcome, end = "clear escape", F(1)
        else:
            outcome, end = None, F(1)

    perp = _cross(spin, ecc)
    drift = _cross(h, normal)
    x, y0 = _dot(ecc, normal), _dot(perp, normal)
    c0 = 15 * mu * lam * speed * x * y0
    c1 = 15 * mu * lam * speed2 * (_dot(ecc, drift) * y0 + x * _dot(perp, drift))
    margin = spin2 - kappa * d * (2 - d)
    estimate = margin + _minimum(1 / radius, polynomial_speed2, c0, c1, end)
    if estimate**2 * radius**5 <= 10**16:
        return None
    return outcome if estimate > 0 else "hit"
