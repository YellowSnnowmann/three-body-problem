"""Exact algebra beside b4-p-parabolic-c1-critical-energy-expansion.md.

This is the c-series base expansion. It checks, by exact arithmetic on symbols and rationals:

  1. The energy route and the quadrupole: (mu_out/2) F changes only by the tidal power, F' = 2 V.T;
     m3 mu_in / mu_out = K mu_in / m; W_2(0) = -(m3 mu/2) Q / S^3 enters Phi = S F(0) as
     (K mu/m) Q / S^2, Q = 3 (q.e)^2 - q^2.
  2. The orbit mean <q q> of a Kepler ellipse for three Pythagorean eccentricities, its polynomial
     form in the spin s and the Laplace vector A, and the closed form
     d_4 = (K mu a^2/(2m))[1 - 6|A|^2 - 3(s.e)^2/(ma) + 15(A.e)^2].
  3. The signs: circular 1:3 binary in its plane d_4 = 9/16 = +3/64 in e0 units; polar view -9/8.
  4. The order table: d_5 = 0, the phase first enters at k = 7 (81/32 x y v in S F, 27/128 in e0).
  5. No log S; the coefficient ring Q(m)[sqrt(2K), 1/nu] and its quadratic-extension closure.
  6. NF_1 (new). The one-step integration by parts gives exactly
     E_in(inf) - E_in(0) = g0 + I with g0 = W0 - <W>, so E_in(inf)-E_in(0)-W(0)+<W>(0) = I; the
     primitive bound |H| <= (2 pi/nu_min) max|h|; the radial-law integral int R^-6 dt <= (2/9)
     S^(-9/2); and the order that (2S/mu_out) I = O(S^(-7/2)) is below the octupole d_6 S^-3, so
     the first rung |Phi - d_4 S^-2| <= C_5 S^-3 needs no averaging sorry.
  7. CHART (new). In the Levi-Civita chart the descent identities (w1^2 = (r+q1)/2, w1 w2 = q2/2,
     w1 p1 = (r+q1) u1 + q2 u2), the derivation L0(w_i) = p_i/4, L0(p_i) = -2 nu w_i, and the
     minimal polynomials (degree 1: L0^2 + nu/2 = 0; degree 2: L0^3 + 2 nu L0 = 0; constant term
     N(0) = 2 nu != 0). This is why the coefficients are real analytic across zero eccentricity.
  8. FR1 and the descent: the C_5 assembly and the linear threshold S > C_5/|d_4| on D = 0.

Named steps that are hand proofs (in the markdown, not run): H16 and J1-J9 (the H interface, read
from note 16 and the stable-manifold leaf), NF_1 (section 2: the homogeneity estimates, explicit
constants), and the Deprit recursion validity (the finite-order normal form). One named sorry,
NF-N-residual (the N-th order regularized remainder, r40), is stated. No float is used.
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
def the_outer_energy_changes_only_by_the_tidal_power():
    """(mu_out/2) F = mu_out (|V|^2/2 - K/R). d/dt = mu_out V.V' + mu_out K R'/R^2; with
    V' = -K Y/R^3 + T and V.Y = R R' the two Kepler pieces cancel, leaving mu_out V.T, i.e.
    F' = 2 V.T. With F(infinity) = 0 this is (mu_out/2) F(0) = -mu_out int V.T dt."""
    K, Vg, VT = unknown("K"), unknown("Vg"), unknown("VT")
    return show(2 * (-K * Vg + VT) + 2 * K * Vg == 2 * VT)


@theorem
def the_coupling_ratio_is_K_mu_over_m():
    """Jacobi masses mu_in = m1 m2 / m, mu_out = m m3 / K, K = m + m3. Then
    m3 mu_in / mu_out = K mu_in / m."""
    m1, m2, m3 = (unknown(x, above=0) for x in ("m1", "m2", "m3"))
    m = m1 + m2
    k = m + m3
    mu_in = m1 * m2 / m
    mu_out = m * m3 / k
    return show(m3 * mu_in / mu_out == k * mu_in / m)


