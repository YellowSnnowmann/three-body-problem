"""The far energy moves at most 3 G m3 mu r^2 / (R - r)^4 for each metre that the far body goes.

A part of `tree_what_is_left.chem.py`. R is the arrow from the centre of the pair to the far body,
r the arrow from body 1 to body 2, mu = m1 m2 / (m1 + m2), and f(x) = x / |x|^3. The arrows from the
bodies of the pair to the far one are R + s1 and R + s2, with s1 = m2 r / (m1 + m2) and
s2 = -m1 r / (m1 + m2). The pull on the far body is that of the pair put at its centre, and
-G m3 g on top, with g = m1 f(R + s1) + m2 f(R + s2) - (m1 + m2) f(R). Here |g| is bounded:

1. `the_slopes_of_a_pull`: along the line x = R + t s, the rates of v.f(x) are these two formulas.
2. `a_cross_is_never_longer_than_the_two` to `the_second_slope_is_at_most_this`: the second is at
   most 6 |s|^2 / |x|^4, for a unit arrow v.
3. `the_line_stays_this_far`: |x| >= |R| - |s| for 0 <= t <= 1.
4. `a_bend_bounds_the_miss`: a second rate at most M leaves f(1) - f(0) - f'(0) at most M / 2.
5. `the_first_slopes_cancel`: m1 f'(0) of s1 and m2 f'(0) of s2 add to 0.
6. `the_two_misses_add_to_this` and `every_way_bounds_the_size`.

**Joined by hand** (read, not checked):

- The names of each theorem are those of the next: `a`, `b`, `c` are v.x, s.x, and v.s, and `p`
  and `q` are |x| and |s|. The pull bound of theorem 2 is used at each t from 0 to 1, with the M of
  theorem 4 equal to 6 |s|^2 / (|R| - |s|)^4, as |x| >= |R| - |s| > 0 there.
- |s1| and |s2| are below r = |r|, so |R| - |s| >= R - r > 0 for both.
- The bound holds for every unit arrow v, so for v = g / |g|. If g = 0 there is nothing to show.
"""

from chemlean import *

_raw = use("interacting_bodies")


def _arrow(name, unit=None):
    return [unknown(name + way, unit) if unit else unknown(name + way) for way in "xyz"]


def _dot(one, other):
    return sum(a * b for a, b in zip(one, other, strict=True))


def _cross(one, other):
    (a, b, c), (x, y, z) = one, other
    return [b * z - c * y, c * x - a * z, a * y - b * x]


# --- 1. The rates of v.f along a line. ---


@theorem
def the_slopes_of_a_pull():
    """With x' = s: (v.x / |x|^3)' = c / p^3 - 3 a b / p^5, and its rate is the second formula.

    a = v.x, b = s.x, c = v.s, p = |x|, q = |s|.
    """
    x, v, s = _arrow("x"), _arrow("v"), _arrow("s")
    p = sqrt(_dot(x, x))
    with given(p > 0):
        a, b, c, qq = _dot(v, x), _dot(s, x), _dot(v, s), _dot(s, s)
        rates = list(zip(x, s, strict=True))
        first = c / p**3 - 3 * a * b / p**5
        second = (-6 * c * b - 3 * a * qq) / p**5 + 15 * a * b**2 / p**7
        return show(change(a / p**3, rates) == first) and show(change(first, rates) == second)


# --- 2. How large the second rate can be. ---


@theorem
def a_cross_is_never_longer_than_the_two():
    """(P.Q)^2 <= (P.P) (Q.Q), as the difference is |P x Q|^2."""
    one, other = _arrow("P"), _arrow("Q")
    turned = _cross(one, other)
    both = _dot(one, one) * _dot(other, other)
    return show(both - _dot(one, other) ** 2 == _dot(turned, turned)) and show(
        _dot(one, other) ** 2 <= both, using=[c**2 >= 0 for c in turned]
    )


@theorem
def what_lies_across_obeys_this():
    """With P = |x|^2 v - a x and Q = |x|^2 s - b x, for a unit arrow v.

    P.P = p^2 (p^2 - a^2), Q.Q = p^2 (p^2 q^2 - b^2), and P.Q = p^2 g, with g = c p^2 - a b.
    """
    x, v, s = _arrow("x"), _arrow("v"), _arrow("s")
    pp, a, b, c, qq = _dot(x, x), _dot(v, x), _dot(s, x), _dot(v, s), _dot(s, s)
    one = [pp * vi - a * xi for vi, xi in zip(v, x, strict=True)]
    other = [pp * si - b * xi for si, xi in zip(s, x, strict=True)]
    unit = _dot(v, v)
    return (
        show(_dot(one, one) == pp**2 * unit - 2 * a**2 * pp + a**2 * pp)
        and show(_dot(other, other) == pp**2 * qq - b**2 * pp)
        and show(_dot(one, other) == pp**2 * c - pp * a * b)
    )


