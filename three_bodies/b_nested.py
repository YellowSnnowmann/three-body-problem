"""Leaf B for starts that are two nested Kepler ellipses: the exact numbers, and a float guess.

Note 14 and `b_nested.totum.py` take the 65 of the 195 starts whose best pairing is two nested
Kepler ellipses (`data/kam_for_the_195.csv`, class `nested`). For the pairing (i, j | k) with
G = 1, the pair has relative place r and speed v, the far body has place R and speed V about the
pair's middle, and

- Min = mi + mj, M = Min + mk, n = mi mj / Min, N = mk Min / M;
- E_in = n v^2 / 2 - mi mj / r and E_out = N V^2 / 2 - mk Min / R, the two Kepler energies;
- U = E - E_in - E_out, which is, by the definition of the energies, exactly
  U = mk Min / R - mk mi / |rho_i| - mk mj / |rho_j|, rho_i the place of i seen from k;
- U_Q = -mk n (3 (r . R)^2 - r^2 R^2) / (2 R^5), the quadrupole term, and U - U_Q is
  bounded in note 14 by mk (mi t_i^3 + mj t_j^3) / (R (1 - t)), t_i = mj r / (Min R),
  t_j = mi r / (Min R), t the larger;
- eps = (mk / Min) (r / R)^3, the most that the tidal term can be of the pair's own pull, then.

`--table` writes, for each nested start, bounds in exact fractions at t = 0 to `data/b_nested.csv`.
Every bound is rounded outward, so it holds. `--float` follows each start in **floats**
(Dormand-Prince as `who_leaves_nearby_map`) until the pairing stops being two nested ellipses, a
hit, or the time or the turns asked for are over, and writes one row per start to
`data/b_nested_float.csv`, and the elements at each turn of the far body to
`data/b_nested_turns.csv` (`--suffix _long` and `--only` write a second pair, for the starts with
the least alpha, whose far body takes long to turn). That is a **guess**: it proves nothing, and
after some turns a float run has left the true motion.

    uv run python examples/three_bodies/b_nested.py --table
    nice -n 10 uv run python examples/three_bodies/b_nested.py --float --processes 16
"""

import argparse
import csv
import math
import time
from fractions import Fraction
from multiprocessing import Pool
from pathlib import Path

import any_start_map
import kam_map
import who_leaves_nearby_map as wl
from what_could_be_kept_map import _Iv, energy

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
KAM = DATA / "kam_for_the_195.csv"
LONGER = DATA / "any_start_longer.csv"
TABLE = DATA / "b_nested.csv"
FLOATS = DATA / "b_nested_float.csv"
TURNS = DATA / "b_nested_turns.csv"
STORE = 64


def nested_starts():
    """The nested starts of the 195, as rows of the exact table, with how the long run ended."""
    with LONGER.open(newline="") as file:
        longer = {r["number"]: r["answer"] for r in csv.DictReader(file)}
    out = []
    with KAM.open(newline="") as file:
        for row in csv.DictReader(file):
            if row["class"] == "nested":
                row["answer"] = longer[row["number"]]
                out.append(row)
    return out


def masses_of(row):
    """The three masses, the pair (i, j), and the far body k of a row."""
    masses = [Fraction(x) for x in row["masses"].split()]
    i, j = int(row["pair"][0]), int(row["pair"][1])
    return masses, i, j, int(row["far"])


