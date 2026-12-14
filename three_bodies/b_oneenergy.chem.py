"""Leaf B for the starts where Hill keeps one pair: the far body is the same on every trip.

`the_end_state` reduces STAY and NOHIT to three leaves over the turns of the far body beyond S1.
For a start whose sub-claim is *one energy* (`data/what_staying_needs.csv`, 7 starts of the 195),
Hill's test (`tree_who_can_leave`) keeps one pair for ever, so only one body, k, can leave. This
file takes leaf B for those starts apart, until each piece is proved, assumed (a textbook theorem,
with its source), run on the real starts, or open. **It proves no start to stay.** The one claim
that is left open is named at the end.

```text
B   one energy: STAY and NOHIT for each of the 7 starts
|- B0  Hill keeps the pair {i, j} for ever, so the far body k is the same on every trip
|       exact for each start (`what_is_left_to_show`); the first-time step is by hand in
|       `tree_who_can_leave`                                                  proved, in words
|- B1  STAY <=> u_n >= e at each turn n of body k beyond S1, for one e > 0   proved, in
|  |   (u = (E_pair - E) / W, `at_a_turn_the_pair_keeps_back`)               `what_staying_rests_on`
|  |- B1a  u = - E_far / W: the margin is how bound the far body is                 proved here
|  |- B1b  u >= e at ALL times of a trip holds k within G m_k (m_i + m_j) / (e W)
|  |       of one end of the pair, so it turns again                                 proved here
|  `- B1c  u >= e at turn n gives a next turn n + 1                               OPEN: a part of B2
|- B2  u_n >= e for every turn n: the one number
|  |- B2a  E_pair' = n v . tide, only the third moves the pair's energy             proved here
|  |- B2b  |E_pair'| <= n V G m_k (1 / r_ik^2 + 1 / r_jk^2)                         proved here
|  |- B2c  over a trip of time t, |E_pair moves| <= L t                             proved here
|  |- B2d  u_{n+1} >= u_n - d_n, and the sum of all d_n <= u_0 - e,
|  |       give u_n >= e for all n                                                proved, `repeats`;
|  |                                                                              the sum is assumed
|  |- B2e  the decrements d_n have a sum below u_0                                  OPEN: THE CORE
|  `- B2f  exact bounds on u at the turns that a run reaches                        run, below
|- B3  NOHIT: for all t, no two are within d
|  |- B3a  a hit of the pair that k left is a hit of all three, within 2 d          proved here
|  |- B3b  spin not 0 keeps a size, so no pair but Hill's comes within 1/2500 m     proved, in words
|  |- B3c  at one moment the pair has r >= s^2 / (2 n k) if E_pair <= 0             proved, in
|  |                                                                                `leaves_a_and_c`
|  `- B3d  s and E_pair of the pair keep that at all times: no hit between turns    OPEN
`- B4  B0, B1, B2, B3 give STAY and NOHIT                                           proved here
```

**What the sub-claim says.** With the pair i, j and the far body k, E = E_pair + T_far - V_far,
where T_far is the motion of k about the middle of the pair (reduced mass) and V_far its pull with
the pair. So u = (E_pair - E) / W = (V_far - T_far) / W: a margin e > 0 at each turn of k is the
same as an energy of k, about the pair, at most -e W (B1a). That energy is not kept: only the sum
E_pair + E_far is. Each trip of k moves the energy from one to the other by the pull of k on the
two ends of the pair, and B2a to B2c say how much at most. B2d says what would be enough: the loss
adds up to less than the margin at the first turn. B2e, that it does, is the claim itself seen for
this case, and it is not shown here, for any start.

**What the runs add** (`b_oneenergy_map.py`, exact steps of `settled_by`). For each start that is
not already settled, the turns of k that the run could place, with bounds on u, v, R, and r at
each, and over each stretch between two turns: a bound on how far u can move (the rate of B2b,
summed over the steps), the least R, and the least r. They are **measured and prove nothing** about
the turns that come after the last. `summary` reads them with fractions only. No followed turn is
beyond S1 (R >= 16 G P / W), so B1 as written is not even asked of them: the margin at those
turns is a margin of a start that has not yet come to the part of the motion where B applies.

**What is joined by reading.** That the vectors of B2b are those of B2a: a = x_i - x_k and b = x_j
- x_k are the vectors from the far body to the two ends. That B1b is the lower-case form of the
iff of `at_a_turn_the_pair_keeps_back`, and that the table of runs is that of the files named.
"""

import ast
import csv
import importlib
import sys
from dataclasses import dataclass
from fractions import Fraction
from math import isqrt
from pathlib import Path
from types import SimpleNamespace

from chemlean import *

_sundman = use("fact_sundman")
_HERE = Path(__file__).resolve().parent
_DATA = _HERE / "data"
_joule = "kg m^2 s^-2"
_pull_unit = "kg m^3 s^-2"


# --- B1a and B1b. The margin is how bound the far body is. ---

