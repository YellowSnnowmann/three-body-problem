"""Exact algebra beside b4-p-parabolic-c3-first-rung-explicit-remainder.md.

This program checks, by exact arithmetic on symbols and rationals, the algebra that the
first-rung estimate FR1 and its new first-order adiabatic input AD-1 reduce to:

  1. The energy route. The outer Jacobi energy `(mu_out/2) F = mu_out (|V|^2/2 - K/R)` changes
     only by the tidal power `mu_out V.T`, so on the critical shot `F(0) = -2 int V.T dt`. With the
     coupling ratio `m3 mu/mu_out = K mu/m` and the quadrupole `W_2 = -(m3 mu/2) Q / S^3`,
     `Phi = S F(0) = -<W_2>(0) + ... = d_4 S^-2 + ...` with `d_4 = (K mu/m) <Q>`.
  2. The orbit mean `<q q>` of a Kepler ellipse for three Pythagorean eccentricities, and the
     closed form `d_4 = (K mu a^2/(2m))[1 - 6|A|^2 - 3(s.e)^2/(ma) + 15(A.e)^2]`.
  3. The signs: circular 1:3 binary in its plane `d_4 = 9/16` (= `+3/64` in e0 units); seen from
     the pole `d_4 = -9/8`.
  4. The order table: `d_5 = 0`, so the first correction after `d_4 S^-2` is at `S^-3` (octupole).
  5. NEW (the adiabatic decomposition). If `dE_in/dt = -nu dW/dl`, then the one-step integration by
     parts gives `E_in(inf) - E_in(0) - W(0) = -<W>(0) + I`, with `I = int (dg/dslow).rates dt`,
     `g = W - <W>`. The `I` is `O(S^(-9/2))` (below the octupole `O(S^-4)`), so the first
     correction to `Phi - d_4 S^-2` is the octupole `d_6 S^-3`, and the rest is `O(S^(-7/2))`.
  6. NEW. The octupole weight `sum m_i beta_i^3 = mu (m2 - m1)/m = mu kappa_3`; the octupole
     coefficient `d_6 = (2K mu/m) kappa_3 Q_3`, bounded by `(2K mu/m)|kappa_3|(2 a_max)^3`.
  7. NEW. The order comparison: with `u = S^(-1/2) <= u0 = S0^(-1/2)`, the `S^(-9/2)` integral is
     below the octupole `S^-4` (it is `u^9 <= u^8`), and `(2S/mu_out) S^(-9/2) = (2/mu_out)
     S^(-7/2)`.
  8. The C_5 assembly and the descent: `|Phi - d_4 S^-2| <= (D_6 + C_1 S0^(-1/2)) S^-3`, and on
     `D = 0` with `d_4 != 0` this gives the LINEAR threshold `S <= C_5/|d_4|`.

Named steps that are hand proofs (not run, listed in the markdown): H16 and J1-J9 (the H
interface, read from note 16 and the stable-manifold leaf), and AD-1, the first-order adiabatic
lemma (section 3 of the markdown; its coupling estimate is now proved in regular inner-shape
variables, section 3.3, via the Poisson-bracket cancellation {g, W} = -{<W>, W} = O(R^-6)). This
program has NO sorry: it is the exact algebra only. Sources and read status are in the markdown.
No float is used.
"""

from fractions import Fraction as Frac

from chemlean import *


def must(claim: bool) -> bool:
    """Exact arithmetic claim. `show` ignores a False bool, so fail loudly."""
    if not claim:
        raise AssertionError("exact claim is false")
    return True


# ================================================================== 1. the energy route


@theorem
def the_coupling_ratio_is_K_mu_over_m():
    """mu_in = m1 m2 / m, mu_out = m m3 / K, K = m + m3, so m3 mu_in / mu_out = K mu_in / m."""
    m1, m2, m3 = (unknown(x, above=0) for x in ("m1", "m2", "m3"))
    m = m1 + m2
    k = m + m3
    mu_in = m1 * m2 / m
    mu_out = m * m3 / k
    return show(m3 * mu_in / mu_out == k * mu_in / m)


