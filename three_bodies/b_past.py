"""Verify past escapes and close approaches for note 48, with all three forces attractive.

I read the error bounds in note 47 and the hand proof in b_departure.
I read the step checks in settled_by and the replay in b_transit_sample.
The ellipsoid enclosures are a further hand join for --replay.
The joins to these arguments, time reversal, intact separation on the
prefix and the conclusion about polynomial traps are by hand. The draw
generator uses floats only to choose the starting fractions.
"""

import argparse
from fractions import Fraction as F
from multiprocessing import Pool

import any_start_map
import b_repulsive as stepper
import b_transit_sample
from b_departure import departure

FLOOR = F(1, 1000)


def _box(edges, error):
    """Place body zero at the origin using cyclic edges x12, x20, x01."""
    vectors = ([0] * len(edges[0]), [-x for x in edges[2]], edges[1])
    return [
        [(F(t - error, stepper.UNIT), F(t + error, stepper.UNIT)) for t in row] for row in vectors
    ]


def incoming():
    """Follow draw 1181 into the past through 110 exact enclosures, then to infinity."""
    rows = [(m, p, [-x for x in v]) for m, p, v in any_start_map.draw("litmas", 1181)]
    m, p, v = zip(*rows, strict=True)
    if sum(m) != 1 or min(m) <= 0:
        raise ValueError("the step bounds require positive masses of total one")
    x = stepper._fixed(stepper._edges(p))
    u = stepper._fixed(stepper._edges(v))
    state = stepper._State(x, u, 2, 2)
    elapsed = F(0)
    for _ in range(110):
        h = stepper._size(state)
        state = stepper._step(state, m, 22, h, (-1, -1, -1), floor=FLOOR)
        elapsed += h
    result = departure(rows, _box(state.x, state.ex), _box(state.v, state.ev), FLOOR)
    if result is None:
        raise ArithmeticError("the backward escape test did not pass")
    return elapsed, result


# Draw number, accepted steps on the reversed motion. Hits must pass
# a separate strict test, even if the solver reports one earlier.
ESCAPES = {300: 800, 379: 3800, 1072: 3400, 1922: 2800, 1965: 4400, 1996: 4800}
HITS = {1484: 4301, 1625: 859, 1835: 5575}


def _load():
    if "any" not in any_start_map.LOADED:
        any_start_map.load()


def replay(number):
    """Require a strict past hit or departure at the given endpoint."""
    _load()
    mod = any_start_map.LOADED["any"]
    rows = [(m, p, [-x for x in v]) for m, p, v in any_start_map.draw("litmas", number)]
    start, _, near = mod._read(rows, None, "99/100000", mod._G)
    steps = HITS[number] if number in HITS else ESCAPES[number]
    with mod._ell._keep(160):
        run = mod._settled._Watched(start.bodies, start.strength, 160)
        close = (near / run.length).value
        for _ in range(steps):
            run, hit = mod._settled._advance(run, None, close, near, lambda: None)
            if hit is not None:
                break
        if run.steps != steps:
            raise ArithmeticError(f"unexpected prefix length on draw {number}")
        elapsed = run.clock().value
        if number in HITS:
            if hit is None or not 0 < hit[1].least <= hit[1].most < FLOOR:
                raise ArithmeticError(f"no strict past hit on draw {number}")
            return number, elapsed, hit[0], hit[1].most
        if hit is not None:
            raise ArithmeticError(f"unexpected past hit on draw {number}")
        now = run.now()
        result = departure(
            rows, b_transit_sample._bounds(now, "place"), b_transit_sample._bounds(now, "velocity")
        )
        if result is None:
            raise ArithmeticError(f"no backward escape on draw {number}")
        return number, elapsed, result.leaver, result.speed


def main():
    """Show the short certificate and optionally replay all ellipsoid runs."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", action="store_true")
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    t, past = incoming()
    print("Elapsed time in the past, rounded down to milliseconds", (1000 * t) // 1)
    print("Incoming body", past.leaver)
    print("Speed floor times 1000, rounded down", (1000 * past.speed) // 1)
    print("Pair floor times 1000, rounded down", (1000 * past.pair_min) // 1)
    print("Other gap floor times 1000, rounded down", (1000 * past.far_min) // 1)

    if args.replay:
        _load()
        with Pool(args.jobs, initializer=_load) as pool:
            for number, time, which, bound in pool.map(replay, [*ESCAPES, *HITS]):
                if number in HITS:
                    print(
                        number,
                        time // 1,
                        "pair",
                        which,
                        "gap upper x 10⁶",
                        -((-bound * 10**6) // 1),
                    )
                else:
                    print(
                        number, time // 1, "body", which, "speed lower x 1000", (1000 * bound) // 1
                    )


if __name__ == "__main__":
    main()
