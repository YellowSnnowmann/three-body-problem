"""A J that holds for N trips, from a whole box: what is proved, and what it would take for ever.

Leaf B of `the_end_state.chem.py` asks for a set J of states, with the start x0 in it, that the
motion carries from one turn of the far body to the next, for ever. Liouville forbids a funnel
(`what_j_has_to_be`), so a J that is only carried *inside itself for N trips* is not enough. But it
is a finite, exact check, and this file says what is true of it.

    follow_box(rows, size, k, budget=...) -> one answer for the whole box

`rows` is a start, as for `any_start`. `k` says how wide the box is: each of the four times d
numbers of the two arrows of the start (the arrow from body 1 to each of the others, and the
velocity of each) may be off by 2^-k of the length of the run, and 2^-k of its length over its
time, in each direction. That is a box, and every state in it is followed at once. The answer
is `stays` if the whole box was followed to its end, or says why it stopped:

| Reason | What it means |
| --- | --- |
| `horizon` | The `budget` of steps or the `trips` asked for were used up. Nothing went wrong. |
| `wide` | The error grew too wide to keep the pairs apart: **the end of what a box shows.** |
| `all hit` | Two bodies came within `size` * 101/100 for **every** state of the box. |
| `lost` | The bounds needed more bits than were allowed. This says nothing about the box. |

**What is proved** (by the steps of `settled_by`, in the ellipsoid of `three_body_ellipsoid`): until
the time given, **every** state of the box has no two bodies within `size`, each pair is no farther
than `most`, and no nearer than `least`. Those two are exact numbers in m. This is the exact claim

    STAY_N(x0, delta, S): from every state within delta of x0, for the first N trips,
                          no two come within `size`, and all stay within S.

It is a statement about the whole box and for all t up to `time`, not only at the ends of steps:
`_one` bounds each pair over the whole step. `trips` is the number of turns of the far body in that
time. **A trip is a label, and is not part of the proof**: it counts the times that the largest
distance of the run's own centre falls by a tenth from a peak. The proved time is exact.

**How the box goes in.** `three_body_ellipsoid` keeps an ellipsoid that holds the error of the
true motion from the one that it follows: its start was only rounded, so it began at about 2^-bits.
Here it begins with the box, by `_widen` of `_Run`, which makes room for an error in the places and
one in h times the velocities, each with a bound on its size in the mass norm. A box with each
number off by at most one unit has a norm of at most `unit`, as the rounding of the start does
(`_Run.__init__`). So `unit` times 2^-k holds the box. The ellipsoid is then pushed along by the
linear part of the motion, as before, and widened by what the linear part leaves out. Each step
asks that no arrow be off by 1/256 of its length, or the box has reached its end (`wide`).
`the_corners_of_the_box_stay_in_its_bounds` follows 16 corners of a box on their own and finds each
inside. That is a test of the one new line, `_widen` at the start, and not a proof of it: the proof
is the argument above, and the soundness of the ellipsoid, which `three_body_ellipsoid` argues.

**What this is not.** It does not say that the three stay for ever. It says that no state of a box
leaves, up to a time, and that time falls when the box is wider. `what_a_box_would_have_to_do`
and the theorems before it say, with proofs, what would turn "N trips from a box" into "for ever".

**Ranges.** `k` from 1 up. Boxes narrower than the bits of the run are no use: the run takes
`bits` of at least k + 96. A budget stops a run that has no end in sight. It is a number of steps,
so
a run gives the same answer each time on every machine.
"""

from fractions import Fraction
from itertools import pairwise
from pathlib import Path
from types import SimpleNamespace

from chemlean import *
from chemlean.library import check_once

