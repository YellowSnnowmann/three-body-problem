"""With spin not 0, the size of three bodies has a floor, which depends on how they start.

A part of `tree_who_can_leave.chem.py` and `b_oneenergy.chem.py`. It stands for two `sorry` steps
there. It has no `sorry`. Sundman (Acta Math. 36, 1912, 105-179) is the source of the statement and
of the function H. It was read for this repo by the writer of note 30, not by the writer of this
file, and nothing here rests on it.

**What was wrong.** `b_oneenergy` had "if the spin c is not 0, the three are never all within a size
that depends on c, G and the masses". **That is false**, as note 30 says, and
`a_small_size_with_spin_and_energy_below_0` shows: a tight pair, and a third body close by that
moves fast across. Its spin is 1/5, its energy is below 0, and the same build fits any small size.
The floor depends on the start.

**The statement.** Three bodies start apart, with spin c not 0 and energy E, and no two have met up
to a time t. Let I = the sum of m |x|^2 about the centre, R = sqrt(I), and
H = R R'^2 + |c|^2 / R - 2 E R. Then R(t) >= L, where L is made of G, the masses, c, E, and R and
R' at the start:

- E >= 0: L = |c|^2 / (H0 + 2 E R0).
- E < 0: L is the least of |c|^2 / H0, |c|^2 / H*, and sqrt(mu3) D, where H0 is H at the start, and
  D, B, K, H* are below, the least over the three ways to name a pair.

**The words.** P = m1 m2 + m1 m3 + m2 m3, M = m1 + m2 + m3. For a pair, named 1 and 2: r the arrow
from 1 to 2, rho from the middle of the pair to 3, mu = m1 m2 / (m1 + m2), mu3 = m3 (m1 + m2) / M.
So I = mu r^2 + mu3 rho^2, and c = l + mu3 rho x rho', with l = mu r x r' the spin of the pair.

    D  = the least of |c|^2 / (64 G P M) and G w / (-E), w the least product of two masses
    B  = 8 G m1 m2 / (mu3 D),    K^2 = B + 8 G M / D
    H* = (mu G m1 m2 D + 2 mu3^2 D^2 K^2 + |c|^2) / (sqrt(mu3) D) - 2 E sqrt(mu3 + mu) D

The pair is **tight** when |r| <= |rho| / 2 and |l| <= |c| / 2.

**The tree.** S: shown here. W: in words.

- A. I'' = 4 E + 2 U, with U the stored energy taken with the sign that makes it above 0
  (Lagrange and Jacobi): S, `lagrange_and_jacobi`.
- B. |c|^2 + (I'/2)^2 <= I (2 T), with T the energy of motion (Sundman): S,
  `two_parts_of_one_body_make_its_square`, `cauchy_in_four`, `sundman_inequality`.
- C. H' = (R' / R) Q with Q >= 0. So H does not rise while R does not: S,
  `sundmans_function_moves_as_the_size_does`. With A and I' <= 0 on a span, H at its end is at
  most H at its start, and H >= |c|^2 / R: S, `a_low_h_holds_the_size_up`.
- D. For E >= 0, A makes I convex. Let I be least, up to t, at s. Then I' <= 0 up to s, so by C
  |c|^2 / R(s) <= H0 + 2 E R(s): W.
- E. For E < 0, take a t with R(t) < sqrt(mu3) D. The shortest side is a tight pair, with
  |rho| <= D: S, `a_small_size_makes_a_tight_pair`.
  - E1. While |rho| <= D, a tight pair is tighter than asked, so it stays tight: S,
    `a_tight_pair_near_the_third_stays_tight`. And then U >= 4 |E|, so I'' > 0: S,
    `a_tight_pair_bends_the_size_up`.
  - E2. So let a be the start, or the last time before t at which |rho| = D. I is convex on
    [a, t]. Let it be least there at s. If s = a, R(t) >= R(a), and either a = 0 or
    R(a) >= sqrt(mu3) D. Else H(s) <= H(a) by C. If a = 0, R(t) >= |c|^2 / H0: W.
  - E3. If a > 0 and rho' >= -K at a (it is at most 0 there, as the third comes in), then
    H(a) <= H*:
    S, `at_the_door_h_is_at_most_this`.
  - E4. If rho' < -K at a, look back in time from a. The third then goes out with more than the
    speed it needs: with s for how fast |rho| grows, s^2 - 8 G M / |rho| >= B for ever: S,
    `the_radius_bends_in_by_at_most_this` and `a_third_that_goes_fast_enough_keeps_going`. While it
    does, the pair stays tight: S, `a_fast_third_keeps_the_pair_tight`. So I is convex all the way
    from 0 to t, and E2 with a = 0 gives R(t) >= |c|^2 / H0: W.

**Joined by reading.** No program checks these.

1. Each theorem names its numbers as the next one does.
2. *Continuity.* In E1 the times at which the pair is tight are closed, and by the theorem open
   while |rho| <= D. In E4 the invariants and the tight pair hold at the start of the look back,
   and each keeps the other, so there is no first time at which one fails.
3. *Least and convex.* A continuous I has a least value on [a, t]. A convex one has I' <= 0 before
   a point where it is least.
4. r, rho are the Jacobi arrows of the positions about the centre of mass at rest, and |rho|'' is
   rho.rho'' / |rho| + (|rho'|^2 - (|rho|')^2) / |rho|.
5. The Jacobi splitting of I, T, c and E into the pair's part and the third's part.
6. U <= G P / r for the shortest side r, and U >= G m1 m2 / |r| for the named pair.
7. When the pair is tight, the other two sides are at least 3 |rho| / 4, so the potential of the
   third on the pair is at most 2 G m3 (m1 + m2) / |rho|.
8. The theorems of B are put together into Sundman's inequality as their docstrings say.

    uv run chemlean --evidence three_bodies/fact_sundman.chem.py
"""

