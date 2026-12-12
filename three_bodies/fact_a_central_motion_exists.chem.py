"""The pull -k x / |x|^3 has a motion from each start away from 0, for as long as it keeps away.

A part of `tree_shapes_that_stay.chem.py`. It stands for `the_reduced_motion_exists`, which was a
`sorry` there (Picard and Lindelof; Teschl 2012, theorem 2.2; only quoted, and nothing rests on
it). It has no `sorry`.

**The statement.** Let k > 0, and let x and x' be arrows with x not 0. Then there is a motion with
that start and x'' = -k x / |x|^3, which goes on for all later times, or up to a time near which
|x| comes below every number above 0. A start in a plane stays in it.

**The idea.** `fact_a_motion_exists` shows that polygons of a law have a limit that obeys the law.
Its theorems speak of one pair of arrows, X for a place and Y for its rate, and they know the law by
two numbers only: A, the most that the rate of Y is, and L, the most that this differs for each unit
of place, both while |X| >= d / 2. So they hold for this law once A and L are shown.

**The tree.** S: shown here or in the file named. W: in words.

- 1. |k x / |x|^3| <= A = 4 k / d^2 for |x| >= d / 2: S, `the_central_pull_is_at_most_A`.
- 2. It differs at two places by at most L = 16 k / d^3 times their distance: S,
  `the_central_pull_changes_by_at_most_L_a_unit`.
- 3. So from a start with |x| >= d and |x'| <= V, a motion goes on for a time h that depends on d,
  V, and k alone, with |x| >= d / 2: S, by the polygons of `fact_a_motion_exists`, called below.
  h is as `fact_one_step_exists.the_span_h_is_short_enough` says, with these A and L.
- 4. The energy x'^2 / 2 - k / |x| stays: S, `the_central_energy_stays`. So while |x| >= d, the
  speed is at most a number V that depends on the start and d: S,
  `the_speed_is_bounded_away_from_0`.
- 5. n spans reach n h, and so any time: S, `spans_of_one_length_reach_any_time`.

**Joined by reading.** No program checks these.

1. The `each` lines of the polygon theorems hold for this law: the rate of X is Y, the rate of Y is
   at most A by 1, and it differs by at most L by 2. Each theorem there names its numbers as here:
   `_ACC` is A, `_LIP` is L, `_SIZE` is d, `_FAST` is V, and X is one arrow. `the_limit_stays_apart`
   there allows for 8 p where 4 p is enough here.
2. The joins 1 and 3 to 7 of `fact_a_motion_exists`, from the row of numbers to a motion.
3. Where |x| >= d at the end of a span, a new span starts there with the same V, by 4. The two are
   one motion, as join 7 there says. A span only ever adds to the motion. So for smaller and smaller
   d one motion is made longer and longer.
4. Each part of the pull across a plane is 0 at places in it, so polygons from a start in the plane
   stay in it, and so does their limit.

    uv run chemlean --evidence three_bodies/fact_a_central_motion_exists.chem.py
"""

from chemlean import *

_motion = use("fact_a_motion_exists")
_step = use("fact_one_step_exists")

_SIZE = unknown("d", above=0)
_k = unknown("k", above=0)


def _arrow(name):
    return [unknown(name + way) for way in "xyz"]


def _dot(one, other):
    return sum(a * b for a, b in zip(one, other, strict=True))


def _size(arrow):
    return sqrt(_dot(arrow, arrow))


def _toward(way):
    size = _size(way)
    return [part / size**3 for part in way]


@theorem
def the_central_pull_is_at_most_A():
    """|k x / |x|^3|^2 <= (4 k / d^2)^2 for |x| >= d / 2: k^2 times the bound for one pull."""
    way = _arrow("p")
    with given(_size(way) >= _SIZE / 2):
        square = sum(x**2 for x in _toward(way))
        one = show(square <= 16 / _SIZE**4, using=[_size(way) ** 4 >= _SIZE**4 / 16])
        pulled = [-_k * x for x in _toward(way)]
        return one and show(
            _dot(pulled, pulled) <= (4 * _k / _SIZE**2) ** 2,
            using=[
                _dot(pulled, pulled) == _k**2 * square,
                _k**2 * square <= _k**2 * (16 / _SIZE**4),
            ],
        )


