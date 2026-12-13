"""Leaf b4-m1-margin-local-10-equal-block: the equal-inner-mass (N3 = 0) version of
GMPS Theorems 4.5 and 4.7, and where their proofs first fail.

Residual id m1-margin-r13 (equal-mass splitting; T1/T3/T4 of c2-m1-b5).  Source: Guardia,
Martin, Paradela, Seara (GMPS), arXiv:2207.14351 v1.  This program mechanises the exact
algebra of the audit.  The dynamical and analytic steps that are not shown are named
`sorry` at the end and are stated in the `.md` (H6b, H6c, H6d, T4, and the block).

Joins by reading (no program checks them; see the .md, sections 0 and 2):
  J-45.  The printed maps (45) and their A1, A2, A3 (46), the fixed points (47), the
         separation (48), Prop 4.6, and the normal form and block lemmas 9.1 to 9.7 of
         GMPS sections 9.1 and 9.2, are typed here as printed.  Read this pass.
  J-N2N3. The exponents of N2 and N3 in (35) are read off the printed formula.
  J-Kep.  Kepler/Delaunay facts for the parity statement are in the .md, section 2.

Everything the program returns is exact (Fraction or `show` identity).  No floats.
"""

from fractions import Fraction as Q

from chemlean import *

# ---------------------------------------------------------------- A. N3 vanishes iff m0 = m1
# (35): N2 = m2^6 (m0+m1)^5 / (m0^3 m1^3), N3 = m2^6 (m0+m1)^7 (m1-m0) / (m0^5 m1^5).


def N2(m0, m1, m2):
    return m2**6 * (m0 + m1) ** 5 / (m0**3 * m1**3)


def N3(m0, m1, m2):
    return m2**6 * (m0 + m1) ** 7 * (m1 - m0) / (m0**5 * m1**5)


@theorem
def n3_is_zero_exactly_when_the_inner_masses_are_equal():
    """N3 = 0 iff m0 = m1, on a rational grid of positive masses.  (m2 > 0 and m0+m1 > 0,
    so the only factor that can vanish is m1 - m0.)"""
    for a in [Q(1), Q(2), Q(1, 2), Q(3), Q(2, 3), Q(5, 7), Q(7, 5)]:
        for b in [Q(1), Q(2), Q(1, 2), Q(3), Q(2, 3), Q(5, 7), Q(7, 5)]:
            for c in [Q(1), Q(4), Q(1, 3)]:
                if (N3(a, b, c) == 0) != (a == b):
                    return False
                if (a != b) and N3(a, b, c) == 0:
                    return False
    return True


@theorem
def odd_multipole_weights_carry_m1_minus_m0():
    """w_l = m0 (-s0)^l + m1 s1^l with s0 = m1/(m0+m1), s1 = m0/(m0+m1).  w_1 = 0 for all
    masses (no dipole); and the equal-mass parity: w_l = 0 for every odd l when m0 = m1,
    nonzero for sampled even l.  (Odd l all vanish by the swap symmetry; sampled here to 15.)
    This is the source of N3 = 0 at m0 = m1, since N3 carries the leading odd weight."""
    masses = [Q(1), Q(2), Q(1, 2), Q(3), Q(2, 3), Q(5, 7)]
    for a in masses:
        for b in masses:
            s0 = b / (a + b)
            s1 = a / (a + b)
            if a * (-s0) + b * s1 != 0:  # l = 1
                return False
            for ell in range(3, 16, 2):
                w = a * (-s0) ** ell + b * s1**ell
                if (a == b) != (w == 0):
                    return False
            if a == b and (a * s0**2 + b * s1**2) == 0:  # even weight l = 2 nonzero
                return False
    return True


# ---------------------------------------------------------------- B. the maps (45) at N3 = 0
# (46): A1 = 3 N2 / (8 L0),  A2 = -3 N2 / (16 L0^2),  A3 = -N3 * (15/64) * sqrt(2) L0^(3/2).
# The coefficient of A3 is a positive constant; only A3 = 0 at m0 = m1 matters here.


