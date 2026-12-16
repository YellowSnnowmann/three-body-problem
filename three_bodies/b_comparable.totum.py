"""Leaf B for starts that are not two nested ellipses: a tree, and what the runs say about it.

`the_end_state` reduces STAY to a margin at every turn of the far body beyond a size S1, and leaf B
asks for a set J that the motion carries from turn to turn. For a start with two nested Kepler
ellipses (`kam_for_the_195`) the far body is far on every trip, and a small number, the ratio of
the two sizes, is there to perturb from. **The 130 of the 195 that are not nested have no such
number.** This file breaks leaf B for them into a tree. Each leaf is **proved** (here, or in a file
it names), **refuted** (with named starts), **assumed** (a textbook fact, with its source),
**measured** (a float run: a guess, it proves nothing), or a **sorry** (open, stated as exactly as
it can be). It does not close B, and it makes no start stay.

```text
Q  E < 0, no symmetry, not nested (130 of the 195): STAY and NOHIT?
|- 0  The far regime starts much sooner than S1 of `fact_what_is_left` says
|  |- 0.1 R - rho >= G m_f (m_a + m_b) / W  =>  E_pair <= 0                       proved here
|  |- 0.2 E_pair <= 0  =>  Lp^2 <= 2 mu12 G ma mb rho, with no d in it            proved here
|  |- 0.3 the old bound has rho / d more, and so S1 grows like 1 / d              proved here
|  `- 0.4 the sharper S1': 39 to 62,100 rho0 for the 130 (exact, in fractions)     proved here,
|                                                                                  joined by reading
|- B0  Is the far regime reached at all?
|  |- B0.1 R <= S1' for all t  =>  STAY (all distances <= S1' + rho)              proved here
|  |- B0.2 the runs: the far body passed S1' in 3 of 130, in none of the 44 open   measured
|  `- B0.3 R <= S1' for all t, for each of the 44 open starts (a bounded set that
|          is never left)                                                         SORRY
|- B1  Inside S1': all three of comparable distance, no small number
|  |- B1.1 a J with an inside is carried onto itself only as whole motions   assumed: Liouville
|  |- B1.2 energy and spin alone fence no start (note 8)                      proved there, with a
|  |                                                                                 step in words
|  |- B1.3 a J that holds a box round x0: refuted for 29 of the 44 open            refuted
|  |- B1.4 a KAM torus: no start of the 130 has two nested ellipses (note 9)        proved (data)
|  |- B1.5 on [0, T], "no two within d" and the sizes at T, with bounds             proved:
|  |                                                                             `settled_by_proof`
|  `- B1.6 the cost of B1.5: about lambda T / ln 2 more bits                       measured
|- B2  Beyond S1': the trips
|  |- B2.1 each trip turns back or goes out for ever                               proved:
|  |                                                                             `fact_what_is_left`
|  |- B2.2 STAY <=> a margin at each turn                                          proved:
|  |                                                                               `the_end_state`
|  |- B2.3 what is lost: rho / R <= 1/12 only beyond S1', and nothing inside; the
|  |       trips are entered at states that B1 gives, so the increment of
|  |       E_pair per trip, bounded in rho / R, is not enough by itself            SORRY
|  `- B2.4 the re-entry map, from the exit of one trip to the entry of the next    SORRY: it is B
|- B3  Is a number kept at all? Rate at which two near orbits part, per trip
|  |- B3.1 the 20 open runs that kept bound for the whole budget all stretch
|  |       exponentially, with no sign of a regular drift                          measured
|  `- B3.2 a float fate is right for 58 of 71 starts, and wrong for 13: the near
|          orbit of a chaotic start has another fate                                measured
`- B4  Closure
   |- B4.1 for the 24 whose float run ends in a hit or in leaving: more exact run
   |       time is the right programme, not a J                                      open, as a run
   `- B4.2 the core: a closed set of whole motions with no hit, which is the
           closure of a chaotic orbit or a torus, for each of the 44                 SORRY
```

**What is new, and proved here.** Section 0. The crude S1 of `fact_what_is_left` bounds the spin of
the near pair with `T bar = G P / d`, the largest the motion can be if two bodies come within d. So
S1 grows like 1/d (0.3), and for d = 1/1000 m it is about 1.1e3 to 3.7e10 times the size of
the start
(`data/b_comparable_s1.csv`). That is why note 8 found almost no turn beyond S1: none exists in any
run. But with the far body at R >= rho + G m_f (m_a + m_b) / W, the pull on the pair is no more than
W, so the pair is bound (0.1), and a bound pair has little spin (0.2). The spin bound that comes out
has no d. With it S1' (the largest of 8 rho, 2 C' / K, rho + G m_f (m_a + m_b) / W, and 24 rho0)
is 39 to 62,100 rho0 for the 130, 118 rho0 in the middle, as `b_comparable_map.py` computes it, in
fractions. **Joined by reading, and to be checked:** that every theorem of `fact_what_is_left` that
takes S1 uses j^2 <= jm^2 only at times with R >= S1. I read them so, as each is a statement
about one moment. It also needs 24 rho0 to keep the near pair alone, as `a_distance_is_near_or_far_
and_never_between` asks of a size of 20 rho0.

**What the runs say** (`b_comparable_map.py`, floats, Dormand-Prince 5(4), a neighbour at 1e-8 of
the scale taken back after each step, 120 s of processor time each): see `counts()`. Time is in
units of sqrt(rho0^3 / G M). A swing is a local maximum of the largest distance. The tools are in
the map, and every number from it is **measured**.

**What a reader has to check.** That the theorems named in `LEAVES` say what the tree says. That the
sharp S1' is a valid S1 (above). That the float stop "leaves" (the far body beyond 20 rho0, going
out, with more than the energy to come back) is a guess and says nothing exact. The tree for the
130 shares leaves with the trees of the other cases, which `SAME_AS` lists.
"""

