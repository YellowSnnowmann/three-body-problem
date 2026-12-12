"""Follow a planar start, and write down the reduced state at each turn of the far body.

`b_planar.chem.py` says what the problem is on the reduced section of the planar case. This script
gives it numbers. It is `what_could_be_kept_map.py` with more columns. For each turn that it places
(the same way: see that file) a row has

- exact bounds, as fractions, on `u` = (E of the pair - E) / W, on `v` = s^2 / s*^2 - 1, on `R`, and
  on `r`. They hold as `what_could_be_kept_map.py` says, and are not repeated here;
- **floats, a guess and no proof**, of the other numbers of the reduced section at the turn, found
  by interpolating the float centres of the bounds between the two ends of the window, where
  R R' changes sign:
  `theta`, the angle in degrees from the pair's axis (body i to body j, i < j) to the far body as
  seen from the pair's middle; `psi`, the eccentric anomaly of the pair in degrees, from
  r = a (1 - e cos psi); `e_in`, the eccentricity of the pair; `s_over_L`, the spin of the pair
  over the total spin (signed: below 0 is a pair that turns against the whole); `R_f`, `r_f`.

Run it from the root of the repository, one start at a time:

    nice uv run python examples/three_bodies/b_planar_map.py --start 376 --seconds 3000

Rows go to `data/b_planar/<start>.csv`, and one line about the run to `data/b_planar/runs.csv`.
"""

import argparse
import csv
import time
from fractions import Fraction
from math import atan2, degrees, hypot, sqrt
from pathlib import Path

import any_start_map
from chemlean import exact, quantity
from what_could_be_kept_map import (
    _bounds,
    _rates,
    _row,
    _rows,
    _state,
    energy,
)

HERE = Path(__file__).resolve().parent
DATA = HERE / "data" / "b_planar"
FLOAT_COLUMNS = ["theta", "psi", "e_in", "s_over_L", "R_f", "r_f"]


def _mid(x):
    return float((Fraction(x.least) + Fraction(x.most)) / 2)


def _cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def _planar_floats(bodies, masses, pair, far):
    """The float centres of the reduced numbers now. It is a guess: no bound is kept."""
    i, j = pair
    k = far
    place = [[_mid(x) for x in b.place] for b in bodies]
    speed = [[_mid(x) for x in b.velocity] for b in bodies]
    mi, mj, mk = (float(masses[a]) for a in (i, j, k))
    n = mi * mj / (mi + mj)
    r = [place[j][d] - place[i][d] for d in range(2)]
    p = [speed[j][d] - speed[i][d] for d in range(2)]
    mid = [(mi * place[i][d] + mj * place[j][d]) / (mi + mj) for d in range(2)]
    drift = [(mi * speed[i][d] + mj * speed[j][d]) / (mi + mj) for d in range(2)]
    big = [place[k][d] - mid[d] for d in range(2)]
    bigp = [speed[k][d] - drift[d] for d in range(2)]
    rr, rb = hypot(*r), hypot(*big)
    pair_energy = n * (p[0] ** 2 + p[1] ** 2) / 2 - mi * mj / rr
    spin = n * _cross(r, p)
    outer = mk * (mi + mj) / (mi + mj + mk) * _cross(big, bigp)
    total = spin + outer
    theta = degrees(atan2(_cross(r, big), r[0] * big[0] + r[1] * big[1])) % 360
    e_in = psi = float("nan")
    if pair_energy < 0:
        k_in = mi * mj
        a_in = k_in / (2 * -pair_energy)
        e2 = 1 + 2 * pair_energy * spin**2 / (n * k_in**2)
        e_in = sqrt(max(e2, 0.0))
        if e_in > 1e-9:
            along = (r[0] * p[0] + r[1] * p[1]) / (e_in * sqrt(k_in * a_in / n))
            psi = degrees(atan2(along, (1 - rr / a_in) / e_in)) % 360
    return {
        "lean": (big[0] * bigp[0] + big[1] * bigp[1]),
        "theta": theta,
        "psi": psi,
        "e_in": e_in,
        "s_over_L": spin / total if total else float("nan"),
        "R_f": rb,
        "r_f": rr,
    }


