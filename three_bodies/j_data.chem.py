"""A search for what a J could be made of: a library of numbers, the runs, and what holds.

Leaf B of `the_end_state.chem.py` asks for a set J of states at the turns of the far body, with
the start in it, that the motion carries from turn to turn for ever, and on which the pair that the
far body left keeps back a margin. Note 8 tried a handful of candidates. This file says what a wider
search found. **It proves no start to stay, and B stays a `sorry`.**

**What was done** (`j_data_map.py`, `j_data_run.py`, `j_data_score.py`; note 13 says more).

1. A library of 459 numbers of the state at each turn: 100 base numbers (the pair energies of the
   three pairs, their spins, the Kepler elements, energies and actions of the inner and outer orbit
   in Jacobi coordinates, the eccentricity vectors and their angles, the mutual tilt, the reach R
   of the far body and how fast it goes, the moment of inertia of Lagrange and Jacobi and its
   rates, the tide), 59 logs, and 300 ratios of 25 of them.
2. High-order float runs of 905 starts (a stepper of Bulirsch and Stoer, energy kept to 5e-11 on the
   controls), with the turns of the far body found by bisection: 100 mirrors that provably stay,
   2 closed motions with no symmetry (`leaf_b_without_symmetry`: they stay, and are known to 18
   digits, so floats follow them for a while only), 54 nested Kepler orbits that the rule of
   Mardling and Aarseth calls stable (**not proved**), 600 starts that leave and 60 that hit
   (`any_start` says so, final), and the 89 starts that are still open after two hours.
3. Three tests, each of a number g (and of -g): is it **kept** along one start (never lowered by
   more than a fifth of its spread); does it **separate** the turns (a J = {g >= c} holds every
   turn of every start that stays and none of any start that leaves, which is what a J that is
   carried has to do, section 1); and do **mixes** of two (20 angles) do better. Half of the
   starts fit c, the other half judge it, and shuffled labels say what chance does.
4. The few numbers that the harness of `what_could_be_kept_map.py` has exact bounds for are judged
   with exact fractions (section 2).

**Everything in the tables is a float guess.** A float run has no bound. What this file claims is
what exact fractions show (section 2), and what it records is said to be a record.

**What a reader has to check.** That the rows of `data/j_data/` are what `j_data_map.py all` writes
(it needs the float runs, which `j_data_map.py run` makes in `scratch/`, about two hours). The exact
part reads `data/what_could_be_kept/*.csv`, whose bounds are those of note 8.
"""

import csv
from fractions import Fraction
from pathlib import Path

from chemlean import *

_HERE = Path(__file__).resolve().parent
_DATA = _HERE / "data" / "j_data"
_KEPT = _HERE / "data" / "what_could_be_kept"


def _rows(name):
    with (_DATA / name).open(newline="") as file:
        return list(csv.DictReader(file))


def _num(text):
    """A number of a table as an exact fraction, or `None` for `nan`. The tables hold decimals."""
    return None if text in ("nan", "") else Fraction(text)


# --- 1. What a J has to do. ---
#
# If J holds at a turn then it holds at the next one, and the next one comes. A start that leaves
# has a last turn. J cannot hold there, as no next turn comes. So it does not hold at the turn
# before, which would give it, and so on back to the first (**mine**: a backward induction over the
# finitely many turns, in words; `any_turn_on_a_start_that_leaves` of `what_could_be_kept` is the
# same step). **So a J = {g >= c} holds no turn of a start that leaves or hits.** It holds every
# turn of a start that stays. That is a test on turns, and a start that leaves for good counts for
# it however long it first looks like one that stays. It is stronger than "kept along one start",
# which a start that leaves can also satisfy for a long while.


# --- 2. The exact part: the numbers that the harness bounds. ---

LEAVERS = ("1334", "1400", "1777")  # `any_start` says, final, that one body of each leaves


def _turns(name):
    """The turns of `data/what_could_be_kept/<name>.csv` as exact bounds (least, most)."""
    out = []
    with (_KEPT / f"{name}.csv").open(newline="") as file:
        for row in csv.DictReader(file):
            turn = {"after": Fraction(row["after"])}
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


