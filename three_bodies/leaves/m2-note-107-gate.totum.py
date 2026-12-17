"""Note 107 sections 1 and 2, the handover gate, shown for every state of three bodies in space.

G = 1. Bodies i, j, k with masses mi, mj, mk > 0. The state is written in Jacobi arrows:
q = xk - xj, Y = xi - (mj xj + mk xk) / m, and their velocities q', Y', all in space. With

    m = mj + mk,  M = mi + m,  A = mj mk,  B = mi m,  n = A / m,  f = B / M,
    rij = |xi - xj| = |Y + (mk/m) q|,  rik = |xi - xk| = |Y - (mj/m) q|,  l = rjk = |q|,
    T1 = n |q'|^2 / 2,  T2 = f |Y'|^2 / 2,  T = T1 + T2,  L = n q x q' + f Y x Y',
    I = n |q|^2 + f |Y|^2,  U = mi mj / rij + mi mk / rik + A / l,  W = U - T,  K = 2 W M |L|^2,
    p = min(rij, rik),  y = l / p,  D = B h^2 + A t^2,  E_jk = T1 - A / l,
    z = min(t, M / (2 mi)),  C = B h^2 + n (M z - mi z^2),  eta = 1 - (A + B)^2 C / K,

the band is max(rij, rik) <= h p with h >= 1, and the test (1) of note 107 at s is
K > F(s) = (A/s + B)^2 (A s^2 + B h^2). Take 0 < t < 1 and W > 0, and (1) at s = t and s = 1 + h.
Then at every state in the band:

1. y < t (`the_gate_excludes_the_band`). Note 107 (1): y is not in [t, 1 + h].
2. K > B^2 D and l W (K - B^2 D) <= A K (`the_gap_is_at_most_G0`), which is
   l <= G0 = A / (W (1 - B^2 D / K)). Note 107 (2).
3. (1 - y) E_jk <= -eta W (`the_gate_binds_the_third_pair`), so E_jk <= -eta W / (1 - y). Note 107
   section 2. If also eta > 0, then E_jk < -eta W (`with_eta_above_zero_the_third_pair_is_bound`).

Joined by reading (no program checks these):
- J1. That the theorems of section D are about note 107's state: q, Y, q', Y' are the Jacobi arrows
  of the three bodies in the centre frame; T, L, I are its kinetic energy, angular momentum and
  moment of inertia about the centre; W is the magnitude of its energy; E_jk is the Kepler energy
  of the pair jk. Section E shows, for every state in the centre frame, that the arrows give these
  T, L, I and sides; using section D for them is putting values in for the unknowns.
- J2. The unknowns of sections B and D that are fixed by the state are named and given by an
  equation: rij, rik, l > 0 by m^2 rij^2 = |m Y + mk q|^2, m^2 rik^2 = |m Y - mj q|^2,
  l^2 = |q|^2; T1, T2, T, L2 = |L|^2, I, U, W and X = n l p + f |Y|^2 by theirs; p = min(rij, rik)
  by p <= rij, p <= rik and (rij - p)(rik - p) = 0; z = min(t, M / (2 mi)) by z <= t,
  2 mi z <= M and (t - z)(M - 2 mi z) = 0. Each has one value, so a claim for every such unknown
  is a claim for that value.
- J3. The claims for every state (the last four theorems of section D) are each a conjunction of
  checked theorems: a theorem of section B about numbers, the theorems of section D that show, for
  every state, those of its givens that are not hypotheses of note 107 (Sundman, M I = J,
  l <= (1 + h) p, T1, T2 >= 0, the weighted spin bound, M X = J + M n l (p - l)), and three small
  lemmas with unknowns of their own. That the section B theorem then holds for the values of the
  state is modus ponens, by reading; for the three lemmas it is putting values in first:
  `below_z_the_parabola_is_lower` with y = l / p, `the_binding_bound_is_minus_eta_W` with
  Q = (A + B)^2 C, and `a_bound_below_minus_eta_W_over_1_minus_y_is_below_minus_eta_W` with
  y = l / p, eta, E = T1 - A / l. Each docstring names the theorem behind each given. (A checked
  version of this step for y < t passed totum 0.6.0 but took about three minutes, so it is not
  kept.)
Each step that a theorem below takes from another inside a `show` is checked: a theorem used in
`using`, with formulas in for its unknowns by `where`, has each of its givens shown again there.

How it goes. Section A has small steps about numbers. Section B puts them together for the band, in
numbers: Sundman's inequality |L|^2 <= 2 T I with M I = J = mi mj rij^2 + mi mk rik^2 + A l^2, the
band bounds J <= B h^2 p^2 + A l^2 and U <= B / p + A / l, and 4 T W <= U^2, give K <= F(y);
F is convex, so F < K on [t, 1 + h], and y <= 1 + h. The gap bound and the binding bound follow
in numbers too. Section C has Cauchy's inequality for the two spins with a weight w, and the
triangle with named sizes. Section D shows, for every state in Jacobi arrows, the givens of section
B that are not hypotheses, and states the four claims. Section E ties the arrows to the bodies.

Sources: note 107 sections 1 and 2 (read in full). Round 2's scratch program for this gate (sections
A to C, read in full and reused). Nothing else is used.
"""

from fractions import Fraction

from totum import *

# -------------------------------------------------------------------------------------------------
# A. Small steps about numbers.
# -------------------------------------------------------------------------------------------------
_x1, _x2, _z1, _z2 = (unknown(name) for name in ("x1", "x2", "z1", "z2"))


@theorem
def a_product_of_two_smaller_is_smaller():
    """0 <= x1 <= x2 and 0 <= z1 <= z2 give x1 z1 <= x2 z2."""
    with given(_x1 >= 0, _x1 <= _x2, _z1 >= 0, _z1 <= _z2):
        return show(_x1 * _z1 <= _x2 * _z2)


_kk, _fy, _ft, _fu, _xx, _vv, _cc = (unknown(n) for n in ("K", "Fy", "Ft", "Fu", "X", "V", "c"))
_CHORD = [
    _fy >= _kk,
    _ft < _kk,
    _fu < _kk,
    _vv >= 0,
    _xx + _vv > 0,
    _cc >= 0,
    (_xx + _vv) * _fy == _vv * _ft + _xx * _fu - _cc * _xx * _vv,
]
_CHORD_CASE = [_kk == 1, _fy == 1, _ft == 0, _fu == 0, _xx == -1, _vv == 2, _cc == 1 / 2]


