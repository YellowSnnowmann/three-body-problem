"""Run the starts that are not two nested ellipses, and write down how they move.

`b_comparable.totum.py` builds the tree of leaf B for the 130 of the 195 starts that are not two
nested Kepler ellipses (`data/kam_for_the_195.csv`, class other than `nested`). This script gives it
the numbers, in two parts.

**Part 1, exact.** For each start it finds the size S1 beyond which the far body is far
(`fact_what_is_left`: S1 = max(8 rho, 2 C / K), with rho = 2 rho0, rho0 = G P / W, C = 6 K rho +
jm2,
jm2 = (2 L^2 + 4 mu12 rho^2 Tbar) / mu_f^2, Tbar = G P / d, d = 1/1000 m), as a fraction. The
energy has square roots in it, so W is taken from below and S1 comes out as an upper bound: the true
S1 is at most the number written. The worst of the three choices of the far body is kept. Nothing
here is a float.

**Part 2, floats, to guess.** Each start is followed by a Dormand-Prince 5(4) integrator with
step control, with the nearby start (a copy moved by 1e-8 of the scale) followed in step with it,
and the two are brought back to a distance of 1e-8 after every step (Benettin). The mean of the log
of the stretching is a finite-time Lyapunov exponent, by time and by swing. A swing is a local
maximum of the largest distance. These are **floats and prove nothing**. A run stops when two
bodies come within d (a hit), when the far body leaves (guessed, see `_leaves`), at the horizon,
or when its seconds of processor time are over.

Run it from the root of the repository, each part for all 130 starts:

    uv run python examples/three_bodies/b_comparable_map.py --exact
    nice -n 10 uv run python examples/three_bodies/b_comparable_map.py --runs --processes 8

`--exact` writes `data/b_comparable_s1.csv`, `--runs` writes `data/b_comparable_runs.csv`.
"""

import argparse
import csv
import math
import time
from fractions import Fraction
from math import isqrt
from multiprocessing import Pool
from pathlib import Path

import any_start_map

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
PAIRS = ((0, 1), (0, 2), (1, 2))
SEED = "litmas"
SIZE = Fraction(1, 1000)  # d: the nearest that two bodies may come.
FINE = 64  # Bounds on roots are rounded outward to whole numbers of 2^-FINE.


def starts():
    """The numbers of the starts that are not nested, and their answer after two hours."""
    kam = {r["number"]: r for r in csv.DictReader((DATA / "kam_for_the_195.csv").open())}
    longer = {
        r["number"]: r["answer"] for r in csv.DictReader((DATA / "any_start_longer.csv").open())
    }
    need = {r["number"]: r for r in csv.DictReader((DATA / "what_staying_needs.csv").open())}
    return [
        (int(n), r["class"], longer[n], need[n]["leaf"])
        for n, r in kam.items()
        if r["class"] != "nested"
    ]


# --- 1. Exact: S1 as a fraction. ---


