"""Secular quantities as the number j of Leaf B: what they are, how far the true motion keeps them.

Leaf B of `the_end_state.chem.py` asks for a number j, or a set J, that the motion carries from
each turn of the far body to the next, with j >= e at the first turn and C giving the margin. In a
hierarchical triple, an inner pair i, j and a far body k, the motion averaged over both Kepler
orbits keeps more than the full motion does. This file asks which of those could be j. **It shows
no start to stay.** It measures, proves what an averaged j would give, and says what is missing.

**The quantities** (G = 1; `j_secular_map.py` has the formulas, in its docstring). For the
pairing (i, j | k): the Kepler energies E_in and E_out of the pair and of k about the pair's
middle, and a_in, a_out (a Kepler action is kept exactly when its a is); the eccentricities; the
Kozai constant K = sqrt(1 - e_in^2) cos i; the quadrupole averaged energy Q; the octupole parameter
eps = (a_in / a_out) e_out / (1 - e_out^2) |mi - mj| / (mi + mj); (P_out / P_in)^2, the number of
inner orbits in one outer one, squared; and u = 1 + E_in / W with W = -E, the number of Leaf B.

**What the averaged problem keeps** (textbook, not shown here): a_in and a_out, always, as the
averaged Hamiltonian has no inner or outer mean anomaly (Delaunay; any celestial mechanics text).
At quadrupole order, double averaged (Lidov, Planet. Space Sci. 9 (1962) 719; Kozai, Astron. J. 67
(1962) 591): also Q, and K, which is also what keeps e_in in a plane, since there K^2 = 1 - e_in^2.
At octupole order (Ford, Kozinsky, Rasio, ApJ 535 (2000) 385; Naoz, arXiv:1601.07175): K is not kept
and e_in can change a lot where eps is not small; a_in and a_out still are. **I did not read these
papers in this session; the formulas are those I know, and the tests of Q and K below are what
check them against the true motion.** The rewriting of the quadrupole term through K and
e . H / |H| is mine, and is checked in `planar_quadrupole_bracket` only for a plane.

**The two things that are wrong with this for Leaf B.** (1) The numbers above are the *osculating*
ones, those of the Kepler motions that touch the true one now. The averaged ones differ by terms
that oscillate with the inner orbit, with size about (a_in / a_out)^2 or more. (2) "Kept by the
averaged problem" means kept up to a remainder, per trip, and a remainder that is the same each
trip adds up, so j falls below e after finitely many trips.
`a_drop_of_eps_every_trip_ends_the_margin` shows that, and
`a_summable_drop_keeps_the_margin_for_ever` what would make it for ever.

```text
Candidate j (at the turns)        Verdict (float runs of 195 starts, exact runs of 8)
a_in, a_out, E_in, u              kept within 10% on 20 of 25 (E_in) and 16 of 25 (u) of the
                                  starts of tier 2 or 3; REFUTED within 10% for u on 89, 101, 341,
                                  707, 1185, 1206, 1505, 1557, 1944 (341, 89, 101 with exact bounds)
u >= e (a floor, not a band)      not refuted: u fell under half its first value on 1 of 25
                                  (1557); no bound for any later turn
K^2 (Kozai constant)              REFUTED within 10% on 13 of 25, with no octupole to blame
                                  (eps <= 0.009 on 1641); kept to 1% on 376 and 1320
Q (quadrupole energy)             REFUTED within 10% on 17 of 25; worse than u
sum of the errors < the gap       proved as a statement (4 theorems); the bound is the open step
```
"""

import csv
import statistics
import textwrap
from collections import Counter
from fractions import Fraction
from itertools import pairwise
from pathlib import Path

from chemlean import *

_HERE = Path(__file__).resolve().parent
_DATA = _HERE / "data" / "j_secular"

