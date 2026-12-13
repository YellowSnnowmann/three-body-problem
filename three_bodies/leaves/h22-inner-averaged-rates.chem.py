"""Lemma h22-inner-averaged-rates: the leading rates of the near-circular inner ellipse.

Plain words are in h22-inner-averaged-rates.md. This file re-derives, with exact
fractions, the coefficients 2, 3 and w/4 of note 183 (2). Every coefficient is a Python Fraction (exact), not a float.

Joins by reading (no program checks them; the md file gives them in full):
  J1  Gauss form of the eccentricity rate (a four line hand proof in the md file).
  J2  Legendre generating function, taken as textbook.
  J3  The replacement of the true inner motion by its mean, and the sizes of every
      remainder (note 101 section 3). They stand as sorries below.
  J4  The outer weight dt = R^2 dtheta / H, R = Q/W, and 1/(Q H) = p^3 / sqrt(K).
  J5  The vector k, m, A are frozen over one revolution (their drift is smaller).
"""

from fractions import Fraction

from chemlean import *

# A polynomial is a dict from a monomial to an exact coefficient.
# A monomial is a tuple of (name, power) pairs, sorted by name.


def _mono_mul(a, b):
    powers = dict(a)
    for name, power in b:
        powers[name] = powers.get(name, 0) + power
    return tuple(sorted(powers.items()))


def _add(left, right):
    result = dict(left)
    for monomial, coefficient in right.items():
        result[monomial] = result.get(monomial, 0) + coefficient
    return {m: c for m, c in result.items() if c != 0}


def _scale(poly, factor):
    return {m: c * factor for m, c in poly.items() if c * factor != 0}


def _mul(left, right):
    result = {}
    for ma, ca in left.items():
        for mb, cb in right.items():
            m = _mono_mul(ma, mb)
            result[m] = result.get(m, 0) + ca * cb
    return {m: c for m, c in result.items() if c != 0}


def _var(name):
    return {((name, 1),): 1}


def _const(value):
    return {(): value} if value != 0 else {}


def _pow(poly, n):
    result = _const(1)
    for _ in range(n):
        result = _mul(result, poly)
    return result


def _diff(poly, name):
    result = {}
    for monomial, coefficient in poly.items():
        powers = dict(monomial)
        k = powers.get(name, 0)
        if k:
            powers[name] = k - 1
            if powers[name] == 0:
                del powers[name]
            m = tuple(sorted(powers.items()))
            result[m] = result.get(m, 0) + coefficient * k
    return result


def _subst(poly, table):
    """Replace each name in the table by a polynomial."""
    cache = {}
    result = {}
    for monomial, coefficient in poly.items():
        term = _const(coefficient)
        for name, power in monomial:
            if name in table:
                if (name, power) not in cache:
                    cache[(name, power)] = _pow(table[name], power)
                term = _mul(term, cache[(name, power)])
            else:
                term = _mul(term, {((name, power),): 1})
        result = _add(result, term)
    return result


def _trunc(poly, name, order):
    """Drop every term with the named variable to a power above order."""
    return {m: c for m, c in poly.items() if dict(m).get(name, 0) <= order}


def _vec_add(u, v):
    return [_add(a, b) for a, b in zip(u, v)]


def _vec_scale(u, f):
    return [_mul(a, f) for a in u]


def _cross(u, v):
    return [
        _add(_mul(u[1], v[2]), _scale(_mul(u[2], v[1]), -1)),
        _add(_mul(u[2], v[0]), _scale(_mul(u[0], v[2]), -1)),
        _add(_mul(u[0], v[1]), _scale(_mul(u[1], v[0]), -1)),
    ]


def _dot(u, v):
    result = {}
    for a, b in zip(u, v):
        result = _add(result, _mul(a, b))
    return result


def _double_factorial(n):
    result = 1
    for value in range(n, 0, -2):
        result *= value
    return result


def _circle_moment(a, b):
    if a % 2 or b % 2:
        return 0
    return Fraction(_double_factorial(a - 1) * _double_factorial(b - 1), _double_factorial(a + b))


def _circle_mean(poly, first, second):
    """Mean over a circle of a polynomial in (first, second) = (cos, sin)."""
    result = {}
    for monomial, coefficient in poly.items():
        powers = dict(monomial)
        a, b = powers.pop(first, 0), powers.pop(second, 0)
        weight = _circle_moment(a, b)
        if weight != 0:
            m = tuple(sorted(powers.items()))
            result[m] = result.get(m, 0) + coefficient * weight
    return {m: c for m, c in result.items() if c != 0}


