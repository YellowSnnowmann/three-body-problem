"""The 23 starts of the case "three spins", with their exact numbers, for `b_spins.totum.py`.

A start is in this case if `data/what_staying_needs.csv` says that "what is left" for it is
"three spins": no pair is held by Hill's test, and each of the three pairs has a spin above the
bound below which it can let a third body go far. Everything here is exact, as fractions, or an
interval of fractions that holds the true number (`what_could_be_kept_map._Iv`, rounded outward).
Floats are only used by `guess_the_drift`, which says so, and by the printing.

Units: G = 1, as in `any_start_map.draw`. For the pair without body k, with bodies i and j:

    n   = m_i m_j / (m_i + m_j)           the reduced mass of the pair
    s^2 = n^2 |r x v|^2                   its spin, squared, from its own relative place and speed
    s*^2 = n (m_i m_j)^2 / (2 W)          the spin below which the third can leave (W = -E)
    v   = s^2 / s*^2 - 1                  above 0 for each pair, at x0, in this case
    mu  = m_k (m_i + m_j) / M             the reduced mass of the far body about the pair

`R*` is what the total spin L can promise: see `reach_of_the_total_spin`.

Run it from the repository root to print the tables of the note:

    uv run python examples/three_bodies/b_spins_map.py            # the 23 starts
    uv run python examples/three_bodies/b_spins_map.py --turns    # what the runs say of each
    uv run python examples/three_bodies/b_spins_map.py --guess    # the worst-case drift, in floats
"""

import argparse
import csv
import itertools
import math
from fractions import Fraction
from pathlib import Path

import any_start_map
import what_could_be_kept_map as kept

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
PAIRS = ((0, 1), (0, 2), (1, 2))
# Beyond S1 = max(8 rho, 2 C / K), with rho = 2 rho0 (`fact_what_is_left`), a turn has R >= 16 rho0.
LEAST_SIZE = 16


def _read(name):
    with (DATA / name).open(newline="") as file:
        return list(csv.DictReader(file))


def numbers():
    """The starts whose "what is left" is "three spins", in the order of the table."""
    return [
        int(row["number"])
        for row in _read("what_staying_needs.csv")
        if row["what is left"] == "three spins"
    ]


def fates():
    """What the longest runs found of each start: `leaves`, `hit`, `late`, or `waiting`."""
    return {int(row["number"]): row["answer"] for row in _read("any_start_longer.csv")}


def _kam():
    return {int(row["number"]): row for row in _read("kam_for_the_195.csv")}


def _cross_square(a, b):
    """|a x b|^2 of two exact vectors, in one, two, or three directions."""
    return (
        sum(x * x for x in a) * sum(y * y for y in b)
        - sum(x * y for x, y in zip(a, b, strict=True)) ** 2
    )


def _pad(vector):
    return [*vector, *([Fraction(0)] * (3 - len(vector)))]


def _cross(a, b):
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


def total_spin_squared(rows):
    """|L|^2 about the common centre, exactly. L is the sum of m (x - X) x (v - V)."""
    masses = [Fraction(m) for m, _, _ in rows]
    total = sum(masses)
    places = [_pad([Fraction(c) for c in x]) for _, x, _ in rows]
    speeds = [_pad([Fraction(c) for c in v]) for _, _, v in rows]
    centre = [sum(m * x[c] for m, x in zip(masses, places, strict=True)) / total for c in range(3)]
    drift = [sum(m * v[c] for m, v in zip(masses, speeds, strict=True)) / total for c in range(3)]
    spin = [Fraction(0)] * 3
    for m, x, v in zip(masses, places, speeds, strict=True):
        part = _cross(
            [a - b for a, b in zip(x, centre, strict=True)],
            [m * (a - b) for a, b in zip(v, drift, strict=True)],
        )
        spin = [s + p for s, p in zip(spin, part, strict=True)]
    return sum(s * s for s in spin)


