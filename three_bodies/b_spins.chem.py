"""Leaf B for the starts of "three spins", taken apart: what is proved, what fails, what is left.

`leaves_a_and_c` closed A and C for J3 and left B. J3 says: at every turn of the far body beyond S1,
the pair that it left has s^2 W >= (1 + share) F, F = n (G m m')^2 / 2. A start is in the case if
each of its three pairs has a spin over that bound now (23 of the 195, 12 of them open). B asks that
the motion carry this from turn to turn. The pair's spin is not kept, only the total is. This file
cuts B into smaller claims, proves each that the prover can carry, and says for the rest why it
cannot be proved in the way tried. **It does not close B, and shows no start to stay.**

**What came out.**

- **B1, the torque of the third on a pair, is exact and proved**: the tide is at most
  G m_k r (a + b) / (a^2 b^2), at most 2 G m_k r / D^3, so the pair's spin moves at most
  2 G m_k n r^2 / D^3 a second. That is sharper by a factor r / D than the bound of the map
  (`what_could_be_kept_map`), which uses the whole pull and not its difference.
- **B2, by adding the bounds of the trips, cannot be shown for ever**
  (`a_budget_of_worst_cases_runs_out`):
  the sum of the worst-case torques grows with time at least in a line, as the pair has a width and
  the
  far body is at most 2 S away, and a start that stays has both. So this route reaches a finite
  number of trips and no more, whatever the masses.
- **B2, by the total spin, is empty where B asks anything**
  (`the_total_spin_keeps_a_floor_only_up_to_r_star`
  and `no_start_of_the_case_has_a_floor_from_the_total_spin_beyond_s1`): L = s + l, so the pair is
  over
  its bound if the far body's spin l is at most L - s*. At a turn that is R <= R* = 2 (L - s*)^2 /
  (mu^2 G M).
  For all 23 starts and all three pairs, R* is below 7.4, and B asks nothing below 16 rho0 >= 15.9.
- **B3, the handover**, is a claim only on trips on which the size falls to 20 rho0 or below
  (`far_body_cannot_change`). The runs have a handover on 0 to 77% of the trips.
- **B4, no hit between the turns**, follows from B2: the lemma r >= s^2 / (2 n k) is used at every
  time
  of a trip, with the floor lowered by the trip's drift
  (`between_turns_the_spin_floor_keeps_the_pair_apart`).
- **B5, the closure**, is `repeats`: the floor carried from trip to trip, given a budget
  (`the_floor_is_carried_when_the_drops_fit_the_budget`).

So the one claim that is left is the sum of the *signed* torques on one pair over the trips of the
one far
body beyond S1: it must never take more than s_0 - s_floor. That is B itself, in one number, and no
bound of absolute values reaches it. It needs the torque to cancel from trip to trip.

**The tree.** P: proved here. R: run, with exact bounds. N: refuted for the route named. O: open.

```text
B for J3: the floor v >= h of the pair that the far body left, at each turn beyond S1
|- B1  torque of the third on the pair, in one trip                         P
|  |- B1a   tide <= G m r (a + b) / (a^2 b^2) <= 2 G m r / D^3              P
|  `- B1b   a trip moves s by at most rate * time                           P
|- B2  the floor at turn n + 1, from turn n
|  |- B2a   by the total spin: s >= L - l, l^2 <= mu^2 G M R / 2            P
|  |- B2b   R* below 16 rho0 for all 23 starts and 3 pairs                  R
|  |- B2c   by the sum of worst cases: runs out after finitely many trips   P, N
|  `- B2d   by the signed sum of torques: never below s_0 - s_floor         O
|- B3  the far body changes between trips only when the size is <= 20 rho0  P
|  `- B3b   the floor of the new pair, which the trip did not keep with B1  O
|- B4  no hit between turns, from the floor and the drift                   P
`- B5  closure by `repeats` over the trips, given the budget                P
```

**What a reader has to check.** That B1a's three given facts are the triangle inequality and the
identity |a - b|^2 = a^2 + b^2 - 2 a . b (written out in `the_tide_on_a_pair_is_small`); that the
trip bound of B1b is for the three given distances over the whole trip (the runs bound them only at
turns, and `b_spins_map.guess_the_drift` says in floats that this guess is sometimes too narrow);
that
`b_spins_map` reads the exact rows of `data/what_could_be_kept/` and `data/b_spins/`, made by
`what_could_be_kept_map.py`.
"""

