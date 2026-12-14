"""A bound pair far from the third: a window that the start gives, for the pair's spin.

A part of `tree_collisions.chem.py`, question 5.4. q is the arrow from body 1 to body 2, r = |q|,
s = |q'|, l = |q x q'|, k = G (m1 + m2), E = s^2 / 2 - k / r, and f is the pull of the third on body
2 less that on body 1, with Q = G m3. d1 and d2 are the distances of the third from the two, p is
its distance from the pair's centre, and P = G M, with M the mass of all three.

**The test.** With l0 > 0 and E0 < 0 at the start, take R and V with

    V l0 >= 4 k,   R (-E0) > k + V l0 / 2,

such as R = 4 k / (-E0) and V = 4 k / l0. Take D > 0 and T = l0 D^3 / (4 Q R^2), which is
l0 / (2 kappa) for kappa = 2 Q R^2 / D^3, or any shorter time. u is at least the speed at which the
third comes nearer to the centre at the start, and p0 = p at the start. The third has to pass

    p0 - u T - P T^2 / (2 D^2) > D + R.

**Then, up to T:** r < R, s < V, both d1 and d2 above D, l >= l0 / 2, and so the two never meet.

**What it does not cover.** A pair with E0 >= 0, or R and V that fail the test, or a third that is
too near or too fast for D. It is not true for every D, R, V that the start fits: with a pair that
is moving apart, take R = r0 + e, and r passes it at once, long before l0 / (2 kappa).

**Joined by hand** (read, not checked):

- The names of each theorem are those of the next. h1 = 1 / d1, h2 = 1 / d2, and H = 1 / D.
- |f| <= Q r (d1 + d2) / (d1^2 d2^2) is `tree_two_pulls.the_two_pulls_are_close` for the arrows u1
  and u2 from the two to the third, with u1 - u2 = q, and f = Q (u2 / d2^3 - u1 / d1^3)
  (`tree_pair_alone.the_pulls_of_the_third_and_on_it_are_these`).
- E' = q'.f <= s |f| (`the_pair_energy_moves_by_the_third`), and l' >= -r |f|
  (`tree_pair_alone.a_spin_falls_at_most_at_r_F`).
- d_i >= p - r, so h_i (p - r) <= 1 (`tree_two_pulls.an_arm_is_this_long`), and l <= r s (Cauchy
  and Schwarz).
- p'' >= -(P1 / d1^2 + P2 / d2^2) with P1 + P2 = P
  (`tree_pair_alone.the_third_is_slowed_at_most_this_much`).
"""

from chemlean import *


def _arrow(name):
    return [unknown(name + way) for way in "xyz"]


def _dot(one, other):
    return sum(a * b for a, b in zip(one, other, strict=True))


@theorem
def the_pair_energy_moves_by_the_third():
    """With q'' = -k q / r^3 + f: (|q'|^2 / 2 - k / r)' = q'.f."""
    q, v, f = _arrow("q"), _arrow("v"), _arrow("f")
    k = unknown("k", above=0)
    r = sqrt(_dot(q, q))
    with given(r > 0):
        gain = [-k * x / r**3 + y for x, y in zip(q, f, strict=True)]
        rates = [*zip(q, v, strict=True), *zip(v, gain, strict=True)]
        return show(change(_dot(v, v) / 2 - k / r, rates) == _dot(v, f))


_k, _q = unknown("k", above=0), unknown("Q", above=0)
_dd, _big_r, _top = unknown("D", above=0), unknown("R", above=0), unknown("V", above=0)
_end = unknown("T", above=0)
_l0, _e0 = unknown("l0", above=0), unknown("E0")
_p0, _u = unknown("p0"), unknown("u")
_one, _two = unknown("P1", above=0), unknown("P2", above=0)

_clock = unknown("t")
_energy, _energy_rate = unknown("E"), unknown("E'")
_spin, _spin_rate = unknown("l"), unknown("l'")
_r, _r_rate = unknown("r"), unknown("r'")
_s, _s_rate = unknown("s"), unknown("s'")
_f, _f_rate = unknown("f"), unknown("f'")
_p, _p_rate = unknown("p"), unknown("p'")
_p_bend, _p_third = unknown("p''"), unknown("p'''")
# h1 = 1 / d1 and h2 = 1 / d2, and H = 1 / D.
_h1, _h1_rate = unknown("h1"), unknown("h1'")
_h2, _h2_rate = unknown("h2"), unknown("h2'")
_hh = unknown("H", above=0)