def _sqrt_up(x):
    """A fraction at least sqrt(x), for x >= 0."""
    x = Fraction(x)
    root = isqrt((x.numerator << (2 * FINE)) // x.denominator) + 1
    return Fraction(root, 1 << FINE)


def _sqrt_down(x):
    x = Fraction(x)
    return Fraction(isqrt((x.numerator << (2 * FINE)) // x.denominator), 1 << FINE)


def centred(rows):
    """The start seen from its centre of mass, padded to three directions, as exact fractions."""
    masses = [Fraction(m) for m, _, _ in rows]
    total = sum(masses)
    places = [list(map(Fraction, p)) + [Fraction(0)] * (3 - len(p)) for _, p, _ in rows]
    speeds = [list(map(Fraction, v)) + [Fraction(0)] * (3 - len(v)) for _, _, v in rows]
    for group in (places, speeds):
        mid = [sum(m * x[k] for m, x in zip(masses, group, strict=True)) / total for k in range(3)]
        for x in group:
            for k in range(3):
                x[k] -= mid[k]
    return masses, places, speeds


def _cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def exact_size(rows):
    """Bounds on what `fact_what_is_left` needs, with G = 1: a dict of fractions.

    `W_least` is a lower bound on -E, `rho0` and `S1` are upper bounds, and `S1_of` has one for each
    choice of the far body. `L2` is the square of the total spin about the centre, exact. `reach`
    is the largest of the three distances at the start, from above.
    """
    masses, places, speeds = centred(rows)
    total = sum(masses)
    spin = [Fraction(0)] * 3
    kinetic = Fraction(0)
    for m, x, v in zip(masses, places, speeds, strict=True):
        c = _cross(x, v)
        spin = [s + m * k for s, k in zip(spin, c, strict=True)]
        kinetic += m * sum(a * a for a in v) / 2
    pull_most = Fraction(0)
    pull_least = Fraction(0)
    products = Fraction(0)
    reach = Fraction(0)
    for i, j in PAIRS:
        both = masses[i] * masses[j]
        sq = sum((a - b) ** 2 for a, b in zip(places[i], places[j], strict=True))
        pull_least += both / _sqrt_up(sq)
        pull_most += both / _sqrt_down(sq)
        products += both
        reach = max(reach, _sqrt_up(sq))
    w_least = pull_least - kinetic
    if w_least <= 0:
        raise ValueError("this start does not have a negative energy that the bounds show")
    rho0 = products / w_least
    rho = 2 * rho0
    tbar = products / SIZE
    l2 = sum(s * s for s in spin)
    s1_of = []
    sharp_of = []
    for far in range(3):
        a, b = (k for k in range(3) if k != far)
        mu12 = masses[a] * masses[b] / (masses[a] + masses[b])
        mu_f = masses[far] * (masses[a] + masses[b]) / total
        jm2 = (2 * l2 + 4 * mu12 * rho**2 * tbar) / mu_f**2
        c = 6 * total * rho + jm2
        s1_of.append(max(8 * rho, 2 * c / total))
        # The sharper size, with no d: while the far body is beyond rho + G m_f (m_a + m_b) / W, the
        # pair has E_pair <= 0, so its spin Lp^2 <= 2 mu12 G m_a m_b rho. See `b_comparable`.
        jm2_sharp = (2 * l2 + 4 * mu12 * masses[a] * masses[b] * rho) / mu_f**2
        c_sharp = 6 * total * rho + jm2_sharp
        sharp_of.append(
            max(
                8 * rho,
                2 * c_sharp / total,
                rho + masses[far] * (masses[a] + masses[b]) / w_least,
                24 * rho0,
            )
        )
    return {
        "W_least": w_least,
        "rho0": rho0,
        "L2": l2,
        "S1_of": s1_of,
        "S1": max(s1_of),
        "sharp_of": sharp_of,
        "S1_sharp": max(sharp_of),
        "reach": reach,
        "pull_most": pull_most,
    }


def exact_table():
    """Write `data/b_comparable_s1.csv`."""
    out = DATA / "b_comparable_s1.csv"
    with out.open("w", newline="") as handle:
        table = csv.writer(handle)
        table.writerow(
            [
                "number",
                "settled",
                "rho0 at most",
                "S1 at most",
                "reach at start",
                "S1 / reach (floats)",
                "sharp S1 at most",
                "sharp S1 / rho0",
            ]
        )
        for n, _, answer, _ in starts():
            size = exact_size(any_start_map.draw(SEED, n))
            table.writerow(
                [n, answer]
                + [f"{float(size[k]):.4g}" for k in ("rho0", "S1", "reach")]
                + [f"{float(size['S1'] / size['reach']):.4g}"]
                + [
                    f"{float(size['S1_sharp']):.4g}",
                    f"{float(size['S1_sharp'] / size['rho0']):.4g}",
                ]
            )
    print("wrote", out)


# --- 2. Floats: follow the start and a neighbour. ---


def _pull(masses, q, out):
    """The accelerations of three bodies in three directions, G = 1, written into `out`."""
    for i in range(3):
        out[i][0] = out[i][1] = out[i][2] = 0.0
    for i, j in PAIRS:
        dx = q[j][0] - q[i][0]
        dy = q[j][1] - q[i][1]
        dz = q[j][2] - q[i][2]
        r2 = dx * dx + dy * dy + dz * dz
        f = 1.0 / (r2 * math.sqrt(r2))
        a, b = masses[j] * f, masses[i] * f
        out[i][0] += a * dx
        out[i][1] += a * dy
        out[i][2] += a * dz
        out[j][0] -= b * dx
        out[j][1] -= b * dy
        out[j][2] -= b * dz


class _Flow:
    """The motion of a start and of a neighbour, as one list of 36 numbers, with its masses."""

    def __init__(self, masses):
        self.masses = masses
        self.scratch = [[0.0] * 3 for _ in range(3)]

    def __call__(self, y):
        out = [0.0] * 36
        for copy in (0, 18):
            q = [y[copy + 3 * i : copy + 3 * i + 3] for i in range(3)]
            _pull(self.masses, q, self.scratch)
            for i in range(3):
                for k in range(3):
                    out[copy + 3 * i + k] = y[copy + 9 + 3 * i + k]
                    out[copy + 9 + 3 * i + k] = self.scratch[i][k]
        return out


_C = (0.0, 1 / 5, 3 / 10, 4 / 5, 8 / 9, 1.0, 1.0)
_A = (
    (),
    (1 / 5,),
    (3 / 40, 9 / 40),
    (44 / 45, -56 / 15, 32 / 9),
    (19372 / 6561, -25360 / 2187, 64448 / 6561, -212 / 729),
    (9017 / 3168, -355 / 33, 46732 / 5247, 49 / 176, -5103 / 18656),
    (35 / 384, 0.0, 500 / 1113, 125 / 192, -2187 / 6784, 11 / 84),
)
_B5 = (*_A[6], 0.0)
_B4 = (5179 / 57600, 0.0, 7571 / 16695, 393 / 640, -92097 / 339200, 187 / 2100, 1 / 40)


def _step(flow, y, k1, h):
    """One step of Dormand-Prince: the new state, its slope, and the size of the error."""
    ks = [k1]
    for s in range(1, 7):
        arg = [y[m] + h * sum(_A[s][t] * ks[t][m] for t in range(s) if _A[s][t]) for m in range(36)]
        ks.append(flow(arg))
    new = [y[m] + h * sum(_B5[t] * ks[t][m] for t in range(6) if _B5[t]) for m in range(36)]
    err = [h * sum((_B5[t] - _B4[t]) * ks[t][m] for t in range(7)) for m in range(36)]
    return new, ks[6], err


def _unit(masses, rows):
    """Float start in the centre frame, and the scales rho0 (length) and sqrt(rho0^3 / M) (time)."""
    m, x, v = centred(rows)
    flat = [float(a) for body in x for a in body] + [float(a) for body in v for a in body]
    size = exact_size(rows)
    return [float(a) for a in m], flat, float(size["rho0"]), float(size["S1"]), size


def follow(args):
    """Follow start `number` for `seconds` on the clock, and write down what it did.

    Returns a dict of floats and counts. The run is of the true equations, with a step control, and
    it is a guess: a different tolerance changes the details of a chaotic motion.
    """
    number, seconds, horizon, tol = args
    rows = any_start_map.draw(SEED, number)
    masses, y0, rho0, s1, _ = _unit(None, rows)
    total = sum(masses)
    time_unit = math.sqrt(rho0**3 / total)
    flow = _Flow(masses)
    d = 1e-3
    gap = 1e-8
    # The neighbour: the start moved by `gap` of the scale in one direction of the 18 numbers.
    y = list(y0) + list(y0)
    for k in range(18):
        w = (k * 0.6180339887) % 1.0 - 0.5
        scale = rho0 if k < 9 else rho0 / time_unit
        y[18 + k] += w * 2 * gap * scale
    shift = [y[18 + k] - y[k] for k in range(18)]
    norm = _norm(shift, rho0, time_unit)
    for k in range(18):
        y[18 + k] = y[k] + shift[k] * gap / norm
    t, h = 0.0, 1e-3 * time_unit
    k1 = flow(y)
    start = time.process_time()
    state = {
        "t": 0.0,
        "log": 0.0,
        "least": math.inf,
        "most": 0.0,
        "swings": 0,
        "close1": 0,
        "close2": 0,
        "farthest_R": 0.0,
        "steps": 0,
        "how": "horizon",
    }
    marks = []
    last_big = None
    rising = False
    last_near = {p: None for p in PAIRS}
    falling = {p: False for p in PAIRS}
    while t < horizon * time_unit:
        if time.process_time() - start > seconds:
            state["how"] = "seconds"
            break
        new, k7, err = _step(flow, y, k1, h)
        ratio = max(
            abs(err[m])
            / (tol * (1.0 + abs(y[m]) / 1.0) * (rho0 if m % 18 < 9 else rho0 / time_unit))
            for m in range(36)
        )
        if ratio > 1.0:
            h *= max(0.2, 0.9 * ratio**-0.2)
            continue
        y, k1, t = new, k7, t + h
        state["steps"] += 1
        h *= min(5.0, 0.9 * (ratio**-0.2 if ratio > 0 else 5.0))
        # Bring the neighbour back to `gap` and add the log of the stretch.
        shift = [y[18 + k] - y[k] for k in range(18)]
        norm = _norm(shift, rho0, time_unit)
        state["log"] += math.log(norm / gap)
        for k in range(18):
            y[18 + k] = y[k] + shift[k] * gap / norm
        k1 = flow(y)
        # What the start itself does.
        q = [y[3 * i : 3 * i + 3] for i in range(3)]
        dist = {p: math.dist(q[p[0]], q[p[1]]) for p in PAIRS}
        near = min(dist.values())
        big = max(dist.values())
        state["least"] = min(state["least"], near)
        state["most"] = max(state["most"], big)
        for p in PAIRS:
            if dist[p] < falling_value(last_near[p]) and last_near[p] is not None:
                falling[p] = True
            elif last_near[p] is not None and dist[p] > last_near[p] and falling[p]:
                if last_near[p] < rho0 / 10:
                    state["close1"] += 1
                if last_near[p] < rho0 / 100:
                    state["close2"] += 1
                falling[p] = False
            last_near[p] = dist[p]
        if last_big is not None:
            if big > last_big:
                rising = True
            elif big < last_big and rising:
                state["swings"] += 1
                rising = False
                marks.append((t / time_unit, state["log"], state["swings"]))
        last_big = big
        far_r = _far(masses, q)
        state["farthest_R"] = max(state["farthest_R"], far_r)
        if near < d:
            state["how"] = "hit"
            break
        if _leaves(masses, y, q, rho0):
            state["how"] = "leaves"
            break
    state["t"] = t / time_unit
    state["rho0"] = rho0
    state["S1"] = s1
    state["marks"] = marks
    state["number"] = number
    state["seconds"] = time.process_time() - start
    return state


def falling_value(x):
    """Infinity if there is no value yet, else the value."""
    return math.inf if x is None else x


def _norm(shift, rho0, time_unit):
    """Size of a difference in dimensionless units: places by rho0, velocities by rho0 / time."""
    total = 0.0
    for k, a in enumerate(shift):
        total += (a / (rho0 if k < 9 else rho0 / time_unit)) ** 2
    return math.sqrt(total)


def _far(masses, q):
    """The largest distance of one body from the middle of the other two."""
    best = 0.0
    for far in range(3):
        a, b = (k for k in range(3) if k != far)
        mid = [
            (masses[a] * q[a][k] + masses[b] * q[b][k]) / (masses[a] + masses[b]) for k in range(3)
        ]
        best = max(best, math.dist(q[far], mid))
    return best


def _leaves(masses, y, q, rho0):
    """A guess that one body goes out for good: far, going out, with energy to spare.

    Hill: with R above 20 rho0, the far body feels the pair as one mass M_pair, and its energy about
    the middle of the pair, mu_f R'^2 / 2 - G mu_f M / R, is nearly kept. If that is above 0 and R
    rises, it never returns, unless the two others hit. A float test: it proves nothing.
    """
    total = sum(masses)
    for far in range(3):
        a, b = (k for k in range(3) if k != far)
        pair = masses[a] + masses[b]
        mid = [(masses[a] * q[a][k] + masses[b] * q[b][k]) / pair for k in range(3)]
        vel = [
            (masses[a] * y[9 + 3 * a + k] + masses[b] * y[9 + 3 * b + k]) / pair for k in range(3)
        ]
        rel = [q[far][k] - mid[k] for k in range(3)]
        rv = [y[9 + 3 * far + k] - vel[k] for k in range(3)]
        big = math.sqrt(sum(x * x for x in rel))
        if big < 20 * rho0:
            continue
        out = sum(r * v for r, v in zip(rel, rv, strict=True)) / big
        energy = sum(v * v for v in rv) / 2 - total / big
        if out > 0 and energy > 0:
            return True
    return False


# --- 3. The table. ---


def _exponent(marks, upto):
    """The mean log stretch per unit of time up to the mark nearest `upto` of the whole run."""
    pick = [m for m in marks if m[0] <= upto]
    if not pick:
        return math.nan
    return pick[-1][1] / pick[-1][0] if pick[-1][0] > 0 else math.nan


def run_table(processes, seconds, horizon, tol):
    """Write `data/b_comparable_runs.csv`, one row for each of the 130 starts."""
    todo = [(n, seconds, horizon, tol) for n, _, _, _ in starts()]
    with Pool(processes) as pool:
        got = pool.map(follow, todo, chunksize=1)
    out = DATA / "b_comparable_runs.csv"
    head = [
        "number",
        "how",
        "t (units)",
        "swings",
        "R most / S1",
        "R most / rho0",
        "least / d",
        "close 1/10",
        "close 1/100",
        "lyap",
        "lyap first half",
        "lyap last half",
        "log stretch",
        "seconds",
    ]
    with out.open("w", newline="") as handle:
        table = csv.writer(handle)
        table.writerow(head)
        for g in got:
            marks, t = g["marks"], g["t"]
            lyap = g["log"] / t if t > 0 else math.nan
            half = _exponent(marks, t / 2)
            tail = (
                (g["log"] - _at(marks, t / 2)) / (t / 2)
                if t > 0 and _at(marks, t / 2) is not None
                else math.nan
            )
            table.writerow(
                [
                    g["number"],
                    g["how"],
                    f"{t:.4g}",
                    g["swings"],
                    f"{g['farthest_R'] / g['S1']:.3g}",
                    f"{g['farthest_R'] / g['rho0']:.4g}",
                    f"{g['least'] / 1e-3:.4g}",
                    g["close1"],
                    g["close2"],
                    f"{lyap:.4g}",
                    f"{half:.4g}",
                    f"{tail:.4g}",
                    f"{g['log']:.4g}",
                    f"{g['seconds']:.0f}",
                ]
            )
    print("wrote", out)


def _at(marks, t):
    pick = [m for m in marks if m[0] <= t]
    return pick[-1][1] if pick else None


def main():
    """Read the options and run the part that was asked for."""
    ask = argparse.ArgumentParser()
    ask.add_argument("--exact", action="store_true")
    ask.add_argument("--runs", action="store_true")
    ask.add_argument("--processes", type=int, default=4)
    ask.add_argument("--seconds", type=float, default=300)
    ask.add_argument("--horizon", type=float, default=1e5)
    ask.add_argument("--tol", type=float, default=1e-10)
    ask.add_argument("--one", type=int)
    got = ask.parse_args()
    if got.one is not None:
        r = follow((got.one, got.seconds, got.horizon, got.tol))
        r.pop("marks")
        print(r)
    if got.exact:
        exact_table()
    if got.runs:
        run_table(got.processes, got.seconds, got.horizon, got.tol)


if __name__ == "__main__":
    main()