from chemlean import *

_raw = use("interacting_bodies")

_G = unknown("G", "m^3 kg^-1 s^-2", above=0)
_m = [unknown(f"m{i}", "kg", above=0) for i in (1, 2, 3)]
_PAIRS = ((0, 1), (0, 2), (1, 2))


def _arrow(name, unit):
    return [unknown(name + way, unit) for way in "xyz"]


def _dot(one, other):
    return sum(a * b for a, b in zip(one, other, strict=True))


def _across(one, other):
    (a, b, c), (x, y, z) = one, other
    return [b * z - c * y, c * x - a * z, a * y - b * x]


# --- A. Lagrange and Jacobi. ---


@theorem
def lagrange_and_jacobi():
    """I' = 2 sum m x.v, and its rate is 4 E + 2 U, for the pulls of the library."""
    places = [_arrow(f"x{i}", "m") for i in (1, 2, 3)]
    speeds = [_arrow(f"v{i}", "m/s") for i in (1, 2, 3)]
    three = [_raw.body(m, x, v) for m, x, v in zip(_m, places, speeds, strict=True)]
    apart = [
        sqrt(sum((b - a) ** 2 for a, b in zip(places[i], places[j], strict=True)))
        for i, j in _PAIRS
    ]
    pull = _raw.gravity(_G)
    with given(*(d > 0 * d for d in apart)):
        rates = []
        for one in three:
            pulls = [pull(one, other) for other in three if other is not one]
            gain = [sum(parts) / one.mass for parts in zip(*pulls, strict=True)]
            rates += list(zip(one.place, one.velocity, strict=True))
            rates += list(zip(one.velocity, gain, strict=True))
        half = sum(b.mass * _dot(b.place, b.velocity) for b in three)
        moving = sum(b.mass * _dot(b.velocity, b.velocity) for b in three) / 2
        stored = sum(_G * _m[i] * _m[j] / d for (i, j), d in zip(_PAIRS, apart, strict=True))
        energy = moving - stored
        return show(change(2 * half, rates) == 4 * energy + 2 * stored)


# --- B. Sundman's inequality. ---


@theorem
def two_parts_of_one_body_make_its_square():
    """(x.v)^2 + |x x v|^2 = |x|^2 |v|^2."""
    x, v = [unknown(n) for n in ("x", "y", "z")], [unknown(n) for n in ("u", "v", "w")]
    turned = _across(x, v)
    return show(_dot(x, v) ** 2 + _dot(turned, turned) == _dot(x, x) * _dot(v, v))


_a4 = [unknown(f"a{i}") for i in range(4)]
_b4 = [unknown(f"b{i}") for i in range(4)]
_p, _q = unknown("p", above=0), unknown("q", above=0)


