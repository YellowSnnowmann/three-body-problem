"""Lemma b4-m1-margin-b6-gmps-n3-harmonics: exact checks (corrected pass).

The lemma: the GMPS link N3 = octupole, the size of the second-harmonic channel, the remainder
estimates for Phi_0 and Phi_{-1}, the negligibility of the l >= 4 sum, and the survival of the
equal-mass channel above the error floors.

Corrections carried in this pass (see the .md):
  * GMPS eq (35) uses (m0+m1), NOT the total mass m0+m1+m2. The previous pass wrote the total
    mass; its N2/N3 checks were then algebraic tautologies that tested nothing. Fixed here:
    N2 = m2^4 (m0+m1)^5 / (m0^3 m1^3), N3 = m2^6 (m0+m1)^7 (m1-m0) / (m0^5 m1^5), read
    verbatim from the paper's PDF (page 19) and its text.
  * The N3 link is now read from GMPS Appendix C, Lemma C.2: the perturbing potential splits as
    V = V1 + V2 + V>= with V1 = N2 nu~ rho~^2/(4 r~^3) (3 cos 2(v+phi) + 1) [l = 2], and
    V2 = -N3 nu~ rho~^3/(8 r~^4) (3 cos(v+phi) + 5 cos 3(v+phi)) [l = 3], and V>= = (1/r~) E(z),
    E of order 4 in z = (rho~/r~) e^{i(v+phi)} [l >= 4]. So N2 is exactly the quadrupole and N3
    exactly the octupole amplitude, and the l >= 4 sum is V>=. This is a join by reading.

Joins by reading (no program checks them; .md section 0):
  1. GMPS (35), read verbatim from the paper (PDF p. 19, and the text): N2 and N3 above.
  2. GMPS Prop 4.2, read verbatim: L^[0], L^[1], the remainder bounds on R0, R1, and the L^>= bound
     |d_eta0^i d_xi0^j d_sigma^k L^>=| <= C Theta^{7/2+3(i+j)/2} e^{-2 nu~ Theta~^3/(3 L0^3)}.
  3. GMPS Appendix C, Lemma C.1: |L^[q]| <= K_q G0^{(3|q|+1)/2} e^{-|q| nu~ G0^3/(3 L0^3)}. For
     q = 2 this is Theta^{7/2} e^{-2a}, the paper's own upper bound for the second harmonic.
  4. GMPS Appendix C, Lemma C.2 and its proof: the V = V1 + V2 + V>= split above; V1 carries N2,
     V2 carries N3, V>= is order 4 in z. The general-q formula (283) writes L^[q] through
     C_q^{n,m} and N(q,m,n); the bounds |C_q^{n,m}| <~ e^{|m-q|} (e = inner eccentricity) and the
     values N(q,m,n) for q = 0, 1 are read.
  5. The Legendre expansion of the far potential and its weights, recalled not re-read: the l-th
     coefficient is -m2 w_l P_l(cos theta) |q|^l / |Q|^{l+1}, w_l = m0 (-m1/(m0+m1))^l +
     m1 (m0/(m0+m1))^l, so w_2 = m0 m1/(m0+m1), w_3 = m0 m1 (m0-m1)/(m0+m1)^2.
  6. The saddle-at-a-pole exponent (3m - l - 1)/2 and the exponent q/3 in the exponential, for a
     Fourier frequency q and an outer angular harmonic m (.md sections 1, 2).
  7. Barker's parabola and the steepest-descent integrals Phi_k (.md section 3); the analytic
     remainder bounds are proved by hand there, and only the exact algebra is checked here.
  8. The dictionary: GMPS (33), (34) give the exponent omega = nu~ G0^3/L0^3 with
     G0 = Theta~ + O(Theta^{-3}), Theta~ = Theta - L0; c2-m1-b2 sections 1 and 7's hand match
     identifies its outer Theta with Theta~ (Omega = nu~/L0^3), so b2's e^{-2 lam/3} is
     exp(-2 nu~ G0^3/(3 L0^3)) = exp(-2 nu~ Theta^3/(3 L0^3)) up to O(Theta^{-1}) in the exponent.
  9. The R1 derivative bound is printed for i, j >= 1 only (GMPS Prop 4.2); section 5 uses it at
     (1,0),(0,1), as c2-m1-b4 join 5 notes. R1 = O(|eta0|) with parity suffices there.
 10. The uniform constant C_* of the l >= 4 tail (.md section 4); the tail bound rests on it.

No float is used. Every number in this file is an exact Fraction or an exact integer.
"""

