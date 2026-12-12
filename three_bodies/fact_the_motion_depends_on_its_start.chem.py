"""A motion depends on its start without a jump, while the three stay apart.

A part of `what_staying_needs.chem.py`. It has no `sorry`.

**The statement.** A motion is there up to a time T, with every distance at least d. Take any
margin e above 0. Then every start that is near enough has a motion up to T too, and at every moment
up to T its places and speeds are within e of those of the first.

**The measure.** As in `for_ever_after`: S is the sum of m (k^2 |g|^2 + |h|^2), where g is the gap
between the two places of a body, h that between its two velocities, and k any rate.

**The tree.** S: shown here. T: shown in the file that is named.

- `the_motion_depends_on_its_start_without_a_jump`
  - S' <= K S: T, `for_ever_after.two_motions_part_no_faster_than_this`, from the pulls.
  - K has a ceiling K0 while both motions keep their distances at least f: S, section 1.
  - over a time of 1 / (2 K0), S less than doubles: S, section 2, by Gronwall.
  - over n such times it grows at most 2^n times: S, `over_n_spans_it_grows_at_most_2_to_the_n`.
  - a small S is a small gap in each place and speed, and keeps the three apart: S, section 3.
  - a motion goes on while no two come within f: T, `fact_the_motion_goes_on`.

**Joined by reading.**

1. The L12, L13, L23 of section 1 are those of `two_motions_part_no_faster_than_this`, and so S' <=
   K S <= K0 S, as S is not below 0. That sum of squares times masses is not below 0 is by reading.
2. n spans of 1 / (2 K0) cover T for n = 2 K0 T or more. So the factor 2^n depends on d, G, the
   masses, k, and T, and not on the second start.
3. *There is no first time.* Let f = d / 2, and let the second start have S so small that 2^n S is
   below m k^2 e^2 for each mass m, with e <= d / 8. While the second motion has its distances at
   least d / 2, section 2 and `over_n_spans...` keep its places within e of the first, so its
   distances are at least 3 d / 4. A distance changes without a jump, so there is no first moment
   at which one is d / 2. And the motion goes on while none is, so it is there up to T.
4. A margin e above d / 8 is met by the margin d / 8.
5. The `each` of `over_n_spans...`, that a span at most doubles the bound, is
   `over_a_span_the_gap_less_than_doubles` with a the bound, from the state where the span
   starts.
6. The assumption `S' <= K0 S` of section 2 is reading 1. The distances, masses, and margin of the
   theorems are one and the same, in units that fit, which no program checks across theorems.

    uv run chemlean --sorries three_bodies/fact_the_motion_depends_on_its_start.chem.py
"""

from chemlean import *

_after = use("for_ever_after")
_goes = use("fact_the_motion_goes_on")

# --- 1. K has a ceiling while the bodies are apart. ---

_least = unknown("f", "m", above=0)


@theorem
def a_pull_changes_by_at_most_2_over_f_cubed_a_unit():
    """(a + b) / (a^2 b^2) <= 2 / f^3 for lengths a and b that are at least f."""
    a, b = unknown("a", "m", above=0), unknown("b", "m", above=0)
    with given(a >= _least, b >= _least):
        return show(
            (a + b) / (a**2 * b**2) <= 2 / _least**3,
            using=[a * b**2 >= _least**3, a**2 * b >= _least**3],
        )


@theorem
def the_factor_has_a_ceiling():
    """K = k + 2 G M (L12 + L13 + L23) / k is at most k + 12 G M / (f^3 k)."""
    strength = unknown("G", "m^3 kg^-1 s^-2", above=0)
    mass, beat = unknown("M", "kg", above=0), unknown("k", "s^-1", above=0)
    changes = [unknown(f"L{i}", "m^-3", above=0) for i in ("12", "13", "23")]
    most = 2 / _least**3
    with given(*(change_of <= most for change_of in changes)):
        return show(
            beat + 2 * strength * mass * sum(changes) / beat
            <= beat + 12 * strength * mass / (_least**3 * beat),
            using=[
                strength * mass * change_of / beat <= strength * mass * most / beat
                for change_of in changes
            ],
        )


# --- 2. So S less than doubles over a short time. ---

_odds, _odds_rate = unknown("S", "kg m^2 s^-2"), unknown("S'", "kg m^2 s^-3")
_bend = unknown("S''", "kg m^2 s^-4")
_cap = unknown("K0", "s^-1", above=0)
_clock, _start = unknown("t", "s"), unknown("a", "kg m^2 s^-2", above=0)
_growth, _added = unknown("E"), unknown("W", "kg m^2 s^-2")
_none = quantity("0 kg m^2 s^-3")

_paths = [(_odds, _odds_rate), (_odds_rate, _bend), (_clock, 1)]
_all = [*_paths, (_growth, _cap * _growth), (_added, _none * _growth)]
_grows_no_faster = [_odds_rate <= _cap * _odds]
_short = [2 * _cap * _clock <= 1]


@theorem
def the_gap_grows_no_faster_than_e():
    """If S starts below a and S' <= K0 S, then S stays below a E + W, where E' = K0 E."""
    return gronwall(
        _odds,
        _paths,
        grows_by=_cap,
        adds=_none,
        starts_below=_start,
        growth=_growth,
        total=_added,
        throughout=_grows_no_faster,
    )


@theorem
def nothing_is_added():
    """W' = 0, so W stays at 0."""
    return lasts(_all, always=[], never_falls=[-_added >= 0 * _added])


@theorem
def the_growth_is_at_most_two_for_a_while():
    """While 2 K0 t <= 1, E is at most 2, as E (1 - K0 t) never rises above 1."""
    soon = 1 - _cap * _clock
    return lasts(
        [(_clock, 1), (_growth, _cap * _growth)],
        always=[_growth > 0],
        never_falls=[_cap * _clock >= 0, 1 - _growth * soon >= 0],
        throughout=_short,
        so=[_growth <= 2],
    )