@theorem
def cauchy_in_four():
    """If |a| = p and |b| = q, with four parts each, then a.b <= p q. It is the sum of the six
    squares (a_i b_j - a_j b_i)^2 = |a|^2 |b|^2 - (a.b)^2.
    """
    squares = [(_a4[i] * _b4[j] - _a4[j] * _b4[i]) ** 2 for i in range(4) for j in range(i + 1, 4)]
    whole = show(sum(squares) == _dot(_a4, _a4) * _dot(_b4, _b4) - _dot(_a4, _b4) ** 2)
    with given(
        _dot(_a4, _a4) == _p**2,
        _dot(_b4, _b4) == _q**2,
        example=[
            *[_a4[0] == 1, _a4[1] == 0, _a4[2] == 0, _a4[3] == 0, _p == 1],
            *[_b4[0] == 1, _b4[1] == 0, _b4[2] == 0, _b4[3] == 0, _q == 1],
        ],
    ):
        small = show(
            _dot(_a4, _b4) ** 2 <= (_p * _q) ** 2,
            using=[_dot(_a4, _a4) * _dot(_b4, _b4) - _dot(_a4, _b4) ** 2 >= 0],
        )
    with given(
        _dot(_a4, _b4) ** 2 <= (_p * _q) ** 2,
        example=[
            *[_a4[0] == 1, _a4[1] == 0, _a4[2] == 0, _a4[3] == 0, _p == 1],
            *[_b4[0] == 1, _b4[1] == 0, _b4[2] == 0, _b4[3] == 0, _q == 1],
        ],
    ):
        return (
            whole
            and small
            and show(_dot(_a4, _b4) <= _p * _q, using=[(_p * _q - _dot(_a4, _b4)) >= 0])
        )


@theorem
def sundman_inequality():
    """|c|^2 + (I'/2)^2 <= I (2 T). For the body i let w_i = m_i (x_i.v_i, x_i x v_i), four parts.
    By the theorem above on one body, |w_i| = m_i X_i V_i, with X_i = |x_i| and V_i = |v_i|. The sum
    of the w_i is (I'/2, c). By `cauchy_in_four` w_i.w_j <= |w_i| |w_j|, so the sum is at most as
    long as the sum of the lengths: (sum m X V)^2. And that is at most
    (sum m X^2)(sum m V^2) = I 2 T.
    """
    size = [unknown(f"|w{i}|", above=0) for i in (1, 2, 3)]
    w = [[unknown(f"w{i}{k}") for k in range(4)] for i in (1, 2, 3)]
    m = [unknown(f"m{i}", above=0) for i in (1, 2, 3)]
    x = [unknown(f"X{i}", above=0) for i in (1, 2, 3)]
    v = [unknown(f"V{i}", above=0) for i in (1, 2, 3)]
    total = [sum(w[i][k] for i in range(3)) for k in range(4)]
    alike = [
        *(w[i][k] == (1 if k == 0 else 0) for i in range(3) for k in range(4)),
        *(size[i] == 1 for i in range(3)),
    ]
    with given(
        *(_dot(w[i], w[j]) <= size[i] * size[j] for i, j in _PAIRS),
        *(_dot(w[i], w[i]) == size[i] ** 2 for i in range(3)),
        example=alike,
    ):
        triangle = show(_dot(total, total) <= sum(size) ** 2)
    lengths = sum(m[i] * x[i] * v[i] for i in range(3))
    sizes = sum(m[i] * x[i] ** 2 for i in range(3))
    speeds = sum(m[i] * v[i] ** 2 for i in range(3))
    squares = [m[i] * m[j] * (x[i] * v[j] - x[j] * v[i]) ** 2 for i, j in _PAIRS]
    lagrange = show(sizes * speeds - lengths**2 == sum(squares))
    with given(sizes * speeds - lengths**2 == sum(squares)):
        cauchy = show(
            lengths**2 <= sizes * speeds,
            using=[m[i] * m[j] * (x[i] * v[j] - x[j] * v[i]) ** 2 >= 0 for i, j in _PAIRS],
        )
    return triangle and lagrange and cauchy


# --- C. Sundman's function. ---

_R, _dR, _ddR = unknown("R", above=0), unknown("R'"), unknown("R''")
_E, _c2 = unknown("E"), unknown("|c|^2", above=0)


def _h(size, rate):
    return size * rate**2 + _c2 / size - 2 * _E * size


@theorem
def sundmans_function_moves_as_the_size_does():
    """With I = R^2: I' = 2 R R', I'' = 2 R'^2 + 2 R R'', and 2 T = I'' - 2 E by A. So B says
    |c|^2 + (R R')^2 <= R^2 (I'' - 2 E). Then H' = (R' / R) Q, with Q = R R'^2 + 2 R^2 R''
    - |c|^2 / R - 2 E R, and Q >= 0.
    """
    rates = [(_R, _dR), (_dR, _ddR)]
    bracket = _R * _dR**2 + 2 * _R**2 * _ddR - _c2 / _R - 2 * _E * _R
    moves = show(change(_h(_R, _dR), rates) == _dR / _R * bracket)
    bend = 2 * _dR**2 + 2 * _R * _ddR
    with given(_c2 + (_R * _dR) ** 2 <= _R**2 * (bend - 2 * _E)):
        up = show(bracket >= 0, using=[_R * bracket >= 0])
    return moves and up