_pair_energy = unknown("E_pair", _joule)
_far_motion = unknown("T_far", _joule, above=0)
_far_pull = unknown("V_far", _joule, above=0)
_total = unknown("E", _joule)
_lost = unknown("W", _joule, above=0)


@theorem
def b1a_the_margin_is_how_bound_the_far_body_is():
    """u W = E_pair - E = V_far - T_far, so u >= e is T_far - V_far <= -e W.

    E is the energy of motion of the pair about its middle, less its pull, plus that of the far body
    about the middle (reduced masses, so the cross terms are 0 about the common centre), less the
    pull of the far body with the two ends. That sum is the split `kepler` of `kam_map.py` uses.
    """
    with given(_total == _pair_energy + _far_motion - _far_pull, _lost == -_total):
        return show(_pair_energy - _total == _far_pull - _far_motion) and show(
            _pair_energy + _lost == _far_pull - _far_motion
        )


@theorem
def b1b_a_margin_at_all_times_holds_the_far_body():
    """If E_pair - E >= e W at a time, then k is within L = G m_k (m_i + m_j) / (e W) of an end.

    T_far >= 0, so V_far >= e W. V_far = G m_k m_i / r_ik + G m_k m_j / r_jk, and if both r are
    above L it is below G m_k (m_i + m_j) / L = e W. So not both are above L. If the margin holds at
    all times of a trip, k never goes more than L + (the width of the pair) from the middle, so it
    turns again (R is bounded, and it cannot go on growing). This is for ALL times and not for the
    turns, which is what B1c asks of the turns alone and what no program here shows.
    """
    strength = unknown("G", "m^3 kg^-1 s^-2", above=0)
    far, one, two = (unknown(n, "kg", above=0) for n in ("m_k", "m_i", "m_j"))
    d1, d2 = unknown("r_ik", "m", above=0), unknown("r_jk", "m", above=0)
    reach = unknown("L", "m", above=0)
    margin = unknown("e W", _joule, above=0)
    with given(
        reach * margin == strength * far * (one + two),
        d1 > reach,
        d2 > reach,
        example=[
            strength == quantity("1 m^3 kg^-1 s^-2"),
            far == quantity("1 kg"),
            one == quantity("1 kg"),
            two == quantity("1 kg"),
            reach == quantity("2 m"),
            margin == quantity("1 kg m^2 s^-2"),
            d1 == quantity("3 m"),
            d2 == quantity("3 m"),
        ],
    ):
        return show(
            strength * far * one / d1 + strength * far * two / d2 < margin,
            using=[
                strength * far * one / d1 < strength * far * one / reach,
                strength * far * two / d2 < strength * far * two / reach,
                strength * far * one / reach + strength * far * two / reach == margin,
            ],
        )


# --- B2a to B2c. How far a trip can move the energy of the pair. ---

_raw = use("interacting_bodies")
_strength = unknown("G", "m^3 kg^-1 s^-2", above=0)
_masses = [unknown(f"m{i}", "kg", above=0) for i in (1, 2, 3)]


def _arrow(name, unit):
    return [unknown(name + way, unit) for way in "xyz"]


def _less(one, other):
    return [a - b for a, b in zip(one, other, strict=True)]


def _dot(one, other):
    return sum(a * b for a, b in zip(one, other, strict=True))


def _cross(p, q):
    return [p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0]]


_places = [_arrow(f"x{i}", "m") for i in (1, 2, 3)]
_speeds = [_arrow(f"v{i}", "m/s") for i in (1, 2, 3)]


def _motion():
    """Newton's law for the three, with the pulls of the library, as rates."""
    three = [_raw.body(m, x, v) for m, x, v in zip(_masses, _places, _speeds, strict=True)]
    pull = _raw.gravity(_strength)
    rates = []
    for one in three:
        pulls = [pull(one, other) for other in three if other is not one]
        gain = [sum(forces) / one.mass for forces in zip(*pulls, strict=True)]
        rates += [*zip(one.place, one.velocity, strict=True), *zip(one.velocity, gain, strict=True)]
    return rates


@theorem
def b2a_only_the_third_moves_the_pairs_energy():
    """For the pair 1, 2 and the third body 3: E_pair' = n v . tide, with v = v2 - v1, n the reduced
    mass, and tide = G m3 ((x1 - x3) / r13^3 - (x2 - x3) / r23^3).

    The pull of the two on each other cancels in E_pair, as it does for two bodies alone. What is
    left is the difference of the pulls of body 3 on the two ends.
    """
    way, pace = _less(_places[1], _places[0]), _less(_speeds[1], _speeds[0])
    one, two, three = _masses
    share = one * two / (one + two)
    near = sqrt(_dot(way, way))
    to1, to2 = _less(_places[0], _places[2]), _less(_places[1], _places[2])
    far1, far2 = sqrt(_dot(to1, to1)), sqrt(_dot(to2, to2))
    with given(near > 0, far1 > 0, far2 > 0):
        energy = share * _dot(pace, pace) / 2 - _strength * one * two / near
        tide = [
            _strength * three * (a / far1**3 - b / far2**3) for a, b in zip(to1, to2, strict=True)
        ]
        return show(change(energy, _motion()) == share * _dot(pace, tide))