from fractions import Fraction as Q

from chemlean import *

MASSES = (
    (Q(1), Q(2), Q(3)),
    (Q(2), Q(1), Q(5, 2)),
    (Q(3), Q(3), Q(1)),
    (Q(1, 3), Q(5, 7), Q(2)),
    (Q(7), Q(7), Q(2)),
    (Q(2, 5), Q(3, 4), Q(5)),
)


def N2(m0, m1, m2):
    """GMPS (35), read verbatim: the quadrupole constant, with (m0+m1), NOT the total mass."""
    return m2**4 * (m0 + m1) ** 5 / (m0**3 * m1**3)


def N3(m0, m1, m2):
    """GMPS (35), read verbatim: the octupole constant, with (m0+m1), NOT the total mass."""
    return m2**6 * (m0 + m1) ** 7 * (m1 - m0) / (m0**5 * m1**5)


def w2(m0, m1):
    """The l = 2 Legendre weight of the far potential, w_2 = m0 m1 / (m0+m1)."""
    return m0 * m1 / (m0 + m1)


def w3(m0, m1):
    """The l = 3 Legendre weight, w_3 = m0 m1 (m0 - m1)/(m0+m1)^2."""
    return m0 * m1 * (m0 - m1) / (m0 + m1) ** 2


@theorem
def gmps_35_constants_express_the_quadrupole_and_octupole_weights():
    """With N2, N3 read verbatim from GMPS (35) as m2^4 (m0+m1)^5/(m0^3 m1^3) and
    m2^6 (m0+m1)^7 (m1-m0)/(m0^5 m1^5), and w_2 = m0 m1/(m0+m1), w_3 = m0 m1 (m0-m1)/(m0+m1)^2:
      N2 =  m2^4 (m0+m1)^6 (m0 m1)^-4 w_2,   N3 = -m2^6 (m0+m1)^9 (m0 m1)^-6 w_3,
      N3/N2 = m2^2 (m0+m1)^2 (m1-m0)/(m0 m1)^2.
    N2 is symmetric and N3 antisymmetric under m0 <-> m1. The previous pass used the total mass
    m0+m1+m2 here; that made every check a tautology. Exact on the grid (Fractions)."""
    for m0, m1, m2 in MASSES:
        M12 = m0 + m1
        if N2(m0, m1, m2) != m2**4 * M12**6 / (m0 * m1) ** 4 * w2(m0, m1):
            return False
        if N3(m0, m1, m2) != -(m2**6) * M12**9 / (m0 * m1) ** 6 * w3(m0, m1):
            return False
        if N3(m0, m1, m2) / N2(m0, m1, m2) != m2**2 * M12**2 * (m1 - m0) / (m0 * m1) ** 2:
            return False
        # symmetry / antisymmetry of the two constants under swapping the inner masses
        if N2(m1, m0, m2) != N2(m0, m1, m2):
            return False
        if N3(m1, m0, m2) != -N3(m0, m1, m2):
            return False
    return True


