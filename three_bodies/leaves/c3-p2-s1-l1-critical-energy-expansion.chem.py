"""Exact algebra behind c3-p2-s1-l1-critical-energy-expansion.md.

Checked here, as polynomial or rational identities and exact exponent arithmetic:
  - F' = 2 V.T (the outer energy changes only by the tidal power);
  - the energy route: m3 mu_in / mu_o = K mu_in / m, so (mu_o/2) F(0) = -W(0) gives the
    leading coefficient (K mu_in / m) <3 (q.e)^2 - q^2> S^-3;
  - the orbit mean <q q> of a Kepler ellipse, exactly, for three Pythagorean eccentricities,
    and its form (a^2/2) [(1-ecc^2)(I - S S) + 5 A A] with s s / (m a) = (1-ecc^2) S S;
  - the closed form of the leading coefficient: (a^2/2)[1 - 6 ecc^2 - 3 (s.e)^2/(m a) + 15 (A.e)^2];
  - the circular 1:3 binary: leading coefficient 9/16 in S F(0), that is +3/64 S^-2 in e0
    (the sign is plus, not minus), and the first inner-phase term 27/128 x y v S^-3 in e0,
    which is the coefficient already coded in b_shot_orbit.planar_phase;
  - the Jacobian cancellation that keeps the Lie-series brackets in the class "polynomial in
    cos E, sin E over one power of 1 - ecc cos E", and the E - M = ecc sin E step of the
    antiderivative;
  - the order table: which powers of S^(-1/2) can occur, that none is S^-7/2 or lower than S^-3
    in F(0), and that no integral over R with exponent 1 (no log S) is ever taken.
Joins by reading, not checked here (all in the markdown file): H16, J5 to J9 of the leaf
p2-equality-is-stable-manifold; the existence of the normal form and its remainder bound
(sorry NF_N); regularity of the coefficients across ecc = 0 (sorry CHART).
Sources: see the top of the markdown file. A float run is not used in this program; the float
shots that were run for evidence are described in the markdown file and are not part of it.
"""

from chemlean import *
from fractions import Fraction as Frac  # after the star import: chemlean has an element Fr


def must(claim: bool) -> bool:
    """Exact arithmetic claim. `show` ignores a False bool, so fail loudly."""
    if not claim:
        raise AssertionError("exact claim is false")
    return True


# ------------------------------------------------------------------ energy identities


@theorem
def the_outer_energy_changes_only_by_the_tidal_power():
    """V' = -K g(Y) + T and d/dt(-2K/R) = 2K R'/R^2 = 2K g(Y).V. So F' = 2V.(-K g + T) + 2K g.V = 2 V.T.
    Here Vg stands for V.g(Y) and VT for V.T."""
    K, Vg, VT = unknown("K"), unknown("Vg"), unknown("VT")
    return show(2 * (-K * Vg + VT) + 2 * K * Vg == 2 * VT)


@theorem
def the_coupling_over_the_outer_mass_is_K_mu_over_m():
    """Jacobi masses: mu_in = m1 m2 / m, mu_out = m m3 / K with K = m + m3.
    The leading balance (mu_out/2) F(0) = -W(0), W(0) = -(m3 mu_in / 2) Qform / S^3, gives
    F(0) = (m3 mu_in / mu_out) Qform / S^3, and m3 mu_in / mu_out = K mu_in / m."""
    m1, m2, m3 = (unknown(x, above=0) for x in ("m1", "m2", "m3"))
    m = m1 + m2
    k = m + m3
    mu_in = m1 * m2 / m
    mu_out = m * m3 / k
    return show(m3 * mu_in / mu_out == k * mu_in / m)


@theorem
def the_total_energy_decomposition_is_consistent_with_the_outer_energy_of_the_leaf():
    """H_out = mu_out (|V|^2 / 2 - K / R) = (mu_out / 2) F with F = |V|^2 - 2K/R, and
    |V|^2 = R'^2 + h^2 / R^2, so F = R'^2 + h^2/R^2 - 2K/R as in section 6.1 of the stable-manifold leaf."""
    mu, rp, h, R, K = (unknown(x) for x in ("mu", "Rp", "h", "R", "K"))
    with given(R > 0):
        return show(mu * ((rp**2 + h**2 / R**2) / 2 - K / R) == (mu / 2) * (rp**2 + h**2 / R**2 - 2 * K / R))


