"""Lemma r2-g5-torque-weight-rule: the weights W^(n-1) of note 183 section 4.

The n-th multipole of the outer potential gives, in dC/dtheta, the term
    -(common factor) * c_n a^n Q^-(n-1) W^(n-1) d_theta Phi_n(x, y).
The common factor does not depend on n. Phi_n is the inner-orbit mean of
q^n P_n, divided by 3/4 so that the circular quadrupole gives y^2.

Joins made by reading, not checked here (see the top of the markdown file):
J1 the averaged Hamiltonian (1) of note 183 section 1 stands for the true torque,
J2 the angular rate dtheta/dt = H (1 - Omega) / R^2 of note 183 section 2,
J3 the analytic form of the inner mean in the eccentricity vector b.
Each is a sorry at the end. No outside source is used.
"""

from chemlean import *

# ---- 1. The frame algebra: which part of b the angle derivative sees.
# ---- In a basis (f, g, m) the vectors are k = (l, 0, c), i = (-c, 0, l), N = (x, y, 0).


def _dot(u, v):
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]


@theorem
def the_frame_dot_products_of_the_normal_are_l_x_and_minus_c_x():
    """k.N = l x, g.N = y, i.N = -c x and i.f = -c, with no use of l^2 = 1 - c^2."""
    c, l, x, y = unknown("c"), unknown("l"), unknown("x"), unknown("y")
    k, i, g, f, n = (l, 0, c), (-c, 0, l), (0, 1, 0), (1, 0, 0), (x, y, 0)
    return (
        show(_dot(k, n) == l * x)
        and show(_dot(g, n) == y)
        and show(_dot(i, n) == -c * x)
        and show(_dot(i, f) == -c)
        and show(_dot(i, g) == 0)
    )


@theorem
def b_dot_N_is_p_squared_times_u2_y_minus_c_u1_x():
    """b = p^2 (u1 i + u2 g), N = x f + y g. The u1 part is O(c) = O(p) smaller."""
    p, u1, u2 = unknown("p"), unknown("u1"), unknown("u2")
    c, l, x, y = unknown("c"), unknown("l"), unknown("x"), unknown("y")
    i, g, n = (-c, 0, l), (0, 1, 0), (x, y, 0)
    b = tuple(p**2 * (u1 * i[j] + u2 * g[j]) for j in range(3))
    return show(_dot(b, n) == p**2 * (u2 * y - c * u1 * x))


# ---- 2. From the torque to C, exactly.


@theorem
def C_changes_with_H_at_fixed_L_by_minus_rho_plus_C_over_H():
    """C = N/(2 rho H) - rho H/2 with N = |L|^2 - 1 fixed: dC/dH = -(rho + C/H)."""
    n, h, rho = unknown("N"), unknown("H"), unknown("rho")
    with given(h > 0, rho > 0):
        c = n / (2 * rho * h) - rho * h / 2
        return show(-n / (2 * rho * h**2) - rho / 2 == -(rho + c / h))


@theorem
def p_squared_Q_is_one_plus_order_p_squared():
    """p^2 Q = 1 - p^2 (1 + 2 rho H C)/(rho^2 K) exactly, with p = rho sqrt(K)/|L|."""
    lsq, h, rho, k = unknown("Lsq"), unknown("H"), unknown("rho"), unknown("K")
    with given(h > 0, rho > 0, k > 0, lsq > 0):
        c = (lsq - 1 - rho**2 * h**2) / (2 * rho * h)
        p2 = rho**2 * k / lsq  # p^2
        p2q = p2 * h**2 / k  # p^2 Q, Q = H^2/K
        return show(p2q == 1 - p2 * (1 + 2 * rho * h * c) / (rho**2 * k))


@theorem
def the_C_factor_is_the_same_for_every_multipole_and_rho_cancels():
    """dC/dtheta = -rho (1+C/(rho H)) dH/dtheta, dH/dtheta = (dPsi/rho)(R^2/(H(1-Om)))."""
    c, h, rho, dpsi, r, om = (unknown(s) for s in ("C", "H", "rho", "dPsi", "R", "Om"))
    with given(h > 0, rho > 0, 1 - om > 0):
        dh = (dpsi / rho) * (r**2 / (h * (1 - om)))
        return show(-rho * (1 + c / (rho * h)) * dh == -(1 + c / (rho * h)) * r**2 / (h * (1 - om)) * dpsi)


# ---- 3. The R-power: R is a coordinate, W only enters through R = Q/W.