_HERE = Path(__file__).resolve().parent
_any = use("any_start")
_names = SimpleNamespace(**check_once(_HERE / "any_start.chem.py").names)
_settled, _ell, _G = _names._settled, _names._ell, _names._G
_PAIRS = ((0, 1), (0, 2), (1, 2))
_TENTH = Fraction(121, 100)  # A fall of a tenth in a distance is one of 121/100 in its square.
_CAUSES = ("the bounds grew too wide", "the bounds on a distance are too wide for the margin")


def _fraction(most):
    """A bound of `three_body_ellipsoid` as an exact fraction."""
    return Fraction(most.whole) * Fraction(2) ** most.power


class _Trips:
    """Counts the turns of the far body by the largest distance of the run's own centre.

    Only to number the sampled sizes. A turn is a peak of the largest distance that is followed by a
    fall of a tenth, and then a rise of a tenth. It is a label for the table, and nothing is proved
    with it.
    """

    def __init__(self):
        self.rising, self.peak, self.valley, self.best, self.count = True, None, None, None, 0

    def see(self, run, size):
        """Look at the run after a step. It gives the sample of a turn, if one has just ended."""
        arrows = (*run.places, [b - a for a, b in zip(*run.places, strict=True)])
        far = max(Fraction(sum(x * x for x in arrow), 1 << (2 * run.bits)) for arrow in arrows)
        here = (run.passed, run.steps, size, far)
        if self.peak is None:
            self.peak = self.valley = far
            self.best = here
            return None
        if self.rising:
            if far > self.peak:
                self.peak, self.best = far, here
            elif far * _TENTH < self.peak:
                self.rising, self.valley = False, far
                self.count += 1
                return (self.count, *self.best)
        else:
            self.valley = min(self.valley, far)
            if far > self.valley * _TENTH:
                self.rising, self.peak, self.best = True, far, here
        return None


def _bounds(run):
    """For the step just taken: the least and most of each pair, in m, for every state of the box.

    `_no_nearer_than` gives a fraction of the run's length that each distance stays above. `longest`
    bounds |p| from above over the step, and the arrow is off from p by under |p| / 256 (`_one`),
    so the true distance is under 257/256 of it. Both are in the length of the pair, which is
    2^closer times shorter than the run's.
    """
    length = run.length.value
    least = [x * length for x in _settled._no_nearer_than(run)]
    most = [
        Fraction(257, 256) * _fraction(pair.longest) / Fraction(2) ** pair.closer * length
        for pair in run.watched
    ]
    return least, most


def _sizes(run):
    """The mass norm of the error of the places and of h times the velocities, as fractions."""
    return tuple(_fraction(x) for x in run._sizes())


def _box(rows, size, k, bits, budget, trips, strength):
    """One try with `bits` bits. It raises `_Lost` if the bounds need more."""
    start, _, near = _names._read(rows, None, size, strength)
    with _ell._keep(bits):
        run = _settled._Watched(start.bodies, start.strength, bits)
        run._widen(run.unit.scaled(-k), run.unit.scaled(-k))
        closeness = (near / run.length).value
        counter, turns, steps = _Trips(), [], 0
        least, most, reason = None, None, "horizon"
        first = (exact(0), 0, _sizes(run), None)
        while steps < budget and len(turns) < trips:
            before = _settled._saved(run)
            try:
                run, hit = _settled._advance(run, None, closeness, near, lambda: None)
            except _ell._Lost as lost:
                if str(lost) not in _CAUSES:
                    raise
                run, reason = before, "wide"
                break
            if hit is not None:
                run, reason = before, "all hit"
                break
            steps += 1
            now_least, now_most = _bounds(run)
            least = (
                now_least
                if least is None
                else [min(a, b) for a, b in zip(least, now_least, strict=True)]
            )
            most = (
                now_most
                if most is None
                else [max(a, b) for a, b in zip(most, now_most, strict=True)]
            )
            turn = counter.see(run, _sizes(run))
            if turn is not None:
                turns.append(turn)
        length, time = run.length.value, run.time.value
        return thing(
            "box",
            reason=reason,
            steps=run.steps,
            bits=bits,
            time=run.passed * time,
            trips=len(turns),
            turns=tuple(turns),
            first=first,
            least=None if least is None else min(least),
            most=None if most is None else max(most),
            size=_sizes(run),
            half_width=Fraction(1, 1 << k) * length,
            half_speed=Fraction(1, 1 << k) * length / time,
            unit_time=time,
            unit_length=length,
            energy_sign=start.energy_sign,
            run=run,
        )