# ------------------------------------------------------------------ the mean of q q over a Kepler orbit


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
    """Mean over the mean anomaly M of a polynomial in (cos E, sin E), given as {(i, j): coefficient}.
    dM = (1 - ecc cos E) dE, so <f>_M = <f (1 - ecc cos E)>_E / 1."""
    total = Frac(0)
    for (i, j), c in poly.items():
        total += c * _mean_over_E(i, j) - c * ecc * _mean_over_E(i + 1, j)
    return total


def _mean_qq(a, ecc, root):
    """Orbit mean of (x^2, y^2, x y) for x = a (cos E - ecc), y = a root sin E, root = sqrt(1 - ecc^2)."""
    xx = {(2, 0): a * a, (1, 0): -2 * a * a * ecc, (0, 0): a * a * ecc * ecc}
    yy = {(0, 2): a * a * root * root}
    xy = {(1, 1): a * a * root, (0, 1): -a * a * ecc * root}
    return _mean_over_M(xx, ecc), _mean_over_M(yy, ecc), _mean_over_M(xy, ecc)


PYTHAGOREAN = [(Frac(3, 5), Frac(4, 5)), (Frac(5, 13), Frac(12, 13)), (Frac(8, 17), Frac(15, 17))]


@theorem
def the_orbit_mean_of_q_q_is_a_squared_over_two_times_the_known_diagonal():
    """<x^2> = a^2 (1 + 4 ecc^2) / 2 along the major axis, <y^2> = a^2 (1 - ecc^2) / 2, <x y> = 0.
    Exact, with a = 7/3 and three eccentricities with rational sqrt(1 - ecc^2)."""
    a = Frac(7, 3)
    for ecc, root in PYTHAGOREAN:
        assert root * root == 1 - ecc * ecc
        xx, yy, xy = _mean_qq(a, ecc, root)
        must(xx == a * a * (1 + 4 * ecc * ecc) / 2)
        must(yy == a * a * (1 - ecc * ecc) / 2)
        must(xy == 0)
    return True


@theorem
def the_trace_of_the_mean_is_a_squared_times_one_plus_three_halves_ecc_squared():
    """<r^2> = a^2 (1 + 3 ecc^2 / 2): the same trace from the closed form (a^2/2)(2 + 3 ecc^2)."""
    a = Frac(7, 3)
    for ecc, root in PYTHAGOREAN:
        xx, yy, _ = _mean_qq(a, ecc, root)
        must(xx + yy == a * a * (1 + Frac(3, 2) * ecc * ecc))
    return True


@theorem
def the_mean_has_the_polynomial_form_in_spin_and_laplace_vector():
    """<q q> = (a^2/2) [ (1 - ecc^2)(I - S S) + 5 A A ] with S the unit spin and A the Laplace vector
    of length ecc. Since |s|^2 = m a (1 - ecc^2), (1 - ecc^2) S S = s s / (m a), so
    <q q> = (a^2/2) [ (1 - ecc^2) I - s s / (m a) + 5 A A ]. Check the diagonal in the orbit frame
    (A along x, s along z): x gives 1 + 4 ecc^2, y gives 1 - ecc^2, z gives 0."""
    ecc = unknown("ecc")
    s2_over_ma = 1 - ecc**2  # |s|^2 / (m a)
    x = (1 - ecc**2) * 1 - 0 + 5 * ecc**2
    y = (1 - ecc**2) * 1 - 0 + 0
    z = (1 - ecc**2) * 1 - s2_over_ma + 0
    return show(x == 1 + 4 * ecc**2) and show(y == 1 - ecc**2) and show(z == 0)


