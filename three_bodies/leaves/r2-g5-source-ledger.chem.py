"""Lemma r2-g5-source-ledger: the exhaustion ledger for the relative p^4 terms of D0 C.

What this program checks: the algebra of the ledger, the Kepler second moment K1, and
the algebra of the counterexample S7b (the physical C misses p^4 T by a term of order p^4).
It does NOT check the size estimates (S1, S2, S3, S7a, R1 in the markdown file), which are
named sorries. Joins made by reading are listed at the top of the markdown file.
Sources: note 183 sections 1 to 4 (read); h24 section 4 (read); h23 section 5 (read);
leaf r2-g5-second-order-averaging (read). The mirror argument and S7b are derived here.
"""

from chemlean import *

# ---- Circle polynomials in (x, y), x' = -y, y' = x (as in h24 and label-covariance).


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


def _W(X, Y):
    return _add({(0, 0): 1}, _add({(1, 0): X}, {(0, 1): Y}))


P4 = {(4, 0): 35 / 8, (2, 0): -30 / 8, (0, 0): 3 / 8}

# ---- 1. The bracket and the sum.


@theorem
def the_three_coefficients_add_to_lambda():
    """T_circ + T_mult = Lambda X Y1 with the coefficients of (4) and of the three means."""
    nu, w = unknown("nu"), unknown("w")
    return show(5 * nu / 16 + w**2 / 32 + 15 * (1 - 3 * nu) / 32 == (15 - 35 * nu + w**2) / 32)


# ---- 2. S1: the potential of the quadratic term, for a general inner eccentricity vector.
# Orbit plane is perpendicular to k. For b in that plane the exact Kepler second moment is
#   <q q^T> = (a^2/2) [ (1 - e^2)(I - k k^T) + 5 b b^T ]   (K1, checked in section 7 from Kepler's equation).
# With N = x f + y g, k.N = l x, b = p^2 (u1 i + u2 g), i.f = -c, i.g = 0, so
#   b.N / p^2 = u2 y - c u1 x,   |b|^2 / p^4 = u1^2 + u2^2.
# Angle part of Psi_2 (constants dropped), in the variables x, y with l^2 = 1 - c^2:
#   -(1 - e^2) l^2 x^2 + 5 (b.N)^2, up to a constant factor.


@theorem
def quadratic_term_has_zero_torque_mean_for_every_u1_u2_and_c():
    """m2(u1, u2, c) = 0 identically: W^1 times d_theta of any combination of x^2, y^2, x y has mean zero."""
    X, Y = unknown("X"), unknown("Y")
    A, B, Cc = unknown("A"), unknown("B"), unknown("Cc")  # coefficients of x^2, y^2, x y
    angle = {(2, 0): A, (0, 2): B, (1, 1): Cc}
    m2 = _mean(_scale(_mul(_W(X, Y), _d(angle)), -1))
    return show(m2 == 0)


@theorem
def the_circular_quadrupole_torque_has_zero_frozen_mean():
    """mean(W x y) = 0, and the running integral P with P' = W x y is periodic, so mean(P P') = 0."""
    X, Y = unknown("X"), unknown("Y")
    Wxy = _mul(_W(X, Y), {(1, 1): 1})
    # P = y^2/2 - X x^3/3 + Y y^3/3 + X/3, so P(0) = 0 and P is a trig polynomial.
    P = {(0, 2): 1 / 2, (3, 0): -X / 3, (0, 3): Y / 3, (0, 0): X / 3}
    return (
        show(_mean(Wxy) == 0)
        and show(all(a == b for a, b in zip(sorted(_d(P).items()), sorted(Wxy.items()))))
        and show(_mean(_mul(P, Wxy)) == 0)
    )


# ---- 3. S1 for n = 3, with the tilt: the linear term is (b.N)(5 (k.N)^2 - 1).


@theorem
def m3_for_general_u2_is_minus_w_z_X_over_4_so_T_is_affine_in_u2():
    """c = 0: mean[-w W^2 d_theta((5x^2-1) z y)] = -w z X/4, linear in z with slope -w X/4."""
    w, z, X, Y = unknown("w"), unknown("z"), unknown("X"), unknown("Y")
    ang = _scale(_mul({(2, 0): 5, (0, 0): -1}, {(0, 1): 1}), w * z)
    m3 = _mean(_scale(_mul(_wpow(_W(X, Y), 2), _d(ang)), -1))
    return show(m3 == -w * z * X / 4)