import ast
import csv
import math
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

from totum import *

_HERE = Path(__file__).resolve().parent
_DATA = _HERE / "data"
_joule = "kg m^2 s^-2"

# --- 0. The far regime starts much sooner than S1 says. ---

_W = unknown("W", _joule, above=0)
_ep = unknown("E_pair", _joule)
_tf = unknown("T_far", _joule, above=0)
_inter = unknown("I", _joule, above=0)
_q = unknown("G m_f m_a plus m_b", _joule + " m", above=0)
_gap = unknown("R minus rho", "m", above=0)


@theorem
def a_pair_with_a_far_third_has_no_energy_to_spare():
    """0.1. If R - rho >= G m_f (m_a + m_b) / W, the energy of the pair is at most 0.

    E_pair = E - T_far + I, with I the pull of the far body on the pair, as energy. It is at most
    G m_f (m_a + m_b) / (R - rho), as each of the two is at least R - rho from the far body: the
    middle of the pair is within rho of each, and R is the distance from the middle. And E = -W and
    T_far >= 0. So E_pair <= -W + I <= 0.
    """
    with given(_ep == -_W - _tf + _inter, _inter <= _q / _gap, _gap * _W >= _q):
        return show(_ep <= 0)


_mu = unknown("mu12", "kg", above=0)
_r = unknown("r", "m", above=0)
_rho = unknown("rho", "m", above=0)
_v = unknown("v", "m/s", above=0)
_tp = unknown("T_pair", _joule)
_gmm = unknown("G ma mb", _joule + " m", above=0)
_lp2 = unknown("Lp^2", "kg^2 m^4 s^-2")


@theorem
def a_pair_with_no_energy_to_spare_has_little_spin():
    """0.2. If T_pair <= G ma mb / r, the spin Lp of the pair has Lp^2 <= 2 mu12 G ma mb rho.

    Lp^2 <= mu12^2 r^2 v^2, and mu12 v^2 = 2 T_pair, so Lp^2 <= 2 mu12 r^2 T_pair <= 2 mu12 r G ma
    mb. With r <= rho that is the bound, and it has no d in it. E_pair <= 0 is the same as
    T_pair <= G ma mb / r.
    """
    with given(
        _lp2 <= _mu**2 * _r**2 * _v**2,
        _mu * _v**2 == 2 * _tp,
        _tp * _r <= _gmm,
        _r <= _rho,
    ):
        return show(
            _lp2 <= 2 * _mu * _gmm * _rho,
            using=[
                _mu**2 * _r**2 * _v**2 == 2 * _mu * _r**2 * _tp,
                _mu * _r**2 * _tp <= _mu * _r * _gmm,
                _mu * _r * _gmm <= _mu * _rho * _gmm,
            ],
        )