def _bounded_dot(p, q, long_p, long_q):
    """|p . q| <= |p| |q|, for any two arrows, from the identity of Lagrange: |p|^2 |q|^2 less
    (p . q)^2 is |p x q|^2. The two lengths are given as numbers that are above 0."""
    k = _cross(p, q)
    return show(
        (long_p * long_q) ** 2 >= _dot(p, q) ** 2,
        using=[_dot(k, k) >= 0 * long_p**2 * long_q**2],
    )


_a, _b, _t = _arrow("a", "m"), _arrow("b", "m"), _arrow("t", "m s^-2")
_v = _arrow("v", "m/s")


def _example(names, values, unit):
    return [x == quantity(f"{q} {unit}") for x, q in zip(names, values, strict=True)]


@theorem
def b2b_one_two_two_arrows_are_not_closer_than_opposite():
    """a . b >= - |a| |b|: from the identity of Lagrange, |a|^2 |b|^2 less (a . b)^2 is |a x b|^2,
    which is not below 0, so (|a| |b|)^2 >= (a . b)^2."""
    ra, rb = unknown("|a|", "m", above=0), unknown("|b|", "m", above=0)
    example = [ra == quantity("5 m"), rb == quantity("1 m")]
    example += _example(_a, (3, 0, 4), "m") + _example(_b, (1, 0, 0), "m")
    with given(ra**2 == _dot(_a, _a), rb**2 == _dot(_b, _b), example=example):
        k = _cross(_a, _b)
        square = show((ra * rb) ** 2 >= _dot(_a, _b) ** 2, using=[_dot(k, k) >= 0 * ra**2 * rb**2])
        return square and show(
            _dot(_a, _b) >= -ra * rb, using=[(ra * rb) ** 2 >= _dot(_a, _b) ** 2]
        )


@theorem
def b2b_two_the_tide_is_at_most_the_sum_of_the_two_pulls():
    """With a, b the arrows from k to the two ends, A = 1 / |a|^3, B = 1 / |b|^3 and the tide
    t = G m_k (A a - B b): |t| <= G m_k S, with S = A |a| + B |b| = 1 / |a|^2 + 1 / |b|^2.

    |t|^2 = (G m_k)^2 (A^2 |a|^2 + B^2 |b|^2 - 2 A B a . b), and a . b >= - |a| |b| (the theorem
    before, taken as given here). A and B are the inverse cubes, so S = 1 / |a|^2 + 1 / |b|^2..
    """
    ra, rb = unknown("|a|", "m", above=0), unknown("|b|", "m", above=0)
    big_a, big_b = unknown("A", "m^-3", above=0), unknown("B", "m^-3", above=0)
    gm = unknown("G m_k", "m^3 s^-2", above=0)
    reach = unknown("S", "m^-2", above=0)
    example = [
        ra == quantity("5 m"),
        rb == quantity("1 m"),
        big_a == quantity("0.008 m^-3"),
        big_b == quantity("1 m^-3"),
        reach == quantity("1.04 m^-2"),
        gm == quantity("1 m^3 s^-2"),
    ]
    example += _example(_a, (3, 0, 4), "m") + _example(_b, (1, 0, 0), "m")
    with given(
        ra**2 == _dot(_a, _a),
        rb**2 == _dot(_b, _b),
        _dot(_a, _b) >= -ra * rb,
        reach == big_a * ra + big_b * rb,
        example=example,
    ):
        tide = [gm * (big_a * x - big_b * y) for x, y in zip(_a, _b, strict=True)]
        spare = show(
            big_a * big_b * (_dot(_a, _b) + ra * rb) >= 0 * big_a * big_b * ra * rb,
            using=[_dot(_a, _b) + ra * rb >= 0 * ra * rb],
        )
        same = show(
            (gm * reach) ** 2 - _dot(tide, tide)
            == 2 * gm**2 * big_a * big_b * (_dot(_a, _b) + ra * rb)
        )
        return spare and same and show(_dot(tide, tide) <= (gm * reach) ** 2)


@theorem
def b2b_three_the_pair_gains_energy_at_most_this_fast():
    """For a speed v with |v| <= V and a tide t with |t| <= T: |v . t| <= V T.

    (v . t)^2 <= |v|^2 |t|^2 by Lagrange, then the square root. With T = G m_k S of the theorem
    before and the positive number n multiplied on, this is B2b: |E_pair'| <= n V G m_k (1 / r_ik^2
    + 1 / r_jk^2), as E_pair' = n v . t (B2a).
    """
    fast, long_t = unknown("V", "m/s", above=0), unknown("T", "m s^-2", above=0)
    example = [fast == quantity("1 m/s"), long_t == quantity("1 m s^-2")]
    example += _example(_v, (1, 0, 0), "m/s") + _example(_t, (1, 0, 0), "m s^-2")
    with given(_dot(_v, _v) <= fast**2, _dot(_t, _t) <= long_t**2, example=example):
        k = _cross(_v, _t)
        both = show(
            (fast * long_t) ** 2 >= _dot(_v, _t) ** 2,
            using=[
                _dot(k, k) >= 0 * fast**2 * long_t**2,
                _dot(_v, _v) * _dot(_t, _t) <= fast**2 * long_t**2,
                _dot(_v, _v) * _dot(_t, _t) >= _dot(_v, _t) ** 2,
            ],
        )
        up = show(_dot(_v, _t) <= fast * long_t, using=[(fast * long_t) ** 2 >= _dot(_v, _t) ** 2])
        down = show(
            _dot(_v, _t) >= -fast * long_t, using=[(fast * long_t) ** 2 >= _dot(_v, _t) ** 2]
        )
        return both and up and down


