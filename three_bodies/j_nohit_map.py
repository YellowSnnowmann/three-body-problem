"""Follow starts with the exact steps, and keep what each pair never drops below: spin, size, bend.

`j_nohit.chem.py` asks which part of a J could carry NOHIT (no two bodies ever within d). Three
ingredients are tried: a floor on each pair's spin s, a floor on its distance r, and a bound
e <= 1 - delta on its eccentricity. This script gives it the numbers, from the same steps as
`what_could_be_kept_map.py` (the solver of `settled_by`, whose bounds hold the true motion).

For each of the three pairs, after each step, it takes bounds on

- `s`: the spin of the pair about its own centre, s = n |r x v|, n the reduced mass;
- `E`: the energy of the pair, n |v|^2 / 2 - G m m' / r;
- `e`: its eccentricity, e^2 = 1 + 2 E s^2 / (n (G m m')^2), meant for a pair that has E < 0.

and how far each can move within the step, with the tidal torque of the third body (Lemma T and
`the_spin_changes_by_the_tide` of `j_nohit.chem.py`): with a = |x3 - x1|, b = |x3 - x2| and
r = |x1 - x2|, then |ds/dt| <= n G m3 r^2 (a + b) / (a^2 b^2), and |dE/dt| <= n |v| G m3 r
(a + b) / (a^2 b^2). a and b are never below what `_no_nearer_than` gives for the step, r is at
most r at the end plus |v| times the step, and n |v|^2 / 2 <= T = E_total + U with U at most what
those distances allow. So the bounds on a step hold at every moment of it. Over the whole run the
least s is then in [the least of the lower bounds, the least of the values at the ends of steps]:
the first holds all along, and the second is a number that the true motion reaches.

Run it from the root of the repository, one start at a time:

    nice uv run python examples/three_bodies/j_nohit_map.py --start 179 --time 3000 --seconds 900

Rows go to `data/j_nohit/runs/<start>.json`, and a thin trace to `.../<start>.trace.csv`. The trace
is floats, for looking at, and nothing is claimed from it. `--start mirror` is the pair that spins
with a third on its axis (`what_could_be_kept_map.MIRROR`).
"""

import argparse
import csv
import json
import time
from fractions import Fraction
from pathlib import Path

import any_start_map
import what_could_be_kept_map as wm
from chemlean import exact, quantity

HERE = Path(__file__).resolve().parent
DATA = HERE / "data" / "j_nohit" / "runs"
PAIRS = wm.PAIRS
_Iv = wm._Iv
D_HIT = Fraction(1, 1000)  # The d of NOHIT in this folder.


def _frac(x):
    return f"{x.numerator}/{x.denominator}"


def pair_numbers(places, speeds, masses, p):
    """Bounds on r, s, E, e^2 of the pair `p` at one moment, and its constants."""
    i, j = PAIRS[p]
    mi, mj = masses[i], masses[j]
    n = mi * mj / (mi + mj)
    way = [b - a for a, b in zip(places[i], places[j], strict=True)]
    pace = [b - a for a, b in zip(speeds[i], speeds[j], strict=True)]
    r2 = wm._dot(way, way)
    r = r2.root()
    v2 = wm._dot(pace, pace)
    k = mi * mj
    energy = n * v2 / 2 - k / r
    spin2 = n * n * wm._cross_square(way, pace)
    spin = spin2.root()
    ecc2 = 1 + 2 * energy * spin2 / (n * k * k)
    return {"n": n, "k": k, "r": r, "v": v2.root(), "s": spin, "E": energy, "e2": ecc2}


def step_moves(num, p, masses, least, span, moving):
    """How far s and E of pair `p` can move in a step of length `span`, and the most r can be.

    `least` has, for each pair of `PAIRS`, a distance that it never drops below in the step.
    `moving` bounds the energy of motion about the centre, so n |v|^2 / 2 <= moving.
    """
    i, j = PAIRS[p]
    k = 3 - i - j
    n = num["n"]
    span = span.hi if hasattr(span, "hi") else Fraction(span)
    pace = (2 * moving / n).root().hi
    wide = num["r"].hi + pace * span
    a = Fraction(least[PAIRS.index((min(i, k), max(i, k)))])
    b = Fraction(least[PAIRS.index((min(j, k), max(j, k)))])
    pull = masses[k] * (a + b) / (a * a * b * b)  # G m3 (a + b) / (a^2 b^2), with G = 1.
    torque = n * wide * wide * pull
    # The sharper form, when the third body is far: (3/2) n G m3 r^2 / R^3 times a factor that
    # is 1 + O((r/R)^2), for R from the middle of the pair. It needs
    # R^2 = (a^2 + b^2) / 2 - r^2 / 4.
    low_r2 = (a * a + b * b) / 2 - wide * wide / 4
    if low_r2 > wide * wide:
        eps = wide * wide / low_r2
        ratio = (1 + eps / 4) / (1 - eps / 4) ** 3
        root = _Iv(low_r2).root().lo
        sharp = Fraction(3, 2) * n * masses[k] * wide * wide / root**3 * ratio
        torque = min(torque, sharp)
    return {
        "s": torque * span,
        "E": n * pace * wide * pull * span,
        "r most": wide,
    }