_d = unknown("d", "m", above=0)
_p = unknown("P", "kg^2", above=0)
_g = unknown("G", "m^3 kg^-1 s^-2", above=0)
_mm = unknown("ma mb", "kg^2", above=0)


@theorem
def the_old_spin_bound_is_larger_by_rho_over_d():
    """0.3. For d <= rho and ma mb <= P: mu12 G ma mb rho <= mu12 rho^2 G P / d.

    The left side is the new bound of 0.2, up to a factor, and the right the old one of
    `the_spin_of_the_far_body_is_bounded`, which has T bar = G P / d in it. So the S1 that comes
    from the old one grows like 1 / d, and the new does not.
    """
    with given(_d <= _rho, _mm <= _p):
        return show(
            _mu * _g * _mm * _rho <= _mu * _rho**2 * _g * _p / _d,
            using=[_mm <= _rho * _p / _d],
        )


_s1 = unknown("S1", "m", above=0)
_big = unknown("R", "m", above=0)
_size = unknown("size", "m", above=0)


@theorem
def never_beyond_s1_is_staying():
    """B0.1. If R <= S1 at every moment, every distance is at most S1 + rho.

    The largest of the three distances is within rho of R (`with_a_great_size...` of
    `fact_what_is_left`). So for a start whose far body is never beyond S1 the claim STAY is the
    claim "R <= S1 for all t", and nothing more. That claim has the form of leaf B with J the
    whole bounded set.
    """
    with given(_size <= _big + _rho, _big <= _s1):
        return show(_size <= _s1 + _rho)


@theorem
def a_bounded_set_that_is_never_left_is_open_for_each_open_start():
    """B0.3. Open: for each of the 44 open starts, that R <= S1' for all t.

    It is a claim for all t, so a run can refute it (the far body passes S1') and never show it.
    It is the same statement as `staying_is_to_be_in_a_bounded_set_that_is_never_left` of
    `what_staying_needs`, with the bounded set named.
    """
    return sorry(
        "open: that the far body of each of the 44 open non-nested starts is never beyond S1'. A"
        " set J would have to be named that contains the start, is carried onto itself by the"
        " motion"
        " (so made of whole motions, by Liouville), and lies inside R <= S1' with no hit"
    )


@theorem
def the_increment_of_a_trip_does_not_make_up_for_the_inside():
    """B2.3. Open: a bound on the change of E_pair over a trip beyond S1', and its use.

    Beyond S1' the ratio rho / R is at most 1/12 (S1' >= 24 rho0 = 12 rho), so the pull of the far
    body on the pair is a small perturbation, as in the nested case. What is lost is that this holds
    only on a trip beyond S1'. Between trips the three are at comparable distance, and the state at
    the next entry is what the inside leaves (B1), with no number small. A bound on one trip says
    nothing about the next entry, so a margin for every n needs the entries controlled as well.
    """
    return sorry(
        "open: a bound on E_pair at the next turn beyond S1' in terms of E_pair at this one, for a"
        " state of the inside phase that is known only to lie in R <= S1' with no hit. It is the"
        " leaf B of `the_end_state`, split at S1'"
    )


@theorem
def the_re_entry_map_is_leaf_b():
    """B2.4. Open: a set J of entry states that the map from one entry to the next carries onto it.

    This is leaf B, and it is the core: what the 44 need is exactly this, for the map that follows
    motion from a state at R = S1' going out, to the next such state going out.
    """
    return sorry(
        "open: for each of the 44, a set of entry states at R = S1' that the map from an entry to"
        " the next one carries into itself, with E_pair >= E + e on it, and no two within d. No set"
        " is known for a start without a symmetry"
    )


