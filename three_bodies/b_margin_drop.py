"""Exact inputs for the consecutive-turn argument for draw 554 in note 37.

This uses two boxes on the same trajectory. The full replay in b_transit_sample
checks both from time zero. Hand joins are the first-exit estimates of note 37,
the exclusion of intervening turns from the time and torque bounds below,
and the connection of the computed margin to Newton's conserved energy.
"""

import json
from fractions import Fraction as F

import any_start_map
import b_transit_sample as sample
import what_could_be_kept_map as kept
from b_departure import _relative


def _check(test, message):
    if not test:
        raise ArithmeticError(message)


def _momentum(record, masses):
    outer = []
    for name in ("position", "velocity"):
        box = [[kept._Iv(lo, hi) for lo, hi in vector] for vector in sample._decode(record[name])]
        _, y = _relative(box, 1, 2, 0, masses[1] / sum(masses[1:]), masses[2] / sum(masses[1:]))
        outer.append(y)
    return kept._cross_square(*outer).root().hi


def check():
    """Bound both margins and check the time available for an extra trip."""
    rows = any_start_map.draw("litmas", 554)
    records = sorted(
        (r for r in json.loads(sample.DATA.read_text()) if r["number"] == 554),
        key=lambda r: F(r["time"]),
    )
    t0, t1 = (F(r["time"]) for r in records)
    x, y = map(sample.verify, records)
    masses = [row[0] for row in rows]
    _check(sum(masses) == 1 and x.far == y.far == 0, "expected unit mass and far body zero")
    _check(
        t0 < t1 and t1 - t0 < 2750 and t1 - t0 - x.elapsed.hi > 0 and t1 - t0 - x.elapsed.lo < 2368,
        "passage times",
    )
    _check(
        x.section.lo > 60 and x.section.hi < 64 < x.maximum.lo and y.section.lo > 252, "sections"
    )
    _check(y.maximum.lo > 89 * x.maximum.hi, "turn ratio")
    a = F(7, 2)
    weights = sum(masses[i] * masses[j] for i, j in kept.PAIRS)
    _check(weights < -kept.energy(rows).hi * a, "nearest pair gap")
    _check(max(x.pair_max, y.pair_max) < a, "pair sizes")
    _check(3 * a**2 / 4 / (1 - a / 30) ** 4 < 16, "radial force error")
    _check(all(_momentum(r, masses) < F(3, 2) for r in records), "outer angular momentum")
    _check(F(3, 2) + F(2750 * 16, 30**3) < 4, "momentum over passage")
    _check(F(16, 30**2) < F(1, 20) and F(16, 30) + F(16, 30**2) < 1, "radial acceleration bounds")
    # From 30 to 252 on final ascent, use sqrt(2.1)<1.45.
    _check(252**3 > 4000**2 and 30**3 < 165**2 and F(21, 10) < F(29, 20) ** 2, "clock roots")
    _check(F(2, 3) * (4000 - 165) / F(29, 20) > 1740, "last ascent duration")
    # Time on the upper half of a leg with peak P is at least P^(3/2)/sqrt(2.1).
    _check(2 * F(512, 1) / F(29, 20) > 2368 - 1740, "extra trip excluded")
    f = masses[0] * sum(masses[1:])

    def upper(peak):
        return f * (1 / peak + a**2 / (4 * (peak - a) ** 3))

    ratio_low = x.margin / upper(y.maximum.lo)
    ratio_high = upper(x.maximum.lo) / y.margin
    _check(87 < ratio_low <= ratio_high < 90, "margin ratio")
    return ratio_low, ratio_high


if __name__ == "__main__":
    low, high = check()
    print(f"Margin ratio in [{(1000 * low) // 1}, {-((-1000 * high) // 1)}] / 1000")
