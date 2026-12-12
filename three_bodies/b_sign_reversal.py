"""Check the change of both energy signs during draw 1181's safe ascent.

Note 43 joins these rational checks to Newton's equations and the integrated
speed comparison by hand. It uses the exterior argument of note 37. Arrival
and safety to the stored boxes are inputs unless --replay is used, in which
case the existing ellipsoid solver's soundness is still a hand join.
The separate reversal_count checks the rational inequalities of note 43
for the perturbed family, assuming the circuit estimates of note 21.
"""

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction as F

import any_start_map
import b_transit_sample as sample
import what_could_be_kept_map as kept
from b_departure import _inputs, _relative

DATA = sample.DATA.with_name("b_sign_reversal.json")
STEPS = (6656, 6720, 7104, 20480)


@dataclass(frozen=True)
class Section:
    """Jacobi quantities at one outgoing box, with body 1 far."""

    time: F
    radius: kept._Iv
    gap: kept._Iv
    speed: kept._Iv
    outer_spin: kept._Iv
    pair_spin: kept._Iv
    kepler: kept._Iv
    margin: kept._Iv


def _require(test, message):
    if not test:
        raise ArithmeticError(message)


def _section(rows, record):
    boxes = [sample._decode(record[key]) for key in ("position", "velocity")]
    m, x, v, _ = _inputs(rows, *boxes, sample.D)
    mass = m[0] + m[2]
    q, y = _relative(x, 0, 2, 1, m[0] / mass, m[2] / mass)
    u, velocity = _relative(v, 0, 2, 1, m[0] / mass, m[2] / mass)
    gap, radius = kept._dot(q, q).root(), kept._dot(y, y).root()
    speed = kept._dot(y, velocity) / radius
    kepler = kept._dot(velocity, velocity) / 2 - 1 / radius
    pair = m[0] * m[2] * (kept._dot(u, u) / (2 * mass) - 1 / gap)
    outer_spin = kept._cross_square(y, velocity).root()
    pair_spin = m[0] * m[2] / mass * kept._cross_square(q, u).root()
    return Section(
        F(record["time"]),
        radius,
        gap,
        speed,
        outer_spin,
        pair_spin,
        kepler,
        pair - kept.energy(rows),
    )


def _bridge(rows, start, end, peak):
    """Exclude the first zero of radial speed before the end box."""
    m0, m1, m2 = (row[0] for row in rows)
    mass = m0 + m2
    p, q = m2 / mass, m0 / mass
    a, s = F(9, 5), start.radius.lo
    _require(mass + m1 == 1 and p >= q, "mass convention")
    _require(start.gap.hi < a and s > p * a and start.speed.lo > 0, "outgoing section")
    potential = q / (s - p * a) + p / (s + q * a)
    _require(m0 * m2 / a + mass * m1 * potential < -kept.energy(rows).hi, "pair size")
    _require(potential - start.speed.lo**2 / 2 < F(1, peak), "minimum turn radius")
    _require(start.radius.hi < peak / 2, "upper half of ascent")
    duration = end.time - start.time
    _require(duration > 0 and duration**2 < peak * (peak / 2 - p * a) ** 2, "time to turn")


def _descent(rows, start, last, trip):
    """Extend the inward leg from the note 37 section down to R = 3."""
    m0, m1, m2 = (row[0] for row in rows)
    mass, product = m0 + m2, m0 * m2
    n, f = product / mass, mass * m1
    p, q = m2 / mass, m0 / mass
    a, s, high = F(9, 5), F(3), F(238)
    cap, loss, binding = F(17, 10), F(2, 5), F(1, 1000)
    _require(s < start.radius.lo <= start.radius.hi < F(31, 10), "return target")
    _require(237 < last.radius.lo <= last.radius.hi < high, "inward section")
    _require(
        trip.pair_max < a and 0 < trip.binding_back.lo <= trip.binding_back.hi < binding, "re-entry"
    )
    potential = q / (s - p * a) + p / (s + q * a)
    _require(
        s - p * a > sample.D and product / a + f * potential < -kept.energy(rows).hi, "inner size"
    )
    _require(last.outer_spin.hi + trip.spin_loss / f + loss < cap, "outer angular momentum")
    spin = last.pair_spin.lo - trip.spin_loss - f * loss
    _require(spin > 0 and spin**2 > 2 * n * product * F(3, 25), "inner spin floor")

    def lower(radius):
        return 2 * radius / (radius + p * a) - 2 * binding * radius - cap**2 / radius

    slow, fast = F(7, 10), F(6, 5)
    _require(lower(s) > slow**2 and min(lower(F(10)), lower(high)) > fast**2, "radial speed")
    torque = (
        F(3, 2)
        * p
        * q
        * a**2
        * sum(x * (2 - x * a / s) / (2 * (1 - x * a / s) ** 2) for x in (p, q))
    )
    _require((2 * torque) ** 2 < (3 * slow * loss) ** 2 * s**3, "outer spin loss")

    # Bound the time from re-entry to the first section on descent.
    upper_time = F(2, 3) * (
        high * kept._Iv(high).root().hi / fast + 10 * kept._Iv(10).root().hi / slow
    )
    _require(237 - p * a > 235 and F(31, 10) - p * a < 3, "time comparison radii")
    lower_time = (
        F(2, 3)
        * (235 * kept._Iv(235).root().lo - 3 * kept._Iv(3).root().hi)
        / kept._Iv(2).root().hi
    )
    _require(lower_time > 1690 and upper_time < 2100, "descent duration")