_clock = unknown("clock", "s")
_energy, _rate = unknown("E_pair at t", _joule), unknown("E_pair'", "kg m^2 s^-3")
_energy0 = unknown("E_pair at the start of the trip", _joule)
_most = unknown("L", "kg m^2 s^-3", above=0)
_course = [(_clock, quantity("1")), (_energy, _rate)]


@theorem
def _a_slow_number_cannot_run_far():
    """E - E0 + L t and E0 - E + L t do not fall, if |E'| <= L."""
    return lasts(
        _course,
        always=[],
        never_falls=[
            _energy - _energy0 + _most * _clock >= 0,
            _energy0 - _energy + _most * _clock >= 0,
        ],
        throughout=[_rate <= _most, _rate >= -_most],
    )


@theorem
def _so_the_trip_is_short():
    """From the two numbers that do not fall: |E - E0| <= L t."""
    with given(
        _energy - _energy0 + _most * _clock >= 0,
        _energy0 - _energy + _most * _clock >= 0,
    ):
        return show(_energy - _energy0 <= _most * _clock) and show(
            _energy0 - _energy <= _most * _clock
        )


@theorem
def b2c_a_trip_moves_the_pairs_energy_by_at_most_its_length_times_the_rate():
    """If |E_pair'| <= L throughout a trip, then after a time t, E_pair has moved by at most L t.

    L is the bound of B2b, taken at the least distances that the whole trip has. So the trip has no
    bound of its own: it needs a floor on how near k comes to each end of the pair, and on the
    speed of the pair, for the whole of the trip. Both are what B3d and B1b ask for.
    """
    return joined(
        [_a_slow_number_cannot_run_far, _so_the_trip_is_short],
        _course,
        always=[_energy - _energy0 <= _most * _clock, _energy0 - _energy <= _most * _clock],
        start=[_energy == _energy0, _clock == 0 * _clock],
        throughout=[_rate <= _most, _rate >= -_most],
    )


# --- B2d. What would be enough: the losses add up to less than the margin. ---

_u, _spent = unknown("u at turn n"), unknown("sum of the d_m comma m less n")
_first, _all, _floor = unknown("u at turn 0"), unknown("D"), unknown("e")
_drop, _share = unknown("d_n"), unknown("delta_n")


@theorem
def b2d_losses_that_add_up_to_less_than_the_margin_keep_u_above_e():
    """If u_{n+1} >= u_n - delta_n, delta_n >= 0, and the sums of the delta_n stay at most D, then
    u_n >= u_0 - D at every turn n, so u_n >= e if u_0 - D >= e.

    `u'` is `u - d` with d at most delta (a gain is a negative d). **The sums staying at most D is
    assumed** (the `each` line): it is B2e. What is shown is the induction. With D and u_0 as in
    the table of `summary`, B2e is a statement about the whole motion, which nobody has.
    """
    with given(_first - _all >= _floor, _all >= 0 * _all):
        return repeats(
            [(_u, _u - _drop), (_spent, _spent + _share)],
            start=[(_u, _first), (_spent, 0 * _first)],
            keeps=[_u + _spent >= _first, _spent >= 0 * _first, _u >= _first - _all],
            new=[_drop, _share],
            each=[_drop <= _share, _share >= 0 * _first, _spent + _share <= _all],
        )


# --- B3a and B3b. Which pair can hit. ---


@theorem
def b3a_a_hit_of_a_pair_with_the_far_body_is_a_hit_of_all_three():
    """Hill gives r_ij < r_ik <= r_jk, at all times. If r_ik < d, then r_ij < d, and by the
    triangle r_jk <= r_ik + r_ij < 2 d. So the only hit that does not bring all three within 2 d is
    one of the pair that Hill keeps."""
    near, mid, wide = (unknown(n, "m", above=0) for n in ("r_ij", "r_ik", "r_jk"))
    reach = unknown("d", "m", above=0)
    with given(near < mid, mid <= wide, wide <= mid + near, mid < reach):
        return show(near < reach) and show(wide < 2 * reach)


# --- The leaves that no program here shows. ---


