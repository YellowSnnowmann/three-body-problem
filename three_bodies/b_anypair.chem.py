"""Leaf B, for the starts where any of the three bodies can be the far one: a tree of smaller
claims.

`the_end_state` asks, for a start with E < 0 and no symmetry, for a set J that the motion carries
from turn to turn, with the margin and no hit in it. That is leaf B, and it is open. This file takes
the case "one energy, of any pair" of `what_staying_needs`: 165 of the 195 starts, 71 of them still
open, where no pair is kept by Hill's bound or by spin, so the far body may be a different one on
each trip. It breaks B into claims that are proved, called from another program, measured, or open,
and puts each run that was made on the start against them. **It proves no start to stay, and it does
not close B.**

**What came out.**

- **B is one claim at one section.** Beyond S1 the far body's energy Phi only falls while it goes
  out (`fact_what_is_left`). So if Phi <= -phi0 where a body crosses S1 outward, it turns back
  within G M / phi0, and the pair that it left keeps B / (4 R) to 16 B / (15 R) back (B3a, B3b:
  proved). So B is the claim H: **-Phi stays at least phi0 at every crossing of S1, whichever body
  crosses.** That is the Kepler map of the problem, and `the_end_state`'s J is H for sets of states
  that finite data can name. Nothing here bounds it. Its closure over the crossings is `repeats`
  (B5), with the open claim as `each`.
- **The three pairs are one condition.** At a turn beyond S1 the two pairs that hold the far body
  have E_pair >= E + 14 W / 15 (B2a: proved), so a condition on all three pairs is the one on the
  pair that was left. What a **handover** has to carry is only that, at the next turn, the new pair
  that was left has E_pair >= E + e. At the start all three pairs are above E for each of the 71
  open starts (A, with bounds).
- **The margin is the size, inverted.** At a turn beyond S1, e lies between B / (4 R) and 16 B / (15
  R), so a margin e is a size R of about B / e, and a turn beyond S1 has e <= 16 B / (15 S1). B asks
  that R_n stay bounded, and that is all it says.
- **No run reaches the region where B speaks.** S1 of `fact_what_is_left` is 53 at the least and
  10^11 at the most over the 165 starts and the three bodies as the far one, and about 10^5 in the
  middle (`scales` in `b_anypair_map.py`, exact). The largest R at a turn in any run is 0.035 S1
  (start 98, R = 10.5, S1 = 303). So the runs test the wider claim that a far body at least 3 r from
  the other two keeps its margin, and not B. Besides, B is only about starts that reach S1 (B0a),
  and "never reaches S1 + rho" is STAY for those starts.
- **The far body changes in about half of the open starts, and nested ones hardly change it.** In
  exact runs it changes in 13 of the 71 (55 handovers), in float runs, which are guesses, in 32
  (1,644 handovers), and in 34 together. The other 37 show no change in any run. By class of
  `kam_for_the_195`: of 34 nested starts, 3 change it, and of 37 whose ellipses cross, 31 do. So
  the 37 that do not change it are, in the runs, the case "one energy", and need B2c only. The 34
  that do need B2d.
- **The loss is at the handover.** From turn to turn with the same far body, u = (E_pair - E) / W
  stays within a factor of 2 in 99.8% of 33,730 float steps. Across a handover it does in 33% of
  1,644, falls below half in 34%, and below a tenth in 4%. That is where H has to be shown, and it
  is a guess.

**The tree.** P: proved here. C: a theorem of `fact_what_is_left`, called. L: plain logic. M:
measured, and it proves nothing. O: open, with a `sorry`.

```text
B, one energy of any pair (STAY and NOHIT, for J with a margin at every turn beyond S1)
|- A    all three pairs above E at x0, for the 71 open starts, run               P
|- B0   does the far body pass S1 at all?
|  |- B0a  R stays within S1 + rho for ever (STAY), or a first crossing comes     L
|  `- B0b  no run has a turn beyond 0.035 S1                                      M
|- B1   after a turn beyond S1 the far body falls to S1                           C
|- B2   the handover: from the fall to the next crossing of S1
|  |- B2a  the two pairs that hold the far body keep 14 W / 15, so three pairs
|  |       are one condition                                                      P
|  |- B2b  one far body at a crossing, and not another in the trip                C
|  |- B2c  the same body goes out again (k' = k)                                  O  as "one energy"
|  |- B2d  a new body goes out (k' != k)                                          O  new here
|  `- B2e  across a handover u moves far more than with the same body            M
|- B3   from a crossing to the next turn
|  |- B3a  Phi <= -phi0 at the crossing: a turn within G M / phi0                 P
|  `- B3b  the margin there is between B / (4 R) and 16 B / (15 R)                P
|- B4   no two within d, at the turns and between them                            O  with every case
|- B5   the induction over the crossings: losses that add up to the room          P  `each` is H
`- H     the whole of B at one section: -Phi >= phi0 at every crossing             O
```

**What it shares.** B1, B2b, B3a, B3b, B4, and B5 say the same in every case, as they do not look at
which body is far: B3a, B3b, and B5 are written for one number -Phi and so serve "one energy", three
spins, planar, nested, and comparable starts alike. B2c is the step of "one energy". B2a and B2d are
new here, and B2d is the one claim that the single-pair cases lack. H is the claim to put in the
trees of the other cases. B4 is the C2 and C3 of `leaves_a_and_c`.

**What the runs are.** `b_anypair_exact.py` follows each of the 71 with the exact steps of
`what_could_be_kept_map` (rows of u with bounds, in `data/b_anypair/`), to 2,400 s on the clock: 60
ended, to a time of 2 to 12,303 s, and 11 never finished a step in an hour and have no rows. A turn
is counted only if R >= 3 r there, so the far body is the one that is not in the nearest pair.
`b_anypair_map.py` follows them in floats (a step of Dormand and Prince, 10^-11) to 600 s of
processor time: 36 reached it, in 33 one body passed R = 10^4 with no turn (a guess that it leaves),
and in 2 the step shrank to nothing, so floats see a hit (317 and 1743). Floats are not the exact
motion: for 1129 the floats see a pair at 6e-4 at t = 134, and the exact run to t = 652 sees no hit.
So the float counts say how often the far body changes, and nothing about which start.

**What a reader has to check.** That `fact_what_is_left` says what B1, B2b, and B3a call, and that
the two givens of B3b are those of `leaves_a_and_c` (checked to be defined there). That the far body
of the runs is the one of the nearest pair, and that the exact rows hold for every turn in a window
(`what_could_be_kept_map`). That `scales` follows `the_spin_of_the_far_body_is_bounded`. The sizes
and counts above are read from `data/b_anypair_cases.csv` by the theorems below."""