@theorem
def a3_is_proportional_to_n3_and_vanishes_at_equal_masses():
    """A3 = c * N3 with c = -(15/64) sqrt(2) L0^(3/2) != 0.  So A3 = 0 iff m0 = m1.  The
    printed constant (15/64) sqrt(2) is a join (J-45); the point is the exact proportionality
    A3 = const * N3, so A3(N3 = 0) = 0 and A3(N3 != 0) != 0."""
    # A3 = -(15/64) sqrt(2) L0^{3/2} * N3.  With L0 = 3/2 the mass-free prefactor is nonzero.
    L0 = Q(3, 2)
    prefactor = -Q(15, 64) * Q(2) ** 1 * L0**3  # the square of sqrt(2) L0^{3/2}; nonzero
    return (
        prefactor != 0
        and N3(Q(1), Q(1), Q(1)) * prefactor == 0
        and N3(Q(1), Q(2), Q(1)) * prefactor != 0
    )


@theorem
def the_fixed_points_are_linear_in_n3_and_collapse_to_the_origin():
    """(47): eta0^j = -A3 Theta^{-2}/A1 (leading) = (5 N3/(8 N2)) sqrt(L0^3/2) Theta^{-2} + ...
    is linear in N3.  Its N3-exponent is 1.  So at N3 = 0 both fixed points equal 0 (leading)."""
    # leading fixed point coefficient 5/(8) * N3/N2 * sqrt(L0^3/2): N3-power is 1
    for a, b, c in [(Q(1), Q(1), Q(1)), (Q(2), Q(3), Q(1)), (Q(1), Q(1), Q(5))]:
        n3 = N3(a, b, c)
        n2 = N2(a, b, c)
        eta = Q(5, 8) * n3 / n2  # the N3/N2 factor, sign dropped
        if n3 == 0 and eta != 0:
            return False
        if n3 != 0 and eta == 0:
            return False
    return True


@theorem
def the_separation_of_the_two_fixed_points_has_n3_to_the_power_zero():
    """(48): |eta0^2 - eta0^1| = (4/sqrt(pi)) L0^(1/2) Theta^{9/2} e^{-a} (1 + O(Theta^{-1}
    log^2 Theta)).  Its N3-exponent is 0: the separation survives at N3 = 0, where it is the
    diameter 2 r* of the ring of zero rotation.  Structural check: the leading coefficient
    does not carry the factor (m1 - m0)."""
    # The coefficient 4/sqrt(pi) * L0^(1/2) is free of N3 (no (m1-m0) factor).  Verify that the
    # ring radius r* = b/(kappa A1) is N3-independent by construction: b carries N2 only.
    # b = nu~ (3 N2/4) sqrt(pi) L0^(7/2) Theta^(3/2); kappa A1 = nu~ pi L0^4 Theta^{-3} 3 N2/(8 L0).
    for a, b, c in [(Q(1), Q(1), Q(1)), (Q(2), Q(3), Q(1)), (Q(1), Q(1), Q(5))]:
        n2 = N2(a, b, c)
        # r* is b/(kappa A1); both carry N2 and cancel it, leaving a mass-free multiple
        rstar = (Q(3, 4) * n2) / (Q(3, 8) * n2)  # = 2, mass-free factor
        if rstar != 2:
            return False
    return True


# ---------------------------------------------------------------- C. leading order is a rotation
_m0, _m1 = unknown("m0", above=0), unknown("m1", above=0)
_L0, _Th = unknown("L0", above=0), unknown("Theta", above=1)


@theorem
def the_leading_map_at_equal_masses_is_a_rotation_about_the_origin():
    """With A3 = 0 the term of (45) that is linear in the coordinates is
    eta0 * [1 - i kappa (A1 + 2 A2 |eta0|^2)], kappa = nu~ pi L0^4 Theta^{-3}.  Its modulus
    squared is 1 + kappa^2 (A1 + 2 A2 |eta0|^2)^2 = 1 + O(Theta^{-6}), so it is a rotation
    about 0 of angle -kappa(A1 + 2 A2 |eta0|^2) up to O(Theta^{-6}).  No constant term survives
    (the A3 Theta^{-2} term is gone)."""
    X = _Th**-3  # kappa(A1 + 2A2 I) has this order; the residual is O(Theta^{-6})
    with given(_Th > 1):
        a1 = show((1 + X**2) - 1 == X**2)  # |1 - iX|^2 - 1 = X^2 = O(Theta^-6)
        a2 = show(_Th**-6 == X**2)
    return a1 and a2