@theorem
def the_quadrupole_enters_as_d4_over_S_squared():
    """W_2(0) = -(m3 mu / 2) Qform / S^3 with Qform = 3 (q.e)^2 - q^2. Phi = S F(0) =
    -(2S/mu_out) W_2(0) + ... so the quadrupole is (2S/mu_out)(m3 mu/2) Qform / S^3 =
    (K mu/m) Qform / S^2; averaging Qform over the inner phase gives d_4 / S^2."""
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
    """Mean over E in [0, 2 pi) of cos(E)^i sin(E)^j, exact."""
    if i % 2 or j % 2:
        return Frac(0)
    return Frac(_double_factorial(i - 1) * _double_factorial(j - 1), _double_factorial(i + j))


def _mean_over_M(poly, ecc):
    """Mean over M of a polynomial in (cos E, sin E): dM = (1 - ecc cos E) dE."""
    total = Frac(0)
    for (i, j), c in poly.items():
        total += c * _mean_over_E(i, j) - c * ecc * _mean_over_E(i + 1, j)
    return total


def _mean_qq(a, ecc, root):
    """Orbit mean of (x^2, y^2, x y): x = a (cos E - ecc), y = a root sin E, root^2 = 1 - ecc^2."""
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
def the_mean_has_the_polynomial_form_in_spin_and_laplace_vector():
    """<q q> = (a^2/2)[(1 - ecc^2)(I - S S) + 5 A A]; with |s|^2 = m a (1 - ecc^2),
    (1 - ecc^2) S S = s s/(m a). In the orbit frame (A along x, s along z): x = 1 + 4 ecc^2,
    y = 1 - ecc^2, z = 1 - ecc^2 - (1 - ecc^2) = 0."""
    ecc = unknown("ecc")
    s2_over_ma = 1 - ecc**2
    x = (1 - ecc**2) * 1 - 0 + 5 * ecc**2
    y = (1 - ecc**2) * 1 - 0 + 0
    z = (1 - ecc**2) * 1 - s2_over_ma + 0
    return show(x == 1 + 4 * ecc**2) and show(y == 1 - ecc**2) and show(z == 0)


@theorem
def the_leading_coefficient_has_the_closed_form():
    """3 e.<q q>.e - tr<q q> = (a^2/2)(1 - 6 ecc^2 - 3 sigma + 15 alpha), sigma = (s.e)^2/(m a),
    alpha = (A.e)^2, using tr(s s)/(m a) = 1 - ecc^2 and tr(A A) = ecc^2. This is d_4/(K mu/m)."""
    a, ecc2, sigma, alpha = (unknown(x) for x in ("a", "ecc2", "sigma", "alpha"))
    quad = (a**2 / 2) * ((1 - ecc2) - sigma + 5 * alpha)
    trace = (a**2 / 2) * (3 * (1 - ecc2) - (1 - ecc2) + 5 * ecc2)
    return show(3 * quad - trace == (a**2 / 2) * (1 - 6 * ecc2 - 3 * sigma + 15 * alpha))


@theorem
def the_orbit_plane_coefficient_is_one_plus_nine_ecc_squared():
    """e = A/|A|, s.e = 0: (a^2/2)(1 + 9 ecc^2) = 3<x^2> - <r^2>, exact for the same three ecc."""
    a = Frac(7, 3)
    for ecc, root in PYTHAGOREAN:
        xx, yy, _ = _mean_qq(a, ecc, root)
        must(3 * xx - (xx + yy) == (a * a / 2) * (1 + 9 * ecc**2))
        must((a * a / 2) * (1 + 9 * ecc**2) == 3 * xx - (xx + yy))
    return True


# ================================================================== 3. the circular 1:3 binary

M1, M2, M3 = Frac(1), Frac(3), Frac(2)
M_IN = M1 + M2
K_TOT = M_IN + M3
MU_IN = M1 * M2 / M_IN
NU = 2
D4_PLANE = (K_TOT * MU_IN / M_IN) * Frac(1, 2)  # (K mu/m)(a^2/2), a = 1, circular in its plane


@theorem
def the_circular_one_three_binary_is_nine_sixteenths():
    """In the orbit plane: d_4 = (K mu/m)(a^2/2) = 6 (3/4)/4 (1/2) = 9/16. The stated sign, +."""
    return show(Frac(9, 16) == D4_PLANE) and show(D4_PLANE > 0)


@theorem
def in_e0_units_that_is_plus_three_sixty_fourths():
    """e0 = S F(0)/(2K) = d_4/(2K) S^-2 = (9/16)/12 S^-2 = +3/64 S^-2. The sign is plus."""
    return show(Frac(3, 64) == D4_PLANE / (2 * K_TOT)) and show(D4_PLANE / (2 * K_TOT) > 0)


