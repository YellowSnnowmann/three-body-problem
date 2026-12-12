"""A time and phase enclosure from one distant outgoing box. See notes 49 and 50.

I read notes 18, 37, 39 and 42, b_transit and the Jacobi helpers in
b_departure. The hand joins are the assumed ellipsoid prefixes of note
37, the moment estimates, radial comparison and angle transport. The
original draw generator uses floats only for choosing the fractions.
"""

import json
from dataclasses import dataclass
from fractions import Fraction as F
from math import comb

import any_start_map
import b_inner_phase
import b_transit_sample as sample
import what_could_be_kept_map as kept
from b_departure import _inputs, _relative
from b_transit import PI, _angle
from what_could_be_kept_map import _dot as dot
from what_could_be_kept_map import _Iv as Iv


def _scale(w, x):
    return [w * t for t in x]


def _sum(x, y):
    return [a + b for a, b in zip(x, y, strict=True)]


def _length(x):
    return sum(t.square() for t in x).root()


def _frame(q, u, m):
    """Pericentre axes of the ellipse, both scaled to the corresponding semiaxes."""
    r = _length(q)
    a = m / (2 * m / r - dot(u, u))
    c = _sum(_scale(a / r - 1, q), _scale(-a * dot(q, u) / m, u))
    e = _length(c) / a
    if e.lo <= 0 or e.hi >= 1:
        raise ArithmeticError("expected noncircular ellipse")
    x = _scale(1 / e, c)
    cs = (1 - r / a) / e
    sn = dot(q, u) / ((m * a).root() * e)
    z = _sum(_scale(sn, _sum(q, c)), _scale(cs * r * (a / m).root(), u))
    return x, z, c, e, cs, sn, a


def _mean(frame, direction, radius, skew):
    """Quadrupole and octupole together, divided by the mass factor nu."""
    x, z, c = frame[:3]

    def quad(p):
        return (3 * dot(direction, p).square() - dot(p, p)) / 2

    def cubic(p):
        s = dot(direction, p)
        return (
            5 * dot(direction, c) * s.square() - dot(direction, c) * dot(p, p) - 2 * s * dot(c, p)
        ) / 2

    second = (quad(x) + quad(z)) / 2 + 2 * quad(c)
    third = -F(5, 2) * cubic(c) - F(15, 8) * (cubic(x) + cubic(z))
    return (second + skew * third / radius) / (radius.square() * radius)


def _launch_boundary(frame, direction, velocity, radius, m):
    """Contract the zero mean primitive of the second moment with the tide rate."""
    x, z, c, e, cs, sn, a = frame
    v = dot(direction, velocity)

    def rate(p, q):
        dp, dq = dot(direction, p), dot(direction, q)
        return F(3, 2) * (
            v * (dot(p, q) - 5 * dp * dq) + dp * dot(velocity, q) + dq * dot(velocity, p)
        )

    h = -rate(c, c)
    a1, b1 = -2 * rate(c, x), -2 * rate(c, z)
    a2, b2 = (rate(x, x) - rate(z, z)) / 2, rate(x, z)
    sn2, cs2 = 2 * sn * cs, 2 * cs.square() - 1
    sn3, cs3 = sn2 * cs + cs2 * sn, cs2 * cs - sn2 * sn
    part = (a1 - e * (h + a2 / 2)) * sn - (b1 - e * b2 / 2) * (cs + e / 2)
    part += ((a2 - e * a1 / 2) * sn2 - (b2 - e * b1 / 2) * cs2) / 2
    part -= e * (a2 * sn3 - b2 * cs3) / 6
    return part * a * (a / m).root() / radius.square().square()