@theorem
def a_closed_set_of_whole_motions_is_the_core():
    """B4.2. Open: the claim that remains, for each of the 44, as one statement.

    A closed set of motions with no hit, bounded, that contains the start and that the motion never
    leaves. If the orbit is chaotic (B3) it is the closure of a chaotic orbit, which has an inside
    or a thin set that nobody knows how to name, and a torus if it is regular, which the runs do not
    show. Herman asked whether such sets, other than tori, exist (see `negative_energy_tree` 7.3).
    """
    return sorry(
        "open: for each of the 44 open non-nested starts, a bounded closed set of whole motions,"
        " with no hit, that holds the start. No candidate of torus type is plausible by B3"
    )


# --- The leaves. ---


@dataclass(frozen=True)
class Leaf:
    """One leaf of the tree: its claim, how it ends, and where it is shown, as (file, theorem)."""

    id: str
    claim: str
    status: str
    where: tuple[str, str] | None
    source: str = ""


_ME = "b_comparable.totum.py"

LEAVES = (
    Leaf(
        "0.1",
        "a far third leaves the pair with E_pair <= 0",
        "proved",
        (_ME, "a_pair_with_a_far_third_has_no_energy_to_spare"),
    ),
    Leaf(
        "0.2",
        "E_pair <= 0 gives a spin bound with no d",
        "proved",
        (_ME, "a_pair_with_no_energy_to_spare_has_little_spin"),
    ),
    Leaf(
        "0.3",
        "the old spin bound is larger by rho / d",
        "proved",
        (_ME, "the_old_spin_bound_is_larger_by_rho_over_d"),
    ),
    Leaf(
        "0.4",
        "the sharper S1' for the 130",
        "proved",
        None,
        "exact fractions in b_comparable_map.py; joined to fact_what_is_left by reading",
    ),
    Leaf("B0.1", "R <= S1' for all t is STAY", "proved", (_ME, "never_beyond_s1_is_staying")),
    Leaf("B0.2", "the runs: far body beyond S1' in 3 of 130, in none of 44", "measured", None),
    Leaf(
        "B0.3",
        "R <= S1' for all t, for each open start",
        "sorry",
        (_ME, "a_bounded_set_that_is_never_left_is_open_for_each_open_start"),
    ),
    Leaf(
        "B1.1",
        "a J with an inside is never carried into itself",
        "assumed",
        None,
        "Liouville; `no_wall_is_crossed_one_way_only` of `what_staying_rests_on`",
    ),
    Leaf(
        "B1.2",
        "energy and spin alone fence no start",
        "proved",
        ("what_staying_rests_on.totum.py", "energy_and_spin_wall_in_no_start"),
        "one step in words there",
    ),
    Leaf(
        "B1.3", "a J that holds a box round x0", "refuted", None, "29 of the 44, who_leaves_nearby"
    ),
    Leaf("B1.4", "a KAM torus from two nested ellipses", "proved", None, "data: none of the 130"),
    Leaf(
        "B1.5",
        "finite claims on [0, T] with bounds",
        "proved",
        ("settled_by_proof.totum.py", "a_found_a_is_true"),
    ),
    Leaf("B1.6", "the cost of B1.5 is about lambda T / ln 2 bits", "measured", None),
    Leaf(
        "B2.1",
        "each trip turns back or goes out",
        "proved",
        ("fact_what_is_left.totum.py", "a_far_body_goes_out_or_turns_back"),
    ),
    Leaf(
        "B2.2",
        "STAY <=> a margin at each turn",
        "proved",
        ("the_end_state.totum.py", "staying_is_the_margin_at_every_turn"),
        "joined by reading",
    ),
    Leaf(
        "B2.3",
        "a trip's increment is small only beyond S1'",
        "sorry",
        (_ME, "the_increment_of_a_trip_does_not_make_up_for_the_inside"),
    ),
    Leaf(
        "B2.4",
        "the re-entry map has an invariant set",
        "sorry",
        (_ME, "the_re_entry_map_is_leaf_b"),
    ),
    Leaf("B3.1", "the open long runs stretch exponentially", "measured", None),
    Leaf("B3.2", "a float fate is wrong for 13 of 71", "measured", None),
    Leaf("B4.1", "for 24, more run time, not a J", "measured", None),
    Leaf(
        "B4.2",
        "a closed set of whole motions with no hit, for each of the 44",
        "sorry",
        (_ME, "a_closed_set_of_whole_motions_is_the_core"),
    ),
)

