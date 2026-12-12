"""Secular quantities of the starts that are left, and how well the true motion keeps them.

Note 13 asks whether an orbit-averaged quantity could be the number j of Leaf B. In a hierarchical
triple, an inner pair i, j and a far body k, the motion averaged over both Kepler orbits keeps more
than the full one does. This script measures those quantities. G = 1 throughout. For the pairing
(i, j | k), with relative place r and velocity v of j to i, and R and V of k to the pair's middle,

- Min = mi + mj, n = mi mj / Min, N = mk Min / M, M = mi + mj + mk;
- E_in = n v^2 / 2 - mi mj / |r| and E_out = N V^2 / 2 - mk Min / |R|, the Kepler energies;
- a_in = mi mj / (2 |E_in|) and a_out = mk Min / (2 |E_out|), which are the Kepler actions
  (Delaunay L = n sqrt(Min a)) up to a power: a Kepler action is kept exactly when a is;
- h = r x v and H = R x V, the specific spins; e_in = |(v x h) / Min - r / |r||, and
  e_out = |(V x H) / M - R / |R||, with (1 - e^2) = h^2 / (Min a_in) and H^2 / (M a_out);
- K^2 = (1 - e_in^2) cos^2 i = (h . H)^2 / (|H|^2 Min a_in), the square of the Kozai constant;
- Q = -(mi mj mk a_in^2) / (8 Min a_out^3 (1 - e_out^2)^(3/2)) times
  (-1 + 6 e_in^2 + 3 K^2 - 15 (e_vec . H / |H|)^2), the quadrupole averaged energy (Lidov 1962,
  Kozai 1962, in the form of Naoz, arXiv:1601.07175, eq. for H_quad, rewritten by me with
  e sin i sin w = e_vec . H / |H| and sin^2 i (1 - e^2) = (1 - e^2) - K^2);
- eps = (a_in / a_out) e_out / (1 - e_out^2) |mi - mj| / Min, the octupole parameter;
- (P_out / P_in)^2 = (a_out / a_in)^3 Min / M, how many inner orbits one outer one holds.

Each is a bound. `table` writes the exact start's bounds (outward-rounded roots of exact
fractions) for each of the 195 starts and its best pairing to `data/j_secular/table.csv`.

`--float N` follows start N in **floats** (Dormand-Prince, as `who_leaves_nearby_map`), and writes
the elements at each turn of the far body, the moment R . V goes from above 0 to below 0, to
`data/j_secular/float_N.csv`. This is a **guess**: it proves nothing, and after some turns a
float run has left the true motion. `--exact N` follows start N with the exact steps of
`settled_by` as `kam_map --follow`, and writes bounds of the same elements at the end of the first
step after each turn, to `data/j_secular/exact_N.csv`. Those bounds hold, and they say that the true
motion had them within one step after a turn. They say nothing of the next turn.

    uv run python examples/three_bodies/j_secular_map.py
    nice -n 10 uv run python examples/three_bodies/j_secular_map.py --float-all --processes 40
    nice -n 10 uv run python examples/three_bodies/j_secular_map.py --exact 376 --seconds 1500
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
DATA = HERE / "data" / "j_secular"
PAIRS = ((0, 1), (0, 2), (1, 2))
STORE = 64
KEYS = ("u", "E in", "E out", "a in", "a out", "e in2", "e out2", "K2", "Q", "eps", "P2")


def _pad(x):
    return list(x) + [x[0] * 0] * (3 - len(x))


def _cross(a, b):
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


def _rt(x):
    """A square root, of an interval or a float."""
    return x.root() if isinstance(x, _Iv) else math.sqrt(x)


def _dt(a, b):
    return sum((x * y for x, y in zip(a, b, strict=True)), a[0] * 0)


def elements(masses, places, speeds, i, j, loss):
    """The secular elements of the pairing (i, j | k), and R . V, for one kind of number.

    `masses` are Fractions, `places` and `speeds` lists of three-vectors of `_Iv` or of floats, and
    `loss` is W = -E of the whole start, as an `_Iv` or a float; u = 1 + E_in / W is the number of
    Leaf B. A key is missing if the Kepler motions are not both bound at this moment, or if e_out
    may be 1 or more.
    """
    k = 3 - i - j
    mi, mj, mk = masses[i], masses[j], masses[k]
    min_, total = mi + mj, mi + mj + mk
    n, big = mi * mj / min_, mk * min_ / total
    way = [b - a for a, b in zip(places[i], places[j], strict=True)]
    pace = [b - a for a, b in zip(speeds[i], speeds[j], strict=True)]
    mid = [(mi * a + mj * b) / min_ for a, b in zip(places[i], places[j], strict=True)]
    drift = [(mi * a + mj * b) / min_ for a, b in zip(speeds[i], speeds[j], strict=True)]
    out = [c - m for c, m in zip(places[k], mid, strict=True)]
    rate = [c - m for c, m in zip(speeds[k], drift, strict=True)]
    r, rr = _rt(_dt(way, way)), _rt(_dt(out, out))
    e_in = n * _dt(pace, pace) / 2 - mi * mj / r
    e_out = big * _dt(rate, rate) / 2 - mk * min_ / rr
    row = {"R.V": _dt(out, rate)}
    hi_e = e_in.hi if isinstance(e_in, _Iv) else e_in
    ho_e = e_out.hi if isinstance(e_out, _Iv) else e_out
    if not (hi_e < 0 and ho_e < 0):
        return row
    h, hh = _cross(way, pace), _cross(out, rate)
    a_in, a_out = mi * mj / (-2 * e_in), mk * min_ / (-2 * e_out)
    ev = [x / min_ - y / r for x, y in zip(_cross(pace, h), way, strict=True)]
    eo = [x / total - y / rr for x, y in zip(_cross(rate, hh), out, strict=True)]
    e_in2, e_out2 = _dt(ev, ev), _dt(eo, eo)
    h2 = _dt(hh, hh)
    k2 = _dt(h, hh) * _dt(h, hh) / (h2 * min_ * a_in)
    flat = _dt(ev, hh) * _dt(ev, hh) / h2
    bracket = -1 + 6 * e_in2 + 3 * k2 - 15 * flat
    row["u"] = 1 + e_in / loss
    row |= {"E in": e_in, "E out": e_out, "a in": a_in, "a out": a_out}
    row |= {"e in2": e_in2, "e out2": e_out2, "K2": k2}
    row["P2"] = _cube(a_out / a_in) * (min_ / total)
    left = 1 - e_out2
    if (left.lo if isinstance(left, _Iv) else left) <= 0:
        return row
    root = _rt(left)
    row["Q"] = (
        -(mi * mj * mk * a_in * a_in)
        / (8 * min_ * a_out * a_out * a_out * root * root * root)
        * bracket
    )
    row["eps"] = (a_in / a_out) * _rt(e_out2) / left * (abs(mi - mj) / min_)
    return row


def _cube(x):
    return x * x * x


# --- 1. The table: the 195 starts, by exact bounds. ---


def _best_pairing(masses, places, speeds):
    """The pairing that `kam_map` calls best, as (i, j)."""
    chosen, kind = kam_map.best([kam_map.kepler(masses, places, speeds, i, j) for i, j in PAIRS])
    return chosen["pair"], kind


def _cell(x):
    return "" if x is None else "{}/{}".format(*kam_map._cell(x))


def _lohi(x):
    lo, hi = kam_map._cell(x)
    return lo, hi


def table_row(number, settled):
    """One row: the start's elements for its best pairing, as bounds."""
    rows = any_start_map.draw("litmas", number)
    masses, places, speeds = kam_map.centred(rows)
    flat = lambda vs: [_pad([_Iv(x) for x in v]) for v in vs]  # noqa: E731
    pair, kind = _best_pairing(masses, places, speeds)
    got = elements(masses, flat(places), flat(speeds), *pair, -energy(rows))
    row = {"number": number, "settled": settled, "class": kind, "pair": f"{pair[0]}{pair[1]}"}
    row["masses"] = " ".join(str(m) for m in masses)
    row["plane"] = (
        "yes"
        if kam_map._rank([x + [Fraction(0)] * (3 - len(x)) for x in places + speeds]) <= 2
        else "no"
    )
    for key in KEYS:
        lo, hi = _lohi(got[key]) if key in got else ("", "")
        row[f"{key} least"], row[f"{key} most"] = lo, hi
    return row