@theorem
def a_convex_test_excludes_the_whole_chord_by_cases():
    """The cases of the theorem below: X >= 0 cannot be."""
    with given(*_CHORD, example=_CHORD_CASE):
        above = (_xx + _vv) * (_fy - _kk) >= 0
        chord = _vv * (_kk - _ft) + _xx * (_kk - _fu) + _cc * _xx * _vv <= 0
        shown = show(above) and show(chord, using=[above])
        if _xx >= 0:
            left = _vv * (_kk - _ft) <= 0
            right = _xx * (_kk - _fu) <= 0
            shown = shown and show(left, using=[above, chord]) and show(right, using=[above, chord])
            flat = show(_vv <= 0, using=[left]) and show(_xx <= 0, using=[right])
            return shown and flat and show(_xx < 0, using=[_vv <= 0, _xx <= 0])
        return shown and show(_xx < 0)


@theorem
def a_convex_test_excludes_the_whole_chord():
    """X = y - t and V = u - y. If F(y) >= K > F(t), F(u), with u > t and y <= u, and the chord
    identity (u - t) F(y) = V F(t) + X F(u) - c X V holds with c >= 0, then X < 0: y < t."""
    with given(*_CHORD, example=_CHORD_CASE):
        return show(_xx < 0, using=[a_convex_test_excludes_the_whole_chord_by_cases])


_ww, _uu, _tt, _ll, _jj = (unknown(n) for n in ("W", "U", "T", "L2", "J"))
_mm = unknown("M", above=0)
_top, _most, _fofy = unknown("top"), unknown("most"), unknown("F of y")
_SPIN = [
    _ww == _uu - _tt,
    _mm * _ll <= 2 * _tt * _jj,
    _ww > 0,
    _jj >= 0,
    _jj <= _top,
    _uu >= 0,
    _uu <= _most,
    _top * _most**2 == _fofy,
]


@theorem
def the_spin_is_at_most_the_test():
    """2 W M L^2 <= F(y), from W = U - T, Sundman's M L^2 <= 2 T J, W > 0, 0 <= J <= top,
    0 <= U <= most and top most^2 = F(y). By 4 T W <= U^2, as (U - 2 T)^2 >= 0."""
    with given(*_SPIN):
        energy = 4 * _tt * _ww <= _uu**2
        first = 2 * _ww * _mm * _ll <= 4 * _tt * _ww * _jj
        second = 4 * _tt * _ww * _jj <= _uu**2 * _jj
        squared = a_product_of_two_smaller_is_smaller.where(
            [(_x1, _uu), (_x2, _most), (_z1, _uu), (_z2, _most)]
        )
        multiplied = a_product_of_two_smaller_is_smaller.where(
            [(_x1, _jj), (_x2, _top), (_z1, _uu**2), (_z2, _most**2)]
        )
        steps = [energy, first, second, squared, _uu * _uu <= _most * _most, multiplied]
        return show(2 * _ww * _mm * _ll <= _fofy, using=steps)


_ys, _ts, _us, _hs = (unknown(n, above=0) for n in ("y", "t", "u", "h"))
_as, _bs = unknown("A", above=0), unknown("B", above=0)
_ks = unknown("K")


def _test(s, a, b, hh):
    """The right side of the test (1) at s: (A/s + B)^2 (A s^2 + B h^2)."""
    return (a / s + b) ** 2 * (a * s**2 + b * hh**2)


def _bend(y, t, u):
    """The c of the chord identity of the test, (u - t) A B (B + 2 B h^2 / (t u y)
    + A h^2 (t u + t y + u y) / (t u y)^2). It is not below 0 where u >= t."""
    inner = (
        _bs
        + 2 * _bs * _hs**2 / (t * u * y)
        + _as * _hs**2 * (t * u + t * y + u * y) / (t * u * y) ** 2
    )
    return (u - t) * _as * _bs * inner


@theorem
def the_test_is_convex():
    """(u - t) F(y) = (u - y) F(t) + (y - t) F(u) - c (y - t) (u - y), for every y, t, u > 0, with
    F(s) = (A/s + B)^2 (A s^2 + B h^2) and c of `_bend`. Exact."""
    left = (_us - _ts) * _test(_ys, _as, _bs, _hs)
    right = (_us - _ys) * _test(_ts, _as, _bs, _hs) + (_ys - _ts) * _test(_us, _as, _bs, _hs)
    return show(left == right - _bend(_ys, _ts, _us) * (_ys - _ts) * (_us - _ys))


_EXCLUDE = [
    _ks <= _test(_ys, _as, _bs, _hs),
    _ys <= _us,
    _ts < _us,
    _ks > _test(_ts, _as, _bs, _hs),
    _ks > _test(_us, _as, _bs, _hs),
]
_EXCLUDE_CASE = [
    _ts == 1 / 2,
    _us == 2,
    _hs == 1,
    _as == 1 / 100,
    _bs == 1 / 5,
    _ks == 18 / 1000,
    _ys == 1 / 10,
]


@theorem
def the_test_excludes_t_to_u():
    """K <= F(y), y <= u, t < u, K > F(t) and K > F(u) give y < t. F is convex, so it is below K
    on all of [t, u]."""
    with given(*_EXCLUDE, example=_EXCLUDE_CASE):
        far, near, bend = _ys - _ts, _us - _ys, _bend(_ys, _ts, _us)
        chord = a_convex_test_excludes_the_whole_chord.where(
            [
                (_kk, _ks),
                (_fy, _test(_ys, _as, _bs, _hs)),
                (_ft, _test(_ts, _as, _bs, _hs)),
                (_fu, _test(_us, _as, _bs, _hs)),
                (_xx, far),
                (_vv, near),
                (_cc, bend),
            ]
        )
        same = (far + near) * _test(_ys, _as, _bs, _hs) == near * _test(
            _ts, _as, _bs, _hs
        ) + far * _test(_us, _as, _bs, _hs) - bend * far * near
        return show(_ys < _ts, using=[bend >= 0, the_test_is_convex, same, chord])


_pp, _ls, _dd = (unknown(n, above=0) for n in ("p", "l", "D"))
_GAP = [
    _ww == _uu - _tt,
    _tt >= 0,
    _mm * _ll <= 2 * _tt * _jj,
    _jj <= _dd * _pp**2,
    _uu <= _bs / _pp + _as / _ls,
    _ww > 0,
    _ll > 0,
]
_GAP_CASE = [
    _ww == 1,
    _uu == 3,
    _tt == 2,
    _ll == 1,
    _jj == 1,
    _mm == 1,
    _pp == 1,
    _ls == 1,
    _as == 1,
    _bs == 2,
    _dd == 1,
]


