"""The tide on the leaver is small, and its spin stays bounded for as long as the pair is within A.

A part of `tree_slow_escapes.chem.py`. D is the arrow from the centre of the pair to the third body,
q the arrow from body 1 to body 2, r = |q|, R = |D|, M the mass of all three, f(x) = x / |x|^3.
The arrows from bodies 1 and 2 to the third are u1 = D + q1 and u2 = D - q2, with lengths of the
offsets |q1| = m2 r / (m1 + m2) and |q2| = m1 r / (m1 + m2).

**The tide** (for any masses and places with 0 < r < R):

    D'' = -G M D / R^3 + T,   |T| <= G M r / (R - r)^3,   R'' = h^2 / R^3 + D.D'' / R,

with h = |D x D'|. So h' <= R |T| and R'' + G M / R^2 <= h^2 / R^3 + G M r / (R - r)^3.

**The spin.** The sum of m x x x v is kept, and it is n D x D' + mu q x q' about the centre of
mass, with n = m3 (m1 + m2) / M and mu = m1 m2 / (m1 + m2). The pair's own spin is small while
r < A: its energy and r bound |q x q'|. So h is bounded by a number of the start, for all time.

**Joined by hand** (read, not checked):

- In `the_spin_of_the_leaver_is_bounded`: K = mu |q'|^2 / 2, S = mu l^2 / 2 with l = |q x q'|,
  P = G m1 m2, and P13 + P23 = G m3 (m1 + m2). |q x q'| <= r |q'| and |D'| >= 0 are used.
- The names of each theorem are those of the next. In `the_two_pulls_are_close`, a = |x| and
  b = |y| are each at least e = R - r, as |u_i| >= R - |q_i| >= R - r (`an_arm_is_this_long`).
- `the_pull_of_the_tide_is_small` takes |f(u_i) - f(D)| <= 2 |q_i| / e^3 from those two.
- Where h = 0, h is not smooth; then |h'| is read as the rate from either side, and h^2 has rate 0.
- The energy E and the total spin L are kept, as their rates are 0, so they have the values of the
  start. In `the_spin_of_the_leaver_is_bounded`, A bounds r and e0 = R0 - A <= R - A <= |u_i|,
  which holds on a stretch with r < A < R0 <= R.
"""

from chemlean import *

_raw = use("interacting_bodies")
_fates = use("three_body_fates")


def _arrow(name, unit=None):
    return [unknown(name + way, unit) if unit else unknown(name + way) for way in "xyz"]


def _dot(one, other):
    return sum(a * b for a, b in zip(one, other, strict=True))


def _cross(one, other):
    (a, b, c), (x, y, z) = one, other
    return [b * z - c * y, c * x - a * z, a * y - b * x]


_m1, _m2, _m3 = (unknown(f"m{i}", "kg", above=0) for i in (1, 2, 3))
_strength = unknown("G", "m^3 kg^-1 s^-2", above=0)
_pair, _all = _m1 + _m2, _m1 + _m2 + _m3


# --- The tide. ---


@theorem
def two_pulls_differ_by_this():
    """|x / a^3 - y / b^3|^2 = 1 / a^4 + 1 / b^4 - 2 (x.y) / (a^3 b^3), with a = |x|, b = |y|."""
    x, y = _arrow("x"), _arrow("y")
    a, b = sqrt(_dot(x, x)), sqrt(_dot(y, y))
    with given(a > 0, b > 0):
        gap = [p / a**3 - q / b**3 for p, q in zip(x, y, strict=True)]
        apart = [p - q for p, q in zip(x, y, strict=True)]
        squared = show(_dot(gap, gap) == 1 / a**4 + 1 / b**4 - 2 * _dot(x, y) / (a**3 * b**3))
        return squared and show(_dot(apart, apart) == a**2 + b**2 - 2 * _dot(x, y))