_e = unknown("e", above=0)
_eps = unknown("eps", above=0)
_n = unknown("N", above=0)
_j = unknown("j")
_j0 = unknown("j0")
_t = unknown("t")
_drop = unknown("drop")
_r = unknown("r", above=0)
_tail = unknown("tail")
_tail0 = unknown("tail0", above=0)
_rho = unknown("rho", above=0)
_delta = unknown("delta", above=0)
_w = unknown("w")
_k2 = unknown("K2", above=0)
_ecc = unknown("e_in", above=0)
_e2 = unknown("e_in^2", above=0)
_flat = unknown("flat")


# --- 1. What an averaged j would give: the sum over the trips. ---


@theorem
def a_drop_of_at_most_eps_per_trip_keeps_the_margin_for_n_trips():
    """If each trip lowers j by at most eps, and j0 >= e + N eps, then j >= e + (N - n) eps at
    trip n, so j >= e for n <= N, for every n.

    `each` is the bound on one trip and is assumed of every trip: it is what an averaging theorem
    would have to give, and it is not shown here. The count t = N - n is a state, as a number that
    goes down by 1 at each trip.
    """
    with given(_j0 >= _e + _n * _eps):
        return repeats(
            [(_j, _j + _drop), (_t, _t - 1)],
            start=[(_j, _j0), (_t, _n)],
            keeps=[_j >= _e + _t * _eps],
            new=[_drop],
            each=[_drop >= -_eps],
        )


@theorem
def a_summable_drop_keeps_the_margin_for_ever():
    """If trip n lowers j by at most (1 - r) tail_n, with tail_(n+1) = r tail_n, 0 < r < 1, and
    j0 >= e + tail_0, then j >= e + tail_n >= e at every trip n.

    The drops (1 - r) tail_0 r^n add to tail_0, so this is "the sum of the drops is below j0 - e"
    for a geometric error. Any summable sequence has a tail that does the same, but the prover
    shows this one.
    """
    with given(_r < 1, _j0 >= _e + _tail0):
        return repeats(
            [(_j, _j + _drop), (_tail, _r * _tail)],
            start=[(_j, _j0), (_tail, _tail0)],
            keeps=[_j >= _e + _tail, _tail >= 0 * _tail],
            new=[_drop],
            each=[_drop >= -(1 - _r) * _tail],
        )


@theorem
def a_drop_of_eps_every_trip_ends_the_margin():
    """A bound of eps per trip that does not shrink lets j fall below e: j0 - n eps < e for
    n = (j0 - e) / eps + 1.

    The sequence j0 - n eps obeys "each trip lowers j by at most eps" and ends below e. So no
    argument that only says "eps per trip" can give "for ever", however small eps is.
    """
    with given(_j0 >= _e):
        return show(_j0 - ((_j0 - _e) / _eps + 1) * _eps < _e)


@theorem
def a_kept_average_with_a_bounded_wobble_keeps_the_margin():
    """If j_bar >= e + delta and j >= j_bar - delta, then j >= e; and j_bar lowered by at most rho
    per trip keeps j_bar >= e + delta for N trips if j_bar0 >= e + delta + N rho.

    j_bar is the averaged number, kept up to rho per trip, and j the true one, within delta of it at
    every turn. Both bounds are assumed. They are what is missing (see the last theorem).
    """
    with given(_j0 >= _e + _delta + _n * _rho):
        kept = repeats(
            [(_j, _j + _drop), (_t, _t - 1)],
            start=[(_j, _j0), (_t, _n)],
            keeps=[_j >= _e + _delta + _t * _rho],
            new=[_drop],
            each=[_drop >= -_rho],
        )
    with given(_j0 >= _e + _delta, _w >= -_delta):
        return kept and show(_j0 + _w >= _e)


# --- 2. Two exact facts about the quantities. ---


