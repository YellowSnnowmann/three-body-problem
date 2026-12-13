"""Lemma c2-m1-b5: equal inner masses, the same pair at every turn, limsup R = infinity, liminf R < infinity.

Second attempt. The first attempt (16 theorems, 6 sorries) is replaced by this file.

Joined by reading (no program checks these; see the .md file, section 0):
- GMPS = Guardia, Martin, Paradela, Seara, arXiv:2207.14351 v1. Read: sections 2 to 4 and the start of
  section 5 (coordinates (16)-(19), Lemma 4.1 with proof, the statements of Proposition 4.2, Theorem 4.3,
  Theorem 4.5, Proposition 4.6, Theorem 4.7, equation (54)). Not read: every proof except Lemma 4.1
  (Appendix C, sections 7 to 10).
- The Legendre expansion of the far potential and the Kepler relations x = cos E - e,
  y^2 = (1 - e^2) sin^2 E, dM = (1 - e cos E) dE (a = 1). Textbook, recalled.
- The saddle-at-a-pole count of section E below is a heuristic, not a proof. It is used only to check the
  reading of GMPS (it reproduces two exponents of their Proposition 4.2) and to size the open step T2.

What is shown exactly: the swap symmetry of the equal-mass potential; the consistency of the GMPS formulas
that place the bad point and the fixed points, and that both sit at the origin when m0 = m1; the inequality
that makes the first harmonic nonzero off the origin; the residues that decide which secular terms break
the rotation symmetry; the closest-pair inequality. What is not shown: the four dynamical steps T1 to T4,
named sorries at the end. Nothing here is a float.
"""

from fractions import Fraction as Q
from math import comb

from chemlean import *

# --- A. The swap symmetry --------------------------------------------------------------------
# Jacobi vectors: q = x_1 - x_0 (inner pair), Q = x_2 - centre of mass of 0 and 1 (far body).
# Body 0 is at -s0 q and body 1 at +s1 q from that centre, s0 = m1/(m0+m1), s1 = m0/(m0+m1).
# The far potential is m0 m2/|Q + s0 q| + m1 m2/|Q - s1 q|.

_X, _Y, _x, _y = unknown("X", "m"), unknown("Y", "m"), unknown("x", "m"), unknown("y", "m")
_m0, _m1 = unknown("m0", above=0), unknown("m1", above=0)


@theorem
def equal_masses_put_the_inner_centre_of_mass_at_the_midpoint():
    """m0 = m1 gives s0 = s1 = 1/2."""
    with given(_m0 == _m1):
        a1 = show(_m1 / (_m0 + _m1) == 1 / 2)
        a2 = show(_m0 / (_m0 + _m1) == 1 / 2)
    return a1 and a2


@theorem
def the_swap_q_to_minus_q_exchanges_the_two_far_distances():
    """With s0 = s1 = 1/2: |Q + q/2|^2 at -q is |Q - q/2|^2, and the reverse. So for m0 = m1 the
    potential, and the whole Hamiltonian (kinetic terms are even in the momenta), is invariant under
    (q, p) -> (-q, -p) with (Q, P) fixed. In GMPS variables this is
    (lambda, eta, xi) -> (lambda + pi, -eta, -xi) with (L, r, y) fixed: the hand step of the .md, section 2.
    """
    plus = lambda qx, qy: (_X + qx / 2) ** 2 + (_Y + qy / 2) ** 2  # noqa: E731
    minus = lambda qx, qy: (_X - qx / 2) ** 2 + (_Y - qy / 2) ** 2  # noqa: E731
    return show(plus(-_x, -_y) == minus(_x, _y)) and show(minus(-_x, -_y) == plus(_x, _y))


@theorem
def odd_multipoles_vanish_for_equal_masses_sampled():
    """W_l = m0 (-s0)^l + m1 s1^l is 0 for odd 3 <= l <= 15 when m0 = m1, and nonzero for sampled m0 != m1.
    (Kept from the first attempt. The swap symmetry above covers every l at once.)"""
    masses = [Q(1), Q(2), Q(1, 2), Q(3), Q(2, 3), Q(5, 7)]
    for a in masses:
        for b in masses:
            if a * (-b / (a + b)) + b * (a / (a + b)) != 0:  # l = 1: the dipole is 0 for all masses
                return False
            for l in range(3, 16, 2):
                w = a * (-b / (a + b)) ** l + b * (a / (a + b)) ** l
                if (a == b) != (w == 0):
                    return False
    return True


