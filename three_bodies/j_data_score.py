"""Score the library: which number of the state is never lowered by a trip, and tells starts apart.

Reads the float runs of `j_data_map.py run`. For each start and each number f of the library, take
the values at its first `CAP` turns of the far body, x_0 ... x_n. A candidate J says "f >= c", with
c at the start, so it is **kept** by that start if no later x_k is below x_0 by more than a
tolerance tau, counted in the robust spread s of f over all starts (1.4826 times the median distance
from the median). Four statistics of a sequence, each in units of s:

- `fall`: the most that x falls below its first value, max (x_0 - x_k)
- `step`: the most that it falls in one trip, max (x_k - x_{k+1})
- `rise`: the same for -f: the most that it rises above its first value
- `wobble`: how far it goes about, (max - min), for "nearly constant"

A good J would have a small `fall` (or `rise`) on every start that stays, and a large one on a start
that leaves, since J cannot hold at every turn of a start that leaves. `delta` of two classes is
Cliff's effect size: P(a < b) - P(a > b) over start pairs, from -1 to 1. It is what is reported.
That is a property of one start. What J needs is stronger, and it is about turns. If J holds at a
turn it holds at the next one, so for a start that leaves (finitely many turns) J holds at
**none** of its turns: a turn of J that was the last would have no next turn, and by the same
step the one before it, and so on. So a J = {g >= c} has every turn of every start that stays
above c, and every turn of every start that leaves, or hits, below it. `separate` measures this
directly: c is the highest g over all turns of the fit half's starts that leave, and what is
reported is how many turns of the starts that stay lie above c (`recall`), and how many turns
of held-out leavers do too (`leak`).

Starts split into a fit half and a held-out half by a hash of their name, and every ranking is made
on the fit half only.
"""

import csv
import gzip
import math
import statistics
import zlib
from bisect import bisect_left, bisect_right
from itertools import pairwise
from pathlib import Path

import j_data_run as run_

HERE = Path(__file__).resolve().parent
DATA = HERE / "data" / "j_data"
TURNS = HERE.parent.parent / "scratch" / "turns"
CAP = 25  # turns of the far body that are read for each start
MIN_TURNS = 6
CLASSES = ("stay", "hier", "leave", "hit", "open", "closed")

# Numbers that only name the far body, or that the motion conserves: not searched.
STATIC = ["m_far", "m_near_ratio", "m_far_over_pair", "mu_in", "mu_out", "L2W", "L_tot"]

# Numbers that no run changes, or that are only a scale. They are in the table, but not searched.
CORE = [
    "u_near",
    "u_close",
    "u_wide",
    "s_near",
    "s_close",
    "s_wide",
    "L_in",
    "L_out",
    "a_in",
    "a_out",
    "one_m_e2_in",
    "one_m_e2_out",
    "Lam_in",
    "Lam_out",
    "R",
    "r_pair",
    "R_over_r",
    "I",
    "T",
    "rmin",
    "rmax",
    "rho_speed2",
    "r_speed2",
    "peri_in",
    "tidal",
]


def fold(cls, ident):
    """0 for the fit half, 1 for the held-out half. The same start is always in the same half."""
    return zlib.crc32(f"{cls}_{ident}".encode()) & 1


def load(kind="A", cap=400, tail=False):
    """{(class, id): [row, ...]} with each row a dict of the library's base numbers."""
    names = run_.feature_names()
    found = {}
    for path in sorted(TURNS.glob("*.csv.gz")):
        cls, ident = path.name[: -len(".csv.gz")].split("_", 1)
        rows = []
        with gzip.open(path, "rt", newline="") as file:
            for row in csv.DictReader(file):
                if row["kind"] == kind:
                    rows.append({"t": float(row["t"]), **{n: float(row[n]) for n in names}})
                    if len(rows) >= cap and not tail:
                        break
        if tail:
            rows = rows[-cap:]
        if len(rows) >= MIN_TURNS:
            found[(cls, ident)] = rows
    return found


def is_planar(rows):
    """Whether the three stay in one plane: the two orbits turn about the same axis all the time."""
    return all(
        abs(r["cos_incl"]) > 1 - 1e-6 for r in rows if r["cos_incl"] == r["cos_incl"]
    ) and not any(r["cos_incl"] != r["cos_incl"] for r in rows)


