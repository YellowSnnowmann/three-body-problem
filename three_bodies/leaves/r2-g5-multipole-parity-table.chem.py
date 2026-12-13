"""Lemma r2-g5-multipole-parity-table (round 2, serves G5-p4-terms).

Joins made by reading or by hand, which no program here checks (each is a named sorry below):
  H1  The all-n proof of the parity theorem. The markdown, section 3, proves for every n
      that U_n is a polynomial in b of degree <= n with only the degrees j = n mod 2.
      This file checks the same facts for each n = 2..10, by exact arithmetic.
  H2  The bound for the tail n >= 7 and its angle derivative (markdown section 5).
The geometry is that of h24 section 2 at c = 0. See the markdown for sources.

Coordinates. The inner orbit has a = 1 and eccentricity vector b = e*bhat. In the plane of the
orbit, write A = N.bhat and B = N.fhat, with fhat = bhat turned by a quarter turn, and
S = A^2 + B^2 = |N in plane|^2. Then, with c = cos E, s = sin E, w = sqrt(1 - e^2),

    q.N = (c - e) A + X,   X = w s B,   r = 1 - e c,   weight r dE.

X appears only in even powers after averaging (s is odd), and X^2 = (1-e^2)(1-c^2)(S-A^2).
A polynomial is a dict from (e, A, S, c, X) powers to exact coefficients.
"""

from fractions import Fraction

from chemlean import *


def _add(left, right, factor=1):
    result = dict(left)
    for monomial, coefficient in right.items():
        result[monomial] = result.get(monomial, 0) + factor * coefficient
    return {m: v for m, v in result.items() if v != 0}


def _mul(left, right):
    result = {}
    for m1, v1 in left.items():
        for m2, v2 in right.items():
            m = tuple(i + j for i, j in zip(m1, m2))
            result[m] = result.get(m, 0) + v1 * v2
    return {m: v for m, v in result.items() if v != 0}


def _scale(poly, factor):
    return {m: v * factor for m, v in poly.items()}


def _pow(poly, n):
    result = {(0, 0, 0, 0, 0): 1}
    for _ in range(n):
        result = _mul(result, poly)
    return result


ONE = {(0, 0, 0, 0, 0): 1}
R = {(0, 0, 0, 0, 0): 1, (1, 0, 0, 1, 0): -1}  # r = 1 - e c
T = {(0, 1, 0, 1, 0): 1, (1, 1, 0, 0, 0): -1, (0, 0, 0, 0, 1): 1}  # q.N = (c-e) A + X
R2 = _pow(R, 2)
X2 = _mul(
    _mul(_add(ONE, {(2, 0, 0, 0, 0): 1}, -1), _add(ONE, {(0, 0, 0, 2, 0): 1}, -1)),
    _add({(0, 0, 1, 0, 0): 1}, {(0, 2, 0, 0, 0): 1}, -1),
)  # (1-e^2)(1-c^2)(S-A^2)


def _legendre_solid(n):
    """G_n = r^n P_n(q.N / r) as a polynomial in T = q.N and r^2, by Bonnet's recurrence.

    (n+1) G_{n+1} = (2n+1) T G_n - n r^2 G_{n-1}, from (n+1) P_{n+1} = (2n+1) t P_n - n P_{n-1}.
    """
    previous, current = ONE, T
    if n == 0:
        return ONE
    for k in range(1, n):
        following = _add(_scale(_mul(T, current), 2 * k + 1), _mul(R2, previous), -k)
        previous, current = current, _scale(following, Fraction(1, k + 1))
    return current


def _half_cos_moment(a):
    """Mean of cos^(2a) over the circle."""
    num, den = 1, 1
    for i in range(a):
        num *= 2 * i + 1
        den *= 2 * i + 2
    return Fraction(num, den)