@theorem
def a_pericentre_from_the_kozai_constant():
    """If 0 < e_in <= 1 and e_in^2 <= 1 - K^2, with K^2 <= 1, then 1 - e_in >= K^2 / 2.

    A kept a_in and a kept K^2 give an osculating inner pericentre of at least a_in K^2 / 2. That
    would feed leaf C (no hit) if the osculating orbit were the true one. It is not: the distance
    differs from it by a term of order alpha, with no explicit constant here.
    """
    with given(_ecc <= 1, _ecc * _ecc <= 1 - _k2, _k2 <= 1):
        return show(
            1 - _ecc >= _k2 / 2,
            using=[(1 - _ecc) * (1 + _ecc) >= _k2, (1 - _ecc) * 2 >= (1 - _ecc) * (1 + _ecc)],
        )


@theorem
def planar_quadrupole_bracket():
    """In a plane (K^2 = 1 - e_in^2, e . H = 0) the bracket of Q, -1 + 6 e^2 + 3 K^2 - 15 (e . n)^2,
    is the textbook 2 + 3 e^2.

    That checks my rewriting of the quadrupole term by K and e . H / abs(H) for i = 0. It does not
    check it for an inclined orbit. There the numbers of `main` are the check: Q is kept where K is.
    """
    with given(_k2 == 1 - _e2, _flat == 0 * _flat):
        return show(-1 + 6 * _e2 + 3 * _k2 - 15 * _flat == 2 + 3 * _e2)


@theorem
def the_averaged_motion_leaves_a_sum_that_may_not_be_finite():
    """What is missing: a bound on |j - j_bar| and on the drift of j_bar per trip, with constants.

    A proof of B from an averaged j needs, for the start itself and for every trip n, (a) a number
    j_bar(x) with |j(x) - j_bar(x)| <= delta, one delta; (b) |j_bar at the next turn - j_bar at this
    one| <= rho_n, with the sum of the rho_n finite and below j_bar at the start minus e minus
    delta.
    Both would have to be proved from the equations of the three bodies, with explicit numbers, for
    every trip. The averaging theorems that exist (Neishtadt 1984; Nekhoroshev 1977; Arnold, Kozlov,
    Neishtadt's *Mathematical Aspects of Classical and Celestial Mechanics*, ch. 5 and 6, which I
    did not read here) give rho_n of size exp(-1 / eps), with eps the small number, for times of
    size
    exp(1 / eps) only: finitely many trips, which `settled_by` also gives. None gives the sum for
    every trip, and by `a_drop_of_eps_every_trip_ends_the_margin` none could from a constant rho.
    """
    return sorry(
        "open: explicit delta and summable rho_n for an averaged j of three bodies, from the"
        " equations, for every trip. The sums that are known are finite in time, not for ever"
    )


# --- 3. The numbers: what the true motion does to them. ---

KEYS = ("u", "E in", "a out", "K2", "Q")
LEAST_TURNS = 20
BAND = Fraction(1, 10)


def _fraction(text):
    return Fraction(text)


def table():
    """The rows of `data/j_secular/table.csv`: the bounds at the start, for the best pairing."""
    with (_DATA / "table.csv").open(newline="") as file:
        return list(csv.DictReader(file))


def tier(row):
    """How hierarchical the start is, from its bounds: 3 is the best, 0 is not nested at all.

    1: two Kepler ellipses that do not cross (`nested`). 2: also at least 10 inner orbits in an
    outer one, surely ((P_out / P_in)^2 >= 100). 3: also eps <= 1/10, so the octupole term is
    not large.
    """
    if row["class"] != "nested":
        return 0
    if _fraction(row["P2 least"]) < 100:
        return 1
    return 3 if _fraction(row["eps most"]) <= Fraction(1, 10) else 2


def is_open(row):
    """Whether two hours of `any_start` did not end this start."""
    return row["settled"] in ("late", "waiting")


def float_turns(number):
    """The turns of a float run: lists of Fractions for each key, in order of time.

    A float run is a guess, and the digits written are exactly what it printed.
    """
    path = _DATA / f"float_{number}.csv"
    if not path.exists():
        return {}
    with path.open(newline="") as file:
        rows = list(csv.DictReader(file))
    return {key: [_fraction(r[key]) for r in rows if r[key] != ""] for key in KEYS}