import ast
import importlib
import sys
import textwrap
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

from chemlean import *

_HERE = Path(__file__).resolve().parent
_left = use("fact_what_is_left")


def _map():
    """The helper `b_spins_map`, with the exact numbers of the starts."""
    here = str(_HERE)
    sys.path.insert(0, here)
    try:
        return importlib.import_module("b_spins_map")
    finally:
        sys.path.remove(here)


_joule = "kg m^2 s^-2"
_spin_unit = "kg m^2 s^-1"

# --- B1. The torque of the third body on a pair. ---


@theorem
def the_tide_on_a_pair_is_small():
    """B1a: the pull of the far body on the two ends of a pair differs by at most G m r (a + b) /
    (a^2 b^2), and that is at most 2 G m r / D^3 if the far body is D or more from each.

    a and b are the distances of the far body from the two, c = |a - b| the pair's width as a
    vector (so (|a| - |b|)^2 <= c^2, the triangle inequality) and p the product of the two vectors:
    c^2 = a^2 + b^2 - 2 p. The pulls are u / |u|^2 each, with u the unit vector, so the square of
    their difference over (G m)^2 is tide2 = 1/a^4 + 1/b^4 - 2 p / (a^3 b^3). Then tide2 a^4 b^4 =
    (a - b)^2 (a^2 + a b + b^2) + a b c^2, which is at most c^2 (a + b)^2. This is not the whole
    pull that the map used: the pair feels the difference of the pulls, and not their sum.
    """
    a, b, c = unknown("a", "m", above=0), unknown("b", "m", above=0), unknown("c", "m", above=0)
    dot, far = unknown("p", "m^2"), unknown("D", "m", above=0)
    tide2 = unknown("tide2", "m^-4")
    with given(
        c**2 == a**2 + b**2 - 2 * dot,
        (a - b) ** 2 <= c**2,
        tide2 * a**4 * b**4 == a**4 + b**4 - 2 * dot * a * b,
        a >= far,
        b >= far,
        example=[
            a == quantity("3 m"),
            b == quantity("4 m"),
            c == quantity("5 m"),
            dot == quantity("0 m^2"),
            tide2 == exact("337/20736") * quantity("1 m^-4"),
            far == quantity("1 m"),
        ],
    ):
        form = show(tide2 * a**4 * b**4 == (a - b) ** 2 * (a**2 + a * b + b**2) + a * b * c**2)
        first = show(
            tide2 * a**4 * b**4 <= c**2 * (a + b) ** 2,
            using=[form, (a - b) ** 2 * (a**2 + a * b + b**2) <= c**2 * (a**2 + a * b + b**2)],
        )
        second = show(
            tide2 * far**6 <= 4 * c**2, using=[first, (a + b) ** 2 * far**6 <= 4 * a**4 * b**4]
        )
        return form and first and second


_t, _t0 = unknown("t", "s"), unknown("t0", "s")
_s = unknown("s", _spin_unit)
_s0 = unknown("s at t0", _spin_unit)
_rate = unknown("s'", _joule)
_most = unknown("A", _joule, above=0)
_tick = quantity("1 s/s")


@theorem
def a_trip_moves_a_pair_spin_by_at_most():
    """B1b: if |s'| <= A at every moment of a trip, then s(t) >= s(t0) - A (t - t0).

    A = 2 G m_k n rho^2 / D^3 from B1a, with rho the widest the pair is on the trip and D the
    least the far body is from either. The pair's spin turns by n r x f with f the difference of
    the pulls, so |s'| <= n r |f| and |f|^2 <= (G m_k)^2 tide2 <= (G m_k)^2 4 r^2 / D^6. It is the
    mean value theorem, for a bound on the slope. `rho` and `D` are for the whole trip, and a
    run knows them only at the turns.
    """
    with given(
        _rate >= -_most,
        example=[
            _s == quantity("1 kg m^2 s^-1"),
            _s0 == quantity("1 kg m^2 s^-1"),
            _rate == quantity("0 kg m^2 s^-2"),
            _most == quantity("1 kg m^2 s^-2"),
            _t == quantity("0 s"),
            _t0 == quantity("0 s"),
        ],
    ):
        return lasts(
            [(_s, _rate), (_t, _tick)],
            always=[],
            never_falls=[_s - _s0 + _most * (_t - _t0) >= 0 * _s],
            throughout=[_rate >= -_most],
        )


