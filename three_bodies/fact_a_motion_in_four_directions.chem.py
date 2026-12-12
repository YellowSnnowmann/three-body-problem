"""The motion is there, is the only one, and goes on while no two meet: in four directions too.

A part of `general_theorem.chem.py`. `fact_a_motion_exists`, `fact_one_step_exists`,
`for_ever_after`, and `fact_the_motion_goes_on` show this for arrows of three parts. Some solvers
take starts in more directions. This file shows again, with arrows of four parts, each step of those
proofs that looks at the parts of an arrow. It has no `sorry`.

**Why four is every number.** Take the centre of mass as at rest. The arrows from body 1 to bodies
2 and 3, and their rates, are four arrows. They span at most four directions, and gravity pulls
along the first two. So a start in any number of directions is one in four, after a turn of the
axes. The turn is by reading.

**The statement.** Masses above 0, G above 0, a size d above 0. From each start with distances at
least d and relative speeds at most V there is a motion for a span h, from d, G M, and V alone, with
distances at least d / 2 (Picard and Lindelof). There is only one. It goes on span after span while
no two are within d, as the energy stays and so V does.

**The tree.** S: shown here. T: shown in the file that is named, about numbers alone, so it does
not ask how many parts an arrow has.

- `the_motion_goes_on_in_four_directions`
  - a span: `one_step_exists_in_four_directions`
    - the arrows: S, sections 1 and 2.
    - polygons, their limit, and the rate of the limit: T, `fact_a_motion_exists`.
    - the span h: T, `fact_one_step_exists.the_span_h_is_short_enough` and `the_formula_for_D...`.
  - V stays: S, `the_energy_stays_the_same_in_four_directions` and the ceiling after it.
  - only one: S, section 4, with `for_ever_after.what_starts_at_zero_stays_at_zero` (T).
  - spans reach any time: T, `fact_the_motion_goes_on.spans_reach_any_time`.

**Joined by reading**, as in the files that are named:

1. The seven readings at the top of `fact_a_motion_exists`, with four parts for three. There the
   pairs 12 and 13 are at most 4 p off, by `four_numbers_near_make_an_arrow_near`.
2. The readings at the top of `fact_one_step_exists`: the e1, e2, e3 of the three pulls, and the L,
   c, |g|^2, and |q|^2 of `a_bound_on_a_rate_gives_one_on_a_square`.
3. That a formula which `_adds_up` shows to be a sum of products, with no factor below zero, is not
   below zero.
4. Uniqueness: S is a sum of squares with factors above 0, so S = 0 means that each gap is 0.
5. The units: the theorems of the span are without units, and the rest have them.

    uv run chemlean --sorries three_bodies/fact_a_motion_in_four_directions.chem.py
"""

from chemlean import *

_raw = use("interacting_bodies")
_fates = use("three_body_fates")
_motion = use("fact_a_motion_exists")
_step = use("fact_one_step_exists")
_after = use("for_ever_after")
_goes = use("fact_the_motion_goes_on")

_WAYS = "xyzw"
_HALF = exact("1/2")


def _dot(one, other):
    return sum(a * b for a, b in zip(one, other, strict=True))


def _size(arrow):
    return sqrt(sum(a**2 for a in arrow))


def _less(one, other):
    return [a - b for a, b in zip(one, other, strict=True)]


def _plus(one, other):
    return [a + b for a, b in zip(one, other, strict=True)]


def _toward(way):
    size = _size(way)
    return [x / size**3 for x in way]


def _most_change(one, other):
    a, b = _size(one), _size(other)
    return (a + b) / (a**2 * b**2)


def _short_of(one, other):
    """Factors that make |a| |b| - a.b, which is |(|b| a - |a| b)|^2 over 2 |a| |b|."""
    a, b = _size(one), _size(other)
    return [(1 / (2 * a * b), [b * x - a * y]) for x, y in zip(one, other, strict=True)]


def _pulls_differ(one, other):
    """Parts that make L^2 |one - other|^2 - |pull of one - pull of other|^2, L as above."""
    a, b = _size(one), _size(other)
    share = 2 * (a**2 + a * b + b**2) / (a**4 * b**4)
    return [(share, *some) for some in _short_of(one, other)]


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


# --- 1. The arrows of the polygons, as in `fact_a_motion_exists`. ---

_SIZE = unknown("d", above=0)
_FAST = unknown("V", above=0)
_piece, _room = unknown("q"), unknown("p")
_most, _more = unknown("m"), unknown("M")
_moved, _turned = unknown("rho"), unknown("sigma")


def _arrow(name):
    return [unknown(name + way) for way in _WAYS]