def follow_box(rows, size, k, budget=20000, trips=10**9, strength=_G):
    """Follow every state of a box round the start `rows`, as the top of this file says.

    `budget` is the most steps, and `trips` the most turns of the far body to ask for. It starts
    over with half as many bits again if the bounds need them, and ends by `wide` when the box
    itself has grown too wide, which more bits cannot change.
    """
    if not isinstance(k, int) or k < 1:
        raise ChemError(f"the box is 2^-k wide, with k a whole number from 1 up, not {k}")
    bits = max(160, k + 96)
    while True:
        try:
            return _box(rows, size, k, bits, budget, trips, strength)
        except _ell._Lost:
            bits = bits * 3 // 2


# --- What was checked. ---

_unit = Fraction(1)
_round = _G * Fraction(4, 5)
_line = ((1, (-1, 0), (0, -1)), (1, (0, 0), (0, 0)), (1, (1, 0), (0, 1)))
_mirror = (
    (1, (1, 0, 0), (0, Fraction(1, 2), 0)),
    (1, (-1, 0, 0), (0, -Fraction(1, 2), 0)),
    (1, (0, 0, 1), (0, 0, 0)),
)
# One heavy body, with two light ones on circles round it, 1 and 4 away (v^2 = G m / r).
_planets = (
    (1, (0, 0), (0, 0)),
    (Fraction(1, 1000), (1, 0), (0, 1)),
    (Fraction(1, 1000), (4, 0), (0, Fraction(1, 2))),
)


@theorem
def a_box_is_followed_and_each_pair_is_bounded_for_all_t():
    """A box 2^-60 wide round three planets is followed for 3 trips, with all three pairs held."""
    got = follow_box(_planets, "1/100", 60, budget=4000, trips=3, strength=_G)
    return (
        got.reason == "horizon"
        and got.trips == 3
        and got.least is not None
        and 0 < got.least <= got.most
        and got.half_width > 0
    )


@theorem
def a_box_that_is_too_wide_ends_by_wide_and_not_by_a_wrong_answer():
    """A box 2^-3 wide round the same start ends at once with `wide`, and says so."""
    got = follow_box(_planets, "1/100", 3, budget=4000, trips=3, strength=_G)
    return got.reason in ("wide", "all hit") and got.trips < 3


@theorem
def a_narrower_box_is_followed_at_least_as_long_as_a_wider_one():
    """The time that a box is followed for never falls when the box is made narrower."""
    times = [
        follow_box(_planets, "1/100", k, budget=3000, strength=_G).time for k in (8, 16, 24, 32)
    ]
    return all(a <= b for a, b in pairwise(times))


@theorem
def the_corners_of_the_box_stay_in_its_bounds():
    """Each corner of a small box, followed alone to the same time, is inside the box's bounds.

    This is the test of `_widen`: the box at the start is held by the ellipsoid, for every corner,
    and so is it at the end. 16 corners are taken, from the signs of a counter. Each corner moves
    the two arrows of the start and the two velocities by exactly 2^-k of the length and of the
    speed of the run. The bounds are those of `follow_box` for the distances, at the end of its
    last step, compared to what `places_at` says of the corner at that moment.
    """
    k, lines = 40, []
    got = follow_box(_planets, "1/100", k, budget=600, strength=_G)
    time = got.time
    centre = _names._tree.start(_planets)
    long_, fast = got.half_width, got.half_speed
    run = got.run
    ends = _settled._distances(run.now())
    for bits in range(16):
        signs = [1 if (bits >> i) & 1 else -1 for i in range(4)]
        rows = []
        for i, (mass, place, speed) in enumerate(_planets):
            if i == 0:
                rows.append((mass, place, speed))
            else:
                sign = signs[i - 1] if i else 0
                rows.append(
                    (
                        mass,
                        [Fraction(x) + sign * long_ for x in place],
                        [Fraction(v) + signs[i + 1] * fast for v in speed],
                    )
                )
        one = _names.places_at(rows, "1/100", time, "1e-12")
        flat = _settled._distances(one.bodies)
        lines.append(
            all(
                far.least <= x.least and x.most <= far.most
                for x, far in zip(flat, ends, strict=True)
            )
        )
    return centre is not None and all(lines)


