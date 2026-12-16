"""Search a library of numbers of the state for a quantity that a J could be made of.

Leaf B of `the_end_state.totum.py` asks for a set J of states at the turns of the far body that the
motion carries from turn to turn, for ever, and on which the pair that the far body left keeps
energy at least E + e. `what_could_be_kept_map.py` tried a handful of candidates. This script
does the search properly. It has four stages, each a command:

    uv run python examples/three_bodies/j_data_map.py plan          # which starts, as classes
    uv run python examples/three_bodies/j_data_map.py run --jobs 24 # float runs, one file per start
    uv run python examples/three_bodies/j_data_map.py score         # single numbers
    uv run python examples/three_bodies/j_data_map.py combine       # pairs and sparse mixes
    uv run python examples/three_bodies/j_data_map.py harness       # exact judging, where it can be

Everything up to `harness` is **floats and a guess**: the stepper of `j_data_run.py` has no bound,
and a statistic has no proof. Only `harness`, and `j_data.totum.py` that reads its rows, claim
anything, and only what exact bounds show. The classes of start are

- `stay`: a mirror (two equal bodies turning about an axis, the third on it) with E below the floor
  of its pair, which `tree_mirrors.totum.py` shows to stay (the third cannot get away). The only
  starts that provably stay here, and symmetric: many numbers are constant on them *because* of it.
- `hier`: a nested pair of Kepler orbits, far apart and plane, which the rule of Mardling and
  Aarseth calls stable. **Not proved** to stay: it is a control for what a start without symmetry
  that stays might look like, and it is only ever called "float stable".
- `leave`: `any_start` says final that one body leaves. J has to fail at some turn of each.
- `hit`: `any_start` says final that two of them hit.
- `open`: the starts that are still undecided after two hours (`data/any_start_longer.csv`).

The turns are of the far body (kind A, where the far body is farthest from the pair) and of the
pair (kind P, where the pair is nearest). A row has about 110 numbers; see `j_data_run.py`.
"""

import argparse
import csv
import gzip
import math
import random
import statistics
import sys
from fractions import Fraction
from itertools import pairwise
from multiprocessing import Pool
from pathlib import Path

import j_data_run as run_
import j_data_score as sc

HERE = Path(__file__).resolve().parent
DATA = HERE / "data" / "j_data"
TURNS = HERE.parent.parent / "scratch" / "turns"
LONGER = HERE / "data" / "any_start_longer.csv"
FIRST = HERE / "data" / "any_start.csv"
SEED = "j-data-1"


def _mirror(rng, far=False):
    """A mirror start with E below the floor of its pair, as exact rows. Drawn until it is.

    With `far` the third is drawn far from a close pair, so that it turns far from it.
    """
    while True:
        m3 = Fraction(rng.randint(10, 300), 100)
        x = Fraction(rng.randint(30, 100), 100)
        vy = Fraction(rng.randint(20, 150), 100)
        z = Fraction(rng.randint(150, 700), 100)
        if far:
            x = Fraction(rng.randint(10, 50), 100)
            vy = Fraction(rng.randint(40, 300), 100)
            z = Fraction(rng.randint(400, 1200), 100)
        # E = m |u'|^2 - m^2 / r - 2 m M / d, with m = 1, r = 2 x, d^2 = x^2 + z^2. Only a float
        # chooses the start here. The stay is read off the exact start in `j_data.totum.py`.
        dist = math.sqrt(float(x * x + z * z))
        energy = float(vy * vy) - 1 / (2 * float(x)) - 2 * float(m3) / dist
        spin = float(x * vy)
        floor = -1 / (16 * spin * spin)
        if energy < floor and energy < 0:
            return [
                (Fraction(1), (x, 0, 0), (0, vy, 0)),
                (Fraction(1), (-x, 0, 0), (0, -vy, 0)),
                (m3, (0, 0, z), (0, 0, 0)),
            ]


