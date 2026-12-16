"""What one trip of the far body does to the energy of the pair: measured with floats, to guess.

`j_trip.totum.py` proves what is exact about the change of the pair's energy from one turn of the
far body to the next, and states what would close leaf B. This script measures it. **Floats are
used here, and only here, to guess: nothing printed by this file is a bound.** What is exact about
real starts comes from the tables of `what_could_be_kept_map.py`, which `--open` reads.

Three commands, run from the root of the repository:

    uv run python examples/three_bodies/j_trip_map.py --hierarchical
    uv run python examples/three_bodies/j_trip_map.py --real 192 460 646
    uv run python examples/three_bodies/j_trip_map.py --open

- `--hierarchical` follows hierarchical triples of the family `CASES` below, each with a close pair
  and a far third in a bound orbit, for many trips (the regime beyond S1 that the exact runs of note
  8 almost never reach), and writes one row per turn to `data/j_trip/hierarchical_<name>.csv`.
- `--real` does the same for the starts of `any_start_map.draw("litmas", n)` named, with floats.
- `--open` reads the exact bounds of `data/what_could_be_kept/<start>.csv` and writes what they say
  of the change of u from turn to turn to `data/j_trip/open_starts.csv`. Its judgements are exact.

**The integrator.** The symplectic composition of Yoshida (1990), order 8, of the leapfrog, with a
fixed step, `h = period of the pair / STEPS`. The energy of the whole is checked at the end of each
run and written down (`drift`). A run whose `drift` is above `1e-9` of |E| is not used. The order
is checked by `test_j_trip_map.py`.

**What a turn is.** As in `what_could_be_kept_map.py`: the far body is the one that is not in the
pair (fixed for `--hierarchical`, the nearest two for `--real`), and a turn is where
R R' goes from above 0 to below 0, with R the distance of the far body from the middle of the pair.
Its place in time is found by bisection with the same integrator.
"""

import argparse
import csv
import itertools
import math
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data" / "j_trip"
KEPT = HERE / "data" / "what_could_be_kept"

_W = [
    0.102799849391985,
    -1.96061023297549,
    1.93813913762276,
    -0.158240635368243,
    -1.44485223686048,
    0.253693336566229,
    0.914844246229740,
]
_W = [1 - 2 * sum(_W), *_W]  # w0 in the middle, then w1 ... w7 on both sides
_ORDER = [*reversed(_W[1:]), _W[0], *_W[1:]]


def _accel(m, x):
    a = [[0.0, 0.0, 0.0] for _ in m]
    for i in range(3):
        for j in range(i + 1, 3):
            d = [x[j][c] - x[i][c] for c in range(3)]
            r2 = d[0] * d[0] + d[1] * d[1] + d[2] * d[2]
            f = 1.0 / (r2 * math.sqrt(r2))
            for c in range(3):
                a[i][c] += m[j] * f * d[c]
                a[j][c] -= m[i] * f * d[c]
    return a


def _leap(m, x, v, h):
    a = _accel(m, x)
    for i in range(3):
        for c in range(3):
            v[i][c] += 0.5 * h * a[i][c]
    for i in range(3):
        for c in range(3):
            x[i][c] += h * v[i][c]
    a = _accel(m, x)
    for i in range(3):
        for c in range(3):
            v[i][c] += 0.5 * h * a[i][c]


def step(m, x, v, h):
    """One step of order 8, in place."""
    for w in _ORDER:
        _leap(m, x, v, w * h)


def energy(m, x, v):
    """The energy of the three, with G = 1."""
    t = sum(0.5 * m[i] * sum(c * c for c in v[i]) for i in range(3))
    u = 0.0
    for i in range(3):
        for j in range(i + 1, 3):
            u -= m[i] * m[j] / math.dist(x[i], x[j])
    return t + u


