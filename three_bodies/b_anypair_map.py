"""Where the far body is, turn by turn, for the starts of the case "one energy, of any pair".

`what_staying_rests_on.totum.py` says that, beyond a size S1, the three stay exactly if the far body
turns back on each trip and the pair that it left keeps its energy above E + e at each of those
turns. Which body is far may change from trip to trip. This script counts how often it does, in
runs that are **floats, and prove nothing**: a float run is only a guess at what the exact run
(`b_anypair_exact.py`) will find. For each start of the case it follows the motion with an adaptive
Dormand-Prince step, and at each turn of a far body (the far body is the one that is not in the
nearest pair, its distance R from the middle of that pair has R R' going from plus to minus, and
R is at least 3 times the pair's distance) it writes

- `far`, the far body, and `u`, (E of the pair that it left - E) / W with W = -E, for that pair, and
  `u of the others`, the same number for the other two pairs, as one pair is nearest only;
- the least distance of any two since the last turn.

`data/b_anypair_floats.csv` has one row for each start. Run it from the root of the repository:

    nice uv run python examples/three_bodies/b_anypair_map.py --numbers 35 61 ... --processes 60
        --seconds 600 --out data/b_anypair_floats.csv

writes the rows and `data/b_anypair_floats.turns.csv`. Then `--table --floats <rows>... --turns
<turns>...` joins them with the exact runs of `b_anypair_exact.py` and the sizes S1, and writes
`data/b_anypair_cases.csv` and `data/b_anypair_steps.csv`, which `b_anypair.totum.py` reads.
"""

import argparse
import csv
import math
import time
from fractions import Fraction
from itertools import pairwise
from multiprocessing import Pool
from pathlib import Path

import any_start_map
import what_could_be_kept_map as kept

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
EXACT = DATA / "b_anypair"
FLOAT_COLUMNS = (
    "t",
    "ending",
    "turns",
    "changes",
    "far bodies",
    "most R",
    "least u",
    "least u, second half",
    "least distance",
)
PAIRS = ((0, 1), (0, 2), (1, 2))
# Dormand and Prince, 5(4).
_C = (0, 1 / 5, 3 / 10, 4 / 5, 8 / 9, 1, 1)
_A = (
    (),
    (1 / 5,),
    (3 / 40, 9 / 40),
    (44 / 45, -56 / 15, 32 / 9),
    (19372 / 6561, -25360 / 2187, 64448 / 6561, -212 / 729),
    (9017 / 3168, -355 / 33, 46732 / 5247, 49 / 176, -5103 / 18656),
    (35 / 384, 0, 500 / 1113, 125 / 192, -2187 / 6784, 11 / 84),
)
_E = (71 / 57600, 0, -71 / 16695, 71 / 1920, -17253 / 339200, 22 / 525, -1 / 40)


def _field(y, m):
    """Rates of places and velocities for three bodies in three directions, G = 1."""
    out = [y[9], y[10], y[11], y[12], y[13], y[14], y[15], y[16], y[17]] + [0.0] * 9
    for i, j in PAIRS:
        d = [y[3 * j + k] - y[3 * i + k] for k in range(3)]
        r3 = (d[0] * d[0] + d[1] * d[1] + d[2] * d[2]) ** 1.5
        for k in range(3):
            out[9 + 3 * i + k] += m[j] * d[k] / r3
            out[9 + 3 * j + k] -= m[i] * d[k] / r3
    return out


def _distances(y):
    return [math.dist(y[3 * i : 3 * i + 3], y[3 * j : 3 * j + 3]) for i, j in PAIRS]


def _energy(y, m):
    moving = sum(m[i] * sum(v * v for v in y[9 + 3 * i : 12 + 3 * i]) / 2 for i in range(3))
    pull = sum(m[i] * m[j] / d for (i, j), d in zip(PAIRS, _distances(y), strict=True))
    return moving - pull


def _pair_energy(y, m, i, j):
    n = m[i] * m[j] / (m[i] + m[j])
    pace = sum((y[9 + 3 * j + k] - y[9 + 3 * i + k]) ** 2 for k in range(3))
    return n * pace / 2 - m[i] * m[j] / math.dist(y[3 * i : 3 * i + 3], y[3 * j : 3 * j + 3])