def _hier(rng, tilt=0.0):
    """A nested pair of Kepler orbits, as floats: inner a = 1, outer far, stable by M and A."""
    while True:
        m1, m2 = rng.uniform(0.2, 1.0), rng.uniform(0.2, 1.0)
        m3 = rng.uniform(0.1, 1.5)
        e_in, e_out = rng.uniform(0, 0.4), rng.uniform(0, 0.4)
        a_out = rng.uniform(4.0, 12.0)
        mij = m1 + m2
        # Mardling and Aarseth: stable if a_out (1 - e_out) / a_in > 2.8 (1 + m3/mij)^(2/5) ...
        crit = 2.8 * ((1 + m3 / mij) * (1 + e_out) / math.sqrt(1 - e_out)) ** 0.4
        if a_out * (1 - e_out) < 1.2 * crit:
            continue
        rows = []
        for a, e, mass_in, mass_pulled, phase in (
            (1.0, e_in, (m1, m2), mij, rng.uniform(0, 6.28)),
            (a_out, e_out, (mij, m3), mij + m3, rng.uniform(0, 6.28)),
        ):
            r = a * (1 - e)  # at pericentre
            v = math.sqrt(mass_pulled * (1 + e) / (a * (1 - e)))
            c, s = math.cos(phase), math.sin(phase)
            # The outer orbit is tilted by `tilt` about the x axis: the pair and the third do not
            # share a plane then.
            tc, ts = (
                (math.cos(tilt), math.sin(tilt))
                if mass_pulled > mij + 1e-12 and mass_in[0] == mij
                else (1.0, 0.0)
            )
            rows.append(
                ((r * c, r * s * tc, r * s * ts), (-v * s, v * c * tc, v * c * ts), mass_in)
            )
        (r_in, v_in, _), (r_out, v_out, _) = rows
        # Inner: bodies at -b/(a+b) r and a/(a+b) r. Outer: the pair's middle and m3 about their cm.
        p1 = tuple(-m2 / mij * x for x in r_in)
        p2 = tuple(m1 / mij * x for x in r_in)
        w1 = tuple(-m2 / mij * x for x in v_in)
        w2 = tuple(m1 / mij * x for x in v_in)
        mm = mij + m3
        shift = tuple(m3 / mm * x for x in r_out)
        wshift = tuple(m3 / mm * x for x in v_out)
        far = tuple(-mij / mm * x for x in r_out)
        farv = tuple(-mij / mm * x for x in v_out)
        total = m1 + m2 + m3
        scale = 1 / total
        # Masses divided by `total` with G = 1: speeds are multiplied by sqrt(scale).
        sp = math.sqrt(scale)
        w1, w2, farv, wshift = (tuple(sp * x for x in v) for v in (w1, w2, farv, wshift))
        return [
            (
                m1 * scale,
                tuple(a + b for a, b in zip(p1, shift, strict=True)),
                tuple(a + b for a, b in zip(w1, wshift, strict=True)),
            ),
            (
                m2 * scale,
                tuple(a + b for a, b in zip(p2, shift, strict=True)),
                tuple(a + b for a, b in zip(w2, wshift, strict=True)),
            ),
            (m3 * scale, far, farv),
        ]


# The two closed motions of `leaf_b_without_symmetry.totum.py`: masses, the first gap's velocity
# (lean, swing), and (a, b, a', b') of body 3 seen from body 1, in units of 10^-18. They have no
# symmetry, and the file shows with exact bounds that each stays between two sizes for all time.
# A float run from 18 digits follows one for a while only: the motion is not steady for ever.
CLOSED = {
    "triangle": (
        (100, 2, 1),
        (Fraction(-22, 125), Fraction(5047, 500)),
        (358366191155703812, 895533263274679680, -9513398062674631590, 4204910388430309406),
    ),
    "alike": (
        (3, 4, 5),
        (Fraction(119, 500), Fraction(1207, 500)),
        (1461172565708265443, -2187140883292580387, 2205533489953400265, 2294856761562896951),
    ),
}


def _closed(name):
    masses, (lean, swing), mid = CLOSED[name]
    a, b, da, db = (Fraction(x, 10**18) for x in mid)
    total = sum(masses)
    k = 1 / math.sqrt(total)  # masses are divided by `total`, so with G = 1 speeds are too, by sqrt
    return [
        (Fraction(masses[0], total), (0, 0, 0), (0, 0, 0)),
        (Fraction(masses[1], total), (1, 0, 0), (k * float(lean), k * float(swing), 0)),
        (Fraction(masses[2], total), (float(a), float(b), 0), (k * float(da), k * float(db), 0)),
    ]