import ast
import csv
import textwrap
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

from chemlean import *

_HERE = Path(__file__).resolve().parent
_rests = use("what_staying_rests_on")
_left = use("fact_what_is_left")

_joule = "kg m^2 s^-2"
_pull_unit = "kg m^3 s^-2"

# --- 1. From a crossing of S1 to the next turn: explicit, and proved. ---

_K = unknown("G M", "m^3 s^-2", above=0)
_phi0 = unknown("phi0", "m^2 s^-2", above=0)
_phi_x = unknown("Phi at the crossing", "m^2 s^-2")
_phi_t = unknown("Phi at the turn", "m^2 s^-2")
_R = unknown("R at the turn", "m", above=0)
_C = unknown("C", "m^4 s^-2", above=0)


@theorem
def a_far_body_with_energy_below_zero_at_a_crossing_turns_back_within_this_size():
    """B3a: if Phi <= -phi0 < 0 where the far body crosses S1 outward, its next turn has R <= G M /
    phi0.

    Phi = R'^2 / 2 - G M / R + C / (2 R^2) never rises while R' >= 0
    (`a_far_body_that_goes_out_has_a_slowly_changing_energy`), so at the turn Phi <= -phi0. There R'
    = 0 and C > 0, so Phi = -G M / R + C / (2 R^2) >= -G M / R. So G M / R >= phi0."""
    with given(
        _phi_x <= -_phi0,
        _phi_t <= _phi_x,
        _phi_t == -_K / _R + _C / (2 * _R**2),
        example=[
            _phi0 == quantity("1 m^2 s^-2"),
            _phi_x == quantity("-1 m^2 s^-2"),
            _phi_t == quantity("-1 m^2 s^-2"),
            quantity("4 m^3 s^-2") == _K,
            quantity("2 m") == _R,
            quantity("8 m^4 s^-2") == _C,
        ],
    ):
        return (
            show(_R * _phi0 <= _K)
            and _left.a_far_body_that_goes_out_has_a_slowly_changing_energy()
            and _left.a_far_body_in_a_bounded_stretch_turns_back()
        )


