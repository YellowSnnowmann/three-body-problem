"""Lemma r2-g5-label-covariance: swapping the inner bodies alpha <-> beta.

Joins made by reading, not checked here (see the top of the markdown file):
the relabelling sends q -> -q and so b -> -b; the rows (2) are the Hamilton
equations of the averaged potential U; the reuse of the h24 polynomials.
Derived here; no outside source is used.
"""

from chemlean import *

# ---- Circle polynomials in (x, y), x' = -y, y' = x (as in h24).


def _d(poly):
    result = {}
    for (a, b), v in poly.items():
        if a:
            result[(a - 1, b + 1)] = result.get((a - 1, b + 1), 0) - a * v
        if b:
            result[(a + 1, b - 1)] = result.get((a + 1, b - 1), 0) + b * v
    return result


def _add(left, right):
    result = dict(left)
    for m, v in right.items():
        result[m] = result.get(m, 0) + v
    return result


def _scale(poly, f):
    return {m: v * f for m, v in poly.items()}


def _mul(left, right):
    result = {}
    for (a, b), v in left.items():
        for (c, d), u in right.items():
            result[(a + c, b + d)] = result.get((a + c, b + d), 0) + v * u
    return result


def _df(n):
    result = 1
    for k in range(n, 0, -2):
        result *= k
    return result


def _mean(poly):
    total = 0
    for (a, b), v in poly.items():
        if a % 2 == 0 and b % 2 == 0:
            total = total + v * (_df(a - 1) * _df(b - 1)) / _df(a + b)
    return total


def _wpow(W, n):
    result = {(0, 0): 1}
    for _ in range(n):
        result = _mul(result, W)
    return result


P4 = {(4, 0): 35 / 8, (2, 0): -30 / 8, (0, 0): 3 / 8}


def _angle_parts(w, z, nu):
    """Angle parts of Phi_2, Phi_3, Phi_4 on the graph, in terms of the sign-carrying w and z."""
    phi2 = _scale({(2, 0): 1, (0, 2): 5}, z**2)
    phi3 = _scale(_mul({(2, 0): 5, (0, 0): -1}, {(0, 1): 1}), w * z)
    phi4 = _scale(P4, (1 - 3 * nu) / 2)
    return phi2, phi3, phi4


def _means(w, z, nu, X, Y):
    W = _add({(0, 0): 1}, _add({(1, 0): X}, {(0, 1): Y}))
    p2, p3, p4 = _angle_parts(w, z, nu)
    return (
        _mean(_scale(_mul(_wpow(W, 1), _d(p2)), -1)),
        _mean(_scale(_mul(_wpow(W, 2), _d(p3)), -1)),
        _mean(_scale(_mul(_wpow(W, 3), _d(p4)), -1)),
    )


# ---- 1. Mass factors under the swap.


@theorem
def the_swap_leaves_c2_and_c4_and_reverses_c3():
    """c_n(alpha, beta) with beta = 1 - alpha; the swap is alpha -> 1 - alpha."""
    a = unknown("alpha")

    def c2(a):
        return (1 - a) * a**2 + a * (1 - a) ** 2

    def c3(a):
        return -(1 - a) * a**3 + a * (1 - a) ** 3

    def c4(a):
        return (1 - a) * a**4 + a * (1 - a) ** 4

    s = 1 - a
    return (
        show(c2(s) == c2(a))
        and show(c3(s) == -c3(a))
        and show(c4(s) == c4(a))
        and show(c3(a) == -a * (1 - a) * (a - (1 - a)))
    )


@theorem
def kappa_and_nu_under_the_swap():
    """nu = alpha beta is symmetric; kappa = -(alpha - beta) reverses; w = 5 kappa/4 reverses."""
    a = unknown("alpha")
    s = 1 - a
    nu = a * (1 - a)
    nu_s = s * (1 - s)
    kappa = -(a - (1 - a))
    kappa_s = -(s - (1 - s))
    return show(nu_s == nu) and show(kappa_s == -kappa) and show(5 * kappa_s / 4 == -(5 * kappa / 4))


# ---- 2. Parity of the Kepler means under (e, c) -> (-e, -c)  [q -> -q, b -> -b].
# Monomials (e, y, c); q.N = y (c - e), r = 1 - e c, as in h24.


def _kadd(left, right):
    result = dict(left)
    for m, v in right.items():
        result[m] = result.get(m, 0) + v
    return {m: v for m, v in result.items() if v != 0}