_P, _Q, _R = _arrow("a"), _arrow("b"), _arrow("c")


@theorem
def the_triangle_inequality_in_four():
    """|a + b| <= |a| + |b|, from (a.b)^2 <= |a|^2 |b|^2."""
    both = _plus(_P, _Q)
    return show(
        _size(both) <= _size(_P) + _size(_Q),
        using=[
            _dot(_P, _P) * _dot(_Q, _Q) >= _dot(_P, _Q) ** 2,
            _dot(_P, _Q) <= _size(_P) * _size(_Q),
            _dot(both, both) <= (_size(_P) + _size(_Q)) ** 2,
        ],
    )


def _triangle(one, other):
    return the_triangle_inequality_in_four.where(
        [*zip(_P, one, strict=True), *zip(_Q, other, strict=True)]
    )


@theorem
def a_piece_moves_an_arrow_of_four_at_most_q_times_the_rate():
    """If |a| <= m and |b| <= M, then |a + q b| <= m + q M, for q >= 0."""
    added = [_piece * b for b in _Q]
    with given(_piece >= 0, _size(_P) <= _most, _size(_Q) <= _more):
        return show(
            _size(_plus(_P, added)) <= _most + _piece * _more,
            using=[
                _triangle(_P, added),
                _dot(added, added) == (_piece * _size(_Q)) ** 2,
                _size(added) <= _piece * _size(_Q),
                _piece * _size(_Q) <= _piece * _more,
            ],
        )


@theorem
def what_is_off_by_a_little_in_four_is_still_apart_and_slow():
    """If |a + b| >= d and |b| <= rho <= d / 2, then |a| >= d / 2. And |a + b| <= |a| + |b|."""
    both = _plus(_P, _Q)
    with given(_size(both) >= _SIZE, _size(_Q) <= _moved, _moved <= _SIZE / 2):
        apart = show(_size(_P) >= _SIZE / 2, using=[_triangle(_P, _Q)])
    with given(_size(_P) <= _FAST, _size(_Q) <= _turned):
        return apart and show(_size(both) <= _FAST + _turned, using=[_triangle(_P, _Q)])


@theorem
def three_arrows_of_four_in_a_row():
    """If |a|, |b|, |c| are at most m, M, and m, then |a + b + c| <= M + 2 m."""
    whole = _plus(_plus(_P, _Q), _R)
    x = unknown("x")
    with given(_size(_P) <= _most, _size(_Q) <= _more, _size(_R) <= _most):
        return show(
            _size(whole) <= _more + 2 * _most,
            using=[
                *[_motion.a_square_is_not_below_zero.where([(x, part)]) for part in whole],
                _dot(whole, whole) >= 0,
                _triangle(_P, _Q),
                _triangle(_plus(_P, _Q), _R),
            ],
        )


@theorem
def a_part_of_four_is_at_most_the_size():
    """Each part of an arrow is at most its size, and so is minus that part. Shown for the first."""
    return show(sqrt(_P[0] ** 2) <= _size(_P), using=[_P[0] ** 2 <= _dot(_P, _P)]) and all(
        [
            show(_P[0] <= _size(_P), using=[sqrt(_P[0] ** 2) <= _size(_P)]),
            show(-_P[0] <= _size(_P), using=[sqrt(_P[0] ** 2) <= _size(_P)]),
        ]
    )


@theorem
def four_numbers_near_make_an_arrow_near():
    """If each of the four parts of an arrow is at most 2 p in size, the arrow is at most 4 p."""
    near = [claim for part in _P for claim in (part <= 2 * _room, -part <= 2 * _room)]
    with given(_room >= 0, *near):
        return show(
            _size(_P) <= 4 * _room,
            using=[
                *[part**2 <= 4 * _room**2 for part in _P],
                _dot(_P, _P) <= (4 * _room) ** 2,
            ],
        )


# --- 2. The pulls, as in `fact_one_step_exists`. ---


@theorem
def a_pull_in_four_is_at_most_4_over_d_squared():
    """The pull of one body on another, with no masses, is at most 4 / d^2 if d / 2 apart."""
    way = _arrow("p")
    with given(_size(way) >= _SIZE / 2):
        return show(
            sum(x**2 for x in _toward(way)) <= 16 / _SIZE**4,
            using=[_size(way) ** 4 >= _SIZE**4 / 16],
        )