def split(m, x, v, pair):
    """X, X', Y, Y' for the pair (i, j) and the far body k, and the reduced masses."""
    i, j = pair
    k = 3 - i - j
    mi, mj, mk = m[i], m[j], m[k]
    big = mi + mj
    cx = [(mi * x[i][c] + mj * x[j][c]) / big for c in range(3)]
    cv = [(mi * v[i][c] + mj * v[j][c]) / big for c in range(3)]
    return {
        "X": [x[j][c] - x[i][c] for c in range(3)],
        "Xd": [v[j][c] - v[i][c] for c in range(3)],
        "Y": [x[k][c] - cx[c] for c in range(3)],
        "Yd": [v[k][c] - cv[c] for c in range(3)],
        "mu": mi * mj / big,
        "mu3": mk * big / (big + mk),
        "Mpair": big,
        "mk": mk,
        "gm": mi * mj,
    }


def _segment_distance(p, a, b):
    """How far the point p is from the segment between a and b."""
    ab = [b[c] - a[c] for c in range(3)]
    t = _dot([p[c] - a[c] for c in range(3)], ab) / _dot(ab, ab)
    t = min(1.0, max(0.0, t))
    return math.dist(p, [a[c] + t * ab[c] for c in range(3)])


def _norm(a):
    return math.sqrt(sum(c * c for c in a))


def _dot(a, b):
    return sum(p * q for p, q in zip(a, b, strict=True))


def parts(m, x, v, pair):
    """E of the pair, E of the far body about the pair, and what is left of E: the tide Phi."""
    s = split(m, x, v, pair)
    e = energy(m, x, v)
    e_pair = 0.5 * s["mu"] * _dot(s["Xd"], s["Xd"]) - s["gm"] / _norm(s["X"])
    e_far = 0.5 * s["mu3"] * _dot(s["Yd"], s["Yd"]) - s["mk"] * s["Mpair"] / _norm(s["Y"])
    return s, e, e_pair, e_far, e - e_pair - e_far


def _lean(m, x, v, pair):
    s = split(m, x, v, pair)
    return _dot(s["Y"], s["Yd"])


def _nearest(x):
    best = min(((0, 1), (0, 2), (1, 2)), key=lambda p: math.dist(x[p[0]], x[p[1]]))
    return best


def follow(m, x, v, h, pair=None, trips=100, tmax=1e9):
    """Rows for the turns of the far body, up to `trips` of them. `pair` None: the nearest two."""
    x = [list(p) for p in x]
    v = [list(q) for q in v]
    e0 = energy(m, x, v)
    rows, t = [], 0.0
    prev = _lean(m, x, v, pair or _nearest(x))
    last_pair = pair or _nearest(x)
    steps = 0
    wander = 0.0  # how much E_pair has moved, up and down, since the last turn
    last_ep = parts(m, x, v, pair or _nearest(x))[2]
    while len(rows) < trips and t < tmax:
        x0 = [list(p) for p in x]
        v0 = [list(q) for q in v]
        step(m, x, v, h)
        steps += 1
        t += h
        now_pair = pair or _nearest(x)
        now = _lean(m, x, v, now_pair)
        ep_now = parts(m, x, v, now_pair)[2]
        if now_pair == last_pair:
            wander += abs(ep_now - last_ep)
        last_ep = ep_now
        if now_pair == last_pair and prev > 0 >= now:
            lo, hi = 0.0, h
            for _ in range(60):
                mid = (lo + hi) / 2
                xm = [list(p) for p in x0]
                vm = [list(q) for q in v0]
                step(m, xm, vm, mid)
                if _lean(m, xm, vm, now_pair) > 0:
                    lo = mid
                else:
                    hi = mid
            xm = [list(p) for p in x0]
            vm = [list(q) for q in v0]
            step(m, xm, vm, lo)
            s, _, ep, ef, phi = parts(m, xm, vm, now_pair)
            w = -e0
            wander_now, wander = wander, 0.0
            rows.append(
                {
                    "time": t - h + lo,
                    "pair": f"{now_pair[0]}{now_pair[1]}",
                    "R": _norm(s["Y"]),
                    "r": _norm(s["X"]),
                    "E_pair": ep,
                    "E_far": ef,
                    "phi": phi,
                    "u": (ep - e0) / w,
                    "L_far": s["mu3"] * _norm(_cross(s["Y"], s["Yd"])),
                    "spin": s["mu"] * _norm(_cross(s["X"], s["Xd"])),
                    "wander": wander_now,
                    "tide_bound": s["mk"]
                    * s["mu"]
                    * _dot(s["X"], s["X"])
                    / _segment_distance(xm[3 - sum(now_pair)], xm[now_pair[0]], xm[now_pair[1]])
                    ** 3,
                }
            )
        prev, last_pair = now, now_pair
    drift = abs(energy(m, x, v) - e0) / abs(e0)
    return rows, drift, e0, steps