@theorem
def the_far_gap_is_bounded():
    """l W (K - B^2 D) <= A K, K = 2 W M L^2, from W = U - T, T >= 0, M L^2 <= 2 T J, J <= D p^2,
    U <= B / p + A / l, W > 0 and L^2 > 0. So T >= M L^2 / (2 D p^2), and the most of
    B / p - M L^2 / (2 D p^2) over p is B^2 D / (2 M L^2)."""
    with given(*_GAP, example=_GAP_CASE):
        c = _mm * _ll / (2 * _dd)
        kk = 2 * _ww * _mm * _ll
        s1 = _mm * _ll <= 2 * _tt * _dd * _pp**2
        s2 = _ww <= _bs / _pp + _as / _ls - c / _pp**2
        s3 = _bs / _pp - c / _pp**2 <= _bs**2 / (4 * c)
        s4 = _ww <= _as / _ls + _bs**2 / (4 * c)
        return show(_ls * _ww * (kk - _bs**2 * _dd) <= _as * kk, using=[s1, s2, s3, s4])


_t1, _t2, _xw, _cw = unknown("T1"), unknown("T2"), unknown("X"), unknown("C", above=0)
_BIND = [
    _ww == _uu - _t1 - _t2,
    _uu <= _as / _ls + _bs / _pp,
    _ll <= (2 * _ls * _t1 / _pp + 2 * _t2) * _xw,
    _xw <= _pp**2 * _cw / _mm,
    _xw >= 0,
    _t1 >= 0,
    _t2 >= 0,
    _ll > 0,
    _ls < _pp,
]
_BIND_CASE = [
    *(_t1 == 0, _t2 == 1 / 2, _ww == 1, _uu == 3 / 2, _ll == 1, _xw == 1, _cw == 1, _mm == 1),
    *(_as == 1, _bs == 1, _pp == 2, _ls == 1),
]


@theorem
def the_third_pair_is_bound():
    """(1 - y) (T1 - A / l) <= -W + (A + B)^2 C / (2 M L^2), y = l / p, from W = U - T1 - T2,
    U <= A / l + B / p, the weighted spin bound L^2 <= 2 (y T1 + T2) X, X <= p^2 C / M, X, T1,
    T2 >= 0, L^2 > 0 and l < p. Then y T1 + T2 >= M L^2 / (2 p^2 C), and y A / l = A / p."""
    y = _ls / _pp
    with given(*_BIND, example=_BIND_CASE):
        weight = 2 * y * _t1 + 2 * _t2
        multiplied = a_product_of_two_smaller_is_smaller.where(
            [(_x1, weight), (_x2, weight), (_z1, _xw), (_z2, _pp**2 * _cw / _mm)]
        )
        d1 = _ll <= weight * _pp**2 * _cw / _mm
        d2 = y * _t1 + _t2 >= _mm * _ll / (2 * _pp**2 * _cw)
        d3 = -_ww >= (1 - y) * (_t1 - _as / _ls) - (_as + _bs) / _pp + (y * _t1 + _t2)
        d4 = _mm * _ll / (2 * _pp**2 * _cw) - (_as + _bs) / _pp >= -((_as + _bs) ** 2) * _cw / (
            2 * _mm * _ll
        )
        goal = (1 - y) * (_t1 - _as / _ls) <= -_ww + (_as + _bs) ** 2 * _cw / (2 * _mm * _ll)
        return show(goal, using=[weight >= 0, multiplied, d1, d2, d3, d4])


_mi_, _zz = unknown("mi", above=0), unknown("z", above=0)
_LOW_PARABOLA = [
    _ys < _ts,
    _zz <= _ts,
    2 * _mi_ * _zz <= _mm,
    (_ts - _zz) * (_mm - 2 * _mi_ * _zz) == 0,
]


@theorem
def below_z_the_parabola_is_lower():
    """M y - mi y^2 <= M z - mi z^2 for 0 < y < t and z = min(t, M / (2 mi)), said as z <= t,
    2 mi z <= M and (t - z) (M - 2 mi z) = 0. The difference is v (t - y) + mi (z - y)^2 - u v with
    u = t - z, v = M - 2 mi z, and u v = 0: no case is taken."""
    with given(
        *_LOW_PARABOLA, example=[_ys == 1 / 4, _ts == 1 / 2, _zz == 1 / 2, _mi_ == 1, _mm == 2]
    ):
        same = _mm * _zz - _mi_ * _zz**2 - (_mm * _ys - _mi_ * _ys**2) == (_mm - 2 * _mi_ * _zz) * (
            _ts - _ys
        ) + _mi_ * (_zz - _ys) ** 2 - (_ts - _zz) * (_mm - 2 * _mi_ * _zz)
        return show(_mm * _ys - _mi_ * _ys**2 <= _mm * _zz - _mi_ * _zz**2, using=[same])


_eta, _ee = unknown("eta"), unknown("E")


@theorem
def a_bound_below_minus_eta_W_over_1_minus_y_is_below_minus_eta_W():
    """eta > 0, W > 0, 0 < y < 1 and (1 - y) E <= -eta W give E < -eta W."""
    with given(
        _ys < 1,
        _eta > 0,
        _ww > 0,
        (1 - _ys) * _ee <= -_eta * _ww,
        example=[_eta == 1, _ww == 1, _ys == 1 / 2, _ee == -2],
    ):
        return show(_ee < -_eta * _ww)


_aa, _bb, _ab = unknown("aa"), unknown("bb"), unknown("ab")
_p1, _p2, _p3, _p4 = (unknown(name) for name in ("P1", "P2", "P3", "P4"))
_nw, _fw, _wt = (unknown(name, above=0) for name in ("n", "f", "w"))


def _arrow(name):
    return vector(unknown(name + "_1"), unknown(name + "_2"), unknown(name + "_3"))


# The state in Jacobi arrows: q and Y, their velocities q' and Y'.
_vq, _vqd, _vz, _vzd = _arrow("q"), _arrow("q'"), _arrow("Y"), _arrow("Y'")
_WEIGHTED = [
    *(_aa >= 0, _bb >= 0, _p1 >= 0, _p2 >= 0, _p3 >= 0, _p4 >= 0),
    *(_aa <= _p1 * _p2, _bb <= _p3 * _p4, _ab**2 <= _aa * _bb),
]
_WEIGHTED_CASE = [
    *(_aa == 1, _bb == 1, _ab == 1, _p1 == 1, _p2 == 1, _p3 == 1, _p4 == 1, _nw == 1, _fw == 1),
    _wt == 1,
]


def _weighted_claim():
    """n^2 aa + 2 n f ab + f^2 bb <= (w n P2 + f P4) (n P1 / w + f P3)."""
    spin = _nw**2 * _aa + 2 * _nw * _fw * _ab + _fw**2 * _bb
    return spin <= (_wt * _nw * _p2 + _fw * _p4) * (_nw * _p1 / _wt + _fw * _p3)


@theorem
def two_spins_weighted_by_cases():
    """The cases of the theorem below, by the sign of ab."""
    with given(*_WEIGHTED, example=_WEIGHTED_CASE):
        large, small = _wt * _p2 * _p3, _p1 * _p4 / _wt
        product = _ab**2 <= large * small
        squares = 4 * _ab**2 <= (large + small) ** 2
        middle = 2 * _ab <= large + small
        shown = show(product, using=[_aa * _bb <= _p1 * _p2 * _p3 * _p4]) and show(
            squares, using=[product]
        )
        if _ab >= 0:
            shown = shown and show(middle, using=[squares, large + small >= 0])
        else:
            shown = shown and show(middle)
        return shown and show(_weighted_claim(), using=[middle])