@theorem
def the_quadrupole_enters_as_d4_over_S_squared():
    """W_2(0) = -(m3 mu/2) Q / S^3, Q = 3(q.e)^2 - q^2. Phi = (2S/mu_out)(-W_2(0)) + ... =
    (K mu/m) Q / S^2. Averaging Q over the inner phase gives d_4 / S^2."""
    m1, m2, m3 = (unknown(x, above=0) for x in ("m1", "m2", "m3"))
    Qform = unknown("Qform")
    S = unknown("S", above=0)
    m = m1 + m2
    k = m + m3
    mu = m1 * m2 / m
    mu_out = m * m3 / k
    lhs = (2 * S / mu_out) * (m3 * mu / 2) * Qform / S**3
    return show(lhs == (k * mu / m) * Qform / S**2)


# ================================================================== 2. the orbit mean


def _double_factorial(n):
    out = 1
    while n > 1:
        out *= n
        n -= 2
    return out


def _mean_over_E(i, j):
    if i % 2 or j % 2:
        return Frac(0)
    return Frac(_double_factorial(i - 1) * _double_factorial(j - 1), _double_factorial(i + j))


def _mean_over_M(poly, ecc):
    total = Frac(0)
    for (i, j), c in poly.items():
        total += c * _mean_over_E(i, j) - c * ecc * _mean_over_E(i + 1, j)
    return total


def _mean_qq(a, ecc, root):
    xx = {(2, 0): a * a, (1, 0): -2 * a * a * ecc, (0, 0): a * a * ecc * ecc}
    yy = {(0, 2): a * a * root * root}
    xy = {(1, 1): a * a * root, (0, 1): -a * a * ecc * root}
    return _mean_over_M(xx, ecc), _mean_over_M(yy, ecc), _mean_over_M(xy, ecc)


PYTHAGOREAN = [(Frac(3, 5), Frac(4, 5)), (Frac(5, 13), Frac(12, 13)), (Frac(8, 17), Frac(15, 17))]


@theorem
def the_orbit_mean_of_q_q_is_known_exactly():
    """<x^2> = a^2(1 + 4e^2)/2 along the major axis, <y^2> = a^2(1 - e^2)/2, <xy> = 0,
    exact for a = 7/3 and three eccentricities with rational sqrt(1 - e^2)."""
    a = Frac(7, 3)
    for ecc, root in PYTHAGOREAN:
        must(root * root == 1 - ecc * ecc)
        xx, yy, xy = _mean_qq(a, ecc, root)
        must(xx == a * a * (1 + 4 * ecc * ecc) / 2)
        must(yy == a * a * (1 - ecc * ecc) / 2)
        must(xy == 0)
    return True


@theorem
def the_leading_coefficient_has_the_closed_form():
    """3 e.<q q>.e - tr<q q> = (a^2/2)(1 - 6e^2 - 3 sigma + 15 alpha), sigma = (s.e)^2/(ma),
    alpha = (A.e)^2."""
    a, ecc2, sigma, alpha = (unknown(x) for x in ("a", "ecc2", "sigma", "alpha"))
    quad = (a**2 / 2) * ((1 - ecc2) - sigma + 5 * alpha)
    trace = (a**2 / 2) * (3 * (1 - ecc2) - (1 - ecc2) + 5 * ecc2)
    return show(3 * quad - trace == (a**2 / 2) * (1 - 6 * ecc2 - 3 * sigma + 15 * alpha))


# ================================================================== 3. the signs


M1, M2, M3 = Frac(1), Frac(3), Frac(2)
M_IN = M1 + M2
K_TOT = M_IN + M3
MU_IN = M1 * M2 / M_IN
D4_PLANE = (K_TOT * MU_IN / M_IN) * Frac(1, 2)


@theorem
def the_circular_one_three_binary_is_nine_sixteenths():
    """In the orbit plane: d_4 = (K mu/m)(a^2/2) = 6(3/4)/4(1/2) = 9/16, positive."""
    return show(Frac(9, 16) == D4_PLANE) and show(D4_PLANE > 0)


