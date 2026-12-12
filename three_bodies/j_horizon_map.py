"""Follow a whole box round each open start, as far as it goes, and measure how fast it widens.

`j_horizon.follow_box` follows every state within 2^-k of a start (in the units of its run) and
proves that none of them has two bodies within the size, for the time it reaches. This asks it of
three kinds of starts, for k = 32, 64, and 128:

- the open starts: the `late` and `waiting` rows of `data/any_start_longer.csv`, drawn by
  `any_start_map.draw("litmas", number)`;
- starts that are known to leave, from the same file (`leaves`): where a box must end;
- controls: three planets round a heavy body (regular), the line that turns as one (Euler's
  steady shape, which is linearly unstable), and a mirror with spin (it stays, with a symmetry).

Rows go to `data/j_horizon/runs.csv` (one per start and k) and `data/j_horizon/trips.csv` (the
size of the error at each turn of the far body, for each box). Floats appear only in what is
written. The proofs are the exact numbers `time`, `least`, and `most`, kept as fractions.

    nice -n 10 uv run python examples/three_bodies/j_horizon_map.py --processes 30 --budget 60000

`--only` names the starts to run, as numbers or `planets`, `line`, `mirror`.
"""

import argparse
import csv
import math
import signal
import time
from collections import Counter
from fractions import Fraction
from multiprocessing import Pool
from pathlib import Path
from types import SimpleNamespace

import any_start_map
import settled_map

HERE = Path(__file__).resolve().parent
DATA = HERE / "data" / "j_horizon"
LOADED = {}
KS = (32, 64, 128)
SIZE = Fraction(1, 1000)
CONTROLS = {
    "planets": (
        (1, (0, 0), (0, 0)),
        (Fraction(1, 1000), (1, 0), (0, 1)),
        (Fraction(1, 1000), (4, 0), (0, Fraction(1, 2))),
    ),
    "line": ((1, (-1, 0), (0, -1)), (1, (0, 0), (0, 0)), (1, (1, 0), (0, 1))),
    "mirror": (
        (1, (1, 0, 0), (0, Fraction(1, 2), 0)),
        (1, (-1, 0, 0), (0, -Fraction(1, 2), 0)),
        (1, (0, 0, 1), (0, 0, 0)),
    ),
}
STRENGTH = {"line": Fraction(4, 5)}


def load():
    """Load `any_start` and `j_horizon`, without their theorems."""
    any_start_map.load()
    done = settled_map._load("j_horizon", "# --- What was checked. ---")
    LOADED["j"] = SimpleNamespace(**done.names)


class Late(Exception):
    """A run took longer than allowed."""


def _alarm(signum, frame):
    raise Late


def log2(x):
    """log2 of a positive fraction, in floats. Only for what is written."""
    return math.log2(x.numerator) - math.log2(x.denominator)


def start_of(name):
    """The rows of a start, and G for it."""
    if name in CONTROLS:
        return CONTROLS[name], any_start_map.LOADED["any"]._G * STRENGTH.get(name, 1)
    return any_start_map.draw("litmas", int(name)), any_start_map.LOADED["any"]._G


def job(args):
    """One start and one k: a row of results and the rows of the turns."""
    name, k, budget, seconds = args
    signal.signal(signal.SIGALRM, _alarm)
    rows, strength = start_of(name)
    row = {"start": name, "k": k, "reason": "", "steps": 0, "trips": 0}
    turns = []
    began = time.time()
    signal.alarm(seconds)
    try:
        got = LOADED["j"].follow_box(rows, SIZE, k, budget=budget, strength=strength)
        row.update(reason=got.reason, steps=got.steps, trips=got.trips, bits=got.bits)
        row["time"] = str(got.time)
        row["time (s)"] = f"{float(got.time):.6g}"
        row["least (m)"] = "" if got.least is None else f"{float(got.least):.6g}"
        row["most (m)"] = "" if got.most is None else f"{float(got.most):.6g}"
        row["half width (m)"] = f"{float(got.half_width):.6g}"
        row["energy"] = {-1: "below 0", 0: "0", 1: "above 0"}[got.energy_sign]
        row["log2 size end"] = f"{log2(max(got.size)):.3f}"
        row["log2 size start"] = f"{log2(max(got.first[2])):.3f}"
        for n, passed, steps, sizes, far in got.turns:
            turns.append(
                {
                    "start": name,
                    "k": k,
                    "turn": n,
                    "time (s)": f"{float(passed * got.unit_time):.6g}",
                    "steps": steps,
                    "log2 size": f"{log2(max(sizes)):.3f}",
                    "far distance (m)": f"{math.sqrt(float(far)) * float(got.unit_length):.6g}",
                }
            )
    except Late:
        row["reason"] = "clock"
    except Exception as problem:  # A start that got no answer is what this looks for.
        row["reason"] = f"error: {type(problem).__name__}: {problem}"[:150]
    finally:
        signal.alarm(0)
    row["seconds"] = round(time.time() - began, 1)
    return row, turns


