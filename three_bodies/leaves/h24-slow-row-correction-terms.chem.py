"""Lemma h24-slow-row-correction-terms: the three p^4 terms of note 183 section 4.

Joins made by reading, not checked here (see the top of the markdown file):
the torque is the circle derivative of the averaged potential, the potential
of the outer body is the Legendre series about the pair centre, and nothing
else enters D0 C at relative order p^4 (the sorry at the end). No outside
source is used.
"""

from chemlean import *

# ---- Kepler averages. Monomials (e, y, c) with c = cos E, a = 1, orbit
# ---- plane (m, g), pericentre along g, N = x k + y g, so q.N = y (c - e)
# ---- and |q| = r = 1 - e c exactly. The time weight is r dE.


def _add(left, right):
    result = dict(left)
    for monomial, coefficient in right.items():
        result[monomial] = result.get(monomial, 0) + coefficient
    return {m: v for m, v in result.items() if v != 0}


def _scale(poly, factor):
    return {m: v * factor for m, v in poly.items()}


def _mul(left, right):
    result = {}
    for m1, v1 in left.items():
        for m2, v2 in right.items():
            m = tuple(i + j for i, j in zip(m1, m2))
            result[m] = result.get(m, 0) + v1 * v2
    return {m: v for m, v in result.items() if v != 0}


def _pow(poly, n):
    result = {(0, 0, 0): 1}
    for _ in range(n):
        result = _mul(result, poly)
    return result


ONE = {(0, 0, 0): 1}
R = {(0, 0, 0): 1, (1, 0, 1): -1}  # r = 1 - e c
QN = _mul({(0, 1, 0): 1}, {(0, 0, 1): 1, (1, 0, 0): -1})  # y (c - e)
S2 = {(0, 0, 0): 1, (0, 0, 2): -1}  # sin^2 E = 1 - c^2


def _binom_half(a):
    """Mean of cos^(2a) over the circle."""
    num, den = 1, 1
    for i in range(a):
        num *= 2 * i + 1
        den *= 2 * i + 2
    return num / den