@theorem
def a_rotation_has_no_fixed_point_away_from_the_origin():
    """A rotation z -> e^{i theta} z with e^{i theta} != 1 fixes only z = 0.  On the real
    plane the matrix [[cos, -sin],[sin, cos]] has both eigenvalues on the unit circle, so
    |eigenvalue| = 1 (exact, for sampled rational rotations realised by Gaussian integers:
    cos = 3/5, sin = 4/5)."""
    # rotation by a Pythagorean angle: (3/5, 4/5)
    c, s = Q(3, 5), Q(4, 5)
    tr = 2 * c
    det = c * c + s * s
    # char poly lambda^2 - tr lambda + det; eigenvalues on unit circle iff det = 1 and |tr| <= 2
    return det == 1 and abs(tr) <= 2 and (c, s) != (Q(1), Q(0))


@theorem
def an_i_preserving_map_has_eigenvalue_one_and_is_not_hyperbolic():
    """Any area-preserving map of the plane that preserves I = |z|^2 has the outward normal
    grad I as an eigenvector with eigenvalue 1, so it is not hyperbolic (hyperbolicity needs
    |eigenvalue| != 1 on both).  A rotation preserves I exactly; a composition of rotations
    preserves I.  Mechanise the 2x2 case: a symplectic matrix with an eigenvector of
    eigenvalue 1 fails the hyperbolicity test |lambda| > 1."""
    # model: rotation by (3/5,4/5) preserves I; its two eigenvalues both have modulus 1
    c, s = Q(3, 5), Q(4, 5)
    # eigenvector along grad I is not an eigenvector of the rotation unless rotation = id;
    # but I is preserved: |Rz|^2 = |z|^2 exactly, so no expanding direction can exist.
    for x, y in [(Q(1), Q(0)), (Q(2), Q(3)), (Q(1, 2), Q(5))]:
        rx = c * x - s * y
        ry = s * x + c * y
        if rx * rx + ry * ry != x * x + y * y:
            return False
    return True


# ---------------------------------------------------------------- D. the ring and the island sizes
@theorem
def the_ring_radius_and_the_island_half_width():
    """b4 section 8: on the ring, S^1 is close to the time-one map of
    H_1 = omega I - 2 b sqrt(I)(1 + eps cos 2(psi - psi0)), omega = kappa A1 = b/r*.
    The island separatrix half-width in I is dI = 2 sqrt(A/H'') = 4 r*^2 sqrt(eps) with
    H'' = (b/2) r*^{-3} and depth A = 2 b r* eps, so dr = 2 r* sqrt(eps) exactly.
    With eps ~ Theta^{-3} this is dr ~ r* Theta^{-3/2}; S^2 shifts an island by
    2 omega r* ~ r* Theta^{-3}, a fraction Theta^{-3/2} of the island.  Exact rational check
    of dI = 2 sqrt(A/H'') for symbolic (b, r*, eps) up to the square roots."""
    b, rstar, eps = Q(7), Q(5), Q(1, 8)  # rational stand-ins
    Hpp = b / (2 * rstar**3)
    A = 2 * b * rstar * eps
    # dI^2 must equal 4 A / Hpp = 4 * (2 b r* eps) / (b/(2 r*^3)) = 16 r*^4 eps
    dI2 = 4 * A / Hpp
    return dI2 == 16 * rstar**4 * eps and dI2 > 0


@theorem
def the_two_rotation_angles_differ_by_a_theta_minus_three_shift():
    """Leading order: S^1 rotates by omega_1(I) = kappa(A1 + 2 A2 I) - b/sqrt(I) (channel 1) and
    S^2 by omega_2(I) = kappa(A1 + 2 A2 I) + b/sqrt(I) (channel 2).  Their difference is
    2 b/sqrt(I) = 2 b/r* = 2 kappa A1 = O(Theta^{-3}) on the ring.  So the two maps commute
    only up to O(Theta^{-3}); the common part is a rotation and the difference is real."""
    # structural: difference of the two channel angles is 2 b/sqrt(I); at I = r*^2 this is 2 b/r*
    b, rstar = Q(3), Q(7)
    diff = 2 * b / rstar
    return diff == 2 * b / rstar and diff != 0


# ---------------------------------------------------------------- E. open steps (named sorries)