# The statements that the tree for the 130 shares with the trees of the other cases.
SAME_AS = (
    (
        "B0.3",
        "`staying_is_to_be_in_a_bounded_set_that_is_never_left`",
    ),
    ("B1.1", "5.4 of `negative_energy_tree`: no funnel (Liouville)"),
    ("B1.2", "5.5 of `negative_energy_tree`: energy and spin alone"),
    ("B1.3", "`who_leaves_nearby`: the box round a start, for every case"),
    ("B2.1, B2.2", "5.1 of `negative_energy_tree`: STAY <=> a margin at every turn"),
    (
        "B2.4, B4.2",
        "5.3 of `negative_energy_tree`: leaf B itself, by what each start needs",
    ),
)


@theorem
def every_leaf_names_a_theorem_that_exists():
    """Each leaf with a place names a function defined at the top of that file."""

    def defined(file, name):
        body = ast.parse((_HERE / file).read_text(encoding="utf-8")).body
        return any(isinstance(n, ast.FunctionDef) and n.name == name for n in body)

    placed = [one.where for one in LEAVES if one.where is not None]
    unplaced = [one for one in LEAVES if one.where is None]
    return (
        len({one.id for one in LEAVES}) == len(LEAVES)
        and all(defined(file, name) for file, name in placed)
        and all(one.source or one.status == "measured" for one in unplaced)
        and all(
            one.status in ("proved", "refuted", "assumed", "measured", "sorry") for one in LEAVES
        )
    )


@theorem
def the_tree():
    """The theorems of this file, and that every leaf of the tree is placed."""
    return (
        a_pair_with_a_far_third_has_no_energy_to_spare()
        and a_pair_with_no_energy_to_spare_has_little_spin()
        and the_old_spin_bound_is_larger_by_rho_over_d()
        and never_beyond_s1_is_staying()
        and every_leaf_names_a_theorem_that_exists()
        and a_bounded_set_that_is_never_left_is_open_for_each_open_start()
        and the_increment_of_a_trip_does_not_make_up_for_the_inside()
        and the_re_entry_map_is_leaf_b()
        and a_closed_set_of_whole_motions_is_the_core()
    )


# --- The 130 starts. ---


def _table(name, key="number"):
    with (_DATA / name).open(newline="") as file:
        return {row[key]: row for row in csv.DictReader(file)}


def _starts():
    """The not nested starts: number, class, answer after two hours, and what each would need."""
    kam, later = _table("kam_for_the_195.csv"), _table("any_start_longer.csv")
    need = _table("what_staying_needs.csv")
    return [
        (n, later[n]["answer"], need[n]["what is left"], kam[n]["plane"])
        for n, row in kam.items()
        if row["class"] != "nested"
    ]


@theorem
def the_130_are_split_into_settled_and_open():
    """130 starts are not two nested ellipses: 67 leave, 19 hit, 34 are late, and 10 are waiting."""
    got = Counter(answer for _, answer, _, _ in _starts())
    return len(_starts()) == 130 and got == Counter(
        {"leaves": 67, "hit": 19, "late": 34, "waiting": 10}
    )


@theorem
def the_sharp_size_is_found_for_each_of_the_130():
    """`b_comparable_s1.csv` has a row for each, and S1' is at least 23 rho0 in each.

    It is 24 rho0 or more before it is rounded to 4 digits."""
    rows = _table("b_comparable_s1.csv")
    numbers = {n for n, *_ in _starts()}
    return set(rows) == numbers and all(Fraction(r["sharp S1 / rho0"]) >= 23 for r in rows.values())