def _work_error(s, peak, a, r, m, nu, skew, h, g):
    """Upper bound on the specific work error, with the mass factor restored."""
    c = 1 - m
    root = Iv(s).root().lo
    b = a / s
    tau = (Iv(a**3) / m).root().hi
    z = tau / (s * root)
    # Throughout the ascent R^(1/2) |V| <= 3/2 and R^2 |V'| <= 1.01.
    # Use the bound on the one-leg integral in note 50.
    ratio = (s / peak.lo) ** 3
    # Integral of R^-6, in units of s^(-9/2), using the turn at peak.
    x = s / peak.lo
    y = 1 - s / peak.hi
    factor = (
        2
        * Iv(y / (2 * g)).root().hi
        * sum(comb(4, k) * y**k * x ** (4 - k) / (2 * k + 1) for k in range(5))
    )
    factor = min(factor, 1)
    change = c * z
    mean = (factor + ratio) * (85 + 265 * abs(skew) * b) * change
    # Cost of the Q' term at maximum, both Q'' terms, then integral remainders.
    quad = 3 * F(63, 10) * z * ratio * h / root
    quad += 31 * 14 * z**2 * (1 + ratio)
    quad += factor * (310 * 14 * z**2 + (F(9, 2) * 810 * z + 31 * 4000 * z**2) * change)
    cubic = abs(skew) * b * z * (6 * 13 * (1 + ratio) + factor * (51 * 13 + 6 * 2300 * change))
    # Spatial terms of degree at least four, split radial and angular travel.
    high = 5 * (1 - 3 * nu) * (r / a) ** 4 * b**2 * (F(1, 5) + h / root) / (1 - r / s) ** 6
    return kept._up(nu * a**2 / s**3 * (mean + quad + cubic + high))


def _duration(s, binding, j):
    """Twice the comparison flight time at fixed true peak binding and spin."""
    diameter = 1 / binding
    low = j / (1 + (1 - 2 * j * binding).root())
    y = (s - low) / (diameter - 2 * low)
    if not 0 < y.lo <= y.hi < 1:
        raise ArithmeticError("bad radius fraction")
    angle = Iv(_angle(y.lo).lo, _angle(y.hi).hi)
    return (
        2
        * (diameter / 2).root()
        * (diameter * (PI / 2 - angle) + (diameter - 2 * low) * (y * (1 - y)).root())
    )


@dataclass(frozen=True)
class Clock:
    """Intervals for true Kepler binding at the maximum and duration of the full trip."""

    binding: Iv
    elapsed: Iv
    phase: b_inner_phase.Phase

    def counts(self):
        """Number of minima, maxima, and sign of the binary radial speed on re-entry."""

        def half(angle):
            index = (2 * angle.lo) // 1
            if not index < 2 * angle.lo <= 2 * angle.hi < index + 1:
                raise ArithmeticError("phase may meet a binary extremum")
            return index

        first, last = half(self.phase.initial), half(self.phase.turns)
        return last // 2 - first // 2, (last + 1) // 2 - (first + 1) // 2, (-1) ** (last % 2)