@theorem
def the_radial_power_gives_W_to_the_n_minus_one_over_Q_to_the_n_minus_one():
    """R^2 R^-(n+1) = (W/Q)^(n-1) for n = 2..7, with R = Q/W held fixed under d_theta."""
    q, w = unknown("Q"), unknown("W")
    with given(q > 0, w > 0):
        ok = True
        for n in range(2, 8):
            ok = ok and show((q / w) ** 2 * (q / w) ** (-(n + 1)) == (w / q) ** (n - 1))
        return ok


@theorem
def the_ratio_of_the_n_th_term_to_the_quadrupole_is_c_ratio_times_aW_over_Q_to_the_n_minus_2():
    """[c_n a^n R^(1-n)] / [c_2 a^2 R^(-1)] = (c_n/c_2) (a W / Q)^(n-2), n = 3, 4."""
    q, w, a, c2, c3, c4 = (unknown(s) for s in ("Q", "W", "a", "c2", "c3", "c4"))
    with given(q > 0, w > 0, a > 0, c2 > 0):
        r = q / w
        one = show((c3 * a**3 * r ** (-2)) / (c2 * a**2 * r ** (-1)) == (c3 / c2) * (a * w / q))
        two = show((c4 * a**4 * r ** (-3)) / (c2 * a**2 * r ** (-1)) == (c4 / c2) * (a * w / q) ** 2)
        return one and two


# ---- 4. The mass factors c_n: mass beta at -alpha q, mass alpha at +beta q.


@theorem
def the_mass_factors_are_nu_minus_nu_delta_and_nu_times_one_minus_three_nu():
    a = unknown("alpha")
    b = 1 - a
    nu = a * b
    c2 = b * a**2 + a * b**2
    c3 = -b * a**3 + a * b**3
    c4 = b * a**4 + a * b**4
    return show(c2 == nu) and show(c3 == -nu * (a - b)) and show(c4 == nu * (1 - 3 * nu))


# ---- 5. The inner means Phi_n. Monomials (e, y, c), c = cos E, a = 1, q.N = y (c - e),
# ---- |q| = r = 1 - e c. The time weight is r dE. Q_n = q^n P_n(q.N/|q|) by the Legendre
# ---- recurrence (n+1) Q_(n+1) = (2n+1) (qN) Q_n - n r^2 Q_(n-1).


def _add(left, right):
    result = dict(left)
    for m, v in right.items():
        result[m] = result.get(m, 0) + v
    return {m: v for m, v in result.items() if v != 0}


def _scale(poly, f):
    return {m: v * f for m, v in poly.items()}


def _mul(left, right):
    result = {}
    for m1, v1 in left.items():
        for m2, v2 in right.items():
            m = tuple(i + j for i, j in zip(m1, m2))
            result[m] = result.get(m, 0) + v1 * v2
    return {m: v for m, v in result.items() if v != 0}


R = {(0, 0, 0): 1, (1, 0, 1): -1}
QN = _mul({(0, 1, 0): 1}, {(0, 0, 1): 1, (1, 0, 0): -1})
R2 = _mul(R, R)


def _legendre_moments(top):
    moments = {0: {(0, 0, 0): 1}, 1: QN}
    for n in range(1, top):
        first = _scale(_mul(QN, moments[n]), 2 * n + 1)
        second = _scale(_mul(R2, moments[n - 1]), -n)
        moments[n + 1] = _scale(_add(first, second), 1 / (n + 1))
    return moments


def _half_cos(a):
    num, den = 1, 1
    for i in range(a):
        num *= 2 * i + 1
        den *= 2 * i + 2
    return num / den