@theorem
def a_low_h_holds_the_size_up():
    """H >= |c|^2 / R - 2 E R. So H <= h gives R >= |c|^2 / (h + 2 E R)."""
    top, rate = unknown("h"), unknown("R'")
    with given(_h(_R, rate) <= top):
        first = show(_c2 <= (top + 2 * _E * _R) * _R, using=[_R * (_R * rate**2) >= 0])
    with given(_c2 <= (top + 2 * _E * _R) * _R, _E <= 0):
        second = show(_c2 <= top * _R, using=[-_E * _R**2 >= 0])
    return first and second


# --- E. A tight pair. ---
# Each `example=` is one case in which all that is given in a theorem holds, so that nothing
# follows from facts that can never all be true.

_P, _M = unknown("P", above=0), unknown("M", above=0)
_mu, _mu3 = unknown("mu", above=0), unknown("mu3", above=0)
_g = unknown("g", above=0)  # G
_pm, _om = unknown("m1m2", above=0), unknown("m3m12", above=0)
_c = unknown("c", above=0)  # the size of the spin
_D = unknown("D", above=0)
_r, _rho = unknown("r", above=0), unknown("rho", above=0)
_lost = unknown("minus E", above=0)
_I = unknown("I", above=0)

_SMALL = [
    *[_g == 1, _P == 1, _M == 1, _mu == exact("0.125"), _mu3 == exact("0.125"), _c == 1],
    *[exact(1) / 128 == _D, _rho == exact(1) / 256, _r == exact(1) / 10**7, _lost == 1],
    *[_pm == exact("0.25"), _om == exact("0.25")],
]


@theorem
def a_small_size_makes_a_tight_pair():
    """Take r the shortest side. U <= G P / r. By B, c^2 <= I 2 T = 2 I (U + E) <= 2 I G P / r, so
    r <= 2 G P I / c^2. With I <= mu3 D^2 and D <= c^2 / (64 G P M): mu3 rho^2 <= I <= mu3 D^2, so
    rho <= D. Also r <= rho / 2, and then the spin of the pair:
    mu |r'|^2 <= 2 T <= 2 U <= 2 G P / r,
    so |l|^2 <= mu^2 r^2 |r'|^2 <= 2 mu G P r <= c^2 / 4.
    """
    speed, spin = unknown("|r'|^2"), unknown("|l|^2")
    size = exact("0.125") * (exact(1) / 10**14 + exact(1) / 65536)
    case = [*_SMALL, size == _I, speed == 1, spin == 0]
    with given(
        _r * _c**2 <= 2 * _g * _P * _I,
        _mu * _r**2 + _mu3 * _rho**2 == _I,
        _mu3 * _D**2 >= _I,
        64 * _g * _P * _M * _D <= _c**2,
        _mu <= _M,
        _mu3 <= _M,
        _mu * speed * _r <= 2 * _g * _P,
        spin <= _mu**2 * _r**2 * speed,
        example=case,
    ):
        far = show(
            _rho <= _D,
            using=[_mu * _r**2 >= 0, _mu3 * (_D - _rho) * (_D + _rho) >= 0],
        )
        small = show(
            32 * _r * _M <= _mu3 * _D,
            using=[
                _r * (64 * _g * _P * _M * _D) <= _r * _c**2,
                _r * 64 * _g * _P * _M * _D <= 2 * _g * _P * (_mu3 * _D**2),
                _g * _P * _D > 0,
            ],
        )
    with given(32 * _r * _M <= _mu3 * _D, _mu3 <= _M, _mu <= _M, _mu3 > 0, example=case):
        short = show(32 * _r <= _D, using=[_r * _M * 32 <= _M * _D])
    with given(
        32 * _r * _M <= _mu3 * _D,
        _mu * _r**2 + _mu3 * _rho**2 == _I,
        _r * _c**2 <= 2 * _g * _P * _I,
        _mu3 * _D**2 >= _I,
        64 * _g * _P * _M * _D <= _c**2,
        _mu <= _M,
        _mu3 <= _M,
        example=case,
    ):
        half_i = show(
            2 * _mu * _r**2 <= _I,
            using=[
                _r * (64 * _g * _P * _M * _D) <= _r * _c**2,
                _mu * _r * 2 * _g * _P * _I * 2 <= _I * _c**2,
            ],
        )
    with given(
        2 * _mu * _r**2 <= _I,
        _mu * _r**2 + _mu3 * _rho**2 == _I,
        _r * _c**2 <= 2 * _g * _P * _I,
        _mu3 * _D**2 >= _I,
        64 * _g * _P * _M * _D <= _c**2,
        _mu3 <= _M,
        example=case,
    ):
        second = show(2 * _mu3 * _rho**2 >= _I)
        # r^2 <= (2 g P I / c^2)^2 and I <= 2 mu3 rho^2, and I <= mu3 D^2 is small.
        bound = 32 * _g**2 * _P**2 * _mu3
        little_i = show(
            bound * _I <= _c**4,
            using=[
                bound * _I <= bound * (_mu3 * _D**2),
                32 * _g**2 * _P**2 * _D**2 * _mu3**2 <= 32 * _g**2 * _P**2 * _D**2 * _M**2,
                (64 * _g * _P * _M * _D) ** 2 <= _c**4,
            ],
        )
        squared = show(
            (_r * _c**2) ** 2 <= (2 * _g * _P * _I) ** 2,
            using=[(2 * _g * _P * _I - _r * _c**2) * (2 * _g * _P * _I + _r * _c**2) >= 0],
        )
        four = show(
            4 * _r**2 * _c**4 <= _rho**2 * _c**4,
            using=[
                squared,
                4 * _g**2 * _P**2 * _I * _I <= 4 * _g**2 * _P**2 * _I * (2 * _mu3 * _rho**2),
                _rho**2 * (bound * _I) <= _rho**2 * _c**4,
                second,
                little_i,
            ],
        )
        four = little_i and squared and four
        four = four and show(4 * _r**2 <= _rho**2, using=[(_rho**2 - 4 * _r**2) * _c**4 >= 0])
    with given(
        4 * _r**2 <= _rho**2,
        _mu * speed * _r <= 2 * _g * _P,
        spin <= _mu**2 * _r**2 * speed,
        _r * _c**2 <= 2 * _g * _P * _I,
        _mu3 * _D**2 >= _I,
        64 * _g * _P * _M * _D <= _c**2,
        _mu <= _M,
        _mu3 <= _M,
        example=case,
    ):
        half = show(2 * _r <= _rho, using=[(_rho - 2 * _r) * (_rho + 2 * _r) >= 0])
        little = show(
            4 * spin <= _c**2,
            using=[
                spin <= 2 * _mu * _g * _P * _r,
                8 * _mu * _g * _P * _r * _c**2 <= 16 * _mu * _g**2 * _P**2 * _mu3 * _D**2,
                _mu * _mu3 <= _M**2,
                (64 * _g * _P * _M * _D) ** 2 <= _c**4,
            ],
        )
    return far and small and short and half_i and four and half and little


