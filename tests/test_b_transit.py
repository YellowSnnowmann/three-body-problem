"""Arithmetic checks for the exterior round trip. Replay of prefixes is separate."""

import json
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "three_bodies"))

import b_transit as bt
import b_transit_sample as sample


def test_angle_bounds():
    assert F(3141592653589793238, 10**18) < bt.PI.lo < bt.PI.hi < F(3141592653589793239, 10**18)
    for z, factor in [(F(1, 4), 6), (F(1, 2), 4), (F(3, 4), 3)]:
        angle = bt._angle(z)
        assert angle.lo < bt.PI.lo / factor < angle.hi
        assert angle.hi - angle.lo < F(1, 10**12)


def test_time_encloses_known_radial_and_elliptic_integrals():
    # With endpoints at the midpoint and apocentre, the integral is
    # sqrt((M+l)/2K) ((M+l)pi/4 + (M-l)/2).
    for momentum, low in [(0, 0), (F(16, 5), 2), (-F(16, 3), -2)]:
        value = bt._time(bt.Iv((8 + low) // 2), bt.Iv(8), momentum, F(1))
        expected = bt.Iv((8 + low) // 2).root() * ((8 + low) * bt.PI / 4 + (8 - low) // 2)
        assert value.lo <= expected.hi and value.hi >= expected.lo
        assert value.hi - value.lo < F(1, 10**10)


def test_outward_and_inward():
    for w in [F(3, 10), F(-3, 10), F(1)]:
        rows = [
            (1, [F(-3, 4), 0], [0, F(-3, 2)]),
            (3, [F(1, 4), 0], [0, F(1, 2)]),
            (2, [100, 0], [w, 0]),
        ]
        box = [[[(z, z) for z in row[col]] for row in rows] for col in [1, 2]]
        result = bt.transit(rows, *box)
        if w == F(3, 10):
            assert result.far == 2 and 390 < result.maximum.lo < result.maximum.hi < 410
            assert result.binding_back.lo > 0 and result.pair_min > F(1, 2)
            assert bt.transit(rows, *box, d=1) is None
        else:
            assert result is None


def test_eight_checked_boxes():
    records = json.loads(sample.DATA.read_text())
    targets = {
        380: (388, 389, 15519, 15521),
        (554, 20032): (67, 68, 6469, 6474),
        (554, 28672): (6061, 6066, 1053474, 1054697),
        1181: (1027, 1028, 72142, 72173),
        1625: (153, 154, 4541, 4542),
        1867: (125, 126, 2634, 2635),
        1922: (896, 897, 56330, 56339),
        1965: (168, 169, 3914, 3915),
    }
    for row in records:
        t = F(row["time"])
        result = sample.verify(row)
        lo, hi, arrival, end = targets.pop(
            (554, row["steps"]) if row["number"] == 554 else row["number"]
        )
        assert lo < result.maximum.lo <= result.maximum.hi < hi
        assert arrival < t + result.elapsed.lo <= t + result.elapsed.hi < end
        assert result.pair_min > sample.D and result.pair_max < 3
        assert result.margin > 0 and result.binding_back.lo > 0
    assert not targets


def test_successive_large_turns_have_very_different_margins():
    import b_margin_drop

    lo, hi = b_margin_drop.check()
    assert F(87889, 1000) <= lo <= hi <= F(89529, 1000)