@theorem
def b1c_a_margin_at_a_turn_gives_a_next_turn():
    """B1c: u_n >= e at turn n of k beyond S1 gives turn n + 1 of k, and u_{n+1} >= e'.

    Hill makes the far body the same on each trip, so the turns are those of one body, and the map
    from one turn to the next is one map P of a section of the energy level of three bodies. A
    margin at the turn does not stop k from leaving in the trip (E_far < 0 at the turn does not
    keep E_far < 0): that needs B2e. The same statement as `leaf_b_carries_J` of the general tree,
    for the J that is {u >= e} and a fixed body.
    """
    return sorry(
        "open: for each of the 6 starts that are not settled, k turns on each trip beyond S1. The"
        " exact claim: for all n, turn n exists beyond S1, and u_n >= e for one e > 0"
    )


@theorem
def b2e_the_losses_of_the_trips_add_up_to_less_than_the_margin():
    """B2e, THE CORE: there are delta_n >= 0 with u_{n+1} >= u_n - delta_n, and the sum of all
    delta_n below u_0 - e. Or, said weakly: u_n >= e for all n.

    The weak form is STAY itself (B1). The strong form is one way to show it. `summary` shows why it
    is not a safe one: the losses that the run can bound for one trip are as big as the margin, and
    the observed ones do not shrink from trip to trip. A proof would need that over many trips the
    pair's energy does not drift down, and it is that, for a motion that is not near a torus,
    that nobody has (note 7).
    """
    return sorry(
        "open: for each of the 6 starts, inf over turns n of u_n is above 0. No bound d_n on a"
        " trip is known that is summable, and the observed bounds do not shrink"
    )


@theorem
def b3d_the_pairs_spin_and_energy_keep_it_apart_at_all_times():
    """B3d: for all t, r_ij(t) >= d. With B3c (at each moment, E_pair <= 0 gives r >= s^2 / (2 n
    k)) it is enough that for all t, E_pair(t) <= 0 and s(t) >= s_min > 0. The same statement as
    `leaf_b2_no_hit_between_the_turns` of `leaves_a_and_c`, for the pair that Hill keeps.

    A pair's spin is not kept; only the sum of all three is. Its rate is
    |s'| <= n r G m_k (1 / r_ik^2 + 1 / r_jk^2), as in `what_could_be_kept_map.py`, so over a
    trip it moves by at most L t as the
    energy does, and the same trouble follows: a bound for one trip, and none for the sum.
    """
    return sorry(
        "open: for each of the 6 starts, there is d > 0 with r_ij(t) >= d for all t. 314 hits"
        " within 1/1000 m at 984.96 s, so for it the claim is false at d = 1/1000"
    )


# --- The runs. ---


def _fraction(text):
    return Fraction(text)


def _read(name):
    path = _DATA / "b_oneenergy" / f"{name}.csv"
    with path.open(newline="") as file:
        return list(csv.DictReader(file))


def _numbers():
    """The starts with `one energy` in `data/what_staying_needs.csv`, and their answer."""
    with (_DATA / "what_staying_needs.csv").open(newline="") as file:
        needs = {r["number"]: r for r in csv.DictReader(file) if r["what is left"] == "one energy"}
    with (_DATA / "any_start_longer.csv").open(newline="") as file:
        longer = {r["number"]: r["answer"] for r in csv.DictReader(file)}
    return [(int(n), longer[n], needs[n]) for n in sorted(needs, key=int)]


def _kam(number):
    with (_DATA / "kam_for_the_195.csv").open(newline="") as file:
        return next(r for r in csv.DictReader(file) if r["number"] == str(number))


def summary(number):
    """What the run of `b_oneenergy_map.py` found for one start, as fractions. `None` if no run.

    `drop` is the most that u fell from one turn to the next, as an upper bound (u_n most less
    u_{n+1} least), `moved` the bound of B2b summed over the steps, as a share of W. `carried` is
    how many turns the first u, less the sum of `moved` up to there, stays above 0.
    """
    try:
        rows = _read(number)
    except FileNotFoundError:
        return None
    if not rows:
        return None
    least = [_fraction(r["u least"]) for r in rows]
    most = [_fraction(r["u most"]) for r in rows]
    drops = [most[i] - least[i + 1] for i in range(len(rows) - 1)]
    moved = [_fraction(r["u moved"]) for r in rows]
    carried, budget = 0, least[0]
    for step in moved[1:]:
        budget -= step
        if budget <= 0:
            break
        carried += 1
    half = len(drops) // 2
    early = max(drops[:half] or [Fraction(0)])
    late = max(drops[half:] or [Fraction(0)])
    return SimpleNamespace(
        turns=len(rows),
        until=_fraction(rows[-1]["before"]),
        same_body={(r["pair"], r["far"]) for r in rows},
        first=(least[0], most[0]),
        least_u=min(least),
        worst_drop=max(drops or [Fraction(0)]),
        early_drop=early,
        late_drop=late,
        moved_least=min(moved[1:] or [Fraction(0)]),
        carried=carried,
        pair_reached=min(_fraction(r["r reached"]) for r in rows),
        far_reached=min(_fraction(r["R reached"]) for r in rows),
        whole=all(r["whole"] == "yes" for r in rows[1:]),
        spin_least=min(_fraction(r["v least"]) for r in rows),
        far_most=max(_fraction(r["R most"]) for r in rows),
    )