@theorem
def the_two_pulls_are_close():
    """With k = x.y <= a b: the last is at most (a + b)^2 |x - y|^2 / (a^4 b^4).

    And (a + b) / (a^2 b^2) <= 2 / e^3 if a and b are at least e. So |f(x) - f(y)| <= 2 |x - y| /
    e^3, as `o` is |x - y|.
    """
    a, b, e = (unknown(n, above=0) for n in ("a", "b", "e"))
    k, o, gap = unknown("k"), unknown("o"), unknown("gap2")
    with given(
        k <= a * b,
        o >= 0,
        o**2 == a**2 + b**2 - 2 * k,
        gap == 1 / a**4 + 1 / b**4 - 2 * k / (a**3 * b**3),
        a >= e,
        b >= e,
    ):
        lipschitz = show(
            gap <= (a + b) ** 2 * o**2 / (a**4 * b**4),
            using=[(a * b - k) * (a**2 + a * b + b**2) >= 0],
        )
        one = show(a * b**2 >= e**3, using=[(a - e) * b**2 >= 0, e * (b - e) * (b + e) >= 0])
        other = show(a**2 * b >= e**3, using=[(b - e) * a**2 >= 0, e * (a - e) * (a + e) >= 0])
        slope = show(
            (a + b) / (a**2 * b**2) <= 2 / e**3,
            using=[e**3 * (a + b) <= 2 * a**2 * b**2, one, other],
        )
        return (
            lipschitz
            and one
            and other
            and slope
            and show(
                gap <= (2 * o / e**3) ** 2,
                using=[
                    gap <= (a + b) ** 2 * o**2 / (a**4 * b**4),
                    (a + b) / (a**2 * b**2) <= 2 / e**3,
                    o**2
                    * (2 / e**3 - (a + b) / (a**2 * b**2))
                    * (2 / e**3 + (a + b) / (a**2 * b**2))
                    >= 0,
                ],
            )
        )


@theorem
def an_arm_is_this_long():
    """|D + q_i| >= R - |q_i|: with p = |D + q_i|, o = |q_i|, and D.q_i >= -R o."""
    far, o, p = unknown("R", above=0), unknown("o", above=0), unknown("p", above=0)
    along = unknown("Dq")
    with given(along >= -far * o, p**2 == far**2 + 2 * along + o**2, far > o):
        return show(p**2 >= (far - o) ** 2, using=[along + far * o >= 0]) and show(
            p >= far - o, using=[p**2 >= (far - o) ** 2, far - o > 0]
        )


@theorem
def a_dot_is_at_most_the_sizes():
    """(v.w)^2 <= (v.v)(w.w), as the difference is |v x w|^2."""
    v, w = _arrow("v"), _arrow("w")
    turned = _cross(v, w)
    both = _dot(v, v) * _dot(w, w)
    return show(both - _dot(v, w) ** 2 == _dot(turned, turned)) and show(
        _dot(v, w) ** 2 <= both, using=[c**2 >= 0 for c in turned]
    )


@theorem
def two_bounded_arrows_add_to_a_bounded_one():
    """|m1 v + m2 w| <= m1 B + m2 C, if |v| <= B, |w| <= C, and v.w squared is at most v.v w.w."""
    vv, ww, vw = unknown("vv"), unknown("ww"), unknown("vw")
    big, other = unknown("B", above=0), unknown("C", above=0)
    with given(vv >= 0, ww >= 0, vw**2 <= vv * ww, vv <= big**2, ww <= other**2):
        cross = show(
            vw**2 <= (big * other) ** 2,
            using=[(big**2 - vv) * ww >= 0, big**2 * (other**2 - ww) >= 0],
        )
        less = show(vw <= big * other, using=[big * other > 0, vw**2 <= (big * other) ** 2])
        return (
            cross
            and less
            and show(
                _m1**2 * vv + 2 * _m1 * _m2 * vw + _m2**2 * ww <= (_m1 * big + _m2 * other) ** 2,
                using=[
                    _m1**2 * (big**2 - vv) >= 0,
                    _m2**2 * (other**2 - ww) >= 0,
                    _m1 * _m2 * (big * other - vw) >= 0,
                ],
            )
        )


