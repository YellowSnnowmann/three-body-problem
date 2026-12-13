"""Lemma r3-k4-cnew-rows: the return rows of note 183 (2) in C_new, stated once.

What this program checks: the exact algebra behind row 4 and its consequences. It
rebuilds the coefficient 5 nu/16 of note 183 (4) from the definitions of O0, F, G; the
three means of note 183 section 4 (on the graph u1 = 0, u2 = -w Y1/8); the sum
T(0, z, X, Y1) = Lambda X Y1; the zero of rows 1 and 2 at that graph; Lambda >= 25/128 for
nu <= 1/4, w^2 = 25 (1 - 4 nu)/16; and D0 v = D0 C / p^2 with the constant sigma p.
It does NOT check the size estimates (S1, S2, S3, S7a), the derivation of rows 1 to 3,
or the size of C_old - C_new: those are named sorries. Joins made by reading are listed
at the top of the markdown file. Sources: note 183 sections 1 to 4 (read); r2-g5 ledger
section 6 (read); h24 assembly (read). Polynomial helpers copied from r2-g5-source-ledger.

Third attempt adds section 7: the frame terms of F, G carry the factor kappa = c/(sigma p),
because Omega = -2 a0 p^3 c W x^2 is linear in c. With kappa free the program shows: the means
of F, G are (3/8)(1 - kappa)(Y1, -X); this gives row 3, D0 phi = p^2 v, exactly at leading
order; and the circular term (4) plus its boundary term pick up nu (kappa - 1)(3X/8 - 1/4) Y1,
which is p v (2 gamma/sqrt K)(3X/8 - 1/4) Y1 and is not zero. So the O(p) of row 4 is uniform
only for bounded v: its constant grows linearly with the bound on |v|.
"""

from chemlean import *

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


def _FG(X, Y, kappa=1):
    """O0, F, G of note 183 section 3 as polynomials in (x, y). kappa = c/(sigma p) scales the frame terms."""
    W = _W(X, Y)
    O0 = _scale(_mul(W, {(2, 0): 1}), -3 / 4)
    T1 = {(3, 0): 15, (1, 0): -9}
    T2 = {(2, 1): 15, (0, 1): -3}
    W2 = _wpow(W, 2)
    xy = {(1, 1): 1}
    F = _add(
        _scale(_add(_mul(W2, T2), _scale(_mul(_mul(W, xy), _add({(0, 0): X}, {(1, 0): 1})), 6)), 1 / 4),
        _scale(O0, kappa * Y),
    )
    G = _add(
        _scale(_add(_scale(_mul(W2, T1), -1), _scale(_mul(_mul(W, xy), _add({(0, 0): Y}, {(0, 1): 1})), 6)), 1 / 4),
        _scale(O0, -kappa * X),
    )
    return O0, F, G


# ---- 1. The coefficient of the circular quadrupole term (note 183 (4)).


@theorem
def the_means_of_F_and_G_vanish():
    X, Y = unknown("X"), unknown("Y")
    O0, F, G = _FG(X, Y)
    return show(_mean(F) == 0) and show(_mean(G) == 0)


@theorem
def the_circular_term_is_five_nu_over_sixteen_X_Y1():
    """-2 nu mean(x y W O0 + x^3 F/3 - y^3 G/3) = 5 nu X Y1/16, with F, G, O0 as defined."""
    X, Y, nu = unknown("X"), unknown("Y"), unknown("nu")
    O0, F, G = _FG(X, Y)
    xyW = _mul(_mul({(1, 1): 1}, _W(X, Y)), O0)
    body = _add(xyW, _add(_scale(_mul({(3, 0): 1}, F), 1 / 3), _scale(_mul({(0, 3): 1}, G), -1 / 3)))
    return show(-2 * nu * _mean(body) == 5 * nu * X * Y / 16)


# ---- 2. The three means on the graph, and the sum.


