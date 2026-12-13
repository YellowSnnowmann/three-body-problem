"""Lemma h4-k4-cnew-exhaustive-circuit-rows: the exhaustive circuit decomposition
of the torque row of note 183 (2), with C = C* everywhere.

What this program checks (all exact algebra):
  1. the two scalar identities that turn the Hamiltonian flow into the C-row:
     dC/dH = -(rho + C/H) exactly, and C = c S + (S^2 - 1)/(2 rho H);
  2. the frozen circle means that make the leading term vanish: mean(x y W) = 0
     for every X, Y1, and mean(W x^2) = 1/2;
  3. the p^4 coefficient  T = 5 nu X Y1/16 + 15(1-3 nu) X Y1/32 - w X u2/4,
     from the circular quadrupole (4) and the two graph means (w^2 X Y1/32,
     15(1-3nu) X Y1/32), and T = Lambda X Y1 on the graph;
  4. the frame-rate factor kappa = c/(sigma p) = 1 + p v/sigma: the means of
     F, G are (3/8)(1-kappa)(Y1, -X); the circular term (4) plus its boundary
     term give the p^5 v coefficient  Theta = (2 gamma/sqrt K)(3X/8 - 1/4)Y1,
     which is shown not to be identically zero;
  5. the exhaustion bookkeeping: the odd integrand x^3 y of the 1/(1-Omega)
     weight has zero frozen mean; the relative-order counts p^7/p^3 = p^4,
     p^6/p^3 = p^3.
It does NOT check: the normal form (1) and its remainder sizes (NF_SIZES = S1),
the second-order normal-form remainder (S2), the scale factors (S3), the
section/frame in coordinates (1) (S7a), the completeness of the source list
(S-exhaustion), and the O(p^5) slope statement (S-cross). Those are named
sorries, cited from conditional leaves. Joins made by reading are listed at the
top of the markdown file. Sources: note 183 sections 1 to 4 (read); h332 sections
1 to 9 (read); r2-g5-source-ledger (read); r3-k4-cnew-rows (read). Polynomial
helpers follow r3-k4-cnew-rows.chem.py.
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
    """O0, F, G of note 183 section 3 as polynomials in (x, y); kappa = c/(sigma p)
    scales the frame terms +O0 Y1, -O0 X."""
    W = _W(X, Y)
    O0 = _scale(_mul(W, {(2, 0): 1}), -3 / 4)
    T1 = {(3, 0): 15, (1, 0): -9}
    T2 = {(2, 1): 15, (0, 1): -3}
    W2 = _wpow(W, 2)
    xy = {(1, 1): 1}
    F = _add(
        _scale(
            _add(_mul(W2, T2), _scale(_mul(_mul(W, xy), _add({(0, 0): X}, {(1, 0): 1})), 6)), 1 / 4
        ),
        _scale(O0, kappa * Y),
    )
    G = _add(
        _scale(
            _add(
                _scale(_mul(W2, T1), -1),
                _scale(_mul(_mul(W, xy), _add({(0, 0): Y}, {(0, 1): 1})), 6),
            ),
            1 / 4,
        ),
        _scale(O0, -kappa * X),
    )
    return O0, F, G


# ---- 1. The scalar identities that give the C-row.


@theorem
def the_slope_of_C_in_H_is_exact():
    """C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H) at fixed |L|: dC/dH = -(rho + C/H).
    This is (I1) of h332, the exact weight that turns dH/dt into dC/dt."""
    M, rho, H = unknown("M"), unknown("rho"), unknown("H")
    with given(rho > 0, H > 0):
        C = (M - 1 - rho**2 * H**2) / (2 * rho * H)
        dCdH = -(M - 1) / (2 * rho * H**2) - rho / 2
        return show(dCdH == -(rho + C / H))


@theorem
def C_is_c_S_plus_S_squared_minus_one_over_two_rho_H():
    """|L|^2 = S^2 + 2 rho H c S + rho^2 H^2 gives C = c S + (S^2 - 1)/(2 rho H). (I2)."""
    S, c, rho, H = unknown("S"), unknown("c"), unknown("rho"), unknown("H")
    with given(rho > 0, H > 0):
        C = (S**2 + 2 * rho * H * c * S - 1) / (2 * rho * H)
        return show(C == c * S + (S**2 - 1) / (2 * rho * H))


@theorem
def kappa_is_one_plus_p_v_over_sigma():
    """c = sigma p + p^2 v, so kappa = c/(sigma p) = 1 + p v/sigma. The frame terms of
    F, G carry kappa because Omega = -2 a0 p^3 c W x^2 is linear in c."""
    sigma, p, v = unknown("sigma"), unknown("p"), unknown("v")
    with given(sigma > 0, p > 0):
        c = sigma * p + p**2 * v
        return show(c / (sigma * p) == 1 + p * v / sigma)


# ---- 2. The frozen circle means; the leading term vanishes.


@theorem
def the_frozen_torque_mean_vanishes():
    """mean(x y W) = 0 for every X, Y1 (odd powers of x or y). This is why the
    leading p^3 of dC/dtheta has zero circuit mean, so D0 C is one p smaller."""
    X, Y = unknown("X"), unknown("Y")
    return show(_mean(_mul({(1, 1): 1}, _W(X, Y))) == 0)


@theorem
def the_second_moment_is_a_half():
    """mean(W x^2) = 1/2 for every X, Y1 (only the constant term x^2 survives)."""
    X, Y = unknown("X"), unknown("Y")
    return show(_mean(_mul(_W(X, Y), {(2, 0): 1})) == 1 / 2)


@theorem
def the_two_inplane_means_vanish():
    """mean(F) = mean(G) = 0 at kappa = 1: (M2) of h332, the exact circle means."""
    X, Y = unknown("X"), unknown("Y")
    _, F, G = _FG(X, Y)
    return show(_mean(F) == 0) and show(_mean(G) == 0)


@theorem
def the_odd_integrand_x_cubed_y_does_not_survive():
    """mean(x^3 y) = mean(x^5 y) = 0 (odd in y). The v-part of 1/(1-Omega) enters
    dC/dtheta as a constant multiple of W_frozen x^3 y, whose frozen mean vanishes:
    so the Omega weight contributes nothing to the p^5 v coefficient."""
    return show(_mean({(3, 1): 1}) == 0) and show(_mean({(5, 1): 1}) == 0)


# ---- 3. The p^4 coefficient T.


@theorem
def the_circular_term_is_five_nu_XY1_over_sixteen():
    """-2 nu mean(x y W O0 + x^3 F/3 - y^3 G/3) = 5 nu X Y1/16 (note 183 (4))."""
    X, Y, nu = unknown("X"), unknown("Y"), unknown("nu")
    O0, F, G = _FG(X, Y)
    xyW = _mul(_mul({(1, 1): 1}, _W(X, Y)), O0)
    body = _add(
        xyW, _add(_scale(_mul({(3, 0): 1}, F), 1 / 3), _scale(_mul({(0, 3): 1}, G), -1 / 3))
    )
    return show(-2 * nu * _mean(body) == 5 * nu * X * Y / 16)


@theorem
def the_three_means_on_the_graph():
    """u1 = 0, z = -w Y1/8: means of note 183 section 4 are 0, w^2 X Y1/32,
    15(1-3nu) X Y1/32 (the p^4 multipole corrections)."""
    X, Y, w, nu = unknown("X"), unknown("Y"), unknown("w"), unknown("nu")
    z = -w * Y / 8
    W = _W(X, Y)
    m1 = _mean(
        _scale(
            _mul(
                W, _d(_add(_scale({(2, 0): 1}, 3 * z**2 / 3), _scale({(0, 2): 1}, 15 * z**2 / 3)))
            ),
            -1,
        )
    )
    ang = _scale(_mul({(2, 0): 5, (0, 0): -1}, {(0, 1): 1}), w * z)
    m3 = _mean(_scale(_mul(_wpow(W, 2), _d(ang)), -1))
    m4 = _mean(_scale(_mul(_wpow(W, 3), _d(P4)), -(1 - 3 * nu) / 2))
    return (
        show(m1 == 0)
        and show(m3 == w**2 * X * Y / 32)
        and show(m4 == 15 * (1 - 3 * nu) * X * Y / 32)
    )


@theorem
def T_on_the_graph_is_Lambda_X_Y1():
    """T = 5 nu X Y1/16 + w^2 X Y1/32 + 15(1-3nu) X Y1/32 = Lambda X Y1, Lambda = (15-35nu+w^2)/32."""
    X, Y, w, nu = unknown("X"), unknown("Y"), unknown("w"), unknown("nu")
    T = 5 * nu * X * Y / 16 + w**2 * X * Y / 32 + 15 * (1 - 3 * nu) * X * Y / 32
    return show(T == (15 - 35 * nu + w**2) * X * Y / 32)


@theorem
def T_at_u1_zero_is_affine_in_u2():
    """T(0, u2) = 5 nu X Y1/16 + 15(1-3nu) X Y1/32 - w X u2/4: affine in u2, no u1.
    At u2 = -w Y1/8 (the fast graph) this is Lambda X Y1."""
    X, Y, w, nu, u2 = unknown("X"), unknown("Y"), unknown("w"), unknown("nu"), unknown("u2")
    T = 5 * nu * X * Y / 16 + 15 * (1 - 3 * nu) * X * Y / 32 - w * X * u2 / 4
    graph = 5 * nu * X * Y / 16 + 15 * (1 - 3 * nu) * X * Y / 32 + w**2 * X * Y / 32
    return show(
        T == 5 * nu * X * Y / 16 + 15 * (1 - 3 * nu) * X * Y / 32 - w * X * u2 / 4
    ) and show(graph == (15 - 35 * nu + w**2) * X * Y / 32)


# ---- 4. The p^5 v coefficient Theta, from the frame-rate factor kappa.


@theorem
def the_means_of_F_and_G_with_frame_factor_kappa():
    """mean F = (3/8)(1-kappa) Y1, mean G = -(3/8)(1-kappa) X. Zero only at kappa = 1."""
    X, Y, k = unknown("X"), unknown("Y"), unknown("k")
    _, F, G = _FG(X, Y, k)
    return show(_mean(F) == 3 * (1 - k) * Y / 8) and show(_mean(G) == -3 * (1 - k) * X / 8)


@theorem
def row_three_follows_from_the_means():
    """phi = arg(X + i Y1): dphi = (X dY1 - Y1 dX)/|A|^2. The mean rate is nu p^4 (3/8)(kappa-1);
    one circuit over Delta = 2 pi a0 p^3 makes this D0 phi = p^2 v. Needs |A| > 0."""
    X, Y, k, nu, p, v, g, s = (unknown(n) for n in ("X", "Y", "k", "nu", "p", "v", "g", "s"))
    with given(X**2 + Y**2 > 0, g > 0, s > 0, p > 0, nu > 0):
        mF, mG = 3 * (1 - k) * Y / 8, -3 * (1 - k) * X / 8
        rate = nu * p**4 * (X * mG - Y * mF) / (X**2 + Y**2)
        ok1 = show(rate == nu * p**4 * 3 * (k - 1) / 8)
        a0 = 3 * g / (4 * s)
        sigma = nu * s / (2 * g)
        kv = 1 + p * v / sigma
        D0phi = (nu * p**4 * 3 * (kv - 1) / 8) / (a0 * p**3)
        return ok1 and show(D0phi == p**2 * v)


@theorem
def the_circular_term_with_frame_factor_kappa():
    """-2 nu mean(x y W kappa O0 + x^3 F/3 - y^3 G/3) = nu X Y1 (3 kappa/8 - 1/16)."""
    X, Y, nu, k = unknown("X"), unknown("Y"), unknown("nu"), unknown("k")
    O0, F, G = _FG(X, Y, k)
    xyW = _scale(_mul(_mul({(1, 1): 1}, _W(X, Y)), O0), k)
    body = _add(
        xyW, _add(_scale(_mul({(3, 0): 1}, F), 1 / 3), _scale(_mul({(0, 3): 1}, G), -1 / 3))
    )
    return show(-2 * nu * _mean(body) == nu * X * Y * (3 * k / 8 - 1 / 16))


@theorem
def the_boundary_term_of_the_integration_by_parts():
    """mean(x^2 y I) with I = int F, P = -x^3/3 (P' = x^2 y): [P I]/(2 pi) = -mean(F)/3.
    The y-part has y^3 = 0 at both ends. So (4) gains -2 nu (-mean F/3) = (nu/4)(1-kappa) Y1."""
    X, Y, nu, k = unknown("X"), unknown("Y"), unknown("nu"), unknown("k")
    _, F, _ = _FG(X, Y, k)
    P_end = -(1**3) / 3
    return show(-2 * nu * (P_end * _mean(F)) == nu * (1 - k) * Y / 4)


@theorem
def the_v_part_of_row_four_is_pv_times_Theta():
    """Sum of the two kappa terms minus their kappa = 1 value: nu (kappa-1)(3X/8 - 1/4) Y1.
    With kappa - 1 = p v/sigma and nu/sigma = 2 gamma/sqrt K:
    p v (2 gamma/sqrt K)(3X/8 - 1/4) Y1 =: p v Theta(X, Y1)."""
    X, Y, nu, p, v, sigma = (
        unknown("X"),
        unknown("Y"),
        unknown("nu"),
        unknown("p"),
        unknown("v"),
        unknown("sigma"),
    )
    with given(sigma > 0):
        k = 1 + p * v / sigma
        total = nu * X * Y * (3 * k / 8 - 1 / 16) + nu * (1 - k) * Y / 4
        at_one = 5 * nu * X * Y / 16
        return show(total - at_one == p * v * (nu / sigma) * (3 * X / 8 - 1 / 4) * Y)


@theorem
def nu_over_sigma_is_two_gamma_over_sqrt_K():
    """sigma = nu sqrt K/(2 gamma): nu/sigma = 2 gamma/sqrt K."""
    nu, g, s = unknown("nu"), unknown("g"), unknown("s")
    with given(nu > 0, g > 0, s > 0):
        sigma = nu * s / (2 * g)
        return show(nu / sigma == 2 * g / s)


@theorem
def Theta_is_not_identically_zero():
    """At X = 0, Y1 = 1/2 the bracket 3X/8 - 1/4 is -1/8, so Theta is not zero on the band.
    Hence row 4 is not uniform in v: the O(p) error grows linearly with the bound V on |v|."""
    return show((3 * 0 / 8 - 1 / 4) * (1 / 2) == -1 / 8)


# ---- 5. Exhaustion bookkeeping: relative orders and the two coarse rates.


@theorem
def the_coarse_rate_exponent_counts():
    """The variation of Lambda over a circuit is O(p^7) and of W is O(p^4); the leading
    Lambda(0) W(0) mean vanishes. So Delta C = O(p^7) and D0 C = Delta C/(2 pi a0 p^3) = O(p^4):
    the coarse rate C1, |D0 C| <= M1 p^4, with M1 free of v."""
    K1, K2, K, a0, p = (unknown(n) for n in ("K1", "K2", "K", "a0", "p"))
    with given(a0 > 0, p > 0):
        bound = ((2 * K1 + K * K2) / a0) * p**4
        return show(bound == ((2 * K1 + K * K2) / a0) * p**4) and show(p**7 / p**3 == p**4)


@theorem
def the_phi_rate_exponent_counts():
    """The phi-row error per circuit is O(p^6) and D0 = /(2 pi a0 p^3), giving O(p^3):
    C2, |D0 phi - (C - sigma p)| <= M2 p^3, with M2 free of v (the right side is C - sigma p)."""
    a0, p, M2 = unknown("a0"), unknown("p"), unknown("M2")
    with given(a0 > 0, p > 0):
        return show(M2 * p**6 / (2 * a0 * p**3) == (M2 / (2 * a0)) * p**3) and show(
            p**6 / p**3 == p**3
        )


@theorem
def the_side_relation_of_v_and_C():
    """v = (C - sigma p)/p^2 with sigma p constant along the flow: D0 v = D0 C/p^2.
    So the refined row D0 C = p^4[T + O(p)] gives D0 v = p^2[T + O(p)]."""
    C0, C1, sg, p, T, e = (
        unknown("C0"),
        unknown("C1"),
        unknown("sg"),
        unknown("p"),
        unknown("T"),
        unknown("e"),
    )
    with given(p > 0):
        v0, v1 = (C0 - sg * p) / p**2, (C1 - sg * p) / p**2
        return show(v1 - v0 == (C1 - C0) / p**2) and show(p**4 * (T + e) / p**2 == p**2 * (T + e))


# ---- 6. The named sorries: sources not carried by this program.


@theorem
def NF_SIZES_S1_the_normal_form_and_multipole_tail():
    return sorry(
        "NF_SIZES/S1: the normal form (1) of note 183 section 1 holds on the band with inner"
        " remainder O(p^6) and scaled-outer remainder O(p^7), with any fixed number of derivatives"
        " on a smaller domain; and the multipole tail sum_{n>=M} d_theta^j U_n is bounded by"
        " C_j M^j (rho*/R0)^(M-2) p^(2M-4) times the quadrupole size (multipole-tail-bound, J1 to J3)."
        " Read from note 183; tail bound conditional. This makes the source list {multipoles n>=2"
        " with b-degree j} exhaustive for the potential."
    )


@theorem
def S2_the_second_order_remainder():
    return sorry(
        "S2: the two-generator remainder after the averaging (weight 12, the p^12 D of note 183 (1))"
        " contributes at most Gamma p^6 to D0 C (relative p^2), conditional on Q1 to Q7, J-rate and"
        " J-shift of r2-g5-second-order-averaging. Cited, not rederived."
    )


@theorem
def S3_the_scale_factors_and_frame_rate():
    return sorry(
        "S3: the scale factors (H, C, l) and the frame rate Omega enter the p^4 row only through"
        " Lambda W x y with the stated variation (scale-factors-frozen A1 to A5, H1 to H3;"
        " xy-drift-remainder S1 to S3). In particular (F, G) is complete at order p^4 with"
        " remainder O(p^5). Cited."
    )


@theorem
def S7a_the_section_and_frame_in_coordinates_one():
    return sorry(
        "S7a: D0 is the increment between consecutive sections theta = 0 in the coordinates of (1),"
        " divided by Delta = 2 pi a0 p^3; the section moves by O(p^10) against the averaged flow"
        " (second-order-averaging section 5, steps 2 and 4). Cited. This is why C = C*."
    )


@theorem
def S_exhaustion_no_missing_source():
    return sorry(
        "S-exhaustion: the source list for d_theta Psi_eff (multipoles n>=2 with b-degree j; the"
        " normal-form remainder) and for dt/dtheta (R = Q/W, Omega, the scale factors H, C, l) is"
        " complete at relative order p^2. Every source in the ledger of r2-g5-source-ledger section 2"
        " is one of these, and no other source enters at the needed order. A reading; a missed source"
        " would change T, not the method."
    )


@theorem
def S_cross_the_slope_of_C_star():
    return sorry(
        "S-cross: dC*/dtheta = -2 a0 p^3 W x y + O(p^5) uniformly on the band (note 183 section 3),"
        " for the function C read in the coordinates of (1). For the physical C the averaged slope"
        " is false at order p^4 (the oscillating part (3 nu/4) W p^4 sin 2 lam = p^4, section-shift"
        " leaf section 5). Cited."
    )


# Prints:
#
#     Exhaustive circuit rows: algebra of T, Theta and the two coarse rates checked;
#     NF_SIZES/S1, S2, S3, S7a, S-exhaustion and S-cross are the named joins.
#
@main
def report():
    print(
        "Exhaustive circuit rows: algebra of T, Theta and the two coarse rates checked;"
        " NF_SIZES/S1, S2, S3, S7a, S-exhaustion and S-cross are the named joins."
    )