def _cross(a, b):
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


def hierarchical(masses, a_in, e_in, a_out, e_out, tilt, nodes=(0.0, 0.0), phases=(0.0, 0.0)):
    """A start with the pair on an ellipse and the far body on one about the pair's middle.

    Bodies 0 and 1 are the pair, 2 is the far body. The far body starts at its far point. Angles in
    radians. G = 1. Returns masses, places, speeds, with the middle of all at rest.
    """
    m1, m2, m3 = masses
    big = m1 + m2

    # inner ellipse in the xy plane, started at the angle phases[0] from the near point
    def ellipse(mass_sum, a, e, f):
        p = a * (1 - e * e)
        r = p / (1 + e * math.cos(f))
        k = math.sqrt(mass_sum / p)
        pos = [r * math.cos(f), r * math.sin(f), 0.0]
        vel = [-k * math.sin(f), k * (e + math.cos(f)), 0.0]
        return pos, vel

    def turn(vec, tilt_, node):
        cn, sn, ci, si = math.cos(node), math.sin(node), math.cos(tilt_), math.sin(tilt_)
        x, y, z = vec
        y, z = y * ci - z * si, y * si + z * ci
        return [x * cn - y * sn, x * sn + y * cn, z]

    xp, xv = ellipse(big, a_in, e_in, phases[0])
    yp, yv = ellipse(big + m3, a_out, e_out, math.pi + phases[1])
    xp, xv = turn(xp, 0.0, nodes[0]), turn(xv, 0.0, nodes[0])
    yp, yv = turn(yp, tilt, nodes[1]), turn(yv, tilt, nodes[1])
    mu3 = m3 * big / (big + m3)
    x1 = [-m2 / big * xp[c] for c in range(3)]
    x2 = [m1 / big * xp[c] for c in range(3)]
    v1 = [-m2 / big * xv[c] for c in range(3)]
    v2 = [m1 / big * xv[c] for c in range(3)]
    # Y = x3 - middle(pair); the middle of all at rest
    cy = [-m3 / (big + m3) * yp[c] for c in range(3)]  # middle of pair about the whole
    cyv = [-m3 / (big + m3) * yv[c] for c in range(3)]
    x3 = [big / (big + m3) * yp[c] for c in range(3)]
    v3 = [big / (big + m3) * yv[c] for c in range(3)]
    x = [[x1[c] + cy[c] for c in range(3)], [x2[c] + cy[c] for c in range(3)], x3]
    v = [[v1[c] + cyv[c] for c in range(3)], [v2[c] + cyv[c] for c in range(3)], v3]
    del mu3
    return list(masses), x, v