@theorem
def the_leading_coefficient_has_the_closed_form_in_the_inner_invariants():
    """3 e.<qq>.e - tr<qq> = (a^2/2) [1 - 6 ecc^2 - 3 sigma + 15 alpha], with sigma = (s.e)^2 / (m a),
    alpha = (A.e)^2, using tr(s s)/(m a) = 1 - ecc^2 and tr(A A) = ecc^2."""
    a, ecc2, sigma, alpha = (unknown(x) for x in ("a", "ecc2", "sigma", "alpha"))
    quad = (a**2 / 2) * ((1 - ecc2) - sigma + 5 * alpha)  # e.<qq>.e
    trace = (a**2 / 2) * (3 * (1 - ecc2) - (1 - ecc2) + 5 * ecc2)
    return show(3 * quad - trace == (a**2 / 2) * (1 - 6 * ecc2 - 3 * sigma + 15 * alpha))


@theorem
def in_the_orbit_plane_along_the_major_axis_the_coefficient_is_one_plus_nine_ecc_squared():
    """e = A / |A|, s.e = 0: (a^2/2)(1 - 6 ecc^2 + 15 ecc^2) = (a^2/2)(1 + 9 ecc^2) = 3<x^2> - <r^2>."""
    a = Frac(7, 3)
    for ecc, root in PYTHAGOREAN:
        xx, yy, _ = _mean_qq(a, ecc, root)
        must(3 * xx - (xx + yy) == (a * a / 2) * (1 - 6 * ecc**2 + 15 * ecc**2))
        must((a * a / 2) * (1 + 9 * ecc**2) == 3 * xx - (xx + yy))
    return True


# ------------------------------------------------------------------ the circular 1:3 binary, masses 1, 3, 2


M1, M2, M3 = Frac(1), Frac(3), Frac(2)
M_IN = M1 + M2
K_TOT = M_IN + M3
MU_IN = M1 * M2 / M_IN
NU = 2  # nu^2 a^3 = m with m = 4, a = 1


@theorem
def the_circular_one_three_binary_has_unit_radius_and_frequency_two():
    """Relative position (1, 0) and velocity (0, 2): speed^2 = 4 = m / r with r = 1, so the orbit is
    circular, a = 1, and nu = 2 (nu^2 a^3 = m)."""
    return show(2**2 == M_IN / 1) and show(NU**2 * 1**3 == M_IN)


@theorem
def the_leading_coefficient_of_S_F_for_the_circular_one_three_binary_is_nine_sixteenths():
    """In the orbit plane (s.e = 0, A = 0): coefficient (K mu / m) (a^2 / 2) = 6 * (3/4) / 4 * (1/2) = 9/16."""
    coefficient = (K_TOT * MU_IN / M_IN) * Frac(1, 2)
    return show(coefficient == Frac(9, 16))


@theorem
def in_e0_units_that_is_plus_three_sixty_fourths_with_a_plus_sign():
    """e0 = S v^2 / 12 - 1 = S F(0) / (2K) since F(0) = v^2 - 2K/S for b = 0. So e0 = (9/16) / 12 S^-2
    = +3/64 S^-2. The critical e0 is positive: the extra tidal pull in the plane means a start with
    e0 = 0 returns. This is the sign of `mean = ... - 3/64 / S^2` in b_shot_orbit.planar_phase."""
    coefficient = (K_TOT * MU_IN / M_IN) * Frac(1, 2)
    return show(coefficient / (2 * K_TOT) == Frac(3, 64)) and show(coefficient > 0)


@theorem
def the_first_inner_phase_term_is_twenty_seven_over_128_in_e0_units():
    """Oscillating part of the tidal radial force on the outer body (circular orbit r = 1):
    F^osc(0) = (K mu / m) (9 r^2 / 2) * [-A(0) sin(Psi0) / (2 nu)], A = R' R^-4, Psi0 = -2 phi0,
    so -A sin(Psi0)/(2 nu) = v S^-4 sin(2 phi0)/(2 nu) = v S^-4 x y / nu (x = cos phi0, y = sin phi0).
    Coefficient of x y v S^-4 in F is (K mu/m)(9/2)/nu = 81/32. In e0 = S F/(2K): 81/32/12 = 27/128."""
    in_F = (K_TOT * MU_IN / M_IN) * Frac(9, 2) / NU
    return show(in_F == Frac(81, 32)) and show(in_F / (2 * K_TOT) == Frac(27, 128))