def _blend(first, last):
    """The float numbers where `lean` crosses 0, between the end of a step and a later one."""
    if first is None or last is None or first["lean"] == last["lean"]:
        return {name: float("nan") for name in FLOAT_COLUMNS}
    f = first["lean"] / (first["lean"] - last["lean"])
    out = {}
    for name in FLOAT_COLUMNS:
        a, b = first[name], last[name]
        if name in ("theta", "psi"):  # angles: go the short way round
            d = (b - a + 180) % 360 - 180
            out[name] = (a + f * d) % 360
        else:
            out[name] = a + f * (b - a)
    return out


def follow(rows, until, near="1/1000", bits=160, seconds=None):
    """The turns of the far body up to `until`, with floats, and how the run ended."""
    any_start_map.load()
    loaded = any_start_map.LOADED["any"]
    settled, ell = loaded._settled, loaded._ell
    start = loaded._tree.start(rows)
    masses = [Fraction(m) for m, _, _ in rows]
    total = energy(rows)
    small = exact(near) * quantity("1 m")
    stop = None if seconds is None else time.time() + seconds
    while True:
        try:
            return _turns(settled, ell, start, masses, total, until, small, bits, stop)
        except ell._Lost:
            bits = bits * 3 // 2


def _turns(settled, ell, start, masses, total, until, small, bits, stop):
    found, window, ending, reached = [], None, "time", Fraction(0)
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
            least = [x * unit_length for x in settled._no_nearer_than(run)]
            bodies = run.now()
            state = _state(bodies, masses, total)
            now = run.passed * unit_time
            reached = now
            if state is None:
                window = None
                continue
            move = _rates(state, least, span, total, masses)
            if window is not None and window["pair"] != state["pair"]:
                window = None
            flo = _planar_floats(bodies, masses, state["pair"], state["far"])
            if state["lean"].lo > 0:
                window = {"pair": state["pair"], "from": state, "at": now, "energy": 0, "spin": 0}
                window["r"], window["R"] = state["r"].hi, state["R"].hi
                window["r least"] = state["r"].lo
                window["float first"] = flo
            elif window is not None:
                window["energy"] += move["energy"]
                window["spin"] += move["spin"]
                window["r"] = max(window["r"], move["r"])
                window["r least"] = min(window["r least"], move["r least"])
                window["R"] = max(window["R"], move["R"])
                if state["lean"].hi < 0:
                    row = _row(window, state, now, total)
                    row["float"] = _blend(window["float first"], flo)
                    found.append(row)
                    window = None
    return found, ending, bits, reached


def main():
    """Follow one planar start and save its turns."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--start", required=True)
    parser.add_argument("--time", type=Fraction, default=Fraction(100000))
    parser.add_argument("--seconds", type=int, help="the longest the run may take, on the clock")
    given = parser.parse_args()
    rows = _rows(given.start)
    if len(rows[0][1]) != 2:
        raise SystemExit(f"start {given.start} is not planar: it has {len(rows[0][1])} directions")
    began = time.time()
    turns, ending, bits, reached = follow(rows, given.time, seconds=given.seconds)
    DATA.mkdir(parents=True, exist_ok=True)
    columns = ["after", "before", "pair", "far"]
    for name in ("R", "r", "u", "v"):
        columns += [f"{name} least", f"{name} most"]
    columns += FLOAT_COLUMNS
    with (DATA / f"{given.start}.csv").open("w", newline="") as file:
        table = csv.writer(file, lineterminator="\n")
        table.writerow(columns)
        for t in turns:
            cells = [str(t["after"]), str(t["before"]), t["pair"], t["far"]]
            for name in ("R", "r", "u", "v"):
                cells += _bounds(t[name])
            cells += [f"{t['float'][name]:.6g}" for name in FLOAT_COLUMNS]
            table.writerow(cells)
    with (DATA / "runs.csv").open("a", newline="") as file:
        csv.writer(file, lineterminator="\n").writerow(
            [
                given.start,
                len(turns),
                ending,
                bits,
                f"{float(reached):.6g}",
                f"{time.time() - began:.0f}",
            ]
        )
    print(
        f"start {given.start}: {len(turns)} turns to {float(reached):.6g} s, ended by {ending},"
        f" {bits} bits, {time.time() - began:.0f} s"
    )


if __name__ == "__main__":
    main()