# The family. name: (masses, a_in, e_in, a_out, e_out, tilt in degrees). Each has E < 0, and the
# far body is at least 6 times as far as the pair is wide at the far point of its orbit, or more.
CASES = {
    "h1": ((0.5, 0.3, 0.2), 1.0, 0.3, 8.0, 0.3, 40),
    "h2": ((0.5, 0.3, 0.2), 1.0, 0.3, 12.0, 0.3, 40),
    "h3": ((0.5, 0.3, 0.2), 1.0, 0.3, 20.0, 0.3, 40),
    "h4": ((0.4, 0.4, 0.2), 1.0, 0.0, 12.0, 0.3, 0),
    "h5": ((0.6, 0.1, 0.3), 1.0, 0.6, 12.0, 0.5, 70),
    "h6": ((0.45, 0.35, 0.2), 1.0, 0.2, 8.0, 0.0, 20),
    "h7": ((0.3, 0.2, 0.5), 1.0, 0.4, 16.0, 0.4, 100),
    "h8": ((0.5, 0.3, 0.2), 1.0, 0.7, 10.0, 0.2, 55),
}
STEPS = 128


def run_case(name, trips, steps=STEPS):
    """Follow one case. Returns rows, the energy drift, E, and the number of steps."""
    masses, a_in, e_in, a_out, e_out, tilt = CASES[name]
    m, x, v = hierarchical(
        masses, a_in, e_in, a_out, e_out, math.radians(tilt), nodes=(0.3, 0.9), phases=(0.7, 0.4)
    )
    period = 2 * math.pi * math.sqrt(a_in**3 / (masses[0] + masses[1]))
    return follow(m, x, v, period / steps, pair=(0, 1), trips=trips)


COLUMNS = [
    "n",
    "time",
    "pair",
    "R",
    "r",
    "E_pair",
    "E_far",
    "phi",
    "u",
    "L_far",
    "spin",
    "wander",
    "tide_bound",
]


def write(path, rows):
    """Write one row for each turn."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(COLUMNS)
        for n, row in enumerate(rows):
            out.writerow([n] + [repr(row[c]) if c != "pair" else row[c] for c in COLUMNS[1:]])


def read(path):
    """The rows that `write` wrote, with numbers as floats."""
    with open(path) as f:
        return [
            {k: (v if k == "pair" else float(v)) for k, v in row.items()}
            for row in csv.DictReader(f)
        ]


def real_start(number):
    """The start `number` of `any_start_map.draw("litmas", n)` as floats, middle at rest."""
    import any_start_map

    rows = any_start_map.draw("litmas", number)
    m = [float(r[0]) for r in rows]
    x = [[float(c) for c in r[1]] + [0.0] * (3 - len(r[1])) for r in rows]
    v = [[float(c) for c in r[2]] + [0.0] * (3 - len(r[2])) for r in rows]
    tot = sum(m)
    for arr in (x, v):
        mid = [sum(m[i] * arr[i][c] for i in range(3)) / tot for c in range(3)]
        for i in range(3):
            for c in range(3):
                arr[i][c] -= mid[c]
    return m, x, v


def real_run(m, x, v, trips, steps=STEPS):
    """Follow a start of `real_start`, with a step of 1 / `steps` of its nearest pair's period."""
    pair = _nearest(x)
    _, _, e_pair, _, _ = parts(m, x, v, pair)
    if e_pair >= 0:
        raise SystemExit("the nearest pair is not bound at the start: choose a step by hand")
    i, j = pair
    a = m[i] * m[j] / (2 * -e_pair)
    period = 2 * math.pi * math.sqrt(a**3 / (m[i] + m[j]))
    return follow(m, x, v, period / steps, pair=None, trips=trips, tmax=2e5)


def _mean(xs):
    return sum(xs) / len(xs)


def _rms(xs):
    return math.sqrt(sum(x * x for x in xs) / len(xs))