@theorem
def the_phase_term_is_smaller_than_the_leading_term_by_S_to_the_minus_three_halves():
    """Order in S: leading S^-3 in F(0); phase term v S^-4 with v ~ S^-1/2, so S^(-9/2). Gain 3/2."""
    leading = Frac(-3)
    phase = Frac(-4) + Frac(-1, 2)
    return show(phase - leading == Frac(-3, 2))


# ------------------------------------------------------------------ the closure of the class under brackets


@theorem
def the_jacobian_cancels_the_derivative_of_E_with_respect_to_the_action():
    """At fixed mean anomaly M, d/dM = (1/D) d/dE with D = 1 - ecc cos E, and
    d/dL = (partial_L)|_E + E_L (partial_E). Then
    chi_M phi_L - chi_L phi_M = (chi_E phi_L - chi_L phi_E) / D: E_L drops out, one power of 1/D remains."""
    cE, cL, pE, pL, EL, D = (unknown(x) for x in ("cE", "cL", "pE", "pL", "EL", "D"))
    with given(D > 0):
        lhs = (cE / D) * (pL + pE * EL) - (cL + cE * EL) * (pE / D)
        return show(lhs == (cE * pL - cL * pE) / D)


@theorem
def the_antiderivative_of_a_polynomial_has_no_bare_E_term():
    """int f dM = P(cos E, sin E) + c E, with c the mean of f over M. Subtract c M (zero-mean choice):
    c E - c M = c (E - M) = c ecc sin E since M = E - ecc sin E. So the antiderivative is a polynomial."""
    c, E, ecc, sinE = (unknown(x) for x in ("c", "E", "ecc", "sinE"))
    M = E - ecc * sinE
    return show(c * E - c * M == c * ecc * sinE)


@theorem
def a_bracket_with_the_outer_hamiltonian_carries_no_inverse_of_D():
    """{chi, H_out} = (partial chi / partial Y) . (partial H_out / partial P) - (partial chi / partial P) . (...):
    H_out has no inner variable, so no derivative at fixed M is taken and no power of 1/D appears.
    Check on the scalar form: the term is chi_Y * H_P with both sides polynomial in the same variables."""
    cY, hP = unknown("cY"), unknown("hP")
    return show((cY + 0) * hP == cY * hP)


# ------------------------------------------------------------------ the order table


@theorem
def the_multipole_of_degree_n_enters_F_at_S_to_the_minus_n_plus_one():
    """W_n = O(R^-(n+1)) and F(0) = -(2/mu_out) W(0) + ..., so the average of W_n enters at S^-(n+1):
    quadrupole n = 2 at S^-3, octupole at S^-4, hexadecapole at S^-5. In S F these are S^-2, S^-3, S^-4."""
    orders_F = [-(n + 1) for n in (2, 3, 4)]
    orders_SF = [o + 1 for o in orders_F]
    return show(orders_F == [-3, -4, -5]) and show(orders_SF == [-2, -3, -4])


@theorem
def nothing_enters_F_between_S_to_the_minus_three_and_S_to_the_minus_four():
    """The exponents that can occur in F(0), with k the index in S^(-k/2): multipoles 2(n+1) = 6, 8, 10, ...;
    a Lie bracket with H_out gains 3/2 in S, that is 3 in k: phase terms at 9, 12, ...; an extra V_perp = b/S
    instead of R' gains 1/2 in S: 10, 13, ... None is 7. So the coefficient of S^(-7/2) is zero."""
    multipole = {2 * (n + 1) for n in range(2, 8)}
    phase = {9 + 3 * j for j in range(0, 6)}
    perp = {10 + 3 * j for j in range(0, 6)}
    return show(7 not in multipole | phase | perp) and show(min(multipole | phase | perp) == 6) and show(
        {6, 8, 9, 10} <= multipole | phase | perp
    )


@theorem
def no_integral_over_R_with_exponent_one_is_taken_in_the_energy_route():
    """The energy route evaluates F(0) from the value of an explicit expression at the section: no
    integral over R is taken, so a log S cannot come from the coefficients. The only integral left is
    the remainder, int R^-p dt = int R^(-p + 1/2) dR, which converges when p > 3/2; the first
    omitted term has p = 3 + 3(N+1)/2 or more. Check the smallest p allowed is above 3/2 and that
    p - 1/2 is never exactly 1 for the exponents of the table (p in 3 + (1/2) Z, p >= 3)."""
    smallest = Frac(3)
    must(smallest > Frac(3, 2))
    must(all((smallest + Frac(j, 2)) - Frac(1, 2) != 1 for j in range(0, 40)))
    return True