def load_one(path, kind="A"):
    """The far turns of one start, as `load` makes them but without a cap, or [] if none."""
    names = run_.feature_names()
    rows = []
    with gzip.open(path, "rt", newline="") as file:
        for row in csv.DictReader(file):
            if row["kind"] == kind:
                rows.append({"t": float(row["t"]), **{n: float(row[n]) for n in names}})
    return rows


def library(runs, lo=0.0, hi=math.inf, space="any"):
    """Columns of every start: {(class, id): {name: [values]}} and the list of names.

    The library is the base numbers; the logs of those that are always above 0; and the ratios of
    each two of `CORE`. Only turns with lo <= R / r < hi are kept: the far body's reach compared
    with     the pair's width, which sets how hard it pulls, and which the classes differ in a lot.
    """
    base = [n for n in run_.feature_names() if n not in STATIC]
    cols = {}
    for key, rows in runs.items():
        if space != "any" and is_planar(rows) != (space == "planar"):
            continue
        keep = [r for r in rows if lo <= r["R_over_r"] < hi]
        if len(keep) < MIN_TURNS:
            continue
        cols[key] = {n: [r[n] for r in keep] for n in base}
    positive = [
        n
        for n in base
        if all(v > 0 for c in cols.values() for v in c[n] if v == v) and any(True for _ in cols)
    ]
    for c in cols.values():
        for n in positive:
            c["log " + n] = [math.log(v) if v == v else math.nan for v in c[n]]
        for a in range(len(CORE)):
            for b in range(a + 1, len(CORE)):
                x, y = c[CORE[a]], c[CORE[b]]
                c[f"{CORE[a]} / {CORE[b]}"] = [
                    p / q if q != 0 and p == p and q == q else math.nan
                    for p, q in zip(x, y, strict=True)
                ]
    names = list(next(iter(cols.values())))
    return cols, names


def spread(values):
    """The robust spread, 1.4826 times the median distance from the median; else the std."""
    values = [v for v in values if v == v and abs(v) < 1e300]
    if len(values) < 3:
        return 0.0
    mid = statistics.median(values)
    s = 1.4826 * statistics.median(abs(v - mid) for v in values)
    return s if s > 0 else (statistics.pstdev(values) if len(values) > 1 else 0.0)


def stats(x, s):
    """(fall, step, rise, wobble) of the sequence x, in units of s. NaN if x has a NaN."""
    if any(v != v for v in x) or s <= 0:
        return None
    first = x[0]
    return (
        max(first - v for v in x) / s,
        max(a - b for a, b in pairwise(x)) / s,
        max(v - first for v in x) / s,
        (max(x) - min(x)) / s,
    )


def cliff(a, b):
    """P(a < b) - P(a > b) over pairs, NaN if either is empty. 1 if every a is below every b."""
    if not a or not b:
        return math.nan
    b = sorted(b)
    n = len(b)
    total = 0
    for v in a:
        lo, hi = bisect_left(b, v), bisect_right(b, v)
        total += (n - hi) - lo  # b above v, minus b below v
    return total / (len(a) * n)


def table(cols, names):
    """Per column: its spread, and the four statistics of each start, by class."""
    out = {}
    for n in names:
        s = spread([v for c in cols.values() for v in c[n]])
        per = {}
        for key, c in cols.items():
            st = stats(c[n][:CAP], s)
            if st is not None:
                per[key] = st
        out[n] = (s, per)
    return out


# --- Singles. ---

MODES = ("fall", "step", "rise", "wobble")
TAU = 0.2  # "kept" means a fall of at most this much of the spread of f over all starts


def groups(per, which):
    """The values of statistic number `which` by class, split by half: {class: (fit, held-out)}."""
    out = {c: ([], []) for c in CLASSES}
    for (cls, ident), st in per.items():
        out[cls][fold(cls, ident)].append(st[which])
    return out


