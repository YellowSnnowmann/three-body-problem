"""The three facts about a body that leaves, in four directions.

A part of `settled_by.chem.py`. It has no `sorry`. `tree_escapes_sooner.the_sooner_tests_last`
takes three facts of the gravity of the library for every moment. `for_ever_after` shows them for
places of three parts. The solver takes starts in more directions, so this shows them again with
four parts, which is every number, as the top of `fact_a_motion_in_four_directions` says. The
formulas and the names are those of `for_ever_after`. The leaver is the third body. It is at D from
the centre c of the pair. One of the pair is at -m2 s from that centre and the other at m1 s.

**Joined by reading.**

1. The R, R', R'', e, r, and E of these theorems are those of `the_sooner_tests_last`, where e is
   the distance from the leaver to the nearer one of the pair. `for_ever_after.
   the_nearer_one_is_at_least_so_far` gives e >= R - r from the third theorem here. It is about
   numbers alone.
2. That a formula which `_adds_up` shows to be a sum of products, with no factor below zero, is not
   below zero.
3. A turn of the axes takes any start to one in four directions.

    uv run chemlean --sorries three_bodies/fact_a_leaver_in_four_directions.chem.py
"""

from chemlean import *

_raw = use("interacting_bodies")
_fates = use("three_body_fates")

_strength = unknown("G", "m^3 kg^-1 s^-2", above=0)
_m1, _m2, _m3 = (unknown(f"m{i}", "kg", above=0) for i in (1, 2, 3))
_pair, _all = _m1 + _m2, _m1 + _m2 + _m3
_HALF = exact("1/2")


def _arrow(name, unit):
    return [unknown(name + way, unit) for way in "xyzw"]


def _dot(one, other):
    return sum(a * b for a, b in zip(one, other, strict=True))


def _size(arrow):
    return sqrt(sum(a**2 for a in arrow))


def _less(one, other):
    return [a - b for a, b in zip(one, other, strict=True)]


def _from(start, times, arrow):
    return [a + times * b for a, b in zip(start, arrow, strict=True)]


def _turned(one, other):
    """What is left of one arrow across the other: all zero if they point the same way."""
    return [one[i] * other[j] - one[j] * other[i] for i in range(4) for j in range(i + 1, 4)]


def _short_of(one, other, sizes):
    """Factors that make |a| |b| - a.b, which is |(|b| a - |a| b)|^2 over 2 |a| |b|."""
    a, b = sizes
    return [(1 / (2 * a * b), [b * x - a * y]) for x, y in zip(one, other, strict=True)]


def _adds_up(formula, *parts):
    """The formula is the sum of these products, and no factor of them is below zero.

    Each part is a tuple of factors. One in a list stands for its square, which never is.
    """
    total = 0
    for factors in parts:
        whole = 1
        for factor in factors:
            if isinstance(factor, list):
                whole = whole * factor[0] ** 2
            else:
                show(factor >= 0)
                whole = whole * factor
        total = total + whole
    return show(formula == total)


_c, _d, _s = _arrow("c", "m"), _arrow("D", "m"), _arrow("s", "m/kg")
_cv, _dv, _sv = _arrow("c'", "m/s"), _arrow("D'", "m/s"), _arrow("s'", "m/kg/s")
_leaving = [
    _raw.body(_m1, _from(_c, -_m2, _s), _from(_cv, -_m2, _sv)),
    _raw.body(_m2, _from(_c, _m1, _s), _from(_cv, _m1, _sv)),
    _raw.body(_m3, _from(_c, 1, _d), _from(_cv, 1, _dv)),
]
_to_each = [_less(_leaving[2].place, one.place) for one in _leaving[:2]]
_from_each = [_size(way) for way in _to_each]
_far, _near = _size(_d), _size(_less(_leaving[1].place, _leaving[0].place))
_nearer = unknown("e", "m", above=0)


def _pulled(bodies):
    pull = _raw.gravity(_strength)
    gains = []
    for one in bodies:
        pulls = [pull(one, other) for other in bodies if other is not one]
        gains.append([sum(forces) / one.mass for forces in zip(*pulls, strict=True)])
    return gains