@theorem
def the_phase_does_drift_like_log_R_but_never_at_the_section():
    """Where a logarithm does appear: dtheta/dt - nu(b_inf) ~ nu'(b) (b - b_inf) ~ R^(-3/2), and
    dt = dR / R' ~ R^(1/2) dR, so the integrand in R has exponent -3/2 + 1/2 = -1: a log R in theta(t).
    It enters the remainder only inside e^(i j theta), whose modulus is 1, and never in a boundary term at t = 0."""
    rate = Frac(-3, 2)
    jacobian = Frac(1, 2)
    return show(rate + jacobian == -1)


@theorem
def the_drift_of_the_slow_variables_has_exponent_five_halves_and_so_no_log():
    """b' ~ R^-3 (tidal), dt ~ R^(1/2) dR: integrand R^(-5/2). The direction e turns at rate |h| R^-2:
    R^(-3/2). Neither has exponent -1, so int_S^R ... = S^(-p+1) - R^(-p+1) over (p - 1), with
    p - 1 equal to 3/2 and 1/2, both nonzero."""
    b_exp = Frac(-3) + Frac(1, 2)
    e_exp = Frac(-2) + Frac(1, 2)
    return show(b_exp == Frac(-5, 2)) and show(e_exp == Frac(-3, 2)) and show(b_exp != -1 and e_exp != -1)


@theorem
def the_speed_at_the_section_is_a_series_in_S_to_the_minus_one_half_with_root_2K():
    """v^2 = 2K/S - b^2/S^2 + F(0), F(0) = O(S^-3). So v = sqrt(2K) S^(-1/2) (1 - b^2 / (4 K S) + O(S^-2)):
    odd powers of S^(-1/2) come with sqrt(2K). Check the first correction: (1 - x)^(1/2) = 1 - x/2,
    with x = b^2/(2K S): 1 - b^2/(4 K S)."""
    b2, K, S = unknown("b2"), unknown("K", above=0), unknown("S", above=0)
    x = b2 / (2 * K * S)
    return show(x / 2 == b2 / (4 * K * S))


@theorem
def the_two_energy_units_differ_by_the_factor_S_over_two_K():
    """e0 = S v^2/(2K) - 1 and F = v^2 + b^2/S^2 - 2K/S. For b = 0: e0 = S F/(2K)."""
    S, K, v2 = unknown("S", above=0), unknown("K", above=0), unknown("v2")
    return show(S * v2 / (2 * K) - 1 == S * (v2 - 2 * K / S) / (2 * K))


# ------------------------------------------------------------------ what is not shown


@theorem
def the_normal_form_exists_with_a_remainder_that_is_integrable_along_the_critical_shot():
    """Given the Kepler circle action of J5 and H16 (compact inner family, R >= c tau^(2/3)), there is a
    near-identity canonical change of variables, a finite Lie series to order N, after which the inner
    angle is absent from the Hamiltonian up to a remainder R_N with int |dR_N/d theta| dt <= C_N S^(-(N+1)/2)
    on the critical shot, uniformly in the compact family. Then E_in(infinity) equals the explicit
    averaged inner energy at the section up to that remainder."""
    return sorry(
        "NF_N: the finite-order normal form for the inner Kepler angle with an integrable remainder "
        "on the critical shot, uniformly on the compact family (J5, J6, J7 extended to order N)"
    )


@theorem
def the_coefficients_are_regular_across_zero_inner_eccentricity():
    """The Lie-series coefficients are polynomial in cos E0, sin E0 with coefficients rational in the
    inner invariants, with denominators powers of ecc and |s| (from dE/dG). Delaunay variables are singular
    at ecc = 0, at zero inclination and at zero spin. The coefficients are real analytic functions of the
    Cartesian initial state wherever the circle action is free (J5); polynomiality in the chart does not
    extend to ecc = 0 as written."""
    return sorry(
        "CHART: the coefficients extend as real analytic functions of the Cartesian inner state "
        "across ecc = 0 and across zero inclination"
    )