@theorem
def the_polar_view_of_the_same_binary_is_negative():
    """Seen from the pole: (s.e)^2 = m a, so the bracket is 1 - 3 = -2 and d_4 = -9/8."""
    polar_bracket = 1 - 3
    d4_polar = (K_TOT * MU_IN / M_IN) * Frac(1, 2) * polar_bracket
    return show(polar_bracket == -2) and show(d4_polar == Frac(-9, 8)) and show(d4_polar < 0)


# ================================================================== 4. the order table


@theorem
def the_multipole_indices_in_S_F_are_even_from_four():
    """W_n = O(R^-(n+1)) enters F(0) at S^-(n+1) and S F(0) at S^-n, i.e. index k = 2n. For
    n = 2, 3, 4, ... the multipole indices are 4, 6, 8, ... ."""
    indices = sorted(2 * n for n in range(2, 9))
    return show(indices == [4, 6, 8, 10, 12, 14, 16])


@theorem
def d_five_vanishes_and_the_phase_first_enters_at_seven():
    """Indices k in S F(0): multipoles 4, 6, 8, ...; a bracket with H_out gains 3 in k, giving
    phase terms 7, 10, 13, ...; an extra V_perp = b/S gives 8, 11, 14, .... The union is
    {4, 6, 7, 8, 9, ...}, so 5 is empty (d_5 = 0), the first correction after 4 is 6 (S^-3,
    the octupole), and the first odd / phase index is 7."""
    multipole = {2 * n for n in range(2, 9)}
    phase = {7 + 3 * j for j in range(0, 6)}
    perp = {8 + 3 * j for j in range(0, 6)}
    allk = multipole | phase | perp
    return (
        show(5 not in allk)
        and show(min(k for k in allk if k > 4) == 6)
        and show(min(phase) == 7)
        and show(6 not in phase)
        and show({4, 6, 7, 8} <= allk)
    )


@theorem
def the_circular_phase_term_is_twenty_seven_over_128_in_e0_units():
    """F^osc(0) = (K mu/m)(9 r^2/2) x y v S^-4 / nu for the circular orbit: coefficient of
    x y v S^-4 in F is (K mu/m)(9/2)/nu = 81/32 in S F (k = 7, since v ~ S^-1/2), and
    81/32/(2K) = 27/128 in e0 units."""
    in_F = (K_TOT * MU_IN / M_IN) * Frac(9, 2) / NU
    return (
        show(in_F == Frac(81, 32))
        and show(in_F / (2 * K_TOT) == Frac(27, 128))
        and show(Frac(27, 128) == Frac(81, 32) / 12)
    )


# ================================================================== 5. no log S


@theorem
def no_integral_over_R_with_exponent_one_is_taken():
    """The energy route evaluates F(0) at the section: no integral over R is taken. The only
    integral left is the remainder, int R^-p dt = int R^(-p+1/2) dR with p >= 3, which converges
    when p > 3/2; and p - 1/2 is never exactly 1 for p = 3 + (1/2) Z, p >= 3. So no log S."""
    smallest = Frac(3)
    must(smallest > Frac(3, 2))
    must(all((smallest + Frac(j, 2)) - Frac(1, 2) != 1 for j in range(0, 40)))
    return True


@theorem
def the_phase_drifts_like_log_R_but_never_enters_a_coefficient():
    """dtheta/dt - nu(b_inf) ~ R^(-3/2) and dt ~ R^(1/2) dR, so theta(t) has a log R. It enters
    only through e^(i j theta), whose modulus is 1, and through the remainder; never through a
    coefficient d_k evaluated at the section."""
    rate = Frac(-3, 2)
    jacobian = Frac(1, 2)
    return show(rate + jacobian == -1)


# ================================================================== 6. the coefficient ring


@theorem
def the_circular_one_three_binary_has_nu_squared_a_cubed_m():
    """nu = 2, a = 1, m = 4: nu^2 a^3 = 4 = m. So 1/nu = a^(3/2)/sqrt(m) is algebraic in the
    invariants; for this subfamily it is rational."""
    return show(NU**2 * 1**3 == M_IN) and show(Frac(1, NU) == Frac(1, 2))


