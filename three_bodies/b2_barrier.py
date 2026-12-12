"""Check the inputs of the invariant circle proof for B2 in note 22.

Read kam_b2_curve.py, kam_b2_taylor.py and kam_b2_fence.py. By hand we
identify the return with the physical section, justify the analytic bounds,
iterate on shrinking strips and separate the ends. The quick check takes the
discs and two point-computation bounds on trust. --replay regenerates them.
"""

import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
from hashlib import sha256
from math import ceil

import kam_b2_curve as curve
import kam_b2_fence as fence
from b2_cover import cover
from b2_stay import HALF_WIDTH

_DISCS = fence.DATA / "kam_b2_discs_20_14_4.jsonl"
_HALF = 200
_ANGLE = F(1, 10)
_TWIST = F(67, 1000)
_SAMPLE = F(8, 10**33)


def _check(ok, reason):
    if not ok:
        raise ValueError(reason)


def _round_up(x, scale):
    return F(ceil(x * scale), scale)


def residual(sample):
    """Bound the whole strip by interpolation, charging every alias to its source."""
    pi_lo, pi_hi = curve._pi_bounds()
    x = curve._exp_up(4 * pi_hi * fence.STRIP)
    q = curve._exp_up(-4 * pi_lo * (curve.WIDE - fence.STRIP))
    _check(x > 1 and 0 < q < 1 and sample >= 0, "invalid strip or sample")
    # The wide strip norm of the error is at most 1.
    return _round_up(
        sample * (1 + 2 * x * (x**_HALF - 1) / (x - 1)) + 4 * q ** (_HALF + 1) / (1 - q), 10**28
    )


def _check_curve(u, v):
    for rates, bounds in ((False, (F(8, 1000), F(52, 1000))), (True, (F(1, 10), F(72, 100)))):
        for got, limit in zip(curve.spread(u, v, fence.STRIP, rates), bounds, strict=True):
            _check(got <= limit, "initial curve exceeds the iteration bounds")
    wave, size = curve.spread(u, v, curve.WIDE)
    rate, _ = curve.spread(u, v, curve.WIDE, True)
    _check(
        wave <= F(12, 1000) and size <= F(8, 100) and rate <= F(16, 100),
        "curve exceeds wide strip bounds",
    )


def _replay_disc(old):
    new = fence.run_disc((old["j"], 20, F(old["radius"]), 14, 4))
    for record in (old, new):
        record.pop("seconds")
    _check(old == new, f"disc {old['j']} differs from its stored model")
    return new["j"]


def _sample_max(points):
    n = 2 * _HALF + 1
    worst = F(0)
    for j, record in zip(range(n), points, strict=True):
        _check(F(record["t"]) == F(j, 2 * n), "wrong sample grid")
        for z in curve.errors_at(record):
            worst = max(worst, abs(z).most)
    return _round_up(worst, 10**36)


def check(replay=False, workers=8):
    """Check the annulus and curve, optionally recomputing the validated returns."""
    _check(
        (F(-22627, 26250), F(1, 20), F("3.413474485143941"), F("0.0158260258953528"))
        == (fence.ENERGY, fence.K, fence.SCALE, fence.UNIT),
        "different normalized problem",
    )
    _check(
        (F(1, 125), F(19, 500), F(1, 20), F(3, 20))
        == (fence.STRIP, curve.WIDE, fence.FAR, fence.BAND),
        "different analytic domains",
    )
    # start() uses energy only via this enclosing ball. The endpoint
    # checks also cover every intermediate value of the normalized energy.
    mid, rad = fence.tm.ball(-fence.ENERGY)
    _check(
        abs(mid + fence.tm.ONE * fence.ENERGY) + fence.tm.ONE * HALF_WIDTH <= rad,
        "the energy interval exceeds the Taylor input ball",
    )
    records = [json.loads(line) for line in _DISCS.read_text().splitlines()]
    data = json.loads(curve.CURVE.read_text())
    u, v = ([F(x) for x in data[key]] for key in ("u", "v"))
    _check_curve(u, v)
    angle, action = cover(records)
    _check(angle <= _ANGLE and action <= F(1, 5), "return bounds too large")
    if replay:
        with ProcessPoolExecutor(workers) as pool:
            for j in pool.map(_replay_disc, records):
                print(f"Disc {j} reproduced", flush=True)
        n = 2 * _HALF + 1
        points = curve.samples(u, v, [F(j, 2 * n) for j in range(n)], workers)
        sample = _sample_max(points)
        print("Sample upper bound", sample, flush=True)
        twist = curve.twist_bound(u, v, _ANGLE, curve.WIDE, workers)
        print("Mean twist lower bound", twist, flush=True)
        _check(sample <= _SAMPLE and twist >= _TWIST, "point bounds failed")
    else:
        # Only identifies the inputs for the cached results. No integrity claim.
        for path, digest in (
            (curve.CURVE, "97c1dc55960f96b7d9c14ea27870d54f944626a5b7c11d64f6e31f76a75130cd"),
            (_DISCS, "e64a0ebd33182bb66d89b6043fbff30ee63d2fb14e0981c5a664cd1dcce9430f"),
        ):
            _check(sha256(path.read_bytes()).hexdigest() == digest, "changed input, run --replay")
    miss = residual(_SAMPLE)
    _check(miss <= F(2, 10**22), "strip error exceeds the Newton threshold")
    return angle, action, miss


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", action="store_true")
    parser.add_argument("--workers", type=int, default=8)
    args = parser.parse_args()
    if not args.replay:
        print("Using stored Taylor models and cached sample and twist bounds")
    for label, x in zip(
        ("angle", "action", "strip miss"), check(args.replay, args.workers), strict=True
    ):
        print(label, "<=", x)