@theorem
def the_pull_of_the_tide_is_small():
    """G (M / (m1 + m2)) (m1 2 q1 / e^3 + m2 2 q2 / e^3) <= G M r / e^3, with e = R - r.

    The left side is G M (4 m1 m2 / (m1 + m2)^2) r / e^3, and 4 m1 m2 <= (m1 + m2)^2.
    """
    r, e = unknown("r", "m", above=0), unknown("R - r", "m", above=0)
    q1, q2 = _m2 * r / _pair, _m1 * r / _pair
    left = _strength * _all / _pair * (_m1 * 2 * q1 / e**3 + _m2 * 2 * q2 / e**3)
    right = _strength * _all * r / e**3
    same = show(left == 4 * _m1 * _m2 / _pair**2 * right)
    share = show(4 * _m1 * _m2 / _pair**2 <= 1, using=[(_m1 - _m2) ** 2 >= 0])
    return same and share and show(left <= right, using=[left == 4 * _m1 * _m2 / _pair**2 * right])


# --- The tide from the library's gravity, and the two identities. ---

_c, _d, _q = _arrow("c", "m"), _arrow("D", "m"), _arrow("q", "m")


def _three():
    share1, share2 = _m2 / _pair, _m1 / _pair
    places = [
        [c - share1 * x for c, x in zip(_c, _q, strict=True)],
        [c + share2 * x for c, x in zip(_c, _q, strict=True)],
        [c + x for c, x in zip(_c, _d, strict=True)],
    ]
    ways = [
        [x + share1 * y for x, y in zip(_d, _q, strict=True)],
        [x - share2 * y for x, y in zip(_d, _q, strict=True)],
    ]
    still = [quantity("0 m/s")] * 3
    bodies = [_raw.body(m, p, still) for m, p in zip((_m1, _m2, _m3), places, strict=True)]
    return bodies, ways, _between_the_pair(places)


def _between_the_pair(places):
    return sqrt(sum((b - a) ** 2 for a, b in zip(places[0], places[1], strict=True)))


def _pulled(bodies):
    pull = _raw.gravity(_strength)
    gains = []
    for one in bodies:
        forces = [pull(one, other) for other in bodies if other is not one]
        gains.append([sum(f) / one.mass for f in zip(*forces, strict=True)])
    return gains


@theorem
def the_third_from_the_centre_is_pulled_so():
    """D'' = -G M D / R^3 + T, T = -G (M / (m1 + m2)) (m1 (f(u1) - f(D)) + m2 (f(u2) - f(D))).

    D'' is the gain of the third less that of the centre of the pair, by the library's gravity. The
    pull within the pair drops out.
    """
    bodies, ways, apart = _three()
    sizes = [sqrt(_dot(way, way)) for way in ways]
    far = sqrt(_dot(_d, _d))
    with given(far > 0, apart > 0, *(size > 0 for size in sizes)):
        gains = _pulled(bodies)
        claims = True
        for k in range(3):
            middle = (_m1 * gains[0][k] + _m2 * gains[1][k]) / _pair
            off = sum(
                mass * (way[k] / size**3 - _d[k] / far**3)
                for mass, way, size in zip((_m1, _m2), ways, sizes, strict=True)
            )
            tide = -_strength * _all / _pair * off
            claims = claims and show(
                gains[2][k] - middle == -_strength * _all * _d[k] / far**3 + tide
            )
        return claims


@theorem
def the_second_rate_of_the_distance():
    """R'' = h^2 / R^3 + D.D'' / R, with h^2 = R^2 |D'|^2 - (D.D')^2, which is |D x D'|^2."""
    d, v, w = _arrow("D"), _arrow("V"), _arrow("W")
    far = sqrt(_dot(d, d))
    with given(far > 0):
        rates = [*zip(d, v, strict=True), *zip(v, w, strict=True)]
        turned = _cross(d, v)
        spin = _dot(d, d) * _dot(v, v) - _dot(d, v) ** 2
        return show(_dot(turned, turned) == spin) and show(
            change(change(far, rates), rates) == spin / far**3 + _dot(d, w) / far
        )