def _far(y, m):
    """The far body, the nearest pair, R, R R', and the pair's distance."""
    dist = _distances(y)
    near = min(range(3), key=dist.__getitem__)
    i, j = PAIRS[near]
    k = 3 - i - j
    pair = m[i] + m[j]
    way = [y[3 * k + a] - (m[i] * y[3 * i + a] + m[j] * y[3 * j + a]) / pair for a in range(3)]
    pace = [
        y[9 + 3 * k + a] - (m[i] * y[9 + 3 * i + a] + m[j] * y[9 + 3 * j + a]) / pair
        for a in range(3)
    ]
    return (
        k,
        (i, j),
        math.sqrt(sum(x * x for x in way)),
        sum(a * b for a, b in zip(way, pace, strict=True)),
        dist[near],
    )


def run(number, seconds, until, tol=1e-11):
    """Follow start `number` for `seconds` on the clock, or to time `until`. Return its turns."""
    rows = any_start_map.draw("litmas", number)
    m = [float(r[0]) for r in rows]
    y = [0.0] * 18
    for i, (_, place, speed) in enumerate(rows):
        for k in range(len(place)):
            y[3 * i + k], y[9 + 3 * i + k] = float(place[k]), float(speed[k])
    # Put the centre of mass at rest at the origin.
    total = sum(m)
    for block in (0, 9):
        for k in range(3):
            c = sum(m[i] * y[block + 3 * i + k] for i in range(3)) / total
            for i in range(3):
                y[block + 3 * i + k] -= c
    e0 = _energy(y, m)
    w = -e0
    t, h = 0.0, 1e-3
    began = time.process_time()
    turns, last_lean, ending = [], None, "time"
    near_least = math.inf
    ke = _field(y, m)
    steps = tries = 0
    while t < until:
        tries += 1
        if tries % 256 == 0 and time.process_time() - began > seconds:
            ending = "seconds"
            break
        if h < 1e-13:
            ending = "close"  # The step shrank to nothing: two bodies met, as far as floats see.
            break
        k = [ke]
        for s in range(1, 7):
            z = [
                y[q] + h * sum(a * kk[q] for a, kk in zip(_A[s], k, strict=False))
                for q in range(18)
            ]
            k.append(_field(z, m))
        new = [
            y[q] + h * sum(a * kk[q] for a, kk in zip(_A[6], k, strict=False)) for q in range(18)
        ]
        # The last stage is at the new point, so k[6] is the field there.
        err = max(
            abs(h * sum(c * kk[q] for c, kk in zip(_E, k, strict=True)))
            / (tol * (1 + abs(new[q])) * 1e3)
            for q in range(18)
        )
        if err <= 1:
            y, ke, t = new, k[6], t + h
            steps += 1
            dist = _distances(y)
            near_least = min(near_least, min(dist))
            far, (i, j), big, lean, small = _far(y, m)
            if big > 3 * small:
                if last_lean is not None and last_lean[0] == far and last_lean[1] > 0 >= lean:
                    others = [
                        (_pair_energy(y, m, a, b) - e0) / w for (a, b) in PAIRS if (a, b) != (i, j)
                    ]
                    turns.append(
                        (
                            t,
                            far,
                            big,
                            (_pair_energy(y, m, i, j) - e0) / w,
                            others,
                            near_least,
                            small,
                        )
                    )
                    near_least = math.inf
                last_lean = (far, lean)
            else:
                last_lean = None
            if big > 1e4:
                ending = "far"
                break
        if err != err:
            ending = "close"
            break
        h *= min(4.0, max(0.2, 0.9 * err ** (-0.2))) if err > 0 else 4.0
        h = min(h, 1.0)
    return {"number": number, "turns": turns, "t": t, "ending": ending, "steps": steps, "e": e0}


def _summary(r):
    turns = r["turns"]
    fars = [x[1] for x in turns]
    changes = sum(1 for a, b in pairwise(fars) if a != b)
    us = [x[3] for x in turns]
    return {
        "number": r["number"],
        "t": f"{r['t']:.6g}",
        "ending": r["ending"],
        "turns": len(turns),
        "changes": changes,
        "far bodies": "".join(sorted(set(map(str, fars)))),
        "most R": f"{max((x[2] for x in turns), default=0):.4g}",
        "least u": f"{min(us, default=0):.4g}",
        "least u, second half": f"{min(us[len(us) // 2 :], default=0):.4g}",
        "least distance": f"{min((x[5] for x in turns), default=0):.4g}",
    }