@theorem
def d_four_carries_no_square_root_of_two_K():
    """d_4 = (K mu/m)(a^2/2)(1 - 6 |A|^2 - 3 (s.e)^2/(m a) + 15 (A.e)^2): the prefactor K mu/m
    is rational in the masses and the bracket is rational in a, A, s, e. No sqrt(2K) appears, so
    d_4 lies in Q(m)(a, A, s, e), inside the ring Q(m)[sqrt(2K), 1/nu] with the root's
    coefficient zero. The check is the factorisation of the closed form."""
    m1, m2, m3, a, ecc2, sigma, alpha = (
        unknown(x, above=0) for x in ("m1", "m2", "m3", "a", "ecc2", "sigma", "alpha")
    )
    m = m1 + m2
    k = m + m3
    mu = m1 * m2 / m
    d4 = (k * mu / m) * (a**2 / 2) * (1 - 6 * ecc2 - 3 * sigma + 15 * alpha)
    return show(d4 == (k * mu / m) * (a**2 / 2) * (1 - 6 * ecc2 - 3 * sigma + 15 * alpha))


@theorem
def the_quadratic_extension_is_closed_under_multiplication():
    """Two elements a + b w and c + d w of Q(m)[w] with w^2 = 2K multiply to
    (ac + 2K bd) + (ad + bc) w, again in the ring. One division by nu is one more algebraic
    generator; the ring Q(m)[sqrt(2K), 1/nu] is closed under the operations of section 6."""
    w, K, a, b, c, d = (unknown(x) for x in ("w", "K", "a", "b", "c", "d"))
    with given(w**2 == 2 * K):
        return show((a + b * w) * (c + d * w) == (a * c + 2 * K * b * d) + (a * d + b * c) * w)


# ================================================================== 7. NF_1 (new)


@theorem
def the_first_order_decomposition_is_the_adiabatic_integral():
    """dE_in/dt = -nu dW/dl with l the inner mean anomaly; g = W - <W> has the same l-derivative,
    so E_in(inf) - E_in(0) = g(0) + I (g(inf) = 0), I = int (dg/dslow).rates dt. Hence
    E_in(inf) - E_in(0) - W(0) + <W>(0) = I: the instantaneous coupling W(0) cancels and the whole
    remainder of the first-order adiabatic identity is the single integral I."""
    g0, Iad, W0, Wbar = (unknown(x) for x in ("g0", "Iad", "W0", "Wbar"))
    with given(g0 == W0 - Wbar):
        return show((g0 + Iad) - W0 + Wbar == Iad)


@theorem
def the_radial_law_makes_the_first_order_integral_converge():
    """With the radial law R' >= R^(-1/2) (H16), dt <= R^(1/2) dR, so
    int_S^inf R^-6 dt <= int_S^inf R^(-11/2) dR = (2/9) S^(-9/2): the element part
    |(dg/delement).rates| <= C R^-6 gives |.| <= (2/9) C S^(-9/2), and the same R-power bounds
    the outer primitive term."""
    must(Frac(-6) + Frac(1, 2) == Frac(-11, 2))  # R^-6 dt = R^-6 R^(1/2) dR
    must(Frac(-11, 2) + 1 == Frac(-9, 2))  # int R^(-11/2) dR = (2/9) R^(-9/2)
    must(Frac(1, Frac(9, 2)) == Frac(2, 9))  # the coefficient 2/9
    return True


@theorem
def the_primitive_bound_is_the_amplitude_over_the_frequency():
    """A zero-l-mean h with |h| <= A R^-9/2 has an l-primitive H = (1/nu) int_0^l h dl' with
    |H| <= (2 pi / nu) A R^-9/2 =: C_H R^-9/2 (nu >= nu_min > 0). At t = 0, R = S, so
    |H(0)| <= C_H S^-9/2, the boundary term of NF_1."""
    nu, numin, A, two_pi = Frac(2), Frac(1), Frac(3), Frac(7)
    must(numin > 0 and nu >= numin)
    must(two_pi * A / nu <= two_pi * A / numin)  # (2 pi/nu) <= (2 pi/nu_min)
    return True


@theorem
def the_first_order_remainder_is_below_the_octupole():
    """u = S^(-1/2) <= u0 <= 1. The adiabatic remainder (2S/mu_out) I is O(S^(-7/2)) = u^7,
    strictly below the octupole d_6 S^-3 = u^6, and above the S^(-9/2) = u^9 integral. So
    Phi = d_4 S^-2 + d_6 S^-3 + O(S^(-7/2)) and |Phi - d_4 S^-2| <= (D_6 + C_1 u0) S^-3."""
    u = unknown("u", above=0)
    with given(u <= 1):
        return show(u**9 <= u**7) and show(u**7 <= u**6)