def the_start(number):
    """Everything exact about one start of the case, for the program and for the tables."""
    rows = any_start_map.draw("litmas", number)
    masses = [Fraction(m) for m, _, _ in rows]
    total = sum(masses)
    energy = kept.energy(rows)  # An interval; E < 0 for each of these starts.
    lost = -energy
    products = sum(masses[i] * masses[j] for i, j in PAIRS)
    pairs = []
    for k in range(3):
        i, j = (q for q in range(3) if q != k)
        both = masses[i] * masses[j]
        n = both / (masses[i] + masses[j])
        way = [Fraction(b) - Fraction(a) for a, b in zip(rows[i][1], rows[j][1], strict=True)]
        pace = [Fraction(b) - Fraction(a) for a, b in zip(rows[i][2], rows[j][2], strict=True)]
        spin2 = n * n * _cross_square(way, pace)
        floor2 = n * both**2 / (2 * lost.hi)  # A lower bound of s*^2, as W is at most lost.hi.
        floor2_most = n * both**2 / (2 * lost.lo)
        pairs.append(
            {
                "far": k,
                "n": n,
                "strength": both,
                "spin2": spin2,
                "bound2": kept._Iv(floor2, floor2_most),
                "v": kept._Iv(spin2) / kept._Iv(floor2, floor2_most) - 1,
                "mu": masses[k] * (masses[i] + masses[j]) / total,
            }
        )
    return {
        "number": number,
        "rows": rows,
        "masses": masses,
        "total": total,
        "directions": len(rows[0][1]),
        "energy": energy,
        "lost": lost,
        "rho0": kept._Iv(products) / lost,
        "L2": total_spin_squared(rows),
        "pairs": pairs,
    }


def reach_of_the_total_spin(start, k):
    """An upper bound of R* for the pair without body k: the size to which the total spin L keeps
    that pair's spin above its bound, as a fraction, from the identity s = L - l.

    L is the total spin about the centre, and l = mu R x R' the spin of the far body about the
    pair's middle, so the pair has s = |L - l| >= |L| - |l|. At a turn, R' is across R and the
    far body's motion is T = mu R'^2 / 2 <= mu G M / (4 R) (`a_far_body_has_little_motion_at_a_turn`
    of `leaves_a_and_c`, beyond S1 only), so |l|^2 = 2 mu R^2 T <= mu^2 G M R / 2. The pair is above
    its bound (v >= 0) if |L| - mu sqrt(G M R / 2) >= s*. That holds for R <= R* = 2 (|L| - s*)^2 /
    (mu^2 G M), and for no R above it. G = 1, M = the sum of the masses. The upper bound of R* is
    made from an upper bound of |L| and a lower bound of s*, so it is on the safe side.
    """
    pair = start["pairs"][k]
    big = kept._Iv(start["L2"]).root().hi
    least = kept._Iv(pair["bound2"].lo).root().lo
    gap = max(big - least, Fraction(0))
    return 2 * gap * gap / (pair["mu"] ** 2 * start["total"])


# --- What the runs of `what_could_be_kept_map.py` saw. ---


def _fraction(text):
    return Fraction(text)


def turns(number):
    """The rows of one start's run, as bounds of fractions. [] if no run.

    Note 8's runs are in `data/what_could_be_kept/`. The runs made for this file are kept apart in
    `data/b_spins/`, as `what_could_be_kept.totum.py` reads every file of the first folder.
    """
    path = DATA / "what_could_be_kept" / f"{number}.csv"
    if not path.exists():
        path = DATA / "b_spins" / f"{number}.csv"
    if not path.exists():
        return []
    found = []
    with path.open(newline="") as file:
        for row in csv.DictReader(file):
            turn = {
                "after": _fraction(row["after"]),
                "before": _fraction(row["before"]),
                "pair": row["pair"],
                "far": int(row["far"]),
            }
            for name in ("R", "r", "u", "v"):
                turn[name] = (_fraction(row[f"{name} least"]), _fraction(row[f"{name} most"]))
            found.append(turn)
    return found


def what_the_run_saw(number, start=None):
    """The count of turns, handovers of the far body, and where the spin floor was lost.

    `lost` is the first turn at which v < 0 surely, which is a pair below the bound s*, with the
    numbers of that turn. `beyond s1` is the turns whose R is surely at least 16 rho0, where B
    asks anything of the spin at all.
    """
    rows = turns(number)
    if not rows:
        return None
    start = start or the_start(number)
    least = LEAST_SIZE * start["rho0"].hi
    lost = next((q for q, row in enumerate(rows) if row["v"][1] < 0), None)
    return {
        "turns": len(rows),
        "until": rows[-1]["before"],
        "handovers": sum(1 for a, b in itertools.pairwise(rows) if a["pair"] != b["pair"]),
        "above": sum(1 for row in rows if row["v"][0] > 0),
        "below": sum(1 for row in rows if row["v"][1] < 0),
        "beyond s1": sum(1 for row in rows if row["R"][0] >= least),
        "widest R": max(row["R"][1] for row in rows),
        "lost": None if lost is None else {"trip": lost, **rows[lost]},
    }