def plan(sizes=None):
    """The list of (class, id, rows or number, until, seconds) to run."""
    rng = random.Random(SEED)
    jobs, opens = [], []
    # open: still undecided after two hours.
    with LONGER.open() as file:
        open_starts = [
            int(r["number"]) for r in csv.DictReader(file) if r["answer"] in ("late", "waiting")
        ]
    for n in open_starts:
        opens.append(("open", str(n), n, 20000.0, 500))
    # leave and hit: from the first run, those that end soon.
    with FIRST.open() as file:
        table = list(csv.DictReader(file))
    leaves = [
        r
        for r in table
        if r["energy"] == "below 0"
        and r["answer"] == "leaves"
        and r["final"] == "True"
        and r["time"]
        and float(r["time"]) <= 600
    ]
    hits = [
        r
        for r in table
        if r["energy"] == "below 0"
        and r["answer"] == "hit"
        and r["final"] == "True"
        and r["time"]
        and float(r["time"]) <= 400
    ]
    for r in rng.sample(leaves, min(len(leaves), 300)):
        jobs.append(("leave", r["number"], int(r["number"]), 1.3 * float(r["time"]) + 60, 240))
    for r in rng.sample(hits, min(len(hits), 60)):
        jobs.append(("hit", r["number"], int(r["number"]), float(r["time"]) + 5, 120))
    for k in range(40):
        jobs.append(("stay", f"m{k}", _mirror(rng), 600.0, 200))
    for k in range(24):
        jobs.append(("hier", f"h{k}", _hier(rng), 6000.0, 240))
    # More of what is short of turns: leavers that go late, and mirrors with a far third.
    extra = random.Random(SEED + "/extra")
    seen = {j[1] for j in jobs if j[0] == "leave"}
    later = [
        r
        for r in table
        if r["energy"] == "below 0"
        and r["answer"] == "leaves"
        and r["final"] == "True"
        and r["time"]
        and float(r["time"]) <= 1500
        and r["number"] not in seen
    ]
    for r in extra.sample(later, min(len(later), 300)):
        jobs.append(("leave", r["number"], int(r["number"]), 1.3 * float(r["time"]) + 60, 300))
    for k in range(60):
        jobs.append(("stay", f"f{k}", _mirror(extra, far=True), 1500.0, 240))
    tilted = random.Random(SEED + "/tilt")
    for k in range(30):
        jobs.append(("hier", f"i{k}", _hier(tilted, tilted.uniform(0.2, 0.9)), 6000.0, 240))
    for name in CLOSED:
        jobs.append(("closed", name, _closed(name), 400.0, 200))
    return jobs + opens


def _start_of(what):
    return run_.draw(what) if isinstance(what, int) else run_.Start(what)


def job(args):
    """Run one start and write its turns to `scratch/turns/<class>_<id>.csv.gz`."""
    cls, ident, what, until, seconds = args
    out = TURNS / f"{cls}_{ident}.csv.gz"
    start = _start_of(what)
    try:
        events, ending, drift, t = run_.follow(start, until, seconds)
    except (ZeroDivisionError, ValueError, OverflowError) as problem:
        return cls, ident, 0, f"error {type(problem).__name__}: {problem}", 0.0, 0.0, -start.energy
    names = run_.feature_names()
    with gzip.open(out, "wt", newline="") as file:
        table = csv.writer(file, lineterminator="\n")
        table.writerow(["kind", "t", *names])
        for kind, when, feats in events:
            table.writerow([kind, f"{when:.9g}"] + [f"{feats[n]:.8g}" for n in names])
    return cls, ident, len([e for e in events if e[0] == "A"]), ending, drift, t, -start.energy


def cmd_plan(_):
    """Print how many starts of each class are planned."""
    jobs = plan()
    counts = {}
    for cls, *_ in jobs:
        counts[cls] = counts.get(cls, 0) + 1
    print(counts)


def cmd_run(given):
    """Run the float runs that are not yet in `scratch/turns`, `--jobs` at a time."""
    TURNS.mkdir(parents=True, exist_ok=True)
    jobs = plan()
    if given.only:
        jobs = [j for j in jobs if j[0] in given.only.split(",")]
    done = {p.name for p in TURNS.glob("*.csv.gz")}
    jobs = [j for j in jobs if f"{j[0]}_{j[1]}.csv.gz" not in done]
    rows = []
    with Pool(given.jobs) as pool:
        for res in pool.imap_unordered(job, jobs, chunksize=1):
            print(*res, flush=True)
            rows.append(res)
    with (TURNS / "log.csv").open("a", newline="") as file:
        csv.writer(file, lineterminator="\n").writerows(rows)


def _write(name, rows):
    """Write a table to data/j_data/<name>.csv with short numbers."""
    DATA.mkdir(parents=True, exist_ok=True)
    cols = list(rows[0])
    with (DATA / name).open("w", newline="") as file:
        out = csv.writer(file, lineterminator="\n")
        out.writerow(cols)
        for r in rows:
            out.writerow([f"{v:.4g}" if isinstance(v, float) else v for v in (r[c] for c in cols)])


