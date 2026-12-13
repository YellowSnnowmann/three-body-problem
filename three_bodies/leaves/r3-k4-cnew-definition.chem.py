"""Lemma r3-k4-cnew-definition: a definite function C_new, its domain, its norm and its constant K.

Second attempt. What this program checks (exact arithmetic, no floats):
  A. The exact remainder. With t = H o Phi - H and h1 = {H, G}, the task's C_new minus the sharp
     function C* (the formula C read in the coordinates of (1)) is
         R = -(rho + C*/H) (t - h1) + t^2 M / (2 rho H^2 (H + t))
     exactly. So every size claim on R is a claim on the one scalar H, and the quadratic part is
     p times a bounded factor: one power better than the Lie count.
  B. The constant K: the amplitude identity behind sup |{C, G}|.
  C. The chain generator G' is needed: the bare primitive leaves lam-dependence of weight 9.
  D. The circular part of the weight-12 second-order term is free of lam (a holomorphic argument
     on the space of circular inner orbits). So the lam-dependence of R at weight 12 has only
     two sources, the next generator and the eccentric pair.
It does NOT check the size estimates, the Lie remainder for H, or smoothness in p (named sorries).
Joins made by reading are listed at the top of the markdown file.
Sources: r2-g5-source-ledger sections 2, 3, 6, 7 (read); note 183 sections 1, 2 (read);
r2-g5-second-order-averaging section 6 (read); r3-k4-cnew-section-shift sections 2, 3 (read).
"""

from fractions import Fraction

from chemlean import *

# ---- A. The exact remainder R = C_new - C*.
# C(H) = (M - rho^2 H^2) / (2 rho H) at fixed M = |L|^2 - 1 (L is exact under Phi).
# C_old o Phi = C(H + t). C_new = C(H + t) - {C, G}, {C, G} = C'(H) h1 = -(rho + C/H) h1.


def _C(M, rho, H):
    return (M - rho**2 * H**2) / (2 * rho * H)


@theorem
def the_task_C_new_minus_C_star_is_a_linear_term_in_t_minus_h1_plus_an_exact_quadratic_term():
    """C(H + t) - C(H) + (rho + C(H)/H) h1 = -(rho + C(H)/H)(t - h1) + t^2 M / (2 rho H^2 (H + t)).
    For every M, h1, and rho > 0, H > 0, H + t > 0. This is R = C_new - C*, with no series."""
    M, rho, H, t, h1 = unknown("M"), unknown("rho"), unknown("H"), unknown("t"), unknown("h1")
    with given(rho > 0), given(H > 0), given(H + t > 0):
        c0 = _C(M, rho, H)
        lhs = _C(M, rho, H + t) - c0 + (rho + c0 / H) * h1
        rhs = -(rho + c0 / H) * (t - h1) + t**2 * M / (2 * rho * H**2 * (H + t))
        return show(lhs == rhs)


@theorem
def C_of_H_has_derivative_minus_rho_minus_C_over_H():
    """The case h1 = t of the theorem above: C(H + t) = C(H) - t (rho + C/H) + t^2 M / (2 rho H^2 (H + t)).
    So dC* = -(rho + C*/H) dH holds exactly at fixed |L| (E2 of the ledger, with no limit)."""
    M, rho, H, t = unknown("M"), unknown("rho"), unknown("H"), unknown("t")
    with given(rho > 0), given(H > 0), given(H + t > 0):
        c0 = _C(M, rho, H)
        return show(_C(M, rho, H + t) == c0 - t * (rho + c0 / H) + t**2 * M / (2 * rho * H**2 * (H + t)))


@theorem
def the_quadratic_coefficient_is_p_times_a_bounded_factor():
    """With |L| = rho kappa / p (kappa^2 = K, note 183) and H = kappa/p + h0:
    M / (2 rho H^2 (H + t)) = p (rho^2 kappa^2 - p^2) / (2 rho (kappa + p h0)^2 (kappa + p h0 + p t)).
    The right side is p times a factor that is smooth and bounded where kappa + p h0 and
    kappa + p h0 + p t stay away from 0. So t = O(p^6) makes the quadratic term O(p^13)."""
    p, kappa, rho, h0, t = unknown("p"), unknown("kappa"), unknown("rho"), unknown("h0"), unknown("t")
    with given(p > 0), given(kappa > 0), given(rho > 0), given(kappa + p * h0 > 0), given(kappa + p * h0 + p * t > 0):
        H = kappa / p + h0
        M = rho**2 * kappa**2 / p**2 - 1
        lhs = M / (2 * rho * H**2 * (H + t))
        rhs = p * (rho**2 * kappa**2 - p**2) / (2 * rho * (kappa + p * h0) ** 2 * (kappa + p * h0 + p * t))
        return show(lhs == rhs)