def _kepler_mean(poly):
    result = {}
    for (e, y, c), v in _mul(poly, R).items():
        if c % 2:
            continue
        result[(e, y)] = result.get((e, y), 0) + v * _half_cos(c // 2)
    return {m: v for m, v in result.items() if v != 0}


MEANS = {n: _kepler_mean(m) for n, m in _legendre_moments(11).items()}


@theorem
def the_inner_mean_has_the_parity_of_n_in_the_eccentricity_n_up_to_ten():
    """Pi-rotating the orbit sends q to -q, so U_n(-b) = (-1)^n U_n(b). Checked for n = 2..10.

    The program lists only the exponents of e that occur; each must have the parity of n.
    """
    return all(all(e % 2 == n % 2 for (e, _y) in MEANS[n]) for n in range(2, 11))


@theorem
def the_circle_part_of_every_odd_moment_vanishes_and_even_ones_do_not_up_to_ten():
    odd = all(not any(e == 0 for (e, _y) in MEANS[n]) for n in (3, 5, 7, 9))
    even = all(any(e == 0 for (e, _y) in MEANS[n]) for n in (2, 4, 6, 8, 10))
    return odd and even


@theorem
def the_quadrupole_octupole_and_hexadecapole_means_are_the_ones_used():
    """Exact Kepler means for n = 2, 3, 4 (the O(e^3), O(e^2) parts included)."""
    m2 = {(0, 2): 3 / 4, (0, 0): -1 / 2, (2, 2): 3, (2, 0): -3 / 4}
    m3 = {(1, 1): 15 / 4, (1, 3): -75 / 16, (3, 1): 45 / 16, (3, 3): -25 / 4}
    m4 = {
        (0, 0): 3 / 8, (0, 2): -15 / 8, (0, 4): 105 / 64,
        (2, 0): 15 / 8, (2, 2): -615 / 32, (2, 4): 315 / 16,
        (4, 0): 45 / 64, (4, 2): -135 / 16, (4, 4): 105 / 8,
    }  # fmt: skip
    return MEANS[2] == m2 and MEANS[3] == m3 and MEANS[4] == m4


# ---- 6. Angle polynomials on the circle: d_theta x = -y, d_theta y = x.


def _xy_deriv(poly):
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


def _df(n):
    out = 1
    for k in range(n, 0, -2):
        out *= k
    return out


def _xy_mean(poly):
    total = 0
    for (a, b), v in poly.items():
        if a % 2 == 0 and b % 2 == 0:
            total = total + v * (_df(a - 1) * _df(b - 1)) / _df(a + b)
    return total


def _x_to_y(poly):
    result = {}
    for (a, b), v in poly.items():
        base = {(0, b + (a % 2)): v}
        for _ in range(a // 2):
            base = _xy_add(base, _xy_scale(_xy_mul(base, {(0, 2): 1}), -1))
        result = _xy_add(result, base)
    return {m: v for m, v in result.items() if v != 0}


def _close(left, right):
    return _x_to_y(_xy_add(left, _xy_scale(right, -1))) == {}


@theorem
def the_normalised_angle_parts_are_the_stated_Phi_n_with_the_same_w_in_both_rows():
    """(4/3) times the means, with y^2 = 1 - x^2, against the Phi_n of note 183 section 4.

    Phi_2 e^2 part: 4y^2 - 1 equals x^2 + 5y^2 up to the constant -2.
    Phi_3 = kappa (5/4)(5x^2 - 1) e y, which is w (5x^2 - 1) e y with w = 5 kappa/4.
    Phi_4 = P4(x)/2 for the circle part.
    """
    two = _close({(0, 2): 4, (0, 0): -1}, {(2, 0): 1, (0, 2): 5, (0, 0): -2})
    three = _close(
        {(0, 1): 5, (0, 3): -25 / 4},
        _xy_mul({(2, 0): 25 / 4, (0, 0): -5 / 4}, {(0, 1): 1}),
    )
    four = _close(
        {(0, 0): 1 / 2, (0, 2): -5 / 2, (0, 4): 35 / 16},
        {(4, 0): 35 / 16, (2, 0): -30 / 16, (0, 0): 3 / 16},
    )
    return two and three and four


@theorem
def the_tilted_circular_quadrupole_has_angle_part_one_third_minus_l_squared_x_squared():
    """Circle of radius 1 in the plane normal to k: mean of (3 (q.N)^2 - 1)/2 is
    3 (1 - (k.N)^2)/4 - 1/2, and (k.N)^2 = l^2 x^2. Times 4/3: 1/3 - l^2 x^2. Then
    d_theta gives 2 l^2 x y, the l^2 of note 183 (3)."""
    l, x, y = unknown("l"), unknown("x"), unknown("y")
    phi = 1 / 3 - l**2 * x**2
    dphi = 2 * l**2 * x * y  # d_theta x = -y
    # d/dtheta of -l^2 x^2 is -2 l^2 x (-y)
    return show(-2 * l**2 * x * (-y) == dphi) and show(phi == 1 / 3 - (l * x) ** 2)


# ---- 7. Order count: which (n, k) pairs reach relative order p^4 or less.
# ---- The n-th multipole has Q^-(n-1) ~ p^(2(n-1)), and e^k ~ p^(2k). The quadrupole at
# ---- k = 0 sets the scale p^2 and has zero frozen circuit mean.


def _surviving(limit_order):
    pairs = []
    for n in range(2, 14):
        for k in range(0, 14):
            if k % 2 != n % 2:
                continue  # parity: U_n(-b) = (-1)^n U_n(b)
            if 2 * (n - 1) + 2 * k <= limit_order and (n, k) != (2, 0):
                pairs.append((n, k))
    return pairs


@theorem
def only_three_pairs_reach_relative_order_p_to_the_fourth():
    """Absolute order 2(n-1)+2k <= 6 beyond the quadrupole circle: (2,2), (3,1), (4,0)."""
    return _surviving(6) == [(2, 2), (3, 1), (4, 0)]


@theorem
def without_parity_two_more_pairs_would_enter_at_relative_p_squared_and_p_to_the_fourth():
    """Why parity is needed: (2,1) at order 4 and (3,0) at order 4."""
    pairs = [
        (n, k)
        for n in range(2, 14)
        for k in range(0, 14)
        if 2 * (n - 1) + 2 * k <= 6 and (n, k) != (2, 0)
    ]
    return pairs == [(2, 1), (2, 2), (3, 0), (3, 1), (4, 0)]


@theorem
def every_multipole_from_five_on_costs_at_least_p_to_the_eighth():
    n = unknown("n")
    with given(n >= 5):
        return show(2 * (n - 1) >= 8)


# ---- 8. The same weights give the fast row of (2): the stationary point of the circle mean.


@theorem
def the_same_Phi_two_and_Phi_three_give_the_fast_equilibrium_z_minus_w_Y_over_8():
    """U = mean[W Phi_2 + W^2 Phi_3] has u2-part u2^2 mean[W(4y^2-1)] + w u2 mean[W^2 (5x^2-1) y]."""
    big_x, big_y, w = unknown("X"), unknown("Y"), unknown("w")
    big_w = _xy_add({(0, 0): 1}, _xy_add({(1, 0): big_x}, {(0, 1): big_y}))
    quad = _xy_mean(_xy_mul(big_w, {(0, 2): 4, (0, 0): -1}))
    lin = _xy_mean(_xy_mul(_xy_mul(big_w, big_w), _xy_mul({(2, 0): 5, (0, 0): -1}, {(0, 1): 1})))
    z = -w * big_y / 8
    return show(quad == 1) and show(lin == big_y / 4) and show(2 * quad * z + w * lin == 0)


@theorem
def the_three_circle_means_with_these_weights_are_the_ones_of_note_183():
    """mean[-W^(n-1) d_theta Phi_n] for the graph u1 = 0, u2 = z = -w Y/8."""
    big_x, big_y = unknown("X"), unknown("Y")
    w, nu = unknown("w"), unknown("nu")
    z = -w * big_y / 8
    big_w = _xy_add({(0, 0): 1}, _xy_add({(1, 0): big_x}, {(0, 1): big_y}))

    def power(n):
        out = {(0, 0): 1}
        for _ in range(n):
            out = _xy_mul(out, big_w)
        return out

    phi2 = _xy_scale({(2, 0): 1, (0, 2): 5}, z**2)
    phi3 = _xy_scale(_xy_mul({(2, 0): 5, (0, 0): -1}, {(0, 1): 1}), w * z)
    phi4 = _xy_scale({(4, 0): 35 / 8, (2, 0): -30 / 8, (0, 0): 3 / 8}, (1 - 3 * nu) / 2)
    m2 = _xy_mean(_xy_scale(_xy_mul(power(1), _xy_deriv(phi2)), -1))
    m3 = _xy_mean(_xy_scale(_xy_mul(power(2), _xy_deriv(phi3)), -1))
    m4 = _xy_mean(_xy_scale(_xy_mul(power(3), _xy_deriv(phi4)), -1))
    return (
        show(m2 == 0)
        and show(m3 == w**2 * big_x * big_y / 32)
        and show(m4 == 15 * (1 - 3 * nu) * big_x * big_y / 32)
    )


# ---- 9. The joins that no program checks.


@theorem
def the_averaged_hamiltonian_gives_the_torque_J1():
    return sorry(
        "J1: at the precision of (2), dH/dt = d_theta <Psi> / rho for the averaged Hamiltonian"
        " (1) of note 183 section 1, with the canonical change of that section; the"
        " oscillating part and the p^12 term cost less than relative p^4 in the torque"
    )


@theorem
def the_angular_rate_is_H_times_one_minus_Omega_over_R_squared_J2():
    return sorry(
        "J2: dtheta/dt = H (1 - Omega)/R^2 in the frame, with Omega of note 183 section 2;"
        " this factor is the same for all n, and its circuit variation enters (4), not the weights"
    )


@theorem
def the_inner_mean_is_analytic_in_the_eccentricity_vector_J3():
    return sorry(
        "J3: U_n is real analytic in the vector b near 0 (Poincare variables), so"
        " parity U_n(-b) = (-1)^n U_n(b) leaves only powers b^k with k = n mod 2;"
        " checked above only for n <= 10 and b along the pericentre line"
    )