@theorem
def a_far_body_that_has_turned_back_comes_below_S1_here():
    """B1: after a turn beyond S1 the far body falls to S1 and below, if the size stays out of
    reach.

    The theorem of `fact_what_is_left`, called. It is the first part of a trip: nothing about the
    handover is needed for it, and it holds for each of the three bodies as the far one.
    """
    return _left.a_far_body_that_has_turned_back_comes_below_S1()


@theorem
def one_body_is_far_at_a_crossing():
    """B2b: when the size is above 20 rho0 there is one near pair, and so one far body, and which it
    is cannot change while the size stays above that.

    `far_body_cannot_change` and `a_distance_is_near_or_far_and_never_between`, called. So at a
    crossing of S1, which is far above 20 rho0 (S1 >= 2 C / K >= 12 rho = 24 rho0), the body that
    goes out is one body, and the trip out has one far body from the crossing to the turn."""
    return _left.far_body_cannot_change() and _left.a_distance_is_near_or_far_and_never_between()


_margin = unknown("e at the turn", _joule, above=0)
_big = unknown("B", _pull_unit, above=0)
_far_motion = unknown("T of the far body at the turn", _joule, above=0)
_pull = unknown("U of the far body at the turn", _joule, above=0)
_s1 = unknown("S1", "m", above=0)


@theorem
def a_margin_at_a_turn_beyond_S1_is_the_size_of_the_turn_inverted():
    """B3b: at a turn at R >= S1, the margin e is between B / (4 R) and 16 B / (15 R).

    e = U - T (energy of the whole, `_sum` of `what_staying_rests_on`), U the pull of the far body
    on the pair, T its motion about them. Below: T <= B / (4 R) at a turn
    (`a_far_body_has_little_motion_at_a_turn`) and U >= B / (2 R) (`at_a_turn_the_pair_keeps_back`
    takes each of the two within 2 R), so e >= B / (4 R). Above: T >= 0 and each of the two is at
    least 15 R / 16 away (`the_far_body_is_far_from_each_at_a_turn`), so U <= 16 B / (15 R). So R is
    bounded exactly if e is bounded away from 0 (that is `staying_is_the_margin_at_every_turn`), and
    a turn beyond S1 has e <= 16 B / (15 S1)."""
    with given(
        _margin == _pull - _far_motion,
        _far_motion <= _big / (4 * _R),
        _pull >= _big / (2 * _R),
        _pull <= 16 * _big / (15 * _R),
        _s1 <= _R,
        example=[
            _margin == quantity("0.65 kg m^2 s^-2"),
            _pull == quantity("0.75 kg m^2 s^-2"),
            _far_motion == quantity("0.1 kg m^2 s^-2"),
            _big == quantity("1.5 kg m^3 s^-2"),
            quantity("2 m") == _R,
            _s1 == quantity("1 m"),
        ],
    ):
        below = show(_margin >= _big / (4 * _R))
        above = show(_margin <= 16 * _big / (15 * _R))
        layer = show(_margin <= 16 * _big / (15 * _s1), using=[1 / _s1 >= 1 / _R])
        return below and above and layer