@theorem
def the_pull_in_four_changes_by_at_most_16_over_d_cubed_a_unit():
    """|pull of p - pull of q|^2 <= (16 / d^3)^2 |p - q|^2, if p and q are both at least d / 2."""
    one, other = _arrow("p"), _arrow("q")
    a, b = _size(one), _size(other)
    with given(a >= _SIZE / 2, b >= _SIZE / 2):
        gap, pull = _less(one, other), _less(_toward(one), _toward(other))
        rate = _most_change(one, other)
        exactly = _adds_up(rate**2 * _dot(gap, gap) - _dot(pull, pull), *_pulls_differ(one, other))
        small = show(
            rate <= 16 / _SIZE**3,
            using=[a * b**2 >= _SIZE**3 / 8, a**2 * b >= _SIZE**3 / 8],
        )
        return (
            exactly
            and small
            and show(rate >= 0)
            and _step.a_bound_on_a_rate_gives_one_on_a_square()
        )


_G = unknown("G", above=0)
_n1, _n2, _n3 = (unknown(f"m{i}", above=0) for i in (1, 2, 3))
_EVERY = _n1 + _n2 + _n3
_U, _V, _W = _arrow("u"), _arrow("v"), _arrow("w")
_wa, _wb, _wc = (unknown(n, above=0) for n in ("a", "b", "c"))
_cap = unknown("c0")


@theorem
def a_sum_of_three_arrows_of_four():
    """|a u + b v + c w|^2 <= ((a + b + c) c0)^2, if |u|, |v|, |w| <= c0, for a, b, c above 0."""
    pairs = ((_U, _V), (_U, _W), (_V, _W))
    squares = [_dot(x, x) * _dot(y, y) >= _dot(x, y) ** 2 for x, y in pairs]
    claims = [_dot(x, y) <= _size(x) * _size(y) for x, y in pairs]
    total = [_wa * x + _wb * y + _wc * z for x, y, z in zip(_U, _V, _W, strict=True)]
    reach = _wa * _size(_U) + _wb * _size(_V) + _wc * _size(_W)
    with given(_size(_U) <= _cap, _size(_V) <= _cap, _size(_W) <= _cap, _cap >= 0):
        return show(
            sum(x**2 for x in total) <= ((_wa + _wb + _wc) * _cap) ** 2,
            using=[
                *squares,
                *claims,
                sum(x**2 for x in total) <= reach**2,
                _wa * _size(_U) <= _wa * _cap,
                _wb * _size(_V) <= _wb * _cap,
                _wc * _size(_W) <= _wc * _cap,
                reach <= (_wa + _wb + _wc) * _cap,
                reach >= 0,
                reach**2 <= ((_wa + _wb + _wc) * _cap) ** 2,
            ],
        )


@theorem
def the_three_pulls_in_four_add_up_to_at_most_2_g_c():
    """The size of G ((m1 + m2) e1 + m3 e2 - m3 e3) is at most 2 g c, if each e is at most c."""
    one, two, three = _arrow("e1"), _arrow("e2"), _arrow("e3")
    minus = [-x for x in three]
    weights = (_G * (_n1 + _n2), _G * _n3, _G * _n3)
    total = [
        _G * ((_n1 + _n2) * a + _n3 * b - _n3 * c) for a, b, c in zip(one, two, three, strict=True)
    ]
    flat = [*zip(_U, one, strict=True), *zip(_V, two, strict=True), *zip(_W, minus, strict=True)]
    flat += [(_wa, weights[0]), (_wb, weights[1]), (_wc, weights[2])]
    with given(_size(one) <= _cap, _size(two) <= _cap, _size(three) <= _cap, _cap >= 0):
        return show(
            sum(x**2 for x in total) <= (2 * _G * _EVERY * _cap) ** 2,
            using=[
                _size(minus) <= _cap,
                a_sum_of_three_arrows_of_four.where(flat),
                (_G * (_n1 + _n2) + 2 * _G * _n3) * _cap >= 0,
                (_G * (_n1 + _n2) + 2 * _G * _n3) * _cap <= 2 * _G * _EVERY * _cap,
                ((_G * (_n1 + _n2) + 2 * _G * _n3) * _cap) ** 2 <= (2 * _G * _EVERY * _cap) ** 2,
            ],
        )


# --- A span. ---


