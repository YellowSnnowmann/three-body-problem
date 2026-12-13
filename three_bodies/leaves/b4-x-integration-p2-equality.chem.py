"""Exact algebra beside b4-x-integration-p2-equality.md.

This program checks, by exact arithmetic on symbols and rationals:

  1. The energy route: F' = 2 V.T, and m3 mu_in / mu_out = K mu_in / m, so the leading
     term of Phi = S F(0) is (K mu / m) <3 (q.e)^2 - q^2> / S^2 = d_4 / S^2.
  2. The orbit mean <q q> of a Kepler ellipse for three Pythagorean eccentricities, and the
     closed form d_4 = (K mu a^2 / (2 m)) [1 - 6 |A|^2 - 3 (s.e)^2 / (m a) + 15 (A.e)^2].
  3. The circular 1:3 binary: d_4 = 9/16 in S F units, +3/64 in e0 units (plus sign), and the
     polar view d_4 = -9/8 (minus sign). Both stated d_4 signs, reproduced.
  4. The order table: no S^(-5/2) term (d_5 = 0), so the first correction after d_4 S^-2 is at
     S^-3 (the octupole d_6). This is what makes the first-rung remainder S^-3, not S^(-5/2),
     and it is used directly by the descent.
  5. The descent arithmetic: an S^-3 remainder gives the LINEAR threshold S <= C_5/|d_4|; an
     S^(-5/2) remainder gives only the QUADRATIC threshold S <= (C_4/|d_4|)^2. So d_5 = 0
     improves s1-l3's threshold by a power S^(1/2).
  6. The C_5 assembly: |Phi - d_4 S^-2| <= |d_6| S^-3 + C_1 S^(-7/2) <= (sup|d_6| +
     C_1 S0^(-1/2)) S^-3 for S >= S0, and the worked circular 1:3 leading piece.
  7. Legendre weights sum_i m_i (-beta_i)^l for l = 0, 1, 2, 4 (dipole cancels, l = 2 gives mu,
     l = 4 gives mu kappa_4).
  8. The l5 cancelling point: its inner energy and spin are bounded away from zero, the octupole
     (d_6) vanishes on a circular orbit, and its outer periapse h^2/(2K) sits inside the binary.

Named sorry (read, not run): NF_1, the first-order normal form / first-order adiabatic bound on
the inner action along the critical shot, whose remainder is what pins C_5. Joins by reading are
listed in the markdown; the main ones are H16 and J1-J9 (s1-l1), and the energy identity (K1).

Sources and their read status are in the markdown. No float is used here.
"""

from fractions import Fraction as Frac

from chemlean import *


def must(claim: bool) -> bool:
    """Exact arithmetic claim. `show` ignores a False bool, so fail loudly."""
    if not claim:
        raise AssertionError("exact claim is false")
    return True


# ================================================================== 1. energy route


@theorem
def the_outer_energy_changes_only_by_the_tidal_power():
    """(mu_out/2) F = mu_out (|V|^2/2 - K/R). d/dt = mu_out V.V' + mu_out K R'/R^2; V' = -K Y/R^3 + T,
    V.Y = R R', so the two Kepler pieces cancel and d/dt = mu_out V.T. With F(infinity) = 0 this
    gives (mu_out/2) F(0) = -mu_out int V.T dt, i.e. the energy identity F(0) = -2 int V.T dt."""
    K, Vg, VT = unknown("K"), unknown("Vg"), unknown("VT")
    return show(2 * (-K * Vg + VT) + 2 * K * Vg == 2 * VT)


@theorem
def the_coupling_ratio_is_K_mu_over_m():
    """Jacobi masses mu_in = m1 m2 / m, mu_out = m m3 / K, K = m + m3. Then m3 mu_in / mu_out = K mu_in / m."""
    m1, m2, m3 = (unknown(x, above=0) for x in ("m1", "m2", "m3"))
    m = m1 + m2
    k = m + m3
    mu_in = m1 * m2 / m
    mu_out = m * m3 / k
    return show(m3 * mu_in / mu_out == k * mu_in / m)