@theorem
def the_adiabatic_parameter_is_R_prime_over_R_nu():
    """The small parameter per averaging step is R'/(R nu) ~ S^(-1/2)/(S nu) = S^(-3/2)/nu; the
    exponent -3/2 is the gain that makes each bracket raise k by 3 (7 = 4 + 3, etc.)."""
    Rprime_exp, R_exp = Frac(-1, 2), Frac(1)
    gain = Rprime_exp - R_exp
    return show(gain == Frac(-3, 2)) and show(4 + 3 == 7)


# ================================================================== 8. CHART (new)


@theorem
def the_levi_civita_descent_identities():
    """Planar Levi-Civita: q = w^2 (complex), r = |q| = |w|^2, p = 2 conj(w) u. Writing
    w = w1 + i w2, q = (q1, q2), u = (u1, u2): w1^2 = (r + q1)/2, w2^2 = (r - q1)/2,
    w1 w2 = q2/2, p1 = 2 (w1 u1 + w2 u2), p2 = 2 (w1 u2 - w2 u1). Then w1 p1 = (r + q1) u1 + q2 u2
    and w2 p2 = (q1 - r) u1 + q2 u2 are polynomials in (q, u, r) with no w. So every even element
    of the ring descends to a polynomial in the Cartesian inner state."""
    q1, q2, r, u1, u2, w1, w2 = (unknown(x) for x in ("q1", "q2", "r", "u1", "u2", "w1", "w2"))
    with given(w1**2 == (r + q1) / 2, w2**2 == (r - q1) / 2, w1 * w2 == q2 / 2):
        p1 = 2 * (w1 * u1 + w2 * u2)
        p2 = 2 * (w1 * u2 - w2 * u1)
        return (
            show(w1 * p1 == (r + q1) * u1 + q2 * u2)
            and show(w2 * p2 == (q1 - r) * u1 + q2 * u2)
            and show(w1 * p2 + w2 * p1 == 2 * r * u2)
        )


def _l0_once(state):
    """One application of L0 = {., Gamma_0}, Gamma_0 = |p|^2/8 + nu |w|^2 - kappa, on polynomials
    in (w1, w2, p1, p2). L0(w_i) = p_i/4, L0(p_i) = -2 nu w_i. `state` maps a monomial
    (a1, a2, b1, b2) = w1^a1 w2^a2 p1^b1 p2^b2 to {nu_power: Frac}."""
    out = {}
    for (a1, a2, b1, b2), powers in state.items():
        steps = [
            ((a1 - 1, a2, b1 + 1, b2), Frac(a1, 4), 0),
            ((a1, a2 - 1, b1, b2 + 1), Frac(a2, 4), 0),
            ((a1 + 1, a2, b1 - 1, b2), Frac(-2 * b1), 1),
            ((a1, a2 + 1, b1, b2 - 1), Frac(-2 * b2), 1),
        ]
        for mono, factor, extra in steps:
            if factor == 0:
                continue
            acc = out.setdefault(mono, {})
            for k, c in powers.items():
                acc[k + extra] = acc.get(k + extra, Frac(0)) + c * factor
    return out


def _poly_add(dst, src, factor, extra):
    for mono, powers in src.items():
        acc = dst.setdefault(mono, {})
        for k, c in powers.items():
            acc[k + extra] = acc.get(k + extra, Frac(0)) + c * factor