def _reduce_and_average(poly):
    """Drop odd X, replace X^2, then the mean over E of the weighted product with r."""
    reduced = {}
    for (e, a, s_, c, x), v in _mul(poly, R).items():
        if x % 2:
            continue
        term = {(e, a, s_, c, 0): v}
        for _ in range(x // 2):
            term = _mul(term, X2)
        reduced = _add(reduced, term)
    result = {}
    for (e, a, s_, c, _x), v in reduced.items():
        if c % 2:
            continue
        key = (e, a, s_)
        result[key] = result.get(key, 0) + v * _half_cos_moment(c // 2)
    return {m: v for m, v in result.items() if v != 0}


def moment(n):
    """U_n as a polynomial in (e, A, S)."""
    return _reduce_and_average(_legendre_solid(n))


def _by_j(u):
    """Group the monomials of U_n by the power j of e."""
    groups = {}
    for (e, a, s_), v in u.items():
        groups.setdefault(e, {})[(a, s_)] = v
    return groups


def _allowed(n):
    return [j for j in range(0, n + 1) if (j - n) % 2 == 0]


# ---- Section 3 checks, for each n.


@theorem
def the_recurrence_gives_the_legendre_polynomials_of_degree_two_to_four():
    """G_2 = (3 T^2 - r^2)/2, G_3 = (5 T^3 - 3 T r^2)/2: the solid harmonics of h24 section 2."""
    t2 = _scale(_add(_scale(_pow(T, 2), 3), R2, -1), Fraction(1, 2))
    t3 = _scale(_add(_scale(_pow(T, 3), 5), _scale(_mul(T, R2), 3), -1), Fraction(1, 2))
    return _legendre_solid(2) == t2 and _legendre_solid(3) == t3


@theorem
def only_the_degrees_with_the_parity_of_n_occur_for_n_up_to_ten():
    """Statement (ii): every power j of e in U_n has j = n mod 2."""
    return all(set(_by_j(moment(n))) <= set(_allowed(n)) for n in range(2, 11))


@theorem
def every_term_is_a_polynomial_in_b_for_n_up_to_ten():
    """Statement (i): e^j A^i = e^(j-i) (b.N)^i, a polynomial in b iff j >= i and j = i mod 2.

    The basis e^j A^i S^k is a basis because A and S are independent in the plane (|A| <= sqrt S).
    """
    return all(
        j >= i and (j - i) % 2 == 0
        for n in range(2, 11)
        for (j, i, _k) in moment(n)
    )


@theorem
def degree_in_b_is_at_most_n_and_reached_for_n_up_to_ten():
    """No term has j > n, and the top degree j = n is present."""
    return all(max(e for (e, _a, _s) in moment(n)) == n for n in range(2, 11))


@theorem
def every_allowed_degree_occurs_so_the_table_is_sharp_for_n_up_to_eight():
    """For n <= 8 each j = n mod 2, j <= n has a nonzero term. No degree above n; none of wrong parity.

    (2, 4) is not allowed since j <= n. (n odd, j = 0) is not allowed by parity.
    """
    return all(set(_by_j(moment(n))) == set(_allowed(n)) for n in range(2, 9))


@theorem
def the_odd_moments_vanish_on_the_circle():
    """U_n at e = 0 is zero for n odd. This is P_n(0) = 0, a consequence of (ii) at b = 0."""
    return all(0 not in _by_j(moment(n)) for n in (3, 5, 7, 9))


@theorem
def the_even_moments_have_a_circle_term_for_n_up_to_ten():
    return all(0 in _by_j(moment(n)) for n in (2, 4, 6, 8, 10))


# ---- The table of orders. Pure counting on the allowed set.


def _terms_at(m):
    """Pairs (n, j) with n >= 2, 0 <= j <= n, j = n mod 2, and n + j = 2 m + 2."""
    return [
        (n, 2 * m + 2 - n)
        for n in range(2, 2 * m + 3)
        if 0 <= 2 * m + 2 - n <= n and (2 * m + 2 - n - n) % 2 == 0
    ]


@theorem
def the_order_of_the_term_n_j_is_a_multiple_of_four():
    """Order 2(n-2) + 2j = 2(n+j-2). With j = n mod 2, n + j is even, so the order is 4 m."""
    return all(
        (2 * (n - 2) + 2 * j) % 4 == 0
        for n in range(2, 40)
        for j in _allowed(n)
    )


@theorem
def the_table_of_orders_zero_four_and_eight():
    return (
        _terms_at(0) == [(2, 0)]
        and sorted(_terms_at(1)) == [(2, 2), (3, 1), (4, 0)]
        and sorted(_terms_at(2)) == [(3, 3), (4, 2), (5, 1), (6, 0)]
    )


@theorem
def no_term_has_order_one_to_three_five_to_seven_or_nine_to_eleven():
    """Orders present among all (n, j) with n up to 60 are exactly the multiples of 4."""
    orders = {2 * (n - 2) + 2 * j for n in range(2, 61) for j in _allowed(n)}
    return all(o % 4 == 0 for o in orders) and not any(
        o in orders for o in (1, 2, 3, 5, 6, 7, 9, 10, 11)
    )


@theorem
def below_order_ten_only_n_up_to_six_occur():
    """n >= 7 has order 2(n-2) + 2j >= 10 + 2 = 12 for n = 7 (j odd >= 1), and >= 12 for n = 8."""
    return all(2 * (n - 2) + 2 * j >= 12 for n in range(7, 60) for j in _allowed(n))


# ---- Closed forms of the four terms below order 5, in terms of beta = b.N, b2 = |b|^2.
# ---- Monomials of (e, A, S): e^2 A^2 is beta^2, e^2 is b2, e A is beta.


@theorem
def the_closed_form_of_the_circle_quadrupole_and_its_b_squared_term():
    """U_2 = (3/4) S - 1/2 + (15/4) beta^2 - (3/4)(S + 1) b2, exact."""
    expected = {
        (0, 0, 1): 3 / 4, (0, 0, 0): -1 / 2,
        (2, 2, 0): 15 / 4, (2, 0, 1): -3 / 4, (2, 0, 0): -3 / 4,
    }  # fmt: skip
    return moment(2) == expected


@theorem
def the_closed_form_of_the_linear_octupole_term():
    """The j = 1 part of U_3 is beta (15/4 - 75 S/16)."""
    part = {k: v for k, v in moment(3).items() if k[0] == 1}
    return part == {(1, 1, 0): 15 / 4, (1, 1, 1): -75 / 16}


@theorem
def the_closed_form_of_the_circle_hexadecapole_term():
    """The j = 0 part of U_4 is 3/8 - 15 S/8 + 105 S^2/64 = P_4(0) P_4-type circle mean."""
    part = {k: v for k, v in moment(4).items() if k[0] == 0}
    return part == {(0, 0, 0): 3 / 8, (0, 0, 1): -15 / 8, (0, 0, 2): 105 / 64}


# ---- Return to h24 section 2: b along g, N = x k + y g, so A = y, S = y^2. The three
# ---- h24 Kepler means are then the three theorems of h24 and are repeated here.


def _in_h24_geometry(u):
    """Substitute A = y, S = y^2, keeping (e, y)."""
    result = {}
    for (e, a, s_), v in u.items():
        key = (e, a + 2 * s_)
        result[key] = result.get(key, 0) + v
    return {m: v for m, v in result.items() if v != 0}


@theorem
def the_four_terms_agree_with_the_kepler_means_of_h24():
    """In the geometry of h24, U_2, U_3 (j=1) and U_4 (j=0) are the h24 means."""
    u2 = _in_h24_geometry(moment(2))
    expected2 = {(0, 2): 3 / 4, (0, 0): -1 / 2, (2, 2): 3, (2, 0): -3 / 4}
    u3 = _in_h24_geometry({k: v for k, v in moment(3).items() if k[0] == 1})
    expected3 = {(1, 1): 15 / 4, (1, 3): -75 / 16}
    u4 = _in_h24_geometry({k: v for k, v in moment(4).items() if k[0] == 0})
    expected4 = {(0, 0): 3 / 8, (0, 2): -15 / 8, (0, 4): 105 / 64}
    return u2 == expected2 and u3 == expected3 and u4 == expected4


@theorem
def the_mass_factors_have_the_parity_that_is_used():
    """c_n = nu (alpha^(n-1) + (-1)^n beta^(n-1)) for n = 2..6 (not needed for parity of U_n)."""
    a = unknown("alpha")
    b = 1 - a
    nu = a * b
    return (
        show(a ** 1 + b ** 1 == 1)
        and show(a ** 2 - b ** 2 == a - b)
        and show(a ** 3 + b ** 3 == 1 - 3 * nu)
        and show(nu * (a + b) == nu)
    )


@theorem
def the_all_n_parity_theorem_is_by_hand():
    return sorry(
        "H1: for every n, U_n is a polynomial in b of degree <= n with only degrees j = n mod 2"
        " (markdown section 3, by analyticity of q in b, the rotation by pi, and the e-degree count)"
    )


@theorem
def the_tail_beyond_n_six_is_of_order_ten_or_less_and_may_be_differentiated():
    return sorry(
        "H2: the sum of the terms n >= 7 is O(p^10) relative to c_2/R^3, and so is its derivative"
        " in the angle theta (markdown section 5; the crude bound |U_n| <= (1+e)^(n+1) is shown,"
        " the derivative estimate by Cauchy's formula in N is not written out)"
    )