@theorem
def m3_on_the_graph_is_w_squared_X_Y_over_32():
    w, X, Y = unknown("w"), unknown("X"), unknown("Y")
    z = -w * Y / 8
    ang = _scale(_mul({(2, 0): 5, (0, 0): -1}, {(0, 1): 1}), w * z)
    m3 = _mean(_scale(_mul(_wpow(_W(X, Y), 2), _d(ang)), -1))
    return show(m3 == w**2 * X * Y / 32)


@theorem
def the_u1_term_of_m3_is_odd_in_u1_and_carries_the_tilt_c():
    """The n = 3 angle part is w (5 l^2 x^2 - 1)(u2 y - c u1 x). The u1 part (l = 1 here, the
    difference is O(c^2)) gives mean[-W^2 d_theta(-c u1 w (5 x^2 - 1) x)] = -11 c u1 w Y1/4.
    It is zero at u1 = 0 and O(c) = O(p) times u1 otherwise: the whole odd part from n = 3."""
    w, cu, X, Y = unknown("w"), unknown("cu"), unknown("X"), unknown("Y")
    ang = _scale(_mul({(2, 0): 5, (0, 0): -1}, {(1, 0): 1}), -cu * w)
    m = _mean(_scale(_mul(_wpow(_W(X, Y), 2), _d(ang)), -1))
    return show(m == -11 * cu * w * Y / 4)


@theorem
def m4_has_no_u_dependence_and_no_tilt_dependence_at_this_order():
    nu, X, Y = unknown("nu"), unknown("X"), unknown("Y")
    ang = _scale(P4, (1 - 3 * nu) / 2)
    m4 = _mean(_scale(_mul(_wpow(_W(X, Y), 3), _d(ang)), -1))
    return show(m4 == 15 * (1 - 3 * nu) * X * Y / 32)


# ---- 4. S6: the mirror through the plane (k, g). Components in the basis (f, g, m).


def _cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


@theorem
def the_normal_of_the_plane_k_g_is_i_and_it_is_the_frame_vector_i():
    """k = l f + c m, g = m x f. Then k x g = (-c, 0, l) = i, and with d = l^2 + c^2 - 1 (zero on the
    unit circle): i.k = 0, i.g = 0, i.f = -c, m - (l i + c k) = (0, 0, -d), f - (l k - c i) = (-d, 0, 0)."""
    c, l = unknown("c"), unknown("l")
    k, g, f, m = (l, 0, c), (0, 1, 0), (1, 0, 0), (0, 0, 1)
    i = _cross(k, g)
    d = l**2 + c**2 - 1
    return (
        show(i == (-c, 0, l))
        and show(_dot(i, k) == 0)
        and show(_dot(i, g) == 0)
        and show(_dot(i, f) == -c)
        and show(tuple(m[j] - (l * i[j] + c * k[j]) for j in range(3)) == (0, 0, -d))
        and show(tuple(f[j] - (l * k[j] - c * i[j]) for j in range(3)) == (-d, 0, 0))
    )


@theorem
def reflection_in_the_plane_k_g_moves_the_outer_direction_only_by_2_c_x_i():
    """R v = v - 2 (v.i) i with i.i = 1 (d = 0). R k = k, R g = g, R f = f + 2 c i, so
    R N = N + 2 c x i for N = x f + y g. At c = 0, R N = N: the potential is even in u1.
    Residues are written as multiples of d = l^2 + c^2 - 1."""
    c, l = unknown("c"), unknown("l")
    k, g, f = (l, 0, c), (0, 1, 0), (1, 0, 0)
    i = _cross(k, g)
    d = l**2 + c**2 - 1
    ii = _dot(i, i)  # = 1 + d

    def refl(v):  # uses i.i = 1 + d: exact reflection when d = 0
        s = _dot(v, i)
        return tuple(v[j] - 2 * s * i[j] for j in range(3))

    rf = refl(f)
    return (
        show(ii == 1 + d)
        and show(refl(k) == k)
        and show(refl(g) == g)
        and show(tuple(rf[j] - f[j] - 2 * c * i[j] for j in range(3)) == (0, 0, 0))
    )