# --- B. Reading GMPS: the formulas fit together, and N3 = 0 puts everything at the origin --------
# Prop 4.2: L^[1] = nu~ exp(...) [ (N3/32) sqrt(pi/2) L0^6 T^(-1/2) - (3 N2/4) sqrt(pi) L0^(7/2) T^(3/2) eta0 + R1 ].
# Section 4.3: eta_bad = N3/(24 sqrt2 N2) L0^(5/2) T^-2. Theorem 4.5: A1 = 3 N2/(8 L0), A2 = -3 N2/(16 L0^2),
# A3 = -N3 15/(64 sqrt2) L0^(3/2); fixed points (47) eta0^j = (5 N3/(8 N2)) L0^3/sqrt(2 L0) T^-2.
# Here T = Theta - L0. Write every quantity as (rational) * N3/N2 * L0^(5/2) T^-2 / sqrt2: the sqrt(pi),
# sqrt2 and the powers of L0 and T cancel by hand (shown in the docstrings), and the rationals are checked.


@theorem
def the_bad_point_is_the_zero_of_the_first_harmonic():
    """Zero of (N3/32) sqrt(pi/2) L0^6 T^(-1/2) - (3N2/4) sqrt(pi) L0^(7/2) T^(3/2) eta0:
    eta0 = (N3/32)(1/sqrt2)(4/(3 N2)) L0^(5/2) T^-2. Rational part 1/32 * 4/3 = 1/24, as GMPS state."""
    return Q(1, 32) * Q(4, 3) == Q(1, 24)


@theorem
def the_scattering_map_terms_are_the_xi_derivative_of_the_zeroth_harmonic():
    """L^[0] bracket = (N2/8)(1 + 3 p/L0 - (3/2) p^2/L0^2) - N3 (15/64) L0^2/sqrt(2 L0) T^-2 (eta0 + xi0),
    p = eta0 xi0. Its xi0-derivative is (3N2/(8L0)) eta0 - (3N2/(8 L0^2)) eta0^2 xi0 - N3 (15/64) L0^(3/2)/sqrt2 T^-2,
    which is A1 eta0 + 2 A2 eta0^2 xi0 + A3 T^-2 with the A's of GMPS (46)."""
    _N2, _L0, _e, _s = unknown("N2", above=0), unknown("L0", above=0), unknown("eta0"), unknown("xi0")
    bracket = lambda xi: (_N2 / 8) * (1 + 3 * _e * xi / _L0 - Q(3, 2) * (_e * xi) ** 2 / _L0**2)  # noqa: E731
    # the derivative of a polynomial of degree 2 in xi is exact from three values:
    # f'(s) = (f(s + h) - f(s - h)) / (2 h) for any h != 0; take h = 1.
    deriv = (bracket(_s + 1) - bracket(_s - 1)) / 2
    A1, A2 = 3 * _N2 / (8 * _L0), -3 * _N2 / (16 * _L0**2)
    return show(deriv == A1 * _e + 2 * A2 * _e**2 * _s)


@theorem
def the_fixed_points_sit_fifteen_times_further_out_than_the_bad_point():
    """Fixed point of the leading map: A1 eta0 + A3 T^-2 = 0, eta0 = -A3 T^-2/A1
    = (15/64)(8/3) N3/(N2 sqrt2) L0^(5/2) T^-2 = (5/8) N3/(N2 sqrt2) L0^(5/2) T^-2, which is GMPS (47).
    Its ratio to eta_bad is (5/8)/(1/24) = 15. Both are proportional to N3."""
    return Q(15, 64) * Q(8, 3) == Q(5, 8) and Q(5, 8) / Q(1, 24) == 15


def n3(m0, m1, m2):
    """GMPS (35): N3 = m2^6 (m0 + m1)^7 / (m0^5 m1^5) (m1 - m0)."""
    return m2**6 * (m0 + m1) ** 7 / (m0**5 * m1**5) * (m1 - m0)


@theorem
def for_equal_inner_masses_the_bad_point_the_fixed_points_and_A3_are_all_at_zero():
    """N3 = 0 iff m0 = m1, for every m2 > 0 (sampled); then eta_bad = 0, A3 = 0 and eta0^j = 0 + O(T^-3 log^2 T).
    So the elliptic points of GMPS fall inside their excluded ball of radius rho T^-2 about eta_bad."""
    ms = [Q(1), Q(2), Q(1, 3), Q(7, 5)]
    return all((n3(a, b, c) == 0) == (a == b) for a in ms for b in ms for c in ms)