@theorem
def one_step_exists_in_four_directions():
    """`fact_one_step_exists.one_step_exists`, for places and speeds with four parts.

    The arrows are above. The rest of `fact_a_motion_exists` is about numbers alone: how far a
    polygon is from its start, how far two polygons are apart, and the limit of each number of the
    state. Its A is 8 G M / d^2 and its L is 32 G M / d^3, as there, from the pulls above.
    """
    return (
        a_piece_moves_an_arrow_of_four_at_most_q_times_the_rate()
        and what_is_off_by_a_little_in_four_is_still_apart_and_slow()
        and _motion.a_polygon_stays_near_its_start()
        and _motion.a_polygon_goes_at_most_its_greatest_rate()
        and three_arrows_of_four_in_a_row()
        and _motion.a_piece_adds_at_most_this_to_the_gap()
        and _motion.two_polygons_stay_close()
        and _motion.a_polygon_nearly_obeys()
        and a_part_of_four_is_at_most_the_size()
        and _motion.the_gaps_of_the_row_halve()
        and _motion.a_row_goes_on_a_path()
        and _motion.there_is_a_number_for_the_row()
        and _motion.the_limit_is_above_each_low_side()
        and _motion.what_is_below_each_margin_is_not_above_zero()
        and four_numbers_near_make_an_arrow_near()
        and _motion.the_limit_stays_apart()
        and _motion.the_limit_starts_right()
        and _motion.the_limit_obeys_the_inequality()
        and _motion.the_inequality_gives_the_rate()
        and _motion.the_bodies_obey_if_the_pairs_do()
        and a_pull_in_four_is_at_most_4_over_d_squared()
        and the_pull_in_four_changes_by_at_most_16_over_d_cubed_a_unit()
        and the_three_pulls_in_four_add_up_to_at_most_2_g_c()
        and _step.the_span_h_is_short_enough()
        and _step.the_formula_for_D_does_it()
    )


# --- 3. The energy, and so the speeds, with units. ---

_strength = unknown("G", "m^3 kg^-1 s^-2", above=0)
_m1, _m2, _m3 = (unknown(f"m{i}", "kg", above=0) for i in (1, 2, 3))
_all = _m1 + _m2 + _m3
_masses = (_m1, _m2, _m3)
_PAIRS = ((0, 1), (0, 2), (1, 2))


def _vector(name, unit):
    return [unknown(name + way, unit) for way in _WAYS]


_places = [_vector(f"x{i}", "m") for i in (1, 2, 3)]
_speeds = [_vector(f"v{i}", "m/s") for i in (1, 2, 3)]
_three = [_raw.body(m, x, v) for m, x, v in zip(_masses, _places, _speeds, strict=True)]
_apart = [_size(_less(_places[j], _places[i])) for i, j in _PAIRS]


def _pulled(bodies):
    pull = _raw.gravity(_strength)
    gains = []
    for one in bodies:
        pulls = [pull(one, other) for other in bodies if other is not one]
        gains.append([sum(forces) / one.mass for forces in zip(*pulls, strict=True)])
    return gains


@theorem
def the_energy_stays_the_same_in_four_directions():
    """What `energy` in `three_body_fates` works out never changes while no two meet."""
    rates = []
    with given(*(d > 0 for d in _apart)):
        for place, speed, gain in zip(_places, _speeds, _pulled(_three), strict=True):
            rates += [*zip(place, speed, strict=True), *zip(speed, gain, strict=True)]
        return show(change(_fates.energy(_three, _strength), rates) == 0)


@theorem
def speeds_in_four_have_a_ceiling_while_the_bodies_are_apart():
    """If all distances are at least f, then T <= E + G (m1 m2 + m1 m3 + m2 m3) / f."""
    least = unknown("f", "m", above=0)
    by_pairs = sum(
        _masses[i] * _masses[j] / _all * sum(a**2 for a in _less(_speeds[j], _speeds[i]))
        for i, j in _PAIRS
    )
    with given(*(d >= least for d in _apart)):
        both = [_strength * _masses[i] * _masses[j] for i, j in _PAIRS]
        return _adds_up(
            _fates.energy(_three, _strength) + sum(both) / least - by_pairs / 2,
            *((b / (least * d), d - least) for b, d in zip(both, _apart, strict=True)),
        )


# --- 4. Only one, as in `for_ever_after`. ---

_beat = unknown("k", "s^-1", above=0)


@theorem
def two_pulls_in_four_differ_by_at_most_this():
    """L (k |g|^2 + |g'|^2 / k) + 2 g'.(pull of p - pull of q) >= 0 for one pair, with g = p - q."""
    one, other, pace = _vector("p", "m"), _vector("q", "m"), _vector("g'", "m/s")
    with given(_size(one) > 0, _size(other) > 0):
        gap, pull = _less(one, other), _less(_toward(one), _toward(other))
        rate = _most_change(one, other)
        return _adds_up(
            rate * (_beat * _dot(gap, gap) + _dot(pace, pace) / _beat) + 2 * _dot(pace, pull),
            *((rate / _beat, [p + _beat * q / rate]) for p, q in zip(pace, pull, strict=True)),
            *((_beat / rate, *some) for some in _pulls_differ(one, other)),
        )