@theorem
def the_window_lasts():
    """Up to T: r < R, s < V, and p > D + R. The rest is in the docstring at the top."""
    tau = 2 * _q * _hh**3
    slow = (_one + _two) * _hh**2
    # A circle of radius 1 with k = 1, the third at rest at 20.
    case = [
        *[_k == 1, _q == 1, _dd == 1, _hh == 1, _big_r == 8, _top == 4, _end == exact("1/256")],
        *[_l0 == 1, _e0 == exact("-1/2"), _p0 == 20, _u == 0],
        *[_one == exact("3/2"), _two == exact("3/2")],
        *[_clock == 0, _energy == exact("-1/2"), _energy_rate == 0, _spin == 1, _spin_rate == 0],
        *[_r == 1, _r_rate == 0, _s == 1, _s_rate == 0, _f == 0, _f_rate == 0],
        *[_p == 20, _p_rate == 0, _p_bend == 0, _p_third == 0],
        *[_h1 == exact("1/20"), _h1_rate == 0, _h2 == exact("1/20"), _h2_rate == 0],
    ]
    with given(
        _dd * _hh == 1,
        _top * _l0 >= 4 * _k,
        _big_r * (-_e0) > _k + _top * _l0 / 2,
        4 * _q * _big_r**2 * _end * _hh**3 <= _l0,
        _u >= 0,
        _p0 - _u * _end - slow * _end**2 / 2 > _dd + _big_r,
        example=case,
    ):
        return lasts(
            [
                *[(_clock, 1), (_energy, _energy_rate), (_spin, _spin_rate)],
                *[(_r, _r_rate), (_s, _s_rate), (_f, _f_rate)],
                *[(_p, _p_rate), (_p_rate, _p_bend), (_p_bend, _p_third)],
                *[(_h1, _h1_rate), (_h2, _h2_rate)],
            ],
            always=[_r < _big_r, _s < _top, _p > _dd + _big_r],
            never_falls=[
                _clock >= 0,
                _e0 + tau * _big_r * _top * _clock - _energy >= 0,
                _spin - _l0 + tau * _big_r**2 * _clock >= 0,
                _p_rate + _u + slow * _clock >= 0,
                _p - _p0 + _u * _clock + slow * _clock**2 / 2 >= 0,
            ],
            throughout=[
                _end - _clock >= 0,
                _r > 0,
                _s >= 0,
                _f >= 0,
                _h1 >= 0,
                _h2 >= 0,
                _h1 * (_p - _r) <= 1,
                _h2 * (_p - _r) <= 1,
                2 * _energy * _r == _s**2 * _r - 2 * _k,
                _spin <= _r * _s,
                _f <= _q * _r * (_h1**2 * _h2 + _h1 * _h2**2),
                _energy_rate <= _s * _f,
                _spin_rate >= -_r * _f,
                _p_bend + _one * _h1**2 + _two * _h2**2 >= 0,
            ],
            using=[
                _h1 <= _hh,
                _h2 <= _hh,
                _h1**2 <= _hh**2,
                _h2**2 <= _hh**2,
                _h1**2 * _h2 <= _hh**3,
                _h1 * _h2**2 <= _hh**3,
                _f <= 2 * _q * _r * _hh**3,
                _p_bend + slow >= 0,
                _f <= tau * _big_r,
                _s * _f <= _top * tau * _big_r,
                _r * _f <= tau * _big_r**2,
                _p_bend + slow >= 0,
                tau * _big_r**2 * _clock <= _l0 / 2,
                _spin >= _l0 / 2,
                tau * _big_r * _top * _clock <= _top * _l0 / (2 * _big_r),
                _energy < -_k / _big_r,
                _k > _k * _r / _big_r,
                _s > 0,
                _r * _s >= _l0 / 2,
                _s**2 < 4 * _k * _s / _l0,
                _s < 4 * _k / _l0,
                slow * _clock**2 <= slow * _end**2,
            ],
            example=case,
        )


@theorem
def this_choice_always_passes():
    """R = 4 k / (-E0) and V = 4 k / l0 pass the two tests of the pair, for every E0 < 0, l0 > 0."""
    k, l0, loss = unknown("k", above=0), unknown("l0", above=0), unknown("minus E0", above=0)
    big_r, top = 4 * k / loss, 4 * k / l0
    return show(top * l0 >= 4 * k) and show(big_r * loss > k + top * l0 / 2)


@theorem
def the_window_of_a_bound_pair():
    """All of the pieces."""
    return (
        the_pair_energy_moves_by_the_third() and the_window_lasts() and this_choice_always_passes()
    )