@theorem
def two_spins_weighted():
    """Cauchy's inequality with a weight w > 0, in numbers: aa <= P1 P2, bb <= P3 P4 and
    ab^2 <= aa bb give n^2 aa + 2 n f ab + f^2 bb <= (w n P2 + f P4) (n P1 / w + f P3)."""
    with given(*_WEIGHTED, example=_WEIGHTED_CASE):
        return show(_weighted_claim(), using=[two_spins_weighted_by_cases])


# -------------------------------------------------------------------------------------------------
# B. The gate in numbers: the band, Sundman's inequality and the test (1).
# -------------------------------------------------------------------------------------------------
mi, mj, mk = (unknown(name, above=0) for name in ("mi", "mj", "mk"))
t, h = unknown("t", above=0), unknown("h", above=0)
m = mj + mk
M = mi + m
A, B = mj * mk, mi * m
_rij, _rik, _l, _p = (unknown(name, above=0) for name in ("rij", "rik", "l", "p"))
_T, _L2, _I = unknown("T"), unknown("L2"), unknown("I")
_T1, _T2, _X = unknown("T1"), unknown("T2"), unknown("X")
_z = unknown("z", above=0)
_POTENTIAL = mi * mj / _rij + mi * mk / _rik + A / _l
_J = mi * mj * _rij**2 + mi * mk * _rik**2 + A * _l**2
_U, _W = unknown("U"), unknown("W")
_K = 2 * _W * M * _L2
_ENERGY = [_U == _POTENTIAL, _W == _U - _T]
_BAND = [_p <= _rij, _p <= _rik, _rij <= h * _p, _rik <= h * _p, h >= 1]


def test(s):
    """The right side of the test (1) of note 107 at s: (A/s + B)^2 (A s^2 + B h^2)."""
    return _test(s, A, B, h)


def gap_square():
    """D = B h^2 + A t^2 of note 107 (2)."""
    return B * h**2 + A * t**2


def binding_c():
    """C = B h^2 + n (M z - mi z^2) of note 107 section 2, with n = A / m."""
    return B * h**2 + _nw * (M * _z - mi * _z**2)


def eta():
    """eta = 1 - (A + B)^2 C / K of note 107 section 2."""
    return 1 - (A + B) ** 2 * binding_c() / _K


@theorem
def in_the_band_the_inertia_is_bounded():
    """With rij, rik <= h p: 0 <= J <= B h^2 p^2 + A l^2."""
    with given(_rij <= h * _p, _rik <= h * _p):
        return show(B * h**2 * _p**2 + A * _l**2 >= _J)


@theorem
def in_the_band_the_pull_is_bounded():
    """With p <= rij, rik: 0 <= U <= B / p + A / l, U = mi mj / rij + mi mk / rik + A / l."""
    with given(_p <= _rij, _p <= _rik, _U == _POTENTIAL):
        return show(B / _p + A / _l >= _U)


@theorem
def the_pull_is_above_zero():
    """U = mi mj / rij + mi mk / rik + A / l > 0."""
    with given(_U == _POTENTIAL):
        return show(_U > 0)


@theorem
def the_bounds_multiply_to_the_test():
    """(B h^2 p^2 + A l^2) (B / p + A / l)^2 = F(l / p). Exact."""
    return show((B * h**2 * _p**2 + A * _l**2) * (B / _p + A / _l) ** 2 == test(_l / _p))


_SUNDMAN = [*_BAND, *_ENERGY, _L2 <= 2 * _T * _I, M * _I == _J, _W > 0]
_SUNDMAN_CASE = [
    *(mi == 1, mj == 1 / 10, mk == 1 / 10, _rij == 1, _rik == 1, _l == 1 / 10, _p == 1, h == 1),
    *(t == 1 / 2, _T == 3 / 20, _L2 == 1 / 20, _I == 667 / 4000, _U == 3 / 10, _W == 3 / 20),
]


@theorem
def in_the_band_the_spin_is_at_most_the_test_at_y():
    """K = 2 W M L^2 <= F(y), y = l / p, in the band, from Sundman's L^2 <= 2 T I, M I = J and
    W > 0: K <= J U^2 <= (B h^2 p^2 + A l^2) (B / p + A / l)^2 = F(y)
    (`the_spin_is_at_most_the_test`)."""
    top, most = B * h**2 * _p**2 + A * _l**2, B / _p + A / _l
    with given(*_SUNDMAN, example=_SUNDMAN_CASE):
        spin = the_spin_is_at_most_the_test.where(
            [
                *((_ww, _W), (_uu, _U), (_tt, _T), (_ll, _L2), (_jj, _J), (_mm, M)),
                *((_top, top), (_most, most), (_fofy, test(_l / _p))),
            ]
        )
        steps = [
            M * _L2 <= 2 * _T * _J,
            in_the_band_the_inertia_is_bounded,
            in_the_band_the_pull_is_bounded,
            the_pull_is_above_zero,
            the_bounds_multiply_to_the_test,
            spin,
        ]
        return show(test(_l / _p) >= _K, using=steps)


@theorem
def the_test_at_t_is_above_B_squared_D():
    """K > F(t) gives K > B^2 D, as F(t) = (A/t + B)^2 D >= B^2 D, D = B h^2 + A t^2."""
    with given(test(t) < _K, example=_SUNDMAN_CASE):
        return show(B**2 * gap_square() < _K, using=[test(t) >= B**2 * gap_square()])


_GATE_IN_NUMBERS = [*_SUNDMAN, _l <= (1 + h) * _p, t < 1, test(t) < _K, test(1 + h) < _K]


@theorem
def the_gate_excludes_the_band_in_numbers():
    """In the band, with Sundman's L^2 <= 2 T I, M I = J, W = U - T > 0, l <= (1 + h) p and the test
    (1) at t and at 1 + h: l < t p, that is y < t. K <= F(y)
    (`in_the_band_the_spin_is_at_most_the_test_at_y`), y <= 1 + h, and F < K on [t, 1 + h]
    (`the_test_excludes_t_to_u`)."""
    y = _l / _p
    with given(*_GATE_IN_NUMBERS, example=_SUNDMAN_CASE):
        exclude = the_test_excludes_t_to_u.where(
            [(_ys, y), (_ts, t), (_us, 1 + h), (_hs, h), (_as, A), (_bs, B), (_ks, _K)]
        )
        steps = [in_the_band_the_spin_is_at_most_the_test_at_y, y <= 1 + h, exclude]
        return show(_l < t * _p, using=steps)