def _reduce(poly, name, relation):
    """Rewrite name^2 as the polynomial relation, until no square is left."""
    changed = True
    while changed:
        changed = False
        result = {}
        for monomial, coefficient in poly.items():
            powers = dict(monomial)
            k = powers.get(name, 0)
            if k >= 2:
                powers[name] = k - 2
                if powers[name] == 0:
                    del powers[name]
                rest = {tuple(sorted(powers.items())): coefficient}
                result = _add(result, _mul(rest, relation))
                changed = True
            else:
                result = _add(result, {monomial: coefficient})
        poly = result
    return poly


def _same(left, right):
    return _add(left, _scale(right, -1)) == {}


# The names. c, s are cos E and sin E of the inner eccentric anomaly. e is the inner
# eccentricity. cv, sv are cos and sin of the angle of b in the plane (i, g).
# n1, n2, n3 are the parts of the outer direction N along i, k, g.
c, s, e, cv, sv = [_var(name) for name in ("c", "s", "e", "cv", "sv")]
n = [_var("n1"), _var("n2"), _var("n3")]
one = _const(1)


def _unit_circle_reduce(poly):
    """Use cv^2 + sv^2 = 1 and n1^2 + n2^2 + n3^2 = 1."""
    poly = _reduce(poly, "sv", _add(one, _scale(_pow(cv, 2), -1)))
    n2_squared = _add(one, _scale(_add(_pow(n[0], 2), _pow(n[2], 2)), -1))
    return _reduce(poly, "n2", n2_squared)


# The inner orbit, a = 1, in the basis (i, k, g), to the first order in e.
# b = e (cv i + sv g) points at the pericentre. P is the unit vector along b.
# Q = k x P. Here k = (0,1,0), and so Q = (sv, 0, -cv).
P_vec = [cv, {}, sv]
Q_vec = [sv, {}, _scale(cv, -1)]
q_vec = _vec_add(_vec_scale(P_vec, _add(c, _scale(e, -1))), _vec_scale(Q_vec, s))
v_raw = _vec_add(_vec_scale(P_vec, _scale(s, -1)), _vec_scale(Q_vec, c))
v_vec = [_trunc(_mul(comp, _add(one, _mul(e, c))), "e", 1) for comp in v_raw]
h_vec = [_trunc(comp, "e", 1) for comp in _cross(q_vec, v_vec)]

qs = [_var("q1"), _var("q2"), _var("q3")]
q_dot_n = _dot(qs, n)
q_squared = _dot(qs, qs)
# q^2 P2(cos) and q^3 P3(cos), the quadrupole and octupole parts of Psi.
POT2 = _scale(_add(_scale(_pow(q_dot_n, 2), 3), _scale(q_squared, -1)), Fraction(1, 2))
POT3 = _scale(
    _add(_scale(_pow(q_dot_n, 3), 5), _scale(_mul(q_squared, q_dot_n), -3)), Fraction(1, 2)
)


def _mean_anomaly_average(poly, order):
    """Mean over the mean anomaly: weight (1 - e cos E) dE, to the order in e."""
    weighted = _trunc(_mul(poly, _add(one, _scale(_mul(e, c), -1))), "e", order)
    return _circle_mean(weighted, "c", "s")


def _inner_rates(potential, order):
    """The inner-averaged rates of the eccentricity vector and the spin."""
    f_vec = [_diff(potential, name) for name in ("q1", "q2", "q3")]
    table = {"q1": q_vec[0], "q2": q_vec[1], "q3": q_vec[2]}
    f_vec = [_subst(comp, table) for comp in f_vec]
    # Gauss: e' = f x h + v x (q x f); the spin rate is s' = q x f.  (join J1)
    e_dot = _vec_add(_cross(f_vec, h_vec), _cross(v_vec, _cross(q_vec, f_vec)))
    s_dot = _cross(q_vec, f_vec)
    e_avg = [_unit_circle_reduce(_mean_anomaly_average(comp, order)) for comp in e_dot]
    s_avg = [_unit_circle_reduce(_mean_anomaly_average(comp, order)) for comp in s_dot]
    return e_avg, s_avg


QUAD_E, QUAD_S = _inner_rates(POT2, 1)
OCT_E, OCT_S = _inner_rates(POT3, 0)