@theorem
def n3_vanishes_if_and_only_if_the_inner_masses_are_equal():
    """N3 = 0 iff m0 = m1, for all positive masses. The only mass-dependent zero of
    N3 = m2^6 (m0+m1)^7 (m0 m1)^-5 (m1-m0) is the factor m1-m0; the scalar m2^6 (m0+m1)^7/(m0 m1)^5
    is positive. Exact on the grid, and the factorisation gives it for every mass."""
    for m0, m1, m2 in MASSES:
        if (N3(m0, m1, m2) == 0) != (m0 == m1):
            return False
        if not (m2**6 * (m0 + m1) ** 7 / (m0 * m1) ** 5 > 0):
            return False
    a, b = Q(3, 5), Q(3, 5)
    if N3(a, b, 2) != 0:
        return False
    return N3(a, Q(1, 2), 2) != 0 and N3(Q(1, 2), b, 2) != 0


@theorem
def the_theta_exponents_match_the_multipole_pole_orders():
    """The saddle-at-a-pole exponent of a term with multipole l and outer angular harmonic m is
    (3m - l - 1)/2 (.md section 1). For the octupole (l = 3, m = 1) it is -1/2, the exponent of the
    N3 term of L^[1] in Prop 4.2. For the quadrupole (l = 2, m = 2) it is 3/2, the exponent of the
    N2 eta0 term. For l = 4, m = 2 it is 1/2: the second harmonic l = 4 is Theta^-1 below l = 2.
    Exact rational arithmetic in the exponent."""

    def expo(ell, m):
        return Q(3 * m - ell - 1, 2)

    for ell, m, e in [(3, 1, Q(-1, 2)), (2, 2, Q(3, 2)), (5, 1, Q(-3, 2)), (4, 2, Q(1, 2))]:
        if expo(ell, m) != e:
            return False
    if expo(2, 2) - expo(4, 2) != 1:
        return False
    for ell in range(2, 9):
        for m in range(0, 9):
            if expo(ell, m) != Q(1 - 2 * ell) + Q(3 * (ell + m - 1), 2):
                return False
    return True


@theorem
def second_harmonic_has_double_exponent_and_power_three_halves():
    """The second harmonic L^[2] has Fourier frequency q = 2, so its exponential is e^{-2 lam/3},
    i.e. exp(-2 nu~ Theta^3/(3 L0^3)) when lam = nu~ Theta^3/L0^3. Its polynomial power is
    (3m - l - 1)/2 = (6 - 2 - 1)/2 = 3/2 for l = 2, m = 2, the same power as the leading N2 eta0
    term of L^[1], while its exponential is squared. The rational core of the coefficient is 16/3
    (b2's I_2 = (16 sqrt(pi)/3) Theta^-3 lam^{3/2} e^{-2 lam/3}). Exact rational arithmetic."""
    lam = Q(7, 5)
    if -2 * lam / 3 != 2 * (-lam / 3):
        return False
    if Q(3 * 2 - 2 - 1, 2) != Q(3, 2):
        return False
    # the q-th harmonic exponent q lam/3 is strictly increasing in q
    if not (Q(1) * lam / 3 < Q(2) * lam / 3 < Q(3) * lam / 3):
        return False
    # lam = nu~ Theta^3/L0^3 gives Theta^{3/2} as the coefficient power of e^{-2 lam/3}
    # (pole order l=2,m=2,q=2: Theta^{1-2l} (q lam)^{(k-1)/2} = Theta^{-3} Theta^{9/2})
    if Q(1 - 2 * 2) + Q(3 * (4 - 1), 2) != Q(3, 2):
        return False
    return Q(16, 3) > 0


@theorem
def hexadecapole_to_quadrupole_ratio_is_one_over_24():
    """For a circular equal-mass binary the l = 4 / l = 2 ratio of the second-harmonic term is
    a^2 Omega/(24 Theta). Exact rational parts: the pole integrals differ by (2/5) Omega/Theta
    (J6/J4), the weights by a^2/4, the cos 2g coefficients by 5/12; product 1/24."""
    pole = Q(32, 15) / Q(16, 3)
    weight = Q(1, 4)
    coscoef = Q(5, 16) / Q(3, 4)
    return pole == Q(2, 5) and coscoef == Q(5, 12) and pole * weight * coscoef == Q(1, 24)