# --- B2. The floor at the next turn. ---


@theorem
def the_total_spin_keeps_a_floor_only_up_to_r_star():
    """B2a: if at a turn the far body's spin l has l^2 <= mu^2 G M R / 2 and R <= R* = 2 (L - s*)^2
    /
    (mu^2 G M), with L >= s* >= 0, then the pair's spin s is at least s*.

    The three bodies have one total spin L about their centre, and L = (spin of the pair) + (spin
    of the far body about the pair's middle), as vectors, so |s| >= L - l. At a turn R' is across
    R, and `a_far_body_has_little_motion_at_a_turn` gives T <= mu G M / (4 R), so l^2 = 2 mu R^2 T
    <= mu^2 G M R / 2 (beyond S1 only). Then l <= L - s*, so s >= s*. L is kept, so this needs
    nothing of the motion between the turns: and it asks R <= R*, which is a size.
    """
    spin, big = unknown("s", _spin_unit), unknown("L", _spin_unit, above=0)
    far, floor = unknown("l", _spin_unit), unknown("s times", _spin_unit, above=0)
    size, star = unknown("R", "m", above=0), unknown("R times", "m", above=0)
    pull = unknown("mu^2 G M", "kg^2 m^3 s^-2", above=0)
    with given(
        spin >= big - far,
        far >= 0 * far,
        far**2 <= pull * size / 2,
        star * pull == 2 * (big - floor) ** 2,
        big >= floor,
        size <= star,
        example=[
            spin == quantity("2 kg m^2 s^-1"),
            big == quantity("3 kg m^2 s^-1"),
            far == quantity("1 kg m^2 s^-1"),
            floor == quantity("1 kg m^2 s^-1"),
            size == quantity("1 m"),
            star == quantity("2 m"),
            pull == quantity("4 kg^2 m^3 s^-2"),
        ],
    ):
        below = show(far**2 <= (big - floor) ** 2, using=[pull * size / 2 <= pull * star / 2])
        return below and show(far <= big - floor, using=[below]) and show(spin >= floor)


def _start_numbers():
    return _map().numbers()


@theorem
def no_start_of_the_case_has_a_floor_from_the_total_spin_beyond_s1():
    """B2b, run: for each of the 23 starts and each of the three pairs, R* is at most 7.4 and the
    least 16 rho0 is 15.8. So `the_total_spin_keeps_a_floor_only_up_to_r_star` promises nothing at a
    turn beyond S1 >= 16 rho0, for any start of the case, and not for any pair.

    Exact: R* is bounded above from an upper bound of L and a lower bound of s* (intervals rounded
    outward), and 16 rho0 from below, in fractions. So B2 needs the motion, and not only L.
    """
    m = _map()
    numbers = _start_numbers()
    worst, least = Fraction(0), None
    for number in numbers:
        start = m.the_start(number)
        reaches = [m.reach_of_the_total_spin(start, k) for k in range(3)]
        size = m.LEAST_SIZE * start["rho0"].lo
        if any(reach >= size for reach in reaches):
            return False
        worst = max(worst, *reaches)
        least = size if least is None else min(least, size)
    return len(numbers) == 23 and worst < Fraction(15, 2) and least > Fraction(79, 5)


_spent, _spent_next = unknown("spent"), unknown("spent next")
_count = unknown("trips")
_drop = unknown("least drop of a trip", above=0)
_budget = unknown("s_0 minus s_floor", above=0)


@theorem
def a_budget_of_worst_cases_runs_out():
    """B2c: if every trip may take at least c from the spin, and the spin has s_0 - s_floor to
    spare,
    the floor is kept for at most (s_0 - s_floor) / c trips.

    The worst-case bound of a trip, 2 G m_k n rho^2 tau / D^3 of B1b, is at least c = 2 G m_k n d^2
    tau /
    (2 S)^3 above 0 for each unit of time tau: the pair is never narrower than d at a turn
    (`a_pair_over_its_bound_keeps_this_far_apart`), and D is at most 2 S while the three stay in S.
    So
    the sum of these bounds grows with the time the motion lasts. **This route proves a finite
    horizon, and cannot prove staying for ever.** It is the reason that B2d is stated with signs.
    """
    goes = repeats(
        [(_spent, _spent_next), (_count, _count + 1)],
        start=[(_spent, 0), (_count, 0)],
        keeps=[_spent >= _count * _drop, _count >= 0],
        new=[_spent_next],
        each=[_spent_next >= _spent + _drop],
    )
    with given(_budget >= _spent, _spent >= _count * _drop):
        enough = show(_count * _drop <= _budget)
    with given(_count * _drop <= _budget):
        trips = show(_count <= _budget / _drop)
    return goes and enough and trips