# The numbers of the library that u, v, R and r of a turn give: as bounds, from those of the rows.
_NUMBERS = {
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


def a_turn_of_a_start_that_leaves_is_in_every_J_that_holds_the_mirror(name, sign):
    """The turn of a start that leaves, if any, that is in every J = {g >= c} that holds `mirror`.

    A J that holds each of the mirror's turns has c at most the least of the `most` bounds of g
    there. A turn whose `least` bound of g is at or above that is in every such J.
    """
    f = _NUMBERS[name]

    def g(turn):
        got = f(turn)
        if got is None:  # 1 + v is not surely above 0: the number has no bound here
            return None
        low, high = got
        return (low, high) if sign == 1 else (-high, -low)

    mirror = [g(t) for t in _turns("mirror")]
    if any(b is None for b in mirror):
        return None
    ceiling = min(b[1] for b in mirror)
    for leaver in LEAVERS:
        for k, turn in enumerate(_turns(leaver)):
            b = g(turn)
            if b is not None and b[0] >= ceiling:
                return leaver, k
    return None


@theorem
def no_threshold_on_the_numbers_of_the_harness_holds_the_mirror_and_none_of_the_leavers():
    """For each of u, v, R, r, R/r, u R/r, u/(1+v), and each of g and -g, every J = {g >= c} that
    holds all 45 turns of the mirror holds a turn of start 1334, 1400, or 1777, which leave.

    So no such J is carried, as the leaver would have to have a next turn (section 1). This is
    exact, on the bounds of note 8. **It is a refutation of a threshold that does not depend on the
    masses and on E c^2**: the mirror (masses 1, 1, 1/2) and the leavers have different ones. A J
    could depend on them. The floats of section 3 say the same for the whole library, mixed over
    masses, and that is a record only.
    """
    return all(
        a_turn_of_a_start_that_leaves_is_in_every_J_that_holds_the_mirror(name, sign) is not None
        for name in _NUMBERS
        for sign in (1, -1)
    )


# --- 3. What the float runs recorded. Not proved: every number below is a guess of a float run. ---

_SIX = Fraction(6)


def _starts_used(cls):
    return [r for r in _rows("starts.csv") if r["class"] == cls and int(r["far turns"]) >= _SIX]


@theorem
def the_library_has_459_numbers():
    """100 base numbers, 59 logs of those that are always above 0, and 300 ratios of 25 of them."""
    kinds = [r["kind"] for r in _rows("library.csv")]
    return (kinds.count("base"), kinds.count("log"), kinds.count("ratio")) == (100, 59, 300)


@theorem
def the_runs_cover_the_starts_that_were_planned():
    """Float runs of 905 starts, and the number of each kind with at least 6 turns of the far body.

    Record: 100 mirrors (95 with 6 turns), 2 closed motions, 54 nested Kepler orbits, 600 starts
    that leave (209), 60 that hit (14), and 89 that are open (86). Most that leave do so on the
    first trip, so only 209 have turns to judge. Their far turns number 4,672 for those that leave.
    """
    rows = _rows("starts.csv")
    kinds = {
        c: sum(1 for r in rows if r["class"] == c)
        for c in ("stay", "closed", "hier", "leave", "hit", "open")
    }
    used = {c: len(_starts_used(c)) for c in kinds}
    return kinds == {
        "stay": 100,
        "closed": 2,
        "hier": 54,
        "leave": 600,
        "hit": 60,
        "open": 89,
    } and used == {"stay": 95, "closed": 2, "hier": 54, "leave": 209, "hit": 14, "open": 86}


def _best_on_both(name, n_least=3):
    """The most that a number holds of both the mirror and the nested orbits, with a leak of 5%.

    Over the numbers of the table, the least of the share of turns of the starts that stay and of
    the share of turns of the nested orbits that are above c, where c is made on the fit half.
    """
    best = Fraction(0)
    for r in _rows(name):
        both = [_num(r["recall stay all"]), _num(r["recall hier all"])]
        if (
            None in both
            or int(r["n stay all"]) < n_least
            or int(r["n hier all"]) < n_least
            or _num(r["leak held"]) > Fraction(1, 20)
        ):
            continue
        best = max(best, min(both))
    return best


@theorem
def no_single_number_holds_both_kinds_of_start_that_stay_and_keeps_out_the_leavers():
    """No number of the library, at its best c, holds half the turns of both the mirrors and the
    nested orbits while at most 5% of the turns of held-out starts that leave are above c.

    Record. The best, in the tables `separation*.csv` (c from the highest turn of the fit
    leavers, or from their 95th percentile), is 0.003 and 0.30 for all starts, and 0.008 and 0.31
    for the starts in space alone. Shuffling the labels of the starts among the fit half gave a
    best single number of 0.15 to 0.47 (all) and 0.09 to 0.62 (space) in 6 shuffles, so 0.31 is
    within what chance reaches.
    """
    names = (
        "separation.csv",
        "separation_q0.95.csv",
        "separation_space.csv",
        "separation_space_q0.95.csv",
    )
    return all(_best_on_both(n) < Fraction(1, 2) for n in names)


@theorem
def what_the_mirrors_hold_is_their_symmetry():
    """The numbers that hold most of the mirror's turns with few leaves above are its symmetry.

    Record. With at most 5% of held-out leaver turns above c, the best on the mirrors are -L_out / r
    (the far body has no spin about the pair: it comes straight in), -(1 - e_out^2) / r, and
    r_ik / r_jk near 1 (the far body is as far from each of the two). They hold 58% to 71% of the
    mirror's turns, and at most 6% of the nested orbits (13% in space) and 24% of the open starts'
    turns. That is
    reason 1a of `what_staying_rests_on` found again from data, and no other.
    """
    best = Fraction(0)
    for r in _rows("separation_q0.95.csv"):
        stay, hier = _num(r["recall stay all"]), _num(r["recall hier all"])
        if (
            stay is not None
            and hier is not None
            and int(r["n stay all"]) >= 3
            and _num(r["leak held"]) <= Fraction(1, 20)
            and stay >= Fraction(1, 2)
        ):
            best = max(best, hier)
    return best < Fraction(1, 10)


@theorem
def no_mix_of_two_numbers_holds_every_turn_of_the_mirrors_and_the_orbits():
    """Of the 300 mixes of two numbers with the best fit grade, none holds 7/10 of the turns of the
    starts that stay and of the nested orbits, with at most 5% of held-out leaver turns above c.

    Record. The best, in `pairs_q0.95.csv` and `pairs_space_q0.95.csv`, is 0.62: the ratio
    a_out (1 - e_out) / a_in plus s_wide / T, which holds 62% of the turns of the 3 mirrors where
    it is defined and 100% of those of the nested orbits, with a leak of 3.9%. A J needs 100% of
    the turns of the starts that stay.
    """
    best = Fraction(0)
    for name in ("pairs_q0.95.csv", "pairs_space_q0.95.csv", "pairs_planar_q0.95.csv"):
        for r in _rows(name):
            both = [_num(r["recall stay all"]), _num(r["recall hier all"])]
            if (
                None not in both
                and int(r["n stay all"]) >= 3
                and int(r["n hier all"]) >= 3
                and _num(r["leak held"]) <= Fraction(1, 20)
            ):
                best = max(best, min(both))
    return best < Fraction(7, 10)


@theorem
def the_pair_spin_is_lost_steadily_in_a_nested_orbit_that_is_called_stable():
    """Floats say that two open starts lose their pair spin steadily and hit, with every one of
    their far turns inside the stable region of Mardling and Aarseth.

    Record. Start 1743 (plane): R / r from 25 up, a_out (1 - e_out) / a_in from 4.63 to 4.79 at
    all 62 turns, and L_in falls from 0.0396 to 0.0121 (down about two thirds, at every trip) as
    e_in goes from 0.913 to 0.992, until the run hits (r < 1/1000) at t = 4597. Start 1102 (in
    space, the two orbits nearly in one plane) likewise, from 0.0994 to 0.0156 over 122 turns,
    hit at t = 8217. So the hierarchy alone keeps the far body far, and does not keep the pair
    from a hit: the J = {ratio >= 3.37} fails the no-hit part of C on these two, if the runs are
    right. **A guess.** Note 13 says what the exact stepper did with them.
    """
    witnesses = {r["start"]: r for r in _rows("witnesses.csv") if r["class"] == "open"}
    drift = {r["start"]: r for r in _rows("drift.csv") if r["class"] == "open"}
    return all(
        witnesses[s]["run ended"] == "hit"
        and _num(witnesses[s]["ratio least"]) > Fraction(1684, 500)
        and _num(drift[s]["net L_in"]) < Fraction(-1, 2)
        and _num(drift[s]["steady L_in"]) == 1
        for s in ("1102", "1743")
    )


# --- 4. The candidates that are left, and what is missing. ---


@theorem
def candidate_the_nested_orbits_region():
    """J_H = {a_out (1 - e_out) / a_in >= c} at a turn, with the Jacobi elements of the two orbits.

    c = 3.368, the highest value on any turn of the fit starts that leave. It is the rule of
    Mardling and Aarseth, so the nested orbits were made to satisfy it. At that c no turn of the 223
    starts that leave is in J_H, and 32 of the 86 open starts have each of their first 400 far
    turns in it (16 have 10 turns or more, over their whole float run; 2 of those hit, see
    above). A is a sign, and C needs the pair to
    be bound in J_H, which a float shows and nothing proves. **B is the open leaf**: that the far
    body, on its way from one turn to the next, does not lower a_out (1 - e_out) / a_in to c. That
    is the stability of a hierarchical triple, a theorem for none of the starts that are left (KAM:
    note 9). And the two starts above say that J_H does not give no-hit.
    """
    return sorry(
        "open: for J_H = {a_out (1 - e_out) / a_in >= c} at a turn beyond S1, the motion"
        " carries J_H to the next turn, and J_H gives no hit. Floats: refuted for no-hit on"
        " 1102 and 1743"
    )


@theorem
def candidate_the_far_bodys_spin():
    """J_L = {|L_out| >= c} in the plane, with L_out the spin of the far body about the pair.

    c = 0.561 (in units of G M^(5/2) / sqrt(W)). It holds 94% of the turns of the planar orbits
    and one of the 38 planar starts that leave has a turn above c. It is made by the same
    controls: they were drawn with the far orbit wide. So it says only that a far body that has a
    spin about the pair has not yet had a close approach. B is open, and the same lack of a start
    that stays and has no symmetry applies: the two closed motions hold 0 of the turns.
    """
    return sorry(
        "open: for J_L = {|L_out| >= c} in the plane, the motion carries J_L to the next turn, and"
        " J_L gives a margin and no hit; no start that stays without symmetry is in J_L"
    )


@theorem
def what_a_J_could_now_include():
    """The hierarchy, and the adiabatic numbers; what it cannot be: the pair's spin, or u alone.

    Everything in the library falls into three kinds, from the tables.

    - *Held by symmetry*: the numbers that are 0 or 1 on a mirror (L_out, r_ik / r_jk). They carry
      the mirror and nothing else.
    - *Held by a hierarchy*: Kepler's a_in (inner action), a_out, L_out, the pair spins. They vary
      slowly where the far body is far, so they set nested orbits apart from the starts that
      leave, which leave early. They are slow, not still: the pair spin goes to 0 on 1743 and 1102.
    - *Held by nothing*: every other number, the pair energy u among them, rises and falls on the
      mirror (u from 0.34 to 3.56, note 8) and on the starts that leave alike.

    So what these tests point to, and do not test, is an average over the two fast angles: the
    secular energy of the nested orbits, with the planar octupole term that moves e_in (**mine**,
    from the drift of 1743: textbook says the quadrupole term alone keeps e_in in the plane). No
    start of the 195 is shown to have it kept.
    """
    return sorry(
        "open: a number of the state, kept along each trip that the far body makes beyond S1,"
        " that is not a symmetry and is not lowered by the slow drift of the pair spin"
    )


def _percent(x):
    return "-" if x is None else f"{float(100 * x):.0f}%"


def _best_single(name, kind):
    """The best number on the mirrors alone, or on both kinds, with a leak of 5% or less."""
    best, who = Fraction(-1), ""
    for r in _rows(name):
        stay, hier = _num(r["recall stay all"]), _num(r["recall hier all"])
        leak = _num(r["leak held"])
        if None in (stay, hier, leak) or leak > Fraction(1, 20) or int(r["n stay all"]) < 3:
            continue
        score = stay if kind == "stay" else min(stay, hier if int(r["n hier all"]) >= 3 else stay)
        if score > best:
            best, who = score, r["number"]
    return who, best


def _witness(start):
    w = next(r for r in _rows("witnesses.csv") if r["class"] == "open" and r["start"] == start)
    d = next(r for r in _rows("drift.csv") if r["class"] == "open" and r["start"] == start)
    ratio = f"{float(_num(w['ratio least'])):.1f}-{float(_num(w['ratio most'])):.1f}"
    spin = f"{float(_num(w['L_in first'])):.4f} to {float(_num(w['L_in last'])):.4f}"
    every = f"{float(100 * _num(d['steady L_in'])):.0f}%"
    return (
        f"  {start}: {w['far turns']} turns, ratio {ratio}, L_in {spin},"
        f" {every} of trips down, then a {w['run ended']}"
    )


# Prints:
#
#     library: 459 numbers: 100 base, 59 log, 300 ratio
#     starts with 6 far turns or more: stay 95, closed 2, hier 54, leave 209, hit 14, open 86
#     exact: every J = {g >= c} that holds the mirror holds a turn of a start that leaves
#       u            g: 1334 turn 0   -g: 1334 turn 0
#       v            g: 1334 turn 0   -g: 1334 turn 6
#       R            g: 1334 turn 0   -g: 1334 turn 0
#       r            g: 1334 turn 1   -g: 1334 turn 0
#       R / r        g: 1334 turn 0   -g: 1334 turn 2
#       u R / r      g: 1334 turn 0   -g: 1334 turn 2
#       u / (1 + v)  g: 1334 turn 2   -g: 1334 turn 0
#     float record, 5% of held-out leaver turns or less above c: share of turns held
#       separation               mirrors  58% (rmid_over_rmax); mirrors and orbits   0%
#       separation_q0.95         mirrors  69% (-L_out / r_pair); mirrors and orbits  30%
#       separation_space         mirrors  58% (rmid_over_rmax); mirrors and orbits   1%
#       separation_space_q0.95   mirrors  71% (-L_out / r_pair); mirrors and orbits  31%
#     float record, nested orbits with every far turn in J_H that hit:
#       1743: 62 turns, ratio 4.6-4.8, L_in 0.0396 to 0.0120, 100% of trips down, then a hit
#       1102: 122 turns, ratio 5.0-5.8, L_in 0.0994 to 0.0156, 100% of trips down, then a hit
#     B, the open leaf, for each candidate: sorry
@main
def judge_the_search():
    kinds = [r["kind"] for r in _rows("library.csv")]
    count = {k: kinds.count(k) for k in ("base", "log", "ratio")}
    print(
        f"library: {len(kinds)} numbers: {count['base']} base, {count['log']} log,"
        f" {count['ratio']} ratio"
    )
    used = {c: len(_starts_used(c)) for c in ("stay", "closed", "hier", "leave", "hit", "open")}
    print("starts with 6 far turns or more:", ", ".join(f"{c} {n}" for c, n in used.items()))
    print("exact: every J = {g >= c} that holds the mirror holds a turn of a start that leaves")
    for name in _NUMBERS:
        found = [
            a_turn_of_a_start_that_leaves_is_in_every_J_that_holds_the_mirror(name, sign)
            for sign in (1, -1)
        ]
        print(
            f"  {name:<12} g: {found[0][0]} turn {found[0][1]}"
            f"   -g: {found[1][0]} turn {found[1][1]}"
        )
    print("float record, 5% of held-out leaver turns or less above c: share of turns held")
    for name in ("separation", "separation_q0.95", "separation_space", "separation_space_q0.95"):
        a, x = _best_single(name + ".csv", "stay")
        _, y = _best_single(name + ".csv", "both")
        print(f"  {name:<24} mirrors {_percent(x):>4} ({a}); mirrors and orbits {_percent(y):>4}")
    print("float record, nested orbits with every far turn in J_H that hit:")
    print(_witness("1743"))
    print(_witness("1102"))
    print("B, the open leaf, for each candidate: sorry")