@theorem
def the_spin_square_changes_by_the_tide_only():
    """With D'' = -k D + T: (|D x D'|^2)' = 2 (D x D').(D x T)."""
    d, v, t = _arrow("D"), _arrow("V"), _arrow("T")
    k = unknown("k")
    gain = [-k * x + y for x, y in zip(d, t, strict=True)]
    rates = [*zip(d, v, strict=True), *zip(v, gain, strict=True)]
    spin = _cross(d, v)
    return show(change(_dot(spin, spin), rates) == 2 * _dot(spin, _cross(d, t)))


@theorem
def a_cross_is_at_most_the_sizes():
    """|D x T|^2 = |D|^2 |T|^2 - (D.T)^2 <= R^2 B^2 if |T| <= B."""
    d, t = _arrow("D"), _arrow("T")
    turned = _cross(d, t)
    return show(_dot(turned, turned) == _dot(d, d) * _dot(t, t) - _dot(d, t) ** 2)


@theorem
def the_spin_rises_at_most_at_R_T():
    """h h' = (D x D').(D x T), |D x D'| = h, |D x T| <= R B: h' <= R B, if h > 0."""
    h, rate, both = unknown("h", above=0), unknown("h'"), unknown("CC")
    far, most = unknown("R", above=0), unknown("B", above=0)
    turned = unknown("DT2")
    with given(h * rate == both, both**2 <= h**2 * turned, turned <= far**2 * most**2, turned >= 0):
        top = h * far * most
        square = show(both**2 <= top**2, using=[h**2 * (far**2 * most**2 - turned) >= 0])
        less = show(both <= top, using=[top > 0, both**2 <= top**2])
        return square and less and show(rate <= far * most, using=[h * rate <= h * (far * most)])


@theorem
def the_two_sides_of_the_second_rate():
    """With D.D'' = -G M / R + D.T and |D.T| <= R B: R'' is within B of h^2 / R^3 - G M / R^2."""
    far, gm, most = unknown("R", above=0), unknown("GM", above=0), unknown("B", above=0)
    h2, dt, gain = unknown("h2"), unknown("DT"), unknown("R''")
    with given(gain == h2 / far**3 + (-gm / far + dt) / far, dt <= far * most, dt >= -far * most):
        up = show(gain + gm / far**2 <= h2 / far**3 + most, using=[dt / far**1 <= most])
        return up and show(gain + gm / far**2 >= h2 / far**3 - most, using=[dt / far**1 >= -most])


@theorem
def the_tide_is_small():
    """All of the pieces above, for any masses and places with 0 < r < R."""
    return (
        two_pulls_differ_by_this()
        and the_two_pulls_are_close()
        and an_arm_is_this_long()
        and a_dot_is_at_most_the_sizes()
        and two_bounded_arrows_add_to_a_bounded_one()
        and the_pull_of_the_tide_is_small()
        and the_third_from_the_centre_is_pulled_so()
        and the_second_rate_of_the_distance()
        and the_spin_square_changes_by_the_tide_only()
        and a_cross_is_at_most_the_sizes()
        and the_spin_rises_at_most_at_R_T()
        and the_two_sides_of_the_second_rate()
    )


# --- The spin, from the total spin and the energy. ---


def _moving():
    """Three bodies, the pair's centre at c, moving: the places and velocities."""
    cv, dv, qv = _arrow("c'", "m/s"), _arrow("D'", "m/s"), _arrow("q'", "m/s")
    share1, share2 = _m2 / _pair, _m1 / _pair
    places = [
        [c - share1 * x for c, x in zip(_c, _q, strict=True)],
        [c + share2 * x for c, x in zip(_c, _q, strict=True)],
        [c + x for c, x in zip(_c, _d, strict=True)],
    ]
    speeds = [
        [c - share1 * x for c, x in zip(cv, qv, strict=True)],
        [c + share2 * x for c, x in zip(cv, qv, strict=True)],
        [c + x for c, x in zip(cv, dv, strict=True)],
    ]
    return places, speeds, cv, dv, qv