# --- C. The first harmonic is nonzero off the origin -----------------------------------------
# Swap symmetry + Fourier: L^[q](-z) = (-1)^q L^[q](z) (hand, .md section 2). So L^[1] is odd and
# L^[1](0) = 0. With N3 = 0, R1 is odd as well, R1(0) = 0, and GMPS's bound |D R1| <= C Theta gives
# |R1(z)| <= 2 C Theta |z| (mean value along the segment from 0; two derivatives, |xi0| = |eta0|).
# The eta0 term has size a Theta^(3/2) |z| with a = (3 N2/4) sqrt(pi) L0^(7/2) (1 - L0/Theta)^(3/2).
# Put s = sqrt(Theta).

_a, _C, _s = unknown("a", above=0), unknown("C"), unknown("s", above=0)


@theorem
def the_eta0_term_beats_the_remainder_once_theta_is_large():
    """If C >= 0 and a sqrt(Theta) >= 4 C, then a Theta^(3/2) - 2 C Theta >= (a/2) Theta^(3/2) > 0.
    So |L^[1](z)| >= nu~ e^(...) (a/2) Theta^(3/2) |z| > 0 for every z != 0 with |z| <= rho* Theta^(-3/2)."""
    with given(_C >= 0, _a * _s >= 4 * _C):
        a1 = show(_a * _s**3 - 2 * _C * _s**2 >= _a * _s**3 / 2)
    return a1


@theorem
def on_the_annulus_the_first_harmonic_is_as_large_as_the_gmps_octupole():
    """On |z| >= rho Theta^-2 the term Theta^(3/2) |z| is at least rho Theta^(-1/2): the power of the N3
    term in Prop 4.2, which GMPS compare with their errors (e^(...) Theta^(-5/2) log^2 Theta in M_Lambda).
    Exponents: 3/2 - 2 = -1/2 and -1/2 > -5/2."""
    return Q(3, 2) - 2 == Q(-1, 2) and Q(-1, 2) > Q(-5, 2)


# --- D. Which secular terms break the rotation eta -> e^(i th) eta -------------------------------
# Along the unperturbed homoclinic (GMPS Lemma 4.1): r~ = G0^2 (1 + tau^2)/2, ds = (1 + tau^2)/2 dtau,
# e^(i phi_h) = (tau + i)/(tau - i), eta = eta0 e^(i phi_h). A secular term eta^2 of the 2^l-pole gives
# int (1 + tau^2)^(-l) ((tau + i)/(tau - i))^2 dtau = int (tau + i)^(2 - l) (tau - i)^(-l - 2) dtau,
# and the term eta0 xi0 gives int (1 + tau^2)^(-l) dtau. Each decays like tau^-4 or faster, so the integral
# is 2 pi i Res_(tau = i) (the only pole above the real line). Gaussian rationals: (re, im).


