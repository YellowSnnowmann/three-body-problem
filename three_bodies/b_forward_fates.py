"""Replay selected forward hits and departures from the exact-start scan.

`any_start_map.draw` uses floats only to choose the final rational fractions.
The accepted motion steps and returned boxes are exact interval results. I
read the start cover in `any_start.totum.py`, the hit step in `settled_by.totum.py`,
the step enclosure in `three_body_ellipsoid.totum.py`, and the departure test in
`b_departure.py`. Joining those checks to the drawn data and the fate at the
endpoint is by hand. The stepper's hit detector allows a 1% margin, so this
replay separately requires the exact outward upper distance bound to be
strictly below 1/1000. For a departure, the terminal-box test and
permanent-escape argument are the hand join supplied by `b_departure`; the
no-hit prefix comes from `_advance`.
"""

import argparse
import csv
import sys
from fractions import Fraction as F
from pathlib import Path

import any_start_map
import b_departure
import b_transit_sample

FLOOR = F(1, 1000)
# Draw number: (kind, bits, accepted steps, terminal body/pair).
FATES = {
    829: ("hit", 480, 41787, (0, 1)),
    350: ("departure", 480, 48750, 2),
    317: ("hit", 480, 97083, (0, 2)),
    1991: ("departure", 384, 45000, 2),
    1769: ("departure", 480, 51750, 2),
    1390: ("departure", 480, 48750, 2),
    1639: ("hit", 480, 73915, (0, 2)),
    1799: ("departure", 640, 66500, 0),
}


def scan_departures():
    """Read the exact scan endpoints retained for comparison with a replay."""
    path = Path(__file__).parent / "data" / "b_forward_departures.csv"
    with path.open(newline="") as source:
        for row in csv.DictReader(source):
            result = b_departure.Departure(
                int(row["leaver"]),
                F(row["speed"]),
                F(row["pair_min"]),
                F(row["pair_max"]),
                F(row["far_min"]),
                F(row["spin_loss"]),
            )
            yield int(row["draw"]), (int(row["bits"]), int(row["steps"]), F(row["time"]), result)


def _load():
    if "any" not in any_start_map.LOADED:
        any_start_map.load()


def _strict_hit(hit, number):
    """Require the interval itself to prove a positive gap below the floor."""
    if hit is None:
        raise ArithmeticError(f"draw {number} had no hit")
    lower, upper = hit[1].least, hit[1].most
    if not 0 < lower <= upper < FLOOR:
        raise ArithmeticError(
            f"draw {number} pair {hit[0]} lacks strict distance bound below {FLOOR}: "
            f"[{lower}, {upper}]"
        )
    return hit[0], lower, upper


def replay(number):
    """Replay a recorded fate and return its exact time and certificate bounds."""
    _load()
    try:
        kind, bits, steps, expected = FATES[number]
    except KeyError as exc:
        raise ValueError(f"no recorded fate for draw {number}") from exc

    mod = any_start_map.LOADED["any"]
    rows = any_start_map.draw("litmas", number)
    start, _, near = mod._read(rows, None, "1/1000", mod._G)
    with mod._ell._keep(bits):
        run = mod._settled._Watched(start.bodies, start.strength, bits)
        close = (near / run.length).value
        hit = None
        for index in range(steps):
            run, hit = mod._settled._advance(run, None, close, near, lambda: None)
            if (index + 1) % 10000 == 0:
                print(
                    f"draw {number}: replayed {index + 1}/{steps} steps",
                    file=sys.stderr,
                    flush=True,
                )
            if hit is not None:
                break
        if run.steps != steps:
            raise ArithmeticError(
                f"draw {number} stopped after {run.steps} steps, expected {steps}"
            )
        elapsed = run.clock().value
        if kind == "hit":
            pair, lower, upper = _strict_hit(hit, number)
            if pair != expected:
                raise ArithmeticError(f"draw {number} hit pair {pair}, expected {expected}")
            return number, kind, bits, steps, elapsed, pair, lower, upper

        if hit is not None:
            raise ArithmeticError(f"unexpected hit on draw {number} at step {steps}")
        now = run.now()
        positions = b_transit_sample._bounds(now, "place")
        velocities = b_transit_sample._bounds(now, "velocity")
        result = b_departure.departure(rows, positions, velocities)
        if result is None:
            raise ArithmeticError(f"no departure certificate for draw {number} at step {steps}")
        if result.leaver != expected:
            raise ArithmeticError(
                f"draw {number} leaver {result.leaver}, expected recorded body {expected}"
            )
        saved = dict(scan_departures()).get(number)
        if saved is not None and saved != (bits, steps, elapsed, result):
            raise ArithmeticError(f"draw {number} differs from the exact scan endpoint")
        return (
            number,
            kind,
            bits,
            steps,
            elapsed,
            result.leaver,
            result.speed,
            result.pair_min,
            result.pair_max,
            result.far_min,
        )


def _selected(draw):
    if draw is None:
        return tuple(FATES)
    if draw not in FATES:
        raise ValueError(f"no recorded fate for draw {draw}")
    return (draw,)


def main():
    """Print the compact fate list and optionally replay selected draws."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--replay", action="store_true", help="recompute exact solver certificates")
    parser.add_argument("--draw", type=int, help="select one draw for an independent replay")
    args = parser.parse_args()
    for number in _selected(args.draw):
        kind, bits, steps, expected = FATES[number]
        print(f"draw {number}: {kind}, {bits} bits, step {steps}, terminal {expected}")
    if args.replay:
        for number in _selected(args.draw):
            print("replay:", replay(number))


if __name__ == "__main__":
    main()
