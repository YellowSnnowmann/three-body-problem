"""Write the tables of `j_nohit.totum.py`: the spins at the start, and what each run kept.

    uv run python examples/three_bodies/j_nohit_table.py

- `data/j_nohit/spins.csv`: for each of the 195 starts of `data/what_staying_needs.csv`, and for
  each pair, its reduced mass n, k = G m m', the spin s0 at the start (as s0^2, exact), the
  spin that a hit at d = 1/1000 m would need to be excluded (s_hit^2 = 2 n k d, the claim of
  `a_spin_floor_keeps_a_bound_pair_apart`), their ratio, and the distance at the start.
- `data/j_nohit/runs.csv`: one row for each start that `j_nohit_map.py` followed, and each pair,
  from `data/j_nohit/runs/<start>.json`. All numbers are exact fractions.
- `data/j_nohit/near.csv`: one row for each start, for the pair that is the nearest one at each step
  (where the bounds say which it is): the least spin, the size that the spin alone forces, the least
  size, and the greatest eccentricity while the pair is surely bound.

Everything but the float columns (named `... (float)`, for reading) is exact.
"""

import csv
import json
from fractions import Fraction
from pathlib import Path

import any_start_map
import what_could_be_kept_map as wm

HERE = Path(__file__).resolve().parent
DATA = HERE / "data" / "j_nohit"
D_HIT = Fraction(1, 1000)
PAIRS = wm.PAIRS


def _frac(x):
    return f"{x.numerator}/{x.denominator}"


def _f(text):
    return Fraction(text)


def spins():
    """The spins table, for every start of `what_staying_needs.csv`."""
    answers = {}
    with (HERE / "data" / "any_start_longer.csv").open() as file:
        for row in csv.DictReader(file):
            answers[row["number"]] = row["answer"]
    with (HERE / "data" / "what_staying_needs.csv").open() as file:
        needs = list(csv.DictReader(file))
    out = []
    for row in needs:
        number = row["number"]
        rows = any_start_map.draw("litmas", int(number))
        masses = [Fraction(m) for m, _, _ in rows]
        total = wm.energy(rows)
        for i, j in PAIRS:
            n = masses[i] * masses[j] / (masses[i] + masses[j])
            k = masses[i] * masses[j]
            way = [Fraction(b) - Fraction(a) for a, b in zip(rows[i][1], rows[j][1], strict=True)]
            pace = [Fraction(b) - Fraction(a) for a, b in zip(rows[i][2], rows[j][2], strict=True)]
            r2 = sum(x * x for x in way)
            v2 = sum(x * x for x in pace)
            dot = sum(x * y for x, y in zip(way, pace, strict=True))
            s2 = n * n * (r2 * v2 - dot * dot)  # s^2 = n^2 (r^2 v^2 - (r . v)^2), exact.
            hit2 = 2 * n * k * D_HIT
            r = wm._Iv(r2).root()
            w = -total
            star2 = n * k * k / (2 * w)  # s*^2 = n k^2 / (2 W), with W as an interval.
            out.append(
                {
                    "start": number,
                    "answer": answers.get(number, ""),
                    "pair": f"{i}{j}",
                    "n": _frac(n),
                    "k": _frac(k),
                    "s0^2": _frac(s2),
                    "s_hit^2": _frac(hit2),
                    "s0^2 over s_hit^2 (float)": f"{float(s2 / hit2):.6g}" if s2 else "0",
                    "s0^2 is 0": int(s2 == 0),
                    "r0 least": _frac(r.lo),
                    "r0 most": _frac(r.hi),
                    "v0 least": _frac(s2 / star2.hi - 1),
                    "v0 most": _frac(s2 / star2.lo - 1),
                }
            )
    DATA.mkdir(parents=True, exist_ok=True)
    with (DATA / "spins.csv").open("w", newline="") as file:
        table = csv.DictWriter(file, list(out[0]), lineterminator="\n")
        table.writeheader()
        table.writerows(out)
    return out