def follow(rows, until, bits=160, seconds=None, every=None):
    """Run the start, and return what each pair did, and how the run ended."""
    any_start_map.load()
    loaded = any_start_map.LOADED["any"]
    settled, ell = loaded._settled, loaded._ell
    start = loaded._tree.start(rows)
    masses = [Fraction(m) for m, _, _ in rows]
    total = wm.energy(rows)
    small = exact("1/1000") * quantity("1 m")
    stop = None if seconds is None else time.time() + seconds
    while True:
        try:
            return _run(settled, ell, start, masses, total, until, small, bits, stop, every, rows)
        except ell._Lost:
            bits = bits * 3 // 2


def _run(settled, ell, start, masses, total, until, small, bits, stop, every, rows):
    ending, steps = "time", 0
    best = [
        {"s lo": None, "s hi": None, "r lo": None, "r hi": None, "e2 hi": None, "e2 lo": None}
        for _ in PAIRS
    ]
    when = [{"s": None, "r": None, "e": None} for _ in PAIRS]
    first = None
    near = {
        "steps": 0,
        "unclear": 0,
        "unbound": 0,
        "s lo": None,
        "f lo": None,
        "r lo": None,
        "e2 hi": None,
        "pairs": set(),
    }
    unbound = [0, 0, 0]  # Steps at whose end the pair is not surely bound.
    trace, next_trace = [], Fraction(0)
    reached = Fraction(0)
    with ell._keep(bits):
        run = settled._Watched(start.bodies, start.strength, bits)
        close = (small / run.length).value
        horizon = settled._horizon(run, until * quantity("1 s"))
        unit_time, unit_length = run.time.value, run.length.value
        while run.passed < horizon:
            if stop is not None and time.time() > stop:
                ending = "seconds"
                break
            before = run.passed
            run, hit = settled._advance(run, horizon, close, small, lambda: None)
            if hit is not None:
                ending = f"hit {hit[0]}"
                break
            span = (run.passed - before) * unit_time
            now = run.passed * unit_time
            reached = now
            steps += 1
            least = [x * unit_length for x in settled._no_nearer_than(run)]
            bodies = run.now()
            places = [[_Iv(x.least, x.most) for x in b.place] for b in bodies]
            speeds = [[_Iv(x.least, x.most) for x in b.velocity] for b in bodies]
            stored = sum(
                (
                    masses[a] * masses[b] / Fraction(d)
                    for (a, b), d in zip(PAIRS, least, strict=True)
                ),
                Fraction(0),
            )
            moving = total + stored
            nums = [pair_numbers(places, speeds, masses, p) for p in range(3)]
            if first is None:
                first = {p: nums[p] for p in range(3)}
            order = sorted(range(3), key=lambda q: nums[q]["r"].lo)
            nearest = (
                order[0]
                if all(nums[order[0]]["r"].hi < nums[q]["r"].lo for q in order[1:])
                else None
            )
            for p in range(3):
                num = nums[p]
                move = step_moves(num, p, masses, least, span, moving)
                s_all = num["s"].widen(move["s"])
                e_all = num["E"].widen(move["E"])
                e2_all = 1 + 2 * e_all * num["s"].widen(move["s"]).square() / (
                    num["n"] * num["k"] ** 2
                )
                r_all_lo = Fraction(least[p])
                row = best[p]
                s_lo = max(Fraction(0), s_all.lo)
                for key, low, high in (
                    ("s", s_lo, num["s"].hi),
                    ("r", r_all_lo, num["r"].hi),
                ):
                    if row[f"{key} lo"] is None or low < row[f"{key} lo"]:
                        row[f"{key} lo"] = low
                    if row[f"{key} hi"] is None or high < row[f"{key} hi"]:
                        row[f"{key} hi"] = high
                        when[p][key] = now
                if row["e2 hi"] is None or e2_all.hi > row["e2 hi"]:
                    row["e2 hi"] = e2_all.hi
                    when[p]["e"] = now
                if row["e2 lo"] is None or num["e2"].lo > row["e2 lo"]:
                    row["e2 lo"] = num["e2"].lo
                if not num["E"].hi < 0:
                    unbound[p] += 1
                # The size that the spin alone forces: r >= s^2 / (2 n (k + r E+)), at every
                # moment of the step, with E+ the most that E of the pair can be and r its most.
                top = max(e_all.hi, Fraction(0))
                forced = s_lo * s_lo / (2 * num["n"] * (num["k"] + move["r most"] * top))
                if row.get("f lo") is None or forced < row["f lo"]:
                    row["f lo"] = forced
                if p == nearest:
                    near["steps"] += 1
                    near["pairs"].add(p)
                    for key, value in (("s lo", s_lo), ("f lo", forced), ("r lo", r_all_lo)):
                        if near[key] is None or value < near[key]:
                            near[key] = value
                    if e_all.hi < 0:
                        if near["e2 hi"] is None or e2_all.hi > near["e2 hi"]:
                            near["e2 hi"] = e2_all.hi
                    else:
                        near["unbound"] += 1
            if nearest is None:
                near["unclear"] += 1
            if every is not None and now >= next_trace:
                next_trace = now + every
                trace.append((now, nums, masses))
    return {
        "ending": ending,
        "steps": steps,
        "bits": bits,
        "reached": reached,
        "best": best,
        "when": when,
        "first": first,
        "unbound steps": unbound,
        "near": near,
        "trace": trace,
    }