def records():
    """Three earlier sections and the sharper transit input from note 37."""
    later = [r for r in json.loads(sample.DATA.read_text()) if r["number"] == 1181]
    return json.loads(DATA.read_text()) + later


def _replay(boxes):
    """Check all accepted steps from the original draw in a single pass."""
    any_start_map.load()
    mod = any_start_map.LOADED["any"]
    start, _, near = mod._read(any_start_map.draw("litmas", 1181), None, "1/1000", mod._G)
    with mod._ell._keep(224):
        run = mod._settled._Watched(start.bodies, start.strength, 224)
        close = (near / run.length).value
        for record in boxes:
            while run.steps < record["steps"]:
                run, hit = mod._settled._advance(run, None, close, near, lambda: None)
                _require(hit is None, f"uncertified separation at step {run.steps}")
            now = run.now()
            fresh = dict(
                number=1181,
                bits=224,
                steps=run.steps,
                time=str(run.clock().value),
                position=sample._encode(sample._bounds(now, "place")),
                velocity=sample._encode(sample._bounds(now, "velocity")),
            )
            _require(fresh == record, f"changed prefix at step {run.steps}")


def check(boxes, *, replay=False):
    """Verify the reversal, strict outward motion and the finite return."""
    _require(
        tuple(r["steps"] for r in boxes) == STEPS
        and all(r["number"] == 1181 and r["bits"] == 224 for r in boxes),
        "expected the four draw 1181 sections",
    )
    if replay:
        _replay(boxes)
    rows = any_start_map.draw("litmas", 1181)
    x, y, z, w = (_section(rows, r) for r in boxes)
    _require(x.radius.lo > 11 * x.gap.hi and x.speed.lo > F(691, 1000), "initial geometry")
    _require(x.kepler.lo > F(667, 10**6) and x.margin.hi < -F(1462, 10**8), "first signs")
    _require(y.kepler.hi < -F(969, 10**6) and y.margin.lo > F(4072, 10**8), "second signs")
    _bridge(rows, x, y, F(17, 2))
    _bridge(rows, y, z, F(68))
    early, late = map(sample.verify, boxes[2:])
    _require(early.far == late.far == 1, "far body")
    _require(0 < w.time - z.time < early.to_turn.lo, "overlap on strict ascent")
    _require(1027 < late.maximum.lo <= late.maximum.hi < 1028, "turn")
    _require(72142 < w.time + late.elapsed.lo <= w.time + late.elapsed.hi < 72173, "return")
    _descent(rows, x, w, late)
    return x, y, z, w


def reversal_count(scale):
    """Lower bound for the number of outward legs with both sign reversals in note 43."""
    if type(scale) is not int or scale < 10**8:
        raise ValueError("expected an integer N >= 10^8")
    x, y = F(8, 17), F(15, 17)
    a, c = F(16, 7), F(9, 7)
    xx, yy = a**2 / 2 + 2 * c**2, (a**2 - c**2) / 2
    mean = (3 * (x**2 * xx + y**2 * yy) - xx - yy) / 48
    raw = F(1, 200)
    m = mean - raw
    _require(x**2 + y**2 == 1 and m == F(56159, 16993200), "initial mean")
    cost = 60_000_000
    count = m * scale**2 // cost
    _require(count >= 1 and 2 * count * 30_000_000 <= m * scale**2, "circuits")
    n = F(scale)
    _require(-F(21, 32) + F(4, 3) * (2 / n**2 + raw / n**6) < -F(1, 2), "energy")
    _require(12 + 6 * raw / n**4 < 30 and F(3, 2) * m < 1, "initial region")

    # Inner eccentricity, semimajor axis, and moments in note 43.
    _require(2 * 6912 * count / n**3 < 1 / (1000 * n), "inner eccentricity")
    _require(F(2, 3) * 40 * 6 * a < 400 and 400 / n**2 + 6 / (1000 * n) < 1 / n, "inner ellipse")
    _require(12 + F(7, 2) * 12 <= 54 and F(5, 2) * 36 <= 90, "moment matrix")
    # Outer eccentricity and angular momentum at the minima.
    _require(F(3, 5) / n**2 + 2 * 31104 * count / n**4 < 1 / n**2, "outer eccentricity")
    _require(2160 * count / n**3 * F(3, 4) / n < 1 / (1000 * n**2), "scaled momentum")
    _require((1 + F(13, 3000)) / 25 < 1 and 6000 / n**3 < 1 / n**2, "direction and radius")
    _require(F(1, 3) - 1 / n**2 > F(1, 4) and 4 * n**2 + 6000 / n < 2 * n**6, "before maximum")
    _require(1000 * (F(1, 108) - 6 / n**3) > 8, "binary rotation")
    change = F(9, 16) * (108 / n + 2160 / n**2)
    _require(change < F(1, 1000) and raw - m / 2 - change > F(1, 500), "outgoing sign")
    return count


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", action="store_true")
    sections = check(records(), replay=parser.parse_args().replay)
    print("step, time, R, outer specific Kepler energy x 10^8, pair margin x 10^8")
    for step, state in zip(STEPS, sections, strict=True):
        print(
            step,
            sample._interval(state.time, state.time),
            sample._interval(state.radius.lo, state.radius.hi),
            sample._interval(state.kepler.lo, state.kepler.hi, 10**8),
            sample._interval(state.margin.lo, state.margin.hi, 10**8),
        )
    print("Guaranteed outward reversals in the separate N = 10^8 family", reversal_count(10**8))