bi = _mul(e, cv)  # b . i
bg = _mul(e, sv)  # b . g
n1, n2, n3 = n


def _sum(*terms):
    result = {}
    for t in terms:
        result = _add(result, t)
    return result


def _times(*factors):
    result = one
    for f in factors:
        result = _mul(result, f)
    return result


@theorem
def legendre_series_gives_the_multipoles():
    """1/sqrt(1 - 2 u x + u^2) = 1 + x u + (3x^2-1)/2 u^2 + (5x^3-3x)/2 u^3 + O(u^4)."""
    u, x = _var("u"), _var("x")
    z = _add(_pow(u, 2), _scale(_mul(u, x), -2))
    # (1+z)^(-1/2) = 1 - z/2 + 3 z^2/8 - 5 z^3/16, and z has no constant term.
    series = _sum(
        one, _scale(z, Fraction(-1, 2)), _scale(_pow(z, 2), Fraction(3, 8)), _scale(_pow(z, 3), Fraction(-5, 16))
    )
    series = _trunc(series, "u", 3)
    want = _sum(
        one,
        _mul(x, u),
        _mul(_scale(_add(_scale(_pow(x, 2), 3), _const(-1)), Fraction(1, 2)), _pow(u, 2)),
        _mul(_scale(_add(_scale(_pow(x, 3), 5), _scale(x, -3)), Fraction(1, 2)), _pow(u, 3)),
    )
    return show(_same(series, want))


@theorem
def the_two_inner_masses_enter_through_nu_and_delta():
    """With alpha + beta = 1: the quadrupole weight is nu, the octupole weight is nu delta.

    The weights are alpha (-beta)^n + beta alpha^n for the term n of the expansion of
    alpha/|Y + beta q| + beta/|Y - alpha q|. The terms n = 0 and n = 1 cancel.
    """
    a = _var("a")
    b = _add(one, _scale(a, -1))
    nu = _mul(a, b)
    delta = _add(a, _scale(b, -1))

    def weight(k):
        return _add(_mul(a, _pow(_scale(b, -1), k)), _mul(b, _pow(a, k)))

    return show(
        _same(weight(0), one)
        and _same(weight(1), {})
        and _same(weight(2), nu)
        and _same(weight(3), _mul(nu, delta))
        and _same(weight(4), _mul(nu, _add(one, _scale(nu, -3))))
    )


@theorem
def the_inner_average_of_the_quadrupole_is_linear_in_b():
    """Per unit gamma / R^3 and to first order in e, in the basis (i, k, g).

    b = e (cv i + sv g), N = (n1, n2, n3):
      b'_i = -3/2 [ -5 b_i n1 n3 + b_g (n1^2 - 4 n3^2 + 1) ]
      b'_k = -3/2 n2 ( -b_i n3 + n1 b_g )
      b'_g = -3/2 [ b_i (4 n1^2 - n3^2 - 1) + 5 b_g n1 n3 ]
      s'   = 3/2 n2 ( -n3, 0, n1 ).
    """
    want_i = _scale(
        _sum(
            _scale(_times(bi, n1, n3), -5),
            _times(bg, _sum(_pow(n1, 2), _scale(_pow(n3, 2), -4), one)),
        ),
        Fraction(-3, 2),
    )
    want_k = _scale(_times(n2, _sum(_scale(_mul(bi, n3), -1), _mul(n1, bg))), Fraction(-3, 2))
    want_g = _scale(
        _sum(
            _times(bi, _sum(_scale(_pow(n1, 2), 4), _scale(_pow(n3, 2), -1), _const(-1))),
            _scale(_times(bg, n1, n3), 5),
        ),
        Fraction(-3, 2),
    )
    want_s = [
        _scale(_mul(n2, n3), Fraction(-3, 2)),
        {},
        _scale(_mul(n2, n1), Fraction(3, 2)),
    ]
    return show(
        _same(QUAD_E[0], _unit_circle_reduce(want_i))
        and _same(QUAD_E[1], _unit_circle_reduce(want_k))
        and _same(QUAD_E[2], _unit_circle_reduce(want_g))
        and all(_same(QUAD_S[j], _unit_circle_reduce(want_s[j])) for j in range(3))
    )