@theorem
def C_is_minus_rho_h0_to_leading_order_so_h0_is_order_p():
    """With |L| = rho kappa/p and H = kappa/p + h0: 2 rho H C = -rho^2 h0 (2 kappa/p + h0) - 1. Since
    C = sigma p + p^2 v = O(p) on the band, h0 = O(p): H = kappa/p + O(p), sharper than the O(1) of
    note 183. (Cleared of the denominator; the reading of sizes is by hand.)"""
    p, kappa, rho, h0 = unknown("p"), unknown("kappa"), unknown("rho"), unknown("h0")
    with given(p > 0):
        H = kappa / p + h0
        M = rho**2 * kappa**2 / p**2 - 1
        return show(M - rho**2 * H**2 == -(rho**2) * h0 * (2 * kappa / p + h0) - 1)


# ---- B. The constant K. delta = (1 + C/(rho H)) d_theta G, G6 = (3/8) P0 (A0 sin 2lam - B0 cos 2lam),
# |d_theta G6| <= (3/8) P0 sqrt(A0'^2 + B0'^2), A0 = c^2 x^2 - y^2, B0 = -2 c x y, x' = -y, y' = x.


def _d(poly):
    result = {}
    for (a, b), v in poly.items():
        if a:
            result[(a - 1, b + 1)] = result.get((a - 1, b + 1), 0) - a * v
        if b:
            result[(a + 1, b - 1)] = result.get((a + 1, b - 1), 0) + b * v
    return result


def _at_section(poly):
    return sum(v for (a, b), v in poly.items() if b == 0)


def _eval(poly, x, y):
    return sum(v * x**a * y**b for (a, b), v in poly.items())


@theorem
def the_squared_amplitude_of_the_displacement_is_four_times_c2_plus_t_times_one_minus_c2_squared():
    """On x^2 + y^2 = 1, with t = x^2 y^2: A0'^2 + B0'^2 = 4 [c^2 + t (1 - c^2)^2]. Checked at 24 exact
    points of the circle, ((1-s^2)/(1+s^2), 2s/(1+s^2)), and rational c. (Spot points of an identity
    whose proof is two lines: A0' = -2(1+c^2) x y, B0' = 2c (y^2 - x^2), checked symbolically below.)"""
    ok = True
    for c in (Fraction(0), Fraction(1, 10), Fraction(-3, 17), Fraction(1, 2)):
        for s in (Fraction(1, 3), Fraction(1), Fraction(2), Fraction(5, 4), Fraction(-7, 3), Fraction(1, 9)):
            x = (1 - s**2) / (1 + s**2)
            y = 2 * s / (1 + s**2)
            da = _eval(_d({(2, 0): c**2, (0, 2): Fraction(-1)}), x, y)
            db = _eval(_d({(1, 1): -2 * c}), x, y)
            ok = ok and (da**2 + db**2 == 4 * (c**2 + x**2 * y**2 * (1 - c**2) ** 2))
    return show(ok)


@theorem
def the_derivatives_of_A0_and_B0_in_theta():
    """d_theta A0 = -2 (1 + c^2) x y and d_theta B0 = 2 c (y^2 - x^2), as polynomials in x, y."""
    c = unknown("c")
    dA = _d({(2, 0): c**2, (0, 2): Fraction(-1)})
    dB = _d({(1, 1): -2 * c})
    okA = show(dA.get((1, 1), 0) == -2 * (1 + c**2)) and show(dA.get((2, 0), 0) == 0) and show(dA.get((0, 2), 0) == 0)
    okB = show(dB.get((0, 2), 0) == 2 * c) and show(dB.get((2, 0), 0) == -2 * c) and show(dB.get((1, 1), 0) == 0)
    return okA and okB


@theorem
def the_amplitude_is_largest_at_t_one_quarter_and_is_one_plus_c2():
    """(1 + c^2)^2/4 - [c^2 + t (1 - c^2)^2] = (1 - c^2)^2 (1/4 - t). So for 0 <= t = x^2 y^2 <= 1/4,
    sqrt(A0'^2 + B0'^2) <= 1 + c^2, with equality at x^2 y^2 = 1/4."""
    c, t = unknown("c"), unknown("t")
    return show((1 + c**2) ** 2 / 4 - (c**2 + t * (1 - c**2) ** 2) == (1 - c**2) ** 2 * (Fraction(1, 4) - t))


@theorem
def the_constants_of_K():
    """P0 = (4/3) a0 p^3 W thetadot, thetadot = sqrt(K) p^3 W^2, a0 sqrt(K) = 3 gamma/4: P0 = gamma p^6 W^3.
    K0 = (3/8) gamma (1 + A1)^3, and (3/8) 2^3 = 3 gives K0 < 3 gamma for A1 < 1."""
    gamma = unknown("gamma")
    return show(Fraction(4, 3) * (3 * gamma / 4) == gamma) and show(Fraction(3, 8) * 2**3 == 3)