_a, _b, _g = unknown("a"), unknown("b"), unknown("g")
_across, _along = unknown("W"), unknown("Z")
_pp, _qq = unknown("p2", above=0), unknown("q2", above=0)


@theorem
def a_part_across_is_at_most_the_two():
    """g^2 <= W Z, with W = p^2 - a^2 and Z = p^2 q^2 - b^2, from the last two and p^4 > 0.

    The last theorem gives P.P = p^2 W for a unit v, and the one before (p^2 g)^2 <= p^2 W p^2 Z.
    """
    with given(_across >= 0, _along >= 0, (_pp * _g) ** 2 <= _pp * _across * (_pp * _along)):
        return show(
            _g**2 <= _across * _along,
            using=[_pp**2 * (_across * _along - _g**2) >= 0],
        )


_big_x, _big_y, _room = unknown("X"), unknown("Y"), unknown("V")


@theorem
def a_sum_of_two_products_is_bounded():
    """If Y^2 <= W V and a^2 + W = p^2, W and V not below 0, then (a X - Y)^2 <= p^2 (X^2 + V)."""
    big_x, big_y, room = _big_x, _big_y, _room
    with given(_across >= 0, room >= 0, big_y**2 <= _across * room, _a**2 + _across == _pp):
        size = _a**2 * room + _across * big_x**2
        twice = 2 * _a * big_x * big_y
        cross = show(
            twice**2 <= size**2,
            using=[
                _a**2 * big_x**2 * (_across * room - big_y**2) >= 0,
                (_a**2 * room - _across * big_x**2) ** 2 >= 0,
            ],
        )
        inside = show(-twice <= size, using=[size >= 0, twice**2 <= size**2])
        return (
            cross
            and inside
            and show((_a * big_x - big_y) ** 2 <= _pp * (big_x**2 + room), using=[-twice <= size])
        )


@theorem
def the_pull_bends_at_most_this_much():
    """(a (9 b^2 - 3 m) - 6 b g)^2 <= 36 p^2 m^2, with m = p^2 q^2.

    It is the last theorem with X = 9 b^2 - 3 m, Y = 6 b g, W = p^2 - a^2, and V = 36 b^2 (m - b^2),
    and X^2 + V = 45 b^4 - 18 b^2 m + 9 m^2 <= 36 m^2.
    """
    with given(_a**2 <= _pp, _b**2 <= _pp * _qq, _g**2 <= (_pp - _a**2) * (_pp * _qq - _b**2)):
        m = _pp * _qq
        big_x, big_y = 9 * _b**2 - 3 * m, 6 * _b * _g
        across, room = _pp - _a**2, 36 * _b**2 * (m - _b**2)
        lemma = a_sum_of_two_products_is_bounded.where(
            [(_big_x, big_x), (_big_y, big_y), (_room, room), (_across, across)]
        )
        most = show(
            big_x**2 + room <= 36 * m**2,
            using=[36 * m**2 - big_x**2 - room == (m - _b**2) * (27 * m + 45 * _b**2)],
        )
        last = show(
            (_a * big_x - big_y) ** 2 <= 36 * _pp * m**2,
            using=[lemma, _pp * (36 * m**2 - big_x**2 - room) >= 0],
        )
        return most and last


@theorem
def the_second_slope_is_at_most_this():
    """(-6 c b - 3 a q^2) / p^5 + 15 a b^2 / p^7 <= 6 q^2 / p^4, with g = c p^2 - a b."""
    p, q = unknown("p", above=0), unknown("q", above=0)
    a, b, c = unknown("a"), unknown("b"), unknown("c")
    g = c * p**2 - a * b
    bent = a * (9 * b**2 - 3 * p**2 * q**2) - 6 * b * g
    with given(bent**2 <= 36 * p**2 * (p**2 * q**2) ** 2):
        second = (-6 * c * b - 3 * a * q**2) / p**5 + 15 * a * b**2 / p**7
        top = 6 * p**3 * q**2
        size = show(bent <= top, using=[top > 0, (top - bent) * (top + bent) >= 0])
        same = show(second * p**7 == bent)
        return size and same and show(second <= 6 * q**2 / p**4, using=[second * p**7 <= top])


# --- 3. The line stays away from 0. ---