@theorem
def the_quadrupole_enters_as_d4_over_S_squared():
    """W_2(0) = -(m3 mu / 2) Qform / S^3 with Qform = 3 (q.e)^2 - q^2, and Phi = S F(0) = -(2S/mu_out) W_2(0)
    + ... so the quadrupole contributes (2S/mu_out)(m3 mu/2) Qform / S^3 = (K mu/m) Qform / S^2.
    Averaging Qform over the inner phase gives d_4 / S^2."""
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
    """<x^2> = a^2 (1 + 4 ecc^2)/2 along the major axis, <y^2> = a^2 (1 - ecc^2)/2, <x y> = 0,
    exact for a = 7/3 and three eccentricities with rational sqrt(1 - ecc^2)."""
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
    """3 e.<q q>.e - tr<q q> = (a^2/2)(1 - 6 ecc^2 - 3 sigma + 15 alpha), sigma = (s.e)^2/(m a),
    alpha = (A.e)^2, so d_4 = (K mu a^2/(2m))(1 - 6 |A|^2 - 3 (s.e)^2/(m a) + 15 (A.e)^2)."""
    a, ecc2, sigma, alpha = (unknown(x) for x in ("a", "ecc2", "sigma", "alpha"))
    quad = (a**2 / 2) * ((1 - ecc2) - sigma + 5 * alpha)
    trace = (a**2 / 2) * (3 * (1 - ecc2) - (1 - ecc2) + 5 * ecc2)
    return show(3 * quad - trace == (a**2 / 2) * (1 - 6 * ecc2 - 3 * sigma + 15 * alpha))


@theorem
def the_orbit_plane_coefficient_is_one_plus_nine_ecc_squared():
    """e = A/|A|, s.e = 0: (a^2/2)(1 + 9 ecc^2) = 3<x^2> - <r^2>. Exact for the same three ecc."""
    a = Frac(7, 3)
    for ecc, root in PYTHAGOREAN:
        xx, yy, _ = _mean_qq(a, ecc, root)
        must(3 * xx - (xx + yy) == (a * a / 2) * (1 + 9 * ecc**2))
    return True


# ================================================================== 3. the circular 1:3 binary signs

M1, M2, M3 = Frac(1), Frac(3), Frac(2)
M_IN = M1 + M2
K_TOT = M_IN + M3
MU_IN = M1 * M2 / M_IN
NU = 2
D4_PLANE = (K_TOT * MU_IN / M_IN) * Frac(1, 2)  # (K mu/m)(a^2/2), a = 1, circular in its plane


@theorem
def the_circular_one_three_binary_is_nine_sixteenths():
    """In the orbit plane: d_4 = (K mu/m)(a^2/2) = 6 (3/4)/4 (1/2) = 9/16. The stated d_4 sign, +."""
    return show(Frac(9, 16) == D4_PLANE) and show(D4_PLANE > 0)


@theorem
def in_e0_units_that_is_plus_three_sixty_fourths():
    """e0 = S F(0)/(2K) = d_4/(2K) S^-2 = (9/16)/12 S^-2 = +3/64 S^-2. The sign is plus."""
    return show(Frac(3, 64) == D4_PLANE / (2 * K_TOT)) and show(D4_PLANE / (2 * K_TOT) > 0)


@theorem
def the_polar_view_of_the_same_binary_is_negative():
    """Seen from the pole: (s.e)^2 = m a, so the bracket is 1 - 3 = -2 and d_4 = -9/8. The other
    stated d_4 sign, minus. The polar start needs a smaller speed."""
    polar_bracket = 1 - 3  # (s.e)^2/(m a) = 1
    d4_polar = (K_TOT * MU_IN / M_IN) * Frac(1, 2) * polar_bracket
    return show(polar_bracket == -2) and show(d4_polar == Frac(-9, 8)) and show(d4_polar < 0)


# ================================================================== 4. the order table, d_5 = 0


@theorem
def no_S_to_the_five_halves_term_so_the_first_correction_is_S_cubed():
    """Indices k in S F(0): multipoles 2(n+1) = 4, 6, 8, ...; a Lie bracket with H_out gains 3 in k,
    phase terms at 7, 10, ...; an extra V_perp = b/S at 8, 11, ... None is 5, so d_5 = 0. The first
    index above 4 is 6, i.e. S^-3, which is the octupole d_6."""
    multipole = {2 * (n + 1) for n in range(1, 8)}  # 4, 6, 8, 10, ...
    phase = {7 + 3 * j for j in range(0, 6)}  # 7, 10, 13, ...
    perp = {8 + 3 * j for j in range(0, 6)}  # 8, 11, 14, ...
    allk = multipole | phase | perp
    return (
        show(5 not in allk)  # d_5 = 0
        and show(min(k for k in allk if k > 4) == 6)  # first correction at k = 6, S^-3
        and show({4, 6, 7, 8} <= allk)
    )