@theorem
def in_e0_units_that_is_plus_three_sixty_fourths():
    """e0 = S F(0)/(2K) = d_4/(2K) S^-2 = (9/16)/12 S^-2 = +3/64 S^-2."""
    return show(Frac(3, 64) == D4_PLANE / (2 * K_TOT)) and show(D4_PLANE / (2 * K_TOT) > 0)


@theorem
def the_polar_view_of_the_same_binary_is_negative():
    """Seen from the pole (s.e)^2 = m a, bracket 1 - 3 = -2, d_4 = -9/8, negative."""
    polar_bracket = 1 - 3
    d4_polar = (K_TOT * MU_IN / M_IN) * Frac(1, 2) * polar_bracket
    return show(polar_bracket == -2) and show(d4_polar == Frac(-9, 8)) and show(d4_polar < 0)


# ================================================================== 4. the order table


@theorem
def no_S_to_the_five_halves_term_so_the_first_correction_is_S_cubed():
    """Indices k in S F(0): multipoles 2(n+1) = 4, 6, 8, ...; Lie-bracket radial steps 7, 10, ...;
    tangential (V_perp = b/S) steps 8, 11, ... None is 5, so d_5 = 0; the first index above 4 is
    6."""
    multipole = {2 * (n + 1) for n in range(1, 8)}
    phase = {7 + 3 * j for j in range(0, 6)}
    perp = {8 + 3 * j for j in range(0, 6)}
    allk = multipole | phase | perp
    return (
        show(5 not in allk)
        and show(min(k for k in allk if k > 4) == 6)
        and show({4, 6, 7, 8} <= allk)
    )


@theorem
def the_octupole_vanishes_on_a_circular_inner_orbit():
    """The k = 6 coefficient is kappa_3 Q_3 and Q_3 = e(Np G) carries the inner eccentricity as a
    factor, so a circular inner orbit has d_6 = 0 and the first correction is the phase term."""
    e, NpG = unknown("e"), unknown("NpG")
    Q3 = e * NpG
    with given(e == 0):
        return show(Q3 == 0)


# ================================================================== 5. AD-1 decomposition (new)


@theorem
def the_integration_by_parts_splits_off_the_mean_coupling():
    """One step: dE_in/dt = -nu dW/dl, so E_in(inf) - E_in(0) = g0 + I with g0 = W0 - Wbar
    (Wbar = <W>, the l-mean) and I = int (dg/dslow).rates dt. Hence
    E_in(inf) - E_in(0) - W0 + Wbar = I: the instantaneous coupling W0 cancels and the bookkeeping
    leaves exactly the adiabatic integral I. This is the algebraic core of (K1') in the corrected
    form AD-1."""
    g0, Iad, W0, Wbar = (unknown(x) for x in ("g0", "Iad", "W0", "Wbar"))
    with given(g0 == W0 - Wbar):
        return show((g0 + Iad) - W0 + Wbar == Iad)


@theorem
def the_adiabatic_integral_is_below_the_octupole():
    """With u = S^(-1/2), S^(-9/2) = u^9 and S^-4 = u^8. For S >= 1 (u <= 1, u >= 0) u^9 <= u^8.
    So the adiabatic integral I = O(S^(-9/2)) is strictly below the octupole <W_3> = O(S^-4):
    the first correction to Phi - d_4 S^-2 is d_6 S^-3, and the next is O(S^(-7/2))."""
    u = unknown("u", above=0)
    with given(u <= 1):
        return show(u**9 <= u**8)


@theorem
def scaling_the_adiabatic_integral_gives_S_to_the_minus_three_halves():
    """(2S/mu_out) * S^(-9/2) = (2/mu_out) S^(-7/2). The prefactor 2S/mu_out of the energy identity
    turns the O(S^-9/2) integral into the O(S^-7/2) remainder, one half-power above the octupole
    d_6 S^-3."""
    u, mu_out = unknown("u", above=0), unknown("mu_out", above=0)
    # u = S^(-1/2), so S = 1/u^2, S^(-9/2) = u^9, S^(-7/2) = u^7.
    return show((2 * (1 / u**2) / mu_out) * u**9 == (2 / mu_out) * u**7)