def names(only):
    """The starts to run."""
    if only:
        return only
    path = HERE / "data" / "any_start_longer.csv"
    with path.open(newline="") as file:
        table = list(csv.DictReader(file))
    open_ = [r["number"] for r in table if r["answer"] in ("late", "waiting")]
    leaves = [r["number"] for r in table if r["answer"] == "leaves"][:12]
    return [*CONTROLS, *open_, *leaves]


def write(path, rows):
    """Write dictionaries as a table, with the union of their keys."""
    if not rows:
        return
    keys = list(dict.fromkeys(key for r in rows for key in r))
    with path.open("w", newline="") as file:
        table = csv.DictWriter(file, keys, lineterminator="\n")
        table.writeheader()
        table.writerows(rows)


def summary():
    """Read `runs.csv` and `trips.csv`, and write `summary.csv`: one row for each start.

    For the longest box with at least 20 turns, it gives how many bits the error gains for each
    turn of the far body, over all of them but the first three (`bits per turn`), and over the first
    and the second half of them. The labels are **thresholds of mine, to sort the starts for the
    next search, and nothing is proved with them**:

    - `short`: fewer than 20 turns were followed, in all three boxes;
    - `slow`: under 0.05 bits for each turn, as far as it was followed;
    - `steady` or `quickening`: 0.05 and over, and the second half gains less than 1.5 times the
      first, or more.
    """
    runs = list(csv.DictReader((DATA / "runs.csv").open(newline="")))
    turns = {}
    for r in csv.DictReader((DATA / "trips.csv").open(newline="")):
        turns.setdefault((r["start"], int(r["k"])), []).append(
            (int(r["turn"]), float(r["time (s)"]), float(r["log2 size"]))
        )
    path = HERE / "data" / "any_start_longer.csv"
    with path.open(newline="") as file:
        known = {r["number"]: r["answer"] for r in csv.DictReader(file)}
    by = {}
    for r in runs:
        by.setdefault(r["start"], {})[int(r["k"])] = r
    rows = []
    for name, ks in by.items():
        row = {"start": name, "kind": "control" if name in CONTROLS else known.get(name, "")}
        for k in KS:
            r = ks.get(k, {})
            row[f"k={k}"] = (
                f"{r.get('reason', '')} {r.get('trips', '')} turns {r.get('time (s)', '')} s"
            )
        best = next(
            (k for k in sorted(ks, reverse=True) if len(turns.get((name, k), [])) >= 20), None
        )
        row.update({"longest k": best or "", "turns": "", "bits per turn": "", "first half": ""})
        row.update({"second half": "", "label": "short"})
        if best:
            t = turns[(name, best)]
            t = t[3:] if len(t) > 25 else t
            half = len(t) // 2

            def rate(a, b):
                return (b[2] - a[2]) / (b[0] - a[0])

            whole, one, two = rate(t[0], t[-1]), rate(t[0], t[half]), rate(t[half], t[-1])
            row.update({"turns": len(t), "bits per turn": f"{whole:.3f}"})
            row.update({"first half": f"{one:.3f}", "second half": f"{two:.3f}"})
            row["label"] = (
                "slow" if whole < 0.05 else ("quickening" if two > 1.5 * one else "steady")
            )
        rows.append(row)
    rows.sort(key=lambda r: (r["kind"] != "control", r["label"], str(r["bits per turn"]).zfill(8)))
    write(DATA / "summary.csv", rows)
    print(
        dict(
            Counter(
                (r["kind"] if r["kind"] in ("control", "leaves") else "open", r["label"])
                for r in rows
            )
        )
    )


def main():
    """Run every start at every k, and write the tables."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--processes", type=int, default=8)
    parser.add_argument("--budget", type=int, default=60000, help="most steps for one run")
    parser.add_argument("--seconds", type=int, default=900, help="longest time for one run")
    parser.add_argument("--only", nargs="*", help="starts to run")
    parser.add_argument("--summary", action="store_true", help="only write summary.csv")
    parser.add_argument("--tag", default="", help="tail of the file names, for a partial run")
    given = parser.parse_args()
    if given.summary:
        return summary()
    load()
    jobs = [(n, k, given.budget, given.seconds) for n in names(given.only) for k in KS]
    DATA.mkdir(parents=True, exist_ok=True)
    runs, trips = [], []
    with Pool(given.processes) as pool:
        for row, turns in pool.imap_unordered(job, jobs, chunksize=1):
            runs.append(row)
            trips.extend(turns)
            print(row, flush=True)
    runs.sort(key=lambda r: (str(r["start"]), r["k"]))
    trips.sort(key=lambda r: (str(r["start"]), r["k"], r["turn"]))
    write(DATA / f"runs{given.tag}.csv", runs)
    write(DATA / f"trips{given.tag}.csv", trips)


if __name__ == "__main__":
    main()