_x = unknown("minus Phi at a crossing", "m^2 s^-2")
_x0 = unknown("minus Phi at the first crossing", "m^2 s^-2")
_spent = unknown("what the trips have lost", "m^2 s^-2")
_lost_now = unknown("what this trip loses", "m^2 s^-2")
_least = unknown("phi0", "m^2 s^-2", above=0)


@theorem
def losses_that_add_up_to_less_than_the_room_keep_the_margin_for_every_trip():
    """B5: if -Phi is at least phi0 at the first crossing, and the trips lose no more than the room
    x0 - phi0 in all, then -Phi is at least phi0 at every crossing, whichever body crosses.

    This is `repeats`, over the crossings of S1 and not over the turns, with one number: -Phi of the
    body that goes out, which is the same number for each of the three bodies. A trip is the fall
    back, the passage in the middle, and the next trip out. The step is the worst case: -Phi falls
    by what the trip loses. **`each` is the open claim**: that what the trips lose is at least 0 and
    adds up to at most the room, `spent + loss <= x0 - phi0`. It holds with no loss at all (a kept
    number) and with losses that can be summed, as for an invariant torus. Nothing here shows that
    it holds for any start, and it is `the_kick_at_the_middle_is_bounded`, said as a sum."""
    with given(
        _x0 >= _least,
        example=[
            _x0 == quantity("2 m^2 s^-2"),
            _least == quantity("1 m^2 s^-2"),
        ],
    ):
        return repeats(
            [(_x, _x - _lost_now), (_spent, _spent + _lost_now)],
            start=[(_x, _x0), (_spent, 0 * _x0)],
            keeps=[_x + _spent == _x0, _spent >= 0 * _x0, _x >= _least],
            new=[_lost_now],
            each=[_lost_now >= 0 * _x0, _spent + _lost_now <= _x0 - _least],
        )


_w = unknown("W equals minus E", _joule, above=0)
_other = unknown("E of a pair that holds the far body", _joule)
_other_pull = unknown("G m m' of that pair", _pull_unit, above=0)
_other_gap = unknown("distance in that pair", "m", above=0)
_other_motion = unknown("motion of that pair", _joule, above=0)


@theorem
def at_a_turn_beyond_S1_the_two_pairs_that_hold_the_far_body_are_far_above_E():
    """B2a: at a turn at R >= S1, each pair that holds the far body has E_pair - E >= 14 W / 15.

    The far body is at least 15 R / 16 from each of the two
    (`the_far_body_is_far_from_each_at_a_turn`), so E_pair >= -G m m' / (15 R / 16), as the motion
    of a pair is at least 0. S1 is at least 8 rho = 16 G P / W, and G m m' <= G P, so 16 G m m' <= W
    R and G m m' / (15 R / 16) <= W / 15. So all three pairs have E_pair >= E + min(e, 14 W / 15) at
    a turn, e of the pair that was left. The condition on three pairs at once is the one on the pair
    that the far body left: the other two hold for nothing. What has to hold at a **handover** is
    only that, at the next turn, the pair that is then left has E_pair >= E + e. The pairs that hold
    the old far body are two of the three at that turn, and the pair that is left then has one of
    them."""
    with given(
        _other == _other_motion - _other_pull / _other_gap,
        _other_gap >= 15 * _R / 16,
        _R * _w >= 16 * _other_pull,
        example=[
            _other == quantity("0 kg m^2 s^-2"),
            _other_motion == quantity("0.2 kg m^2 s^-2"),
            _other_pull == quantity("3 kg m^3 s^-2"),
            _other_gap == quantity("15 m"),
            quantity("16 m") == _R,
            _w == quantity("3 kg m^2 s^-2"),
        ],
    ):
        return show(
            _other + _w >= 14 * _w / 15,
            using=[
                _other_pull / _other_gap <= 16 * _other_pull / (15 * _R),
                16 * _other_pull / (15 * _R) <= _w / 15,
            ],
        )


# --- 3. What is open. ---