def _kscale(poly, f):
    return {m: v * f for m, v in poly.items()}


def _kmul(left, right):
    result = {}
    for m1, v1 in left.items():
        for m2, v2 in right.items():
            m = tuple(i + j for i, j in zip(m1, m2))
            result[m] = result.get(m, 0) + v1 * v2
    return {m: v for m, v in result.items() if v != 0}


def _kpow(poly, n):
    result = {(0, 0, 0): 1}
    for _ in range(n):
        result = _kmul(result, poly)
    return result


KR = {(0, 0, 0): 1, (1, 0, 1): -1}
KQN = _kmul({(0, 1, 0): 1}, {(0, 0, 1): 1, (1, 0, 0): -1})
KQ2 = _kscale(_kadd(_kscale(_kpow(KQN, 2), 3), _kscale(_kpow(KR, 2), -1)), 1 / 2)
KQ3 = _kscale(_kadd(_kscale(_kpow(KQN, 3), 5), _kscale(_kmul(KQN, _kpow(KR, 2)), -3)), 1 / 2)
KQ4 = _kscale(
    _kadd(
        _kadd(_kscale(_kpow(KQN, 4), 35), _kscale(_kmul(_kpow(KQN, 2), _kpow(KR, 2)), -30)),
        _kscale(_kpow(KR, 4), 3),
    ),
    1 / 8,
)


def _flip(poly):
    """Substitute (e, c) -> (-e, -c)."""
    return {m: v * (-1) ** (m[0] + m[2]) for m, v in poly.items()}


@theorem
def the_reversal_of_the_pericentre_fixes_r_and_q2_q4_and_negates_q3():
    """The substitution (e, c) -> (-e, -c): q.N -> -q.N, r -> r, so n = 2, 4 even and n = 3 odd."""
    return (
        show(_flip(KQN) == _kscale(KQN, -1))
        and show(_flip(KR) == KR)
        and show(_flip(KQ2) == KQ2)
        and show(_flip(KQ3) == _kscale(KQ3, -1))
        and show(_flip(KQ4) == KQ4)
    )