@theorem
def the_line_stays_this_far():
    """With |x|^2 = R^2 + 2 t (R.s) + t^2 q^2, R.s >= -R q, and 0 <= t <= 1: |x| >= R - q."""
    far, q = unknown("R", above=0), unknown("q", above=0)
    along, t, p = unknown("Rs"), unknown("t"), unknown("p", above=0)
    with given(
        along >= -far * q,
        t >= 0,
        t <= 1,
        p**2 == far**2 + 2 * t * along + t**2 * q**2,
        far > q,
    ):
        low = far - t * q
        steps = show(low >= far - q, using=[q * (1 - t) >= 0]) and show(
            p**2 >= low**2, using=[t * (along + far * q) >= 0]
        )
        return steps and show(p >= far - q, using=[low > 0, p**2 >= low**2, (p - low) >= 0])


# --- 4. From the second rate to the miss. ---

_t = unknown("t")
_f, _f1, _f2 = unknown("f"), unknown("f'"), unknown("f''")
_first, _slope = unknown("n204_26"), unknown("f'(0)")
_most = unknown("M")


@theorem
def a_bend_keeps_the_slope_in():
    """With f'' <= M: f' <= f'(0) + M t, as long as t <= 1."""
    return lasts(
        [(_t, 1), (_f1, _f2)],
        always=[],
        never_falls=[_t >= 0, _slope + _most * _t - _f1 >= 0],
        throughout=[_most - _f2 >= 0, 1 - _t >= 0],
    )


@theorem
def a_slope_bounds_the_miss():
    """With f' <= f'(0) + M t: f <= f(0) + f'(0) t + M t^2 / 2, as long as t <= 1."""
    return lasts(
        [(_t, 1), (_f, _f1)],
        always=[],
        never_falls=[_t >= 0, _first + _slope * _t + _most * _t**2 / 2 - _f >= 0],
        throughout=[_slope + _most * _t - _f1 >= 0, 1 - _t >= 0],
    )


@theorem
def a_bend_bounds_the_miss():
    """Joined: with f'' <= M on the way from t = 0, f <= f(0) + f'(0) t + M t^2 / 2 at each t <= 1.

    So f(1) - f(0) - f'(0) <= M / 2.
    """
    return joined(
        [a_bend_keeps_the_slope_in, a_slope_bounds_the_miss],
        [(_t, 1), (_f, _f1), (_f1, _f2)],
        always=[_slope + _most * _t - _f1 >= 0, _first + _slope * _t + _most * _t**2 / 2 - _f >= 0],
        start=[
            _t >= 0,
            _slope + _most * _t - _f1 >= 0,
            _first + _slope * _t + _most * _t**2 / 2 - _f >= 0,
        ],
        throughout=[_most - _f2 >= 0, 1 - _t >= 0],
    )


# --- 5 and 6. The two bodies of the pair together. ---

_m1, _m2, _m3 = (unknown(f"m{i}", "kg", above=0) for i in (1, 2, 3))


@theorem
def the_first_slopes_cancel():
    """m1 f'(0) of s1 plus m2 f'(0) of s2 is 0, as m1 s1 + m2 s2 = 0."""
    x, v, r = _arrow("R"), _arrow("v"), _arrow("r")
    p = sqrt(_dot(x, x))
    with given(p > 0):
        both = 0
        for mass, share in ((_m1, _m2 / (_m1 + _m2)), (_m2, -_m1 / (_m1 + _m2))):
            s = [share * ri for ri in r]
            both = both + mass * (_dot(v, s) / p**3 - 3 * _dot(v, x) * _dot(s, x) / p**5)
        return show(both == 0 * both)


@theorem
def the_two_misses_add_to_this():
    """With q1 = m2 r / (m1 + m2), q2 = m1 r / (m1 + m2), f_i <= f0 + f'_i + 3 q_i^2 / e^4:

    m1 f1 + m2 f2 - (m1 + m2) f0 <= 3 mu r^2 / e^4, if m1 f'_1 + m2 f'_2 = 0. e is R - r.
    """
    one, two, start = unknown("f1"), unknown("f2"), unknown("f0")
    up, down = unknown("f'1"), unknown("f'2")
    r, e = unknown("r", above=0), unknown("e", above=0)
    q1, q2 = _m2 * r / (_m1 + _m2), _m1 * r / (_m1 + _m2)
    mu = _m1 * _m2 / (_m1 + _m2)
    with given(
        one <= start + up + 3 * q1**2 / e**4,
        two <= start + down + 3 * q2**2 / e**4,
        _m1 * up + _m2 * down == 0 * _m1 * up,
    ):
        sizes = show(_m1 * q1**2 + _m2 * q2**2 == mu * r**2)
        return sizes and show(
            _m1 * one + _m2 * two - (_m1 + _m2) * start <= 3 * mu * r**2 / e**4,
            using=[
                _m1 * (start + up + 3 * q1**2 / e**4 - one) >= 0,
                _m2 * (start + down + 3 * q2**2 / e**4 - two) >= 0,
            ],
        )