# --- B3. The far body changes. ---


@theorem
def a_handover_needs_the_size_to_fall():
    """B3: while the size is at least 20 rho0, the near pair is the same pair, so the far body is.

    This is `fact_what_is_left.far_body_cannot_change`. So beyond S1 a handover happens only on a
    trip on which the size comes down to 20 rho0, and then the pair that becomes the near pair has a
    third body at its own size: B1 does not bound the spin of that pair on the trip. B3b is open.
    """
    return _left.far_body_cannot_change()


# --- B4. No hit between the turns. ---


@theorem
def between_turns_the_spin_floor_keeps_the_pair_apart():
    """B4: on a trip, if E_pair <= 0 and s(t) >= s_n - delta > 0, then r(t) >= (s_n - delta)^2 / (2
    n k).

    From `a_pair_with_spin_does_not_hit`: s^2 <= 2 n k r at each moment with E_pair <= 0. The floor
    of
    a moment is that of the turn less the drift of the trip so far
    (`a_trip_moves_a_pair_spin_by_at_most`),
    so B4 is B2 with delta in place of 0, and holds at all times and not only at turns.
    """
    n, k = unknown("n", "kg", above=0), unknown("G m1 m2", "kg m^3 s^-2", above=0)
    r, spin = unknown("r", "m", above=0), unknown("s t", _spin_unit)
    turn, drift = unknown("s_n", _spin_unit), unknown("delta", _spin_unit, above=0)
    with given(
        spin**2 <= 2 * n * k * r,
        spin >= turn - drift,
        turn - drift > 0 * turn,
        example=[
            n == quantity("1 kg"),
            k == quantity("1 kg m^3 s^-2"),
            r == quantity("1 m"),
            spin == quantity("1 kg m^2 s^-1"),
            turn == quantity("2 kg m^2 s^-1"),
            drift == quantity("1 kg m^2 s^-1"),
        ],
    ):
        return show(
            2 * n * k * r >= (turn - drift) ** 2,
            using=[spin**2 >= (turn - drift) ** 2, spin**2 <= 2 * n * k * r],
        )


# --- B5. The closure. ---

_floor, _floor_next = unknown("room", above=0), unknown("room next")
_room = unknown("s_0 minus s_floor", above=0)
_cost = unknown("drop of trip n", above=0)


@theorem
def the_floor_is_carried_when_the_drops_fit_the_budget():
    """B5: with room s_0 - s_floor above 0 and a drop of at most `room` on each trip, the room that
    is
    left after a trip is not below 0, so J holds on the next trip, for any number of trips.

    `each` is B2: the drop of trip n is at most what is left. It is what B2d has to say, and the
    prover cannot say it for a motion. It only shows that the three parts join: A (room > 0 now),
    B2 (the drop fits), and C (room >= 0 gives the margin and no hit).
    """
    return repeats(
        [(_floor, _floor_next)],
        start=[(_floor, _room)],
        keeps=[_floor >= 0 * _floor],
        new=[_floor_next],
        each=[_floor_next >= 0 * _floor],
    )


# --- What the runs say. ---


def _open_starts():
    answers = _map().fates()
    return [n for n in _start_numbers() if answers[n] in ("late", "waiting")]


@theorem
def the_runs_reach_no_turn_beyond_s1():
    """No run of an open start of the case, in up to 3000 s of motion, has a turn with R surely at
    least 16 rho0.

    So the floors that the runs saw are of turns *inside* S1, and B asks nothing there. They show
    which floors are lost where the three are close, and nothing of B's own turns.
    """
    m = _map()
    seen = [m.what_the_run_saw(number) for number in _open_starts()]
    return len(seen) == 12 and all(s is not None and s["beyond s1"] == 0 for s in seen)


def _lost_starts():
    m = _map()
    return {
        number: seen["lost"]["trip"]
        for number in _start_numbers()
        if (seen := m.what_the_run_saw(number)) is not None and seen["lost"] is not None
    }