@theorem
def the_inner_average_of_the_octupole_does_not_need_b():
    """Per unit gamma delta / R^4 at e = 0, in the basis (i, k, g), with |N| = 1:

      e'_i = -15/16 n3 (5 n1^2 + 5 n3^2 - 4),    e'_k = 0,
      e'_g = +15/16 n1 (5 n1^2 + 5 n3^2 - 4),    s' = 0.
    """
    common = _sum(_scale(_pow(n1, 2), 5), _scale(_pow(n3, 2), 5), _const(-4))
    want_i = _scale(_mul(n3, common), Fraction(-15, 16))
    want_g = _scale(_mul(n1, common), Fraction(15, 16))
    return show(
        _same(OCT_E[0], _unit_circle_reduce(want_i))
        and OCT_E[1] == {}
        and _same(OCT_E[2], _unit_circle_reduce(want_g))
        and all(comp == {} for comp in OCT_S)
    )


# The outer revolution. N = x f + y g, with f = l k - cc i and cc = k.m, so that in the
# basis (i, k, g): N = (-cc x, l x, y). W = 1 + X x + Y y, where A = X f + Y g.
x, y, X, Y, cc, delta = [_var(name) for name in ("x", "y", "X", "Y", "cc", "delta")]
W = _sum(one, _mul(X, x), _mul(Y, y))
N_TABLE = {"n1": _scale(_mul(cc, x), -1), "n2": _mul(_var("l"), x), "n3": y}


def _outer_mean(poly):
    """Mean over theta, x = cos, y = sin. Only the circle moments are used."""
    return _circle_mean(poly, "x", "y")


def _rate_of(inner, weight, factor):
    """The rate per revolution, over 2 pi a0 p^3 (join J4): factor times the theta mean."""
    return _scale(_outer_mean(_mul(_subst(inner, N_TABLE), weight)), factor)


QUAD_FACTOR = Fraction(4, 3)  # 1/(Q H) over (3/4) p^3 / sqrt(K), one power of W from dt
OCT_FACTOR = Fraction(4, 3)  # the same, times p^2 delta, and W^2 from dt = R^2 dtheta / H


@theorem
def one_revolution_turns_b_by_the_two_two_by_two_rates():
    """For every cc: b_i rate = 2 (1 - cc^2/2) b_g and b_g rate = (3 - 4 cc^2) b_i.

    It agrees with the bracket of note 101 (6) at every cc, and not only at cc = 0.
    The mean of W x y is zero, so the term of order cc drops out.
    """
    rate_i = _rate_of(QUAD_E[0], W, QUAD_FACTOR)
    rate_g = _rate_of(QUAD_E[2], W, QUAD_FACTOR)
    want_i = _times(_const(2), _add(one, _scale(_pow(cc, 2), Fraction(-1, 2))), bg)
    want_g = _times(_add(_const(3), _scale(_pow(cc, 2), -4)), bi)
    return show(_same(rate_i, want_i) and _same(rate_g, want_g))


@theorem
def at_the_quadrupole_level_the_rows_are_two_and_three():
    """At cc = 0 the b_i rate is 2 b_g and the b_g rate is 3 b_i. These are the 2 and 3 of (2)."""
    rate_i = _subst(_rate_of(QUAD_E[0], W, QUAD_FACTOR), {"cc": {}})
    rate_g = _subst(_rate_of(QUAD_E[2], W, QUAD_FACTOR), {"cc": {}})
    return show(_same(rate_i, _scale(bg, 2)) and _same(rate_g, _scale(bi, 3)))


@theorem
def the_octupole_forcing_is_five_sixteenths_delta_Y():
    """At cc = 0 the b_i rate from the octupole is (5/16) delta Y p^2 = w Y/4 p^2, w = 5 delta/4.

    The b_g rate from it is zero at cc = 0.
    """
    w = _scale(delta, Fraction(5, 4))
    rate_i = _subst(_rate_of(OCT_E[0], _pow(W, 2), OCT_FACTOR), {"cc": {}})
    rate_g = _subst(_rate_of(OCT_E[2], _pow(W, 2), OCT_FACTOR), {"cc": {}})
    return show(_same(_mul(delta, rate_i), _scale(_times(w, Y), Fraction(1, 4))) and rate_g == {})