def summarise(rows, name):
    """What the sequence of u over the turns of one run looks like. Floats, to guess."""
    # keep the longest run of one pair
    runs, cur = [], [rows[0]]
    for a, b in itertools.pairwise(rows):
        if a["pair"] == b["pair"]:
            cur.append(b)
        else:
            runs.append(cur)
            cur = [b]
    runs.append(cur)
    run = max(runs, key=len)
    u = [r["u"] for r in run]
    du = [b - a for a, b in itertools.pairwise(u)]
    n = len(u)
    mean_du, sd = _mean(du), _rms([d - _mean(du) for d in du])
    lag = sum((a - mean_du) * (b - mean_du) for a, b in itertools.pairwise(du)) / sum(
        (a - mean_du) ** 2 for a in du
    )
    quarter = max(1, n // 4)
    first, last = u[:quarter], u[-quarter:]
    half = n // 2
    w = -(run[0]["E_pair"] + run[0]["E_far"] + run[0]["phi"])
    moved = sorted(abs(b["E_pair"] - a["E_pair"]) for a, b in itertools.pairwise(run))
    wandered = sorted(r["wander"] for r in run[1:])
    wander_over_change = wandered[len(wandered) // 2] / moved[len(moved) // 2]
    ratio = max(abs(r["phi"]) / r["tide_bound"] for r in run)
    return {
        "name": name,
        "turns": len(rows),
        "turns of the longest run of one pair": n,
        "R at the turns, least": f"{min(r['R'] for r in run):.3g}",
        "R at the turns, most": f"{max(r['R'] for r in run):.3g}",
        "u, least": f"{min(u):.6f}",
        "u, most": f"{max(u):.6f}",
        "rms of the change of u": f"{sd:.3g}",
        "mean change of u": f"{mean_du:.3g}",
        "bias, mean over sd times sqrt(n)": f"{mean_du / sd * math.sqrt(len(du)):.2f}",
        "lag-1 correlation of the changes": f"{lag:.2f}",
        "u at the start, over the first quarter": f"{_mean(first):.6f}",
        "u at the end, over the last quarter": f"{_mean(last):.6f}",
        "range of u, first half": f"{max(u[:half]) - min(u[:half]):.3g}",
        "range of u, all": f"{max(u) - min(u):.3g}",
        "sum of |change|": f"{sum(abs(d) for d in du):.3g}",
        "net change": f"{u[-1] - u[0]:.3g}",
        "largest |tide| over its bound": f"{ratio:.3f}",
        "median wander / median |change of E_pair|": f"{wander_over_change:.3g}",
        "median |tide| / W": f"{sorted(abs(r['phi']) for r in run)[n // 2] / w:.3g}",
    }


def agreeing_prefix(rows, start):
    """The turns of a float run before the first one that the exact bounds of note 8 contradict.

    A fixed step is too long where the pair is eccentric and close, and the run then drifts from the
    true motion without a sign. The exact table holds the true motion, so a turn whose u lies more
    than 1e-3 outside every exact turn that overlaps it in time (to within 1 s) is where to stop.
    """
    with open(KEPT / f"{start}.csv") as f:
        exact = [
            (
                float(_frac(e["after"])) - 1,
                float(_frac(e["before"])) + 1,
                float(_frac(e["u least"])) - 1e-3,
                float(_frac(e["u most"])) + 1e-3,
            )
            for e in csv.DictReader(f)
        ]
    kept = []
    for row in rows:
        near = [e for e in exact if e[0] <= row["time"] <= e[1]]
        if near and not any(e[2] <= row["u"] <= e[3] for e in near):
            break
        kept.append(row)
    return kept


def summary():
    """Summarise every run in `data/j_trip` and write `summary.csv`."""
    out = []
    for path in sorted(DATA.glob("hierarchical_*.csv")) + sorted(DATA.glob("real_*.csv")):
        rows = read(path)
        if path.stem.startswith("real_"):
            rows = agreeing_prefix(rows, path.stem.removeprefix("real_"))
        out.append(summarise(rows, path.stem))
    with open(DATA / "summary.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    return out


def _frac(s):
    return Fraction(s)


def open_starts():
    """Exact judgement of the change of u from turn to turn on the exact tables of note 8."""
    with open(KEPT / "starts.csv") as f:
        scales = {r["start"]: r for r in csv.DictReader(f)}
    out = []
    for start in sorted(scales, key=lambda s: (s != "mirror", int(s) if s != "mirror" else 0)):
        path = KEPT / f"{start}.csv"
        if not path.exists():
            continue
        with open(path) as f:
            rows = list(csv.DictReader(f))
        if len(rows) < 2:
            continue
        w = -(_frac(scales[start]["E least"]) + _frac(scales[start]["E most"])) / 2
        ulo = [_frac(r["u least"]) for r in rows]
        uhi = [_frac(r["u most"]) for r in rows]
        pair = [(r["pair"], r["far"]) for r in rows]
        same = [pair[i] == pair[i + 1] for i in range(len(rows) - 1)]
        # between turn i and i+1, with the same pair: the change of u is in [ulo' - uhi, uhi' - ulo]
        rose = fell = unsure = 0
        for i in range(len(rows) - 1):
            if not same[i]:
                continue
            lo, hi = ulo[i + 1] - uhi[i], uhi[i + 1] - ulo[i]
            if lo > 0:
                rose += 1
            elif hi < 0:
                fell += 1
            else:
                unsure += 1
        runs, cur = [], [0]
        for i in range(len(rows) - 1):
            if same[i]:
                cur.append(i + 1)
            else:
                runs.append(cur)
                cur = [i + 1]
        runs.append(cur)
        best = max(runs, key=len)
        mid = [float((a + b) / 2) for a, b in zip(ulo, uhi, strict=True)]
        width = max(float(b - a) for a, b in zip(ulo, uhi, strict=True))
        big = [float(Fraction(r["R least"]) / Fraction(r["r most"])) for r in rows]
        seq = [mid[i] for i in best]
        steps = [seq[i + 1] - seq[i] for i in range(len(seq) - 1)]
        out.append(
            {
                "start": start,
                "turns": len(rows),
                "pair changes": sum(1 for s in same if not s),
                "longest run of one pair": len(best),
                "pairs of turns, same pair": sum(same),
                "u rose surely": rose,
                "u fell surely": fell,
                "unsure": unsure,
                "least u": f"{min(mid):.4f}",
                "most u": f"{max(mid):.4f}",
                "most width of u": f"{width:.2g}",
                "most R / r": f"{max(big):.1f}",
                "total change in the run": f"{sum(steps):.4f}" if steps else "",
                "total variation in the run": f"{sum(abs(s) for s in steps):.4f}" if steps else "",
                "W": f"{float(w):.4g}",
            }
        )
    DATA.mkdir(parents=True, exist_ok=True)
    with open(DATA / "open_starts.csv", "w", newline="") as f:
        out_w = csv.DictWriter(f, fieldnames=list(out[0]))
        out_w.writeheader()
        out_w.writerows(out)
    return out


def main():
    """Read the command line and do what it says."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--hierarchical", nargs="*", default=None)
    ap.add_argument("--real", nargs="*", default=None)
    ap.add_argument("--open", action="store_true")
    ap.add_argument("--summary", action="store_true")
    ap.add_argument("--trips", type=int, default=300)
    ap.add_argument("--steps", type=int, default=STEPS)
    args = ap.parse_args()
    if args.summary:
        for row in summary():
            print(row)
    if args.open:
        for row in open_starts():
            print(row)
    if args.hierarchical is not None:
        names = args.hierarchical or sorted(CASES)
        for name in names:
            rows, drift, e0, steps = run_case(name, args.trips, args.steps)
            print(
                name, len(rows), "turns", f"drift {drift:.2e}", "E", e0, "steps", steps, flush=True
            )
            write(DATA / f"hierarchical_{name}.csv", rows)
    if args.real:
        for number in args.real:
            m, x, v = real_start(int(number))
            rows, drift, e0, steps = real_run(m, x, v, args.trips, args.steps)
            print(
                number,
                len(rows),
                "turns",
                f"drift {drift:.2e}",
                "E",
                e0,
                "steps",
                steps,
                flush=True,
            )
            write(DATA / f"real_{number}.csv", rows)


if __name__ == "__main__":
    main()