def separation(g, half):
    """Two effect sizes: stay below leave, and hier below leave. `half` is 0, 1, or 2 (both)."""

    def pool(cls):
        return g[cls][0] + g[cls][1] if half == 2 else g[cls][half]

    return cliff(pool("stay"), pool("leave")), cliff(pool("hier"), pool("leave"))


def passed(values, tau=TAU):
    """The share of a class whose statistic is at most tau."""
    return sum(v <= tau for v in values) / len(values) if values else math.nan


def screen(tab):
    """One row for each (column, mode): effect sizes on each half, and the share that keeps it."""
    rows = []
    for name, (s, per) in tab.items():
        for w, mode in enumerate(MODES):
            g = groups(per, w)
            fit, test, both = separation(g, 0), separation(g, 1), separation(g, 2)
            row = {"number": name, "mode": mode, "spread": s}
            for cls in CLASSES:
                vals = g[cls][0] + g[cls][1]
                row[f"n {cls}"] = len(vals)
                row[f"keeps {cls}"] = passed(vals)
                row[f"median {cls}"] = statistics.median(vals) if vals else math.nan
            row["delta stay fit"], row["delta hier fit"] = fit
            row["delta stay held"], row["delta hier held"] = test
            row["delta stay all"], row["delta hier all"] = both
            row["delta stay vs hit all"] = cliff(
                g["stay"][0] + g["stay"][1], g["hit"][0] + g["hit"][1]
            )
            row["score fit"] = min(fit) if all(v == v for v in fit) else math.nan
            row["score held"] = min(test) if all(v == v for v in test) else math.nan
            rows.append(row)
    return rows


# --- Mixes of two or three numbers. ---

_Z = {}  # {number: {start: z-values}} for the top numbers, set before the pool forks
_KEYS = []  # the starts, in a fixed order
_LABELS = []  # [labels of the real classes, labels of each permutation]
ANGLES = [k * math.pi / 12 for k in range(24) if k % 6 != 0]


def standardise(cols, names, tab):
    """z = (x - median) / spread for the numbers in `names`, for each start."""
    z = {}
    for n in names:
        s, _ = tab[n]
        allv = [v for c in cols.values() for v in c[n] if v == v]
        mid = statistics.median(allv)
        z[n] = {key: [(v - mid) / s for v in c[n]] for key, c in cols.items()}
    return z


def _mix_seqs(weights):
    """g = sum w z at each turn of each start (a start with a NaN is left out)."""
    seqs = {}
    for key in _KEYS:
        parts = [_Z[n][key] for n, _ in weights]
        if any(v != v for p in parts for v in p):
            continue
        seqs[key] = [
            sum(w * p[k] for (_, w), p in zip(weights, parts, strict=True))
            for k in range(len(parts[0]))
        ]
    return seqs


def _grade(out, half):
    """The least recall of `stay` and `hier` on one half, for those with 3 starts or more."""
    vals = [
        out[f"recall {c} {half}"]
        for c in ("stay", "hier")
        if out[f"n {c} fit"] >= 3
        and out[f"n {c} held"] >= 3
        and out[f"recall {c} {half}"] == out[f"recall {c} {half}"]
    ]
    return min(vals) if vals else math.nan


_Q = [0.95]


def _evaluate(weights):
    seqs = _mix_seqs(weights)
    if not seqs:
        return None
    real = _LABELS[0]
    got = separate(seqs, real, _Q[0])
    if got is None:
        return None
    null = []
    for lab in _LABELS[1:]:
        g = separate(seqs, lab, _Q[0])
        null.append(_grade(g, "fit") if g else math.nan)
    return {
        "weights": weights,
        "fit": _grade(got, "fit"),
        "held": _grade(got, "held"),
        "leak": got["leak held"],
        "null": null,
        "got": got,
    }


def search_pairs(z, keys, names, procs, labels, q=0.95):
    """Every pair of `names` at every angle. Returns the evaluated mixes."""
    global _LABELS
    _Q[0] = q
    _Z.clear()
    _Z.update(z)
    _KEYS[:] = keys
    _LABELS = labels
    jobs = []
    for a in range(len(names)):
        for b in range(a + 1, len(names)):
            for th in ANGLES:
                jobs.append(((names[a], math.cos(th)), (names[b], math.sin(th))))
    from multiprocessing import Pool

    with Pool(procs) as pool:
        out = pool.map(_evaluate, jobs, chunksize=64)
    return [o for o in out if o is not None]