@theorem
def the_test_gives_a_spin_in_numbers():
    """K = 2 W M L^2 > F(t) and W > 0 give L^2 > 0, as F(t) >= B^2 D > 0."""
    with given(_W > 0, test(t) < _K, example=_SUNDMAN_CASE):
        steps = [the_test_at_t_is_above_B_squared_D, B**2 * gap_square() > 0, _W * M * _L2 > 0]
        return show(_L2 > 0, using=steps)


_GAP_IN_NUMBERS = [*_SUNDMAN, _l < t * _p, _T >= 0, _L2 > 0]


@theorem
def the_gap_is_at_most_G0_in_numbers():
    """In the band, with l < t p (the gate), Sundman's L^2 <= 2 T I, M I = J, T >= 0, W > 0 and
    L^2 > 0: l W (K - B^2 D) <= A K, which is l <= G0 = A / (W (1 - B^2 D / K)) where K > B^2 D.
    As l < t p, J <= B h^2 p^2 + A l^2 <= D p^2, and `the_far_gap_is_bounded` gives the rest."""
    d = gap_square()
    with given(*_GAP_IN_NUMBERS, example=_SUNDMAN_CASE):
        gap = the_far_gap_is_bounded.where(
            [
                *((_ww, _W), (_uu, _U), (_tt, _T), (_ll, _L2), (_jj, _J), (_mm, M)),
                *((_dd, d), (_pp, _p), (_ls, _l), (_as, A), (_bs, B)),
            ]
        )
        steps = [
            M * _L2 <= 2 * _T * _J,
            in_the_band_the_inertia_is_bounded,
            in_the_band_the_pull_is_bounded,
            _l**2 <= t**2 * _p**2,
            d * _p**2 >= _J,
            gap,
        ]
        return show(_l * _W * (_K - B**2 * d) <= A * _K, using=steps)


_BINDING = [
    _nw * m == A,
    *_BAND,
    _l < t * _p,
    t < 1,
    _T == _T1 + _T2,
    _J + M * _nw * _l * (_p - _l) == M * _X,
    _T1 >= 0,
    _T2 >= 0,
    _X >= 0,
    (2 * _l * _T1 / _p + 2 * _T2) * _X >= _L2,
    *_ENERGY,
    _W > 0,
    _L2 > 0,
    2 * mi * _z <= M,
    M * (_l / _p) - mi * (_l / _p) ** 2 <= M * _z - mi * _z**2,
]
_BINDING_CASE = [
    *(mi == 1, mj == 1 / 10, mk == 1 / 10, _rij == 1, _rik == 1, _l == 1 / 10, _p == 1, h == 1),
    *(t == 1 / 2, _z == 1 / 2, _T1 == 1 / 100, _T2 == 1 / 10, _T == 11 / 100, _L2 == 1 / 1000),
    *(_X == 137 / 800, _nw == 1 / 20, _U == 3 / 10, _W == 19 / 100),
]


@theorem
def the_gate_binds_the_third_pair_in_numbers():
    """(1 - y) (T1 - A / l) <= -W + (A + B)^2 C / (2 M L^2), with W = U - T, T = T1 + T2,
    y = l / p < t, in the band, given n m = A, M X = J + M n l (p - l) (X = n l^2 / y + f |Y|^2),
    the weighted spin bound L^2 <= 2 (y T1 + T2) X, and M y - mi y^2 <= M z - mi z^2 with
    2 mi z <= M.

    M X <= B h^2 p^2 + A l^2 + M n l (p - l) = p^2 (B h^2 + n (M y - mi y^2)) <= p^2 C, as
    A = n (M - mi). Then `the_third_pair_is_bound`."""
    cw = binding_c()
    y = _l / _p
    with given(*_BINDING, example=_BINDING_CASE):
        bind = the_third_pair_is_bound.where(
            [
                *((_ww, _W), (_uu, _U), (_t1, _T1), (_t2, _T2), (_ll, _L2), (_xw, _X)),
                *((_cw, cw), (_mm, M), (_as, A), (_bs, B), (_pp, _p), (_ls, _l)),
            ]
        )
        top = B * h**2 * _p**2 + A * _l**2 + M * _nw * _l * (_p - _l)
        steps = [
            in_the_band_the_inertia_is_bounded,
            in_the_band_the_pull_is_bounded,
            top >= M * _X,
            top == _p**2 * (B * h**2 + _nw * (M * y - mi * y**2)),
            _nw * _p**2 * (M * y - mi * y**2) <= _nw * _p**2 * (M * _z - mi * _z**2),
            _p**2 * cw >= M * _X,
            _p**2 * cw / M >= _X,
            cw > 0,
            _l < _p,
            bind,
        ]
        goal = (1 - y) * (_T1 - A / _l) <= -_W + (A + B) ** 2 * cw / (2 * M * _L2)
        return show(goal, using=steps)


_ew, _el, _eq = unknown("W", above=0), unknown("L2", above=0), unknown("Q")


@theorem
def the_binding_bound_is_minus_eta_W():
    """-W + Q / (2 M L^2) = -(1 - Q / K) W with K = 2 W M L^2, for W, M, L^2 > 0. With
    Q = (A + B)^2 C this is -eta W."""
    with given(_mm > 0):
        big = 2 * _ew * _mm * _el
        return show(-_ew + _eq / (2 * _mm * _el) == -(1 - _eq / big) * _ew)


def _jacobi_example(masses, half, far, side, spins, t_and_h):
    """Exact values of every unknown below at one state, for the case search of `given` only.

    q = (0, 2 half, 0) and Y = (far, Yy, 0) with Yy chosen so that rij = rik = side (a Pythagorean
    triple half, far, side); q' = (-s1, 0, 0) and Y' = (0, s2, 0). It changes no claim."""
    a, b, c = (Fraction(v) for v in masses)
    inner = b + c
    whole = a + inner
    reduced, outer = b * c / inner, a * inner / whole
    gap = 2 * Fraction(half)
    q_at = (Fraction(0), gap, Fraction(0))
    y_at = (Fraction(far), gap * (b - c) / (2 * inner), Fraction(0))
    qd_at = (-Fraction(spins[0]), Fraction(0), Fraction(0))
    yd_at = (Fraction(0), Fraction(spins[1]), Fraction(0))

    def across(u, v):
        return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])

    def size(u):
        return sum(x * x for x in u)

    spin = [
        reduced * x + outer * w
        for x, w in zip(across(q_at, qd_at), across(y_at, yd_at), strict=True)
    ]
    first, second = reduced * size(qd_at) / 2, outer * size(yd_at) / 2
    pull = a * b / Fraction(side) + a * c / Fraction(side) + b * c / gap
    at_t, at_h = (Fraction(v) for v in t_and_h)
    least = min(at_t, whole / (2 * a))
    return [
        (mi, a),
        (mj, b),
        (mk, c),
        (t, at_t),
        (h, at_h),
        (_nw, reduced),
        (_fw, outer),
        (_rij, Fraction(side)),
        (_rik, Fraction(side)),
        (_l, gap),
        (_p, Fraction(side)),
        (_T1, first),
        (_T2, second),
        (_T, first + second),
        (_L2, size(spin)),
        (_U, pull),
        (_W, pull - first - second),
        (_I, reduced * size(q_at) + outer * size(y_at)),
        (_z, least),
        (_X, reduced * gap * Fraction(side) + outer * size(y_at)),
        (_wt, gap / Fraction(side)),
        *(
            (name, value)
            for arrow, values in ((_vq, q_at), (_vqd, qd_at), (_vz, y_at), (_vzd, yd_at))
            for name, value in zip(arrow, values, strict=True)
        ),
    ]


