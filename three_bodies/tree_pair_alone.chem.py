"""The pull of each of the pair on its own, and the spin of the pair.

A part of `tree_escapes_sooner.chem.py`. D is the arrow from the centre of the pair to the third
body, q that from body 1 to body 2, r = |q|, R = |D|, and c1 = m2 / (m1 + m2), c2 = 1 - c1. The
arrows from bodies 1 and 2 to the third are u1 = D + c1 q and u2 = D - c2 q, with d_i = |u_i|. M is
the mass of all, n = m3 (m1 + m2) / M, mu = m1 m2 / (m1 + m2), l = |q x q'|.

**Each on its own.** d_i >= R - c_i r, and R'' >= -G (M / (m1 + m2)) (m1 / d1^2 + m2 / d2^2). So
w^2 = R'^2 - 2 G (M / (m1 + m2)) (m1 / R1 + m2 / R2), with R_i = R - c_i A, never falls, and if
n w^2 / 2 - E > G m1 m2 / A then r < A lasts. For equal masses R_i = R - A / 2.

**The spin.** The third turns the spin of the pair by at most r |f|, with
|f| <= 2 G m3 r / (R - A)^3. So l >= L = l0 - G m3 A^2 / (w (R0 - A)^2) for ever. With
K = n w^2 / 2 - E and s = mu max(L, 0)^2 / 2, the energy gives K r^2 - G m1 m2 r + s <= 0,
so r is at most the larger root.

**Joined by hand** (read, not checked):

- The names of each theorem are those of the next. `x` is R - A, `v` is R', `a` is R''.
- R c_i r <= R |offset|, so D.u_i <= R d_i, and |u_i|^2 = R^2 +- 2 D.(c_i q) + c_i^2 r^2
  (`tree_two_pulls.an_arm_is_this_long`, with o = c_i r < R).
- The energy E is n |D'|^2 / 2 + mu |q'|^2 / 2 less the three pulls
  (`tree_tide.the_energy_is_that_of_the_two_motions`), with |D'| >= |R'| and |q'| r >= l. E does not
  change (`for_ever_after.the_energy_stays_the_same`).
- In `the_spin_of_the_pair_lasts`, v >= w is what the test that was passed keeps: the new one here,
  or `the_sooner_tests_last`. l' >= -2 G m3 r^2 / (R - A)^3 >= -2 G m3 A^2 / (R - A)^3 is from
  `the_third_turns_the_pair_by_this` with `the_two_pulls_are_close` and r < A. Where l = 0, l is not
  smooth; then L <= 0, and nothing is claimed of l.
- That K is above G m1 m2 / A, so that the larger root is below A, is the test itself.
"""

from chemlean import *

_pulls = use("tree_two_pulls")
_raw = use("interacting_bodies")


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


@theorem
def the_pulls_of_the_third_and_on_it_are_these():
    """D'' = -G (M / (m1 + m2)) (m1 u1 / d1^3 + m2 u2 / d2^3), and q'' = -G (m1 + m2) q / r^3 + f,
    with f = G m3 (u2 / d2^3 - u1 / d1^3). By the library's gravity.
    """
    centre, far, q = _arrow("c", "m"), _arrow("D", "m"), _arrow("q", "m")
    share1, share2 = _m2 / _pair, _m1 / _pair
    places = [
        [c - share1 * x for c, x in zip(centre, q, strict=True)],
        [c + share2 * x for c, x in zip(centre, q, strict=True)],
        [c + x for c, x in zip(centre, far, strict=True)],
    ]
    ways = [
        [x + share1 * y for x, y in zip(far, q, strict=True)],
        [x - share2 * y for x, y in zip(far, q, strict=True)],
    ]
    still = [quantity("0 m/s")] * 3
    bodies = [_raw.body(m, p, still) for m, p in zip((_m1, _m2, _m3), places, strict=True)]
    d1, d2 = (sqrt(_dot(way, way)) for way in ways)
    apart = sqrt(sum((b - a) ** 2 for a, b in zip(places[0], places[1], strict=True)))
    with given(apart > 0, d1 > 0, d2 > 0):
        pull = _raw.gravity(_strength)
        gains = []
        for one in bodies:
            forces = [pull(one, other) for other in bodies if other is not one]
            gains.append([sum(f) / one.mass for f in zip(*forces, strict=True)])
        claims = True
        for k in range(3):
            middle = (_m1 * gains[0][k] + _m2 * gains[1][k]) / _pair
            on_third = (
                -_strength * _all / _pair * (_m1 * ways[0][k] / d1**3 + _m2 * ways[1][k] / d2**3)
            )
            claims = claims and show(gains[2][k] - middle == on_third)
            turning = _strength * _m3 * (ways[1][k] / d2**3 - ways[0][k] / d1**3)
            claims = claims and show(
                gains[1][k] - gains[0][k] == -_strength * _pair * q[k] / apart**3 + turning
            )
        return claims