def runs():
    """The runs table, from the files that `j_nohit_map.py` wrote."""
    out = []
    for path in sorted((DATA / "runs").glob("*.json"), key=lambda p: p.stem.zfill(8)):
        data = json.loads(path.read_text())
        for pair in data["pairs"]:
            n, k = _f(pair["n"]), _f(pair["k"])
            hit2 = 2 * n * k * D_HIT
            s_lo, s_hi = _f(pair["s lo"]), _f(pair["s hi"])
            first_lo = _f(pair["s first lo"])
            out.append(
                {
                    "start": data["start"],
                    "ending": data["ending"],
                    "reached (s)": f"{float(_f(data['reached s'])):.6g}",
                    "steps": data["steps"],
                    "pair": pair["pair"],
                    "n": pair["n"],
                    "k": pair["k"],
                    "s first least": pair["s first lo"],
                    "s first most": pair["s first hi"],
                    "s least over run, certified": pair["s lo"],
                    "s least over run, reached": pair["s hi"],
                    "s at (s)": f"{pair['s at']:.6g}",
                    "s_hit^2": _frac(hit2),
                    "room over the hit floor, certified (float)": (
                        f"{float(s_lo * s_lo / hit2):.6g}"
                    ),
                    "least s over s at start, reached (float)": f"{float(s_hi / first_lo):.6g}",
                    "r least over run, certified": pair["r lo"],
                    "r least over run, reached": pair["r hi"],
                    "r at (s)": f"{pair['r at']:.6g}",
                    "e^2 most over run, certified": pair["e2 hi"],
                    "e^2 most over run, reached": pair["e2 lo"],
                    "e at (s)": f"{pair['e at']:.6g}",
                    "steps not surely bound": pair["steps not surely bound"],
                    "spin forces r at least, whole run": pair["f lo"],
                }
            )
    near = []
    for path in sorted((DATA / "runs").glob("*.json"), key=lambda p: p.stem.zfill(8)):
        data = json.loads(path.read_text())
        info = data["near"]
        e2 = None if info["e2 hi"] is None else _f(info["e2 hi"])
        near.append(
            {
                "start": data["start"],
                "ending": data["ending"],
                "reached (s)": f"{float(_f(data['reached s'])):.6g}",
                "steps": data["steps"],
                "steps with a clear near pair": info["steps"],
                "steps with no clear near pair": info["unclear"],
                "near pair not surely bound": info["unbound"],
                "near pairs": " ".join(info["pairs"]),
                "near spin least, certified": info["s lo"],
                "spin forces r at least, certified": info["f lo"],
                "r least, certified": info["r lo"],
                "e^2 most while surely bound, certified": info["e2 hi"],
                "1 - e least while bound (float)": ""
                if e2 is None
                else f"{1 - float(e2) ** 0.5:.6g}",
            }
        )
    with (DATA / "near.csv").open("w", newline="") as file:
        table = csv.DictWriter(file, list(near[0]), lineterminator="\n")
        table.writeheader()
        table.writerows(near)
    with (DATA / "runs.csv").open("w", newline="") as file:
        table = csv.DictWriter(file, list(out[0]), lineterminator="\n")
        table.writeheader()
        table.writerows(out)
    return out