def cmd_score(given):
    """Write `singles.csv`: how each number is kept along each start."""
    runs = sc.load()
    cols, names = sc.library(runs, given.lo, given.hi, given.space)
    tab = sc.table(cols, names)
    rows = sc.screen(tab)
    tag = "" if given.lo == 0 and given.hi == math.inf else f"_rr{given.lo:g}-{given.hi:g}"
    _write(f"singles{tag}.csv", rows)
    counts = {c: sum(1 for k in cols if k[0] == c) for c in sc.CLASSES}
    print("starts with at least", sc.MIN_TURNS, "turns:", counts, "library:", len(names))
    ok = [r for r in rows if r["score fit"] == r["score fit"]]
    ok.sort(key=lambda r: -r["score fit"])
    for r in ok[:25]:
        print(
            f"{r['number']:<34}{r['mode']:>7} fit {r['score fit']:+.2f} held {r['score held']:+.2f}"
            f"  keeps stay {r['keeps stay']:.2f} hier {r['keeps hier']:.2f}"
            f" leave {r['keeps leave']:.2f} open {r['keeps open']:.2f}"
        )


def cmd_precursor(given):
    """Write `precursors.csv`: how each number drifts at the end of a run."""
    runs = sc.load(cap=400, tail=True)
    tab = sc.drift_table(runs, given.window, 3, given.lo, given.hi)
    rows = []
    for n, (s, per) in tab.items():
        by = {c: [d for k, d in per.items() if k[0] == c] for c in sc.CLASSES}
        calm = by["stay"] + by["hier"] + by["closed"]
        row = {"number": n, "spread": s}
        for c in sc.CLASSES:
            row[f"n {c}"] = len(by[c])
            row[f"median drift {c}"] = statistics.median(by[c]) if by[c] else math.nan
        # Cliff's delta of the drift: below 0 means that the starts that leave drift down more.
        row["delta leave vs calm"] = sc.cliff(by["leave"], calm)
        row["delta leave vs hier"] = sc.cliff(by["leave"], by["hier"])
        row["delta open vs leave"] = sc.cliff(by["open"], by["leave"])
        rows.append(row)
    rows.sort(
        key=lambda r: (
            -abs(r["delta leave vs calm"])
            if r["delta leave vs calm"] == r["delta leave vs calm"]
            else 0
        )
    )
    tag = "" if given.lo == 0 and given.hi == math.inf else f"_rr{given.lo:g}-{given.hi:g}"
    _write(f"precursors{tag}.csv", rows)
    for r in rows[:20]:
        print(
            f"{r['number']:<30} leave {r['median drift leave']:+.2f}"
            f" hier {r['median drift hier']:+.2f} stay {r['median drift stay']:+.2f}"
            f"  delta vs calm {r['delta leave vs calm']:+.2f}"
        )


def cmd_separate(given):
    """Write `separation*.csv`: the one-sided threshold of each number, turn by turn."""
    runs = sc.load()
    cols, names = sc.library(runs, given.lo, given.hi, given.space)
    rows = sc.screen_separation(cols, names, given.q)
    counts = {c: sum(1 for k in cols if k[0] == c) for c in sc.CLASSES}
    print("starts:", counts, "library:", len(names), "x 2 signs =", len(rows))

    def key(r):
        g = sc._grade(r, "held")
        return g if g == g else -1

    rows.sort(key=lambda r: -key(r))
    _write(f"separation{_tag(given)}.csv", rows)
    for r in rows[:25]:
        print(
            f"{r['number']:<30} leak held {r['leak held']:.3f}"
            f"  recall held stay {r['recall stay held']:.2f} hier {r['recall hier held']:.2f}"
            f" closed {r['recall closed all']:.2f} open {r['recall open all']:.2f}"
        )


def cmd_starts(_):
    """One row per start: its class, how many turns the float run found, and how the run ended."""
    logs = {}
    for path in sorted((TURNS.parent).glob("run*.log")):
        for line in path.read_text().splitlines():
            parts = line.split()
            if len(parts) == 7 and parts[0] in sc.CLASSES:
                logs[(parts[0], parts[1])] = parts
    rows = []
    for path in sorted(TURNS.glob("*.csv.gz")):
        cls, ident = path.name[: -len(".csv.gz")].split("_", 1)
        kinds = {"A": 0, "P": 0}
        with gzip.open(path, "rt", newline="") as file:
            for row in csv.DictReader(file):
                kinds[row["kind"]] += 1
        runs = sc.load_one(path)
        got = logs.get((cls, ident))
        rows.append(
            {
                "class": cls,
                "start": ident,
                "far turns": kinds["A"],
                "pair turns kept": kinds["P"],
                "ended": got[3] if got else "time",
                "energy drift": float(got[4]) if got else math.nan,
                "motion run": float(got[5]) if got else math.nan,
                "W": float(got[6]) if got else math.nan,
                "planar": "" if not runs else ("yes" if sc.is_planar(runs) else "no"),
            }
        )
    _write("starts.csv", rows)
    for cls in sc.CLASSES:
        mine = [r for r in rows if r["class"] == cls]
        used = [r for r in mine if r["far turns"] >= sc.MIN_TURNS]
        print(
            cls,
            len(mine),
            "starts,",
            len(used),
            "with at least",
            sc.MIN_TURNS,
            "far turns,",
            sum(r["far turns"] for r in mine),
            "far turns",
        )