def relative_band(values, key="u"):
    """(most - least) / unit, and the same for the first quarter of the turns.

    The unit is what the band has to be small against: the median |value| for u, E_in, and a_out
    (u is the margin, so its own size is what counts), 1 for K^2 (it lies between 0 and 1), and the
    most |Q| for Q (its sign can change, and its median can be near 0).
    """
    if key == "K2":
        unit = Fraction(1)
    elif key == "Q":
        unit = max(abs(x) for x in values) or Fraction(1)
    else:
        unit = abs(statistics.median(values)) or Fraction(1)
    quarter = values[: max(2, len(values) // 4)]
    return (max(values) - min(values)) / unit, (max(quarter) - min(quarter)) / unit


def float_summary():
    """The float-run summary rows: number, settled, pair, turns, ending."""
    with (_DATA / "float_summary.csv").open(newline="") as file:
        return list(csv.DictReader(file))


def judged(rows):
    """For each key: how many starts with enough turns, how many keep it within BAND, and which not.

    A start keeps a key if (most - least) over its turns, in the unit of `relative_band`, is at
    most BAND = 1/10. That
    is a measure of a guess (a float run), and says nothing for a start that it was not run on.
    """
    out = {key: {"seen": 0, "kept": 0, "fails": [], "long": 0, "grows": 0} for key in KEYS}
    for row in rows:
        turns = float_turns(row["number"])
        if not turns or len(turns["u"]) < LEAST_TURNS:
            continue
        for key in KEYS:
            band, early = relative_band(turns[key], key)
            out[key]["seen"] += 1
            if len(turns["u"]) >= 4 * LEAST_TURNS:
                out[key]["long"] += 1
                out[key]["grows"] += band > 2 * early
            if band <= BAND:
                out[key]["kept"] += 1
            else:
                out[key]["fails"].append(int(row["number"]))
    return out


def classes():
    """Counts of the tiers among all the starts, and among the open ones."""
    rows = table()
    return (
        Counter(tier(r) for r in rows),
        Counter(tier(r) for r in rows if is_open(r)),
    )


def exact_turns(number):
    """The bounds of an exact run at its turns: for each key, a list of (least, most) fractions."""
    path = _DATA / f"exact_{number}.csv"
    if not path.exists():
        return {}
    with path.open(newline="") as file:
        rows = list(csv.DictReader(file))
    return {
        key: [(_fraction(r[f"{key} least"]), _fraction(r[f"{key} most"])) for r in rows]
        for key in KEYS
    }


def surely_moves(bounds):
    """The largest change between two turns that is surely there, relative to the first turn.

    For turns a and b of bounds, b surely differs from a by at least max(b.least - a.most,
    a.least - b.most) if that is above 0. This is a lower bound on a change of the true motion.
    """
    best, first = Fraction(0), abs(sum(bounds[0]) / 2) or Fraction(1)
    for a in bounds:
        for b in bounds:
            best = max(best, b[0] - a[1])
    return best / first


def hull_band(bounds):
    """(most of the mosts - least of the leasts) / |first middle|: a band that surely holds all."""
    first = abs(sum(bounds[0]) / 2) or Fraction(1)
    return (max(b[1] for b in bounds) - min(b[0] for b in bounds)) / first


def per_trip_error(bounds):
    """The most that a key surely could change in one trip: the hull of two turns in a row.

    The change from a to b is at most b.most - a.least (and at least b.least - a.most), so the
    bound on |change| is the larger of the two, in the unit of the first value.
    """
    first = abs(sum(bounds[0]) / 2) or Fraction(1)
    return max(max(abs(b[1] - a[0]), abs(b[0] - a[1])) for a, b in pairwise(bounds)) / first


def trips_that_a_constant_error_gives(bounds):
    """For u: how many trips `a_drop_of_at_most_eps_per_trip` guarantees, from the exact bounds.

    j0 is the least u at the first turn, e = j0 / 2, and eps is `per_trip_error` of u in its own
    unit: N = floor((j0 - e) / eps). The bound is crude, as it takes the worst of each trip.
    """
    j0 = bounds[0][0]
    eps = per_trip_error(bounds) * abs(sum(bounds[0]) / 2)
    return (j0 / 2) // eps if eps else None


def tidal_scale(row):
    """(mk / Min) (a_in / a_out)^3, at the start: the size that the short-period wobble of E_in has.

    The pull of the far body on the pair, over the pair's own pull, at the farthest: the least that
    one expects E_in to move in one inner orbit, relative to E_in. `alpha` is taken at its most.
    """
    masses = [Fraction(x) for x in row["masses"].split()]
    i, j = int(row["pair"][0]), int(row["pair"][1])
    far = masses[3 - i - j]
    alpha = _fraction(row["a in most"]) / _fraction(row["a out least"])
    return far / (masses[i] + masses[j]) * alpha**3


def wobble_against_scale(rows):
    """For each start with enough turns that is nested: (number, band of E_in at turns, scale)."""
    found = []
    for row in rows:
        turns = float_turns(row["number"])
        if tier(row) >= 1 and turns and len(turns["u"]) >= LEAST_TURNS:
            found.append(
                (int(row["number"]), relative_band(turns["E in"], "E in")[0], tidal_scale(row))
            )
    return found


def _percent(x):
    return f"{float(100 * x):.1f}%"


def report():
    """The tiers, what the float runs say, what the exact runs say."""
    rows = table()
    every, left = classes()
    lines = [
        "hierarchy of the start (3: nested, >= 10 inner orbits per outer one, eps <= 1/10;"
        " 2: nested, >= 10, eps larger; 1: nested only; 0: not nested):",
        f"  all 195: {[every[k] for k in (3, 2, 1, 0)]}   open ({sum(left.values())}):"
        f" {[left[k] for k in (3, 2, 1, 0)]}",
    ]
    summary = {r["number"]: r for r in float_summary()}
    ends = Counter(r["ending"] for r in summary.values() if int(r["turns"]) >= LEAST_TURNS)
    lines.append(
        f"float runs: {len(summary)} starts; {sum(ends.values())} had {LEAST_TURNS} turns or more,"
        f" ending: {dict(sorted(ends.items()))}"
    )
    for label, keep in (
        ("all starts with enough turns", lambda r: True),
        ("nested and open", lambda r: tier(r) >= 1 and is_open(r)),
        ("tier 3, any fate", lambda r: tier(r) == 3),
        ("tier 2 or 3, any fate", lambda r: tier(r) >= 2),
    ):
        got = judged([r for r in rows if keep(r)])
        lines.append(f"band <= 10% at the turns, over {label}:")
        for key in KEYS:
            lines.append(
                f"  {key:>6}: {got[key]['kept']:>3} of {got[key]['seen']:>3} keep it;"
                f" band over all turns above twice that of the first quarter, in"
                f" {got[key]['grows']} of {got[key]['long']} with 80 turns or more"
                + (f"; fail: {got[key]['fails'][:12]}" if label.startswith("tier") else "")
            )
    low = [
        (int(r["number"]), min(t["u"]) / t["u"][0])
        for r in rows
        if tier(r) >= 2 and (t := float_turns(r["number"])) and len(t["u"]) >= LEAST_TURNS
    ]
    lines.append(
        f"tier 2 or 3, {len(low)} starts with enough turns: u falls to under half its first value"
        f" at some turn in {sum(1 for _, x in low if x < Fraction(1, 2))}: "
        + str([n for n, x in low if x < Fraction(1, 2)])
    )
    scaled = wobble_against_scale(rows)
    if scaled:
        ratios = sorted(band / scale for _, band, scale in scaled)
        lines.append(
            f"band of E_in over (mk / Min) (a_in / a_out)^3, {len(ratios)} nested starts:"
            f" least {float(ratios[0]):.3g}, median {float(ratios[len(ratios) // 2]):.3g},"
            f" most {float(ratios[-1]):.3g}"
        )
    for row in rows:
        turns = exact_turns(row["number"])
        if not turns:
            continue
        lines.append(
            f"exact {row['number']:>5} ({row['settled']}, tier {tier(row)}):"
            f" {len(turns['u'])} turns;"
            + "".join(
                f" {k} band {_percent(hull_band(turns[k]))}"
                f" (surely moves {_percent(surely_moves(turns[k]))});"
                for k in ("u", "E in", "K2", "Q")
                if len(turns[k]) > 1
            )
            + (
                f" a constant error of the worst trip so far would give u >= e for"
                f" {trips_that_a_constant_error_gives(turns['u'])} trips"
                if len(turns["u"]) > 1
                else ""
            )
        )
    return "\n".join(lines)


# Prints:
#
#     hierarchy of the start (3: nested, >= 10 inner orbits per outer one, eps <= 1/10; 2:
#           nested, >= 10, eps larger; 1: nested only; 0: not nested):
#       all 195: [26, 16, 23, 130]   open (89): [22, 11, 12, 44]
#     float runs: 195 starts; 91 had 20 turns or more, ending: {'hit': 9, 'pair lost': 33,
#           'seconds': 26, 'time': 23}
#     band <= 10% at the turns, over all starts with enough turns:
#            u:  31 of  91 keep it; band over all turns above twice that of the first quarter,
#           in 30 of 58 with 80 turns or more
#         E in:  43 of  91 keep it; band over all turns above twice that of the first quarter,
#           in 30 of 58 with 80 turns or more
#        a out:  30 of  91 keep it; band over all turns above twice that of the first quarter,
#           in 29 of 58 with 80 turns or more
#           K2:  31 of  91 keep it; band over all turns above twice that of the first quarter,
#           in 20 of 58 with 80 turns or more
#            Q:   8 of  91 keep it; band over all turns above twice that of the first quarter,
#           in 33 of 58 with 80 turns or more
#     band <= 10% at the turns, over nested and open:
#            u:  20 of  30 keep it; band over all turns above twice that of the first quarter,
#           in 9 of 17 with 80 turns or more
#         E in:  24 of  30 keep it; band over all turns above twice that of the first quarter,
#           in 9 of 17 with 80 turns or more
#        a out:  20 of  30 keep it; band over all turns above twice that of the first quarter,
#           in 9 of 17 with 80 turns or more
#           K2:  12 of  30 keep it; band over all turns above twice that of the first quarter,
#           in 7 of 17 with 80 turns or more
#            Q:   6 of  30 keep it; band over all turns above twice that of the first quarter,
#           in 6 of 17 with 80 turns or more
#     band <= 10% at the turns, over tier 3, any fate:
#            u:  11 of  14 keep it; band over all turns above twice that of the first quarter,
#           in 1 of 4 with 80 turns or more; fail: [341, 707, 1557]
#         E in:  14 of  14 keep it; band over all turns above twice that of the first quarter,
#           in 1 of 4 with 80 turns or more; fail: []
#        a out:  11 of  14 keep it; band over all turns above twice that of the first quarter,
#           in 3 of 4 with 80 turns or more; fail: [341, 707, 1557]
#           K2:   8 of  14 keep it; band over all turns above twice that of the first quarter,
#           in 3 of 4 with 80 turns or more; fail: [341, 707, 1102, 1149, 1641, 1772]
#            Q:   6 of  14 keep it; band over all turns above twice that of the first quarter,
#           in 2 of 4 with 80 turns or more; fail: [341, 707, 1149, 1320, 1557, 1772, 1916,
#           1947]
#     band <= 10% at the turns, over tier 2 or 3, any fate:
#            u:  16 of  25 keep it; band over all turns above twice that of the first quarter,
#           in 4 of 9 with 80 turns or more; fail: [89, 101, 341, 707, 1185, 1206, 1505, 1557,
#           1944]
#         E in:  20 of  25 keep it; band over all turns above twice that of the first quarter,
#           in 4 of 9 with 80 turns or more; fail: [89, 101, 1206, 1799, 1944]
#        a out:  16 of  25 keep it; band over all turns above twice that of the first quarter,
#           in 5 of 9 with 80 turns or more; fail: [89, 101, 341, 707, 1185, 1206, 1505, 1557,
#           1944]
#           K2:  12 of  25 keep it; band over all turns above twice that of the first quarter,
#           in 5 of 9 with 80 turns or more; fail: [89, 101, 192, 341, 707, 1102, 1149, 1185,
#           1206, 1505, 1641, 1772]
#            Q:   8 of  25 keep it; band over all turns above twice that of the first quarter,
#           in 3 of 9 with 80 turns or more; fail: [89, 101, 192, 341, 707, 1086, 1149, 1185,
#           1206, 1320, 1505, 1557]
#     tier 2 or 3, 25 starts with enough turns: u falls to under half its first value at some
#           turn in 1: [1557]
#     band of E_in over (mk / Min) (a_in / a_out)^3, 40 nested starts: least 0.645, median 59.7,
#           most 9.24e+04
#     exact    89 (late, tier 2): 6 turns; u band 29.5% (surely moves 29.5%); E in band 2.6%
#           (surely moves 2.6%); K2 band 18.8% (surely moves 18.8%); Q band 53.6% (surely moves
#           53.6%); a constant error of the worst trip so far would give u >= e for 2 trips
#     exact   101 (late, tier 2): 32 turns; u band 24.6% (surely moves 24.6%); E in band 20.0%
#           (surely moves 20.0%); K2 band 35.5% (surely moves 35.5%); Q band 99.3% (surely moves
#           99.3%); a constant error of the worst trip so far would give u >= e for 4 trips
#     exact   341 (late, tier 3): 16 turns; u band 66.2% (surely moves 66.2%); E in band 8.3%
#           (surely moves 8.3%); K2 band 13.9% (surely moves 13.9%); Q band 113.7% (surely moves
#           113.7%); a constant error of the worst trip so far would give u >= e for 2 trips
#     exact   376 (late, tier 3): 6 turns; u band 0.1% (surely moves 0.1%); E in band 0.0%
#           (surely moves 0.0%); K2 band 0.3% (surely moves 0.3%); Q band 0.2% (surely moves
#           0.2%); a constant error of the worst trip so far would give u >= e for 519 trips
#     exact  1098 (late, tier 3): 10 turns; u band 0.0% (surely moves 0.0%); E in band 0.0%
#           (surely moves 0.0%); K2 band 12.1% (surely moves 12.1%); Q band 2.5% (surely moves
#           2.5%); a constant error of the worst trip so far would give u >= e for 86805 trips
#     exact  1101 (late, tier 3): 2 turns; u band 0.0% (surely moves 0.0%); E in band 0.0%
#           (surely moves 0.0%); K2 band 0.0% (surely moves 0.0%); Q band 0.0% (surely moves
#           0.0%); a constant error of the worst trip so far would give u >= e for 43261 trips
#     exact  1614 (late, tier 3): 1 turns;
#     exact  1987 (waiting, tier 3): 2 turns; u band 1.0% (surely moves 1.0%); E in band 0.0%
#           (surely moves 0.0%); K2 band 0.1% (surely moves 0.1%); Q band 1.5% (surely moves
#           1.5%); a constant error of the worst trip so far would give u >= e for 52 trips
@main
def show_the_secular_numbers():
    """The hierarchy of the starts, and how well the true motion keeps each secular number."""
    for line in report().split("\n"):
        print(textwrap.fill(line, 90, subsequent_indent="      ", break_long_words=False))