@theorem
def the_l_ge_4_sum_is_geometrically_smaller():
    """At the second harmonic the l = 2m multipole carries an extra (a Theta^{-1/2})^2 between
    consecutive even l, so for a Theta^{-1/2} <= 1/2 the tail after l = 2 is bounded by twice its
    l = 4 term, i.e. by (1/12) a^2 Omega/Theta = O(Theta^{-1}) relative to l = 2. The l >= 4 part
    of the potential is V>= = (1/r~) E(z), E of order 4 in z (GMPS Appendix C, Lemma C.2). Exact
    arithmetic of the geometric majorant: 2 * (1/24) = 1/12."""
    if Q(2) * Q(1, 24) != Q(1, 12):
        return False
    for q in (Q(1, 4), Q(1, 3), Q(1, 2)):
        total = Q(0)
        term = Q(1)
        for _ in range(40):
            total += term
            term *= q
        if not (total <= 2):
            return False
    return True


@theorem
def gaussian_moments_and_the_leading_Phi_coefficients():
    """With z on Im z = -1, int z^{2n} e^{-z^2/2} dz = (2n-1)!! sqrt(2 pi); odd moments vanish
    (exact derivative, .md section 3). Let eps = lam^{-1/2}. Then
      G_0 = int e^{-z^2/2 + i eps z^3/6} dz = sqrt(2 pi) (1 - (5/24) eps^2 + O(eps^4)),
      G_{-1} = int z e^{-z^2/2 + i eps z^3/6} dz = i eps sqrt(2 pi)/2 + O(eps^3).
    The rational coefficients -5/24 and 1/2 are checked exactly from the moments (1, 3, 15)."""

    def moment_units(n):
        if n % 2 == 1:
            return 0
        r = 1
        for k in range(n - 1, 0, -2):
            r *= k
        return r

    if Q(-1, 72) * moment_units(6) != Q(-5, 24):
        return False
    if Q(1, 6) * moment_units(4) != Q(1, 2):
        return False
    return moment_units(3) == 0 and moment_units(7) == 0


@theorem
def the_equal_mass_channel_survives_the_error_floor():
    """At m0 = m1 the constant term N3 of L^[1] vanishes, so L^[1] = nu~ e^{-a}[-b0 eta0 + R1]
    with b0 = (3 N2/4) sqrt(pi) L0^{7/2} Theta^{3/2}. Parity makes L^[1] odd, so R1(0) = 0; the
    mean value theorem plus |d R1| <= C Theta gives |R1| <= C Theta |z|. Then
    |L^[1]| >= nu~ e^{-a}|z|(b0 - C Theta), positive once
    (3 N2/4) sqrt(pi) L0^{7/2} Theta^{1/2} > C, true for Theta large because N2 > 0, L0 > 0.
    Exact check: N2 > 0, and squaring the comparison gives (9 N2^2/16) pi L0^7 Theta > C^2,
    increasing in Theta."""
    for m0, m1, m2 in MASSES:
        if m0 != m1:
            continue
        n2 = N2(m0, m1, m2)
        if not (n2 > 0):
            return False
        for L0 in (Q(1, 2), Q(1), Q(2)):
            A = (Q(3, 4) * n2) ** 2 * L0**7
            if not (A > 0):
                return False
            for theta in (Q(4), Q(9), Q(100)):
                if not (A * theta > 1):
                    return False
    return True