# --- The exact judge, where the harness of `what_could_be_kept_map.py` has the numbers. ---

KEPT = HERE / "data" / "what_could_be_kept"


def _turns(name):
    """The rows of `what_could_be_kept/<name>.csv` as {key: (least, most)} with exact fractions."""
    out = []
    with (KEPT / f"{name}.csv").open(newline="") as file:
        for row in csv.DictReader(file):
            turn = {"after": Fraction(row["after"]), "before": Fraction(row["before"])}
            for key in ("R", "r", "u", "v"):
                turn[key] = (Fraction(row[f"{key} least"]), Fraction(row[f"{key} most"]))
            out.append(turn)
    return out


def _quot(a, b):
    ends = [x / y for x in a for y in b]
    return min(ends), max(ends)


def _prod(a, b):
    ends = [x * y for x in a for y in b]
    return min(ends), max(ends)


# The numbers of the library that the harness bounds: functions of u, v, R and r of a turn, as
# intervals. R is at the turn, and r is the least and most over its window.
EXACT = {
    "u": lambda t: t["u"],
    "v": lambda t: t["v"],
    "R": lambda t: t["R"],
    "r": lambda t: t["r"],
    "R / r": lambda t: _quot(t["R"], t["r"]),
    "u R / r": lambda t: _prod(t["u"], _quot(t["R"], t["r"])),
    "u / (1 + v)": lambda t: (
        _quot(t["u"], (t["v"][0] + 1, t["v"][1] + 1)) if t["v"][0] > -1 else None
    ),
}
LEAVERS_EXACT = ("1334", "1400", "1777")  # `any_start` says, final, that one body of each leaves


def exact_judgement():
    """For each number g and sign: is every J = {g >= c} that holds all turns of `mirror` refuted?

    A J that holds each of the mirror's turns has c at most the least of the `most` bounds of g
    there. If a turn of a start that leaves has its `least` bound of g at or above that, the turn is
    in every such J, and J holds a turn of a start that leaves: it is refuted. All in fractions.
    """
    mirror = _turns("mirror")
    out = []
    for name, f in EXACT.items():
        for sign in (1, -1):

            def g(t, f=f, sign=sign):
                got = f(t)
                if got is None:
                    return None
                return got if sign == 1 else (-got[1], -got[0])

            bounds = [g(t) for t in mirror]
            if any(b is None for b in bounds):
                continue
            ceiling = min(b[1] for b in bounds)
            witness = None
            for leaver in LEAVERS_EXACT:
                for k, t in enumerate(_turns(leaver)):
                    b = g(t)
                    if b is not None and b[0] >= ceiling and witness is None:
                        witness = (leaver, k, float(t["after"]))
            out.append(
                {
                    "number": ("" if sign == 1 else "-") + name,
                    "least c over mirror turns, at most": float(ceiling),
                    "start that leaves": witness[0] if witness else "",
                    "turn": witness[1] if witness else "",
                    "at s": witness[2] if witness else "",
                    "refuted": "yes" if witness else "no",
                }
            )
    return out


def cmd_harness(_):
    """Write `exact_judgement.csv`: the numbers that the harness bounds, judged on its rows."""
    rows = exact_judgement()
    _write("exact_judgement.csv", rows)
    for r in rows:
        print(r)


BASELINE = ("R_over_r", "tidal", "tidal_eff", "hill_ratio", "R", "r_pair", "u_near", "L_in")
# Numbers that are Kepler elements, or built from them: the `hier` controls were drawn from a range
# of those (a_out / a_in from 4 to 12, e < 0.4, and the stability rule of Mardling and Aarseth),
# so these separate them by how they were made.
DESIGNED = [
    "a_in",
    "a_out",
    "inv_a_in",
    "inv_a_out",
    "e_in",
    "e_out",
    "e_in_sq",
    "e_out_sq",
    "one_m_e2_in",
    "one_m_e2_out",
    "a_ratio",
    "peri_in",
    "apo_out_peri",
    "mardling_ratio",
    "R_over_a_in",
    "R_over_peri_in",
    "Lam_in",
    "Lam_out",
    "Lam_sum",
    "Lam_ratio",
    "act_in_rad",
    "act_out_rad",
    "act_rad_sum",
]


def _designed(name):
    return any(
        w in DESIGNED for w in name.replace("-", " ").replace("/", " ").replace("log", " ").split()
    )