def table():
    """Measure every start of the 195, and write `data/j_secular/table.csv`."""
    with (wl.HERE / "data" / "any_start_longer.csv").open(newline="") as file:
        longer = {r["number"]: r["answer"] for r in csv.DictReader(file)}
    rows = [table_row(int(n), s) for n, s in longer.items()]
    DATA.mkdir(parents=True, exist_ok=True)
    with (DATA / "table.csv").open("w", newline="") as file:
        out = csv.DictWriter(file, list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
    print(f"{len(rows)} starts")


# --- 2. A guess, in floats. Nothing below this line and above part 3 proves anything. ---

FLOAT_COLUMNS = ["turn", "time", "R", "r", *KEYS]


def _flat(y, masses, wide):
    n = 3 * wide
    places = [_pad([y[b * wide + a] for a in range(wide)]) for b in range(3)]
    speeds = [_pad([y[n + b * wide + a] for a in range(wide)]) for b in range(3)]
    return places, speeds


def float_run(number, until, seconds, turns_wanted):
    """Follow a start in floats, and give the elements at its turns, and how it ended."""
    rows = any_start_map.draw("litmas", number)
    masses_x, p0, s0 = kam_map.centred(rows)
    pair, _ = _best_pairing(masses_x, p0, s0)
    masses = [float(m) for m in masses_x]
    fm = [float(m) for m in masses_x]
    wide = len(rows[0][1])
    y = [float(x) for _, p, _ in rows for x in p] + [float(x) for _, _, v in rows for x in v]
    size = float(wl.SIZE) * 1.01
    loss = -float(energy(rows).lo + energy(rows).hi) / 2
    begin = time.time()
    now, step, steps, turns, last, ending = 0.0, 1e-4, 0, [], None, "time"
    first = wl._rate(y, masses, wide)
    while now < until and len(turns) < turns_wanted:
        if time.time() - begin > seconds:
            ending = "seconds"
            break
        stages = [first]
        for s in range(1, 7):
            point = [
                value + step * sum(a * k[m] for a, k in zip(wl._A[s], stages, strict=True))
                for m, value in enumerate(y)
            ]
            stages.append(wl._rate(point, masses, wide))
        error = max(
            abs(step * sum(e * k[m] for e, k in zip(wl._E, stages, strict=True)))
            for m in range(len(y))
        )
        if error <= wl.TOLERANCE:
            now, y, first, steps = now + step, point, stages[6], steps + 1
            places, speeds = _flat(y, masses, wide)
            least, _ = wl._seen(y, masses, wide)
            if least <= size:
                ending = "hit"
                break
            got = elements(fm, places, speeds, *pair, loss)
            if "E in" not in got:
                ending = "pair lost"
                break
            sign = got["R.V"]
            if last is not None and last > 0 >= sign:
                cell = {"turn": len(turns), "time": now, "R": 0.0, "r": 0.0}
                cell |= {key: got.get(key) for key in KEYS}
                turns.append(cell)
            last = sign
        step *= min(4.0, max(0.2, 0.9 * (wl.TOLERANCE / max(error, 1e-300)) ** 0.2))
        if step < 1e-13:
            ending = "hit"
            break
    return pair, turns, ending, now, steps


def _float_job(args):
    number, until, seconds, turns = args
    try:
        pair, found, ending, now, steps = float_run(number, until, seconds, turns)
    except Exception as err:  # a start that the run cannot take is written down, not hidden
        return number, "", [], f"error {type(err).__name__}", 0.0, 0
    return number, f"{pair[0]}{pair[1]}", found, ending, now, steps


def float_all(processes, until, seconds, turns, only):
    """Follow many starts in floats, and write one CSV of turns and one summary."""
    with (wl.HERE / "data" / "any_start_longer.csv").open(newline="") as file:
        longer = {int(r["number"]): r["answer"] for r in csv.DictReader(file)}
    numbers = only or list(longer)
    DATA.mkdir(parents=True, exist_ok=True)
    jobs = [(n, until, seconds, turns) for n in numbers]
    with Pool(processes) as pool, (DATA / "float_summary.csv").open("w", newline="") as file:
        out = csv.writer(file, lineterminator="\n")
        out.writerow(["number", "settled", "pair", "turns", "ending", "time", "steps"])
        for number, pair, found, ending, now, steps in pool.imap_unordered(_float_job, jobs):
            out.writerow([number, longer[number], pair, len(found), ending, f"{now:.6g}", steps])
            file.flush()
            with (DATA / f"float_{number}.csv").open("w", newline="") as one:
                w = csv.writer(one, lineterminator="\n")
                w.writerow(["turn", "time", *KEYS])
                for c in found:
                    w.writerow(
                        [c["turn"], f"{c['time']:.9g}"]
                        + ["" if c[k] is None else f"{c[k]:.12g}" for k in KEYS]
                    )


# --- 3. The exact steps. ---


def exact_run(number, until, seconds, near="1/1000", bits=160):
    """Bounds on the elements at the end of the first step after each turn."""
    any_start_map.load()
    loaded = any_start_map.LOADED["any"]
    settled, ell = loaded._settled, loaded._ell
    drawn = any_start_map.draw("litmas", number)
    masses, p0, s0 = kam_map.centred(drawn)
    pair, _ = _best_pairing(masses, p0, s0)
    start = loaded._tree.start(drawn)
    loss = -energy(drawn)
    small = kam_map.exact(near) * kam_map.quantity("1 m")
    stop = time.time() + seconds
    while True:
        try:
            return _exact_turns(settled, ell, start, masses, pair, loss, until, small, bits, stop)
        except ell._Lost:
            bits = bits * 3 // 2


def _exact_turns(settled, ell, start, masses, pair, loss, until, small, bits, stop):
    found, ending, last, steps = [], "time", None, 0
    with ell._keep(bits):
        run = settled._Watched(start.bodies, start.strength, bits)
        close = (small / run.length).value
        horizon = settled._horizon(run, until * kam_map.quantity("1 s"))
        unit_time = run.time.value
        while run.passed < horizon:
            if time.time() > stop:
                ending = f"seconds, at {float(run.passed * unit_time):.6g} s"
                break
            run, hit = settled._advance(run, horizon, close, small, lambda: None)
            steps += 1
            if hit is not None:
                ending = f"hit {hit[0]}"
                break
            bodies = run.now()
            places = [_pad([_Iv(x.least, x.most) for x in b.place]) for b in bodies]
            speeds = [_pad([_Iv(x.least, x.most) for x in b.velocity]) for b in bodies]
            got = elements(masses, places, speeds, *pair, loss)
            if "E in" not in got:
                ending = f"pair lost at {float(run.passed * unit_time):.6g} s"
                break
            sign = got["R.V"]
            if last is not None and last > 0 and sign.hi < 0:
                got["turn"], got["time"] = len(found), run.passed * unit_time
                found.append(got)
            last = 1 if sign.lo > 0 else (-1 if sign.hi < 0 else None) or last
    return pair, found, ending, bits, steps


def exact_save(number, found):
    """Write the bounds at the turns to `data/j_secular/exact_N.csv`."""
    DATA.mkdir(parents=True, exist_ok=True)
    with (DATA / f"exact_{number}.csv").open("w", newline="") as file:
        out = csv.writer(file, lineterminator="\n")
        out.writerow(["turn", "time"] + [f"{k} {w}" for k in KEYS for w in ("least", "most")])
        for row in found:
            cells = [row["turn"], str(row["time"])]
            for key in KEYS:
                cells += _lohi(row[key]) if key in row else ["", ""]
            out.writerow(cells)


def main():
    """Write the table, follow one start exactly, or follow many in floats."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--exact", type=int)
    parser.add_argument("--float", type=int, dest="one", help="follow one start in floats")
    parser.add_argument("--float-all", action="store_true")
    parser.add_argument("--only", type=int, nargs="*")
    parser.add_argument("--time", type=Fraction, default=Fraction(300))
    parser.add_argument("--seconds", type=int, default=1500)
    parser.add_argument("--turns", type=int, default=2000)
    parser.add_argument("--processes", type=int, default=20)
    given = parser.parse_args()
    if given.exact is not None:
        _pair, found, ending, bits, steps = exact_run(given.exact, given.time, given.seconds)
        exact_save(given.exact, found)
        print(f"start {given.exact}: {len(found)} turns, {steps} steps, {ending}, {bits} bits")
    elif given.float_all or given.one is not None:
        only = [given.one] if given.one is not None else given.only
        float_all(given.processes, float(given.time), given.seconds, given.turns, only)
    else:
        table()


if __name__ == "__main__":
    main()