# A state that passes the test (1) at t = 1/2, h = 1, with z = t. Found by an exact search over
# Pythagorean triples. It is an example for `given` only.
_EXAMPLE = [
    name == value
    for name, value in _jacobi_example(
        (1, 2, 4), 28, 195, 197, (Fraction(1, 8), Fraction(59, 160)), (Fraction(1, 2), 1)
    )
]


# -------------------------------------------------------------------------------------------------
# C. Vectors: Cauchy and Lagrange in space, the two spins with a weight, the triangle.
# -------------------------------------------------------------------------------------------------
_va, _vb = _arrow("a"), _arrow("b")


@theorem
def cauchy_schwarz_in_space():
    """(a.b)^2 <= |a|^2 |b|^2."""
    return show(dot(_va, _vb) ** 2 <= norm_squared(_va) * norm_squared(_vb))


@theorem
def a_spin_is_at_most_the_product_of_the_sizes():
    """|q x q'|^2 <= |q|^2 |q'|^2, by Lagrange's identity."""
    return show(norm_squared(cross(_vq, _vqd)) <= norm_squared(_vq) * norm_squared(_vqd))


@theorem
def two_spins_in_space_weighted():
    """|n q x q' + f Y x Y'|^2 <= (w n |q'|^2 + f |Y'|^2) (n |q|^2 / w + f |Y|^2), for n, f, w > 0:
    Cauchy's inequality with a weight, from `two_spins_weighted`."""
    one, two = cross(_vq, _vqd), cross(_vz, _vzd)
    weighted = two_spins_weighted.where(
        [
            *((_aa, norm_squared(one)), (_bb, norm_squared(two)), (_ab, dot(one, two))),
            *((_p1, norm_squared(_vq)), (_p2, norm_squared(_vqd))),
            *((_p3, norm_squared(_vz)), (_p4, norm_squared(_vzd))),
        ]
    )
    steps = [
        a_spin_is_at_most_the_product_of_the_sizes,
        a_spin_is_at_most_the_product_of_the_sizes.where(
            [*zip(_vq, _vz, strict=True), *zip(_vqd, _vzd, strict=True)]
        ),
        cauchy_schwarz_in_space.where([*zip(_va, one, strict=True), *zip(_vb, two, strict=True)]),
        weighted,
    ]
    total = norm_squared(one * _nw + two * _fw)
    bound = (_wt * _nw * norm_squared(_vqd) + _fw * norm_squared(_vzd)) * (
        _nw * norm_squared(_vq) / _wt + _fw * norm_squared(_vz)
    )
    return show(total <= bound, using=steps)


_sa, _sb, _sc = unknown("Pa", above=0), unknown("Pb", above=0), unknown("Pc", above=0)
_TRIANGLE_CASE = [
    *(_va[c] == v for c, v in enumerate((3, 0, 0))),
    *(_vb[c] == v for c, v in enumerate((0, 4, 0))),
    *(_sa == 3, _sb == 4, _sc == 5),
]


@theorem
def the_triangle_with_named_sizes():
    """Pc <= Pa + Pb, where Pa, Pb, Pc > 0 are the sizes of a, b and a - b:
    Pc^2 = Pa^2 + Pb^2 - 2 a.b and -a.b <= Pa Pb by Cauchy."""
    with given(
        _sa**2 == norm_squared(_va),
        _sb**2 == norm_squared(_vb),
        _sc**2 == norm_squared(_va - _vb),
        example=_TRIANGLE_CASE,
    ):
        cauchy = dot(_va, _vb) ** 2 <= _sa**2 * _sb**2
        mixed = _sa * _sb + dot(_va, _vb) >= 0
        square = _sc**2 <= (_sa + _sb) ** 2
        return show(_sc <= _sa + _sb, using=[cauchy_schwarz_in_space, cauchy, mixed, square])


_cx, _cz = unknown("x"), unknown("z")


@theorem
def a_square_factor_can_go():
    """m^2 x = m^2 z with m = mj + mk > 0 gives x = z."""
    with given(m**2 * _cx == m**2 * _cz):
        return show(_cx == _cz)


_lx, _ly, _lu = unknown("x"), unknown("y"), unknown("u")


@theorem
def two_parts_of_which_one_is_zero_fit_in_their_room():
    """x + y <= u for 0 <= x, y <= u with x y = 0: (u - x - y) u = (u - x)(u - y) - x y."""
    with given(
        _lx >= 0,
        _ly >= 0,
        _lx * _ly == 0,
        _lx <= _lu,
        _ly <= _lu,
        example=[_lx == 0, _ly == 0, _lu == 1],
    ):
        same = (_lu - _lx - _ly) * _lu == (_lu - _lx) * (_lu - _ly) - _lx * _ly
        return show(_lx + _ly <= _lu, using=[same])


@theorem
def the_least_side_bounds_the_sum():
    """rij + rik <= (1 + h) p, for p = min(rij, rik) (p <= rij, p <= rik, (rij - p)(rik - p) = 0)
    in the band rij, rik <= h p: the lemma above with x = rij - p, y = rik - p, u = (h - 1) p."""
    with given(
        _p <= _rij,
        _p <= _rik,
        (_rij - _p) * (_rik - _p) == 0,
        _rij <= h * _p,
        _rik <= h * _p,
        example=[_rij == 1, _rik == 1, _p == 1, h == 1],
    ):
        room = two_parts_of_which_one_is_zero_fit_in_their_room.where(
            [(_lx, _rij - _p), (_ly, _rik - _p), (_lu, (h - 1) * _p)]
        )
        return show(_rij + _rik <= (1 + h) * _p, using=[room])


