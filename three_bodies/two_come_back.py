"""Follow every start of a box of start B2's section to the next nearest moment, with the time.

A part of `for_ever_staying.totum.py`, for `the_two_come_back_each_time`. The motion is followed by
`kam_b2_taylor`, which has the start, the steps, and the end. This file adds the two numbers that
it does not keep: the time, and how high the third gets on the way.

**The coordinates.** As in `kam_b2_taylor`: the clock a is the angle of the pair, W = l^2 / (2 r),
y = h / r, and at the start and the end x = S y / W and Y = W y' / S. So, with l = 11/5,
x = 2 S h / l^2 and Y = l h' / (2 S). The time t of the bodies grows as dt / da = l^3 / (4 W^2), and
h = l^2 y / (2 W). `the_clock_of_the_pair_is_right` in `for_ever_staying` shows these.

**The time.** 1 / W is a series, by W (1 / W) = 1, and so is its square. The time is the series of
(l^3 / 4) / W^2, integrated term by term. Within the rooms of a step |W| is at least some floor f,
for all complex a up to `far`, so t(a) - t(0) is at most far (l^3 / 4) / f^2 there, and by Cauchy
its coefficient n is at most that over far^n. That bounds what the series leaves out. The etas of a
model mean something new after each `absorb`, so what each step adds to the time is folded, its
etas into the rest, before it is added. The same bound by Cauchy
holds for h = (l^2 / 2) y / W, which is at most (l^2 / 2) |y| / f in the rooms.

**What it rests on.** The bounds of `kam_b2_taylor` and of this file are argued in words, and the
program does the sums in whole numbers. No second program checks them.
"""

from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from itertools import pairwise

import kam_b2_fence as fence
import kam_b2_taylor as tm

L = Fraction(11, 5)  # r^2 times the rate of the angle of the pair.
_CLOCK = L**3 / 4  # dt / da is this over W^2.
_HEIGHT = L**2 / 2  # h is this times y / W.
SCALE = fence.SCALE
H_MOST, PACE_MOST = Fraction(1, 5), Fraction(13, 20)  # The region: |h| and |h'|.
_X_MOST = 2 * SCALE * H_MOST / L**2
_Y_MOST = L * PACE_MOST / (2 * SCALE)
SETTING = tm.Setting(fence.ENERGY, SCALE, order=20, share=Fraction(1, 4))
_DEGREE, _ETA = 4, 1
_ROWS = 5  # Of boxes along Y.
_DEEP = 3  # How often a box may be cut in four.