@theorem
def the_regular_variable_drift_integrates_to_two_ninths():
    """The coupling (element) drift in regular inner-shape variables (a, A, s). Each of
    |d g/d(a,A,s)|, both built from the same multipoles, is O(R^-3) (the dipole cancels), and each
    shape rate {a,W}, {A,W}, {s,W} is O(R^-3); the integrand is therefore O(R^-6), with no 1/ecc.
    With the radial law R' >= R^(-1/2), dt <= R^(1/2) dR, so

        int_S^inf R^-6 dt <= int_S^inf R^(-11/2) dR = (2/9) S^(-9/2).

    The antiderivative of R^(-11/2) is R^(-9/2)/(-9/2), and the definite integral from S to
    infinity leaves +2/9: exact rational arithmetic, the exponent and constant used in (3.5) of
    the markdown."""
    drift_order = Frac(-3) + Frac(-3)  # shape derivative O(R^-3) times shape rate O(R^-3)
    antiderivative_coefficient = 1 / (Frac(-11, 2) + 1)  # 1 / (-9/2) = -2/9
    return (
        must(drift_order == Frac(-6))
        and must(antiderivative_coefficient == Frac(-2, 9))
        and must(-antiderivative_coefficient == Frac(2, 9))
    )


@theorem
def the_octupole_weight_is_mu_times_kappa_three():
    """sum_i m_i beta_i^3 with beta_1 = m2/m, beta_2 = -m1/m:
    m1(m2/m)^3 + m2(-m1/m)^3 = m1 m2 (m2 - m1)/m^2 = mu (m2-m1)/m = mu kappa_3. So W_3 carries
    kappa_3 = (m2-m1)/m, which is zero exactly for equal inner masses."""
    m1, m2 = (unknown(x, above=0) for x in ("m1", "m2"))
    m = m1 + m2
    b1 = m2 / m
    b2 = -m1 / m
    w3 = m1 * b1**3 + m2 * b2**3
    mu = m1 * m2 / m
    kappa3 = (m2 - m1) / m
    return show(w3 == mu * kappa3)


@theorem
def d6_is_the_octupole_mean_and_is_bounded():
    """d_6 = (2K mu/m) kappa_3 Q_3 with Q_3 = <|q|^3 P_3(q.N/|q|)>. On the box, |q| <= 2 a_max and
    |P_3| <= 1, so |Q_3| <= (2 a_max)^3 and, with |kappa_3| <= 1,
    |d_6| <= D_6 := (2K mu/m)(2 a_max)^3. This is the explicit box constant D_6 = sup_K |d_6|."""
    m1, m2, m3 = (unknown(x, above=0) for x in ("m1", "m2", "m3"))
    K = m1 + m2 + m3
    m = m1 + m2
    mu = m1 * m2 / m
    kmax, qmax = unknown("kmax", above=0), unknown("qmax", above=0)
    kappa3, Q3 = unknown("kappa3"), unknown("Q3")
    d6 = (2 * K * mu / m) * kappa3 * Q3
    D6 = (2 * K * mu / m) * kmax * qmax
    with given(kappa3 >= -kmax, kappa3 <= kmax, Q3 >= -qmax, Q3 <= qmax):  # noqa: SIM300
        return show(d6 <= D6) and show(d6 >= -D6)


# ================================================================== 6. the C_5 assembly


@theorem
def C5_assembles_from_the_box_and_the_first_order_remainder():
    """With |d_6| <= D_6, |rho| <= C_1 S^(-7/2), u = S^(-1/2) <= u0 = S0^(-1/2):
    |Phi - d_4 S^-2| <= D_6 u^6 + C_1 u^7 <= (D_6 + C_1 u0) u^6 = C_5 S^-3, C_5 = D_6 +
    C_1 S0^(-1/2)."""
    d6 = unknown("d6")
    D6 = unknown("D6", above=0)
    C1 = unknown("C1", above=0)
    u = unknown("u", above=0)
    u0 = unknown("u0", above=0)
    with given(u <= u0, C1 >= 0, d6 <= D6, d6 >= -D6):
        return show(d6 * u**6 + C1 * u**7 <= (D6 + C1 * u0) * u**6)