@theorem
def the_three_means_on_the_graph():
    """u1 = 0, z = -w Y1/8. Means of note 183 section 4: 0, w^2 X Y1/32, 15 (1 - 3 nu) X Y1/32."""
    X, Y, w, nu = unknown("X"), unknown("Y"), unknown("w"), unknown("nu")
    z = -w * Y / 8
    W = _W(X, Y)
    m1 = _mean(_scale(_mul(W, _d(_add(_scale({(2, 0): 1}, 3 * z**2 / 3), _scale({(0, 2): 1}, 15 * z**2 / 3)))), -1))
    ang = _scale(_mul({(2, 0): 5, (0, 0): -1}, {(0, 1): 1}), w * z)
    m3 = _mean(_scale(_mul(_wpow(W, 2), _d(ang)), -1))
    m4 = _mean(_scale(_mul(_wpow(W, 3), _d(P4)), -(1 - 3 * nu) / 2))
    return show(m1 == 0) and show(m3 == w**2 * X * Y / 32) and show(m4 == 15 * (1 - 3 * nu) * X * Y / 32)


@theorem
def T_on_the_graph_is_Lambda_X_Y1():
    X, Y, w, nu = unknown("X"), unknown("Y"), unknown("w"), unknown("nu")
    return show(5 * nu * X * Y / 16 + w**2 * X * Y / 32 + 15 * (1 - 3 * nu) * X * Y / 32 == (15 - 35 * nu + w**2) * X * Y / 32)


@theorem
def T_at_u1_zero_is_affine_in_z_and_equals_Lambda_X_Y1_on_the_graph():
    """T(0, z) = 5 nu X Y/16 + 15 (1-3nu) X Y/32 - w z X/4 (m1 = 0 for the z^2 part). At z = -w Y/8 this is Lambda X Y."""
    X, Y, w, nu = unknown("X"), unknown("Y"), unknown("w"), unknown("nu")
    z = -w * Y / 8
    T = 5 * nu * X * Y / 16 + 15 * (1 - 3 * nu) * X * Y / 32 - w * z * X / 4
    return show(T == (15 - 35 * nu + w**2) * X * Y / 32)


# ---- 3. Rows 1 and 2 vanish on the graph; so the graph is where only T is needed.


@theorem
def rows_one_and_two_vanish_at_u1_zero_u2_minus_w_Y1_over_8():
    w, Y = unknown("w"), unknown("Y")
    u2 = -w * Y / 8
    return show(2 * u2 + w * Y / 4 == 0) and show(3 * 0 == 0)


@theorem
def the_fast_matrix_has_trace_zero_and_determinant_minus_six():
    """(u1, u2) rows: [[0, 2], [3, 0]]. Eigenvalues +-sqrt 6: lambda^2 = 6."""
    return show(0 * 0 - 2 * 3 == -6) and show(0 + 0 == 0)


# ---- 4. Lambda: the lower bound.


@theorem
def w_squared_is_25_over_16_times_one_minus_four_nu():
    """delta^2 = (alpha - beta)^2 = 1 - 4 alpha beta, w = 5 delta/4."""
    a = unknown("a")
    b = 1 - a
    nu = a * b
    delta = a - b
    return show(delta**2 == 1 - 4 * nu) and show((5 * delta / 4) ** 2 == 25 * (1 - 4 * nu) / 16)


@theorem
def Lambda_in_nu_alone_is_265_minus_660_nu_over_512():
    nu = unknown("nu")
    w2 = 25 * (1 - 4 * nu) / 16
    return show((15 - 35 * nu + w2) / 32 == (265 - 660 * nu) / 512)


@theorem
def Lambda_is_at_least_25_over_128_for_nu_at_most_one_quarter():
    """Two routes. (a) w^2 >= 0 and 15 - 35 nu >= 25/4. (b) the exact form is decreasing in nu."""
    nu, w2 = unknown("nu"), unknown("w2")
    with given(nu <= 1 / 4, w2 >= 0):
        ok_a = show((15 - 35 * nu + w2) / 32 >= 25 / 128)
    with given(nu <= 1 / 4):
        ok_b = show((265 - 660 * nu) / 512 >= 25 / 128)
    return ok_a and ok_b


# ---- 5. From C to v.


@theorem
def D0_of_v_is_D0_of_C_over_p_squared():
    """v = (C - sigma p)/p^2 with sigma, p constant along the flow: increments of v are increments of C over p^2.
    So D0 v = p^2 [T + O(p)] when D0 C = p^4 [T + O(p)]."""
    C0, C1, sg, p, T, e = unknown("C0"), unknown("C1"), unknown("sg"), unknown("p"), unknown("T"), unknown("e")
    with given(p > 0):
        v0 = (C0 - sg * p) / p**2
        v1 = (C1 - sg * p) / p**2
        return show(v1 - v0 == (C1 - C0) / p**2) and show(p**4 * (T + e) / p**2 == p**2 * (T + e))