def gmul(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def gpow(u, n):
    if n < 0:
        d = u[0] ** 2 + u[1] ** 2
        return gpow((u[0] / d, -u[1] / d), -n)
    out = (Q(1), Q(0))
    for _ in range(n):
        out = gmul(out, u)
    return out


def binom(p, k):
    """Generalized binomial coefficient C(p, k), p any integer, k >= 0."""
    out = Q(1)
    for j in range(k):
        out = out * (p - j) / (j + 1)
    return out


def integral_over_pi(p, n):
    """int_R (tau + i)^p (tau - i)^(-n) dtau / pi, for p - n <= -2: 2 i Res, Res = [w^(n-1)] (2i + w)^p."""
    if n <= 0:
        return (Q(0), Q(0))
    res = gmul((binom(p, n - 1), Q(0)), gpow((Q(0), Q(2)), p - (n - 1)))
    return gmul((Q(0), Q(2)), res)


@theorem
def the_quadrupole_secular_term_is_rotation_invariant():
    """l = 2: the eta0 xi0 term gives pi/2 != 0 (the twist, GMPS's N2 terms carry a factor pi), but the
    eta0^2 and xi0^2 terms give 0. Since <r^2 e^(2if)> is exactly (5/2) e^2 (section F), the first-order
    quadrupole secular potential along the parabola depends on |eta0| only, at every power of e."""
    return (
        integral_over_pi(-2, 2) == (Q(1, 2), Q(0))
        and integral_over_pi(0, 4) == (Q(0), Q(0))
        and integral_over_pi(-4, 0) == (Q(0), Q(0))
    )


@theorem
def the_hexadecapole_secular_term_breaks_the_rotation():
    """l = 4: the eta0^2 term gives int (tau + i)^-2 (tau - i)^-6 = 3 pi/32 != 0, and the xi0^2 term
    int (tau + i)^-6 (tau - i)^-2 = 3 pi/32 as well. With W_4 = m/8, h_2(P_4) = 5/16 and <r^4 e^(2if)> =
    (21/8) e^2 (2 + e^2) (section F) it is nonzero for equal masses. Size Theta^(1 - 2l) = Theta^-7
    against Theta^-3 for the quadrupole: relative Theta^-4."""
    return integral_over_pi(-2, 6) == (Q(3, 32), Q(0)) and integral_over_pi(-6, 2) == (Q(3, 32), Q(0))


# --- E. The exponent count (heuristic, a check of reading) -----------------------------------
# A Melnikov term from the 2^l-pole with factor e^(i lambda) e^(i (m - 1) phi_h): pole of order l + m at
# tau = i, saddle of u = (tau^3/3 + tau)/2 at the same point. Scaling tau - i ~ omega^(-1/2), omega ~ Theta^3,
# gives Theta^(1 - 2l) omega^((l + m - 1)/2) = Theta^((3m - l - 1)/2), times exp(-nu~ Theta^3 / 3 L0^3).


def exponent(l, m):
    return Q(1 - 2 * l) + Q(3 * (l + m - 1), 2)


@theorem
def the_exponent_count_reproduces_both_powers_of_gmps_proposition_4_2():
    """Octupole, circular (l = 3, m = 1): Theta^(-1/2), GMPS's N3 term. Quadrupole, e^(i lambda) eta
    (l = 2, m = 2): Theta^(3/2), GMPS's N2 eta0 term. Quadrupole, e^(i lambda) xi (l = 2, m = 0): Theta^(-3/2),
    which is the eta0-independent-direction part b xi0 inside GMPS's R1 = O(|eta0|). Ratio b/a ~ Theta^-3."""
    return (
        exponent(3, 1) == Q(-1, 2)
        and exponent(2, 2) == Q(3, 2)
        and exponent(2, 0) == Q(-3, 2)
        and exponent(2, 2) - exponent(2, 0) == 3
    )


@theorem
def the_constants_of_the_saddle_at_a_pole_do_not_vanish():
    """int_(Im s = -1) s^(-n) e^(-s^2) ds: by parts C_(n+2) = -(2/(n+1)) C_n, and C_0 = sqrt(pi), so
    C_2 = -2 sqrt(pi), C_4 = (4/3) sqrt(pi): the rational parts are nonzero. (By hand: the boundary terms vanish.)"""
    c = {0: Q(1)}
    for n in (0, 2):
        c[n + 2] = -Q(2, n + 1) * c[n]
    return c[2] == -2 and c[4] == Q(4, 3)


# --- F. Kepler averages over the mean anomaly ------------------------------------------------
# a = 1, c = cos E. x = c - e, y^2 = (1 - e^2)(1 - c^2), dM/dE = 1 - e c. The real part of
# (x + iy)^2 is x^2 - y^2; the imaginary part 2xy is odd in E and averages to 0 (by hand).
# Polynomials in (e, c) are dicts {(power of e, power of c): coefficient}.


def pmul(a, b):
    out = {}
    for (i, j), u in a.items():
        for (k, l), v in b.items():
            out[(i + k, j + l)] = out.get((i + k, j + l), Q(0)) + u * v
    return {k: v for k, v in out.items() if v != 0}


def padd(a, b, sign=1):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, Q(0)) + sign * v
    return {k: v for k, v in out.items() if v != 0}