def cmd_survivors(given):
    """Rows of every number that passes the rule, for each subset of starts and each q."""
    out = []
    nulls = {}
    for space in ("any", "planar", "space"):
        runs = sc.load()
        cols, names = sc.library(runs, 0.0, math.inf, space)
        keys = list(cols)
        base = {}
        for q in (1.0, 0.95):
            rows = sc.screen_separation(cols, names, q)
            for r in rows:
                r["grade fit"], r["grade held"] = sc._grade(r, "fit"), sc._grade(r, "held")
            base[q] = max(
                (
                    r["grade held"]
                    for r in rows
                    if r["number"].lstrip("-") in BASELINE
                    and r["leak held"] <= 0.05
                    and r["grade held"] == r["grade held"]
                ),
                default=0.0,
            )
            for r in rows:
                if (
                    r["grade held"] == r["grade held"]
                    and r["leak held"] <= 0.05
                    and r["grade held"] >= 0.5
                ):
                    leavers = [k for k in keys if k[0] in sc.LEAVERS]
                    sign = -1 if r["number"].startswith("-") else 1
                    n = r["number"].lstrip("-")
                    above = sum(1 for k in leavers if any(sign * v > r["c"] for v in cols[k][n]))
                    out.append(
                        {
                            "subset": space,
                            "q": q,
                            "number": r["number"],
                            "c": r["c"],
                            "leak held": r["leak held"],
                            "grade fit": r["grade fit"],
                            "grade held": r["grade held"],
                            "best coupling number, held grade": base[q],
                            "stay starts": r["n stay all"],
                            "hier starts": r["n hier all"],
                            "recall stay all": r["recall stay all"],
                            "recall hier all": r["recall hier all"],
                            "recall closed all": r["recall closed all"],
                            "recall open all": r["recall open all"],
                            "open starts whole in J": r["whole open all"],
                            "leavers with a turn in J": above,
                            "leavers": len(leavers),
                            "made by the controls": "yes" if _designed(r["number"]) else "no",
                        }
                    )
            print(
                space,
                q,
                "numbers:",
                len(rows),
                "starts:",
                {c: sum(1 for k in keys if k[0] == c) for c in sc.CLASSES},
                "coupling baseline:",
                round(base[q], 2),
                flush=True,
            )
        small = sc.load(cap=60)
        cols2, names2 = sc.library(small, 0.0, math.inf, space)
        keys2 = list(cols2)
        labs = sc.labels_with_nulls(keys2, given.nulls)
        best = []
        for lab in labs[1:]:
            top = -1.0
            for n in names2:
                for sign in (1, -1):
                    seqs = {
                        k: [sign * v for v in c[n]]
                        for k, c in cols2.items()
                        if not any(v != v for v in c[n])
                    }
                    got = sc.separate(seqs, lab, 0.95)
                    if got:
                        g = sc._grade(got, "fit")
                        if g == g and got["leak fit"] <= 0.05:
                            top = max(top, g)
            best.append(top)
        nulls[space] = best
        print(
            space,
            "best fit grade of a single number under shuffled labels:",
            [round(x, 2) for x in best],
            flush=True,
        )
    out.sort(key=lambda r: (r["subset"], -r["q"], -r["grade held"]))
    _write("survivors.csv", out)
    _write(
        "shuffled_labels.csv",
        [
            {"subset": k, "shuffle": i, "best fit grade": v}
            for k, vs in nulls.items()
            for i, v in enumerate(vs)
        ],
    )
    print(len(out), "rows")


DRIFTING = ("L_in", "e_in", "a_in", "u_near", "L_out", "mardling_ratio", "R_over_r")