@theorem
def at_the_section_the_displacement_is_three_quarters_P0_c_cos_two_lambda():
    """At x = 1, y = 0: A0' = 0 and B0' = -2c, so (3/8)(A0' sin 2lam - B0' cos 2lam) = (3/4) c cos 2lam.
    This is r3-k4-cnew-section-shift (3.2) and ledger section 6."""
    c = unknown("c")
    dA = _d({(2, 0): c**2, (0, 2): Fraction(-1)})
    dB = _d({(1, 1): -2 * c})
    return show(_at_section(dA) == 0) and show(_at_section(dB) == -2 * c)


# ---- C. The chain generator is needed.


@theorem
def the_weight_nine_term_of_C_new_is_not_zero_at_the_section():
    """{C, G_II} is (1 + C/(rho H)) d_theta G_II, and G_II is the primitive of omega d_theta G_I. At the
    section its cos 2lam coefficient carries d_theta^2 A0 = -2 (1 + c^2), never zero. So a C_new built
    with G_I alone keeps lam-dependence of weight 9."""
    c = unknown("c")
    return show(_at_section(_d(_d({(2, 0): c**2, (0, 2): Fraction(-1)}))) == -2 * (1 + c**2))


@theorem
def the_weights_of_G_below_twelve():
    """Psi_osc weights 6, 8, 10 (J-weights); the chain adds 3; brackets of two corrections start at 12."""
    osc = {6, 8, 10}
    chain = {w + 3 for w in osc}
    below = sorted(w for w in osc | chain if w < 12)
    return show(below == [6, 8, 9, 10, 11]) and show(min(2 * w for w in osc) == 12)


# ---- D. The circular part of the second-order term has no lam.
# Circular inner orbits: r = I^2 q, v = q_perp / I (unit inner GM), q = R e1, q_perp = R e2, k = R e3.
# Complex position q_c = q + i q_perp. Left-invariant fields X_a: X_a q_c = R (e_a x (e1 + i e2)).
# Complex 3-vectors are pairs (re, im) of 3-tuples.


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _ccross(a, v):
    """Real vector a times complex vector v."""
    return (_cross(a, v[0]), _cross(a, v[1]))


E1, E2, E3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
ZERO = (0, 0, 0)
QC = (E1, E2)  # e1 + i e2


def _times_i(v):
    return (tuple(-x for x in v[1]), v[0])


def _neg(v):
    return (tuple(-x for x in v[0]), tuple(-x for x in v[1]))


@theorem
def the_three_rotation_fields_on_the_complex_position():
    """e1 x q_c = i e3, e2 x q_c = -e3, e3 x q_c = -i q_c. Hence X2 q_c = i X1 q_c (both along k), and
    X3 = d/dlam multiplies q_c by -i."""
    ok1 = _ccross(E1, QC) == (ZERO, E3)
    ok2 = _ccross(E2, QC) == ((0, 0, -1), ZERO)
    ok3 = _ccross(E3, QC) == _neg(_times_i(QC))
    ok4 = _ccross(E2, QC) == _times_i(_ccross(E1, QC))
    return show(ok1 and ok2 and ok3 and ok4)


@theorem
def the_canonical_form_on_circular_orbits_is_I_alpha3():
    """p.dr with r = I^2 q, v = q_perp/I: (q_perp/I).(2 I dI q + I^2 dq) = I q_perp.dq, and at the frame
    q = e1, q_perp = e2 with dq = alpha x e1 (alpha the left Maurer-Cartan form): q_perp.dq = alpha3.
    So the form is I alpha3, and omega = d(I alpha3) has only dI ^ alpha3 and alpha1 ^ alpha2 parts."""
    a1, a2, a3, I, dI = unknown("a1"), unknown("a2"), unknown("a3"), unknown("I"), unknown("dI")
    with given(I > 0):
        dq = _cross((a1, a2, a3), E1)
        qperp = E2
        q = E1
        lhs = sum(qperp[j] / I * (2 * I * dI * q[j] + I**2 * dq[j]) for j in range(3))
        return show(lhs == I * a3)


def _cmul(u, w):
    return (u[0] * w[0] - u[1] * w[1], u[0] * w[1] + u[1] * w[0])


def _csub(u, w):
    return (u[0] - w[0], u[1] - w[1])


@theorem
def two_holomorphic_functions_have_zero_alpha1_alpha2_bracket():
    """If X2 f = i X1 f and X2 g = i X1 g (true for any polynomial in q_c, by the theorem above and the
    chain rule), then X1 f X2 g - X2 f X1 g = 0, for every complex X1 f = u, X1 g = w."""
    u = (unknown("ur"), unknown("ui"))
    w = (unknown("wr"), unknown("wi"))
    i = (0, 1)
    expr = _csub(_cmul(u, _cmul(i, w)), _cmul(_cmul(i, u), w))
    return show(expr[0] == 0) and show(expr[1] == 0)