def _leaving_motion():
    """Newton's law, for the centre of the pair, the leaver seen from there, and s."""
    one, two, three = _pulled(_leaving)
    centre = [(_m1 * a + _m2 * b) / _pair for a, b in zip(one, two, strict=True)]
    leaver, within = _less(three, centre), [x / _pair for x in _less(two, one)]
    places, speeds = [*_c, *_d, *_s], [*_cv, *_dv, *_sv]
    return [
        *zip(places, speeds, strict=True),
        *zip(speeds, [*centre, *leaver, *within], strict=True),
    ]


def _no_meeting():
    """No two meet, the leaver is not at the centre of the pair, and e is what it stands for."""
    return _far > 0, _near > 0, *(d > 0 for d in _from_each), *(d >= _nearer for d in _from_each)


_leaving_case = [
    *[_strength == quantity("1 m^3 kg^-1 s^-2"), *(m == quantity("1 kg") for m in (_m1, _m2, _m3))],
    *[c == quantity("0 m") for c in _c],
    *[d == quantity(size) for d, size in zip(_d, ["9 m", "2 m", "6 m", "0 m"], strict=True)],
    *[
        s == quantity(size)
        for s, size in zip(_s, ["1 m/kg", "0 m/kg", "0 m/kg", "0 m/kg"], strict=True)
    ],
    _nearer == quantity("1 m"),
]


@theorem
def the_pull_on_the_leaver_in_four_is_bounded():
    """R'' >= -G M / e^2: gravity slows the leaver by at most that, wherever the three are."""
    with given(*_no_meeting(), example=_leaving_case):
        rates = _leaving_motion()
        speed = change(_far, rates)
        push, parts = _strength * _all / _pair, []
        for mass, way, apart in zip((_m1, _m2), _to_each, _from_each, strict=True):
            pull = push * mass / (_far * apart**3)
            parts += [(pull, *some) for some in _short_of(_d, way, (_far, apart))]
            parts.append((push * mass / (_nearer**2 * apart**2), apart - _nearer, apart + _nearer))
        across = [(1 / _far**3, [a]) for a in _turned(_d, _dv)]
        gap = change(speed, rates) + _strength * _all / _nearer**2
        return _adds_up(gap, *across, *parts)


@theorem
def the_pair_in_four_is_bound_by_at_least_this():
    """G m1 m2 / r >= n R'^2 / 2 - G m3 (m1 + m2) / e - E, with n = m3 (m1 + m2) / M."""
    with given(*_no_meeting(), example=_leaving_case):
        speed, share = change(_far, _leaving_motion()), _m3 * _pair / _all
        total = _fates.energy(_leaving, _strength)
        inner, outer = _strength * _m1 * _m2, _strength * _m3 * _pair
        return _adds_up(
            inner / _near + outer / _nearer + total - share * speed**2 / 2,
            *((_m1 * _m2 * _pair * _HALF, [a]) for a in _sv),
            *((share * _HALF / _far**2, [a]) for a in _turned(_d, _dv)),
            *(
                (_strength * _m3 * mass / (apart * _nearer), apart - _nearer)
                for mass, apart in zip((_m1, _m2), _from_each, strict=True)
            ),
        )


@theorem
def the_leaver_in_four_stays_away_from_both():
    """(d + r)^2 >= R^2 for the distance d from the leaver to either of the pair."""
    size = _size(_s)
    near = _pair * size
    with given(size > 0, *(d > 0 for d in _from_each)):
        done = show(near == _near)
        for other, way, apart, sign in zip((_m2, _m1), _to_each, _from_each, (-1, 1), strict=True):
            along = [sign * x for x in _s]
            done = done and _adds_up(
                (apart + near) ** 2 - _far**2,
                *((2 * other, *some) for some in _short_of(way, along, (apart, size))),
                (2 * (_pair - other), apart, size),
                (_pair - other, _pair + other, [size]),
            )
    return done