def boxes() -> tuple[Fraction, list[tuple[Fraction, Fraction]]]:
    """Squares of half width r that cover |x| <= x_most and 0 <= Y <= y_most: r and the centres.

    None sticks out of the region; along x they overlap. P(-z) = -P(z) and the time and |h| are the
    same from z and -z, as gravity does not know up from down. So Y >= 0 is enough.
    """
    r = _Y_MOST / (2 * _ROWS)
    across = int(-(-_X_MOST // r))
    step = 2 * (_X_MOST - r) / (across - 1)
    return r, [
        (-_X_MOST + r + i * step, (2 * j + 1) * r) for i in range(across) for j in range(_ROWS)
    ]


def covered() -> bool:
    """The squares of `boxes` leave no gap, and reach to every side of the region."""
    r, centres = boxes()
    across = sorted({x for x, _ in centres})
    up = sorted({y for _, y in centres})
    return (
        across[0] - r <= -_X_MOST
        and across[-1] + r >= _X_MOST
        and up[0] - r <= 0
        and up[-1] + r >= _Y_MOST
        and all(b - a <= 2 * r for row in (across, up) for a, b in pairwise(row))
        and set(centres) == {(x, y) for x in across for y in up}
    )


def _series_of_clock_and_height(
    rows: list[list[tm.Model]], order: int
) -> tuple[list[tm.Model], list[tm.Model]]:
    """The series of t - t0 and of h, as far as `order` - 1, from those of W and y."""
    w, y = rows[0], rows[2]
    s = w[0].s
    zero = tm.constant(s, (0, 0))
    over = [tm.inverse(w[0])]
    for n in range(1, order):
        total = zero
        for j in range(1, n + 1):
            total = tm.add(total, tm.times(w[j], over[n - j]))
        over.append(tm.times_int(tm.times(total, over[0]), -1))
    clock = [zero]
    height = []
    for n in range(order):
        square, tall = zero, zero
        for j in range(n + 1):
            square = tm.add(square, tm.times(over[j], over[n - j]))
            tall = tm.add(tall, tm.times(y[j], over[n - j]))
        height.append(tm.times_ball(tall, tm.ball(_HEIGHT)))
        if n + 1 < order:
            clock.append(tm.over_int(tm.times_ball(square, tm.ball(_CLOCK)), n + 1))
    return clock, height


def _floors(state: list[tm.Model], rooms: list[int]) -> tuple[Fraction, Fraction]:
    """A floor of |W| and a ceiling of |y| within the rooms."""
    least = state[0].c[0] - state[0].spread() - rooms[0]
    most = abs(state[2].c[0]) + state[2].spread() + rooms[2]
    if least <= 0:
        raise ValueError("W may be 0")
    return Fraction(least, tm.ONE), Fraction(most, tm.ONE)


def _clock_and_height(
    state: list[tm.Model],
    rows: list[list[tm.Model]],
    far: Fraction,
    rooms: list[int],
    reach: Fraction,
) -> tuple[list[tm.Model], int, int]:
    """For |a| <= reach < far: the series of t - t0, the rest of it, and a bound on |h|."""
    order = SETTING.order
    least, most = _floors(state, rooms)
    clock, height = _series_of_clock_and_height(rows, order)
    ratio = reach / far
    of_time = tm._up(far * _CLOCK / least**2) + 1
    of_height = tm._up(_HEIGHT * most / least) + 1
    units = tm._up(reach)
    middle, wide = tm._ranges([height], units, [tm._geometric_tail(of_height, ratio, order)])[0]
    return clock, tm._geometric_tail(of_time, ratio, order), abs(middle) + wide


@dataclass(frozen=True)
class Seen:
    """What one box of starts shows: bounds on the time of the return, and on |h| on the way."""

    centre: tuple[Fraction, Fraction]
    soonest: Fraction
    latest: Fraction
    highest: Fraction


def follow(centre: tuple[Fraction, Fraction], r: Fraction) -> Seen:
    """Follow the box to the next nearest moment. An error is raised if a bound does not hold.

    As `integrate` of `kam_b2_taylor`, with the time and |h| beside. `_event` then finds the moment
    at which W' = 0 with W'' < 0 (W is above 7/5 there, so r'' > 0), and `_next_check` shows that no
    nearest moment comes before it.
    """
    until = tm.return_time(centre, SETTING)
    state = tm.start(centre, r, SETTING, _DEGREE, _ETA)
    # The one start with W above 7/5: see `one_nearest_moment_for_each_point`.
    if not state[0].c[0] - state[0].spread() > 7 * tm.ONE // 5:
        raise ValueError("this may not be the nearest moment")
    time = tm.constant(state[0].s, (0, 0))
    highest = 0
    now, steps = Fraction(0), []
    until = Fraction(tm._down(until), tm.ONE)
    while now < until:
        far_units, rooms = tm._widest(state)
        far = Fraction(far_units, tm.ONE)
        h = min(far * SETTING.share, until - now)
        h = Fraction(tm._down(h), tm.ONE) if h < until - now else h
        units = tm._down(h)
        if Fraction(units, tm.ONE) != h:
            raise ValueError("a step must be a whole number of units")
        rows = tm.motion_series(state, SETTING.order)
        tails = [tm._geometric_tail(room, h / far, SETTING.order) for room in rooms]
        w, dw, _, _ = tm._ranges(rows, units, tails)
        steps.append(tm.Step(now, h, w, dw, (rows[1][0].c[0], rows[1][0].spread())))
        clock, left, tall = _clock_and_height(state, rows, far, rooms, h)
        gone = tm._evaluate(clock, units).folded()  # `absorb` makes new etas each step.
        time = tm.plus_ball(tm.add(time, gone), (0, left))
        highest = max(highest, tall)
        state = tm.absorb(
            [
                tm.Model(x.s, x.c, x.e + tail)
                for x, tail in zip((tm._evaluate(row, units) for row in rows), tails, strict=True)
            ]
        )
        now += h

    _, window = tm._event(state, SETTING)  # Raises if the moment is not surely there.
    tm._next_check(steps, window, until)

    # The moment a1 = until + d(xi): d is within rho of the polynomial `when`.
    far_units, rooms = tm._widest(state)
    far = Fraction(far_units, tm.ONE)
    rows = tm.motion_series(state, SETTING.order)
    slope = tm._slope(rows[1])
    when = tm._guess_when(rows, slope)
    reach = Fraction(when.norm(), tm.ONE)
    order, t = SETTING.order, reach / far
    f = tm._evaluate_at(rows[1], when)
    eps = f.norm() + tm._geometric_tail(rooms[1], t, order)
    df = tm._evaluate_at(slope, when)
    tail = tm._up(
        Fraction(rooms[1], tm.ONE)
        / far
        * (order * t ** (order - 1) - (order - 1) * t**order)
        / (1 - t) ** 2
    )
    least_fall = -df.c[0] - df.spread() - tail - 1
    most_w = Fraction(abs(rows[1][0].c[0]) + rows[1][0].spread() + rooms[1], tm.ONE)
    rho = tm._kantorovich(eps, least_fall, 2 * most_w / (far / 2) ** 2)
    if rho is None:
        raise ValueError("the next nearest moment was not found")
    past = reach + Fraction(rho, tm.ONE)
    if not past <= far / 2:
        raise ValueError("the next nearest moment is too far from here")
    clock, left, tall = _clock_and_height(state, rows, far, rooms, past)
    highest = max(highest, tall)
    least_w, _ = _floors(state, rooms)
    # t(a1) is t(until + when(xi)) but for dt / da <= (l^3 / 4) / W^2 over at most rho.
    off = left + tm._up(_CLOCK / least_w**2 * Fraction(rho, tm.ONE)) + 1
    at_end = tm.plus_ball(tm.add(time, tm._evaluate_at(clock, when).folded()), (0, off))
    middle, wide = at_end.c[0], at_end.spread()
    return Seen(
        centre,
        Fraction(middle - wide, tm.ONE),
        Fraction(middle + wide, tm.ONE),
        Fraction(highest, tm.ONE),
    )


def _cut(job: tuple[tuple[Fraction, Fraction], Fraction, int]) -> list[Seen]:
    """`follow` for a square. If a bound does not hold, for each of its four quarters instead."""
    (x, y), r, deep = job
    try:
        return [follow((x, y), r)]
    except ValueError:
        if deep == _DEEP:
            raise
        half = r / 2
        return [
            seen
            for dx in (-half, half)
            for dy in (-half, half)
            for seen in _cut(((x + dx, y + dy), half, deep + 1))
        ]


@cache
def every_box(workers: int = 12) -> tuple[Seen, ...]:
    """`follow` for each square of `boxes`, or its parts, on several processes."""
    r, centres = boxes()
    with ProcessPoolExecutor(workers) as pool:
        return tuple(seen for part in pool.map(_cut, [(c, r, 0) for c in centres]) for seen in part)


if __name__ == "__main__":
    seen = every_box()
    print(f"{len(seen)} boxes, of half width {float(boxes()[0]):.4f} or less")
    soonest, latest = min(s.soonest for s in seen), max(s.latest for s in seen)
    print(f"time of the return: {float(soonest):.4f} to {float(latest):.4f}")
    print(f"|h| at most {float(max(s.highest for s in seen)):.4f}")