def guess_the_drift(number):
    """In floats, to guess: the worst-case bound of `a_trip_moves_a_pair_spin_by_at_most` on each
    trip, against the change that the run saw, and how many trips that bound would carry.

    The trip's width and distances are taken from the two turns at its ends, which is a guess, as
    the third may come nearer between them. Where the bound is below the change that was seen, the
    guess was too narrow: that is counted too.
    """
    rows = turns(number)
    start = the_start(number)
    lost = float(start["lost"].hi)
    spent = 0.0
    carried = None
    seen = []
    for q, (a, b) in enumerate(itertools.pairwise(rows)):
        if a["pair"] != b["pair"]:
            continue
        k = a["far"]
        pair = start["pairs"][k]
        star = math.sqrt(float(pair["strength"]) ** 2 * float(pair["n"]) / (2 * lost))
        width = max(float(a["r"][1]), float(b["r"][1]))
        near = min(float(a["R"][0]), float(b["R"][0])) - width / 2
        span = float(b["after"] - a["after"])
        mass = float(start["masses"][k])
        bound = 2 * mass * float(pair["n"]) * width**2 * span / near**3 if near > 0 else math.inf
        spin = [
            star * math.sqrt(max(0.0, 1 + float(x)))
            for x in (a["v"][0], a["v"][1], b["v"][0], b["v"][1])
        ]
        change = abs((spin[2] + spin[3]) / 2 - (spin[0] + spin[1]) / 2)
        seen.append((bound, change))
        spent += bound
        margin = star * (math.sqrt(1 + max(float(rows[0]["v"][0]), 0.0)) - 1)
        if carried is None and spent > margin:
            carried = q + 1
    if not seen:
        return None
    ratios = sorted(bound / max(change, 1e-12) for bound, change in seen)
    return {
        "trips": len(seen),
        "carried": carried,
        "median ratio": ratios[len(ratios) // 2],
        "too narrow": sum(1 for bound, change in seen if bound < change),
    }


def _float(x):
    return float(x)


def _line(seen):
    """One line for `what_the_run_saw`, in floats, to print."""
    if seen is None:
        return "no run"
    text = (
        f"{seen['turns']} turns to {_float(seen['until']):.0f} s, {seen['handovers']} handovers,"
        f" v>0 at {seen['above']}, v<0 at {seen['below']}, beyond S1 at {seen['beyond s1']}"
    )
    lost = seen["lost"]
    if lost is not None:
        text += (
            f"; first v<0: trip {lost['trip']} at {_float(lost['after']):.1f} s,"
            f" pair {lost['pair']}, R {_float(lost['R'][0]):.2f},"
            f" v in [{_float(lost['v'][0]):.4f}, {_float(lost['v'][1]):.4f}]"
        )
    return text


def main():
    """Print the tables of the note."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--turns", action="store_true")
    parser.add_argument("--guess", action="store_true")
    given = parser.parse_args()
    answers, kam = fates(), _kam()
    for number in numbers():
        start = the_start(number)
        fate = answers.get(number, "?")
        shape = "planar" if start["directions"] == 2 else "space"
        kind = "nested" if kam[number]["class"] == "nested" else "not nested"
        seen = [f"{_float(p['v'].lo):9.3f}" for p in start["pairs"]]
        reach = [f"{_float(reach_of_the_total_spin(start, k)):5.2f}" for k in range(3)]
        print(
            f"{number:5} {fate:7} {shape:6} {kind:10} m="
            + ",".join(str(m) for m in start["masses"]),
            "v=" + " ".join(seen),
            "R*=" + " ".join(reach),
            f"16rho0={_float(LEAST_SIZE * start['rho0'].lo):.1f}",
        )
        if given.turns:
            seen_run = what_the_run_saw(number, start)
            print("      ", _line(seen_run))
        if given.guess and turns(number):
            print("      ", guess_the_drift(number))


if __name__ == "__main__":
    main()