@theorem
def the_total_spin_is_kept():
    """The sum of m x x x v does not change, by the library's gravity."""
    places = [_arrow(f"x{i}", "m") for i in (1, 2, 3)]
    speeds = [_arrow(f"v{i}", "m/s") for i in (1, 2, 3)]
    masses = (_m1, _m2, _m3)
    bodies = [_raw.body(m, x, v) for m, x, v in zip(masses, places, speeds, strict=True)]
    apart = [
        sqrt(sum((b - a) ** 2 for a, b in zip(places[i], places[j], strict=True)))
        for i, j in ((0, 1), (0, 2), (1, 2))
    ]
    with given(*(d > 0 for d in apart)):
        rates = []
        for place, speed, gain in zip(places, speeds, _pulled(bodies), strict=True):
            rates += [*zip(place, speed, strict=True), *zip(speed, gain, strict=True)]
        claims = True
        for k in range(3):
            total = sum(m * _cross(x, v)[k] for m, x, v in zip(masses, places, speeds, strict=True))
            claims = claims and show(change(total, rates) == 0 * total / quantity("1 s"))
        return claims


@theorem
def the_total_spin_is_the_two_spins():
    """About a centre of mass that stands at 0: sum m x x x v = n D x D' + mu q x q'.

    The centre of mass is c + (m3 / M) D, so c = -m3 D / M and c' = -m3 D' / M.
    """
    places, speeds, cv, dv, qv = _moving()
    n, mu = _m3 * _pair / _all, _m1 * _m2 / _pair
    with given(
        *(c == -_m3 * d / _all for c, d in zip(_c, _d, strict=True)),
        *(c == -_m3 * d / _all for c, d in zip(cv, dv, strict=True)),
    ):
        claims = True
        for k in range(3):
            total = sum(
                m * _cross(x, v)[k] for m, x, v in zip((_m1, _m2, _m3), places, speeds, strict=True)
            )
            claims = claims and show(total == n * _cross(_d, dv)[k] + mu * _cross(_q, qv)[k])
        return claims


@theorem
def the_energy_is_that_of_the_two_motions():
    """E = n |D'|^2 / 2 + mu |q'|^2 / 2 - G m1 m2 / r - G m1 m3 / |u1| - G m2 m3 / |u2|."""
    places, speeds, _, dv, qv = _moving()
    bodies = [_raw.body(m, x, v) for m, x, v in zip((_m1, _m2, _m3), places, speeds, strict=True)]
    ways = _three()[1]
    sizes = [sqrt(_dot(way, way)) for way in ways]
    apart = _between_the_pair(places)
    with given(apart > 0, *(size > 0 for size in sizes)):
        total = _fates.energy(bodies, _strength)
        n, mu = _m3 * _pair / _all, _m1 * _m2 / _pair
        pulls = _strength * (_m1 * _m2 / apart + _m1 * _m3 / sizes[0] + _m2 * _m3 / sizes[1])
        return show(total == n * _dot(dv, dv) / 2 + mu * _dot(qv, qv) / 2 - pulls)


@theorem
def the_pair_cannot_move_too_fast():
    """K <= X + P / r, if X >= E + Q / e0 and both arms are at least e0.

    E = N + K - (P / r + P13 / d1 + P23 / d2), with N = n |D'|^2 / 2 not below 0, K = mu |q'|^2 / 2,
    P = G m1 m2, P13 = G m1 m3, P23 = G m2 m3, and Q = P13 + P23 = G m3 (m1 + m2).
    """
    near, one, two = (unknown(n, above=0) for n in ("P", "P13", "P23"))
    r, d1, d2, e0 = (unknown(n, above=0) for n in ("r", "d1", "d2", "e0"))
    kin, third, energy, extra = (unknown(n) for n in ("K", "N", "E", "X"))
    with given(
        third >= 0,
        d1 >= e0,
        d2 >= e0,
        energy == third + kin - (near / r + one / d1 + two / d2),
        extra >= energy + (one + two) / e0,
    ):
        first = show(one / d1 <= one / e0)
        second = show(two / d2 <= two / e0)
        return (
            first
            and second
            and show(kin <= extra + near / r, using=[one / d1 <= one / e0, two / d2 <= two / e0])
        )


