"""Lemma r3-k4-cnew-cov-p4-table (serves k4-cnew): label covariance of the p^4 table, all n.

Joins made by reading or by hand, which no program here checks (each is a named sorry below):
  J1  The all-n proof (markdown sections 2 and 3). Here n = 2..10 is checked by exact arithmetic.
  J2  Legendre parity P_n(-t) = (-1)^n P_n(t): textbook, quoted. Here it is checked through the
      recurrence for n <= 10 (G_n(-T, r^2) = (-1)^n G_n(T, r^2)).
  J3  That the means m2, m3, m4, T and Lambda are built from the multipole terms only through
      the potential. That is the h24 pipeline, not redone. See the markdown, section 6.
Coordinates and the helper polynomials are those of r2-g5-multipole-parity-table.chem.py (copied,
since that file is not importable). Under the swap alpha <-> beta the orbit q goes to -q, so the
eccentricity vector b goes to -b: on a ray this is A = N.bhat -> -A with e and S fixed.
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


def moment(n):
    """U_n as a polynomial in (e, A, S)."""
    return _reduce_and_average(_legendre_solid(n))


def _flip_b(u):
    """b -> -b on a ray: A -> -A, e and S fixed."""
    return {(e, a, s_): (-1) ** a * v for (e, a, s_), v in u.items()}


def _flip_b_by_e(u):
    """The same map written as e -> -e with A fixed (each monomial e^j A^i S^k gets (-1)^j)."""
    return {(e, a, s_): (-1) ** e * v for (e, a, s_), v in u.items()}


def c_n(n, alpha):
    """c_n / nu = beta^(n-1) + (-1)^n alpha^(n-1): mass beta at -alpha q, mass alpha at +beta q."""
    beta = 1 - alpha
    return beta ** (n - 1) + (-1) ** n * alpha ** (n - 1)


@theorem
def the_swap_gives_the_same_orbit_with_q_reversed():
    """Offsets (mass beta at -alpha q, mass alpha at +beta q) after alpha <-> beta are
    (mass alpha at -beta q, mass beta at +alpha q): the old pair with q -> -q."""
    a = unknown("alpha")
    b = 1 - a
    nu = a * b
    # the mass-weighted n-th moment of the pair about the centre, as a function of (alpha, sign of q):
    # mass beta at -alpha q gives beta alpha^n (-1)^n, mass alpha at +beta q gives alpha beta^n.
    ok = True
    for n in range(2, 11):
        direct = b * a ** n * (-1) ** n + a * b ** n
        ok = ok and show(direct == nu * (b ** (n - 1) + (-1) ** n * a ** (n - 1)))
    return ok


@theorem
def c_n_picks_up_the_sign_minus_one_to_the_n_under_the_swap_for_n_up_to_ten():
    """c_n(beta) = (-1)^n c_n(alpha), polynomial identity in alpha."""
    a = unknown("alpha")
    return all(show(c_n(n, 1 - a) == (-1) ** n * c_n(n, a)) for n in range(2, 11))


@theorem
def c_2_c_3_c_4_agree_with_h24():
    """c_2 = nu, c_3 = -nu (alpha - beta), c_4 = nu (alpha^3 + beta^3) (h24 section 2)."""
    a = unknown("alpha")
    b = 1 - a
    return (
        show(c_n(2, a) == 1)
        and show(c_n(3, a) == -(a - b))
        and show(c_n(4, a) == a ** 3 + b ** 3)
    )


@theorem
def the_solid_harmonic_is_odd_or_even_in_q_for_n_up_to_ten():
    """G_n(-T, r^2) = (-1)^n G_n(T, r^2): the Legendre parity, through the recurrence."""
    ok = True
    for n in range(2, 11):
        previous, current = ONE, _scale(T, -1)
        for k in range(1, n):
            following = _add(_scale(_mul(_scale(T, -1), current), 2 * k + 1), _mul(R2, previous), -k)
            previous, current = current, _scale(following, Fraction(1, k + 1))
        ok = ok and current == _scale(_legendre_solid(n), (-1) ** n)
    return ok


@theorem
def U_n_at_minus_b_is_minus_one_to_the_n_times_U_n_for_n_up_to_ten():
    """U_n(-b; N) = (-1)^n U_n(b; N), by the independent Kepler average (not by the parity proof)."""
    return all(_flip_b(moment(n)) == _scale(moment(n), (-1) ** n) for n in range(2, 11))


@theorem
def the_two_ways_of_writing_the_flip_agree_for_n_up_to_ten():
    """A -> -A and e -> -e give the same polynomial: every monomial has j = i mod 2."""
    return all(_flip_b(moment(n)) == _flip_b_by_e(moment(n)) for n in range(2, 11))


@theorem
def the_product_c_n_U_n_is_invariant_under_swap_and_flip_for_n_up_to_ten():
    """c_n(beta) U_n(-b) = c_n(alpha) U_n(b), coefficientwise in alpha."""
    a = unknown("alpha")
    ok = True
    for n in range(2, 11):
        left_sign = (-1) ** n  # c_n(beta) = (-1)^n c_n(alpha)
        ok = ok and show(c_n(n, 1 - a) == left_sign * c_n(n, a))
        ok = ok and _flip_b(moment(n)) == _scale(moment(n), left_sign)
    return ok


@theorem
def each_term_n_j_is_invariant_and_P_nj_has_the_parity_of_j():
    """Term (n, j): c_n P_{n,j} gets (-1)^n from the swap and (-1)^j from b -> -b, total
    (-1)^(n+j) = +1 for every allowed j (j = n mod 2). Also P_{n,j}(-b) = (-1)^j P_{n,j}(b)."""
    ok = True
    for n in range(2, 11):
        u = moment(n)
        for j in sorted({e for (e, _a, _s) in u}):
            part = {k: v for k, v in u.items() if k[0] == j}
            ok = ok and _flip_b(part) == _scale(part, (-1) ** j)
            ok = ok and (-1) ** n * (-1) ** j == 1
    return ok


@theorem
def the_p4_table_terms_are_each_invariant():
    """(2,0), (2,2), (3,1), (4,0): the four terms of order p^4 and below, with their signs."""
    table = [(2, 0), (2, 2), (3, 1), (4, 0)]
    ok = True
    for n, j in table:
        part = {k: v for k, v in moment(n).items() if k[0] == j}
        ok = ok and len(part) > 0
        ok = ok and _flip_b(part) == _scale(part, (-1) ** j) and (-1) ** (n + j) == 1
    return ok


@theorem
def the_swap_signs_of_the_h24_ratios_are_the_known_ones():
    """kappa = c_3/c_2 reverses, c_4/c_2 is fixed (h24 section 2)."""
    a = unknown("alpha")
    return show(c_n(3, 1 - a) == -c_n(3, a)) and show(c_n(4, 1 - a) == c_n(4, a)) and show(
        c_n(2, 1 - a) == c_n(2, a)
    )


@theorem
def the_all_n_proof_is_by_hand():
    return sorry(
        "J1: for every n, c_n -> (-1)^n c_n and U_n(-b) = (-1)^n U_n(b) (markdown sections 2, 3);"
        " the second rests on P_n(-t) = (-1)^n P_n(t), textbook, quoted"
    )


@theorem
def the_means_Lambda_are_covariant_given_the_potential():
    return sorry(
        "J3: m2, m3, m4, T and Lambda are covariant at every order p^(4k) of the table if the"
        " h24 pipeline (frame, W-weights, canonical change H21, finite-circuit averages) is"
        " itself label-covariant; that pipeline is not redone here (markdown section 6)"
    )