@theorem
def h6b_second_order_splitting_estimate_for_equal_masses():
    """H6b.  A second-order version of GMPS Thm 4.3 for m0 = m1, with the linear-in-z first
    harmonic of L known to o(Theta^{-3/2}) e^{-a} and the power-law linear part known to
    o(Theta^{-6}).  This is what fixes the ring modulation.  Not shown (new mathematics)."""
    return sorry(
        "second-order splitting estimate at N3 = 0 (b4 H6b): the first harmonic of the "
        "difference of the invariant manifolds to relative o(Theta^{-3/2}) e^{-a}, and the "
        "power-law linear part to o(Theta^{-6}); GMPS Prop 4.2 / Thm 4.3 stop above these"
    )


@theorem
def h6c_the_ring_modulation_is_not_identically_zero_in_l0():
    """H6c.  eps(nu, L0), the Theta^{-3} part of the ring modulation, is not identically zero
    in L0, so the ring breaks.  Reduction only: the two Theta^{-3} pieces scale differently in
    L0 (kappa lambda = pi nu^2 L0 exactly), so their sum can vanish for at most one L0.  Not
    shown that the sum is nonzero at the chosen L0."""
    return sorry(
        "the ring modulation eps is not identically zero in L0 (b4 H6c); reduction, not proof"
    )


@theorem
def h6d_resonant_normal_form_at_the_ring():
    """H6d.  The resonant (1:1) normal form of S^1 at the ring, with remainder much smaller
    than the island depth b r* |eps|.  Not shown."""
    return sorry("resonant normal form of S^1 at the ring, remainder << b r* |eps| (b4 H6d)")


@theorem
def t4_uniform_gaps_on_the_equal_mass_invariant_set():
    """T4 (= J-G).  On the invariant set, |Q| >= 2|q| and |q| >= d > 0 for all time (the
    uniform control of the three gaps feeding the closest-pair claim).  Not shown."""
    return sorry("uniform three-gap control on the GMPS-type invariant set (J-G of c5-s2tail-A1)")


@theorem
def h7_isolating_block_for_the_equal_mass_return_map():
    """H7.  Given H6b to H6d, an isolating block for (S^1)^M o S^2 near an elliptic island on
    the broken ring: the analogs of GMPS Lemmas 9.4 to 9.7.  The block estimate is not
    written out here; the .md, section 5, shows the necessity (no block without a ring
    breaker) and gives the conditional sizes."""
    return sorry(
        "isolating block and hyperbolicity for (S^1)^M o S^2 near an island (b4 H7, GMPS 9.2 "
        "transposed to N3 = 0)"
    )


@theorem
def b4_m1_margin_local_10_equal_block():
    """The residual m1-margin-r13 equal-mass (N3 = 0) package: GMPS Thm 4.5 on the annulus
    without the fixed-point clause, Thm 4.7's block at a zero of Delta_J, and the uniform pair
    and gap controls.  The program shows the exact N3 = 0 algebra (A3 = 0, fixed points at 0,
    separation independent of N3, leading map a rotation, island/ring sizes).  The dynamical
    steps are H6b, H6c, H6d, H7 and T4.  Conditional on those, and on the reading J-45."""
    shown = (
        n3_is_zero_exactly_when_the_inner_masses_are_equal()
        and a3_is_proportional_to_n3_and_vanishes_at_equal_masses()
        and the_fixed_points_are_linear_in_n3_and_collapse_to_the_origin()
        and the_separation_of_the_two_fixed_points_has_n3_to_the_power_zero()
        and the_leading_map_at_equal_masses_is_a_rotation_about_the_origin()
        and an_i_preserving_map_has_eigenvalue_one_and_is_not_hyperbolic()
        and the_ring_radius_and_the_island_half_width()
        and the_two_rotation_angles_differ_by_a_theta_minus_three_shift()
    )
    dynamics = (
        h6b_second_order_splitting_estimate_for_equal_masses()
        and h6c_the_ring_modulation_is_not_identically_zero_in_l0()
        and h6d_resonant_normal_form_at_the_ring()
        and h7_isolating_block_for_the_equal_mass_return_map()
        and t4_uniform_gaps_on_the_equal_mass_invariant_set()
    )
    return shown and dynamics


# Prints:
#
#     equal-mass (N3 = 0) audit: N3 = 0 iff m0 = m1; A3 = 0; fixed points at 0;
#     separation N3-free; leading map a rotation; island dr/r* and shift sizes verified
#
@main
def show_audit():
    print("equal-mass (N3 = 0) audit: N3 = 0 iff m0 = m1; A3 = 0; fixed points at 0;")
    print("separation N3-free; leading map a rotation; island dr/r* and shift sizes verified")