def labels_with_nulls(keys, count, seed=7):
    """The real classes of the starts, then `count` shuffles of them within the fit half."""
    import random

    rng = random.Random(seed)
    real = {k: k[0] for k in keys}
    out = [real]
    pool = [k for k in keys if k[0] in ("stay", "hier", "leave") and fold(*k) == 0]
    for _ in range(count):
        names = [real[k] for k in pool]
        rng.shuffle(names)
        lab = dict(real)
        lab.update(dict(zip(pool, names, strict=True)))
        out.append(lab)
    return out


def drift_table(runs, window=40, ends=3, lo=0.0, hi=math.inf):
    """For each number, the drift of each start: mean of its last `ends` turns minus the first.

    The turns are the last `window` of the run, so for a start that leaves they end where it goes.
    In units of the spread of the number over all those turns.
    Returns {number: (spread, {start: d})}.
    """
    base = [n for n in run_.feature_names() if n not in STATIC]
    keep = {}
    for key, rows in runs.items():
        rows = [r for r in rows if lo <= r["R_over_r"] < hi][-window:]
        if len(rows) >= 2 * ends + 2:
            keep[key] = rows
    out = {}
    for n in base:
        s = spread([r[n] for rows in keep.values() for r in rows])
        if s <= 0:
            continue
        per = {}
        for key, rows in keep.items():
            xs = [r[n] for r in rows]
            if any(v != v for v in xs):
                continue
            per[key] = (sum(xs[-ends:]) - sum(xs[:ends])) / ends / s
        out[n] = (s, per)
    return out


# --- Turn by turn: a J = {g >= c} holds no turn of a start that leaves. ---

LEAVERS = ("leave", "hit")


def _quantile(values, q):
    values = sorted(values)
    return values[min(len(values) - 1, int(q * len(values)))] if q < 1 else values[-1]


def separate(seqs, labels=None, q=1.0):
    """The one-sided threshold from the fit half, judged on both halves.

    `seqs` is {start: [g at each turn]}. c is the share q of the g over every turn of every fit
    start that leaves or hits (q = 1: the highest). Returns recall (the share of turns of a start
    that stays, above c) for the classes `stay`, `hier`, `closed`, `open` on each half, the share of
    whole starts above c at every turn, and the leak: the share of turns of starts that leave, above
    c, on each half. c is made on the fit half alone.
    """
    labels = labels or {k: k[0] for k in seqs}
    fit_leave = [v for k, p in seqs.items() if labels[k] in LEAVERS and fold(*k) == 0 for v in p]
    if not fit_leave:
        return None
    top = _quantile(fit_leave, q)
    out = {"c": top}
    for h, name in ((0, "fit"), (1, "held")):
        leak = [
            v > top for k, p in seqs.items() if labels[k] in LEAVERS and fold(*k) == h for v in p
        ]
        out[f"leak {name}"] = sum(leak) / len(leak) if leak else math.nan
    for cls in ("stay", "hier", "closed", "open"):
        for h, name in ((0, "fit"), (1, "held"), (2, "all")):
            ks = [k for k in seqs if labels[k] == cls and (h == 2 or fold(*k) == h)]
            turns = [v > top for k in ks for v in seqs[k]]
            out[f"n {cls} {name}"] = len(ks)
            out[f"recall {cls} {name}"] = sum(turns) / len(turns) if turns else math.nan
            out[f"whole {cls} {name}"] = (
                sum(all(v > top for v in seqs[k]) for k in ks) / len(ks) if ks else math.nan
            )
    return out


def screen_separation(cols, names, q=1.0):
    """`separate` for each number and for its negative, as a row each."""
    rows = []
    for n in names:
        for sign in (1, -1):
            seqs = {}
            for k, c in cols.items():
                x = c[n]
                if any(v != v for v in x):
                    continue
                seqs[k] = [sign * v for v in x]
            got = separate(seqs, None, q)
            if got is None:
                continue
            rows.append({"number": ("" if sign == 1 else "-") + n, **got})
    return rows
