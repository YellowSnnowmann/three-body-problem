"""With spin and energy below 0, the size reaches both of its roots, and takes as long each way.

A part of `tree_shapes_that_stay.chem.py`. It stands for `the_roots_are_reached`, which was a
`sorry` there (Kepler's first law; Newton, Principia, 1687; only quoted, and nothing rests on it).
It has no `sorry`.

**The statement.** Let s > 0 obey s'' = h^2 / s^3 - k / s^2 with k > 0, h > 0 and
s'^2 / 2 + h^2 / (2 s^2) - k / s = -a^2 / 2 < 0, for all time from a start on. Let
w^2 = k^2 - a^2 h^2 and let s- = (k - w) / a^2 and s+ = (k + w) / a^2 be the two roots. Then s
reaches s+ and s- in turn, again and again, each after a finite time. From one to the other takes
as long as back again.

**The words.** p = k - a^2 s and q = s s'. Then p' = -a^2 q / s and q' = p / s, and
p^2 + a^2 q^2 = w^2: the point (p, a q) goes round a circle, at the angle rate a / s.

**The tree.** S: shown here. W: in words.

- 1. These laws and the circle follow from the law of s and its energy: S,
  `the_size_goes_round_a_circle`.
- 2. If w = 0, then p = q = 0 all along: s is both roots, always. S,
  `a_circle_has_nothing_to_reach`.
- 3. If w > 0: in each quarter of the circle, the next quarter is reached in a finite time, as
  s <= s+ keeps the angle moving: S, `the_first_quarter` to `the_fourth_quarter`, each by `happens`
  and `lasts`.
- 4. Where the second quarter ends, q = 0 and p = -w, so s = s+; where the fourth ends, q = 0 and
  p = w, so s = s-: S, `where_q_is_0_the_size_is_a_root`. There q' is not 0, so q changes sign, and
  the next quarter starts: W.
- 5. After a turn, the motion run forwards and run backwards with q turned obey one law from one
  state: S, `run_backwards_it_obeys_the_same_law`. Two such motions stay one: S,
  `two_turns_from_one_state_stay_one`, by `gronwall`. So s(T + t) = s(T - t) at each turn T.

**Joined by reading.** No program checks these.

1. *The motion goes on.* `happens` says that the goal is met unless the motion ends first. s keeps
   between s- and s+, with s- > 0 as h > 0, and the motion goes on while s is not 0
   (`fact_a_central_motion_exists`).
2. In 3, `happens` assumes that the point stays in its half of the circle until the goal is met.
   Before that the other number has its sign, and `lasts` in the same theorem then keeps this one.
3. In 3, a quarter starts where the one before ends. A start at any point of the circle is in one of
   the four. So each root is reached again and again.
4. In 5, `gronwall` says that the gap D is below m E for each margin m > 0, with E its own growth,
   which does not depend on m. So D is 0. With s(T + t) = s(T - t), if s is s- at T - t first before
   the turn at T, then it is s- at T + t first after it. So it takes as long each way.

    uv run chemlean --evidence three_bodies/fact_kepler_turns.chem.py
"""

from chemlean import *

# s has no unit in `tree_shapes_that_stay`: it is the size in that of the start.
_s, _v = unknown("s", above=0), unknown("v", "s^-1")
_h, _k = unknown("h", "s^-1", above=0), unknown("k", "s^-2", above=0)
_a = unknown("a", "s^-1", above=0)  # The energy is -a^2 / 2.
_w = unknown("w", "s^-2", above=0)
_p, _q = unknown("p", "s^-2"), unknown("q", "s^-1")
_om = unknown("1 over s")  # The rate of the turn: 1 / s, another number at each moment.
_least = unknown("1 over s plus", above=0)

_MOTION = [(_p, -(_a**2) * _q * _om), (_q, _om * _p)]


@theorem
def the_size_goes_round_a_circle():
    """With p = k - a^2 s and q = s v: p' = -a^2 q / s, q' = p / s, and p^2 + a^2 q^2 = w^2."""
    bend = _h**2 / _s**3 - _k / _s**2
    rates = [(_s, _v), (_v, bend)]
    p, q = _k - _a**2 * _s, _s * _v
    energy = _s**2 * _v**2 + _h**2 - 2 * _k * _s + _a**2 * _s**2
    with given(energy == 0 * energy):
        first = show(change(p, rates) == -(_a**2) * q / _s)
        second = show(change(q, rates) == p / _s, using=[energy == 0 * energy])
        circle = show(
            p**2 + _a**2 * q**2 == _k**2 - _a**2 * _h**2,
            using=[_a**2 * energy == 0 * _a**2 * energy],
        )
    return first and second and circle