def _kepler_mean(poly):
    """Average over mean anomaly: weight r, then mean over E."""
    result = {}
    for (e, y, c), v in _mul(poly, R).items():
        if c % 2:
            continue
        result[(e, y, 0)] = result.get((e, y, 0), 0) + v * _binom_half(c // 2)
    return {m: v for m, v in result.items() if v != 0}


def _dict(*terms):
    """Build a polynomial in (e, y) from (e power, y power, coefficient)."""
    result = {}
    for e, y, v in terms:
        result[(e, y, 0)] = result.get((e, y, 0), 0) + v
    return result


# q^n P_n(q.N/|q|) as polynomials in qN and r (n - k even).
Q2 = _scale(_add(_scale(_pow(QN, 2), 3), _scale(_pow(R, 2), -1)), 1 / 2)
Q3 = _scale(_add(_scale(_pow(QN, 3), 5), _scale(_mul(QN, _pow(R, 2)), -3)), 1 / 2)
Q4 = _scale(
    _add(
        _add(_scale(_pow(QN, 4), 35), _scale(_mul(_pow(QN, 2), _pow(R, 2)), -30)),
        _scale(_pow(R, 4), 3),
    ),
    1 / 8,
)


@theorem
def the_kepler_mean_of_the_second_moment_is_exact():
    """3y^2/4 - 1/2 + e^2 (3y^2 - 3/4) with no further powers of e."""
    expected = _dict((0, 2, 3 / 4), (0, 0, -1 / 2), (2, 2, 3), (2, 0, -3 / 4))
    return _kepler_mean(Q2) == expected


@theorem
def the_kepler_mean_of_the_third_moment_is_exact():
    """Linear part (15/4) e y - (75/16) e y^3; the rest begins at e^3."""
    expected = _dict((1, 1, 15 / 4), (1, 3, -75 / 16), (3, 1, 45 / 16), (3, 3, -25 / 4))
    return _kepler_mean(Q3) == expected


@theorem
def the_kepler_mean_of_the_fourth_moment_is_exact():
    """Circle part 3/8 - 15y^2/8 + 105y^4/64; e^2 and e^4 parts follow."""
    expected = _dict(
        (0, 0, 3 / 8), (0, 2, -15 / 8), (0, 4, 105 / 64),
        (2, 0, 15 / 8), (2, 2, -615 / 32), (2, 4, 315 / 16),
        (4, 0, 45 / 64), (4, 2, -135 / 16), (4, 4, 105 / 8),
    )  # fmt: skip
    return _kepler_mean(Q4) == expected


@theorem
def the_second_moment_for_pericentre_out_of_the_outer_plane_is_exact():
    """With b along m: q.N = y sqrt(1-e^2) sin E, so (q.N)^2 = y^2 (1-e^2) sin^2 E."""
    qn2 = _mul(_dict((0, 2, 1), (2, 2, -1)), S2)
    q2 = _scale(_add(_scale(qn2, 3), _scale(_pow(R, 2), -1)), 1 / 2)
    expected = _dict((0, 2, 3 / 4), (0, 0, -1 / 2), (2, 2, -3 / 4), (2, 0, -3 / 4))
    return _kepler_mean(q2) == expected


# ---- Normalise by the circular quadrupole 3 y^2 / 4 (so the circle gives y^2),
# ---- multiply by the mass ratio c_n / c_2, and compare with the lemma.


def _xy_circle_derivative(poly):
    """d/dtheta on polynomials in (x, y): x' = -y, y' = x."""
    result = {}
    for (a, b), v in poly.items():
        if a:
            result[(a - 1, b + 1)] = result.get((a - 1, b + 1), 0) - a * v
        if b:
            result[(a + 1, b - 1)] = result.get((a + 1, b - 1), 0) + b * v
    return result


def _xy_add(left, right):
    result = dict(left)
    for m, v in right.items():
        result[m] = result.get(m, 0) + v
    return result


def _xy_scale(poly, f):
    return {m: v * f for m, v in poly.items()}


def _xy_mul(left, right):
    result = {}
    for (a, b), v in left.items():
        for (c, d), u in right.items():
            result[(a + c, b + d)] = result.get((a + c, b + d), 0) + v * u
    return result


def _double_factorial(n):
    result = 1
    for k in range(n, 0, -2):
        result *= k
    return result


def _xy_mean(poly):
    total = 0
    for (a, b), v in poly.items():
        if a % 2 == 0 and b % 2 == 0:
            total = total + v * (_double_factorial(a - 1) * _double_factorial(b - 1)) / (
                _double_factorial(a + b)
            )
    return total


def _x_to_y(poly):
    """Reduce x^2 -> 1 - y^2 so two polynomials on the circle compare termwise."""
    result = {}
    for (a, b), v in poly.items():
        base = {(0, b + (a % 2)): v}
        for _ in range(a // 2):
            base = _xy_add(_xy_scale(base, 1), _xy_scale(_xy_mul(base, {(0, 2): 1}), -1))
        result = _xy_add(result, base)
    return {m: v for m, v in result.items() if v != 0}


def _close(left, right):
    return _x_to_y(_xy_add(left, _xy_scale(right, -1))) == {}


@theorem
def the_quadratic_correction_has_the_stated_angle_part():
    """(4/3)(3y^2 - 3/4) e^2 = e^2 (4y^2 - 1); the lemma writes e^2 (x^2 + 5y^2) - 2 e^2."""
    lemma = {(2, 0): 1, (0, 2): 5, (0, 0): -2}
    kepler = {(0, 2): 4, (0, 0): -1}
    return _close(lemma, kepler)


@theorem
def the_third_moment_has_the_stated_angle_part():
    """(4/3)(15/4 e y - 75/16 e y^3) = (5/4)(5x^2 - 1) e y, using y^2 = 1 - x^2."""
    kepler = {(0, 1): 5, (0, 3): -25 / 4}
    stated = _xy_mul({(2, 0): 5 / 4 * 5, (0, 0): -5 / 4}, {(0, 1): 1})
    return _close(kepler, stated)


@theorem
def the_fourth_moment_has_the_stated_angle_part():
    """(4/3)(3/8 - 15y^2/8 + 105y^4/64) = P4(x)/2 with P4 = (35x^4 - 30x^2 + 3)/8."""
    kepler = {(0, 0): 1 / 2, (0, 2): -5 / 2, (0, 4): 35 / 16}
    stated = {(4, 0): 35 / 16, (2, 0): -30 / 16, (0, 0): 3 / 16}
    return _close(kepler, stated)


@theorem
def the_mass_factors_of_the_moments_are_nu_nu_delta_and_nu_times_one_minus_three_nu():
    """Offsets -alpha q (mass beta) and +beta q (mass alpha); alpha + beta = 1."""
    a = unknown("alpha")
    b = 1 - a
    nu = a * b
    second = b * a**2 + a * b**2
    third = -b * a**3 + a * b**3
    fourth = b * a**4 + a * b**4
    return show(second == nu) and show(third == -nu * (a - b)) and show(fourth == nu * (1 - 3 * nu))


# ---- The circle means of -W^(n-1) d_theta Phi_n on the graph u1 = 0, u2 = z.


def _w(X, Y):
    return _xy_add({(0, 0): 1}, _xy_add({(1, 0): X}, {(0, 1): Y}))


def _w_pow(W, n):
    result = {(0, 0): 1}
    for _ in range(n):
        result = _xy_mul(result, W)
    return result


@theorem
def the_three_means_are_zero_and_the_two_stated_multiples():
    X, Y = unknown("X"), unknown("Y")
    w, nu = unknown("w"), unknown("nu")
    z = -w * Y / 8
    W = _w(X, Y)
    # Phi_2 angle part: z^2 (x^2 + 5 y^2) (equal to z^2 (4 y^2 - 1) up to a constant)
    phi2 = _xy_scale({(2, 0): 1, (0, 2): 5}, z**2)
    # Phi_3 = w (5x^2 - 1) z y, Phi_4 = (1 - 3 nu) P4(x) / 2
    phi3 = _xy_scale(_xy_mul({(2, 0): 5, (0, 0): -1}, {(0, 1): 1}), w * z)
    p4 = {(4, 0): 35 / 8, (2, 0): -30 / 8, (0, 0): 3 / 8}
    phi4 = _xy_scale(p4, (1 - 3 * nu) / 2)
    m2 = _xy_mean(_xy_scale(_xy_mul(_w_pow(W, 1), _xy_circle_derivative(phi2)), -1))
    m3 = _xy_mean(_xy_scale(_xy_mul(_w_pow(W, 2), _xy_circle_derivative(phi3)), -1))
    m4 = _xy_mean(_xy_scale(_xy_mul(_w_pow(W, 3), _xy_circle_derivative(phi4)), -1))
    return (
        show(m2 == 0)
        and show(m3 == w**2 * X * Y / 32)
        and show(m4 == 15 * (1 - 3 * nu) * X * Y / 32)
    )


@theorem
def the_slow_rate_coefficient_is_lambda():
    """With note 183 (4), 5 nu X Y / 16, the coefficient of X Y is (15 - 35 nu + w^2)/32."""
    nu, w = unknown("nu"), unknown("w")
    total = 5 * nu / 16 + 0 + w**2 / 32 + 15 * (1 - 3 * nu) / 32
    return show(total == (15 - 35 * nu + w**2) / 32)


@theorem
def lambda_is_positive_for_every_mass_ratio_up_to_one_quarter():
    """15 - 35 nu falls with nu, and equals 25/4 at nu = 1/4."""
    nu, w = unknown("nu"), unknown("w")
    with given(nu > 0, nu <= 1 / 4):
        return show(15 - 35 * nu + w**2 > 0)


@theorem
def the_fast_graph_is_the_stationary_point_of_the_averaged_potential():
    """Cross-check of the sign of w against the first two rows of (2), not part of the lemma.

    U = mean[W Phi_2 + W^2 Phi_3] in the entries u1 and u2 has quadratic part
    -3/2 u1^2 + u2^2 (means of W(-(y^2+1)) and of W(4y^2-1)) and linear part
    w (Y/4) u2. D0 u1 = dU/du2 = 2 u2 + w Y/4, D0 u2 = -dU/du1 = 3 u1 reproduce (2).
    """
    Y, w = unknown("Y"), unknown("w")
    W = _w(unknown("X"), Y)
    u1_square = _xy_mean(_xy_mul(W, {(0, 2): -1, (0, 0): -1}))
    u2_square = _xy_mean(_xy_mul(W, {(0, 2): 4, (0, 0): -1}))
    linear = _xy_mean(_xy_mul(_w_pow(W, 2), {(2, 1): 5, (0, 1): -1}))
    z = -w * Y / 8
    return (
        show(u1_square == -3 / 2)
        and show(u2_square == 1)
        and show(linear == Y / 4)
        and show(2 * z + w * Y / 4 == 0)
    )


@theorem
def no_other_secular_term_of_relative_order_p4_enters():
    """Open as a program: this is the hand join named in the markdown file."""
    return sorry(
        "the torque on C at relative order p^4 is the circle derivative of the averaged"
        " potential, and apart from note 183 (4) and the three terms above no further term"
        " of that order exists (corrections to a, the frame, the fast angle, higher multipoles)"
    )
