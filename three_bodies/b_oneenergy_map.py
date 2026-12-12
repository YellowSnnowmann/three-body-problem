"""Follow the starts whose sub-claim is "one energy", and write down each turn of the far body.

`b_oneenergy.chem.py` reads the rows. This script makes them, with the same exact steps as
`what_could_be_kept_map.py` (it calls its `follow`), and writes them to
`data/b_oneenergy/<start>.csv`, so that the rows of note 8 are not touched. A row is one turn of the
far body, with bounds as exact fractions on R, r, u and v, as in that script's docstring: u is (E of
the pair - E) / W, v is s^2 / s*^2 - 1. Run it from the root of the repository:

    nice uv run python examples/three_bodies/b_oneenergy_map.py --start 376 --time 6000 \\
        --seconds 1700

What is written is **measured, and proves nothing** about what comes after the last turn.
"""

import argparse
import csv
import time
from fractions import Fraction

import any_start_map
import what_could_be_kept_map as kept
from chemlean import exact, quantity

COLUMNS = (
    ["after", "before", "pair", "far"]
    + [f"{name} {end}" for name in ("R", "r", "u", "v") for end in ("least", "most")]
    + ["u moved", "R reached", "r reached", "whole"]
)


def follow(rows, until, near="1/1000", bits=160, seconds=None):
    """`what_could_be_kept_map.follow`, with three more numbers for each turn, and the same steps.

    Between the end of the window of one turn and that of the next, over every step:

    - `u moved`: the sum of the bounds on how far u can move in a step, which is a bound on the
      total variation of u over the stretch (`_rates` of that script: |E_pair'| <= n |v12| G m3
      (1 / r13^2 + 1 / r23^2), with the distances that hold in the whole step);
    - `R reached`, `r reached`: the least that R, and the least that r, can be at any moment of the
      stretch. R at the end of a step less what the far body can move in it (the step's `away`),
      and the least distance of the pair that `_no_nearer_than` gives for the step;
    - `whole`: `yes` if every step of the stretch had a clear pair (the two nearest are told apart).
      With `no`, the first two are of the clear steps only.
    """
    kept.any_start_map.load()
    loaded = kept.any_start_map.LOADED["any"]
    settled, ell = loaded._settled, loaded._ell
    start = loaded._tree.start(rows)
    masses = [Fraction(m) for m, _, _ in rows]
    total = kept.energy(rows)
    small = exact(near) * quantity("1 m")
    stop = None if seconds is None else time.time() + seconds
    while True:
        try:
            return _trips(settled, ell, start, masses, total, until, small, bits, stop)
        except ell._Lost:
            bits = bits * 3 // 2


def _trips(settled, ell, start, masses, total, until, small, bits, stop):
    """As `what_could_be_kept_map._turns`, with what `follow` above says."""
    found, window, ending = [], None, "time"
    fresh = {"moved": Fraction(0), "R": None, "r": None, "whole": True}
    stretch = dict(fresh)
    with ell._keep(bits):
        run = settled._Watched(start.bodies, start.strength, bits)
        close = (small / run.length).value
        horizon = settled._horizon(run, until * quantity("1 s"))
        unit_time, unit_length = run.time.value, run.length.value
        while run.passed < horizon:
            if stop is not None and time.time() > stop:
                ending = f"seconds, at {float(run.passed * unit_time):.6g} s"
                break
            before = run.passed
            run, hit = settled._advance(run, horizon, close, small, lambda: None)
            if hit is not None:
                ending = f"hit {hit[0]}"
                break
            span = (run.passed - before) * unit_time
            least = [x * unit_length for x in settled._no_nearer_than(run)]
            state = kept._state(run.now(), masses, total)
            now = run.passed * unit_time
            if state is None:
                window = None
                stretch["whole"] = False
                continue
            move = kept._rates(state, least, span, total, masses)
            stretch["moved"] += move["energy"]
            low = state["R"].lo - (move["R"] - state["R"].hi)
            stretch["R"] = low if stretch["R"] is None else min(stretch["R"], low)
            now_r = move["r least"]
            stretch["r"] = now_r if stretch["r"] is None else min(stretch["r"], now_r)
            if window is not None and window["pair"] != state["pair"]:
                window = None
            if state["lean"].lo > 0:
                window = {"pair": state["pair"], "from": state, "at": now, "energy": 0, "spin": 0}
                window["r"], window["R"] = state["r"].hi, state["R"].hi
                window["r least"] = state["r"].lo
            elif window is not None:
                window["energy"] += move["energy"]
                window["spin"] += move["spin"]
                window["r"] = max(window["r"], move["r"])
                window["r least"] = min(window["r least"], move["r least"])
                window["R"] = max(window["R"], move["R"])
                if state["lean"].hi < 0:
                    row = kept._row(window, state, now, total)
                    row["u moved"] = stretch["moved"] / (-total).lo
                    row["R reached"] = stretch["R"]
                    row["r reached"] = stretch["r"]
                    row["whole"] = "yes" if stretch["whole"] else "no"
                    found.append(row)
                    window = None
                    stretch = dict(fresh)
    return found, ending, bits


def _cell(x):
    x = Fraction(x)
    return f"{x.numerator}/{x.denominator}"


def scales(numbers):
    """Write `data/b_oneenergy/starts.csv`: E and rho0 = G P / W of each start, as bounds."""
    out = kept.DATA.parent / "b_oneenergy"
    out.mkdir(parents=True, exist_ok=True)
    with (out / "starts.csv").open("w", newline="") as file:
        table = csv.writer(file, lineterminator="\n")
        table.writerow(["start", "E least", "E most", "rho0 least", "rho0 most"])
        for number in numbers:
            rows = any_start_map.draw("litmas", number)
            masses = [Fraction(m) for m, _, _ in rows]
            products = sum(masses[i] * masses[j] for i, j in kept.PAIRS)
            total = kept.energy(rows)
            table.writerow([number, *kept._bounds(total), *kept._bounds(products / -total)])


def main():
    """Follow one start and save its turns."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--start", type=int)
    parser.add_argument("--scales", type=int, nargs="+", help="write starts.csv, and stop")
    parser.add_argument("--time", type=Fraction, default=Fraction(6000))
    parser.add_argument("--seconds", type=int, default=1700)
    given = parser.parse_args()
    if given.scales:
        scales(given.scales)
        return
    rows = any_start_map.draw("litmas", given.start)
    began = time.time()
    turns, ending, bits = follow(rows, given.time, seconds=given.seconds)
    out = kept.DATA.parent / "b_oneenergy"
    out.mkdir(parents=True, exist_ok=True)
    with (out / f"{given.start}.csv").open("w", newline="") as file:
        table = csv.writer(file, lineterminator="\n")
        table.writerow(COLUMNS)
        for t in turns:
            cells = [str(t["after"]), str(t["before"]), t["pair"], t["far"]]
            for name in ("R", "r", "u", "v"):
                cells += kept._bounds(t[name])
            cells += [_cell(t["u moved"]), _cell(t["R reached"]), _cell(t["r reached"]), t["whole"]]
            table.writerow(cells)
    last = float(turns[-1]["before"]) if turns else 0.0
    print(
        f"start {given.start}: {len(turns)} turns to {last:.1f} s, ended by {ending},"
        f" {bits} bits, {time.time() - began:.0f} s"
    )


if __name__ == "__main__":
    main()