@theorem
def a_circle_has_nothing_to_reach():
    """If p^2 + a^2 q^2 = 0, then p = 0 and q = 0: s = k / a^2 and s' = 0."""
    with given(_p**2 + _a**2 * _q**2 == 0 * _p**2):
        first = show(_p == 0 * _p, using=[_a**2 * _q**2 >= 0 * _p**2])
        second = show(_a**2 * _q**2 == 0 * _p**2)
    with given(_a**2 * _q**2 == 0 * _p**2):
        return first and second and show(_q**2 == 0 * _q**2) and show(_q == 0 * _q)


def _on_circle():
    return _p**2 + _a**2 * _q**2 == _w**2


@theorem
def the_first_quarter():
    """p >= 0 and q >= 0: q stays, and p comes to 0. p - a q + 2 w falls by a w / s each moment."""
    stays = lasts(
        _MOTION, always=[], never_falls=[_q >= 0 * _q], throughout=[_p >= 0 * _p, _om >= _least]
    )
    comes = happens(
        _p <= 0 * _p,
        _MOTION,
        counts_down=_p - _a * _q + 2 * _w,
        by=_a * _w * _least,
        throughout=[_on_circle(), _om >= _least, _q >= 0 * _q],
    )
    return stays and comes


@theorem
def the_second_quarter():
    """p <= 0 and q >= 0: p stays, and q comes to 0. p + a q + 2 w falls."""
    stays = lasts(
        _MOTION, always=[], never_falls=[-_p >= 0 * _p], throughout=[_q >= 0 * _q, _om >= _least]
    )
    comes = happens(
        _q <= 0 * _q,
        _MOTION,
        counts_down=_p + _a * _q + 2 * _w,
        by=_a * _w * _least,
        throughout=[_on_circle(), _om >= _least, _p <= 0 * _p],
    )
    return stays and comes


@theorem
def the_third_quarter():
    """p <= 0 and q <= 0: q stays, and p comes to 0. -p + a q + 2 w falls."""
    stays = lasts(
        _MOTION, always=[], never_falls=[-_q >= 0 * _q], throughout=[-_p >= 0 * _p, _om >= _least]
    )
    comes = happens(
        _p >= 0 * _p,
        _MOTION,
        counts_down=-_p + _a * _q + 2 * _w,
        by=_a * _w * _least,
        throughout=[_on_circle(), _om >= _least, _q <= 0 * _q],
    )
    return stays and comes


@theorem
def the_fourth_quarter():
    """p >= 0 and q <= 0: p stays, and q comes to 0. -p - a q + 2 w falls."""
    stays = lasts(
        _MOTION, always=[], never_falls=[_p >= 0 * _p], throughout=[-_q >= 0 * _q, _om >= _least]
    )
    comes = happens(
        _q >= 0 * _q,
        _MOTION,
        counts_down=-_p - _a * _q + 2 * _w,
        by=_a * _w * _least,
        throughout=[_on_circle(), _om >= _least, _p >= 0 * _p],
    )
    return stays and comes


@theorem
def where_q_is_0_the_size_is_a_root():
    """With q = 0 on the circle, p^2 = w^2. With p <= 0, p = -w and s = (k + w) / a^2 = s+. With
    p >= 0, p = w and s = s-. Both are above 0, as w^2 = k^2 - a^2 h^2 < k^2.
    """
    size = (_k - _p) / _a**2
    with given(_p**2 == _w**2, _p <= 0 * _p):
        far = show(_p == -_w, using=[(_p - _w) * (_p + _w) == 0 * _w**2]) and show(
            size == (_k + _w) / _a**2, using=[_p == -_w]
        )
    with given(_p**2 == _w**2, _p >= 0 * _p):
        near = show(_p == _w, using=[(_p - _w) * (_p + _w) == 0 * _w**2]) and show(
            size == (_k - _w) / _a**2, using=[_p == _w]
        )
    with given(_w**2 == _k**2 - _a**2 * _h**2):
        above = show(_w < _k, using=[(_k - _w) * (_k + _w) > 0 * _k**2])
    return far and near and above


@theorem
def run_backwards_it_obeys_the_same_law():
    """If x(t) = p(T - t) and y(t) = -q(T - t), then x' = -p' and y' = q'. With the laws of 1, and
    s the same for the same p, that is x' = -a^2 y / s and y' = x / s: the law of p and q.
    """
    back_p, back_q = -(-(_a**2) * _q * _om), _om * _p  # x' and y'
    x, y = _p, -_q
    return show(back_p == -(_a**2) * y * _om) and show(back_q == _om * x)


_p2, _q2 = unknown("p2", "s^-2"), unknown("q2", "s^-1")
_om2 = unknown("1 over s2")
_small = unknown("1 over s minus", above=0)
_tiny = unknown("m", "s^-4", above=0)
_growth, _total = unknown("E"), unknown("W", "s^-4")
_rate = unknown("K", "s^-1", above=0)