# -------------------------------------------------------------------------------------------------
# D. The gate for every state, in Jacobi arrows.
# -------------------------------------------------------------------------------------------------
_spin = cross(_vq, _vqd) * _nw + cross(_vz, _vzd) * _fw
_SIDES = [
    m**2 * _rij**2 == norm_squared(_vz * m + _vq * mk),
    m**2 * _rik**2 == norm_squared(_vz * m - _vq * mj),
    _l**2 == norm_squared(_vq),
]
_MOTION = [
    _nw * norm_squared(_vqd) == 2 * _T1,
    _fw * norm_squared(_vzd) == 2 * _T2,
    _T == _T1 + _T2,
    norm_squared(_spin) == _L2,
]
_INERTIA = _nw * norm_squared(_vq) + _fw * norm_squared(_vz) == _I
_REDUCED = [_nw * m == A, _fw * M == B]
_LEAST = [_p <= _rij, _p <= _rik, (_rij - _p) * (_rik - _p) == 0]
_IN_BAND = [h >= 1, _rij <= h * _p, _rik <= h * _p]


@theorem
def sundman_in_jacobi_arrows():
    """|L|^2 <= 2 T I: `two_spins_in_space_weighted` with the weight 1."""
    with given(*_MOTION, _INERTIA, example=_EXAMPLE):
        return show(_L2 <= 2 * _T * _I, using=[two_spins_in_space_weighted.where([(_wt, 1)])])


@theorem
def the_motion_is_not_below_zero():
    """T1, T2 >= 0, so T >= 0."""
    with given(*_MOTION, example=_EXAMPLE):
        return show(_T1 >= 0) and show(_T2 >= 0) and show(_T >= 0)


_mj_arrow, _mk_arrow = _vz * m + _vq * mk, _vz * m - _vq * mj
_ARROWS = mi * mj * norm_squared(_mj_arrow) + mi * mk * norm_squared(_mk_arrow)


@theorem
def the_pair_sum_in_arrows():
    """mi mj |m Y + mk q|^2 + mi mk |m Y - mj q|^2 + A m^2 |q|^2 = m^2 B |Y|^2 + m A M |q|^2."""
    return show(
        _ARROWS + A * m**2 * norm_squared(_vq)
        == m**2 * B * norm_squared(_vz) + m * A * M * norm_squared(_vq)
    )


@theorem
def the_pair_sum_from_the_sides():
    """m^2 J = mi mj |m Y + mk q|^2 + mi mk |m Y - mj q|^2 + A m^2 |q|^2."""
    with given(*_SIDES, example=_EXAMPLE):
        return show(m**2 * _J == _ARROWS + A * m**2 * norm_squared(_vq))


@theorem
def the_inertia_in_arrows():
    """m M I = m B |Y|^2 + A M |q|^2, from I = n |q|^2 + f |Y|^2, n m = A and f M = B."""
    with given(*_REDUCED, _INERTIA, example=_EXAMPLE):
        return show(m * M * _I == m * B * norm_squared(_vz) + A * M * norm_squared(_vq))


@theorem
def the_pair_sum_is_M_times_the_inertia():
    """M I = J = mi mj rij^2 + mi mk rik^2 + mj mk l^2."""
    with given(*_REDUCED, *_SIDES, _INERTIA, example=_EXAMPLE):
        times = m**2 * _J == m**2 * (M * _I)
        cancel = a_square_factor_can_go.where([(_cx, _J), (_cz, M * _I)])
        steps = [
            the_pair_sum_from_the_sides,
            the_inertia_in_arrows,
            the_pair_sum_in_arrows,
            times,
            cancel,
        ]
        return show(M * _I == _J, using=steps)


@theorem
def the_third_side_is_at_most_the_other_two():
    """l <= rij + rik: m q = (m Y + mk q) - (m Y - mj q) and `the_triangle_with_named_sizes`."""
    with given(*_SIDES, example=_EXAMPLE):
        triangle = the_triangle_with_named_sizes.where(
            [
                *zip(_va, _mj_arrow, strict=True),
                *zip(_vb, _mk_arrow, strict=True),
                (_sa, m * _rij),
                (_sb, m * _rik),
                (_sc, m * _l),
            ]
        )
        return show(_l <= _rij + _rik, using=[triangle, m * _l <= m * _rij + m * _rik])


@theorem
def in_the_band_the_third_side_is_at_most_1_plus_h_times_p():
    """y <= 1 + h: l <= rij + rik <= (1 + h) p."""
    with given(*_SIDES, *_LEAST, *_IN_BAND, example=_EXAMPLE):
        steps = [the_third_side_is_at_most_the_other_two, the_least_side_bounds_the_sum]
        return show(_l <= (1 + h) * _p, using=steps)


_WEIGHT = _nw * _l * _p + _fw * norm_squared(_vz) == _X


@theorem
def the_weighted_spin_bound():
    """|L|^2 <= (2 w T1 + 2 T2) X, X = n l p + f |Y|^2, w p = l (so w = y):
    `two_spins_in_space_weighted`, as n |q|^2 / w = n l^2 / w = n l p."""
    with given(*_MOTION, _l**2 == norm_squared(_vq), _WEIGHT, _wt * _p == _l, example=_EXAMPLE):
        same = _nw * norm_squared(_vq) / _wt + _fw * norm_squared(_vz) == _X
        steps = [two_spins_in_space_weighted, same]
        return show((2 * _wt * _T1 + 2 * _T2) * _X >= _L2, using=steps)


@theorem
def with_the_weight_y_the_spin_bound_is_in_l_and_p():
    """w p = l and L^2 <= (2 w T1 + 2 T2) X give L^2 <= (2 l T1 / p + 2 T2) X."""
    with given(
        _wt * _p == _l,
        (2 * _wt * _T1 + 2 * _T2) * _X >= _L2,
        example=[*_BINDING_CASE, _wt == 1 / 10],
    ):
        return show((2 * _l * _T1 / _p + 2 * _T2) * _X >= _L2)


@theorem
def the_weighted_inertia():
    """M X = J + M n l (p - l) and X >= 0, as M I = J and I = n l^2 + f |Y|^2."""
    with given(*_REDUCED, *_SIDES, _INERTIA, _WEIGHT, example=_EXAMPLE):
        shown = show(
            _J + M * _nw * _l * (_p - _l) == M * _X, using=[the_pair_sum_is_M_times_the_inertia]
        )
        return shown and show(_X >= 0)


# -------------------------------------------------------------------------------------------------
# The claims of note 107 sections 1 and 2 for every state: section B, with section D for the state.
# -------------------------------------------------------------------------------------------------
@theorem
def the_gate_excludes_the_band():
    """Note 107 (1), for every state: in the band max(rij, rik) <= h p, p = min(rij, rik), with
    W > 0 and the test (1) at t and at 1 + h, y = l / p < t.

    `the_gate_excludes_the_band_in_numbers` for the values of the state (join J3): Sundman
    (`sundman_in_jacobi_arrows`), M I = J (`the_pair_sum_is_M_times_the_inertia`) and
    l <= (1 + h) p (`in_the_band_the_third_side_is_at_most_1_plus_h_times_p`) are shown for every
    state; the rest of its givens are the hypotheses."""
    return (
        sundman_in_jacobi_arrows()
        and the_pair_sum_is_M_times_the_inertia()
        and in_the_band_the_third_side_is_at_most_1_plus_h_times_p()
        and the_gate_excludes_the_band_in_numbers()
    )