def mean_over_E(p):
    """<c^(2k)> = C(2k, k)/4^k, odd powers 0. Returns {power of e: coefficient}."""
    out = {}
    for (i, j), v in p.items():
        if j % 2 == 0:
            out[i] = out.get(i, Q(0)) + v * Q(comb(j, j // 2), 4 ** (j // 2))
    return {k: v for k, v in out.items() if v != 0}


_xk = {(0, 1): Q(1), (1, 0): Q(-1)}
_y2 = pmul({(0, 0): Q(1), (2, 0): Q(-1)}, {(0, 0): Q(1), (0, 2): Q(-1)})
_x2 = pmul(_xk, _xk)
_r2 = padd(_x2, _y2)
_re_z2 = padd(_x2, _y2, -1)
_dM = {(0, 0): Q(1), (1, 1): Q(-1)}


@theorem
def the_kepler_relations_used_are_consistent():
    """r^2 = x^2 + y^2 equals (1 - e cos E)^2 exactly."""
    return _r2 == pmul(_dM, _dM)


@theorem
def the_two_averages_that_set_the_secular_terms():
    """<r^2 e^(2if)> = (5/2) e^2 exactly; <r^4 e^(2if)> = (21/4) e^2 + (21/8) e^4 exactly."""
    q2 = mean_over_E(pmul(_re_z2, _dM))
    q4 = mean_over_E(pmul(pmul(_re_z2, _r2), _dM))
    return q2 == {2: Q(5, 2)} and q4 == {2: Q(21, 4), 4: Q(21, 8)}


# --- G. The closest pair ---------------------------------------------------------------------


@theorem
def the_inner_pair_is_the_closest_when_the_far_body_is_twice_as_far():
    """Equal masses: the far gaps are |Q + q/2| and |Q - q/2|. If |Q| >= 2|q| > 0 then both exceed |q|."""
    with given(_X**2 + _Y**2 >= 4 * (_x**2 + _y**2), _x**2 + _y**2 > 0):
        a1 = show((_X + _x / 2) ** 2 + (_Y + _y / 2) ** 2 > _x**2 + _y**2)
        a2 = show((_X - _x / 2) ** 2 + (_Y - _y / 2) ** 2 > _x**2 + _y**2)
    return a1 and a2


# --- H. What is not shown --------------------------------------------------------------------


@theorem
def t1_channels_and_scattering_maps_on_the_punctured_disc():
    """T1. For m0 = m1, every m2 > 0, Theta large: GMPS Theorem 4.5 holds on the annulus
    D0 = {rho Theta^-2 <= |eta0| <= rho Theta^(-3/2)}, without its fixed-point clause (47)-(48): two
    homoclinic channels, two symplectic scattering maps of the form (45) with A3 = 0, each odd under
    eta0 -> -eta0. GMPS state 4.5 only for m0 != m1; the hypotheses visible in 4.2 and 4.3 hold with the
    same margins (sections B and C). Section 9.1 (the proof) is not read."""
    return sorry("GMPS Theorem 4.5 for m0 = m1 on the annulus D0 (proof in GMPS section 9.1, not read)")


@theorem
def t2_the_two_scattering_maps_do_not_share_their_invariant_circles():
    """T2 (the real gap). In action-angle coordinates (phi, J) of S^1 on D0, the J-part of S^2 o (S^1)^-1 - id,
    Delta_J(phi, J), has a simple zero in phi at some J, with |d Delta_J / d phi| above the error terms.
    At leading order Delta_J = 0: both maps commute with eta0 -> e^(i th) eta0 (section D, and the .md,
    section 5). The candidates are the b xi0 term (relative Theta^-3) and the hexadecapole (relative
    Theta^-4); GMPS's stated relative errors are Theta^-1 log^2 Theta."""
    return sorry("rotation-breaking part of the channel difference: nonzero and above the error terms")


@theorem
def t3_isolating_block_and_return_map_away_from_a_fixed_point():
    """T3. GMPS Theorem 4.7 (2)-(3) and sections 5 to 10, with the block placed at the zero of T2 instead of
    at the elliptic fixed point of S^1, which for m0 = m1 lies in the excluded ball."""
    return sorry("GMPS isolating block and shift (Thm 4.7, sections 5-10, not read) for a block at a zero of Delta_J")


@theorem
def t4_the_hyperbolic_set_keeps_the_gaps():
    """T4. On the invariant set: |Q| >= 2|q| at all times and |q| >= d > 0 (section G turns this into
    'the pair {0, 1} is the closest pair at every turn'). This is the join J-G of c5-s2tail-A1."""
    return sorry("uniform control of the three gaps on the GMPS invariant set (J-G of c5-s2tail-A1)")


@theorem
def c2_m1_b5_equal_mass_fixed_pair_oscillatory_orbit():
    """For m_i = m_j and every m_k > 0, planar: a real start with E < 0, NOHIT(d) for some d > 0, the pair
    {i, j} closest at every turn, limsup R_n = infinity, liminf R_n < infinity. Conditional on T1 to T4."""
    shown = (
        the_swap_q_to_minus_q_exchanges_the_two_far_distances()
        and for_equal_inner_masses_the_bad_point_the_fixed_points_and_A3_are_all_at_zero()
        and the_eta0_term_beats_the_remainder_once_theta_is_large()
        and the_quadrupole_secular_term_is_rotation_invariant()
        and the_inner_pair_is_the_closest_when_the_far_body_is_twice_as_far()
    )
    dynamics = (
        t1_channels_and_scattering_maps_on_the_punctured_disc()
        and t2_the_two_scattering_maps_do_not_share_their_invariant_circles()
        and t3_isolating_block_and_return_map_away_from_a_fixed_point()
        and t4_the_hyperbolic_set_keeps_the_gaps()
    )
    return shown and dynamics