@dataclass(frozen=True)
class Run:
    """What a float run of one start did: how it ended, swings, and the stretch of a neighbour."""

    number: str
    answer: str
    how: str
    swings: int
    stretch: Fraction
    rate: Fraction
    far_over_sharp: Fraction

    @property
    def index(self):
        """The log of the stretch over the log of the swings, as a fraction: a measured number.

        A stretch that grows like the number of swings, as in a regular motion, has an index near
        1 to 3. One that grows like e^(rate time) has an index that grows with the run.
        """
        return self.stretch / Fraction(round(1000 * math.log(1 + self.swings)), 1000)


def runs():
    """The rows of `b_comparable_runs.csv` with the answer after two hours."""
    rows, size, later = (
        _table("b_comparable_runs.csv"),
        _table("b_comparable_s1.csv"),
        _table("any_start_longer.csv"),
    )
    return [
        Run(
            n,
            later[n]["answer"],
            r["how"],
            int(r["swings"]),
            Fraction(r["log stretch"]),
            Fraction(r["lyap"]),
            Fraction(r["R most / rho0"]) / Fraction(size[n]["sharp S1 / rho0"]),
        )
        for n, r in rows.items()
    ]


def _near(number):
    """The widest delta at which an exact neighbour of this start is proved to leave or to hit."""
    best = None
    for row in csv.DictReader((_DATA / "who_leaves_nearby.csv").open(newline="")):
        if row["number"] == number and row["answer"] in ("leaves", "hit"):
            best = max(best or Fraction(0), Fraction(row["delta"]))
    return best