# --- Each of the pair on its own. ---


@theorem
def the_second_rate_of_the_distance():
    """R'' = |D x D'|^2 / R^3 + D.D'' / R."""
    d, v, w = _arrow("D"), _arrow("V"), _arrow("W")
    far = sqrt(_dot(d, d))
    with given(far > 0):
        rates = [*zip(d, v, strict=True), *zip(v, w, strict=True)]
        turned = _cross(d, v)
        return show(
            change(change(far, rates), rates) == _dot(turned, turned) / far**3 + _dot(d, w) / far
        )


@theorem
def a_dot_is_at_most_the_sizes():
    """(v.w)^2 <= (v.v)(w.w), as the difference is |v x w|^2. So D.u <= R d."""
    v, w = _arrow("v"), _arrow("w")
    turned = _cross(v, w)
    both = _dot(v, v) * _dot(w, w)
    return show(both - _dot(v, w) ** 2 == _dot(turned, turned)) and show(
        _dot(v, w) ** 2 <= both, using=[c**2 >= 0 for c in turned]
    )


@theorem
def the_third_is_slowed_at_most_this_much():
    """R'' >= -G (M / (m1 + m2)) (m1 / d1^2 + m2 / d2^2).

    `P1` is G (M / (m1 + m2)) m1, `h2` is |D x D'|^2, and `x1` is D.u1, which is at most R d1.
    """
    one, two = unknown("P1", above=0), unknown("P2", above=0)
    far, d1, d2 = (unknown(n, above=0) for n in ("R", "d1", "d2"))
    x1, x2, h2, gain = unknown("x1"), unknown("x2"), unknown("h2"), unknown("a")
    with given(
        x1 <= far * d1,
        x2 <= far * d2,
        h2 >= 0,
        gain == h2 / far**3 + (-one * x1 / d1**3 - two * x2 / d2**3) / far,
    ):
        first = show(x1 / (far * d1**3) <= 1 / d1**2)
        second = show(x2 / (far * d2**3) <= 1 / d2**2)
        return (
            first
            and second
            and show(
                gain >= -one / d1**2 - two / d2**2,
                using=[
                    h2 / far**3 >= 0,
                    one * (1 / d1**2 - x1 / (far * d1**3)) >= 0,
                    two * (1 / d2**2 - x2 / (far * d2**3)) >= 0,
                ],
            )
        )


_c1, _c2 = unknown("c1", above=0), unknown("c2", above=0)
_least = unknown("w", "m/s", above=0)
_reach = unknown("A", "m", above=0)
# R - c1 A and R - c2 A, now and at the start. Each changes at R'.
_far1, _far2 = unknown("R minus c1 A", "m"), unknown("R minus c2 A", "m")
_first1 = unknown("R minus c1 A at the start", "m", above=0)
_first2 = unknown("R minus c2 A at the start", "m", above=0)
_speed, _gain = unknown("v", "m/s"), unknown("a", "m/s^2")
_gain_rate = unknown("a'", "m/s^3")
_within, _within_rate = unknown("r", "m"), unknown("r'", "m/s")
_d1, _d1_rate = unknown("d1", "m"), unknown("d1'", "m/s")
_d2, _d2_rate = unknown("d2", "m"), unknown("d2'", "m/s")
_one, _two = unknown("P1", "m^3 s^-2", above=0), unknown("P2", "m^3 s^-2", above=0)
_share = unknown("n", "kg", above=0)
_inner = unknown("G m1 m2", "kg m^3 s^-2", above=0)
_energy = unknown("E", "kg m^2 s^-2")


def _kept():
    return _speed**2 - 2 * _one / _far1 - 2 * _two / _far2