# --- B3b. The floor on the size. ---


def _root(x, up=False):
    """A fraction next to the square root of x: at most it, or with `up` at least it."""
    unit = 10**40
    low = Fraction(isqrt(x.numerator * unit**2 // x.denominator), unit)
    return low + Fraction(1, unit) if up else low


def _drawn(number):
    """The start with this number, as `any_start_map` draws it: (mass, place, velocity)."""
    here = str(_HERE)
    sys.path.insert(0, here)
    try:
        return importlib.import_module("any_start_map").draw("litmas", number)
    finally:
        sys.path.remove(here)


def _floor(number):
    """A fraction L with R(t) >= L for as long as no two have met, by `fact_sundman`, and d* = L
    / (2 sqrt(P)). G = 1, and the masses add up to M = 1. Each root and each quotient is rounded
    the safe way. D is cut to a fraction that is not above it, which is a D too: each condition
    on D is that it is small.
    """
    rows = _drawn(number)
    mass = [Fraction(m) for m, _, _ in rows]
    place, speed = (
        [[Fraction(x) for x in row[k]] + [Fraction(0)] * (3 - len(row[k])) for row in rows]
        for k in (1, 2)
    )
    for arrows in (place, speed):
        middle = [sum(mass[i] * arrows[i][k] for i in range(3)) for k in range(3)]
        arrows[:] = [[a[k] - middle[k] for k in range(3)] for a in arrows]

    def dot(one, other):
        return sum(a * b for a, b in zip(one, other, strict=True))

    def across(one, other):
        (a, b, c), (x, y, z) = one, other
        return [b * z - c * y, c * x - a * z, a * y - b * x]

    turning = [across(place[i], speed[i]) for i in range(3)]
    spin = [sum(mass[i] * turning[i][k] for i in range(3)) for k in range(3)]
    c2 = dot(spin, spin)
    size2 = sum(mass[i] * dot(place[i], place[i]) for i in range(3))
    half = sum(mass[i] * dot(place[i], speed[i]) for i in range(3))
    moving = sum(mass[i] * dot(speed[i], speed[i]) for i in range(3)) / 2
    pairs = ((0, 1, 2), (0, 2, 1), (1, 2, 0))
    apart = [
        dot(*[[a - b for a, b in zip(place[i], place[j], strict=True)]] * 2) for i, j, _ in pairs
    ]
    pulls = [mass[i] * mass[j] for i, j, _ in pairs]
    energy_low = moving - sum(p / _root(r) for p, r in zip(pulls, apart, strict=True))
    energy_high = moving - sum(p / _root(r, up=True) for p, r in zip(pulls, apart, strict=True))
    assert sum(mass) == 1 and energy_high < 0 < c2
    total = sum(pulls)
    d = min(c2 / (64 * total), min(pulls) / -energy_low)
    d = Fraction(int(d * 10**20), 10**20)
    floors = [c2 / ((half**2 + c2) / _root(size2) + 2 * -energy_low * _root(size2, up=True))]
    for i, j, k in pairs:
        pm, two = mass[i] * mass[j], mass[i] + mass[j]
        mu, mu3 = pm / two, mass[k] * two
        k2 = 8 * pm / (mu3 * d) + 8 / d
        top = mu * pm * d + 2 * mu3**2 * d**2 * k2 + c2
        star = top / (_root(mu3) * d) + 2 * -energy_low * _root(mu3 + mu, up=True) * d
        floors.append(c2 / star)
    floors.append(_root(min(mass[k] * (1 - mass[k]) for k in range(3))) * d)
    least = min(floors)
    return SimpleNamespace(size=least, near=least / (2 * _root(total, up=True)), c2=c2)


@theorem
def b3b_a_start_with_spin_keeps_a_size_so_only_the_hill_pair_can_hit():
    """With spin c not 0 the size of a start has a floor L, made from the start, for as long as no
    two have met (Sundman 1912; shown in `fact_sundman`). A hit within d of a pair that Hill does
    not keep is a hit of all three within 2 d (B3a). Then the sum of m_i m_j r_ij^2, over M = 1,
    is at most 4 P d^2, and so R <= 2 d sqrt(P). So for d < L / (2 sqrt(P)) there is none.

    For each of the 6 starts that are not settled, L / (2 sqrt(P)) is above 1/2500 m, worked out
    here with fractions from the start. So for each of them, only the pair that Hill keeps can ever
    come within 1/2500 m. It says nothing of that pair: that is B3d. Nor of a d above the floor:
    the 1/1000 m at which 314 hits is above some of these.

    **What stood here before was false**: it said that the size depends on c, G, and the masses
    alone. `fact_sundman.a_small_size_with_spin_and_energy_below_0` shows that it does not.
    Note 30 found it. The sum over the pairs, and the join with B3a, are by reading.
    """
    open_ones = [number for number, answer, _ in _numbers() if answer != "hit"]
    return (
        len(open_ones) == 6
        and all(_floor(n).near > Fraction(1, 2500) for n in open_ones)
        and all(_floor(n).c2 == Fraction(_kam(n)["c^2"]) for n in open_ones)
        and _sundman.lagrange_and_jacobi()
        and _sundman.two_parts_of_one_body_make_its_square()
        and _sundman.cauchy_in_four()
        and _sundman.sundman_inequality()
        and _sundman.sundmans_function_moves_as_the_size_does()
        and _sundman.a_low_h_holds_the_size_up()
        and _sundman.a_small_size_makes_a_tight_pair()
        and _sundman.a_tight_pair_near_the_third_stays_tight()
        and _sundman.a_tight_pair_bends_the_size_up()
        and _sundman.at_the_door_h_is_at_most_this()
        and _sundman.the_radius_bends_in_by_at_most_this()
        and _sundman.a_third_that_goes_fast_enough_keeps_going()
        and _sundman.a_fast_third_keeps_the_pair_tight()
        and _sundman.a_small_size_with_spin_and_energy_below_0()
        and b3a_a_hit_of_a_pair_with_the_far_body_is_a_hit_of_all_three()
    )


@dataclass(frozen=True)
class Leaf:
    """One leaf of the tree: where it is, what it claims, how it ends, and the theorem for it."""

    id: str
    claim: str
    status: str
    theorem: str


LEAVES = (
    Leaf(
        "B0",
        "Hill keeps one pair, the far body is the same",
        "proved",
        "seven_starts_need_one_energy_and_one_of_them_hit",
    ),
    Leaf(
        "B1a",
        "u is minus the far body's energy over W",
        "proved",
        "b1a_the_margin_is_how_bound_the_far_body_is",
    ),
    Leaf(
        "B1b",
        "a margin at all times holds the far body",
        "proved",
        "b1b_a_margin_at_all_times_holds_the_far_body",
    ),
    Leaf(
        "B1c",
        "a margin at a turn gives a next turn",
        "sorry",
        "b1c_a_margin_at_a_turn_gives_a_next_turn",
    ),
    Leaf(
        "B2a", "only the third moves E_pair", "proved", "b2a_only_the_third_moves_the_pairs_energy"
    ),
    Leaf(
        "B2b",
        "the rate of E_pair is at most this",
        "proved",
        "b2b_three_the_pair_gains_energy_at_most_this_fast",
    ),
    Leaf(
        "B2c",
        "a trip moves E_pair by at most L t",
        "proved",
        "b2c_a_trip_moves_the_pairs_energy_by_at_most_its_length_times_the_rate",
    ),
    Leaf(
        "B2d",
        "losses that add up to less than the margin",
        "proved",
        "b2d_losses_that_add_up_to_less_than_the_margin_keep_u_above_e",
    ),
    Leaf(
        "B2e",
        "the losses of the trips add up: THE CORE",
        "sorry",
        "b2e_the_losses_of_the_trips_add_up_to_less_than_the_margin",
    ),
    Leaf(
        "B3a",
        "a hit with the far body is a hit of all three",
        "proved",
        "b3a_a_hit_of_a_pair_with_the_far_body_is_a_hit_of_all_three",
    ),
    Leaf(
        "B3b",
        "only the Hill pair can come within 1/2500",
        "proved",
        "b3b_a_start_with_spin_keeps_a_size_so_only_the_hill_pair_can_hit",
    ),
    Leaf(
        "B3d",
        "no hit of the Hill pair at any time",
        "sorry",
        "b3d_the_pairs_spin_and_energy_keep_it_apart_at_all_times",
    ),
)


@theorem
def every_leaf_names_a_theorem_here_and_each_open_one_has_a_sorry():
    """`LEAVES` names theorems of this file, and a leaf that is not proved has a `sorry`."""
    body = ast.parse(Path(__file__).read_text()).body
    defined = {n.name: ast.unparse(n) for n in body if isinstance(n, ast.FunctionDef)}
    return all(leaf.theorem in defined for leaf in LEAVES) and all(
        "sorry(" in defined[leaf.theorem] for leaf in LEAVES if leaf.status != "proved"
    )


@theorem
def seven_starts_need_one_energy_and_one_of_them_hit():
    """The table has 7 starts with `one energy`: 314 hit, 6 are not settled. None has a symmetry."""
    rows = _numbers()
    answers = [a for _, a, _ in rows]
    with (_DATA / "what_staying_needs.csv").open(newline="") as file:
        every = {r["number"]: r["symmetry"] for r in csv.DictReader(file)}
    return (
        len(rows) == 7
        and answers.count("hit") == 1
        and all(a in ("late", "waiting") for a in answers if a != "hit")
        and all(every[str(n)] == "none" for n, _, _ in rows)
    )


def _hill_share(number):
    """K / (4 G^2 P^3 / M) of the start, at least, as a fraction (G = 1, M = 1). Above 1, the rough
    test of `tree_who_can_leave` already keeps the closest pair. K = -2 E c^2, with E bounded by
    `data/what_could_be_kept/starts.csv`. Below 1, the sharp test is what keeps it."""
    with (_DATA / "b_oneenergy" / "starts.csv").open(newline="") as file:
        scale = next(r for r in csv.DictReader(file) if r["start"] == str(number))
    row = _kam(number)
    masses = [Fraction(m) for m in row["masses"].split()]
    products = masses[0] * masses[1] + masses[0] * masses[2] + masses[1] * masses[2]
    return -2 * Fraction(scale["E most"]) * Fraction(row["c^2"]) / (4 * products**3 / sum(masses))


def _far_over_rho0(number, found):
    """The most that R reached in the run, over rho0 = G P / W. B asks for 16 or more."""
    with (_DATA / "b_oneenergy" / "starts.csv").open(newline="") as file:
        scale = next(r for r in csv.DictReader(file) if r["start"] == str(number))
    return found.far_most / Fraction(scale["rho0 least"])


def table():
    """Three lines for each start: what it is, what the run followed, and what that says."""
    out = []
    for number, answer, _ in _numbers():
        row = _kam(number)
        found = summary(number)
        out.append(
            f"{number:>5} {answer:<7} plane {row['plane']:<3} {row['class']}, far {row['far']},"
            f" masses {row['masses']}"
        )
        if found is None:
            out.append("      (no run)")
            continue
        out.append(
            f"      Hill K ratio {float(_hill_share(number)):.2f} (sharp test needed),"
            f" {found.turns} turns to {float(found.until):.0f} s,"
            f" R / rho0 at most {float(_far_over_rho0(number, found)):.1f}"
        )
        out.append(
            f"      least u {float(found.least_u):.4f}, worst drop {float(found.worst_drop):.4f},"
            f" B2b bound >= {float(found.moved_least):.2f},"
            f" turns carried {found.carried}"
        )
    return "\n".join(out)


# Prints:
#     B0   Hill keeps one pair, the far body is the same: proved
#     B1a  u is minus the far body's energy over W: proved
#     B1b  a margin at all times holds the far body: proved
#     B1c  a margin at a turn gives a next turn: sorry
#     B2a  only the third moves E_pair: proved
#     B2b  the rate of E_pair is at most this: proved
#     B2c  a trip moves E_pair by at most L t: proved
#     B2d  losses that add up to less than the margin: proved
#     B2e  the losses of the trips add up: THE CORE: sorry
#     B3a  a hit with the far body is a hit of all three: proved
#     B3b  only the Hill pair can come within 1/2500: proved
#     B3d  no hit of the Hill pair at any time: sorry
#
#       314 hit     plane no  nested, far 1, masses 1/36 7/36 7/9
#           Hill K ratio 0.34 (sharp test needed), 50 turns to 502 s, R / rho0 at most 1.3
#           least u 0.4422, worst drop 0.0030, B2b bound >= 1.46, turns carried 0
#       341 late    plane yes nested, far 1, masses 13/69 13/69 43/69
#           Hill K ratio 0.38 (sharp test needed), 6 turns to 285 s, R / rho0 at most 7.1
#           least u 0.0720, worst drop 0.0285, B2b bound >= 2.43, turns carried 0
#       376 late    plane yes nested, far 2, masses 135/523 274/523 114/523
#           Hill K ratio 0.41 (sharp test needed), 12 turns to 94 s, R / rho0 at most 5.9
#           least u 0.0647, worst drop 0.0012, B2b bound >= 1.45, turns carried 0
#      1102 late    plane no  nested, far 0, masses 5/27 1/18 41/54
#           Hill K ratio 0.40 (sharp test needed), 18 turns to 1170 s, R / rho0 at most 4.3
#           least u 0.1575, worst drop 0.0012, B2b bound >= 1.93, turns carried 0
#      1544 late    plane no  nested, far 2, masses 2/27 43/54 7/54
#           Hill K ratio 0.36 (sharp test needed), 2 turns to 288 s, R / rho0 at most 10.6
#           least u 0.0577, worst drop 0.0003, B2b bound >= 1.26, turns carried 0
#      1947 waiting plane no  nested, far 1, masses 11/96 1/6 23/32
#           Hill K ratio 0.38 (sharp test needed), 6 turns to 210 s, R / rho0 at most 6.1
#           least u 0.0854, worst drop 0.0005, B2b bound >= 1.34, turns carried 0
#      1987 waiting plane yes nested, far 2, masses 107/309 46/103 64/309
#           Hill K ratio 0.42 (sharp test needed), 5 turns to 264 s, R / rho0 at most 15.8
#           least u 0.0302, worst drop 0.0004, B2b bound >= 1.82, turns carried 0
@main
def one_energy_tree():
    """The leaves, how each ends, and what the runs reached for each start."""
    for leaf in LEAVES:
        print(f"{leaf.id:<4} {leaf.claim}: {leaf.status}")
    print()
    print(table())