def clock(record):
    """Refine the transit of note 37 at total mass and G one."""
    trip = sample.verify(record)
    rows = any_start_map.draw("litmas", record["number"])
    boxes = [sample._decode(record[key]) for key in ("position", "velocity")]
    masses, pos, vel, _ = _inputs(rows, *boxes, sample.D)
    k = trip.far
    i, j = (idx for idx in range(3) if idx != k)
    m, c = masses[i] + masses[j], masses[k]
    if m + c != 1:
        raise ValueError("unit total mass required")
    alpha, beta = masses[i] / m, masses[j] / m
    nu, skew = alpha * beta, alpha - beta
    q, y = _relative(pos, i, j, k, alpha, beta)
    u, v = _relative(vel, i, j, k, alpha, beta)
    sec, peak, r = trip.section, trip.maximum, trip.pair_max
    s = sec.lo
    root = Iv(s).root().lo
    psi = nu * r**2 / (1 - r / s) ** 3
    force = kept._up(3 * nu * r**2 / (1 - r / s) ** 4)
    h0 = kept._cross_square(y, v).root()
    h = h0.hi + trip.spin_loss / (m * c)
    speed = (dot(y, v) / sec).hi
    # Integrate the torque from launch to the maximum. R'' <= -1/(2R²).
    torque = 3 * psi / 2
    cost = min(1 / (s * root), 2 * speed / s)
    j = h0.widen(torque * cost).square()
    binding = 1 / peak - j / (2 * peak.square())
    # Upper bound on osculating semimajor axis from the local energy estimate.
    local = force * (F(1, 3) + h / root) + psi
    a = kept._up(-m * nu * m / (2 * (kept.energy(rows).hi + m * c * (binding.hi + local / s**3))))
    if min(a, binding.lo) <= 0 or 2 / (1 - r / s) ** 3 > F(23, 10):
        raise ArithmeticError("binary or tide bound failed")
    g = kept._down(1 - h**2 / s - force / s**2)
    if g <= F(1, 2) or force / s**2 > F(1, 100):
        raise ArithmeticError("outer acceleration bound failed")
    if force * (F(1, 3) + h / root) / s**2 > F(1, 8):
        raise ArithmeticError("outer velocity bound failed")
    # Integrate 1/R^3 with the improved radial comparison.
    w = Iv(1 / s - 1 / peak.hi).root().hi
    leg = 2 * (w**3 / 3 + w / peak.lo) / Iv(2 * g).root().lo
    j = h0.widen(torque * min(cost, speed / (s * g), leg)).square()
    # Jerk of the outer orbit. Use the pair cancellation in velocity.
    jerk = 3 / (1 - r / s) ** 3 + 6 * nu * Iv(m * a / s).root().hi / (1 - r / s) ** 4
    if jerk > 4:
        raise ArithmeticError("outer jerk bound failed")
    frame = _frame(q, u, m)
    direction = _scale(1 / sec, y)
    start = 1 / sec - dot(v, v) / 2
    base = start + nu * (
        _mean(frame, direction, sec, skew) + _launch_boundary(frame, direction, v, sec, m)
    )
    d0 = _sum(_scale(dot(v, v), y), _scale(-dot(y, v), v))
    d0 = _sum(d0, _scale(-1, direction))
    dr = force * (F(3, 2) + h / root) / s**2
    end_dir = [(-t / (1 - j / peak)).widen(dr / (1 - j.hi / peak.lo)) for t in d0]
    error = _work_error(s, peak, a, r, m, nu, skew, h, g)
    binding = binding.meet((base - nu * _mean(frame, end_dir, peak, skew)).widen(error))
    dt = Iv(2 * (1 / s - 1 / peak.hi) / g**3).root().hi * (force + 2 * h * torque / root)
    # On this rectangle the duration decreases in each of the three inputs.
    if j.hi >= s or min(2 * x * (1 - binding.hi * x) for x in (s, sec.hi)) <= j.hi:
        raise ArithmeticError("clock rectangle crosses a turning point")
    lower = _duration(Iv(sec.hi), Iv(binding.hi), Iv(j.hi))
    upper = _duration(Iv(s), Iv(binding.lo), Iv(j.lo))
    elapsed = trip.elapsed.meet(Iv(lower.lo, upper.hi).widen(dt))
    phase = b_inner_phase.phase(record, elapsed, binding)
    # The anomaly is strictly increasing, including at extrema of r.
    perturb = 2 * c * r / ((1 - r / s) ** 3 * s**3)
    g_min = Iv(m / a).root().lo
    if g_min**4 <= 2 * m * perturb * (1 + 1 / phase.ecc_min):
        raise ArithmeticError("anomaly may reverse")
    return Clock(binding, elapsed, phase)


def _bounds(interval, scale):
    return (interval.lo * scale) // 1, -((-interval.hi * scale) // 1)


if __name__ == "__main__":
    print("Draw, steps, elapsed x 1000, return phase x 1000, minima, maxima, radial sign")
    for rec in json.loads(sample.DATA.read_text()):
        val = clock(rec)
        print(
            rec["number"],
            rec["steps"],
            _bounds(val.elapsed, 1000),
            _bounds(val.phase.turns, 1000),
            *val.counts(),
        )
