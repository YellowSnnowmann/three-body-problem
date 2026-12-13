"""Leaf r2-g7-f3-gate-holds-at-E0-escape: at E = 0 a bound pair with a leaver of speed to spare has q < 0.

See r2-g7-f3-gate-holds-at-E0-escape.md. G = 1, so a mass stands for G times it (unit m^3 s^-2).
Names: mu = m1 m2 / M (reduced mass of the pair), mu3 = m3 M / (M + m3) (reduced mass of the leaver),
g = M = m1 + m2, h = pair energy per reduced mass, V = speed of the leaver about the pair's centre,
U = interaction energy of the leaver with the pair, L = R - r, Lam = a lower bound for L.

Joins by reading, checked by no program here (all in the .md):
 J1. The energy split E = mu h + mu3 V^2 / 2 + U (Jacobi coordinates, centre of mass at rest).
 J2. U >= - m3 M / L, from e_i >= R - r = L.
 J3. V >= R', since R' = X . X' / R.
 J4. |x'|^2 = r'^2 + c^2 / r^2 (polar split), so 2 h r^2 = r^2 r'^2 + c^2 - 2 g r.
 J5. The tidal bound |f| <= 2 m3 r / L^3, h' = x' . f, |spin|' <= r |f|, |X''| <= (M + m3) / L^2.
 J6. The calculus: bootstrap by continuity, and the integrals of the primitives below.
Sources: for_ever_parting.chem.py (top docstring and never_this_near, read), f3-pair-tail-integrals.md (read).
fact_what_is_left.chem.py: not read. Nothing here rests on an unread source.
"""

from chemlean import *

_mu = unknown("mu", "m^3 s^-2", above=0)
_mu3 = unknown("mu3", "m^3 s^-2", above=0)
_m3 = unknown("m3", "m^3 s^-2", above=0)
_g = unknown("g", "m^3 s^-2", above=0)
_h = unknown("h", "m^2 s^-2")
_V2 = unknown("V2", "m^2 s^-2", above=0)
_U = unknown("U", "m^5 s^-4")
_w = unknown("w", "m/s", above=0)
_L = unknown("L", "m", above=0)
_Lam = unknown("Lam", "m", above=0)


@theorem
def the_pair_energy_is_below_minus_the_leaver_energy():
    """From E = 0: mu h = -mu3 V^2 / 2 - U. With V^2 >= w^2 and U >= -m3 g / L, L >= Lam:
    mu h <= -mu3 w^2 / 2 + m3 g / Lam. No collision-free time-integral is used."""
    with given(
        _mu * _h + _mu3 * _V2 / 2 + _U == 0,
        _V2 >= _w**2,
        _U + _m3 * _g / _L >= 0,
        _L >= _Lam,
    ):
        a = _mu3 * (_V2 - _w**2) >= 0
        b = _m3 * _g * (1 / _Lam - 1 / _L) >= 0
        return show(_mu * _h <= -_mu3 * _w**2 / 2 + _m3 * _g / _Lam, using=[a, b])


@theorem
def the_pair_energy_has_an_explicit_negative_ceiling():
    """q = (-mu3 w^2 / 2 + m3 g / Lam) / mu is negative once Lam > 2 m3 g / (mu3 w^2), and h <= q."""
    with given(_mu * _h <= -_mu3 * _w**2 / 2 + _m3 * _g / _Lam, _Lam * _mu3 * _w**2 > 2 * _m3 * _g):
        q = (-_mu3 * _w**2 / 2 + _m3 * _g / _Lam) / _mu
        return show(_h <= q) and show(q < 0)


_r = unknown("r", "m", above=0)
_rp2 = unknown("rp2", "m^2 s^-2", above=0)
_c = unknown("c", "m^2 s^-1", above=0)
_q = unknown("q", "m^2 s^-2")