def _cell(x):
    def down(y):
        return Fraction((y.numerator << STORE) // y.denominator, 1 << STORE)

    lo, hi = down(x.lo), -down(-x.hi)
    return f"{lo.numerator}/{lo.denominator}", f"{hi.numerator}/{hi.denominator}"


def exact_now(number, pair):
    """Bounds, exact, at t = 0 for the pairing (i, j | k) of start `number`."""
    rows = any_start_map.draw("litmas", number)
    masses, places, speeds = kam_map.centred(rows)
    i, j = pair
    k = 3 - i - j
    mi, mj, mk = masses[i], masses[j], masses[k]
    min_, total = mi + mj, mi + mj + mk
    n, big_n = mi * mj / min_, mk * min_ / total
    way = [b - a for a, b in zip(places[i], places[j], strict=True)]
    pace = [b - a for a, b in zip(speeds[i], speeds[j], strict=True)]
    mid = [(mi * a + mj * b) / min_ for a, b in zip(places[i], places[j], strict=True)]
    drift = [(mi * a + mj * b) / min_ for a, b in zip(speeds[i], speeds[j], strict=True)]
    out = [c - m for c, m in zip(places[k], mid, strict=True)]
    rate = [c - m for c, m in zip(speeds[k], drift, strict=True)]
    r2, big2 = sum(x * x for x in way), sum(x * x for x in out)
    r, big = _Iv(r2).root(), _Iv(big2).root()
    e_in = n * sum(x * x for x in pace) / 2 - mi * mj / r
    e_out = big_n * sum(x * x for x in rate) / 2 - mk * min_ / big
    dot = sum(a * b for a, b in zip(way, out, strict=True))
    u_q = -mk * n * (3 * dot * dot - r2 * big2) / (2 * big2 * big2 * big)
    # rho_i = place of i seen from k, rho_j likewise: the true U.
    pi = [-(mj / min_) * x for x in way]  # place of i about the middle of the pair
    pj = [(mi / min_) * x for x in way]
    rho_i = _Iv(sum((a - b) ** 2 for a, b in zip(pi, out, strict=True))).root()
    rho_j = _Iv(sum((a - b) ** 2 for a, b in zip(pj, out, strict=True))).root()
    u = mk * min_ / big - mk * mi / rho_i - mk * mj / rho_j
    total_e = energy(list(zip(masses, places, speeds, strict=True)))
    t_i, t_j = (mj / min_) * r / big, (mi / min_) * r / big
    t_max = _Iv(max(t_i.hi, t_j.hi))
    tail = mk / big * (mi * t_i * t_i * t_i + mj * t_j * t_j * t_j) / (1 - t_max)
    eps = (mk / min_) * (r / big) * (r / big) * (r / big)
    return {
        "E": total_e,
        "E in": e_in,
        "E out": e_out,
        "U": u,
        "U_Q": u_q,
        "tail": tail,
        "identity": total_e - e_in - e_out - u,
        "eps": eps,
        "r/R": r / big,
    }


def table():
    """Write the exact bounds at t = 0 for the nested starts."""
    rows = []
    for row in nested_starts():
        _, i, j, _ = masses_of(row)
        got = exact_now(int(row["number"]), (i, j))
        out = {"number": row["number"], "pair": row["pair"], "answer": row["answer"]}
        for key, value in got.items():
            out[f"{key} least"], out[f"{key} most"] = _cell(value)
        rows.append(out)
    with TABLE.open("w", newline="") as file:
        w = csv.DictWriter(file, list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {len(rows)} rows to {TABLE}")


# --- A guess, in floats. Nothing below proves anything. ---


def elements(m, y, i, j, wide, total_e):
    """Float elements of the pairing (i, j | k) from a state `y` (places, then speeds)."""
    k = 3 - i - j
    n3 = 3 * wide

    def pl(b):
        return y[b * wide : (b + 1) * wide]

    def sp(b):
        return y[n3 + b * wide : n3 + (b + 1) * wide]

    mi, mj, mk = m[i], m[j], m[k]
    min_ = mi + mj
    big_m = min_ + mk
    n, big_n = mi * mj / min_, mk * min_ / big_m
    way = [b - a for a, b in zip(pl(i), pl(j), strict=True)]
    pace = [b - a for a, b in zip(sp(i), sp(j), strict=True)]
    mid = [(mi * a + mj * b) / min_ for a, b in zip(pl(i), pl(j), strict=True)]
    drift = [(mi * a + mj * b) / min_ for a, b in zip(sp(i), sp(j), strict=True)]
    out = [c - d for c, d in zip(pl(k), mid, strict=True)]
    rate = [c - d for c, d in zip(sp(k), drift, strict=True)]
    r, big = math.sqrt(sum(x * x for x in way)), math.sqrt(sum(x * x for x in out))
    e_in = n * sum(x * x for x in pace) / 2 - mi * mj / r
    e_out = big_n * sum(x * x for x in rate) / 2 - mk * min_ / big
    got = {
        "r": r,
        "R": big,
        "R.V": sum(a * b for a, b in zip(out, rate, strict=True)),
        "E in": e_in,
    }
    got["E out"] = e_out
    got["U"] = total_e - e_in - e_out
    dot = sum(a * b for a, b in zip(way, out, strict=True))
    got["U_Q"] = -mk * n * (3 * dot * dot - r * r * big * big) / (2 * big**5)
    got["eps"] = mk / min_ * (r / big) ** 3
    if e_in >= 0 or e_out >= 0:
        return got
    a_in, a_out = mi * mj / (2 * -e_in), mk * min_ / (2 * -e_out)

    def cross2(a, b):
        return (
            sum(x * x for x in a) * sum(x * x for x in b)
            - sum(x * z for x, z in zip(a, b, strict=True)) ** 2
        )

    h2 = cross2(way, pace)  # |r x v|^2
    c2 = cross2(out, rate)
    # e^2 = 1 + 2 E c^2 / (reduced mass (G m m')^2), with the spin c = reduced mass (r x v).
    e1 = max(0.0, 1 + 2 * e_in * n * n * h2 / (n * (mi * mj) ** 2))
    e2 = max(0.0, 1 + 2 * e_out * big_n * big_n * c2 / (big_n * (mk * min_) ** 2))
    got |= {"a in": a_in, "a out": a_out, "e in": math.sqrt(e1), "e out": math.sqrt(e2)}
    got["q"] = a_in * (1 + got["e in"]) / (a_out * (1 - got["e out"])) if got["e out"] < 1 else 9.0
    return got


def float_run(number, row, seconds, turns_wanted, until):
    """Follow a start in floats. Rows at each apocentre of the far body (R.V from above 0 to 0)."""
    rows = any_start_map.draw("litmas", number)
    mx, p0, s0 = kam_map.centred(rows)
    m = [float(x) for x in mx]
    _, i, j, _ = masses_of(row)
    wide = len(rows[0][1])
    y = [float(x) for p in p0 for x in p] + [float(x) for v in s0 for x in v]
    total_e = float(energy(list(zip(mx, p0, s0, strict=True))).lo)
    size = float(wl.SIZE) * 1.01
    begin = time.time()
    now, step, steps, last, ending, found = 0.0, 1e-4, 0, None, "time", []
    first = wl._rate(y, m, wide)
    while now < until and len(found) < turns_wanted:
        if time.time() - begin > seconds:
            ending = "seconds"
            break
        stages = [first]
        for s in range(1, 7):
            point = [
                value + step * sum(a * k[c] for a, k in zip(wl._A[s], stages, strict=False))
                for c, value in enumerate(y)
            ]
            stages.append(wl._rate(point, m, wide))
        error = max(
            abs(step * sum(e * k[c] for e, k in zip(wl._E, stages, strict=True)))
            for c in range(len(y))
        )
        if error <= wl.TOLERANCE:
            now, y, first, steps = now + step, point, stages[6], steps + 1
            least, _ = wl._seen(y, m, wide)
            if least <= size:
                ending = "hit"
                break
            got = elements(m, y, i, j, wide, total_e)
            if "q" not in got:
                ending = "pair lost"
                break
            if got["q"] >= 1.0:
                ending = "ellipses cross"
                break
            sign = got["R.V"]
            if last is not None and last > 0 >= sign:
                found.append({"turn": len(found), "time": now} | got)
            last = sign
        step *= min(4.0, max(0.2, 0.9 * (wl.TOLERANCE / max(error, 1e-300)) ** 0.2))
        if step < 1e-13:
            ending = "hit"
            break
    return found, ending, now, steps


def _job(args):
    row, seconds, turns, until = args
    number = int(row["number"])
    try:
        found, ending, now, steps = float_run(number, row, seconds, turns, until)
    except Exception as err:  # a start the run cannot take is written down, not hidden
        return number, [], f"error {type(err).__name__}", 0.0, 0
    return number, found, ending, now, steps


def floats(processes, seconds, turns, until, only, suffix=""):
    """Follow the nested starts in floats and write the two tables."""
    jobs = [
        (r, seconds, turns, until) for r in nested_starts() if not only or int(r["number"]) in only
    ]
    answers = {int(r["number"]): r["answer"] for r in nested_starts()}
    with Pool(processes) as pool:
        done = list(pool.imap_unordered(_job, jobs))
    done.sort()
    keys = ["E in", "E out", "U", "U_Q", "eps", "r", "R", "a in", "a out", "e in", "e out", "q"]
    names = [
        FLOATS.with_name(f"b_nested_float{suffix}.csv"),
        TURNS.with_name(f"b_nested_turns{suffix}.csv"),
    ]
    with names[0].open("w", newline="") as file, names[1].open("w", newline="") as each:
        w = csv.writer(file, lineterminator="\n")
        w.writerow(["number", "answer", "turns", "ending", "time", "steps"])
        t = csv.writer(each, lineterminator="\n")
        t.writerow(["number", "turn", "time", *keys])
        for number, found, ending, now, steps in done:
            w.writerow([number, answers[number], len(found), ending, f"{now:.6g}", steps])
            for c in found:
                t.writerow([number, c["turn"], f"{c['time']:.9g}"] + [f"{c[k]:.12g}" for k in keys])
    print(f"wrote {len(done)} starts")


def main():
    """Write the exact table, or follow the nested starts in floats."""
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--table", action="store_true")
    p.add_argument("--float", action="store_true", dest="floats")
    p.add_argument("--processes", type=int, default=8)
    p.add_argument("--seconds", type=float, default=120.0)
    p.add_argument("--turns", type=int, default=60)
    p.add_argument("--time", type=float, default=1e5)
    p.add_argument("--suffix", default="")
    p.add_argument("--only", type=int, nargs="*", default=[])
    g = p.parse_args()
    if g.table:
        table()
    if g.floats:
        floats(g.processes, g.seconds, g.turns, g.time, set(g.only), g.suffix)


if __name__ == "__main__":
    main()