def scales(rows, near=Fraction(1, 1000)):
    """The explicit size S1 of `fact_what_is_left`, as three exact fractions, one for each far body.

    S1 = max(8 rho, 2 C / K) with rho = 2 rho0, rho0 = G P / W, C = 6 K rho + jm^2, and
    jm^2 = (2 L^2 + 4 mu12 rho^2 G P / d) / mu_f^2, as in `the_spin_of_the_far_body_is_bounded`.
    W is only known to lie between bounds (`what_could_be_kept_map.energy`), and S1 rises with
    rho, so the answer uses the smallest rho0 that W allows. Which body is far is not known
    beforehand, and S1 depends on it through the reduced mass of the far body, so the answer is a
    list of three sizes, one for each body as the far one. The light body gives the largest.
    """
    m = [Fraction(r[0]) for r in rows]
    total = sum(m)
    products = sum(m[i] * m[j] for i, j in PAIRS)
    energy = kept.energy(rows)
    pad = lambda v: [Fraction(x) for x in v] + [Fraction(0)] * (3 - len(v))  # noqa: E731
    places, speeds = [pad(r[1]) for r in rows], [pad(r[2]) for r in rows]
    centre = [sum(m[i] * places[i][a] for i in range(3)) / total for a in range(3)]
    drift = [sum(m[i] * speeds[i][a] for i in range(3)) / total for a in range(3)]
    spin = [Fraction(0)] * 3
    for i in range(3):
        x = [places[i][a] - centre[a] for a in range(3)]
        v = [speeds[i][a] - drift[a] for a in range(3)]
        turn = [x[1] * v[2] - x[2] * v[1], x[2] * v[0] - x[0] * v[2], x[0] * v[1] - x[1] * v[0]]
        spin = [s + m[i] * c for s, c in zip(spin, turn, strict=True)]
    spin2 = sum(s * s for s in spin)

    def size(rho0):
        rho = 2 * rho0
        found = []
        for far in range(3):
            i, j = (a for a in range(3) if a != far)
            pair = m[i] * m[j] / (m[i] + m[j])
            reduced = m[far] * (m[i] + m[j]) / total
            spun = (2 * spin2 + 4 * pair * rho**2 * products / near) / reduced**2
            c = 6 * total * rho + spun
            found.append(max(8 * rho, 2 * c / total))
        return found

    return size(products / -energy.lo)


def margin_signs(rows):
    """The sign of E_pair - E at the start, for the pairs 01, 02, 12, as three of `+`, `-`, `?`.

    From the bounds of `what_could_be_kept_map`. `?` says that the bounds do not decide it.
    """
    m = [Fraction(r[0]) for r in rows]
    total = kept.energy(rows)
    out = ""
    for i, j in PAIRS:
        n = m[i] * m[j] / (m[i] + m[j])
        way = [Fraction(b) - Fraction(a) for a, b in zip(rows[i][1], rows[j][1], strict=True)]
        pace = [Fraction(b) - Fraction(a) for a, b in zip(rows[i][2], rows[j][2], strict=True)]
        r = kept._Iv(sum(x * x for x in way)).root()
        here = n * sum(x * x for x in pace) / 2 - m[i] * m[j] / r
        gap = here - total
        out += "+" if gap.lo > 0 else "-" if gap.hi < 0 else "?"
    return out


def _fraction(text):
    top, _, bottom = text.partition("/")
    return Fraction(int(top), int(bottom or 1))


def _exact_turns(number):
    path = EXACT / f"{number}.csv"
    return _read(path) if path.exists() else []


def _read(path):
    with path.open(newline="") as file:
        return list(csv.DictReader(file))