_factor, _rest = unknown("k", above=0), unknown("z")


@theorem
def a_factor_above_0_can_be_left_out():
    """If k > 0 and k z >= 0, then z >= 0."""
    with given(_factor * _rest >= 0 * _factor * _rest):
        return show(_rest >= 0 * _rest)


@theorem
def a_tight_pair_near_the_third_stays_tight():
    """Let the pair be tight, and rho <= D. Then c = l + mu3 rho x rho' gives
    mu3 rho |rho'| >= |c| - |l| >= c / 2, so V2 = |rho'|^2 >= c^2 / (4 mu3^2 rho^2). The pair's own
    energy is h = E - mu3 V2 / 2 + V3, with V3 <= 2 G m3 m12 / rho as r <= rho / 2. And
    h >= -G m1 m2 / r. So r <= 16 mu3 G m1 m2 rho^2 / c^2 <= rho / 4, and then
    |l|^2 <= mu^2 r^2 |r'|^2 = 2 mu r (G m1 m2 + h r) <= 2 mu r G m1 m2 <= c^2 / 128.
    """
    speed2, h, pull3 = unknown("V2"), unknown("h"), unknown("V3")
    spin2, inner = unknown("|l|^2"), unknown("|r'|^2")
    far, reach = exact(-524289), exact(1) / 10**7
    case = [
        *[*_SMALL, speed2 == 2**23, h == far, pull3 == 0, spin2 == 0],
        inner == 2 * (far * reach + exact("0.25")) / (exact("0.125") * reach),
    ]
    with given(
        4 * _mu3**2 * _rho**2 * speed2 >= _c**2,
        h == -_lost - _mu3 * speed2 / 2 + pull3,
        pull3 * _rho <= 2 * _g * _om,
        h * _r + _g * _pm >= 0,
        64 * _g * _P * _M * _D <= _c**2,
        _rho <= _D,
        _mu3 <= _M,
        _om <= _P,
        _pm <= _P,
        example=case,
    ):
        low = show(
            h * 16 * _mu3 * _rho**2 <= -(_c**2),
            using=[
                16 * _mu3 * _rho * (pull3 * _rho) <= 16 * _mu3 * _rho * (2 * _g * _om),
                32 * _g * _om * _mu3 * _rho <= 32 * _g * _P * _M * _D,
                2 * _mu3 * (4 * _mu3**2 * _rho**2 * speed2) >= 2 * _mu3 * _c**2,
                _mu3 * _rho**2 * _lost >= 0,
            ],
        )
    with given(h * 16 * _mu3 * _rho**2 <= -(_c**2), h * _r + _g * _pm >= 0, example=case):
        tight = show(
            _r * _c**2 <= 16 * _mu3 * _rho**2 * _g * _pm,
            using=[
                _r * (h * 16 * _mu3 * _rho**2) <= -_r * _c**2,
                16 * _mu3 * _rho**2 * (h * _r + _g * _pm) >= 0,
            ],
        )
        below = show(h <= 0, using=[_mu3 * _rho**2 > 0])
    with given(
        _r * _c**2 <= 16 * _mu3 * _rho**2 * _g * _pm,
        64 * _g * _P * _M * _D <= _c**2,
        _rho <= _D,
        _mu3 <= _M,
        _pm <= _P,
        example=case,
    ):
        quarter = show(
            4 * _r <= _rho,
            using=[
                64 * _mu3 * _rho * _g * _pm <= 64 * _M * _D * _g * _P,
                _rho * (64 * _mu3 * _rho * _g * _pm) <= _rho * _c**2,
            ],
        )
    with given(
        h <= 0,
        spin2 <= _mu**2 * _r**2 * inner,
        _mu * inner * _r == 2 * (h * _r + _g * _pm),
        _r * _c**2 <= 16 * _mu3 * _rho**2 * _g * _pm,
        64 * _g * _P * _M * _D <= _c**2,
        _rho <= _D,
        _mu <= _M,
        _mu3 <= _M,
        _pm <= _P,
        example=case,
    ):
        first = show(
            spin2 <= 2 * _mu * _g * _pm * _r,
            using=[
                spin2 <= _mu * _r * (_mu * inner * _r),
                _mu * _r * (-h * _r) >= 0,
            ],
        )
        most = 256 * _g**2 * _D**2
        product = show(
            most * _mu * _mu3 * _pm**2 <= most * _M**2 * _P**2,
            using=[_mu * _mu3 <= _M**2, _pm**2 <= _P**2],
        )
        squared = show(
            (64 * _g * _P * _M * _D) ** 2 <= _c**4,
            using=[_g * _P * _M * _D > 0],
        )
        times = show(
            8 * spin2 * _c**2 <= most * _mu * _mu3 * _pm**2,
            using=[
                first,
                8 * spin2 * _c**2 <= 16 * _mu * _g * _pm * (_r * _c**2),
                16 * _mu * _g * _pm * (_r * _c**2)
                <= 16 * _mu * _g * _pm * (16 * _mu3 * _rho**2 * _g * _pm),
                _rho**2 <= _D**2,
                256 * _g**2 * _mu * _mu3 * _pm**2 * _rho**2 <= most * _mu * _mu3 * _pm**2,
            ],
        )
        under = show(
            8 * spin2 * _c**2 <= _c**4,
            using=[
                times,
                product,
                256 * _g**2 * _D**2 * _M**2 * _P**2 * 16 <= _c**4,
                _c**4 > 0,
            ],
        )
        little = product and squared and times and under
    with given(8 * spin2 * _c**2 <= _c**4, example=case):
        last = a_factor_above_0_can_be_left_out.where(
            [(_factor, _c**2), (_rest, _c**2 - 8 * spin2)]
        )
        little = little and show(8 * spin2 <= _c**2, using=[last])
    return low and tight and below and quarter and first and little