@theorem
def a_slow_pair_has_little_spin():
    """S <= P A + A^2 X, if S <= r^2 K, K <= X + P / r, r <= A, and X >= 0.

    S = mu l^2 / 2, with l = |q x q'| <= r |q'|, so that S <= r^2 K.
    """
    near, r, reach = (unknown(n, above=0) for n in ("P", "r", "A"))
    kin, extra, spin = (unknown(n) for n in ("K", "X", "S"))
    with given(r <= reach, extra >= 0, spin <= r**2 * kin, kin <= extra + near / r):
        times = show(
            r**2 * kin <= r**2 * extra + near * r, using=[r**2 * (extra + near / r - kin) >= 0]
        )
        within = show(
            r**2 * extra <= reach**2 * extra, using=[extra * (reach - r) * (reach + r) >= 0]
        )
        return (
            times
            and within
            and show(
                spin <= near * reach + reach**2 * extra,
                using=[
                    r**2 * kin <= r**2 * extra + near * r,
                    r**2 * extra <= reach**2 * extra,
                    near * (reach - r) >= 0,
                ],
            )
        )


@theorem
def the_spin_of_the_leaver_is_at_most_this():
    """n D x D' = L - mu q x q', so n h <= |L| + mu l <= S + mu P, if |L| <= S and l <= P.

    `v` is L, `w` is mu q x q', and `LL`, `ww`, `vw` their dots.
    """
    n, h = unknown("n", above=0), unknown("h")
    big, pair = unknown("S"), unknown("P")
    vv, ww, vw = unknown("vv"), unknown("ww"), unknown("vw")
    with given(
        h >= 0,
        big >= 0,
        pair >= 0,
        vv >= 0,
        ww >= 0,
        vv <= big**2,
        ww <= pair**2,
        vw**2 <= vv * ww,
        (n * h) ** 2 == vv - 2 * vw + ww,
    ):
        cross = show(
            vw**2 <= (big * pair) ** 2,
            using=[(big**2 - vv) * ww >= 0, big**2 * (pair**2 - ww) >= 0],
        )
        less = show(-vw <= big * pair, using=[big * pair >= 0, vw**2 <= (big * pair) ** 2])
        square = show(
            (n * h) ** 2 <= (big + pair) ** 2,
            using=[big**2 - vv >= 0, pair**2 - ww >= 0, big * pair + vw >= 0],
        )
        return (
            cross
            and less
            and square
            and show(
                n * h <= big + pair,
                using=[
                    big**2 - vv >= 0,
                    pair**2 - ww >= 0,
                    big * pair + vw >= 0,
                    (n * h) ** 2 <= (big + pair) ** 2,
                    n * h >= 0,
                ],
            )
        )


@theorem
def the_spin_of_the_leaver_is_bounded():
    """h <= (S + mu P) / n for as long as r < A < R0 <= R: S = |L|, mu P^2 = 2 (G m1 m2 A + A^2 X),
    and X is the larger of 0 and E + G m3 (m1 + m2) / (R0 - A). All are numbers of the start.
    """
    return (
        the_total_spin_is_kept()
        and the_total_spin_is_the_two_spins()
        and the_energy_is_that_of_the_two_motions()
        and a_cross_is_at_most_the_sizes()
        and a_dot_is_at_most_the_sizes()
        and the_pair_cannot_move_too_fast()
        and a_slow_pair_has_little_spin()
        and the_spin_of_the_leaver_is_at_most_this()
    )