@theorem
def the_octupole_vanishes_on_a_circular_inner_orbit():
    """The k = 6 coefficient is the secular octupole kappa_3 Q_3, and Q_3 = e (Np.G) carries the inner
    eccentricity as a factor, so a circular inner orbit (e = 0) has d_6 = 0. On the circular
    subfamily the first correction after d_4 S^-2 is then the phase term at S^-7/2."""
    e, NpG = unknown("e"), unknown("NpG")
    Q3 = e * NpG
    with given(e == 0):
        return show(Q3 == 0)


# ================================================================== 5. the descent arithmetic


@theorem
def the_S_cubed_remainder_gives_a_linear_threshold():
    """D = 0, Phi = d_4 S^-2 + rho, |rho| <= C_5 S^-3, d_4 > 0. Phi = 0 would force d_4/S^2 <= C_5/S^3,
    i.e. d_4 S <= C_5. So if S > C_5/d_4 then d_4 S > C_5 and x is not in Sigma. The threshold
    S <= C_5/d_4 is linear in 1/d_4 and free of the arithmetic of S."""
    d4, C5, S = unknown("d4", above=0), unknown("C5", above=0), unknown("S", above=0)
    with given(C5 / d4 < S):
        return show(d4 * S > C5)


@theorem
def the_S_five_halves_remainder_gives_only_a_quadratic_threshold():
    """With |rho| <= C_4 S^(-5/2) instead (N* = 4 on l1's own remainder, d_5 not killed), Phi = 0 would
    force d_4/S^2 <= C_4/S^(5/2), i.e. d_4 S^(1/2) <= C_4. Writing w = S^(1/2), the threshold is
    w <= C_4/d_4, i.e. S <= (C_4/d_4)^2. Only the quadratic threshold is reached this way."""
    d4, C4, w = unknown("d4", above=0), unknown("C4", above=0), unknown("w", above=0)
    with given(w > C4 / d4):
        return show(d4 * w > C4)


@theorem
def the_two_thresholds_differ_by_one_power_of_S():
    """The S^-3 remainder (d_5 = 0) gives S <= C_5/d_4; the S^(-5/2) remainder gives S <= (C_4/d_4)^2.
    At fixed d_4 the second is the square of the first (up to the constants), a gain of S^(1/2)."""
    c5, c4, d4 = unknown("C5", above=0), unknown("C4", above=0), unknown("d4", above=0)
    return show((c4 / d4) ** 2 / (c5 / d4) == c4**2 / (c5 * d4))


# ================================================================== 6. the C_5 assembly


@theorem
def C5_assembles_from_the_box_and_the_first_order_remainder():
    """Write u = S^(-1/2) and u0 = S0^(-1/2), so S^-3 = u^6 and S^(-7/2) = u^7. With |d_6| <= d6max,
    |rho| <= C_1 S^(-7/2), and S >= S0 (u <= u0): |Phi - d_4 S^-2| <= |d_6| u^6 + C_1 u^7 <=
    (d6max + C_1 u0) u^6 = (d6max + C_1 S0^(-1/2)) S^-3 =: C_5 S^-3."""
    d6 = unknown("d6")
    d6max = unknown("d6max", above=0)
    C1 = unknown("C1", above=0)
    u = unknown("u", above=0)
    u0 = unknown("u0", above=0)
    with given(u <= u0, C1 >= 0, d6 <= d6max, -d6max <= d6):
        return show(d6 * u**6 + C1 * u**7 <= (d6max + C1 * u0) * u**6)


@theorem
def the_circular_one_three_leading_remainder_is_explicit():
    """For the circular 1:3 binary the first correction is the phase term d_7 S^-7/2 = (81/32) x y v S^-3
    in S F, with |xy| <= 1/2 and v = R'(0) < 3/sqrt(S0). So |d_7| S0^(-1/2) <= (81/32)(1/2)(3/S0)
    = 243/(64 S0). This is the explicit rational leading part of C_5 for this subfamily."""
    coeff = Frac(81, 32) * Frac(1, 2) * Frac(3)  # 81/32 * 1/2 * 3
    return show(coeff == Frac(243, 64))