@theorem
def the_far_body_that_goes_out_next_has_a_bound_on_its_energy():
    """H, the core of leaf B in the case "one energy, of any pair": one number at one section.

    Let x0 have E < 0 and no two within d. Take the section S of the states where some body k has
    R_k = S1 and R_k' > 0, with the other two within 2 rho0 of each other. Then there is phi0 > 0
    with Phi_k <= -phi0 at **every** state of S that the motion from x0 reaches, whichever k it is.
    Here Phi_k = R_k'^2 / 2 - G M / R_k + C / (2 R_k^2), as in `fact_what_is_left`.

    H is enough for B, by the two theorems above: B3a gives the next turn and the size G M / phi0,
    and B3b the margin. It is stated at crossings of S1 and not at turns, because beyond S1 the
    energy of the far body only falls, so it needs no step between a crossing and its turn. It is a
    statement about the map that sends a state of S to the next one, which is the Kepler map of the
    problem. Nothing in the folder bounds that map for any start in two or three directions with no
    symmetry. The sets J of `the_end_state` are H written for a set of states that finite data
    could name. H is not shown to be needed for STAY, only to be enough for it.
    """
    return sorry(
        "open: for an exact start with E < 0 and no hit, a number phi0 > 0 such that, at every"
        " crossing of S1 outward by a body k, with the other two within 2 rho0 of each other,"
        " R'^2 / 2 - G M / R + C / (2 R^2) of that body is at most -phi0"
    )


@theorem
def the_kick_at_the_middle_is_bounded():
    """H for the same far body again, and H for a new one, as the two ways to read B5's `each`.

    **Same body (B2c).** The body k that turned comes back and goes out again. The pair is the same,
    so this is the step of the case "one energy", and what a Hill bound would give. **New body
    (B2d).** After the passage a body k' other than k goes out. Its pair holds k and one of the two
    that held k before. By
    `at_a_turn_beyond_S1_the_two_pairs_that_hold_the_far_body_are_far_above_E`, that pair had E_pair
    >= E + 14 W / 15 at the turn before, so it has margin to spare there, and it has to keep e after
    the passage. Only the new body is a claim that the one-energy case lacks. Neither is shown, and
    the runs below are what is known of them."""
    return sorry(
        "open: the trip from a crossing of S1 outward by k, back, through the middle, and out by k'"
        " (k' = k, or k' another body), loses at most a summable part of -Phi"
    )


@theorem
def no_two_are_near_at_the_turns_and_none_hit_between():
    """B4: for all t no two bodies are within d. For J2 this is C2 and C3 of `leaves_a_and_c`.

    A margin of energy gives no distance (`leaf_c2_for_an_energy_margin`), and the turns say nothing
    of what comes between them (`leaf_b2_no_hit_between_the_turns`). The same claim as in every
    case without a symmetry. The runs below see 18 of the open starts come within 1/1000 between
    turns, in floats.
    """
    return sorry(
        "open: for the start, no two bodies come within d at any time, which no margin at the turns"
        " gives"
    )


@theorem
def either_the_size_stays_within_S1_or_there_is_a_first_crossing():
    """B0, plain logic: the size R of the far body stays at most S1 + rho for ever, or it does not.

    In the first case the three stay (`the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_
    size`: the largest distance is within rho of R), and leaf B has nothing to carry: STAY holds
    with S = S1 + rho. In the second there is a first crossing, and from it on the far body of each
    trip is the body of H. So B is only about the starts that reach S1, and the proof of "never
    reaches S1 + rho" is as hard, for such a start, as STAY itself."""
    return all(stays or crosses for stays, crosses in ((True, False), (False, True)))


# --- 4. The starts, and what the runs saw. ---


def _table(name):
    """The rows of a file of `data/`."""
    with (_HERE / "data" / name).open(newline="") as file:
        return list(csv.DictReader(file))


def cases():
    """The starts of "one energy, of any pair", with what the runs of `b_anypair_map.py` found."""
    return _table("b_anypair_cases.csv")


def is_open(row):
    """True if two hours did not end the start (`late`), or had not ended it (`waiting`)."""
    return row["answer"] in ("late", "waiting")