@theorem
def a_tight_pair_bends_the_size_up():
    """r <= D / 4 and D <= G m1 m2 / (-E) give U >= G m1 m2 / r >= 4 (-E). So I'' > 0."""
    stored = unknown("U", above=0)
    case = [*_SMALL, stored == 10**7]
    with given(4 * _r <= _D, _lost * _D <= _g * _pm, stored * _r >= _g * _pm, example=case):
        much = show(
            stored >= 4 * _lost,
            using=[4 * _r * _lost <= _D * _lost, (stored - 4 * _lost) * _r >= 0],
        )
    with given(stored >= 4 * _lost, example=case):
        return much and show(-4 * _lost + 2 * stored > 0)


# --- E3. At the door. ---

_K = unknown("K", above=0)
_low, _high = unknown("sqrt mu3 D", above=0), unknown("sqrt mu3 plus mu D", above=0)


@theorem
def at_the_door_h_is_at_most_this():
    """At rho = D with a tight pair and |rho'| <= K: I'/2 = mu r.r' + mu3 rho rho'. The pair gives
    mu^2 r^2 |r'|^2 <= 2 mu r G m1 m2 <= mu G m1 m2 D / 2 (h < 0, r <= D / 4). So
    (I'/2)^2 <= 2 (mu G m1 m2 D / 2 + mu3^2 D^2 K^2). And sqrt(mu3) D <= R <= sqrt(mu3 + mu) D. So
    H = ((I'/2)^2 + |c|^2) / R + 2 (-E) R <= H*.
    """
    one, two = unknown("mu r dot r'"), unknown("mu3 rho rho'")
    half = unknown("I' over 2")
    rate = unknown("rho'")
    with given(
        half == one + two,
        one**2 <= _mu * _g * _pm * _D / 2,
        two == _mu3 * _D * rate,
        rate <= _K,
        -rate <= _K,
    ):
        second = show(
            two**2 <= (_mu3 * _D * _K) ** 2,
            using=[(_mu3 * _D) ** 2 * (_K - rate) * (_K + rate) >= 0],
        )
    with given(
        half == one + two,
        one**2 <= _mu * _g * _pm * _D / 2,
        two**2 <= (_mu3 * _D * _K) ** 2,
    ):
        both = show(
            half**2 <= _mu * _g * _pm * _D + 2 * (_mu3 * _D * _K) ** 2,
            using=[(one - two) ** 2 >= 0],
        )
    size, c2 = unknown("R", above=0), unknown("|c|^2", above=0)
    square, top = unknown("J2"), unknown("J2 top")
    with given(square >= 0, square <= top, _low <= size, size <= _high):
        h = show(
            (square + c2) / size + 2 * _lost * size <= (top + c2) / _low + 2 * _lost * _high,
            using=[
                (square + c2) / size <= (top + c2) / size,
                (top + c2) / size <= (top + c2) / _low,
                _lost * size <= _lost * _high,
            ],
        )
    return second and both and h