@theorem
def some_starts_lose_a_spin_floor_inside_s1():
    """Of the 12 open starts, 7 have v < 0 surely at a turn: 100 (trip 38), 460 (26), 646 (7), 663
    (32), 1452 (67), 1492 (105), 1680 (3). The other 5 (101, 837, 1126, 1306, 1505) have v > 0 at
    every turn that the run placed, or v not surely of one sign.

    v < 0 is s^2 below s*^2 (a spin below its bound) of the pair that the far body left, with exact
    bounds. All are turns at R 2 to 6.4, inside S1, so none refutes B. They refute the floor as an
    invariant of every turn. Of the 11 settled starts, 7 of the 8 that leave and all 3 that hit have
    such a turn too (1242 was followed for 297 s only).
    """
    lost = _lost_starts()
    open_lost = {n: lost[n] for n in _open_starts() if n in lost}
    settled = {n for n in _start_numbers() if n not in _open_starts()}
    return open_lost == {100: 38, 460: 26, 646: 7, 663: 32, 1452: 67, 1492: 105, 1680: 3} and (
        settled - set(lost) == {1242}
    )


@theorem
def the_far_body_changes_often_where_the_three_are_close():
    """On 100, 837 and 1492 the near pair changes on most trips that the run placed (B3b is real);
    on 101, 460, 646, 1126 and 1505 it never does."""
    m = _map()
    seen = {n: m.what_the_run_saw(n) for n in (100, 101, 460, 646, 837, 1126, 1492, 1505)}
    often = [n for n in (100, 837, 1492) if seen[n]["handovers"] * 2 > seen[n]["turns"]]
    never = [n for n in (101, 460, 646, 1126, 1505) if seen[n]["handovers"] == 0]
    return often == [100, 837, 1492] and never == [101, 460, 646, 1126, 1505]


# --- The leaves. ---


@dataclass(frozen=True)
class Leaf:
    """One leaf: its place, what it says, its status, and the theorem that carries it."""

    name: str
    says: str
    status: str
    theorem: str


LEAVES = (
    Leaf(
        "B1a",
        "tide <= G m r (a + b) / (a^2 b^2) <= 2 G m r / D^3",
        "P",
        "the_tide_on_a_pair_is_small",
    ),
    Leaf(
        "B1b", "a trip moves s by at most rate * time", "P", "a_trip_moves_a_pair_spin_by_at_most"
    ),
    Leaf(
        "B2a",
        "s >= L - l, l^2 <= mu^2 G M R / 2: floor for R <= R*",
        "P",
        "the_total_spin_keeps_a_floor_only_up_to_r_star",
    ),
    Leaf(
        "B2b",
        "R* < 16 rho0, all 23 starts, all 3 pairs",
        "R",
        "no_start_of_the_case_has_a_floor_from_the_total_spin_beyond_s1",
    ),
    Leaf(
        "B2c",
        "sum of worst cases runs out in finitely many trips",
        "N",
        "a_budget_of_worst_cases_runs_out",
    ),
    Leaf(
        "B2d",
        "signed torques never take more than s_0 - s_floor",
        "O",
        "leaf_b2d_the_signed_torques_cancel",
    ),
    Leaf(
        "B3",
        "far body changes only if the size falls to 20 rho0",
        "P",
        "a_handover_needs_the_size_to_fall",
    ),
    Leaf(
        "B3b",
        "the floor of the new pair after a handover",
        "O",
        "leaf_b3b_the_floor_of_the_new_pair",
    ),
    Leaf(
        "B4",
        "no hit between turns from floor and drift",
        "P",
        "between_turns_the_spin_floor_keeps_the_pair_apart",
    ),
    Leaf(
        "B5",
        "closure by repeats over the trips",
        "P",
        "the_floor_is_carried_when_the_drops_fit_the_budget",
    ),
)


@theorem
def leaf_b2d_the_signed_torques_cancel():
    """B2d, the core: for the one far body k beyond S1, for every n, the sum over the first n trips
    of the signed change of the pair's spin is at least -(s_0 - s_floor).

    Absolute values will not do (`a_budget_of_worst_cases_runs_out`), and L does not reach (B2b).
    What is needed is that the torque of the far body changes sign from trip to trip so that it
    averages out. For a pair in a plane and a far body on a ring this is the averaging of the
    textbook secular theory, and it is not shown here for any start.
    """
    return sorry(
        "open: the signed sum of the torques of the far body on the near pair, over all trips"
        " beyond S1, is bounded below by -(s_0 - s_floor). No bound of absolute values reaches it"
    )