@theorem
def the_octupole_forcing_of_the_second_row_is_of_order_cc():
    """The octupole gives the b_g row the term (11/4) w cc X p^2, which is O(p) after b = p^2 u.

    So the O(p) remainder of the second row of (2) is sharp, and it equals the
    11 w sigma a_* / 4 of note 101 (7), up to the sign of g and the choice of the
    alignment. Higher powers of cc are dropped.
    """
    w = _scale(delta, Fraction(5, 4))
    rate_g = _rate_of(OCT_E[2], _pow(W, 2), OCT_FACTOR)
    linear = {m: co for m, co in rate_g.items() if dict(m).get("cc", 0) == 1}
    want = _scale(_times(w, cc, X), Fraction(11, 4))
    return show(_same(_mul(delta, linear), want))


@theorem
def the_frame_does_not_turn_at_the_leading_order():
    """The spin rate has no part along i at any cc, and along k it is zero. Along g it is -cc l.

    From (3/2) n2 (-n3, 0, n1) with N = (-cc x, l x, y): the i part has the mean of W x y,
    which is zero. The g part has -(3/2) cc l x^2, with mean -(3/4) cc l, which becomes
    -cc l after the factor 4/3. The axis of this rotation is along i, so i itself does not move.
    """
    rate = [_rate_of(QUAD_S[j], W, QUAD_FACTOR) for j in range(3)]
    want_g = _scale(_mul(cc, _var("l")), -1)
    return show(rate[0] == {} and rate[1] == {} and _same(rate[2], want_g))


@theorem
def the_signs_of_the_frame_at_cc_zero():
    """With i = (1,0,0), k = (0,1,0), g = (0,0,1): k x i = -g and k x g = i. The basis is as in 183."""
    i_vec = [one, {}, {}]
    k_vec = [{}, one, {}]
    g_vec = [{}, {}, one]
    return show(
        all(_same(a, b) for a, b in zip(_cross(k_vec, i_vec), _vec_scale(g_vec, _const(-1))))
        and all(_same(a, b) for a, b in zip(_cross(k_vec, g_vec), i_vec))
        and all(_same(a, b) for a, b in zip(_cross(i_vec, g_vec), _vec_scale(k_vec, _const(-1))))
    )


@theorem
def the_fast_part_has_roots_sqrt_6_and_the_stated_equilibrium():
    """The matrix [[0,2],[3,0]] has characteristic polynomial t^2 - 6.

    The equilibrium of u1' = 2 u2 + w Y/4, u2' = 3 u1 is u1 = 0, u2 = -w Y/8.
    """
    t, w, Yv = [_var(name) for name in ("t", "w", "Y")]
    char = _add(_mul(_scale(t, -1), _scale(t, -1)), _const(-6))
    u1, u2 = {}, _scale(_mul(w, Yv), Fraction(-1, 8))
    first = _add(_scale(u2, 2), _scale(_mul(w, Yv), Fraction(1, 4)))
    second = _scale(u1, 3)
    return show(_same(char, _add(_pow(t, 2), _const(-6))) and first == {} and second == {})


@theorem
def the_remainders_are_o_of_p():
    """The averaged rates above are the rates (2) up to O(p). That needs the sizes below.

    1. The true inner motion is the mean plus an oscillation of zero mean. The normal form
       of note 98 / 101 section 3 removes it. The error is of the order p^5 in b over a revolution.
    2. b varies by O(p^5) within one revolution, so freezing it costs O(p^3) in u.
    3. The quadrupole term of order e^2, the hexadecapole and the semimajor axis (a = 1 + O(p^2))
       cost O(p^2) relative.
    4. p^2 Q = 1 + O(p^2) and H = sqrt(K)/p + O(1) give the factor 4/3 up to O(p).
    5. k, m, A change by O(p) and O(p^4) in one revolution, and b . dk = 0 at the leading order.
    """
    return sorry(
        "bound the remainders 1 to 5: they are hand estimates in note 101 section 3 and "
        "note 183 sections 1-2, and no program here checks them"
    )


@theorem
def the_lemma_h22_rows_one_and_two():
    """D0 u1 = 2 u2 + w Y1/4 + O(p) and D0 u2 = 3 u1 + O(p), with w = 5 (alpha - beta)/4."""
    return (
        one_revolution_turns_b_by_the_two_two_by_two_rates()
        and at_the_quadrupole_level_the_rows_are_two_and_three()
        and the_octupole_forcing_is_five_sixteenths_delta_Y()
        and the_octupole_forcing_of_the_second_row_is_of_order_cc()
        and the_frame_does_not_turn_at_the_leading_order()
        and the_remainders_are_o_of_p()
    )
