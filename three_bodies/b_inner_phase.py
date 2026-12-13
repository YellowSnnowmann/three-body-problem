"""Enclose the inner mean anomaly on re-entry for the eight trips of note 37.

The energy, phase, work and integral estimates are hand joins in note 50.
I read notes 37 and 39, b_transit, b_transit_sample and the Jacobi helpers
in b_departure. Arrival in the input box and validity of any tighter time
or binding intervals are separate inputs. Only the choice of the original
fractions uses floats. All subsequent bounds use rational intervals.
"""

import json
from dataclasses import dataclass
from fractions import Fraction as F

import any_start_map
import b_transit_sample as sample
import what_could_be_kept_map as kept
from b_departure import _inputs, _relative
from b_transit import PI, _angle
from what_could_be_kept_map import _Iv as Iv


@dataclass(frozen=True)
class Phase:
    """Mean anomalies and drift in turns, with an additive error radius in turns."""

    turns: Iv
    initial: Iv
    drift: Iv
    radius: F
    ecc_min: F


def _principal(x, z):
    """Principal argument of x + iz in radians, using the half-angle formula."""
    e = (x.square() + z.square()).root()
    if e.lo <= 0:
        raise ArithmeticError("initial eccentricity not separated from zero")
    half = ((1 - x / e) / 2).meet(Iv(0, 1))
    angle = 2 * Iv(_angle(half.lo).lo, _angle(half.hi).hi)
    if z.lo >= 0:
        return angle
    if z.hi < 0:
        return -angle
    if x.lo <= 0:
        raise ArithmeticError("initial box crosses the principal branch cut")
    return angle.hull(-angle)


def phase(record, elapsed=None, peak_binding=None):
    """Enclose lifted mean anomaly from pericentre on return through the section.

    Optional intervals must enclose the full flight duration and the true
    outer Kepler binding K/R - |V|²/2 at the radial maximum. By default
    both come from note 37, which can leave many possible cycles.
    """
    trip = sample.verify(record)
    rows = any_start_map.draw("litmas", record["number"])
    boxes = [sample._decode(record[key]) for key in ("position", "velocity")]
    masses, pos, vel, _ = _inputs(rows, *boxes, sample.D)
    k = trip.far
    i, j = (t for t in range(3) if t != k)
    m, c = masses[i] + masses[j], masses[k]
    total = m + c
    n, f = masses[i] * masses[j] / m, m * c / total
    q, y = _relative(pos, i, j, k, masses[i] / m, masses[j] / m)
    u, v = _relative(vel, i, j, k, masses[i] / m, masses[j] / m)

    # The conserved total angular momentum transfers the pair spin bound to h.
    h = kept._cross_square(y, v).root().widen(trip.spin_loss / f)
    peak = trip.maximum
    binding = total / peak - h.square() / (2 * peak.square())
    time = trip.elapsed
    if elapsed is not None:
        time = time.meet(elapsed)
    if peak_binding is not None:
        binding = binding.meet(peak_binding)
    if binding.lo <= 0 or time.lo <= 0:
        raise ArithmeticError("positive binding and duration required")

    # F/R³ bounds |I - I*|. P/R³ bounds the inner perturbing acceleration.
    a, s = trip.pair_max, trip.section.lo
    shape = 1 - a / s
    potential = total * (n / m) * a**2 / shape**3
    force = 3 * potential / shape
    tide = 2 * c * a / shape**3
    integral = (Iv(8) / (9 * total * s**3)).root().hi  # One leg from S to maximum.
    cost = f / n * (potential + force * (F(1, 3) + h.hi * s * integral))
    star2 = -2 * (kept.energy(rows) + f * binding) / n
    g = star2.widen(2 * cost / s**3).root()
    if g.lo <= 0:
        raise ArithmeticError("insufficient binding of the inner orbit")

    r = kept._dot(q, q).root()
    g02 = 2 * m / r - kept._dot(u, u)
    if g02.lo <= 0:
        raise ArithmeticError("initial binary not certified elliptic")
    x = 1 - r * g02 / m
    z = kept._dot(q, u) * g02.root() / m
    initial = (_principal(x, z) - z) / (2 * PI)

    # One bound for both the change of eccentricity and the direct phase forcing.
    change = 2 * integral * (2 * tide / g.lo)
    ecc_min = kept._down((x.square() + z.square()).root().lo - change)
    if ecc_min <= 0:
        raise ArithmeticError("eccentricity may reach zero during the excursion")
    error = change * (1 + 1 / ecc_min) + 2 * integral * (3 * g.hi * cost / m)
    radius = kept._up(error / (2 * PI.lo))
    drift = time * star2 * star2.root() / (2 * m * PI)
    return Phase((initial + drift).widen(radius), initial, drift, radius, ecc_min)


if __name__ == "__main__":
    print("Draw, steps, floor(1000 e_min), ceil(10⁶ phase radius in turns)")
    for item in json.loads(sample.DATA.read_text()):
        result = phase(item)
        print(
            item["number"],
            item["steps"],
            (1000 * result.ecc_min) // 1,
            -((-(10**6) * result.radius) // 1),
        )