@theorem
def a_negative_ceiling_bounds_the_pair_separation():
    """J4 and h <= q < 0 give r <= g / (-q): the pair cannot be farther apart, for any u."""
    with given(
        2 * _h * _r**2 == _r**2 * _rp2 + _c**2 - 2 * _g * _r,
        _h <= _q,
        _q < 0,
    ):
        a = _r**2 * _rp2 >= 0
        b = _c**2 >= 0
        # 2 h r^2 >= -2 g r, so h r >= -g, so q r >= -g.
        return show(-_q * _r <= _g, using=[a, b])


_s = unknown("s", "m", above=0)
_tau = unknown("tau", "s", above=0)


@theorem
def the_tail_primitives_differentiate_to_the_integrands():
    """With s = Lam + w tau and s' = w: d/dtau (-1/(w s)) = 1/s^2 and d/dtau (-1/(w s^2)) = 2/s^3.
    Both are identities of fractions here. That they are derivatives is a hand join (calculus)."""
    s = _Lam + _w * _tau
    return show(_w / (_w * s**2) == 1 / s**2) and show(2 * _w / (_w * s**3) == 2 / s**3)


_K = unknown("K", "m^3 s^-2", above=0)
_Rp0 = unknown("Rp0", "m/s", above=0)


@theorem
def the_leaver_keeps_its_speed():
    """R'(t0) > w + K / (w Lam) gives R'(t0) - K / (w Lam) > w, the strict step of the bootstrap,
    where K / (w Lam) bounds the integral of K / (Lam + w tau)^2 (K = M + m3)."""
    with given(_Rp0 > _w + _K / (_w * _Lam)):
        return show(_Rp0 - _K / (_w * _Lam) > _w)


_d = unknown("d", "m", above=0)
_p = unknown("p", "m^2 s^-1", above=0)


@theorem
def a_negative_ceiling_makes_the_distance_test_cheap():
    """For q < 0: 2 q d^2 + 2 g d <= g^2 / (-2 q) for every d. So p^2 > g^2 / (-2 q) passes the test
    of never_this_near for every d; and for d >= g / (-q) any p > 0 does. (g + 2 q d)^2 >= 0."""
    with given(_q < 0):
        sq = (_g + 2 * _q * _d) ** 2 >= 0
        gap = _g**2 / (-2 * _q) - (2 * _q * _d**2 + 2 * _g * _d)
        ident = show((-2 * _q) * gap == (_g + 2 * _q * _d) ** 2)
        return show(2 * _q * _d**2 + 2 * _g * _d <= _g**2 / (-2 * _q), using=[sq, ident])


@theorem
def exact_example_of_the_constants():
    """m1 = m2 = 1/2, so g = M = 1 and mu = 1/4; m3 = 1, mu3 = 1/2, w = 1, Lam = 8.
    Lam > 2 m3 g / (mu3 w^2) = 4. q = (-1/4 + 1/8) / (1/4) = -1/2. r <= g / (-q) = 2."""
    m3, g, mu, mu3, w, Lam = (exact("1"), exact("1"), exact("1/4"), exact("1/2"), exact("1"), exact("8"))
    q = (-mu3 * w**2 / 2 + m3 * g / Lam) / mu
    return q == exact("-1/2") and g / (-q) == exact("2") and Lam > 2 * m3 * g / (mu3 * w**2)


@theorem
def the_spin_floor_at_positive_pair_separation_is_not_derived():
    """OPEN, named. E = 0, h <= q < 0 and r <= g / (-q) do not bound the pair's spin from below.
    c(t) -> c_inf exists (J5, integrable torque), and never_this_near passes for a late t0 if
    c_inf^2 > 2 g d + 2 h_inf d^2. That c_inf is that large is not shown, and c_inf = 0 is not excluded."""
    return sorry("c_inf^2 > 2 g d + 2 h_inf d^2 for the orbit at hand: a fact about its spin, not about its energy")


@theorem
def the_energy_split_and_the_rates_are_joined_by_reading():
    """J1, J2, J3, J5, J6 of the header, as named hand joins."""
    return sorry("Jacobi energy split, e_i >= R - r, V >= R', tidal bound and the three rates, bootstrap by continuity")


@main
def show_it():
    print("gate at E = 0: h <= q < 0, r <= g / (-q); the spin floor is not implied")