# --- E4. A fast third body goes on. ---

_far, _out, _push = unknown("|rho|"), unknown("s"), unknown("s'")
_reach, _B = unknown("d", above=0), unknown("B", above=0)
_GM = unknown("G M", above=0)


@theorem
def the_radius_bends_in_by_at_most_this():
    """rho'' = -G M ((m1/m12) (x3 - x1) / r13^3 + (m2/m12) (x3 - x2) / r23^3). With r <= rho / 4,
    both r13 and r23 are at least 3 rho / 4, so |rho''| <= G M (16/9) / rho^2 <= 4 G M / rho^2. And
    |rho|'' = rho.rho'' / |rho| + (|rho'|^2 - (|rho|')^2) / |rho| >= -4 G M / |rho|^2.
    """
    one, two = unknown("m1", above=0), unknown("m2", above=0)
    d1, d2 = unknown("r13", above=0), unknown("r23", above=0)
    gm = unknown("G M", above=0)
    with given(4 * d1 >= 3 * _rho, 4 * d2 >= 3 * _rho):
        small = show(
            gm * (one / (one + two) / d1**2 + two / (one + two) / d2**2) <= 4 * gm / _rho**2,
            using=[
                16 * d1**2 >= 9 * _rho**2,
                16 * d2**2 >= 9 * _rho**2,
                1 / d1**2 <= 4 / _rho**2,
                1 / d2**2 <= 4 / _rho**2,
                one / (one + two) / d1**2 <= one / (one + two) * 4 / _rho**2,
                two / (one + two) / d2**2 <= two / (one + two) * 4 / _rho**2,
            ],
        )
    fast, radial, along = unknown("V2"), unknown("s"), unknown("rho dot rho'' over rho")
    with given(fast >= radial**2, along >= -4 * gm / _rho**2):
        bend = show(
            along + (fast - radial**2) / _rho >= -4 * gm / _rho**2,
            using=[(fast - radial**2) / _rho >= 0],
        )
    return small and bend