@theorem
def at_tilt_zero_the_reflection_fixes_the_geometry_and_flips_only_u1():
    """c = 0, l = 1: i = (0, 0, 1) = m. R fixes f, g, k and negates m."""
    k, g, f, m = (1, 0, 0), (0, 1, 0), (1, 0, 0), (0, 0, 1)
    i = _cross(k, g)

    def refl(v):
        s = _dot(v, i)
        return tuple(v[j] - 2 * s * i[j] for j in range(3))

    return (
        show(i == (0, 0, 1))
        and show(refl(k) == k)
        and show(refl(g) == g)
        and show(refl(f) == f)
        and show(refl(m) == (0, 0, -1))
    )


@theorem
def with_tilt_the_inner_product_b_dot_N_has_the_odd_part_minus_c_u1_x_and_the_square_is_even_plus_cross():
    """(u2 y - c u1 x)^2 = u2^2 y^2 + c^2 u1^2 x^2 - 2 c u1 u2 x y: the part odd in u1 is -2 c u1 u2 x y."""
    c, u1, u2, x, y = unknown("c"), unknown("u1"), unknown("u2"), unknown("x"), unknown("y")
    sq = (u2 * y - c * u1 * x) ** 2
    even = u2**2 * y**2 + c**2 * u1**2 * x**2
    odd = -2 * c * u1 * u2 * x * y
    return show(sq == even + odd)


@theorem
def the_odd_cross_term_has_zero_torque_mean_by_the_quadratic_theorem():
    """x y is in the span of x^2, y^2, x y: covered by quadratic_term_has_zero_torque_mean."""
    X, Y = unknown("X"), unknown("Y")
    m = _mean(_scale(_mul(_W(X, Y), _d({(1, 1): 1})), -1))
    return show(m == 0)


# ---- 5. The lipschitz bound of T in u, and how S5 and S6 enter the claim.


@theorem
def T_is_a_polynomial_of_degree_one_in_u_at_c_equal_zero():
    """At c = 0, T = 5 nu X Y1/16 + 15 (1 - 3 nu) X Y1/32 - w X u2/4: no u1, degree one in u2.
    Hence |T(u) - T(graph point)| <= (|w| |X|/4) |u2 - z| on the band: an O(p) deviation of u2
    gives an O(p) change in T and so O(p^5) in D0 C. This is S5."""
    nu, w, X, Y, z = unknown("nu"), unknown("w"), unknown("X"), unknown("Y"), unknown("z")
    zz = unknown("zz")
    T = lambda u2: 5 * nu * X * Y / 16 + 15 * (1 - 3 * nu) * X * Y / 32 - w * X * u2 / 4  # noqa: E731
    return show(T(zz) - T(z) == -w * X * (zz - z) / 4) and show(T(-w * Y / 8) == (15 - 35 * nu + w**2) * X * Y / 32)


# ---- 6. Hand joins, named. Each stands for a statement, not a case.


@theorem
def S1_all_multipole_terms_have_the_orders_in_the_table():
    return sorry(
        "S1: terms (n, j) of the averaged potential have order p^(2(n+j-2)) relative to"
        " nu/R^3, n >= 2, j the degree in b (leaf r2-g5-multipole-parity-table, proved by hand for"
        " all n, with its joins H1, H2); the tail n >= M is bounded by M^j (rho*/R0)^(M-2) p^(2M-4)"
        " (leaf r2-g5-multipole-tail-bound, joins J1 shape of U_n, J2 Bernstein); the torque weight"
        " W^(n-1) (leaf r2-g5-torque-weight-rule, joins J1 to J3)"
    )