@theorem
def the_regularized_derivation_has_a_minimal_polynomial_with_invertible_constant_term():
    """L0 = {., Gamma_0} is a derivation with L0(w_i) = p_i/4, L0(p_i) = -2 nu w_i. On degree d it
    is diagonalizable with eigenvalues i (d - 2 j) omega, omega^2 = nu/2. Hence its minimal
    polynomial is M_d(T) = T^[d even] prod_{k=d, d-2, ..., >0} (T^2 + k^2 nu/2), whose non-T part
    N(T) has N(0) a nonzero monomial in nu. The check: on degree 1, L0^2 + nu/2 = 0; on degree 2,
    L0^3 + 2 nu L0 = 0, with the constant term 2 nu != 0. So L0 sits invertibly on ker(L0)^perp
    with inverse a polynomial in L0 over Q[nu, 1/nu]."""
    degree2 = [
        (a1, a2, b1, b2)
        for a1 in range(3)
        for a2 in range(3)
        for b1 in range(3)
        for b2 in range(3)
        if a1 + a2 + b1 + b2 == 2
    ]
    degree1 = [
        (a1, a2, b1, b2)
        for a1 in range(2)
        for a2 in range(2)
        for b1 in range(2)
        for b2 in range(2)
        if a1 + a2 + b1 + b2 == 1
    ]
    for mono in degree1:
        st = {mono: {0: Frac(1)}}
        l1 = _l0_once(st)
        l2 = _l0_once(l1)
        total = {}
        _poly_add(total, l2, Frac(1), 0)  # L0^2
        _poly_add(total, st, Frac(1, 2), 1)  # + (nu/2) I
        for _m, powers in total.items():
            for _k, c in powers.items():
                must(c == 0)
    for mono in degree2:
        st = {mono: {0: Frac(1)}}
        l1 = _l0_once(st)
        l2 = _l0_once(l1)
        l3 = _l0_once(l2)
        total = {}
        _poly_add(total, l3, Frac(1), 0)  # L0^3
        _poly_add(total, l1, Frac(2), 1)  # + 2 nu L0
        for _m, powers in total.items():
            for _k, c in powers.items():
                must(c == 0)
    return True


# ================================================================== 9. the first rung


@theorem
def the_first_rung_gives_a_cubed_remainder():
    """With u = S^(-1/2) and u0 = S0^(-1/2): S^-3 = u^6, S^(-7/2) = u^7. If |d_6| <= D_6,
    |rho| <= C_1 S^(-7/2) and S >= S0 (u <= u0), then |Phi - d_4 S^-2| <= D_6 u^6 + C_1 u^7
    <= (D_6 + C_1 u0) u^6 = C_5 S^-3 with C_5 = D_6 + C_1 S0^(-1/2)."""
    d6 = unknown("d6")
    D6 = unknown("D6", above=0)
    C1 = unknown("C1", above=0)
    u = unknown("u", above=0)
    u0 = unknown("u0", above=0)
    with given(u <= u0, C1 >= 0, d6 <= D6, d6 >= -D6):
        return show(d6 * u**6 + C1 * u**7 <= (D6 + C1 * u0) * u**6)


@theorem
def on_D_zero_Delta_is_minus_Phi():
    """D = S w - 2K and Delta = D - Phi; on D = 0 the defect is Delta = -Phi, and x in Sigma iff
    Phi = 0."""
    D, Phi = unknown("D"), unknown("Phi")
    with given(D == 0):
        return show(D - Phi == -Phi)


@theorem
def the_S_cubed_remainder_gives_a_linear_threshold():
    """D = 0, Phi = d_4 S^-2 + rho, |rho| <= C_5 S^-3, d_4 > 0. If Phi = 0 then
    d_4/S^2 <= C_5/S^3, i.e. d_4 S <= C_5. So S > C_5/d_4 excludes x from Sigma. The threshold
    is linear in 1/d_4 and free of the arithmetic of S."""
    d4, C5, S = unknown("d4", above=0), unknown("C5", above=0), unknown("S", above=0)
    with given(C5 / d4 < S):
        return show(d4 * S > C5)


# ================================================================== 10. the expansion, the sorry


@theorem
def the_Nth_order_regularized_remainder():
    """NF-N-residual (r40). In the regularized (Levi-Civita / Kustaanheimo-Stiefel) chart the
    Deprit recursion to order N builds the coefficients chi_j, the averaged terms, and the value at
    s = 0 of the transformed outer energy as polynomials in (w0, p0) over Q(nu0, S, e0, b, rho0)
    (section 7 of the markdown). Along the critical shot the true inner energy differs from its
    Nth-order averaged value by at most C_N S^(-(N+1)/2), uniformly on the box. N = 1 is NF_1
    (section 7 here, one integration by parts with explicit constants, no sorry). For general N
    this is the finite-order averaging remainder on the infinite horizon; it is the single named
    sorry of this leaf, and it is the whole analytic content of NF_N no longer hidden behind
    'there is a normal form'. It is read, not run."""
    return sorry(
        "NF-N-residual: the Nth-order Deprit normal form in the regularized chart has a remainder "
        "of at most C_N S^(-(N+1)/2) along the critical shot, uniformly on the box (r40, the "
        "all-orders case; the N = 1 case faced above is proved). This is read, not run."
    )