def _quartiles(values):
    values = sorted(values)
    return values[0], values[len(values) // 2], values[-1]


def counts():
    """The numbers of the tree, from the tables."""
    starts, every = _starts(), runs()
    open_ = {n for n, answer, _, _ in starts if answer in ("late", "waiting")}
    mine = [r for r in every if r.number in open_]
    lines = [f"not two nested ellipses: {len(starts)}"]
    got = Counter(answer for _, answer, _, _ in starts)
    lines.append(
        f"  settled by two hours: {got['leaves']} leave, {got['hit']} hit; open: {len(open_)}"
        f" ({got['late']} late, {got['waiting']} waiting)"
    )
    need = Counter(what for n, _, what, _ in starts if n in open_)
    lines.append(
        "  open, by what each would need: " + ", ".join(f"{v} {k}" for k, v in sorted(need.items()))
    )
    lines.append(f"  open and planar: {sum(p == 'yes' for n, _, _, p in starts if n in open_)}")
    ratios = [Fraction(r["sharp S1 / rho0"]) for r in _table("b_comparable_s1.csv").values()]
    lo, mid, hi = _quartiles(ratios)
    lines.append(
        f"  S1' / rho0: least {float(lo):.0f}, middle {float(mid):.0f}, most {float(hi):.0f}"
    )
    lines.append(
        f"  runs that passed S1' (floats): {sum(r.far_over_sharp > 1 for r in every)}"
        f" of {len(every)}, {sum(r.far_over_sharp > 1 for r in mine)} of the {len(mine)} open"
    )
    ended = Counter(r.how for r in mine)
    lines.append(
        f"  open, float runs end: {ended['leaves']} leave, {ended['hit']} hit,"
        f" {ended['seconds']} still bound when the budget ended"
    )
    long_ = [r for r in mine if r.how == "seconds"]
    lo, mid, hi = _quartiles([r.rate for r in long_])
    lines.append(
        f"  those {len(long_)}: stretch per unit of time {float(lo):.3f} / {float(mid):.3f} /"
        f" {float(hi):.3f}"
        f"\n  index of the least regular-looking of them: {float(min(r.index for r in long_)):.1f}"
    )
    steady = [r for r in every if r.how == "seconds" and r.swings >= 1000 and r.index < 4]
    lines.append(
        "  regular-looking (long run, index below 4): "
        + (", ".join(f"{r.number} ({r.answer})" for r in steady) or "none")
        + f"; of the open: {sum(r.answer in ('late', 'waiting') for r in steady)}"
    )
    both = [r for r in every if r.answer in ("leaves", "hit") and r.how in ("leaves", "hit")]
    lines.append(
        f"  float fate equals the exact one: {sum(r.answer == r.how for r in both)} of {len(both)}"
    )
    near = [n for n in open_ if _near(n) is not None]
    lines.append(f"  open with an exact neighbour that leaves or hits: {len(near)} of {len(open_)}")
    ends = sum(r.how in ("leaves", "hit") for r in mine)
    lines.append(f"  open whose float run ends in leaving or a hit: {ends} of {len(mine)}")
    return "\n".join(lines)


# Prints:
#
#     0.1  a far third leaves the pair with E_pair <= 0: proved
#     0.2  E_pair <= 0 gives a spin bound with no d: proved
#     0.3  the old spin bound is larger by rho / d: proved
#     0.4  the sharper S1' for the 130: proved
#     B0.1  R <= S1' for all t is STAY: proved
#     B0.2  the runs: far body beyond S1' in 3 of 130, in none of 44: measured
#     B0.3  R <= S1' for all t, for each open start: sorry
#     B1.1  a J with an inside is never carried into itself: assumed
#     B1.2  energy and spin alone fence no start: proved
#     B1.3  a J that holds a box round x0: refuted
#     B1.4  a KAM torus from two nested ellipses: proved
#     B1.5  finite claims on [0, T] with bounds: proved
#     B1.6  the cost of B1.5 is about lambda T / ln 2 bits: measured
#     B2.1  each trip turns back or goes out: proved
#     B2.2  STAY <=> a margin at each turn: proved
#     B2.3  a trip's increment is small only beyond S1': sorry
#     B2.4  the re-entry map has an invariant set: sorry
#     B3.1  the open long runs stretch exponentially: measured
#     B3.2  a float fate is wrong for 13 of 71: measured
#     B4.1  for 24, more run time, not a J: measured
#     B4.2  a closed set of whole motions with no hit, for each of the 44: sorry
#     10 proved, 1 refuted, 1 assumed, 5 measured, 4 sorry
#
#     not two nested ellipses: 130
#       settled by two hours: 67 leave, 19 hit; open: 44 (34 late, 10 waiting)
#       open, by what each would need: 37 one energy, of any pair, 7 three spins
#       open and planar: 3
#       S1' / rho0: least 39, middle 118, most 62100
#       runs that passed S1' (floats): 3 of 130, 0 of the 44 open
#       open, float runs end: 17 leave, 7 hit, 20 still bound when the budget ended
#       those 20: stretch per unit of time 0.028 / 0.166 / 0.455
#       index of the least regular-looking of them: 6.6
#       regular-looking (long run, index below 4): 1152 (leaves), 1394 (leaves); of the open: 0
#       float fate equals the exact one: 58 of 71
#       open with an exact neighbour that leaves or hits: 29 of 44
#       open whose float run ends in leaving or a hit: 24 of 44
#
#     B0.3: `staying_is_to_be_in_a_bounded_set_that_is_never_left`
#     B1.1: 5.4 of `negative_energy_tree`: no funnel (Liouville)
#     B1.2: 5.5 of `negative_energy_tree`: energy and spin alone
#     B1.3: `who_leaves_nearby`: the box round a start, for every case
#     B2.1, B2.2: 5.1 of `negative_energy_tree`: STAY <=> a margin at every turn
#     B2.4, B4.2: 5.3 of `negative_energy_tree`: leaf B itself, by what each start needs
@main
def show_the_tree():
    """Each leaf and how it ends, the count of each, and what the runs of the 130 say."""
    for one in LEAVES:
        print(f"{one.id}  {one.claim}: {one.status}")
    tally = Counter(one.status for one in LEAVES)
    print(
        ", ".join(f"{tally[s]} {s}" for s in ("proved", "refuted", "assumed", "measured", "sorry"))
    )
    print()
    print(counts())
    print()
    for ids, what in SAME_AS:
        print(f"{ids}: {what}")