def cmd_drift(given):
    """For each start with many turns: how far each number went, and how steadily.

    `net` is the mean of the last tenth of the turns over the mean of the first tenth, minus 1.
    `steady` is the share of the trip-to-trip changes with the sign of the net change: near 1 for a
    number that goes one way and near 1/2 for one that wobbles. A start whose pair spin L_in
    goes down
    steadily is losing the spin that holds the third, one trip at a time.
    """
    runs = sc.load(cap=5000)
    rows = []
    for (cls, ident), rr in runs.items():
        if len(rr) < given.turns:
            continue
        k = max(3, len(rr) // 10)
        row = {"class": cls, "start": ident, "far turns": len(rr), "to time": rr[-1]["t"]}
        for n in DRIFTING:
            xs = [r[n] for r in rr]
            if any(v != v for v in xs):
                row[f"net {n}"] = row[f"steady {n}"] = math.nan
                continue
            a, b = sum(xs[:k]) / k, sum(xs[-k:]) / k
            net = (b - a) / abs(a) if a else math.nan
            sign = 1 if b >= a else -1
            diffs = [y - x for x, y in pairwise(xs)]
            row[f"net {n}"] = net
            row[f"steady {n}"] = sum(sign * d > 0 for d in diffs) / len(diffs)
        rows.append(row)
    rows.sort(key=lambda r: (r["class"], r["start"]))
    _write("drift.csv", rows)
    for r in rows:
        if (
            r["class"] in ("open", "hier", "closed")
            and r["steady L_in"] == r["steady L_in"]
            and r["steady L_in"] > 0.8
            and abs(r["net L_in"]) > 0.2
        ):
            print(
                r["class"],
                r["start"],
                r["far turns"],
                f"net L_in {r['net L_in']:+.2f} steady {r['steady L_in']:.2f}"
                f" net e_in {r['net e_in']:+.2f}",
            )


def cmd_library(_):
    """List the library: each number, and whether it is a base number, a log, or a ratio."""
    runs = sc.load(cap=8)
    _, names = sc.library(runs, 0.0, math.inf, "any")
    rows = [
        {"number": n, "kind": "log" if n.startswith("log ") else "ratio" if " / " in n else "base"}
        for n in names
    ]
    _write("library.csv", rows)
    kinds = {k: sum(1 for r in rows if r["kind"] == k) for k in ("base", "log", "ratio")}
    print("library:", len(rows), kinds)


HIERARCHY = (
    3.368  # the highest a_out (1 - e_out) / a_in over all turns of the fit starts that leave
)


def cmd_witness(given):
    """Starts that have at least `turns` far turns, all inside J = {a_out (1 - e_out) / a_in >= c}.

    These are the starts for which J holds so far. The row says how the float run ended. A start
    that ends in a hit or in leaving with every turn in J would refute J as a set that the motion
    carries and that rules out a hit: J holds at its last turn and no next turn is in J. Float only.
    """
    runs = sc.load(cap=5000)
    starts = {(r["class"], r["start"]): r for r in csv.DictReader((DATA / "starts.csv").open())}
    rows = []
    for (cls, ident), rr in runs.items():
        if len(rr) < given.turns or any(r["mardling_ratio"] != r["mardling_ratio"] for r in rr):
            continue
        inside = sum(r["mardling_ratio"] > HIERARCHY for r in rr)
        if inside < len(rr):
            continue
        st = starts[(cls, ident)]
        rows.append(
            {
                "class": cls,
                "start": ident,
                "far turns": len(rr),
                "ratio least": min(r["mardling_ratio"] for r in rr),
                "ratio most": max(r["mardling_ratio"] for r in rr),
                "L_in first": rr[0]["L_in"],
                "L_in last": rr[-1]["L_in"],
                "e_in first": rr[0]["e_in"],
                "e_in last": rr[-1]["e_in"],
                "R / r least": min(r["R_over_r"] for r in rr),
                "to time": rr[-1]["t"],
                "run ended": st["ended"],
                "planar": st["planar"],
            }
        )
    rows.sort(key=lambda r: (r["class"], r["run ended"], r["start"]))
    _write("witnesses.csv", rows)
    ends = {}
    for r in rows:
        ends[(r["class"], r["run ended"])] = ends.get((r["class"], r["run ended"]), 0) + 1
    print(len(rows), "starts with all turns in J:", ends)


def _tag(given):
    tag = "" if given.lo == 0 and given.hi == math.inf else f"_rr{given.lo:g}-{given.hi:g}"
    tag += "" if given.space == "any" else f"_{given.space}"
    return tag + ("" if given.q == 1.0 else f"_q{given.q:g}")


def cmd_combine(given):
    """Write `pairs*.csv`: mixes of two numbers at 20 angles, judged as the singles are."""
    runs = sc.load(cap=60)
    cols, names = sc.library(runs, given.lo, given.hi, given.space)
    tab = sc.table(cols, names)
    rows = sc.screen_separation(cols, names, given.q)
    best = {}
    for r in rows:
        v = sc._grade(r, "fit")
        n = r["number"].lstrip("-")
        if v == v and (n not in best or v > best[n]):
            best[n] = v
    top = sorted(best, key=lambda n: -best[n])[: given.top]
    z = sc.standardise(cols, top, tab)
    keys = list(cols)
    labels = sc.labels_with_nulls(keys, given.nulls)
    found = sc.search_pairs(z, keys, top, given.jobs, labels, given.q)
    found.sort(key=lambda o: -(o["fit"] if o["fit"] == o["fit"] else -9))
    nulls = [
        max((o["null"][i] for o in found if o["null"][i] == o["null"][i]), default=math.nan)
        for i in range(given.nulls)
    ]
    print("starts:", {c: sum(1 for k in keys if k[0] == c) for c in sc.CLASSES})
    print(
        "mixes searched:",
        len(found),
        " best fit grade under shuffled labels:",
        [round(x, 2) for x in nulls],
    )
    out = []
    for o in found[:300]:
        (a, wa), (b, wb) = o["weights"]
        out.append(
            {
                "number 1": a,
                "weight 1": wa,
                "number 2": b,
                "weight 2": wb,
                "grade fit": o["fit"],
                "grade held": o["held"],
                "leak held": o["leak"],
                **{
                    f"n {c} all": o["got"][f"n {c} all"] for c in ("stay", "hier", "closed", "open")
                },
                **{
                    f"recall {c} all": o["got"][f"recall {c} all"]
                    for c in ("stay", "hier", "closed", "open")
                },
            }
        )
    _write(f"pairs{_tag(given)}.csv", out)
    for r in out[:15]:
        print(
            f"{r['weight 1']:+.2f} {r['number 1']:<22}{r['weight 2']:+.2f} {r['number 2']:<22}"
            f"fit {r['grade fit']:.2f} held {r['grade held']:.2f} leak {r['leak held']:.3f} "
            f"stay {r['recall stay all']:.2f} hier {r['recall hier all']:.2f}"
            f" closed {r['recall closed all']:.2f} open {r['recall open all']:.2f}"
        )


def cmd_all(given):
    """Every table, in order. The float runs have to be there already (`run`)."""
    from types import SimpleNamespace as NS

    inf = math.inf
    for old in DATA.glob("*.csv"):
        old.unlink()
    cmd_starts(None)
    cmd_library(None)
    cmd_score(NS(lo=0.0, hi=inf, space="any"))
    for space in ("any", "planar", "space"):
        for q in (1.0, 0.95):
            cmd_separate(NS(lo=0.0, hi=inf, q=q, space=space))
        cmd_combine(NS(lo=0.0, hi=inf, space=space, q=0.95, top=30, nulls=4, jobs=given.jobs))
    cmd_precursor(NS(lo=0.0, hi=inf, window=40, space="any"))
    cmd_survivors(NS(nulls=6))
    cmd_harness(None)
    cmd_drift(NS(turns=20))
    cmd_witness(NS(turns=10))


def main():
    """Read the command and run it."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("plan").set_defaults(fn=cmd_plan)
    p = sub.add_parser("run")
    p.add_argument("--jobs", type=int, default=16)
    p.add_argument("--only")
    p.set_defaults(fn=cmd_run)
    p = sub.add_parser("score")
    p.add_argument("--space", default="any", choices=["any", "planar", "space"])
    p.add_argument("--lo", type=float, default=0.0, help="keep turns with R / r at least this")
    p.add_argument("--hi", type=float, default=math.inf, help="and below this")
    p.set_defaults(fn=cmd_score)
    p = sub.add_parser("all")
    p.add_argument("--jobs", type=int, default=8)
    p.set_defaults(fn=cmd_all)
    sub.add_parser("starts").set_defaults(fn=cmd_starts)
    sub.add_parser("harness").set_defaults(fn=cmd_harness)
    p = sub.add_parser("witness")
    p.add_argument("--turns", type=int, default=10)
    p.set_defaults(fn=cmd_witness)
    sub.add_parser("library").set_defaults(fn=cmd_library)
    p = sub.add_parser("drift")
    p.add_argument("--turns", type=int, default=20)
    p.set_defaults(fn=cmd_drift)
    p = sub.add_parser("survivors")
    p.add_argument("--nulls", type=int, default=6)
    p.set_defaults(fn=cmd_survivors)
    p = sub.add_parser("separate")
    p.add_argument("--q", type=float, default=1.0, help="share of leaver turns below c")
    p.add_argument("--space", default="any", choices=["any", "planar", "space"])
    p.add_argument("--lo", type=float, default=0.0)
    p.add_argument("--hi", type=float, default=math.inf)
    p.set_defaults(fn=cmd_separate)
    p = sub.add_parser("precursor")
    p.add_argument("--space", default="any", choices=["any", "planar", "space"])
    p.add_argument("--window", type=int, default=40)
    p.add_argument("--lo", type=float, default=0.0)
    p.add_argument("--hi", type=float, default=math.inf)
    p.set_defaults(fn=cmd_precursor)
    p = sub.add_parser("combine")
    p.add_argument("--space", default="any", choices=["any", "planar", "space"])
    p.add_argument("--q", type=float, default=0.95)
    p.add_argument("--lo", type=float, default=0.0)
    p.add_argument("--hi", type=float, default=math.inf)
    p.add_argument("--top", type=int, default=40)
    p.add_argument("--nulls", type=int, default=8)
    p.add_argument("--jobs", type=int, default=8)
    p.set_defaults(fn=cmd_combine)
    given = parser.parse_args()
    given.fn(given)


if __name__ == "__main__":
    sys.exit(main())