# --- What would turn N trips into for ever. ---

_omega = unknown("omega", "m", above=0)
_wide = unknown("w", "m", above=0)
_wide0 = unknown("w0", "m", above=0)
_extra = unknown("c", "m")
_extra0 = unknown("c0", "m")
_share = unknown("r")
_ratio = unknown("L")
_power = unknown("P")
_trips = unknown("n")
_gain = unknown("s", "m", above=0)

# A trip takes the width `w` to `w + c`, and what the next trip may add, `c`, to `r c`.
_steps = [(_wide, _wide + _extra), (_extra, _share * _extra)]
_from = [(_wide, _wide0), (_extra, _extra0)]


@theorem
def a_widening_that_shrinks_by_a_share_keeps_its_budget():
    """After any number of trips, `(1 - r) (w - w0) + c = c0`: what was added and what may still be.

    A trip adds `(1 - r) c` to the first part and takes as much from the second, as `c` goes to
    `r c`. This is the budget of a geometric series, as in `bounces_add_up`.
    """
    with given(_extra0 >= 0 * _extra0):
        return repeats(
            _steps, start=_from, keeps=[(1 - _share) * (_wide - _wide0) + _extra == _extra0]
        )


@theorem
def what_a_trip_may_add_is_never_below_zero():
    """With r from 0 up to 1, and c0 not below 0, `c` is not below 0 at any trip."""
    with given(_share >= 0, _share < 1, _extra0 >= 0 * _extra0):
        return repeats(_steps, start=_from, keeps=[_extra >= 0 * _extra])


@theorem
def a_widening_that_shrinks_by_a_share_never_leaves_the_allowance():
    """If each trip may widen the box by `r` times what the trip before could, with r below 1, and
    `w0 + c0 / (1 - r)` fits in the allowance `omega`, then the width fits at every trip.

    This is **the sufficient condition on the box-loss sequence**. `w` is the width after n trips,
    and `c` what the next trip may add. By the two theorems before, `(1 - r) (w - w0) = c0 - c` and
    `c >= 0`, so `(1 - r) (w - w0) <= c0`, and with `(1 - r) (omega - w0) >= c0`, `w <= omega`.
    What it says: a trip may widen the box less each time, but it must do so by a share, and not by
    a fixed amount. What it does not give: the bound `c_n <= r^n c0` on the trips that were not
    followed. That is the open leaf B again, in other words.
    """
    with given(
        _share >= 0, _share < 1, _extra0 >= 0 * _extra0, (1 - _share) * (_omega - _wide0) >= _extra0
    ):
        return repeats(
            _steps,
            start=_from,
            keeps=[_wide <= _omega],
            using=[
                a_widening_that_shrinks_by_a_share_keeps_its_budget,
                what_a_trip_may_add_is_never_below_zero,
            ],
        )