@theorem
def a_bound_on_a_square_grows_with_k():
    """If |q|^2 <= c^2 |g|^2, then |k q|^2 <= (k c)^2 |g|^2."""
    small, big, top = unknown("|q|^2"), unknown("|g|^2"), unknown("c")
    with given(small <= top**2 * big):
        return show(
            _k**2 * small <= (_k * top) ** 2 * big, using=[_k**2 * small <= _k**2 * (top**2 * big)]
        )


@theorem
def the_central_pull_changes_by_at_most_L_a_unit():
    """|pull at p - pull at q| <= (16 k / d^3) |p - q| for p and q both at least d / 2 long: k times
    `fact_one_step_exists.the_pull_changes_by_at_most_16_over_d_cubed_a_unit`, by the lemma above.
    **Joined by hand:** the |q|^2, c, and |g|^2 of the lemma are |pull of p - pull of q|^2,
    16 / d^3, and |p - q|^2.
    """
    return (
        _step.the_pull_changes_by_at_most_16_over_d_cubed_a_unit()
        and a_bound_on_a_square_grows_with_k()
    )


@theorem
def the_central_energy_stays():
    """(x'^2 + y'^2 + z'^2) / 2 - k / |x| does not change where x'' = -k x / |x|^3."""
    place, speed = _arrow("x"), _arrow("v")
    r = _size(place)
    with given(r > 0):
        rates = [*zip(place, speed, strict=True)]
        rates += [(v, -_k * x / r**3) for x, v in zip(place, speed, strict=True)]
        return show(change(_dot(speed, speed) / 2 - _k / r, rates) == 0)


@theorem
def the_speed_is_bounded_away_from_0():
    """With v^2 / 2 - k / r = E, E <= c, and r >= d: v^2 <= 2 c + 2 k / d."""
    r, square = unknown("r", above=0), unknown("v^2")
    energy, top = unknown("E"), unknown("c")
    with given(square / 2 - _k / r == energy, energy <= top, r >= _SIZE):
        return show(square <= 2 * top + 2 * _k / _SIZE, using=[_k / r <= _k / _SIZE])


@theorem
def spans_of_one_length_reach_any_time():
    """If each span of length h adds h to the time reached, then n spans reach n h, and so any T."""
    reach, more, count = unknown("t reached"), unknown("t reached next"), unknown("n")
    span, goal = unknown("h", above=0), unknown("T")
    goes = repeats(
        [(reach, more), (count, count + 1)],
        start=[(reach, 0), (count, 0)],
        keeps=[reach >= count * span, count >= 0],
        new=[more],
        each=[more >= reach + span],
    )
    with given(count >= goal / span):
        enough = show(count * span >= goal)
    with given(count * span >= goal, reach >= count * span):
        late = show(reach >= goal)
    return goes and enough and late


@theorem
def a_central_motion_exists():
    """There is a motion from each start away from 0, for as long as it keeps away from 0.

    It joins the parts above and the polygons, as the top of this file says.
    """
    return (
        the_central_pull_is_at_most_A()
        and the_central_pull_changes_by_at_most_L_a_unit()
        and _step.the_span_h_is_short_enough()
        and _motion.a_polygon_stays_near_its_start()
        and _motion.a_polygon_goes_at_most_its_greatest_rate()
        and _motion.two_polygons_stay_close()
        and _motion.a_polygon_nearly_obeys()
        and _motion.the_gaps_of_the_row_halve()
        and _motion.a_row_goes_on_a_path()
        and _motion.there_is_a_number_for_the_row()
        and _motion.the_limit_is_above_each_low_side()
        and _motion.what_is_below_each_margin_is_not_above_zero()
        and _motion.the_limit_obeys_the_inequality()
        and _motion.the_limit_stays_apart()
        and _motion.the_limit_starts_right()
        and _motion.the_inequality_gives_the_rate()
        and the_central_energy_stays()
        and the_speed_is_bounded_away_from_0()
        and spans_of_one_length_reach_any_time()
    )