def table(floats, turns, out=DATA / "b_anypair_cases.csv"):
    """Join what is known of each start of the case, and write `data/b_anypair_cases.csv`.

    `floats` and `turns` are the files that `main` wrote (lists, one for each batch of starts). Each
    row has the start, its answer in `any_start_longer.csv`, its KAM class, S1, the float runs, and
    the exact runs of `b_anypair_exact.py` if there are any. The far body is said to have changed if
    either kind of run saw two turns in a row with different far bodies. The steps of the float runs
    go to `data/b_anypair_steps.csv`: each pair of turns in a row, with the far body and u at each.
    It is a handover if the far bodies differ.
    """
    need = {r["number"]: r for r in _read(DATA / "what_staying_needs.csv")}
    longer = {r["number"]: r for r in _read(DATA / "any_start_longer.csv")}
    kam = {r["number"]: r for r in _read(DATA / "kam_for_the_195.csv")}
    ran = {r["number"]: r for path in floats for r in _read(path)}
    seen = {}
    for path in turns:
        for r in _read(path):
            seen.setdefault(r["number"], []).append(r)
    ends = {}
    if (EXACT / "ends.csv").exists():
        with (EXACT / "ends.csv").open(newline="") as file:
            ends = {r[0]: r for r in csv.reader(file)}
    rows, hands = [], []
    for number, row in need.items():
        if row["what is left"] != "one energy, of any pair":
            continue
        sizes = scales(any_start_map.draw("litmas", int(number)))
        run = ran.get(number, {})
        mine = seen.get(number, [])
        for a, b in pairwise(mine):
            hands.append(
                {
                    "number": number,
                    "t": b["t"],
                    "far before": a["far"],
                    "far after": b["far"],
                    "u before": a["u"],
                    "u after": b["u"],
                }
            )
        flat = _exact_turns(number)
        sizes_seen = {}
        for r in flat:
            sizes_seen[r["far"]] = max(
                sizes_seen.get(r["far"], Fraction(0)), _fraction(r["R most"])
            )
        fars = [r["far"] for r in flat if _fraction(r["R least"]) >= 3 * _fraction(r["r most"])]
        far_floats = {}
        for r in mine:
            far_floats[r["far"]] = max(far_floats.get(r["far"], 0.0), float(r["R"]))
        ending = ends.get(number, ["", "", "", "", ""])
        rows.append(
            {
                "number": number,
                "answer": longer[number]["answer"],
                "class": kam[number]["class"],
                "signs at x0": margin_signs(any_start_map.draw("litmas", int(number))),
                "plane": kam[number]["plane"],
                **{f"S1 least, far {k}": f"{float(x):.4g}" for k, x in enumerate(sizes)},
                **{f"float {k}": run.get(k, "") for k in FLOAT_COLUMNS},
                **{
                    f"float most R, far {k}": f"{far_floats.get(str(k), 0.0):.4g}" for k in range(3)
                },
                "exact turns": len(fars),
                "exact changes": sum(1 for a, b in pairwise(fars) if a != b),
                "exact t": f"{float(_fraction(flat[-1]['before'])):.6g}" if flat else "0",
                "exact ending": ending[2],
                **{
                    f"exact most R, far {k}": f"{float(sizes_seen.get(str(k), Fraction(0))):.4g}"
                    for k in range(3)
                },
            }
        )
    with out.open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    with out.with_name("b_anypair_steps.csv").open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(hands[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(hands)


def _job(args):
    return run(*args)


def main():
    """Run the starts of `scratch` list or the case, and write the table."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--numbers", nargs="*", type=int)
    parser.add_argument("--processes", type=int, default=4)
    parser.add_argument("--seconds", type=float, default=600)
    parser.add_argument("--time", type=float, default=1e9)
    parser.add_argument("--out", type=Path, default=DATA / "b_anypair_floats.csv")
    parser.add_argument("--table", action="store_true", help="join the runs, and stop")
    parser.add_argument("--floats", nargs="*", type=Path, default=[])
    parser.add_argument("--turns", nargs="*", type=Path, default=[])
    given = parser.parse_args()
    if given.table:
        table(given.floats, given.turns)
        return
    with Pool(given.processes) as pool:
        done = sorted(
            pool.imap_unordered(_job, [(n, given.seconds, given.time) for n in given.numbers], 1),
            key=lambda r: r["number"],
        )
    rows = [_summary(r) for r in done]
    with given.out.open("w", newline="") as file:
        out = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
    turns = given.out.with_suffix(".turns.csv")
    with turns.open("w", newline="") as file:
        out = csv.writer(file, lineterminator="\n")
        out.writerow(["number", "t", "far", "R", "u", "u of the others", "least distance since"])
        for r in done:
            for t, far, big, u, others, near, _ in r["turns"]:
                out.writerow(
                    [
                        r["number"],
                        f"{t:.6g}",
                        far,
                        f"{big:.5g}",
                        f"{u:.5g}",
                        " ".join(f"{x:.5g}" for x in others),
                        f"{near:.4g}",
                    ]
                )


if __name__ == "__main__":
    main()