@theorem
def the_gap_between_two_motions_in_four_obeys_this():
    """m1 times the change of the gap between two velocities is the sum of G m1 m (p - q)."""
    again = [
        _raw.body(m, _vector(f"y{i}", "m"), _vector(f"w{i}", "m/s"))
        for i, m in enumerate(_masses, start=1)
    ]
    ways = [[_less(x.place, three[0].place) for x in three[1:]] for three in (_three, again)]
    with given(
        *(_size(way) > 0 for two in ways for way in two),
        *(_size(_less(three[2].place, three[1].place)) > 0 for three in (_three, again)),
    ):
        gains = [_pulled(three)[0] for three in (_three, again)]
        pulls = [_less(_toward(p), _toward(q)) for p, q in zip(*ways, strict=True)]
        return all(
            show(_m1 * (a - b) == _strength * _m1 * (_m2 * p + _m3 * q))
            for a, b, p, q in zip(*gains, *pulls, strict=True)
        )


@theorem
def two_motions_in_four_part_no_faster_than_this():
    """S' <= K S, as `for_ever_after.two_motions_part_no_faster_than_this`, in four directions."""
    gaps = [_vector(f"g{i}", "m") for i in (1, 2, 3)]
    paces = [_vector(f"h{i}", "m/s") for i in (1, 2, 3)]
    pulls = [_vector(f"p{i}{j}", "m^-2") for i, j in _PAIRS]
    changes = [unknown(f"L{i}{j}", "m^-3", above=0) for i, j in _PAIRS]
    forces = [[0, 0, 0, 0] for _ in _masses]
    for (i, j), pull in zip(_PAIRS, pulls, strict=True):
        both = _strength * _masses[i] * _masses[j]
        forces[i] = [f + both * p for f, p in zip(forces[i], pull, strict=True)]
        forces[j] = [f - both * p for f, p in zip(forces[j], pull, strict=True)]
    rates = []
    for mass, gap, pace, force in zip(_masses, gaps, paces, forces, strict=True):
        rates += [*zip(gap, pace, strict=True)]
        rates += [(h, f / mass) for h, f in zip(pace, force, strict=True)]
    odds = sum(
        m * (_beat**2 * _dot(g, g) + _dot(h, h))
        for m, g, h in zip(_masses, gaps, paces, strict=True)
    )
    factor = _beat + 2 * _strength * _all * sum(changes) / _beat
    left = factor * odds - change(odds, rates)
    parts = [
        (_beat * m, [_beat * a - b])
        for m, g, h in zip(_masses, gaps, paces, strict=True)
        for a, b in zip(g, h, strict=True)
    ]
    for (i, j), rate, pull in zip(_PAIRS, changes, pulls, strict=True):
        both, third = _strength * _masses[i] * _masses[j], _masses[3 - i - j]
        gap, pace = _less(gaps[j], gaps[i]), _less(paces[j], paces[i])
        left = left - both * (
            rate * (_beat * _dot(gap, gap) + _dot(pace, pace) / _beat) + 2 * _dot(pace, pull)
        )
        for arrows, times in ((gaps, _beat), (paces, 1 / _beat)):
            a, b, c = arrows[i], arrows[j], arrows[3 - i - j]
            parts += [(both * rate * times, [x + y]) for x, y in zip(a, b, strict=True)]
            parts += [
                (2 * _strength * rate * times * _masses[i] * (_masses[i] + third), [x]) for x in a
            ]
            parts += [
                (2 * _strength * rate * times * _masses[j] * (_masses[j] + third), [x]) for x in b
            ]
            parts += [(2 * _strength * rate * times * _all * third, [x]) for x in c]
    return _adds_up(left, *parts)


@theorem
def a_start_in_four_directions_has_one_motion():
    """S starts at 0, S' <= K S, and so S stays 0."""
    return (
        two_pulls_in_four_differ_by_at_most_this()
        and the_gap_between_two_motions_in_four_obeys_this()
        and two_motions_in_four_part_no_faster_than_this()
        and _after.what_starts_at_zero_stays_at_zero()
    )


# --- The theorem. ---


@theorem
def the_motion_goes_on_in_four_directions():
    """There is one motion from each start, and it goes on while no two bodies are within d."""
    return (
        one_step_exists_in_four_directions()
        and the_energy_stays_the_same_in_four_directions()
        and speeds_in_four_have_a_ceiling_while_the_bodies_are_apart()
        and _goes.spans_reach_any_time()
        and a_start_in_four_directions_has_one_motion()
    )