@theorem
def the_circular_one_three_leading_remainder_is_explicit():
    """For the circular 1:3 binary the first correction is the phase term d_7 S^(-7/2) =
    (81/32) x y v S^-3 in S F, |xy| <= 1/2, v = R'(0) < 3/sqrt(S0); so |d_7| S0^(-1/2) <=
    (81/32)(1/2)(3/S0) = 243/(64 S0), an explicit rational piece of C_1."""
    coeff = Frac(81, 32) * Frac(1, 2) * Frac(3)
    return show(coeff == Frac(243, 64))


# ================================================================== 7. the descent, D = 0


@theorem
def on_D_zero_Delta_is_minus_Phi():
    """D = S w - 2K = 0 and Delta = D - Phi, so on D = 0 the defect is Delta = -Phi; x in Sigma
    iff Phi = 0."""
    D, Phi = unknown("D"), unknown("Phi")
    with given(D == 0):
        return show(D - Phi == -Phi)


@theorem
def the_S_cubed_remainder_gives_a_linear_threshold():
    """D = 0, Phi = d_4 S^-2 + rho, |rho| <= C_5 S^-3, d_4 > 0. Phi = 0 would force
    d_4/S^2 <= C_5/S^3, i.e. d_4 S <= C_5. So S > C_5/d_4 excludes Sigma, with the LINEAR threshold
    S <= C_5/d_4, free of the arithmetic of S."""
    d4, C5, S = unknown("d4", above=0), unknown("C5", above=0), unknown("S", above=0)
    with given(C5 / d4 < S):
        return show(d4 * S > C5)


# ================================================================== 8. Legendre weights


@theorem
def the_legendre_weights_are_m_zero_mu_and_mu_kappa4():
    """sum_i m_i (-beta_i)^l, beta_1 = m2/m, beta_2 = -m1/m: l = 0 gives m, l = 1 gives 0,
    l = 2 gives mu, l = 3 gives mu kappa_3, l = 4 gives mu kappa_4, kappa_4 = 1 - 3 m1 m2/m^2."""
    m1, m2 = (unknown(x, above=0) for x in ("m1", "m2"))
    m = m1 + m2
    b1 = m2 / m
    b2 = -m1 / m
    l0 = m1 + m2
    l1 = m1 * (-b1) + m2 * (-b2)
    l2 = m1 * b1**2 + m2 * b2**2
    l3 = m1 * b1**3 + m2 * b2**3
    l4 = m1 * b1**4 + m2 * b2**4
    mu = m1 * m2 / m
    kappa3 = (m2 - m1) / m
    kappa4 = 1 - 3 * m1 * m2 / m**2
    return (
        show(l0 == m)
        and show(l1 == 0)
        and show(l2 == mu)
        and show(l3 == mu * kappa3)
        and show(l4 == mu * kappa4)
    )


# Prints:
#
#     first rung, explicit remainder: d_4 signs (9/16, +3/64, -9/8), d_5 = 0, the adiabatic
#     decomposition E_in(inf)-E_in(0)-W0+Wbar = I, I = O(S^-9/2) below the octupole, the regular
#     drift integral 2/9 S^(-9/2) (no 1/ecc), the octupole weight mu kappa_3 and bound
#     D_6 = (2K mu/m)(2 a_max)^3, C_5 = D_6 + C_1 S0^(-1/2), and the linear descent
#     S <= C_5/|d_4|. No sorry: AD-1 is hand-proved in regular variables, H16 is read, not run.
#
@main
def show_it():
    print(
        "first rung, explicit remainder: d_4 signs (9/16, +3/64, -9/8), d_5 = 0, the adiabatic "
        "decomposition E_in(inf)-E_in(0)-W0+Wbar = I, I = O(S^-9/2) below the octupole, the "
        "regular drift integral (2/9) S^(-9/2) with no 1/ecc, the octupole weight mu kappa_3 "
        "and bound D_6 = (2K mu/m)(2 a_max)^3, C_5 = D_6 + C_1 S0^(-1/2), and the linear descent "
        "S <= C_5/|d_4|. No sorry: AD-1 is hand-proved in regular variables; H16 is read, not run."
    )