@theorem
def the_C_old_minus_C_new_shift_enters_row_three_below_the_remainder():
    """p^2 v_old - p^2 v_new = C_old - C_new = delta. With delta <= k p^6 the row D0 phi = p^2 v + O(p^3)
    changes by at most k p^6 <= k p^3 for 0 < p <= 1."""
    p, k = unknown("p"), unknown("k")
    with given(p > 0, p <= 1, k > 0):
        return show(k * p**3 - k * p**6 >= 0)


# ---- 6. The named sorries.


@theorem
def S1_S2_S3_S7a_the_size_of_the_remainder_in_row_four():
    return sorry(
        "S1, S2, S3, S7a of r2-g5-source-ledger section 3: D0 C_new = p^4 [T + O(p)] for |v| <= V, the O constant"
        " depending on d and on V (section 7 shows a term p v Theta, so not uniform in v): the multipole tail"
        " (S1), the second-order normal-form remainder (S2), the scale factors and frame rate (S3) and the"
        " section and frame in the coordinates of (1) (S7a). Each is cited from a leaf that is itself conditional."
    )


@theorem
def rows_one_to_three_of_note_183_two():
    return sorry(
        "J-rows: rows 1 and 2 of (2) with their O(p), from note 101 (6), quoted from note 183. Row 3: its leading"
        " term p^2 v is shown in section 7 from F, G with kappa; left open is that the rest E' of d(X, Y1)/dtheta"
        " (E of xy-drift-remainder minus its v term) has circuit mean O(p^6), so that it costs O(p^3) in D0 phi."
    )


@theorem
def C_old_minus_C_new_is_small_between_and_at_sections():
    return sorry(
        "R1 of r2-g5-source-ledger: C_old - C_new = delta is O(p^6) between sections and O(p^7) at them."
        " Only the weaker bound O(p^6) is used here. Hand joins (i) to (iii) of R1."
    )


# ---- 7. Third attempt: the frame factor kappa = c/(sigma p), and what it does to rows 3 and 4.


@theorem
def two_a0_sigma_is_three_nu_over_four():
    """a0 = 3 gamma/(4 sqrt K), sigma = nu sqrt K/(2 gamma). So Omega = -2 a0 p^3 c W x^2 = kappa nu p^4 O0
    with kappa = c/(sigma p) and O0 = -3 W x^2/4: the frame terms of F, G carry the factor kappa."""
    g, s, nu, p, c, Wx2 = unknown("g"), unknown("s"), unknown("nu"), unknown("p"), unknown("c"), unknown("Wx2")
    with given(g > 0, s > 0, p > 0, nu > 0):
        a0 = 3 * g / (4 * s)
        sigma = nu * s / (2 * g)
        kappa = c / (sigma * p)
        return show(2 * a0 * sigma == 3 * nu / 4) and show(
            -2 * a0 * p**3 * c * Wx2 == kappa * nu * p**4 * (-3 * Wx2 / 4)
        )


@theorem
def the_means_of_F_and_G_with_frame_factor_kappa():
    """mean F = (3/8)(1 - kappa) Y1, mean G = -(3/8)(1 - kappa) X. Zero only at kappa = 1, c = sigma p."""
    X, Y, k = unknown("X"), unknown("Y"), unknown("k")
    O0, F, G = _FG(X, Y, k)
    return show(_mean(F) == 3 * (1 - k) * Y / 8) and show(_mean(G) == -3 * (1 - k) * X / 8)