# ================================================================== 7. Legendre weights


@theorem
def the_legendre_weights_are_m_zero_mu_and_mu_kappa4():
    """sum_i m_i (-beta_i)^l, beta_1 = m2/m, beta_2 = -m1/m: l = 0 gives m, l = 1 gives 0,
    l = 2 gives mu = m1 m2/m, l = 4 gives mu kappa_4 with kappa_4 = 1 - 3 m1 m2/m^2."""
    m1, m2 = (unknown(x, above=0) for x in ("m1", "m2"))
    m = m1 + m2
    b1 = m2 / m
    b2 = -m1 / m
    l0 = m1 * (1) + m2 * (1)
    l1 = m1 * (-b1) + m2 * (-b2)
    l2 = m1 * b1**2 + m2 * b2**2
    l4 = m1 * b1**4 + m2 * b2**4
    mu = m1 * m2 / m
    kappa4 = 1 - 3 * m1 * m2 / m**2
    return show(l0 == m) and show(l1 == 0) and show(l2 == mu) and show(l4 == mu * kappa4)


# ================================================================== 8. the l5 cancelling point


@theorem
def the_magic_point_inner_data_is_bounded_away_from_zero():
    """Equal masses m1 = m2 = 2 (so m = 4), circular inner orbit a = 1. Inner Kepler energy
    -m/(2a) = -2 (negative, bounded away from 0); inner spin |s| = sqrt(m a (1 - 0)) = 2
    (bounded away from 0). Both H16 hypotheses on the inner family hold."""
    m = Frac(4)
    a = Frac(1)
    energy = -m / (2 * a)
    spin2 = m * a  # (1 - ecc^2) = 1
    return show(energy == -2) and show(energy < 0) and show(spin2 == 4) and show(spin2 > 0)


@theorem
def the_magic_point_outer_periapse_is_inside_the_binary():
    """The point has h^2 = 49/3456 (l5 section 4) and K = m + m3 >= 4. Outer periapse
    p = h^2/(2K) = 49/(6912 K) <= 49/27648 < 1 = inner separation. So the outer Kepler periapse
    sits inside the binary. H16 as stated imposes no periapse condition, so the point is still a
    section state of the family; the fact matters only for families that do impose one."""
    h2 = Frac(49, 3456)
    Kmin = Frac(4)
    p_max = h2 / (2 * Kmin)
    return show(p_max == Frac(49, 27648)) and show(p_max < 1)


# ================================================================== 9. the D = 0 reduction


@theorem
def on_D_zero_Delta_is_minus_Phi():
    """D = S w - 2K = 0 and Delta = D - Phi, so on D = 0 the defect is Delta = -Phi. Hence
    x in Sigma iff Phi = 0, and sign(Delta) = -sign(Phi)."""
    D, Phi = unknown("D"), unknown("Phi")
    with given(D == 0):
        return show(D - Phi == -Phi)


# ================================================================== what is not shown


@theorem
def the_first_order_normal_form_bounds_the_remainder():
    """NF_1: one averaging step over the inner Kepler circle action (J5) removes the inner angle from
    the Hamiltonian to first order, leaving a remainder rho = Phi - (d_4 S^-2 + d_6 S^-3) with
    |rho| <= C_1 S^(-7/2) on the critical shot, uniformly on the compact family. This is l1's NF_N at
    N = 6 (equivalently one first-order adiabatic bound on the inner action, integrated with the
    radial law R ~ (9K/2)^(1/3) t^(2/3)). It is READ, not run."""
    return sorry(
        "NF_1: first-order normal form / adiabatic bound on the inner action along the critical shot, "
        "remainder C_1 S^(-7/2) uniform on the compact family. This is l1's NF_N at N = 6 and is the "
        "same hand join; it pins the constant C_5 = sup|d_6| + C_1 S0^(-1/2)"
    )


@main
def show_it():
    print(
        "p2 equality, first rung: d_4 signs (9/16 and +3/64 in the plane, -9/8 from the pole), "
        "d_5 = 0 so the first correction is S^-3, the descent threshold S <= C_5/|d_4| (linear, vs "
        "the quadratic from an S^-5/2 remainder), the C_5 assembly, and the l5 magic point's inner "
        "invariants and periapse. NF_1 is the one named sorry."
    )