@theorem
def the_gap_is_at_most_G0():
    """Note 107 (2), for every state: in the band, under the test (1) at t and at 1 + h with W > 0,
    K > B^2 D and l W (K - B^2 D) <= A K, that is l <= G0 = A / (W (1 - B^2 D / K)),
    D = B h^2 + A t^2.

    `the_test_at_t_is_above_B_squared_D` and `the_gap_is_at_most_G0_in_numbers` for the values of
    the state (join J3), with l < t p, Sundman and M I = J (`the_gate_excludes_the_band` and its
    parts), T >= 0 (`the_motion_is_not_below_zero`) and L^2 > 0
    (`the_test_gives_a_spin_in_numbers`)."""
    return (
        the_gate_excludes_the_band()
        and the_motion_is_not_below_zero()
        and the_test_gives_a_spin_in_numbers()
        and the_test_at_t_is_above_B_squared_D()
        and the_gap_is_at_most_G0_in_numbers()
    )


@theorem
def the_gate_binds_the_third_pair():
    """Note 107 section 2, for every state: in the band, under the test (1) at t and at 1 + h with
    W > 0, and with z = min(t, M / (2 mi)) (z <= t, 2 mi z <= M, (t - z)(M - 2 mi z) = 0):
    (1 - y) E_jk <= -eta W, E_jk = T1 - A / l, eta = 1 - (A + B)^2 C / K. So
    E_jk <= -eta W / (1 - y).

    `the_gate_binds_the_third_pair_in_numbers` for the values of the state (join J3), with
    y < t (`the_gate_excludes_the_band`), T1, T2 >= 0 (`the_motion_is_not_below_zero`), the
    weighted spin bound with w = y (`the_weighted_spin_bound`,
    `with_the_weight_y_the_spin_bound_is_in_l_and_p`), M X = J + M n l (p - l) and X >= 0
    (`the_weighted_inertia`), L^2 > 0 (`the_test_gives_a_spin_in_numbers`) and
    M y - mi y^2 <= M z - mi z^2 (`below_z_the_parabola_is_lower`); and
    -W + (A + B)^2 C / (2 M L^2) = -eta W (`the_binding_bound_is_minus_eta_W`)."""
    return (
        the_gate_excludes_the_band()
        and the_motion_is_not_below_zero()
        and the_weighted_spin_bound()
        and with_the_weight_y_the_spin_bound_is_in_l_and_p()
        and the_weighted_inertia()
        and the_test_gives_a_spin_in_numbers()
        and below_z_the_parabola_is_lower()
        and the_gate_binds_the_third_pair_in_numbers()
        and the_binding_bound_is_minus_eta_W()
    )


@theorem
def with_eta_above_zero_the_third_pair_is_bound():
    """Note 107 section 2: if also eta > 0, then E_jk < -eta W in the band. From
    (1 - y) E_jk <= -eta W (`the_gate_binds_the_third_pair`) with 0 < y < t < 1, by
    `a_bound_below_minus_eta_W_over_1_minus_y_is_below_minus_eta_W` (join J3)."""
    return (
        the_gate_binds_the_third_pair()
        and a_bound_below_minus_eta_W_over_1_minus_y_is_below_minus_eta_W()
    )


# -------------------------------------------------------------------------------------------------
# E. The Jacobi arrows of a state in the centre frame give the T, L, I and sides of section D.
# -------------------------------------------------------------------------------------------------
_xi, _xj, _xk = _arrow("xi"), _arrow("xj"), _arrow("xk")
_vi, _vj, _vk = _arrow("vi"), _arrow("vj"), _arrow("vk")
_jq, _jqd = _xk - _xj, _vk - _vj
_jy, _jyd = _xi - (_xj * mj + _xk * mk) / m, _vi - (_vj * mj + _vk * mk) / m
_moment = _xi * mi + _xj * mj + _xk * mk
_momentum = _vi * mi + _vj * mj + _vk * mk
_CENTRE = [*(_moment[c] == 0 for c in range(3)), *(_momentum[c] == 0 for c in range(3))]
_BODY_CASE = [
    *(mi == 1, mj == 1, mk == 2),
    *(_xi[c] == v for c, v in enumerate((-3, 0, 0))),
    *(_xj[c] == v for c, v in enumerate((1, 2, 0))),
    *(_xk[c] == v for c, v in enumerate((1, -1, 0))),
    *(_vi[c] == v for c, v in enumerate((0, -4, 0))),
    *(_vj[c] == v for c, v in enumerate((2, 0, 1))),
    *(_vk[c] == v for c, v in enumerate((-1, 2, -1 / 2))),
]


@theorem
def the_sides_in_jacobi_arrows():
    """m (xi - xj) = m Y + mk q and m (xi - xk) = m Y - mj q, for every places. Exact."""
    near, far = (_xi - _xj) * m, (_xi - _xk) * m
    to_j, to_k = _jy * m + _jq * mk, _jy * m - _jq * mj
    return all(show(near[c] == to_j[c]) and show(far[c] == to_k[c]) for c in range(3))


@theorem
def the_spin_in_jacobi_arrows():
    """In the centre frame, mi xi x vi + mj xj x vj + mk xk x vk = n q x q' + f Y x Y', with
    n = A / m and f = B / M. Exact."""
    with given(*_CENTRE, example=_BODY_CASE):
        body = cross(_xi, _vi) * mi + cross(_xj, _vj) * mj + cross(_xk, _vk) * mk
        jacobi = cross(_jq, _jqd) * (A / m) + cross(_jy, _jyd) * (B / M)
        return all(show(body[c] == jacobi[c]) for c in range(3))


@theorem
def the_motion_in_jacobi_arrows():
    """In the centre frame, mi |vi|^2 + mj |vj|^2 + mk |vk|^2 = n |q'|^2 + f |Y'|^2 (that is 2 T),
    and mi |xi|^2 + mj |xj|^2 + mk |xk|^2 = n |q|^2 + f |Y|^2 (that is I). Exact."""
    with given(*_CENTRE, example=_BODY_CASE):
        moving = mi * norm_squared(_vi) + mj * norm_squared(_vj) + mk * norm_squared(_vk)
        spread = mi * norm_squared(_xi) + mj * norm_squared(_xj) + mk * norm_squared(_xk)
        twice = show(moving == (A / m) * norm_squared(_jqd) + (B / M) * norm_squared(_jyd))
        return twice and show(spread == (A / m) * norm_squared(_jq) + (B / M) * norm_squared(_jy))