@theorem
def over_a_span_the_gap_less_than_doubles():
    """From S below a, S stays below 2 a up to t = 1 / (2 K0)."""
    return joined(
        [the_gap_grows_no_faster_than_e, nothing_is_added, the_growth_is_at_most_two_for_a_while],
        _all,
        start=[_clock == quantity("0 s"), _growth == 1, _added == 0 * _added, _odds < _start],
        throughout=[*_grows_no_faster, *_short],
        always=[_odds < 2 * _start],
    )


@theorem
def over_n_spans_it_grows_at_most_2_to_the_n():
    """If each span at most doubles the bound on S, then after n spans it is at most 2^n times a."""
    bound, share = unknown("bound"), unknown("2^n")
    now, later = unknown("S now"), unknown("S next")
    first = unknown("a", above=0)
    return repeats(
        [(now, later), (bound, 2 * bound), (share, 2 * share)],
        start=[(now, first), (bound, first), (share, 1)],
        keeps=[now <= bound, bound <= share * first, share * first <= bound],
        new=[later],
        each=[later <= 2 * bound],
    )


# --- 3. A small S is a small gap, and keeps the three apart. ---


def _arrow(name, unit):
    return [unknown(name + way, unit) for way in "xyz"]


def _size(arrow):
    return sqrt(sum(a**2 for a in arrow))


@theorem
def a_small_sum_makes_each_gap_small():
    """If m (k^2 |g|^2 + |h|^2) + rest < m k^2 e^2, with rest >= 0, then |g| < e and |h| < k e."""
    mass, beat = unknown("m", "kg", above=0), unknown("k", "s^-1", above=0)
    gap, pace = _arrow("g", "m"), _arrow("h", "m/s")
    margin, rest = unknown("e", "m", above=0), unknown("rest", "kg m^2 s^-2")
    odds = mass * (beat**2 * sum(a**2 for a in gap) + sum(a**2 for a in pace))
    with given(rest >= 0 * rest, odds + rest < mass * beat**2 * margin**2):
        place = show(
            _size(gap) < margin,
            using=[mass * beat**2 * sum(a**2 for a in gap) < mass * beat**2 * margin**2],
        )
        speed = show(
            _size(pace) < beat * margin,
            using=[mass * sum(a**2 for a in pace) < mass * (beat * margin) ** 2],
        )
        return place and speed


_first, _second = _arrow("b", "m"), _arrow("c", "m")


@theorem
def the_triangle_inequality_in_metres():
    """|b + c| <= |b| + |c|, from (b.c)^2 <= |b|^2 |c|^2."""
    both = [x + y for x, y in zip(_first, _second, strict=True)]
    inner = sum(x * y for x, y in zip(_first, _second, strict=True))
    return show(
        _size(both) <= _size(_first) + _size(_second),
        using=[
            sum(x**2 for x in _first) * sum(y**2 for y in _second) >= inner**2,
            inner <= _size(_first) * _size(_second),
            sum(x**2 for x in both) <= (_size(_first) + _size(_second)) ** 2,
        ],
    )


@theorem
def what_is_left_of_a_distance():
    """If d <= r, r <= s + t, and t <= d / 4, then s >= 3 d / 4."""
    r, s, t = unknown("r", "m"), unknown("s", "m"), unknown("t", "m")
    floor = unknown("d", "m", above=0)
    with given(r >= floor, r <= s + t, t <= floor / 4):
        return show(s >= 3 * floor / 4)


@theorem
def a_small_gap_keeps_a_pair_apart():
    """If |a| >= d and each end of the arrow moves by at most d / 8, it keeps at least 3 d / 4.

    First, the move j - g of the arrow is at most d / 4 long. Then |a| <= |a + j - g| + |g - j|.
    **Joined by reading:** the r, s, t of `what_is_left_of_a_distance` are |a|, |a + j - g|, and
    |g - j|, which is |j - g|.
    """
    way, one, other = _arrow("a", "m"), _arrow("g", "m"), _arrow("j", "m")
    floor = unknown("d", "m", above=0)
    moved = [o - g for g, o in zip(one, other, strict=True)]
    then = [w + x for w, x in zip(way, moved, strict=True)]
    back = [g - o for g, o in zip(one, other, strict=True)]
    less = [-g for g in one]

    def triangle(first, second):
        return the_triangle_inequality_in_metres.where(
            [*zip(_first, first, strict=True), *zip(_second, second, strict=True)]
        )

    with given(_size(one) <= floor / 8, _size(other) <= floor / 8):
        short = show(
            _size(moved) <= floor / 4,
            using=[_size(less) == _size(one), triangle(other, less)],
        )
    split = show(_size(way) <= _size(then) + _size(back), using=[triangle(then, back)])
    return short and split and show(_size(back) == _size(moved)) and what_is_left_of_a_distance()


# --- The theorem. ---


@theorem
def the_motion_depends_on_its_start_without_a_jump():
    """A start near enough has a motion up to T, within any margin of the first.

    The parts join as the top of this file says. Every part is shown.
    """
    return (
        _after.two_motions_part_no_faster_than_this()
        and a_pull_changes_by_at_most_2_over_f_cubed_a_unit()
        and the_factor_has_a_ceiling()
        and over_a_span_the_gap_less_than_doubles()
        and over_n_spans_it_grows_at_most_2_to_the_n()
        and a_small_sum_makes_each_gap_small()
        and a_small_gap_keeps_a_pair_apart()
        and _goes.the_motion_goes_on_while_it_stays_apart()
    )