@theorem
def a_third_that_goes_fast_enough_keeps_going():
    """While |rho|'' >= -4 G M / |rho|^2: if s = |rho|' > 0, s^2 - 8 G M / |rho| >= B and
    |rho| >= D at the start, they stay so for ever. **That the bend holds is what a tight pair
    gives**; join 2 puts the two together.
    """
    with given(_far > 0):
        return lasts(
            [(_far, _out), (_out, _push)],
            always=[_out > 0, _far > 0],
            never_falls=[_out**2 - 8 * _GM / _far >= _B, _far >= _reach],
            throughout=[_push >= -4 * _GM / _far**2],
        )


@theorem
def a_fast_third_keeps_the_pair_tight():
    """With |rho|' >= sqrt(B + 8 G M / rho) and rho >= D, and a tight pair: V2 >= B + 8 G M / rho,
    and V3 <= 2 G m3 m12 / rho, so h = E - mu3 V2 / 2 + V3 <= -mu3 B / 2, as
    mu3 M = m3 m12. So r <= 2 G m1 m2 / (mu3 B) = D / 4 <= rho / 4, and then
    |l|^2 <= 2 mu r G m1 m2 <= c^2 / 128.
    """
    speed2, h, pull3, spin2 = unknown("V2"), unknown("h"), unknown("V3"), unknown("|l|^2")
    case = [
        *[_g == 1, _P == 1, _M == 1, _mu == exact("0.125"), _mu3 == exact("0.125"), _c == 1],
        *[exact(1) / 128 == _D, _rho == exact(1) / 128, _r == exact(1) / 10**4, _lost == 1],
        *[_pm == exact("0.25"), _om == exact("0.125"), _B == 2048],
        *[speed2 == 4096, h == -257, pull3 == 0, spin2 == 0],
    ]
    with given(
        speed2 >= _B + 8 * _g * _M / _rho,
        h == -_lost - _mu3 * speed2 / 2 + pull3,
        pull3 * _rho <= 2 * _g * _om,
        _mu3 * _M == _om,
        example=case,
    ):
        low = show(
            h <= -_mu3 * _B / 2,
            using=[
                pull3 <= 2 * _g * _om / _rho,
                _mu3 * speed2 >= _mu3 * _B + 8 * _g * _om / _rho,
                _g * _om / _rho >= 0,
            ],
        )
    with given(
        h <= -_mu3 * _B / 2,
        h * _r + _g * _pm >= 0,
        _B * _mu3 * _D == 8 * _g * _pm,
        _rho >= _D,
        example=case,
    ):
        tight = show(
            4 * _r <= _D,
            using=[
                _r * h <= -_r * _mu3 * _B / 2,
                _r * _mu3 * _B <= 2 * _g * _pm,
                _r * (_B * _mu3 * _D) <= 2 * _g * _pm * _D,
                _g * _pm > 0,
            ],
        )
        inside = show(4 * _r <= _rho, using=[tight])
    with given(
        4 * _r <= _D,
        64 * _g * _P * _M * _D <= _c**2,
        _mu <= _M,
        _pm <= _P,
        spin2 <= 2 * _mu * _g * _pm * _r,
        example=case,
    ):
        little = show(
            8 * spin2 <= _c**2,
            using=[
                16 * _mu * _g * _pm * _r <= 4 * _mu * _g * _pm * _D,
                4 * _mu * _g * _pm * _D <= 4 * _M * _g * _P * _D,
                _g * _P * _M * _D > 0,
            ],
        )
    return low and tight and inside and little


# --- What was wrong. ---


@theorem
def a_small_size_with_spin_and_energy_below_0():
    """G = 1, three masses 1. A pair at rest at the distance t = 1 / (10^4 n^2), and the third at
    1 / n from its middle, on the line of the pair, moving across at 3 n / 10, seen from the middle.
    Its spin is mu3 D v = (2/3) (1/n) (3 n / 10) = 1/5, for each n >= 1. The energy is below 0: the
    motion is (2/3)(3 n / 10)^2 / 2 = 3 n^2 / 100, and the pair alone stores 10^4 n^2. All three are
    within 2 / n. So no size made of c, G and the masses alone holds them apart.
    """
    n = unknown("n", above=0)
    with given(n >= 1):
        apart, away, across = 1 / (10**4 * n**2), 1 / n, 3 * n / 10
        spin = exact(2) / 3 * away * across
        moving = exact(1) / 2 * exact(2) / 3 * across**2
        near, wide = away - apart / 2, away + apart / 2
        same = show(spin == exact(1) / 5)
        below = show(
            moving - 1 / apart - 1 / near - 1 / wide < 0,
            using=[moving == 3 * n**2 / 100, 1 / apart == 10**4 * n**2, near > 0, wide > 0],
        )
        inside = show(wide <= 2 / n, using=[apart <= away, apart * 10**4 * n**2 == 1])
    return same and below and inside