def far_body_class(row, kind):
    """For `kind` "exact" or "float": `changes` if that run saw two turns in a row with different
    far bodies, `same` if it saw two or more turns and none changed, and `few` if it saw fewer. A
    turn is one with R at least 3 r, so the far body is the one that is not in the nearest pair."""
    changes, turns = int(row[f"{kind} changes"] or 0), int(row[f"{kind} turns"] or 0)
    return "changes" if changes else "same" if turns >= 2 else "few"


def changes(row):
    """True if the exact run or the float run saw the far body change."""
    return "changes" in (far_body_class(row, "exact"), far_body_class(row, "float"))


def _count(rows, kind):
    found = [far_body_class(row, kind) for row in rows]
    return {name: found.count(name) for name in ("changes", "same", "few")}


@theorem
def the_case_is_165_starts_and_71_of_them_are_open():
    """The rows of `data/b_anypair_cases.csv` are the starts that `what_staying_needs.csv` gives
    "one energy, of any pair", and the answers are those of `any_start_longer.csv`: 67 leave, 27
    hit, and 71 are open (55 late, 16 waiting)."""
    need = {
        r["number"]
        for r in _table("what_staying_needs.csv")
        if r["what is left"] == "one energy, of any pair"
    }
    longer = {r["number"]: r["answer"] for r in _table("any_start_longer.csv")}
    rows = cases()
    answers = [row["answer"] for row in rows]
    return (
        {row["number"] for row in rows} == need
        and all(longer[row["number"]] == row["answer"] for row in rows)
        and len(rows) == 165
        and (answers.count("leaves"), answers.count("hit")) == (67, 27)
        and (answers.count("late"), answers.count("waiting")) == (55, 16)
    )


@theorem
def all_three_pairs_have_energy_above_E_at_each_open_start():
    """A for the three pairs at once, run: E_pair - E is above 0 for each of the pairs 01, 02, 12 at
    the 71 open starts, with bounds on every number (`margin_signs` of `b_anypair_map.py`). By
    `at_a_turn_beyond_S1_the_two_pairs_that_hold_the_far_body_are_far_above_E` the other two pairs
    keep that at a turn, so what a handover has to carry is the one pair that is left."""
    return all(row["signs at x0"] == "+++" for row in cases() if is_open(row))


@theorem
def no_run_has_a_turn_near_S1():
    """B0, measured: of the 165 starts, no turn that a run saw, in floats or in exact steps, has R
    of even a twentieth of S1 of that far body (`scales` of `b_anypair_map.py`, exact, least over
    the energy bounds). The greatest share is 0.035 (start 98: R = 10.5, S1 = 303 with body 0
    far). So no run is in the region where leaf B speaks, and no run tests it. What they test is the
    wider claim that a far body, one that is at least 3 r from the other two, keeps the margin.
    """
    worst = Fraction(0)
    for row in cases():
        for body in range(3):
            size = Fraction(row[f"S1 least, far {body}"])
            for kind in ("float", "exact"):
                worst = max(worst, Fraction(row[f"{kind} most R, far {body}"]) / size)
    return Fraction(34, 1000) < worst < Fraction(5, 100)


def steps():
    """Two turns in a row in the float runs, as (open, same body, u after / u before)."""
    state = {row["number"]: is_open(row) for row in cases()}
    out = []
    for row in _table("b_anypair_steps.csv"):
        before, after = Fraction(row["u before"]), Fraction(row["u after"])
        if before > 0:
            out.append(
                (state[row["number"]], row["far before"] == row["far after"], after / before)
            )
    return out


@theorem
def the_margin_moves_far_more_across_a_handover_than_with_the_same_far_body():
    """B2e, measured in floats, so a guess: from one turn to the next with the same far body, u =
    (E_pair - E) / W is almost kept, and with a new far body it is not. Over the 71 open starts the
    ratio u after / u before is within 0.5 and 2 for the same far body in 99 of 100, and for a new
    one in fewer than 4 of 10. This says where the loss is, which is what H bounds. It is no bound.
    """
    same = [r for o, s, r in steps() if o and s]
    hand = [r for o, s, r in steps() if o and not s]

    def inside(found):
        return Fraction(sum(Fraction(1, 2) <= r <= 2 for r in found), len(found))

    return (
        inside(same) > Fraction(9, 10)
        and inside(hand) < Fraction(6, 10)
        and len(same) > 10 * len(hand)
    )


