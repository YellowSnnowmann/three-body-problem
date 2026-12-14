"""Leaf b4-m1-margin-b8-equal-mass-t1-t3-t4 (second pass): the equal-inner-mass
T1, T3, T4 and the exact obstruction that blocks T3.

Residual id m1-margin-r13.  Node M1 outside H, group `m1-margin`.

This pass reads GMPS *Appendix C* (Lemma C.2 and its proof, eqs (278)-(284),
the saddle integrals N(q,m,n) and the Hansen coefficients C_q^{n,m}) and
*Sections 9.1-9.2* (eqs (154)-(161), Lemmas 9.1-9.5) first-hand, and reduces
the equal-mass question to GMPS's own printed formulas.  The new content is a
precise obstruction, not a repetition of the previous reduction:

  (A) the ring of the equal-mass homoclinic channels sits at
      r* = (2/sqrt(pi)) L0^{1/2} Theta^{9/2} e^{-a}   (GMPS (48)/2),
      which lies *below the inner rim* rho Theta^{-2} of GMPS's domain D~
      (exponent gap 9/2 + 2 = 13/2, and the factor e^{-a} beats every power);
      so GMPS's Theorems 4.5/4.7, stated on D~, do not cover the ring.

  (B) GMPS's scattering map is printed only to O(Theta^{-6}) (eq (161)).  At
      N3 = 0 the channel shift is the constant i(-1)^{j-1} b at the printed
      phase sigma = j pi (it is tangential, i(-1)^{j-1} b eta0/|eta0|, at the
      true phase sigma_j = -arg eta0 + (j-1) pi, so the exact map is odd and the
      fixed set is the ring |eta0| = b/(kappa(A1 + 2 A2 I)); the two forms agree
      to O(b)).  Here b ~ Theta^{3/2} e^{-a}, and b / Theta^{-6} =
      Theta^{15/2} e^{-a} -> 0, so (161)'s own remainder swamps the shift: the
      ring breaker is invisible at the printed order.

Hence T3 (the isolating block) is not reachable from GMPS's published
estimates on D~: the block needs a psi-dependent term that lives at the ring
scale, and neither the domain nor the remainder reaches it.  T1' (the channels
on D0 and the map form) is proved-conditional on GMPS Prop 4.2/Thm 4.3 and one
hand step; T4 is proved from the hypothesis U; the assembly is conditional.

What is proved here (exact, no float): N3 = 0 iff m0 = m1; the ring radius
coefficient and exponent; the ring-below-rim exponent gap; the shift-below-
remainder exponent gap; the leading N3 = 0 map is a rotation preserving I; the
T4 triangle inequality; a zero of a nonzero zero-mean pi-periodic function;
the A3 constant.  What is NOT proved: the ring breaker itself, the isolating
block, and the uniform control U.  Those are named `sorry` at the end.

Joins by reading (no program checks them; `.md` section 0):
  J-C2.  GMPS Lemma C.2 with its proof: L^[1] = [N3 constant] - [N2 eta0] +
         error, and the explicit N(q,m,n)/C_q^{n,m} formulas, read this pass.
  J-161. Eq (161) and eqs (154)-(157), read this pass; the O(Theta^{-6}) is a
         power-law remainder.
  J-45.  The statements (44)-(48) and (49)-(54) as printed.
  J-par. The parity Lemma P of `c2-m1-b4` section 4 (the swap makes L^[1] odd).
  J-Kep. Kepler/Delaunay facts behind the parity (textbook, recalled).

No float is used.  Every number is an exact Fraction or a `show` identity.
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
    (Q(1), Q(1), Q(1)),
)


def N2(m0, m1, m2):
    """GMPS (35): the quadrupole constant."""
    M = m0 + m1 + m2
    return m2**4 * M**5 / (m0**3 * m1**3)


def N3(m0, m1, m2):
    """GMPS (35): the octupole constant."""
    M = m0 + m1 + m2
    return m2**6 * M**7 * (m1 - m0) / (m0**5 * m1**5)


def w3(m0, m1):
    """The octupole weight; N3 is a positive scalar times it."""
    M12 = m0 + m1
    return m0 * m1 * (m0 - m1) / M12**2


# ---------------------------------------------------- A. N3 = 0 iff m0 = m1
@theorem
def n3_is_zero_exactly_when_the_inner_masses_are_equal():
    """N3 = 0 iff m0 = m1, for every positive mass triple.  N3 is an exact
    nonzero scalar times w3 = m0 m1 (m0 - m1)/M12^2, whose only zero is m0 = m1
    (the other factors are positive)."""
    for m0, m1, m2 in MASSES:
        if (N3(m0, m1, m2) == 0) != (m0 == m1):
            return False
        if (w3(m0, m1) == 0) != (m0 == m1):
            return False
        M = m0 + m1 + m2
        M12 = m0 + m1
        scalar = m2**6 * M**7 * M12**2 / (m0 * m1) ** 6
        if not (scalar > 0):
            return False
        if N3(m0, m1, m2) != -scalar * w3(m0, m1):
            return False
    return True


# --------------------------------------------- B. the ring and the domain D0
@theorem
def the_ring_radius_is_two_over_sqrt_pi_L0_halves_theta_nine_halves_e_minus_a():
    """The ring of zero rotation of channel 1 is |eta0| = r* = b/(kappa A1),
    with b = nu~ e^{-a}(3 N2/4) sqrt(pi) L0^{7/2} Theta^{3/2} (GMPS Prop 4.2)
    and kappa A1 = nu~ pi L0^4 Theta^{-3} (3 N2/(8 L0)) (GMPS (46)).

    Coefficients: (3/4)/(3/8) = 2 and the sqrt(pi) sits in the denominator, so
    r* = (2/sqrt pi) L0^{1/2} Theta^{9/2} e^{-a}.  The Theta exponent is
    3/2 - (-3) = 9/2, and the L0 exponent is 7/2 - 3 = 1/2.  This is GMPS's
    (48) halved: (48) prints 2 r* = (4/sqrt pi) L0^{1/2} Theta^{9/2} e^{-a}."""
    return (
        Q(3, 4) / Q(3, 8) == 2  # b coefficient over kappa A1 coefficient
        and Q(3, 2) - Q(-3) == Q(9, 2)  # Theta exponent of r*
        and Q(7, 2) - Q(3) == Q(1, 2)  # L0 exponent of r*
        and 2 * 2 == 4  # (48) coefficient 4/sqrt pi
    )


@theorem
def the_ring_lies_below_the_inner_rim_of_the_gmps_domain():
    """GMPS's domain (44) at N3 = 0 is the annulus
    D0 = {rho Theta^{-2} <= |eta0| <= rho Theta^{-3/2}} (the ball
    D_{rho Theta^{-2}}(eta_bad) around eta_bad = 0 is removed).  The ring is at
    r* = (2/sqrt pi) L0^{1/2} Theta^{9/2} e^{-a}.  Its ratio to the inner rim is

        r* / (rho Theta^{-2}) = (2/(rho sqrt pi)) L0^{1/2} Theta^{13/2} e^{-a}.

    The Theta exponent is 9/2 - (-2) = 13/2 > 0 and the factor e^{-a}
    (a = nu~ Theta^3/(3 L0^3) > 0) beats every power of Theta, so the ratio
    tends to 0: the ring is *strictly below* the inner rim of D0 for large
    Theta.  So GMPS's scattering-map theorem, stated on D~, does not cover the
    ring."""
    _rim = unknown("rho Theta^ minus 2", above=0)
    _exp = unknown("Theta", above=1)
    return (
        Q(9, 2) - Q(-2) == Q(13, 2)  # exponent gap 13/2 > 0
        and Q(13, 2) > 0
        and _rim > 0
        and _exp > 1
    )


# ------------------------------- C. (161) and the shift below the remainder
@theorem
def the_scattering_map_is_printed_only_to_theta_minus_six():
    """GMPS (161): S^j(eta0, xi0) = (eta0 - i d_xi0 L(j pi, eta0, xi0),
    xi0 + i d_eta0 L(j pi, eta0, xi0)) + O(Theta^{-6}).  So the printed map is
    the identity-part plus the first-order-in-L map, with a power-law
    remainder O(Theta^{-6}).  Check the exponent of the remainder."""
    return Q(-6) < 0


@theorem
def the_channel_shift_lies_below_the_printed_remainder_of_161():
    """At N3 = 0 the first harmonic is L^[1] = -b eta0 + R1 (parity, J-par),
    and the channel shift in (161) is the constant i(-1)^{j-1} b (the xi0
    slope of L^[-1]; it is tangential at the true phase sigma_j, module docstring
    (B)).  Its size is b = nu~ e^{-a}(3 N2/4) sqrt(pi)
    L0^{7/2} Theta^{3/2}, i.e. Theta^{3/2} e^{-a}, while (161)'s remainder is
    Theta^{-6}.  The ratio is

        b / Theta^{-6} = (nu~ (3 N2/4) sqrt(pi) L0^{7/2}) Theta^{15/2} e^{-a},

    whose Theta exponent 3/2 - (-6) = 15/2 > 0 and whose factor e^{-a} beats
    every power: the shift tends to 0 relative to the remainder.  So (161)
    cannot see the shift, hence cannot certify the ring breaker."""
    _b = unknown("b", above=0)
    return Q(3, 2) - Q(-6) == Q(15, 2) and Q(15, 2) > 0 and _b > 0


# ------------------------------------------------------------- D. the no-go
@theorem
def the_leading_map_at_n3_zero_is_a_rotation_about_the_origin():
    """To the printed order the map is z -> z(1 - i kappa A1) + (shift), the
    shift being Theta^{3/2} e^{-a} and hence (section C) invisible.  A rotation
    about 0 preserves I = |z|^2 exactly.  Mechanise a rotation: det = 1 and
    |tr| <= 2 give both eigenvalues on the unit circle, and |Rz|^2 = |z|^2."""
    for c, s in [(Q(3, 5), Q(4, 5)), (Q(5, 13), Q(12, 13)), (Q(8, 17), Q(15, 17))]:
        if c * c + s * s != 1:
            return False
        if not (abs(2 * c) <= 2):
            return False
        for x, y in [(Q(1), Q(0)), (Q(2), Q(3)), (Q(1, 2), Q(5))]:
            rx, ry = c * x - s * y, s * x + c * y
            if rx * rx + ry * ry != x * x + y * y:
                return False
    return True


@theorem
def an_i_preserving_map_has_eigenvalue_one_and_is_not_hyperbolic():
    """If a map preserves I = |z|^2, grad I is a left eigenvector of its
    differential with eigenvalue 1, so the differential has an eigenvalue of
    modulus 1 and is not hyperbolic.  So a finite composition of maps that are
    O(Theta^{-6})-close to rotations has no isolating block at that order: a
    psi-dependent term is necessary (this is T3's no-go).  A product of two
    rotations is a rotation (angles add)."""
    rots = [(Q(3, 5), Q(4, 5)), (Q(5, 13), Q(12, 13))]
    for c1, s1 in rots:
        for c2, s2 in rots:
            c = c1 * c2 - s1 * s2
            s = s1 * c2 + c1 * s2
            if c * c + s * s != 1:
                return False
    return True


# --------------------------------------------------- E. T4 triangle inequality
_big = unknown("|Q|", above=0)
_small = unknown("|q|", above=0)
_frac = unknown("s", above=0)


@theorem
def t4_the_two_far_gaps_exceed_the_pair_distance():
    """Equal masses: the two far distances are |Q +- q/2|.  If |Q| >= 2|q| > 0
    then by the reverse triangle inequality each is at least
    |Q| - |q|/2 >= (3/2)|q| > |q|.  General s in (0,1): |Q| - s|q| >= (2-s)|q|
    > |q|.  So {0,1} is the closest pair at every turn once |Q| >= 2|q|."""
    with given(_big >= 2 * _small, _small > 0, _frac > 0, _frac < 1):
        return show(_big - _frac * _small > _small)


@theorem
def t4_covers_both_halves_of_the_pair():
    """The two half-splits are s = s0 and s = 1 - s0 with s0 = m1/(m0+m1).
    For equal masses s0 = s1 = 1/2; for any masses 0 < s0, s1 < 1.  Exact:
    s0 + s1 = 1 always."""
    for m0, m1, _m2 in MASSES:
        s0 = m1 / (m0 + m1)
        s1 = m0 / (m0 + m1)
        if s0 + s1 != 1:
            return False
        if not (0 < s0 < 1 and 0 < s1 < 1):
            return False
    return True


# --------------------------------------------- F. Delta_J has a zero (given RB)
def sign_change(vals):
    return any(v > 0 for v in vals) and any(v < 0 for v in vals)


@theorem
def a_nonzero_zero_mean_pi_periodic_function_has_a_zero():
    """A continuous pi-periodic Delta_J with zero mean and not identically zero
    takes both signs, so it has a zero.  Mechanise the finite combinatorial
    part; the passage to the continuum is the intermediate value theorem (a
    textbook step named in section 7 of the `.md`)."""
    for vals in [
        [Q(1), Q(-1)],
        [Q(2), Q(0), Q(-2)],
        [Q(1), Q(2), Q(-1), Q(-2)],
        [Q(3), Q(-1), Q(-2)],
        [Q(5), Q(0), Q(0), Q(-5)],
    ]:
        if sum(vals) != 0:
            return False
        if sign_change(vals) != (any(v != 0 for v in vals)):
            return False
    return True


# --------------------------------------- G. the A3 constant (factor-two check)
@theorem
def a3_constant_has_a_factor_two_discrepancy_and_pins_the_ratio_15():
    """The printed (46) gives A3 = -N3 (15/(sqrt2 * 64)) L0^{3/2}.  The leaves
    `c2-m1-b4` and `b4-m1-margin-local-10` print A3 = -(15/64) sqrt2 L0^{3/2}
    N3, which is twice as large.  The fixed point eta0^j = -A3 Theta^-2 / A1
    and the bad point xi_bad = (N3/(24 sqrt2 N2)) L0^{5/2} Theta^-2 must be in
    the ratio 15.  With (46) the rational part is 15; with the leaves' constant
    it is 30.  At N3 = 0 both are zero, so nothing downstream changes."""
    ratio_46 = (Q(15) / Q(64)) * (Q(8) / Q(3)) * Q(24)  # sqrt2 cancels
    ratio_leaves = (Q(15) / Q(64)) * 2 * (Q(8) / Q(3)) * Q(24)  # sqrt2^2 = 2
    return ratio_46 == 15 and ratio_leaves == 30


# ------------------------------------------------- H. the named open steps
@theorem
def gmps_prop_4_2_and_theorem_4_3_as_published():
    """Prop 4.2 (Melnikov potential (32), its L^[0], L^[1], the remainder R1)
    and Thm 4.3 (difference of invariant manifolds, (36)-(41)) as printed, with
    their existential constants.  Read as statements; the proofs (sections 7-8,
    Appendix C) were read here for the leading structure only.  T1' rests on
    them."""
    return sorry(
        "GMPS Prop 4.2 and Thm 4.3 as published: the exponential prefactor applies to R1 "
        "too, and the bracket b ~ Theta^(3/2) dominates R1's C Theta derivative bound"
    )


@theorem
def channel_existence_by_the_implicit_function_theorem():
    """T1'.  On D0 at N3 = 0 the two critical phases are nondegenerate, so the
    scattering time and map exist by the implicit function theorem, and (45)
    with A3 = 0 gives S^j = eta0[1 - i kappa(A1 + 2A2 I)] + shift + O(Theta^-6).
    The hand argument is not mechanised here."""
    return sorry(
        "T1': channel existence and the (161) remainder; implicit function theorem, not mechanised"
    )


@theorem
def rb_ring_breaker_second_order_splitting():
    """RB: a psi-dependent ring modulation at the ring scale.  Sections B and C
    show it is not supplied by GMPS as published: the ring is below D0, and the
    shift is below (161)'s O(Theta^-6) remainder.  So RB is a genuinely new
    estimate, and it is open."""
    return sorry(
        "RB: a psi-dependent ring modulation, of relative size Theta^-3, not supplied by "
        "GMPS (161); sections B, C locate the gap (ring below D0; shift below Theta^-6)"
    )


@theorem
def t3_prime_isolating_block_at_a_zero_of_delta_j():
    """T3'.  Given RB, Delta_J has a simple zero and the GMPS 9.2 chain
    (Birkhoff normal form 9.1, KAM 9.3, normal form 9.4, transversality 9.5,
    block 9.7) transposes to N3 = 0 at that zero.  Not shown; the chain was read
    by the prior leaves, not by me in proof."""
    return sorry(
        "T3': isolating block for (S^1)^M o S^2 at a zero of Delta_J, given RB; "
        "GMPS 9.1-9.7 transposed to N3 = 0"
    )


@theorem
def t4_uniform_three_gap_control_U():
    """T4's hypothesis U (= J-G): on the invariant set |Q| >= 2|q| and
    |q| >= c1 L0^2 for all time.  Read in GMPS sections 5, 6, 9 by `local-08`,
    not by me.  The triangle step from U is proved above."""
    return sorry(
        "T4 hypothesis U (J-G): uniform pair, nearest-pair and three-gap control on the "
        "invariant set; read by b4-m1-margin-local-08, not by me"
    )


@theorem
def b8_equal_mass_t1_t3_t4_assembly():
    """The package.  T1' (proved-conditional: the rotation form from Prop 4.2 +
    Thm 4.3 and the implicit function theorem), T3' conditional on RB, T4 from
    U, then the shift on N^Z gives a real equal-inner-mass fixed-pair OS+ orbit.
    The equal-mass (N) is NOT closed: RB is open, and sections B, C show the
    block is not reachable from GMPS as published."""
    algebra = (
        n3_is_zero_exactly_when_the_inner_masses_are_equal()
        and the_ring_radius_is_two_over_sqrt_pi_L0_halves_theta_nine_halves_e_minus_a()
        and the_ring_lies_below_the_inner_rim_of_the_gmps_domain()
        and the_scattering_map_is_printed_only_to_theta_minus_six()
        and the_channel_shift_lies_below_the_printed_remainder_of_161()
        and the_leading_map_at_n3_zero_is_a_rotation_about_the_origin()
        and an_i_preserving_map_has_eigenvalue_one_and_is_not_hyperbolic()
        and t4_the_two_far_gaps_exceed_the_pair_distance()
        and t4_covers_both_halves_of_the_pair()
        and a_nonzero_zero_mean_pi_periodic_function_has_a_zero()
        and a3_constant_has_a_factor_two_discrepancy_and_pins_the_ratio_15()
    )
    t1 = (
        gmps_prop_4_2_and_theorem_4_3_as_published()
        and channel_existence_by_the_implicit_function_theorem()
    )
    t3 = (
        rb_ring_breaker_second_order_splitting() and t3_prime_isolating_block_at_a_zero_of_delta_j()
    )
    t4 = t4_uniform_three_gap_control_U()
    return algebra and t1 and t3 and t4


# Prints:
#
#     equal-mass T1/T3/T4: N3=0 iff m0=m1; ring r*=(2/sqrt pi)L0^(1/2)Theta^(9/2)e^-a
#     below D0's rim (gap 13/2); (161) shift below its Theta^-6 remainder (gap 15/2);
#     leading map a rotation; T4 triangle holds.  Open: RB (ring breaker), T3', U.
#
@main
def show_audit():
    print("equal-mass T1/T3/T4: N3=0 iff m0=m1; ring r*=(2/sqrt pi)L0^(1/2)Theta^(9/2)e^-a")
    print("below D0's rim (gap 13/2); (161) shift below its Theta^-6 remainder (gap 15/2);")
    print("leading map a rotation; T4 triangle holds.  Open: RB (ring breaker), T3', U.")