_x, _y = unknown("X", "s^-2"), unknown("Y", "s^-1")
_n = unknown("n")


_much, _any = unknown("c", "s^-2"), unknown("z", "s^-2")


@theorem
def a_number_not_below_0_times_a_square():
    """If c >= 0, then c z^2 >= 0."""
    with given(_much >= 0 * _much):
        return show(_much * _any**2 >= 0 * _much * _any**2, using=[_any])


@theorem
def the_gap_grows_at_most_by_this():
    """For |p2| <= w, a |q2| <= w, and 0 <= n <= 1 / s-^2: with X = p - p2 and Y = q - q2,
    2 n X (p2 Y - q2 X) <= (3 w / (a s-^2)) (X^2 + a^2 Y^2).
    """
    gap = _x**2 + _a**2 * _y**2
    with given(_p2 <= _w, -_p2 <= _w, _a * _q2 <= _w, -_a * _q2 <= _w, _n >= 0, _n <= _small**2):
        plus, minus = _x + _a * _y, _x - _a * _y
        one = a_number_not_below_0_times_a_square.where([(_much, _w - _p2), (_any, plus)])
        two = a_number_not_below_0_times_a_square.where([(_much, _w + _p2), (_any, minus)])
        first = show(_a * _p2 * _x * _y * 2 <= _w * gap, using=[one, two])
        second = show(
            -_a * _q2 * _x**2 <= _w * gap,
            using=[
                a_number_not_below_0_times_a_square.where([(_much, _w + _a * _q2), (_any, _x)]),
                a_number_not_below_0_times_a_square.where([(_much, _w), (_any, _a * _y)]),
            ],
        )
        third = show(
            _a * _x * (_p2 * _y - _q2 * _x) * 2 <= 3 * _w * gap,
            using=[first, second],
        )
        inner = 3 * _w * gap - _a * _x * (_p2 * _y - _q2 * _x) * 2
        fourth = show(
            _n * _a * _x * (_p2 * _y - _q2 * _x) * 2 <= _small**2 * 3 * _w * gap,
            using=[third, _n * inner >= 0, (_small**2 - _n) * (3 * _w * gap) >= 0],
        )
        return (
            first
            and second
            and third
            and fourth
            and show(
                2 * _n * _x * (_p2 * _y - _q2 * _x) <= 3 * _w * _small**2 / _a * gap,
                using=[fourth],
            )
        )


@theorem
def two_turns_from_one_state_stay_one():
    """D = (p - p2)^2 + a^2 (q - q2)^2 has D' <= K D with K = 3 w / (a s-^2). Here om = 1 / s and
    om2 = 1 / s2, so om - om2 = om om2 (p - p2) / a^2, and both are at most 1 / s-.

    D' = 2 om om2 (p - p2) (p2 (q - q2) - q2 (p - p2)), as the terms with om (p - p2) (q - q2) go
    away. The theorem above, with n = om om2, gives the bound. So `grows` holds wherever the
    bounds on om, om2, p2, and q2 hold, which they do all along. `gronwall` is given it.
    """
    dp, dq = _p - _p2, _q - _q2
    gap = dp**2 + _a**2 * dq**2
    rates = [*_MOTION, (_p2, -(_a**2) * _q2 * _om2), (_q2, _om2 * _p2)]
    link = _a**2 * (_om - _om2) == _om * _om2 * dp
    change_of_gap = 2 * dp * (-(_a**2) * _q * _om + _a**2 * _q2 * _om2) + 2 * _a**2 * dq * (
        _om * _p - _om2 * _p2
    )
    bound = the_gap_grows_at_most_by_this.where([(_x, dp), (_y, dq), (_n, _om * _om2)])
    grows = change_of_gap <= _rate * gap
    with given(
        _rate == 3 * _w * _small**2 / _a,
        link,
        _om >= 0 * _om,
        _om <= _small,
        _om2 >= 0 * _om2,
        _om2 <= _small,
        _p2 <= _w,
        -_p2 <= _w,
        _a * _q2 <= _w,
        -_a * _q2 <= _w,
    ):
        same = show(change_of_gap == 2 * _om * _om2 * dp * (_p2 * dq - _q2 * dp), using=[link])
        product = show(_om * _om2 >= 0 * _om * _om2) and show(_om * _om2 <= _small**2)
        small = (
            same and product and show(grows, using=[same, bound, _rate == 3 * _w * _small**2 / _a])
        )
    return small and gronwall(
        gap,
        rates,
        grows_by=_rate,
        adds=0 * _tiny * _a,
        starts_below=_tiny,
        growth=_growth,
        total=_total,
        throughout=[grows],
    )