# --- 5. The tree, as rows. ---


@dataclass(frozen=True)
class Leaf:
    """One leaf: where it is, what it says, how it stands, and the theorem that carries it.

    P is proved here by the prover. C is a theorem of another program, called here. M is measured,
    and proves nothing. L is plain logic. O is open, and its theorem calls `sorry`."""

    name: str
    says: str
    status: str
    theorem: str


LEAVES = (
    Leaf(
        "A",
        "all three pairs above E at x0, run",
        "P",
        "all_three_pairs_have_energy_above_E_at_each_open_start",
    ),
    Leaf(
        "B0a",
        "R stays within S1 + rho, or a first crossing comes",
        "L",
        "either_the_size_stays_within_S1_or_there_is_a_first_crossing",
    ),
    Leaf("B0b", "no run has a turn near S1", "M", "no_run_has_a_turn_near_S1"),
    Leaf(
        "B1",
        "after a turn beyond S1 the far body falls to S1",
        "C",
        "a_far_body_that_has_turned_back_comes_below_S1_here",
    ),
    Leaf(
        "B2a",
        "three pairs at a turn: two are free",
        "P",
        "at_a_turn_beyond_S1_the_two_pairs_that_hold_the_far_body_are_far_above_E",
    ),
    Leaf("B2b", "one far body at a crossing", "C", "one_body_is_far_at_a_crossing"),
    Leaf("B2c", "the same body goes out again", "O", "the_kick_at_the_middle_is_bounded"),
    Leaf("B2d", "a new body goes out", "O", "the_kick_at_the_middle_is_bounded"),
    Leaf(
        "B2e",
        "the margin across a handover, floats",
        "M",
        "the_margin_moves_far_more_across_a_handover_than_with_the_same_far_body",
    ),
    Leaf(
        "B3a",
        "from a crossing: a turn, within G M / phi0",
        "P",
        "a_far_body_with_energy_below_zero_at_a_crossing_turns_back_within_this_size",
    ),
    Leaf(
        "B3b",
        "the margin at that turn, B / R",
        "P",
        "a_margin_at_a_turn_beyond_S1_is_the_size_of_the_turn_inverted",
    ),
    Leaf(
        "B4",
        "no two within d, at turns and between",
        "O",
        "no_two_are_near_at_the_turns_and_none_hit_between",
    ),
    Leaf(
        "B5",
        "the induction over the crossings",
        "P",
        "losses_that_add_up_to_less_than_the_room_keep_the_margin_for_every_trip",
    ),
    Leaf(
        "H",
        "the whole of B at one section",
        "O",
        "the_far_body_that_goes_out_next_has_a_bound_on_its_energy",
    ),
)


@theorem
def every_leaf_names_a_theorem_in_this_file():
    """Each row of `LEAVES` names a theorem defined here, a row marked O has a theorem that calls
    `sorry`, and the two theorems of `leaves_a_and_c` that B3b takes as given are defined there."""
    body = ast.parse(Path(__file__).read_text(encoding="utf-8")).body
    defined = {n.name: ast.unparse(n) for n in body if isinstance(n, ast.FunctionDef)}
    there = ast.parse((_HERE / "leaves_a_and_c.chem.py").read_text(encoding="utf-8")).body
    named = {n.name for n in there if isinstance(n, ast.FunctionDef)}
    return (
        all(leaf.theorem in defined for leaf in LEAVES)
        and all("sorry(" in defined[leaf.theorem] for leaf in LEAVES if leaf.status == "O")
        and {"a_far_body_has_little_motion_at_a_turn", "the_far_body_is_far_from_each_at_a_turn"}
        <= named
    )


# --- 6. What it comes to. ---