@theorem
def row_three_follows_from_the_means():
    """phi = arg(X + i Y1): dphi = (X dY1 - Y1 dX)/|A|^2. Mean rate per theta nu p^4 (3/8)(kappa - 1);
    one circuit is 2 pi in theta and Delta = 2 pi a0 p^3. With kappa - 1 = p v/sigma this is D0 phi = p^2 v.
    Needs |A| > 0: phi is not defined at A = 0."""
    X, Y, k, nu, p, v, g, s = (unknown(n) for n in ("X", "Y", "k", "nu", "p", "v", "g", "s"))
    with given(X**2 + Y**2 > 0, g > 0, s > 0, p > 0, nu > 0):
        mF = 3 * (1 - k) * Y / 8
        mG = -3 * (1 - k) * X / 8
        rate = nu * p**4 * (X * mG - Y * mF) / (X**2 + Y**2)
        ok1 = show(rate == nu * p**4 * 3 * (k - 1) / 8)
        a0 = 3 * g / (4 * s)
        sigma = nu * s / (2 * g)
        kv = 1 + p * v / sigma
        # one circuit: increment 2 pi * rate; Delta = 2 pi a0 p^3; the 2 pi cancels.
        D0phi = (nu * p**4 * 3 * (kv - 1) / 8) / (a0 * p**3)
        return ok1 and show(D0phi == p**2 * v)


@theorem
def the_circular_term_with_frame_factor_kappa():
    """-2 nu mean(x y W kappa O0 + x^3 F/3 - y^3 G/3) = nu X Y1 (3 kappa/8 - 1/16); 5 nu X Y1/16 at kappa = 1."""
    X, Y, nu, k = unknown("X"), unknown("Y"), unknown("nu"), unknown("k")
    O0, F, G = _FG(X, Y, k)
    xyW = _scale(_mul(_mul({(1, 1): 1}, _W(X, Y)), O0), k)
    body = _add(xyW, _add(_scale(_mul({(3, 0): 1}, F), 1 / 3), _scale(_mul({(0, 3): 1}, G), -1 / 3)))
    return show(-2 * nu * _mean(body) == nu * X * Y * (3 * k / 8 - 1 / 16))


@theorem
def the_boundary_term_of_the_integration_by_parts():
    """mean(x^2 y I) with I(theta) = int_0^theta F and P = -x^3/3 (P' = x^2 y): [P I]/(2 pi) = -mean(F)/3,
    since P(2 pi) = -1/3, I(0) = 0, I(2 pi) = 2 pi mean F. The y part has y^3 = 0 at both ends.
    So (4) gains -2 nu (-mean F/3) = (nu/4)(1 - kappa) Y1. Zero at kappa = 1."""
    X, Y, nu, k = unknown("X"), unknown("Y"), unknown("nu"), unknown("k")
    O0, F, G = _FG(X, Y, k)
    P_end = -(1**3) / 3
    boundary = P_end * _mean(F)
    return show(-2 * nu * boundary == nu * (1 - k) * Y / 4)


@theorem
def the_v_part_of_row_four_is_p_v_times_a_nonzero_function():
    """Sum of the two kappa terms minus their kappa = 1 value: nu (kappa - 1)(3X/8 - 1/4) Y1.
    With kappa - 1 = p v/sigma and nu/sigma = 2 gamma/sqrt K: p v (2 gamma/sqrt K)(3X/8 - 1/4) Y1.
    It is not zero: at X = 0, Y1 = 1/2 the bracket is -1/8."""
    X, Y, nu, p, v, g, s = (unknown(n) for n in ("X", "Y", "nu", "p", "v", "g", "s"))
    with given(g > 0, s > 0, nu > 0, p > 0):
        sigma = nu * s / (2 * g)
        k = 1 + p * v / sigma
        total = nu * X * Y * (3 * k / 8 - 1 / 16) + nu * (1 - k) * Y / 4
        at_one = 5 * nu * X * Y / 16
        ok = show(total - at_one == p * v * (2 * g / s) * (3 * X / 8 - 1 / 4) * Y)
    return ok and show((3 * 0 / 8 - 1 / 4) * (1 / 2) == -1 / 8)


@theorem
def the_v_part_is_inside_O_p_only_for_bounded_v():
    """|p v Theta| <= p V M when |v| <= V and |Theta| <= M. For |c| <= c_bar p, |v| may be of size 1/p and then
    p v Theta is of order one: the same order as T."""
    p, v, V, th, M = (unknown(n) for n in ("p", "v", "V", "th", "M"))
    with given(p > 0, v >= 0, v <= V, th >= 0, th <= M):
        ok1 = show(p * v * th <= p * V * M)
    with given(p > 0, th > 0):
        ok2 = show(p * (1 / p) * th == th)
    return ok1 and ok2