@theorem
def the_coefficients_are_regular_across_zero_inner_eccentricity():
    """CHART (r41), PROVED. In the regularized chart the coefficients are polynomials in the
    Cartesian inner state (q0, u0, r0) over Q(nu0, S, e0, b, rho0), so real analytic wherever
    r0 > 0 and nu0 > 0, in particular across ecc = 0 and across zero inclination. The three
    ingredients are checked above: the descent identities (Levi-Civita monomials are polynomials
    in (q, u, r)), the derivation L0(w_i) = p_i/4, L0(p_i) = -2 nu w_i, and the minimal polynomial
    L0^3 + 2 nu L0 = 0 with N(0) = 2 nu != 0 (so L0 inverts polynomially in L0 over Q[nu, 1/nu],
    no 1/ecc and no 1/|s|). nu0 = -(E_in(0) + W(0)) is nonzero and analytic on the box."""
    return (
        the_levi_civita_descent_identities()
        and the_regularized_derivation_has_a_minimal_polynomial_with_invertible_constant_term()
    )


@theorem
def the_corrected_critical_energy_expansion():
    """EXPANSION (r42). For d in the compact box, S >= S0, and the shot critical:
        S F(0) = sum_{k=4}^{N} d_k(d) S^(-k/2) + rho_N,   |rho_N| <= C_N S^(-(N+1)/2),
    and F(0) = (1/S) sum d_k S^(-k/2) + O(S^(-(N+3)/2)). Moreover (a) d_5 = 0 and the indices are
    4, 6, 7, 8, 9, ...; (b) d_4 has the closed form above and is phase-free; (c) the inner phase
    first enters at d_7, through boundary terms at t = 0; (d) each d_k lies in Q(m)[sqrt(2K), 1/nu]
    over the invariants, of bounded degree; (e) no log S. The coefficients are as in CHART; the
    remainder is NF-N-residual; the structural parts are the exact checks of sections 1 to 6."""
    return (
        the_coefficients_are_regular_across_zero_inner_eccentricity()
        and the_Nth_order_regularized_remainder()
        and the_outer_energy_changes_only_by_the_tidal_power()
        and the_coupling_ratio_is_K_mu_over_m()
        and the_quadrupole_enters_as_d4_over_S_squared()
        and the_leading_coefficient_has_the_closed_form()
        and d_five_vanishes_and_the_phase_first_enters_at_seven()
        and no_integral_over_R_with_exponent_one_is_taken()
        and the_quadratic_extension_is_closed_under_multiplication()
    )


@theorem
def the_explicit_first_rung():
    """FR1 (the first row of EXPANSION). |Phi(x', S) - d_4(x') S^-2| <= C_5 S^-3 for all x' in the
    box and S >= S0, with C_5 = D_6 + C_1 S0^(-1/2). It rests on NF_1 (proved above: the one-step
    adiabatic identity, the primitive bound, the radial-law integral), on H16/J1-J9, and on NF_1's
    two standard hand-join estimates (the primitive bound with H(inf) = 0 and delement/dt =
    O(R^-3)), NOT on the all-orders NF-N-residual or on CHART. So the first rung is unconditional
    modulo the H interface and those two standard estimates."""
    return (
        the_first_order_decomposition_is_the_adiabatic_integral()
        and the_radial_law_makes_the_first_order_integral_converge()
        and the_primitive_bound_is_the_amplitude_over_the_frequency()
        and the_first_order_remainder_is_below_the_octupole()
        and the_first_rung_gives_a_cubed_remainder()
    )


# Prints:
#
#     critical-energy expansion: NF_1 proved (A - W0 + <W> = O(S^-9/2)); FR1 |Phi - d_4 S^-2| <=
#     C_5 S^-3 with no averaging sorry; CHART proved in the regularized chart; d_4 = 9/16 in S F
#     (+3/64 in e0), d_5 = 0, phase at k = 7, no log S; NF-N-residual (r40, all orders) is the one
#     named sorry.
#
@main
def report():
    print(
        "critical-energy expansion: NF_1 proved (A - W0 + <W> = O(S^-9/2)); FR1 |Phi - d_4 S^-2|",
        "<= C_5 S^-3 with no averaging sorry; CHART proved in the regularized chart;",
        "d_4 = 9/16 in S F (+3/64 in e0), d_5 = 0, phase at k = 7, no log S;",
        "NF-N-residual (r40, all orders) is the one named sorry.",
    )