def table():
    """The leaves with their status, and the counts of the runs."""
    lines = []
    for leaf in LEAVES:
        lines += textwrap.wrap(
            f"{leaf.name:4} {leaf.status}  {leaf.says}", 92, subsequent_indent=" " * 8
        )
    kinds = {k: sum(1 for leaf in LEAVES if leaf.status == k) for k in "PCLMO"}
    claims = len({leaf.theorem for leaf in LEAVES if leaf.status == "O"})
    lines.append(
        f"{len(LEAVES)} leaves: {kinds['P']} proved, {kinds['C']} called, {kinds['L']} logic,"
        f" {kinds['M']} measured, {kinds['O']} open (in {claims} claims)"
    )
    rows = cases()
    open_rows = [row for row in rows if is_open(row)]
    lines.append(f"the case: {len(rows)} starts, {len(open_rows)} open")
    for kind in ("exact", "float"):
        found = _count(open_rows, kind)
        lines.append(
            f"far body in the {kind} runs of the open starts: {found['changes']} change,"
            f" {found['same']} never, {found['few']} too few turns"
        )
    for name in ("nested", "split, ellipses cross"):
        group = [row for row in open_rows if row["class"] == name]
        moved = [row for row in group if changes(row)]
        lines.append(f"  {name}: {len(group)} open starts, {len(moved)} change it in some run")
    lines.append(
        f"in some run: {sum(changes(row) for row in open_rows)} change, "
        f"{sum(not changes(row) for row in open_rows)} do not"
    )
    return "\n".join(lines)


@theorem
def the_far_body_changes_in_34_of_the_71_open_starts_and_in_31_of_the_37_with_crossing_ellipses():
    """B2, counted: in some run the far body changes in 34 of the 71 open starts (13 in exact runs,
    32 in float runs, 11 in both), in 3 of 34 nested ones and 31 of 37 whose ellipses cross. The
    other 37 never change it in a run. That counts what the runs saw. It does not say that those 37
    never will: the exact runs reach 12,303 s at most, with a median of 344 s."""
    open_rows = [row for row in cases() if is_open(row)]
    exact = [row for row in open_rows if far_body_class(row, "exact") == "changes"]
    floats = [row for row in open_rows if far_body_class(row, "float") == "changes"]
    both = [row for row in exact if row in floats]
    nested = [row for row in open_rows if row["class"] == "nested"]
    cross = [row for row in open_rows if row["class"] != "nested"]
    return (
        (len(open_rows), len(exact), len(floats), len(both)) == (71, 13, 32, 11)
        and sum(changes(row) for row in open_rows) == 34
        and (len(nested), sum(changes(row) for row in nested)) == (34, 3)
        and (len(cross), sum(changes(row) for row in cross)) == (37, 31)
    )


# Prints:
#
#     A    P  all three pairs above E at x0, run
#     B0a  L  R stays within S1 + rho, or a first crossing comes
#     B0b  M  no run has a turn near S1
#     B1   C  after a turn beyond S1 the far body falls to S1
#     B2a  P  three pairs at a turn: two are free
#     B2b  C  one far body at a crossing
#     B2c  O  the same body goes out again
#     B2d  O  a new body goes out
#     B2e  M  the margin across a handover, floats
#     B3a  P  from a crossing: a turn, within G M / phi0
#     B3b  P  the margin at that turn, B / R
#     B4   O  no two within d, at turns and between
#     B5   P  the induction over the crossings
#     H    O  the whole of B at one section
#     14 leaves: 5 proved, 2 called, 1 logic, 2 measured, 4 open (in 3 claims)
#     the case: 165 starts, 71 open
#     far body in the exact runs of the open starts: 13 change, 35 never, 23 too few turns
#     far body in the float runs of the open starts: 32 change, 38 never, 1 too few turns
#       nested: 34 open starts, 3 change it in some run
#       split, ellipses cross: 37 open starts, 31 change it in some run
#     in some run: 34 change, 37 do not
@main
def show_the_tree():
    """The leaves with their status, and how often the far body changes in the runs."""
    print(table())