@theorem
def two_quadratic_holomorphic_functions_with_one_I_factor_have_zero_lam_I_bracket():
    """f = P(I) phi, g = P(I) psi, phi, psi quadratic in q_c: X3 f = -2i f, X3 g = -2i g. Then
    X3 f d_I g - d_I f X3 g = (-2i P phi)(P' psi) - (P' phi)(-2i P psi) = 0."""
    phi = (unknown("phr"), unknown("phi_i"))
    psi = (unknown("psr"), unknown("psi_i"))
    P, dP = unknown("P"), unknown("dP")
    m2i = (0, -2)
    Pphi = (P * phi[0], P * phi[1])
    Ppsi = (P * psi[0], P * psi[1])
    dPphi = (dP * phi[0], dP * phi[1])
    dPpsi = (dP * psi[0], dP * psi[1])
    expr = _csub(_cmul(_cmul(m2i, Pphi), dPpsi), _cmul(dPphi, _cmul(m2i, Ppsi)))
    return show(expr[0] == 0) and show(expr[1] == 0)


@theorem
def with_different_I_factors_the_charge_four_term_survives():
    """Contrast (why the energy still has a weight-12 lam-oscillation): Psi_osc6 has factor I^4 and
    G6 = S Psi_osc6 has I^4 / n = I^7. Then P_a P_b' - P_a' P_b = I^4 (7 I^6) - (4 I^3) I^7 = 3 I^10 != 0."""
    I = unknown("I")
    return show(I**4 * (7 * I**6) - (4 * I**3) * I**7 == 3 * I**10)


# ---- E. Named hand joins.


@theorem
def S_lie_the_map_Phi_exists_with_the_listed_generators_on_a_shrinking_domain():
    return sorry(
        "S-lie: the time-one maps of G = G_I + G_II (weights 6 to 11) and of finitely many later generators"
        " (weight 12 and more) exist on the shrunk domain D_k and are smooth, canonical and rotation invariant"
        " (note 183 section 1 states it; second-order-averaging section 4 does two generators by Cauchy)"
    )


@theorem
def S_K_the_sup_of_the_first_displacement_is_K0_times_one_plus_O_p2():
    return sorry(
        "S-K: sup |{C, G}| <= K0 p^6 (1 + O(p^2)), K0 = (3/8) gamma (1 + A1)^3: the weight 6 part is the"
        " circular quadrupole with the amplitude shown above; the weights 8, 10 and the eccentric parts are"
        " O(p^2) relative and G_II is O(p^3) relative (sizes of r3-k4-cnew-section-shift, constants not carried)"
    )


@theorem
def S_H_the_Lie_remainder_of_the_one_function_H():
    return sorry(
        "S-H: with t = H o Phi - H and h1 = {H, G} = -R_m G / rho: ||t - h1||_{k, D_k} <= K_H p^12 and"
        " ||t||_{k, D_k} <= K_t p^6 (Taylor's formula with integral remainder for the time-one maps, the bracket"
        " factor p/rho of note 183 in the outer variables, Cauchy on the shrunk domains)"
    )


@theorem
def S_ecc_the_eccentric_pair_part_of_the_weight_twelve_term():
    return sorry(
        "S-ecc: the part of (1/2){{H, G8}, G8} from the inner eccentricity pair (b-linear parts of the weight 8"
        " generator, each with b-derivative of size p^6) has weight 12; its lam-dependence is not computed"
    )


@theorem
def S_p_the_expansions_are_smooth_in_p():
    return sorry(
        "S-p: the weight expansions of Psi_osc, the operators S and ad(rho B), and so G and Phi, are smooth"
        " (analytic: H21 J6) in p at fixed scaled coordinates, uniformly on D_k"
    )


@theorem
def S_D0_the_return_increment_of_the_remainder_loses_p_cubed_per_derivative():
    return sorry(
        "S-D0: for the lam-dependent part of R (weight 12), [R(P z) - R(z)] / (2 pi a0 p^3) is O(p^9) in C^0 and"
        " O(p^(9 - 3j)) in C^j, because lam(P z) - lam(z) = n T(z) with T = O(p^-3) of slope O(p^-3) in z."
        " An upper bound only"
    )


# Prints:
#
#     C_new = C* + R,  R = -(rho + C*/H)(t - {H,G}) + t^2 M / (2 rho H^2 (H + t))
#
@main
def summary():
    print("C_new = C* + R,  R = -(rho + C*/H)(t - {H,G}) + t^2 M / (2 rho H^2 (H + t))")