def ingredients():
    """`ingredients.csv`: for each pair that is surely bound at every step of its run, whether each
    of the three ingredients fell to half of its value at the start, with the numbers.

    Halving is a test to compare the three, and has no other reason. A claim `fell` is made only
    when it follows from the bounds: s_hit-style, the value that the true motion reaches
    (an upper bound on its least) is at most half of the lower bound at the start. For the
    eccentricity, delta = 1 - e is halved when e reaches (1 + e0) / 2 with e0 the largest it can be
    at the start, which in squares is (4 A - 1 - B)^2 >= 4 B and 4 A - 1 - B >= 0, for
    A = e^2 reached and B = e0^2 most.
    """
    answers = {}
    with (HERE / "data" / "any_start_longer.csv").open() as file:
        for row in csv.DictReader(file):
            answers[row["number"]] = row["answer"]
    out = []
    for path in sorted((DATA / "runs").glob("*.json"), key=lambda p: p.stem.zfill(8)):
        data = json.loads(path.read_text())
        for pair in data["pairs"]:
            if pair["steps not surely bound"] != 0:
                continue
            s_first, r_first = _f(pair["s first lo"]), _f(pair["r first lo"])
            s_reach, r_reach = _f(pair["s hi"]), _f(pair["r hi"])
            a, b = _f(pair["e2 lo"]), _f(pair["e2 first hi"])
            gap = 4 * a - 1 - b
            delta_fell = gap >= 0 and gap * gap >= 4 * b
            out.append(
                {
                    "start": data["start"],
                    "answer": answers.get(
                        data["start"], "control" if data["start"] == "mirror" else ""
                    ),
                    "pair": pair["pair"],
                    "reached (s)": f"{float(_f(data['reached s'])):.6g}",
                    "s reached over s at start, at most": _frac(s_reach / s_first),
                    "spin fell to half": int(s_reach <= s_first / 2),
                    "r reached over r at start, at most": _frac(r_reach / r_first),
                    "size fell to half": int(r_reach <= r_first / 2),
                    "e^2 reached, at least": pair["e2 lo"],
                    "e^2 at start, at most": pair["e2 first hi"],
                    "delta fell to half": int(delta_fell),
                    "s over run (float)": f"{float(s_reach / s_first):.4g}",
                    "r over run (float)": f"{float(r_reach / r_first):.4g}",
                }
            )
    with (DATA / "ingredients.csv").open("w", newline="") as file:
        table = csv.DictWriter(file, list(out[0]), lineterminator="\n")
        table.writeheader()
        table.writerows(out)
    return out


def turns():
    """`turns.csv`: from the turns of note 8 (`data/what_could_be_kept`), the least spin."""
    kept = HERE / "data" / "what_could_be_kept"
    with (kept / "starts.csv").open() as file:
        energy = {row["start"]: row for row in csv.DictReader(file)}
    out = []
    for path in sorted(kept.glob("*.csv"), key=lambda p: p.stem.zfill(8)):
        name = path.stem
        if name == "starts":
            continue
        rows = any_start_map.draw("litmas", int(name)) if name != "mirror" else wm.MIRROR
        masses = [Fraction(m) for m, _, _ in rows]
        w = -_f(energy[name]["E most"])  # W = -E, the least that it can be.
        least = None
        count = 0
        with path.open() as file:
            for row in csv.DictReader(file):
                count += 1
                i, j = int(row["pair"][0]), int(row["pair"][1])
                k = masses[i] * masses[j]
                forced = (
                    max(Fraction(0), 1 + _f(row["v least"])) * k / (4 * w)
                )  # r >= (1 + v) k / (4 W).
                if least is None or forced < least[0]:
                    least = (forced, row["pair"], _f(row["v least"]), row["after"])
        if least is None:
            continue
        out.append(
            {
                "start": name,
                "turns placed": count,
                "least size forced by the spin at a turn": _frac(least[0]),
                "(float)": f"{float(least[0]):.6g}",
                "pair": least[1],
                "v least": _frac(least[2]),
                "at (s)": f"{float(_f(least[3])):.6g}",
            }
        )
    with (DATA / "turns.csv").open("w", newline="") as file:
        table = csv.DictWriter(file, list(out[0]), lineterminator="\n")
        table.writeheader()
        table.writerows(out)
    return out


if __name__ == "__main__":
    print(len(turns()), "rows of turns.csv")
    print(len(ingredients()), "rows of ingredients.csv")
    print(len(spins()), "rows of spins.csv")
    print(len(runs()), "rows of runs.csv")