@theorem
def S2_remainder_of_the_normal_form_is_p_to_the_twelve():
    return sorry(
        "S2: after the two generators G = chi(Psi_osc), G' = chi({rho B, G}) the energy is"
        " H0 + rho B - <Psi> + N with |N|, |d_theta N| = O(p^12) on the band, and the share of N in D0 C"
        " is at most Gamma p^6 plus a trajectory term O(p^9) (leaf r2-g5-second-order-averaging,"
        " proved-conditional on its Q1 to Q7, J-rate and J-shift)"
    )


@theorem
def S3_scale_factors_and_Omega_enter_only_through_term_4():
    return sorry(
        "S3: the integral of W x y S dtheta over a circuit is 2 pi nu p^4 S0 M0 + O(p^5) given the"
        " estimates A1 to A5 (leaf r2-g5-scale-factors-frozen, joins H1 to H3) and (F, G) is complete at"
        " order p^4 given xy-S1 to xy-S3 (leaf r2-g5-xy-drift-remainder)"
    )


@theorem
def S7a_the_claim_holds_for_C_in_the_coordinates_of_1():
    return sorry(
        "S7a: with C, theta, the section theta = 0 and D0 all read in the coordinates of note 183 (1),"
        " i.e. composed with the two-generator map of S2, the crossing time of the section moves by"
        " O(p^10) and D0 C = p^4 [T + O(p)] (leaf r2-g5-second-order-averaging sec 5 steps 3, 4: J-shift,"
        " J-D0, hand)"
    )


# ---- 7. S7b: the physical C. Its increment between sections differs from that of C in the
# coordinates of (1) by a telescoping term of exact order p^4. The algebra is checked here.
# Inner orbit circular, radius one, in the plane spanned by (i, g), longitude lam from i.
# N.i = -c x, N.g = y. cl = cos lam, sl = sin lam.


@theorem
def kepler_second_moment_K1_from_the_eccentric_anomaly():
    """With x = cosE - e, y = sqrt(1-e^2) sinE and dt proportional to (1 - e cosE) dE (Kepler's
    equation): <x^2> = 1/2 + 2 e^2, <y^2> = (1 - e^2)/2, <x y> = 0 (the factor sqrt(1-e^2) of y is
    kept outside, so <x y> is checked without it). These are (a^2/2)[(1 - e^2) + 5 e^2] along b and
    (a^2/2)(1 - e^2) across b: the matrix of K1, with a = 1."""
    e = unknown("e")
    weight = {(0, 0): 1, (1, 0): -e}
    xx = _mul(_add({(1, 0): 1}, {(0, 0): -e}), _add({(1, 0): 1}, {(0, 0): -e}))
    yy = {(0, 2): 1}
    xy = _mul(_add({(1, 0): 1}, {(0, 0): -e}), {(0, 1): 1})
    return (
        show(_mean(_mul(xx, weight)) == 1 / 2 + 2 * e**2)
        and show((1 - e**2) * _mean(_mul(yy, weight)) == (1 - e**2) / 2)
        and show(_mean(_mul(xy, weight)) == 0)
    )


@theorem
def the_circular_quadrupole_splits_into_its_mean_and_twice_the_longitude():
    """(n1 cl + n2 sl)^2 = (n1^2 + n2^2)/2 + [(n1^2 - n2^2) cos 2lam + 2 n1 n2 sin 2lam]/2 on cl^2 + sl^2 = 1."""
    n1, n2, cl, sl = unknown("n1"), unknown("n2"), unknown("cl"), unknown("sl")
    lhs = (n1 * cl + n2 * sl) ** 2
    rhs = (n1**2 + n2**2) * (cl**2 + sl**2) / 2 + ((n1**2 - n2**2) * (cl**2 - sl**2) + 2 * n1 * n2 * 2 * cl * sl) / 2
    return show(lhs == rhs)


@theorem
def the_zero_mean_primitive_in_the_longitude():
    """d/dlam [(A sin 2lam - B cos 2lam)/2] = A cos 2lam + B sin 2lam, and the primitive has mean zero."""
    A, B = unknown("A"), unknown("B")
    cos2 = {(2, 0): 1, (0, 2): -1}
    sin2 = {(1, 1): 2}
    prim = _add(_scale(sin2, A / 2), _scale(cos2, -B / 2))
    target = _add(_scale(cos2, A), _scale(sin2, B))
    diff = _add(_d(prim), _scale(target, -1))
    return show(all(v == 0 for v in diff.values())) and show(_mean(prim) == 0)