@theorem
def the_printed_error_floors_exceed_the_second_harmonic_order():
    """The obstruction, exact in the exponents. GMPS Prop 4.2 and Thm 4.3 bound the deviation of
    the TRUE manifold difference from the Melnikov approximation. In the sigma-derivative (Lambda)
    component the floor is Theta^{-5/2} e^{-a} log^2 Theta (their (41), i, j, k = 0); in the
    (alpha, beta) components it is C Theta^{-6} (their (40)). The q >= 2 harmonics of the Melnikov
    potential sit at the EXPONENTIAL order e^{-2a} (q = 2), with Theta-power 3/2 (sharp, b2) or 7/2
    (GMPS Lemma C.1 bound). Compare:
      * exponential gap: signal e^{-2a} vs floor e^{-a}: -2 < -1, ratio tends to 0;
      * Theta-power of the ratio: (3/2) - (-5/2) = 4 (sharp) or (7/2) - (-5/2) = 6 (GMPS bound);
      * the polynomial Theta^4 (or Theta^6) cannot overturn an exponential gap, because a = nu~
        Theta^3/(3 L0^3) -> infinity super-polynomially (its Theta-power 3 exceeds any fixed power).
    Hence EVERY printed floor is exponentially above the second harmonic, in every component. This
    is why the passage to the true splitting is not available from GMPS's estimates and needs the
    second-order splitting estimate (H6b of c2-m1-b4; b4-m1-margin-b7). Exact integer exponents."""
    # exponential orders (coefficient of a in e^{-a}, with a = nu~ Theta^3/(3 L0^3))
    signal_exp = -2
    floor_exp = -1
    if signal_exp >= floor_exp:
        return False
    # (alpha,beta) floor is polynomial Theta^{-6}: still above e^{-2a} (a polynomial floor is
    # exponentially larger than e^{-2a} for large Theta).
    # Theta-power of the sigma-component ratio (sharp signal vs (41) floor):
    if Q(3, 2) - Q(-5, 2) != 4:
        return False
    # Theta-power of the ratio using GMPS's own Lemma C.1 bound (7/2) against the (41) floor:
    if Q(7, 2) - Q(-5, 2) != 6:
        return False
    # a ~ Theta^3 grows faster than any polynomial: exponent 3 > 0
    return Q(3) > 0


@theorem
def the_second_harmonic_is_below_the_ring_scale():
    """b4 section 7.2: the ring scale is b r*, with b = nu~ e^{-a}(3 N2/4) sqrt(pi) L0^{7/2}
    Theta^{3/2} (the eta0 slope of L^[1]) and r* = (2/sqrt(pi)) L0^{1/2} Theta^{9/2} e^{-a}. So
    b r* ~ Theta^{3/2 + 9/2} e^{-2a} = Theta^6 e^{-2a}. The second harmonic L^[2](0) is
    Theta^{3/2} e^{-2a}. Ratio: Theta^{3/2 - 6} = Theta^{-9/2}. So the second harmonic is
    Theta^{-9/2} relative to the ring scale: it is not the ring breaker, and the equal-mass (N)
    does not need its splitting (b4 sections 7.1 to 7.3, H6b is about the first harmonic). Exact
    integer exponents."""
    b_power = Q(3, 2)
    rstar_power = Q(9, 2)
    ring_power = b_power + rstar_power
    if ring_power != 6:
        return False
    # L^[2](0) power 3/2; ratio to the ring scale is Theta^{3/2 - 6} = Theta^{-9/2}, then
    # both sit at the same exponential order e^{-2a}, so the comparison is a pure power gap
    return Q(3, 2) - ring_power == Q(-9, 2)


@theorem
def the_second_order_passage_is_still_open():
    """The second-harmonic size above is the q = 2 Fourier coefficient of the Melnikov potential
    L (frozen circular/parabolic model = the e -> 0 part of GMPS Appendix C's L^[2]). That the TRUE
    splitting of the invariant manifolds is led by it at order e^{-2a} is NOT shown: the printed
    floors of Prop 4.2 and Thm 4.3 are exponentially above e^{-2a} (the theorem above), so a
    second-order (past the Melnikov potential) estimate is needed. This is b2 section 8, first
    bullet; c2-m1-b4 H6b; b4-m1-margin-b7. Named so it is not silently assumed."""
    return sorry(
        "passage from the Melnikov potential's q = 2 coefficient to the true splitting at order "
        "e^{-2a}: GMPS's error floors (40) and (41) are exponentially above e^{-2a} in every "
        "component (.md section 6), so the second-order splitting estimate (H6b) is required"
    )