def _kepler_mean(poly):
    def half(a):
        num, den = 1, 1
        for i in range(a):
            num *= 2 * i + 1
            den *= 2 * i + 2
        return num / den

    result = {}
    for (e, y, c), v in _kmul(poly, KR).items():
        if c % 2:
            continue
        result[(e, y)] = result.get((e, y), 0) + v * half(c // 2)
    return {m: v for m, v in result.items() if v != 0}


@theorem
def the_kepler_means_have_the_parity_in_e_that_the_potentials_need():
    """The exact means (h24) are even in e for n = 2, 4 and odd in e for n = 3."""
    m2, m3, m4 = _kepler_mean(KQ2), _kepler_mean(KQ3), _kepler_mean(KQ4)
    return (
        show(all(e % 2 == 0 for (e, y) in m2))
        and show(all(e % 2 == 1 for (e, y) in m3))
        and show(all(e % 2 == 0 for (e, y) in m4))
    )


# ---- 3. The potentials, the means and the rows under the sign changes.


@theorem
def phi3_is_unchanged_because_kappa_and_the_signed_eccentricity_both_flip():
    """Phi_3 = (5/4) kappa (5x^2 - 1) e y with e = b.N / y signed; (kappa, e) -> (-kappa, -e)."""
    kappa, e = unknown("kappa"), unknown("e")

    def phi3(k, ee):
        return _scale(_mul({(2, 0): 5, (0, 0): -1}, {(0, 1): 1}), 5 * k * ee / 4)

    a, b = phi3(kappa, e), phi3(-kappa, -e)
    return show(all(a[m] == b[m] for m in a)) and show(set(a) == set(b))


@theorem
def the_three_means_are_unchanged_when_w_and_z_both_change_sign():
    """m2, m3, m4 of h24 as functions of (w, z): invariant under (w, z) -> (-w, -z)."""
    w, z, nu = unknown("w"), unknown("z"), unknown("nu")
    X, Y = unknown("X"), unknown("Y")
    a = _means(w, z, nu, X, Y)
    b = _means(-w, -z, nu, X, Y)
    return show(a[0] == b[0]) and show(a[1] == b[1]) and show(a[2] == b[2])


@theorem
def the_means_depend_on_w_and_z_only_through_these_combinations():
    """m2 = 0 with z free, m3 = -w z X / 4 (z = -w Y/8 gives w^2 X Y/32), m4 free of w, z."""
    w, z, nu = unknown("w"), unknown("z"), unknown("nu")
    X, Y = unknown("X"), unknown("Y")
    m2, m3, m4 = _means(w, z, nu, X, Y)
    return show(m2 == 0) and show(m3 == -w * z * X / 4) and show(m4 == 15 * (1 - 3 * nu) * X * Y / 32)


@theorem
def the_rows_of_the_system_are_covariant():
    """Row 1 and row 2 of (2) under (u1, u2, w) -> (-u1, -u2, -w): each row changes sign."""
    u1, u2, w, Y = unknown("u1"), unknown("u2"), unknown("w"), unknown("Y")

    def row1(u1, u2, w):
        return 2 * u2 + w * Y / 4

    def row2(u1, u2, w):
        return 3 * u1

    return show(row1(-u1, -u2, -w) == -row1(u1, u2, w)) and show(row2(-u1, -u2, -w) == -row2(u1, u2, w))


@theorem
def the_graph_and_lambda_are_invariant():
    """z = -w Y/8 maps to -z; w z maps to w z; Lambda has w^2 only."""
    w, Y, nu = unknown("w"), unknown("Y"), unknown("nu")
    z = -w * Y / 8
    zs = -(-w) * Y / 8
    lam = (15 - 35 * nu + w**2) / 32
    lam_s = (15 - 35 * nu + (-w) ** 2) / 32
    return show(zs == -z) and show((-w) * zs == w * z) and show(lam_s == lam)


# ---- 4. The two signs, kept apart. s_row in row 1, s_pot in Phi_3.


@theorem
def only_the_product_of_the_two_signs_enters_lambda():
    """Row 1: 2 u2 + s_row w Y/4, so z = -s_row w Y/8. Phi_3 carries s_pot w.
    m3 = (s_pot w) z (-X/4) = s_row s_pot w^2 X Y / 32."""
    s_row, s_pot = unknown("s_row"), unknown("s_pot")
    w, nu, X, Y = unknown("w"), unknown("nu"), unknown("X"), unknown("Y")
    z = -s_row * w * Y / 8
    _, m3, m4 = _means(s_pot * w, z, nu, X, Y)
    return (
        show(m3 == s_row * s_pot * w**2 * X * Y / 32)
        and show(m4 == 15 * (1 - 3 * nu) * X * Y / 32)
    )


@theorem
def with_opposite_signs_lambda_could_be_negative():
    """If s_row s_pot = -1 the coefficient is (15 - 35 nu - w^2)/32, which is negative at w^2 = 25."""
    nu = exact("1/4")
    w2 = 25
    return show((15 - 35 * nu - w2) / 32 < 0) and show((15 - 35 * nu + w2) / 32 > 0)


@theorem
def the_graph_is_the_stationary_point_of_u_so_the_signs_agree_by_construction():
    """U(u2) = u2^2 + s_pot w (Y/4) u2 (h24); dU/du2 = 0 gives z = -s_pot w Y/8.
    If row 1 is dU/du2 (join), s_row = s_pot and m3 = w^2 X Y/32."""
    s_pot, w, Y, X = unknown("s_pot"), unknown("w"), unknown("Y"), unknown("X")
    z = -s_pot * w * Y / 8
    stationary = 2 * z + s_pot * w * Y / 4
    _, m3, _ = _means(s_pot * w, z, unknown("nu"), X, Y)
    return show(stationary == 0) and show(m3 == s_pot**2 * w**2 * X * Y / 32)


@theorem
def s_pot_squared_is_one_so_the_label_choice_does_not_matter():
    """s_pot = +-1 gives s_pot^2 = 1."""
    w = unknown("w")
    return show(1**2 * w**2 == w**2) and show((-1) ** 2 * w**2 == w**2)


@theorem
def the_claim_that_row_one_is_the_u2_derivative_of_the_averaged_potential():
    """Open as a program: the rows (2) come from note 101, quoted by note 183."""
    return sorry(
        "rows (2) of note 183 (note 101) are the Hamilton equations of the averaged"
        " potential U with D0 u1 = dU/du2, D0 u2 = -dU/du1 in the frame where b is"
        " resolved on (m, g); h24 section 5 only reproduces them from U, it does not"
        " derive them from the Hamiltonian H21"
    )