@theorem
def every_way_bounds_the_size():
    """For v = g / |g|: v is a unit arrow and v.g = |g|. So a bound on v.g for each v bounds |g|."""
    g = _arrow("g")
    size = sqrt(_dot(g, g))
    with given(size > 0):
        v = [gi / size for gi in g]
        return show(_dot(v, v) == 1) and show(_dot(v, g) == size)


# --- The joins with gravity and with the energy of the far body. ---


@theorem
def the_far_pull_is_that_of_the_centre_and_g():
    """By the library's gravity, mu_far R'' = -G m3 (m1 + m2) f(R) - G m3 g.

    R'' is the gain of the far body less that of the pair's centre, and mu_far = m3 (m1 + m2) / M.
    """
    strength = unknown("G", "m^3 kg^-1 s^-2", above=0)
    centre, far, r = _arrow("c", "m"), _arrow("R", "m"), _arrow("r", "m")
    share1, share2 = _m2 / (_m1 + _m2), _m1 / (_m1 + _m2)
    places = [
        [c - share1 * ri for c, ri in zip(centre, r, strict=True)],
        [c + share2 * ri for c, ri in zip(centre, r, strict=True)],
        [c + big for c, big in zip(centre, far, strict=True)],
    ]
    still = [quantity("0 m/s")] * 3
    bodies = [_raw.body(m, p, still) for m, p in zip((_m1, _m2, _m3), places, strict=True)]
    ways = [
        [big + share1 * ri for big, ri in zip(far, r, strict=True)],
        [big - share2 * ri for big, ri in zip(far, r, strict=True)],
    ]
    sizes = [sqrt(_dot(way, way)) for way in ways]
    whole = sqrt(_dot(far, far))
    pair, every = _m1 + _m2, _m1 + _m2 + _m3
    apart = sqrt(sum((b - a) ** 2 for a, b in zip(places[0], places[1], strict=True)))
    with given(whole > 0, apart > 0, *(size > 0 for size in sizes)):
        pull = _raw.gravity(strength)
        gains = []
        for one in bodies:
            forces = [pull(one, other) for other in bodies if other is not one]
            gains.append([sum(f) / one.mass for f in zip(*forces, strict=True)])
        claims = True
        for k in range(3):
            middle = (_m1 * gains[0][k] + _m2 * gains[1][k]) / pair
            g = (
                _m1 * ways[0][k] / sizes[0] ** 3
                + _m2 * ways[1][k] / sizes[1] ** 3
                - pair * far[k] / whole**3
            )
            left = _m3 * pair / every * (gains[2][k] - middle)
            claims = claims and show(
                left == -strength * _m3 * pair * far[k] / whole**3 - strength * _m3 * g
            )
        return claims


@theorem
def the_far_energy_changes_at_minus_the_extra_pull():
    """With n R'' = -G m3 M12 f(R) - G m3 g: (n |R'|^2 / 2 - G m3 M12 / |R|)' = -G m3 g.R'."""
    strength = unknown("G", "m^3 kg^-1 s^-2", above=0)
    n, pair = unknown("n", "kg", above=0), unknown("M12", "kg", above=0)
    far, pace, g = _arrow("R", "m"), _arrow("V", "m/s"), _arrow("g", "kg/m^2")
    size = sqrt(_dot(far, far))
    with given(size > 0):
        gains = [
            (-strength * _m3 * pair * x / size**3 - strength * _m3 * gi) / n
            for x, gi in zip(far, g, strict=True)
        ]
        rates = [*zip(far, pace, strict=True), *zip(pace, gains, strict=True)]
        energy = n * _dot(pace, pace) / 2 - strength * _m3 * pair / size
        return show(change(energy, rates) == -strength * _m3 * _dot(g, pace))


@theorem
def the_far_energy_moves_at_most_this_much():
    """|g| <= 3 mu r^2 / (R - r)^4, so the far energy changes by at most G m3 |g| for each metre."""
    return (
        the_slopes_of_a_pull()
        and a_cross_is_never_longer_than_the_two()
        and what_lies_across_obeys_this()
        and a_part_across_is_at_most_the_two()
        and a_sum_of_two_products_is_bounded()
        and the_pull_bends_at_most_this_much()
        and the_second_slope_is_at_most_this()
        and the_line_stays_this_far()
        and a_bend_bounds_the_miss()
        and the_first_slopes_cancel()
        and the_two_misses_add_to_this()
        and every_way_bounds_the_size()
        and the_far_pull_is_that_of_the_centre_and_g()
        and the_far_energy_changes_at_minus_the_extra_pull()
    )