def _rows(name):
    return wm._rows(name)


def pair_constants(rows):
    """n and k = G m m' of each pair, exactly."""
    masses = [Fraction(m) for m, _, _ in rows]
    out = []
    for i, j in PAIRS:
        out.append((masses[i] * masses[j] / (masses[i] + masses[j]), masses[i] * masses[j]))
    return out


def write(start, result, rows, began):
    """Save what the run found, as exact fractions, and its trace as floats."""
    DATA.mkdir(parents=True, exist_ok=True)
    consts = pair_constants(rows)
    total = wm.energy(rows)
    out = {
        "start": start,
        "ending": result["ending"],
        "reached s": _frac(result["reached"]),
        "steps": result["steps"],
        "bits": result["bits"],
        "seconds": round(time.time() - began),
        "E lo": _frac(total.lo),
        "E hi": _frac(total.hi),
        "pairs": [],
    }
    for p, (n, k) in enumerate(consts):
        row = {"pair": f"{PAIRS[p][0]}{PAIRS[p][1]}", "n": _frac(n), "k": _frac(k)}
        for key in ("s lo", "s hi", "r lo", "r hi", "e2 lo", "e2 hi"):
            value = result["best"][p][key]
            row[key] = None if value is None else _frac(value)
        row["f lo"] = _frac(result["best"][p]["f lo"])
        for key in ("s", "r", "e"):
            when = result["when"][p][key]
            row[f"{key} at"] = None if when is None else float(when)
        first = result["first"][p] if result["first"] else None
        if first is not None:
            for key in ("s", "r", "E", "e2"):
                row[f"{key} first lo"] = _frac(first[key].lo)
                row[f"{key} first hi"] = _frac(first[key].hi)
        row["steps not surely bound"] = result["unbound steps"][p]
        out["pairs"].append(row)
    near = result["near"]
    out["near"] = {
        key: (None if near[key] is None else _frac(near[key]))
        for key in ("s lo", "f lo", "r lo", "e2 hi")
    }
    out["near"].update(
        {key: near[key] for key in ("steps", "unclear", "unbound")}
        | {"pairs": sorted(f"{PAIRS[q][0]}{PAIRS[q][1]}" for q in near["pairs"])}
    )
    (DATA / f"{start}.json").write_text(json.dumps(out, indent=1) + "\n")
    if result["trace"]:
        with (DATA / f"{start}.trace.csv").open("w", newline="") as file:
            table = csv.writer(file, lineterminator="\n")
            table.writerow(
                ["t"] + [f"{q} {p}" for p in ("01", "02", "12") for q in ("r", "s", "e2")]
            )
            for now, nums, _ in result["trace"]:
                cells = [f"{float(now):.4f}"]
                for num in nums:
                    for key in ("r", "s", "e2"):
                        iv = num[key]
                        cells.append(f"{float((iv.lo + iv.hi) / 2):.6g}")
                table.writerow(cells)


def main():
    """Follow one start and save what its pairs did."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--start", required=True)
    parser.add_argument("--time", type=Fraction, default=Fraction(100))
    parser.add_argument("--seconds", type=int, help="the longest the run may take, on the clock")
    parser.add_argument("--every", type=Fraction, help="a row of the trace for each this many s")
    given = parser.parse_args()
    rows = _rows(given.start)
    began = time.time()
    result = follow(rows, given.time, seconds=given.seconds, every=given.every)
    write(given.start, result, rows, began)
    print(
        f"start {given.start}: {result['steps']} steps to {float(result['reached']):.1f} s,"
        f" ended by {result['ending']}, {result['bits']} bits, {time.time() - began:.0f} s"
    )


if __name__ == "__main__":
    main()