@theorem
def leaf_b3b_the_floor_of_the_new_pair():
    """B3b: when the far body changes on a trip that comes down to 20 rho0, the pair that becomes
    the near pair has its floor at the next turn. B1 does not bound its spin on that trip, as the
    third body of that pair is one of the near two, at the size of the pair itself."""
    return sorry(
        "open: after a handover the spin of the new near pair is over its bound by a fixed amount"
    )


@theorem
def every_leaf_names_a_theorem_in_this_file():
    """Each row of `LEAVES` names a theorem here, and a row marked O has one that calls `sorry`."""
    body = ast.parse(Path(__file__).read_text(encoding="utf-8")).body
    defined = {n.name: ast.unparse(n) for n in body if isinstance(n, ast.FunctionDef)}
    return all(leaf.theorem in defined for leaf in LEAVES) and all(
        "sorry(" in defined[leaf.theorem] for leaf in LEAVES if leaf.status == "O"
    )


@theorem
def the_case_is_23_starts_12_of_them_open():
    """The case has 23 starts: 8 leave, 3 hit, 12 are still open (`data/any_start_longer.csv`)."""
    m = _map()
    answers = m.fates()
    kinds = [answers[n] for n in _start_numbers()]
    return (
        len(kinds) == 23
        and kinds.count("leaves") == 8
        and kinds.count("hit") == 3
        and kinds.count("late") + kinds.count("waiting") == 12
    )


@theorem
def leaf_b_for_three_spins_is_cut_to_two_open_claims():
    """B for J3 rests on what is proved above and on two open claims, B2d and B3b."""
    return (
        every_leaf_names_a_theorem_in_this_file()
        and the_tide_on_a_pair_is_small()
        and a_trip_moves_a_pair_spin_by_at_most()
        and the_total_spin_keeps_a_floor_only_up_to_r_star()
        and no_start_of_the_case_has_a_floor_from_the_total_spin_beyond_s1()
        and a_budget_of_worst_cases_runs_out()
        and a_handover_needs_the_size_to_fall()
        and between_turns_the_spin_floor_keeps_the_pair_apart()
        and the_floor_is_carried_when_the_drops_fit_the_budget()
        and the_runs_reach_no_turn_beyond_s1()
        and some_starts_lose_a_spin_floor_inside_s1()
        and the_far_body_changes_often_where_the_three_are_close()
        and the_case_is_23_starts_12_of_them_open()
        and leaf_b2d_the_signed_torques_cancel()
        and leaf_b3b_the_floor_of_the_new_pair()
    )


def table():
    """The leaves with their status."""
    lines = []
    for leaf in LEAVES:
        lines += textwrap.wrap(
            f"{leaf.name:4} {leaf.status}  {leaf.says}", 92, subsequent_indent=" " * 8
        )
    kinds = {k: sum(1 for leaf in LEAVES if leaf.status == k) for k in "PRNO"}
    lines.append(
        f"{len(LEAVES)} leaves: {kinds['P']} proved, {kinds['R']} run,"
        f" {kinds['N']} refuted as a route,"
        f" {kinds['O']} open"
    )
    return "\n".join(lines)


# Prints:
#
#     B1a  P  tide <= G m r (a + b) / (a^2 b^2) <= 2 G m r / D^3
#     B1b  P  a trip moves s by at most rate * time
#     B2a  P  s >= L - l, l^2 <= mu^2 G M R / 2: floor for R <= R*
#     B2b  R  R* < 16 rho0, all 23 starts, all 3 pairs
#     B2c  N  sum of worst cases runs out in finitely many trips
#     B2d  O  signed torques never take more than s_0 - s_floor
#     B3   P  far body changes only if the size falls to 20 rho0
#     B3b  O  the floor of the new pair after a handover
#     B4   P  no hit between turns from floor and drift
#     B5   P  closure by repeats over the trips
#     10 leaves: 6 proved, 1 run, 1 refuted as a route, 2 open
@main
def show_the_leaves_of_b():
    """Each leaf of B for the case "three spins", with its status."""
    print(table())