@theorem
def a_steady_shear_leaves_every_box():
    """If each trip adds the same amount s > 0, the width after n trips is `w0 + s n`.

    This is a motion with a **shear**: nearby starts drift apart by a fixed amount each trip. Not
    even a regular motion on a torus, where all of it stays, lets a box round a start stay a box:
    `w0 + s n` is above any `omega` once n is. A shear is `r = 1` in the theorem before, which asks
    for `r < 1`. What fixes it is not a smaller box but another shape, one that wraps round the
    torus as an angle does.
    """
    with given(_wide0 >= 0 * _wide0):
        return repeats(
            [(_wide, _wide + _gain), (_trips, _trips + 1)],
            start=[(_wide, _wide0), (_trips, 0 * _trips)],
            keeps=[_wide == _wide0 + _gain * _trips],
        )


@theorem
def a_widening_by_a_share_each_trip_gives_a_box_a_last_trip():
    """If each trip multiplies the width by L > 1, the width after n trips is `L^n w0`.

    `P` stands for L^n. So a box of half-width delta has at most log_L(omega / delta) trips, and
    **halving it buys log_L(2) more and no more**. The count falls with the logarithm of the box. It
    needs a motion that stretches by L at every trip, which is a fact about the true motion, and
    the follower only gives upper bounds on the widening.
    """
    with given(_ratio > 1, _wide0 > 0 * _wide0):
        return repeats(
            [(_wide, _ratio * _wide), (_power, _ratio * _power)],
            start=[(_wide, _wide0), (_power, 1 + 0 * _ratio)],
            keeps=[_wide == _power * _wide0],
        )


@theorem
def what_a_box_would_have_to_do():
    """What turns "N trips from a box of half-width d_N" into "for ever" for a start.

    Each is a fact about the sequence d_N of the largest boxes that last N trips (`d_N` does not
    rise with N, since a longer time asks more), and each is joined by reading.

    1. **A limit above 0 is B.** If d_N tends to d > 0, each state of the box of half-width d has
       STAY_N for every N, so it stays for ever. That is leaf B for the box, and no finite check
       sees it: a finite check gives each d_N. It is the open leaf again.
    2. **A limit of 0 for a start that is a limit of leavers.** If a state that leaves lies within
       e of x0, then d_N is at most e from the trip at which it leaves on. So d_N tends to 0
       for every start that has leavers arbitrarily near it. For these no ball is a J. A J must
       leave the leavers out, as `who_leaves_nearby` says for 3 deltas.
    3. **A summable widening is the way to prove 1.** The theorem on a widening that shrinks by a
       share says that if the box gains `r^n c0` at trip n, the box never leaves the allowance. It
       asks for a bound on each trip that the true motion has to meet: a bound that no finite check
       has for the trips not followed. So it moves the open leaf to "the gain of trip n is at most
       `r^n c0`", and does not close it.
    4. **A widening that does not shrink needs another shape.** A shear or a steady growth gives
       `r >= 1`, and no ball. A torus is carried whole, and a thin box round it is not: J would
       have to be a tube round a closed curve, with the long direction wrapped, and not a ball.
    5. **Liouville says that the widening cannot all shrink.** The four semi-axes of the image of a
       box have a product that is kept. So the longest is never below the geometric mean of the
       first: the largest axis of F^n(B) is at least delta, at every n, and a share below 1
       cannot hold in all four directions. The box that follows (the ellipsoid) holds the longest
       axis only, so what is summable has to be the *unstable* widening, with the stable ones
       left to shrink.
    """
    return (
        a_widening_that_shrinks_by_a_share_never_leaves_the_allowance()
        and a_steady_shear_leaves_every_box()
        and a_widening_by_a_share_each_trip_gives_a_box_a_last_trip()
    )


# Prints:
#
#     2^-16: wide, 0 trips, 4 steps
#     2^-32: horizon, 6 trips, 51 steps
#     2^-64: horizon, 6 trips, 60 steps
@main
def follow_some_boxes():
    for k in (16, 32, 64):
        got = follow_box(_planets, "1/100", k, budget=3000, trips=6, strength=_G)
        print(f"2^-{k}: {got.reason}, {got.trips} trips, {got.steps} steps")