@theorem
def at_the_section_only_the_sine_coefficient_moves_and_it_moves_by_minus_2_c():
    """A0 = (N.i)^2 - (N.g)^2 = c^2 x^2 - y^2, B0 = 2 (N.i)(N.g) = -2 c x y. d_theta (x' = -y, y' = x,
    k held): A0' = -2 (1 + c^2) x y, B0' = 2 c (y^2 - x^2). At the section x = 1, y = 0: A0' = 0, B0' = -2 c."""
    c = unknown("c")
    A0 = {(2, 0): c**2, (0, 2): -1}
    B0 = {(1, 1): -2 * c}
    dA, dB = _d(A0), _d(B0)

    def at_section(poly):
        return sum(v for (a, b), v in poly.items() if b == 0)

    return (
        show(all(v == 0 for v in _add(dA, {(1, 1): 2 * (1 + c**2)}).values()))
        and show(all(v == 0 for v in _add(dB, {(0, 2): -2 * c, (2, 0): 2 * c}).values()))
        and show(at_section(dA) == 0)
        and show(at_section(dB) == -2 * c)
    )


@theorem
def the_size_of_the_jump_of_C_at_the_section():
    """Scale. Psi_2 = P0 [3 S/4 - 1/2 + (3/4)(A0 cos 2lam + B0 sin 2lam)]. Its mean gives
    dC/dtheta = -(1 + C/(rho H)) (3/2) P0 l^2 x y / thetadot, and note 183 has -2 a0 p^3 W x y, so
    P0 = (4/3) a0 p^3 W thetadot, thetadot = H W^2 / Q^2 = sK p^3 W^2 (sK = sqrt K). The jump of C at the
    section is (1 + C/(rho H)) d_theta G = (3/4) P0 c cos 2lam (1 + O(p)) = a0 sK p^6 W^3 c cos 2lam.
    With c = sigma p, sigma = nu sK/(2 gamma), divided by Delta = 2 pi a0 p^3:
    (nu K/(4 pi gamma)) W^3 p^4 cos 2lam. Checked with denominators cleared."""
    a0, p, W, sK, c = unknown("a0"), unknown("p"), unknown("W"), unknown("sK"), unknown("c")
    nu, pi_ = unknown("nu"), unknown("pi_")
    H = sK  # times 1/p, carried by hand: H = sK/p, Q = H^2/K = 1/p^2
    thetadot_times = H * W**2  # H W^2 / Q^2 = (sK/p) W^2 p^4 = sK p^3 W^2
    P0 = 4 * a0 * p**3 * W * thetadot_times * p**3 / 3
    jump = 3 * P0 * c / 4
    sig_times_2gam = nu * sK  # sigma * 2 gamma
    return show(jump == a0 * sK * p**6 * W**3 * c) and show(
        a0 * sK * p**6 * W**3 * (sig_times_2gam * p) * 2 * pi_ == nu * sK**2 * W**3 * p**4 * 2 * pi_ * a0 * p**3
    )


@theorem
def the_telescoping_term_is_not_zero_for_a_quarter_turn_of_the_inner_longitude():
    """cos 2(lam0 + dlam) - cos 2 lam0 at lam0 = 0, dlam = pi/2 is -2: the term is of order one times p^4."""
    return show(turn(1 / 2).re - turn(0).re == -2)


@theorem
def R1_the_physical_increment_misses_p4_T_by_order_p4():
    return sorry(
        "R1: hand joins of S7b. (i) The displacement of C by the two-generator map at a point of the section"
        " is (1 + C/(rho H)) d_theta G + O(p^8), G the zero-mean primitive of the circular quadrupole"
        " oscillation (sign of the generator not fixed); octupole, eccentricity, G' and second order terms"
        " are O(p^8) or smaller there. (ii) P0 is read off the rate of note 183 (3). (iii) The inner"
        " longitude advances by the circuit time, of size p^-3 and varying continuously over the band in B,"
        " so band points with a quarter-turn advance mod pi exist, and lam0 is free"
    )