@theorem
def the_test_of_each_on_its_own_lasts():
    """With w^2 = R'^2 - 2 P1 / R1 - 2 P2 / R2 and n w^2 / 2 - E > G m1 m2 / A: R' > 0 and r < A.

    R_i = R - c_i A, P_i = G (M / (m1 + m2)) m_i, and n P_i = G m3 m_i. The facts that hold at every
    moment: R_i > 0; the arms d_i are at least R - c_i r = R_i + c_i (A - r); R'' is at least what
    the last theorem says; and the energy, G m1 m2 / r >= n R'^2 / 2 - n P1 / d1 - n P2 / d2 - E.
    """
    case = [
        _c1 == exact("1/2"),
        _c2 == exact("1/2"),
        _one == quantity("1 m^3 s^-2"),
        _two == quantity("1 m^3 s^-2"),
        _share == quantity("1 kg"),
        _inner == quantity("20 kg m^3 s^-2"),
        _energy == quantity("-15 kg m^2 s^-2"),
        _far1 == quantity("19 m"),
        _far2 == quantity("19 m"),
        _first1 == quantity("19 m"),
        _first2 == quantity("19 m"),
        _speed == quantity("3 m/s"),
        _gain == quantity("0 m/s^2"),
        _gain_rate == quantity("0 m/s^3"),
        _within == quantity("1 m"),
        _within_rate == quantity("0 m/s"),
        _d1 == quantity("20 m"),
        _d1_rate == quantity("0 m/s"),
        _d2 == quantity("20 m"),
        _d2_rate == quantity("0 m/s"),
        _reach == quantity("2 m"),
        _least == quantity("1 m/s"),
    ]
    with given(_share * _least**2 / 2 - _energy > _inner / _reach, example=case):  # noqa: SIM117
        with given(_far1 > 0, _far2 > 0, _within > 0, _d1 > 0, _d2 > 0, example=case):
            return lasts(
                [
                    *[(_far1, _speed), (_far2, _speed), (_speed, _gain), (_gain, _gain_rate)],
                    *[(_within, _within_rate), (_d1, _d1_rate), (_d2, _d2_rate)],
                ],
                always=[_speed > 0, _within < _reach],
                never_falls=[_far1 >= _first1, _far2 >= _first2, _kept() >= _least**2],
                throughout=[
                    _far1 > 0,
                    _far2 > 0,
                    _within > 0,
                    _d1 > 0,
                    _d2 > 0,
                    _d1 >= _far1 + _c1 * (_reach - _within),
                    _d2 >= _far2 + _c2 * (_reach - _within),
                    _gain + _one / _d1**2 + _two / _d2**2 >= 0,
                    _inner / _within
                    + _share * (_one / _d1 + _two / _d2)
                    + _energy
                    - _share * _speed**2 / 2
                    >= 0,
                ],
                using=[
                    _d1 >= _far1,
                    _d2 >= _far2,
                    _one / _far1**2 >= _one / _d1**2,
                    _two / _far2**2 >= _two / _d2**2,
                    _gain + _one / _far1**2 + _two / _far2**2 >= 0,
                    _speed**2 >= _least**2,
                    _share * (_kept() - _least**2) >= 0,
                    _share * (_one / _far1 - _one / _d1) >= 0,
                    _share * (_two / _far2 - _two / _d2) >= 0,
                    _inner / _within > _inner / _reach,
                ],
                example=case,
            )


@theorem
def the_old_pull_is_no_smaller():
    """With r < A, each R - c_i A is at least R - A, and P1 + P2 = G M: the new w^2 is no less."""
    x, reach, c = unknown("x", above=0), unknown("A", above=0), unknown("c", above=0)
    one, two, v = unknown("P1", above=0), unknown("P2", above=0), unknown("v")
    with given(c < 1):
        return show(
            v**2 - 2 * one / (x + (1 - c) * reach) - 2 * two / (x + c * reach)
            >= v**2 - 2 * (one + two) / x,
            using=[one / x >= one / (x + (1 - c) * reach), two / x >= two / (x + c * reach)],
        )


@theorem
def the_pull_of_each_alone():
    """All of the pieces of this part."""
    return (
        _pulls.an_arm_is_this_long()
        and the_pulls_of_the_third_and_on_it_are_these()
        and the_second_rate_of_the_distance()
        and a_dot_is_at_most_the_sizes()
        and the_third_is_slowed_at_most_this_much()
        and the_test_of_each_on_its_own_lasts()
        and the_old_pull_is_no_smaller()
    )


# --- The spin of the pair. ---


@theorem
def the_third_turns_the_pair_by_this():
    """With q'' = -k q / r^3 + f: (|q x q'|^2)' = 2 (q x q').(q x f). Only the third turns it."""
    q, v, f = _arrow("q"), _arrow("v"), _arrow("f")
    k = unknown("k", above=0)
    r = sqrt(_dot(q, q))
    with given(r > 0):
        gain = [-k * x / r**3 + y for x, y in zip(q, f, strict=True)]
        rates = [*zip(q, v, strict=True), *zip(v, gain, strict=True)]
        spin = _cross(q, v)
        return show(change(_dot(spin, spin), rates) == 2 * _dot(spin, _cross(q, f)))


