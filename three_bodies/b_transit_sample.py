"""Audit safe long excursions from rational litmas starts. See note 37.

Run with --replay to enclose the trajectory from the draw up to each box.
Without it, arrival and safety through the box time are inputs. The hand
joins are soundness of the existing ellipsoid integration and the analysis
of the exterior legs in b_transit. The random generator uses floats only to
choose the original fractions. No estimated trajectory is an input.
"""

import argparse
import json
from fractions import Fraction
from multiprocessing import Pool
from pathlib import Path

import any_start_map
from b_transit import transit

DATA = Path(__file__).parent / "data" / "b_transit.json"
SCALE = 1 << 64
D = Fraction(1, 1000)


def _encode(box):
    return [[[(lo * SCALE) // 1, -((-hi * SCALE) // 1)] for lo, hi in vector] for vector in box]


def _decode(box):
    return [[(Fraction(lo, SCALE), Fraction(hi, SCALE)) for lo, hi in vector] for vector in box]


def _bounds(bodies, key):
    return [[(x.least, x.most) for x in getattr(body, key)] for body in bodies]


def enclose(number, bits, steps):
    """Replay the accepted steps and round the terminal box out to a dyadic grid."""
    any_start_map.load()
    mod = any_start_map.LOADED["any"]
    rows = any_start_map.draw("litmas", number)
    start, _, near = mod._read(rows, None, "1/1000", mod._G)
    with mod._ell._keep(bits):
        run = mod._settled._Watched(start.bodies, start.strength, bits)
        close = (near / run.length).value
        for _ in range(steps):
            run, hit = mod._settled._advance(run, None, close, near, lambda: None)
            if hit is not None:
                raise ArithmeticError(
                    f"uncertified separation on draw {number} at step {run.steps}"
                )
        now = run.now()
        return dict(
            number=number,
            bits=bits,
            steps=run.steps,
            time=str(run.clock().value),
            position=_encode(_bounds(now, "place")),
            velocity=_encode(_bounds(now, "velocity")),
        )


def verify(record):
    """Check the transit from one stored state box."""
    rows = any_start_map.draw("litmas", record["number"])
    x, v = (_decode(record[key]) for key in ("position", "velocity"))
    result = transit(rows, x, v, D)
    if result is None:
        raise ArithmeticError(f"failed return on draw {record['number']}")
    return result


def _replay(record):
    fresh = enclose(record["number"], record["bits"], record["steps"])
    if fresh != record:
        raise ArithmeticError(f"changed prefix for draw {record['number']}")
    return fresh


def _interval(lo, hi, scale=1):
    return f"[{(lo * scale) // 1}, {-((-hi * scale) // 1)}]"


def main():
    """Check the saved boxes and print outward integer bounds."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", action="store_true")
    parser.add_argument("--jobs", type=int, default=1)
    options = parser.parse_args()
    records = json.loads(DATA.read_text())
    if options.replay:
        with Pool(options.jobs) as pool:
            records = pool.map(_replay, records)
    print("draw, far, section, peak x 1000, turn time, re-entry time, pair floor x 1000")
    for record in records:
        result = verify(record)
        t = Fraction(record["time"])
        print(
            record["number"],
            result.far,
            _interval(result.section.lo, result.section.hi),
            _interval(result.maximum.lo, result.maximum.hi, 1000),
            _interval(t + result.to_turn.lo, t + result.to_turn.hi),
            _interval(t + result.elapsed.lo, t + result.elapsed.hi),
            (1000 * result.pair_min) // 1,
        )


if __name__ == "__main__":
    main()
