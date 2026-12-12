"""Enclose a whole outward and inward flight starting in a certified state box.

See note 37 for the hand joins to the Jacobi equations, torque, first-exit
argument and time integral. Arrival and earlier safety require a separate
proof. All arithmetic is rational with outward rounding. G = 1.
"""

from dataclasses import dataclass
from fractions import Fraction as F

import what_could_be_kept_map as kept
from b_departure import _inputs, _relative
from what_could_be_kept_map import _Iv as Iv


def _atan_inverse(n):
    """Alternating series bracket at 1/n for Machin's formula."""
    lower = sum(F((-1) ** k, (2 * k + 1) * n ** (2 * k + 1)) for k in range(48))
    return Iv(lower, lower + F(1, 97 * n**97))


PI = 16 * _atan_inverse(5) - 4 * _atan_inverse(239)


def _small_angle(z):
    """arcsin(sqrt(z)) for 0 <= z <= 1/2, by its positive series."""
    term = Iv(1)
    total = term
    for i in range(40):
        term = term * z * F((2 * i + 1) ** 2, 2 * (i + 1) * (2 * i + 3))
        total += term
    return z.root() * (total + Iv(0, term.hi))


def _angle(z):
    if z <= F(1, 2):
        return _small_angle(Iv(z))
    return PI / 2 - _small_angle(Iv(1 - z))


def _time(section, peak, momentum2, total):
    """Time to apocentre for one comparison equation, allowing signed momentum2."""
    low = peak * momentum2 / (2 * total * peak - momentum2)
    y = (section - low) / (peak - low)
    if not 0 < y.lo <= y.hi < 1:
        return None
    angle = Iv(_angle(y.lo).lo, _angle(y.hi).hi)
    area = (peak + low) * (PI / 2 - angle) + (peak - low) * (y * (1 - y)).root()
    return area * ((peak + low) / (2 * total)).root()


@dataclass(frozen=True)
class Transit:
    """Distance, elapsed time and specific energy bounds for one complete trip."""

    far: int
    section: Iv
    maximum: Iv
    to_turn: Iv
    elapsed: Iv
    pair_min: F
    pair_max: F
    spin_loss: F
    binding_back: Iv
    margin: F


def _try_trip(masses, pos, vel, energy, far, d):
    i, j = (i for i in range(3) if i != far)
    m, c = masses[i] + masses[j], masses[far]
    total = m + c
    alpha, beta = masses[i] / m, masses[j] / m
    nu = alpha * beta
    product, n, f = masses[i] * masses[j], m * nu, m * c / total
    q, y = _relative(pos, i, j, far, alpha, beta)
    u, v = _relative(vel, i, j, far, alpha, beta)
    gap, section = kept._dot(q, q).root(), kept._dot(y, y).root()
    s = section.lo
    if s <= 2 * gap.hi or gap.lo <= d or kept._dot(y, v).lo <= 0:
        return None
    binding = total / section - kept._dot(v, v) / 2
    if binding.lo <= 0:
        return None
    h = kept._cross_square(y, v).root()
    spin = n * kept._cross_square(q, u).root().lo
    a = kept._up(gap.hi * F(101, 100))
    for _ in range(12):
        if s <= 2 * a or s - a <= d:
            return None
        # |W| <= C/R^4. The same constant bounds the torque times R^3.
        force = kept._up(3 * total * nu * a**2 / (1 - a / s) ** 4)
        high = total + force / s**2
        if high > 2 * total:
            return None
        scale = Iv(total * s).root().lo
        if scale <= 0:
            return None
        delta = kept._up(8 * force / (s * scale))
        minimum = max(0, h.lo - delta)
        ell_lo = minimum**2 - force / s
        ell_hi = (h.hi + delta) ** 2 + force / s
        if ell_hi >= total * s / 2:
            return None
        spin_low = spin - f * delta
        if spin_low <= 0:
            return None
        change = kept._up((2 * h.hi + delta) * delta / (2 * s**2))
        error = kept._up(change + force / (3 * s**3))
        # Bound true outer potential error, and both legs of the work integral.
        psi = total * nu * a**2 / (s - a) ** 3
        pair_binding = kept._down(-energy - f * (binding.hi + 2 * error + change + psi))
        if pair_binding <= 0 or binding.lo <= error:
            return None
        moment = spin_low**2 / n
        disc = product**2 - 2 * pair_binding * moment
        if disc < 0:
            return None
        denom = product + Iv(disc).root().hi
        small = kept._down(moment / denom)
        large = kept._up(denom / (2 * pair_binding))
        if small <= d:
            return None
        if large >= a:
            a = kept._up(large * F(101, 100))
            continue
        end = binding.widen(error)
        radicand = total**2 - 2 * h.square() * end
        if radicand.lo <= 0:
            return None
        maximum = (total + radicand.root()) / (2 * end)
        if maximum.lo <= section.hi:
            return None
        short = _time(section, maximum, ell_lo, total)
        long = _time(section, maximum, ell_hi, total)
        if short is None or long is None or short.lo <= 0:
            return None
        half = Iv(short.lo, long.hi)
        back = binding.widen(2 * error + change)
        margin = kept._down(f * (end.lo - change - psi))
        if margin <= 0 or back.lo <= 0:
            return None
        return Transit(
            far, section, maximum, half, 2 * half, small, large, kept._up(f * delta), back, margin
        )
    return None


def transit(rows, positions, velocities, d=F(1, 1000)):
    """Enclose a safe return, or give None if the test is inconclusive."""
    masses, pos, vel, energy = _inputs(rows, positions, velocities, d)
    for far in range(3):
        proof = _try_trip(masses, pos, vel, energy, far, d)
        if proof:
            return proof
    return None