@theorem
def a_spin_falls_at_most_at_r_F():
    """l l' = C.T with |C| = l and |T| <= r F, where T = q x f: l' >= -r F, if l > 0."""
    spin, rate, both = unknown("l", above=0), unknown("l'"), unknown("CT")
    r, most = unknown("r", above=0), unknown("F", above=0)
    turned = unknown("T2")
    with given(
        spin * rate == both, both**2 <= spin**2 * turned, turned <= r**2 * most**2, turned >= 0
    ):
        top = spin * r * most
        square = show(both**2 <= top**2, using=[spin**2 * (r**2 * most**2 - turned) >= 0])
        less = show(-both <= top, using=[top > 0, both**2 <= top**2])
        return (
            square
            and less
            and show(rate >= -r * most, using=[spin * rate >= spin * (-r * most), -both <= top])
        )


_loose = unknown("G m3", "m^3 s^-2", above=0)
_room, _room_first = unknown("R minus A", "m"), unknown("R minus A at the start", "m", above=0)
_spin, _spin_rate = unknown("l", "m^2 s^-1"), unknown("l'", "m^2 s^-2")
_spin_first = unknown("l at the start", "m^2 s^-1")


@theorem
def the_spin_of_the_pair_lasts():
    """l - G m3 A^2 / (w (R - A)^2) never falls, if R' >= w and l' >= -2 G m3 A^2 / (R - A)^3.

    So l >= l0 - G m3 A^2 / (w (R0 - A)^2) for ever.
    """
    lost = _loose * _reach**2 / _least
    with given(_room > 0):
        return lasts(
            [(_room, _speed), (_spin, _spin_rate)],
            always=[_room > 0],
            never_falls=[
                _room >= _room_first,
                _spin - lost / _room**2 >= _spin_first - lost / _room_first**2,
            ],
            throughout=[
                _speed >= _least,
                _spin_rate + 2 * _loose * _reach**2 / _room**3 >= 0,
            ],
            using=[
                2 * _loose * _reach**2 / _room**3 * (_speed / _least - 1) >= 0,
                _speed >= _least,
            ],
        )


@theorem
def the_spin_keeps_the_pair_within_the_larger_root():
    """K r^2 - g r + s <= 0, K > 0, s >= 0: r <= (g + sqrt(g^2 - 4 K s)) / (2 K) <= g / K.

    g = G m1 m2, s = mu max(L, 0)^2 / 2, and the energy gives g / r - mu l^2 / (2 r^2) >= K.
    """
    big, g, r = unknown("K", above=0), unknown("g", above=0), unknown("r", above=0)
    s = unknown("s")
    with given(s >= 0, big * r**2 - g * r + s <= 0):
        inside = g**2 - 4 * big * s
        square = show(
            (2 * big * r - g) ** 2 <= inside, using=[-4 * big * (big * r**2 - g * r + s) >= 0]
        )
        nonneg = show(
            inside >= 0, using=[(2 * big * r - g) ** 2 >= 0, (2 * big * r - g) ** 2 <= inside]
        )
        root = sqrt(inside)
        larger = show(
            r <= (g + root) / (2 * big),
            using=[2 * big * r - g <= root, root >= 0, (2 * big * r - g) ** 2 <= root**2],
        )
        return (
            square
            and nonneg
            and larger
            and show(
                (g + root) / (2 * big) <= g / big, using=[root <= g, root**2 <= g**2, big * s >= 0]
            )
        )


@theorem
def the_energy_gives_that_quadratic():
    """From g / r - mu l^2 / (2 r^2) >= K and l >= L >= 0: K r^2 - g r + mu L^2 / 2 <= 0."""
    big, g, r = unknown("K", above=0), unknown("g", above=0), unknown("r", above=0)
    mu, spin, least = unknown("mu", above=0), unknown("l"), unknown("L")
    with given(least >= 0, spin >= least, g / r - mu * spin**2 / (2 * r**2) >= big):
        square = show(spin**2 >= least**2, using=[(spin - least) * (spin + least) >= 0])
        return square and show(
            big * r**2 - g * r + mu * least**2 / 2 <= 0,
            using=[
                r**2 * (g / r - mu * spin**2 / (2 * r**2) - big) >= 0,
                mu * (spin**2 - least**2) >= 0,
            ],
        )


@theorem
def the_spin_of_the_pair():
    """All of the pieces of this part."""
    return (
        _pulls.the_two_pulls_are_close()
        and the_pulls_of_the_third_and_on_it_are_these()
        and the_third_turns_the_pair_by_this()
        and a_spin_falls_at_most_at_r_F()
        and the_spin_of_the_pair_lasts()
        and the_energy_gives_that_quadratic()
        and the_spin_keeps_the_pair_within_the_larger_root()
    )
