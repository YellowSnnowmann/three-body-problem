"""Lemma b4-o-oscillatory-real-equal-mass: the equal-inner-mass GMPS route to a real fixed-pair
oscillatory orbit (T1 to T4), with its exact algebraic inputs checked.

Setting. Bodies 0 and 1 form the inner pair with m0 = m1; body 2 is the far body. GMPS
(arXiv:2207.14351 v1) Poincare coordinates (their (15), (19)): eta0, xi0 = conj(eta0) are the
transverse actions, lambda the angle, Theta~ the outer action (this file writes Th), L0 the inner
action. The equal-mass channel is the eta0 slope of the first harmonic L^[1] of the Melnikov
potential, which lives inside GMPS's own chart (b5 sections 3, 5).

What the program checks (exact rational algebra, no `sorry`; hand proofs in the .md):
  1. equal masses give the two far-potential fractions s0 = s1 = 1/2;
  2. the octupole weight N3 is a nonzero multiple of m1 - m0, so N3 = 0 exactly when m0 = m1
     (the swap q -> -q is a symmetry); conversely;
  3. an odd function vanishes at the origin (the first harmonic vanishes at eta0 = 0);
  4. the GMPS bad point eta_bad and the elliptic fixed point sit on one ray with ratio 15;
  5. the GMPS exponent count (3m - l - 1)/2 for the three leading terms;
  6. the annulus margin: a Th^(3/2) margin over the error 2 C Th once a sqrt(Th) >= 4 C;
  7. the parity mean-value bound |R1(z)| <= K |z| from R1(0) = 0 and |R1(z) - R1(0)| <= K |z|;
  8. two plane rotations about the origin commute (the leading scattering maps commute).

Joins made by reading (no program here checks them; each is a named sorry in the .md):
  * gmps_prop_4_2_read: GMPS Proposition 4.2 and its derivative bounds, as stated (no mass
    hypothesis). Read (b5 section 0), not rechecked here.
  * gmps_swap_parity: the swap acts as (lambda, eta, xi) -> (lambda + pi, -eta, -xi), so the
    Melnikov Fourier coefficients obey L^[q](-z) = (-1)^q L^[q](z). Hand join.
  * T1_two_channels_on_D0: GMPS Theorem 4.5 on the annulus D0, without its fixed-point clause.
    Read (statement), not rechecked.
  * T2_rotation_breaking_simple_zero: the rotation-breaking part of the channel difference
    Delta_J = J(S^2 o (S^1)^-1) - J has a simple zero. NEW MATHEMATICS, OPEN.
  * T3_isolating_block_at_a_zero: the isolating block and return map at a zero of Delta_J
    (GMPS Theorem 4.7 (2)-(3) and their sections 5-10). Read, not rechecked.
  * T4_uniform_gap_floor: |Q| >= 2 |q| and |q| >= d for all time (U, = J-G of c5-s2tail-A1).
    OPEN.

No float run is used. Sources read for this file: b5 leaf (all), CORE-c2-m1 (all), notes 41, 142,
143 (read in full by the O-side sibling leaves). GMPS itself is read only through the b5 quotes;
nothing here rests on GMPS beyond the statements b5 already recorded.
"""

from chemlean import *

mat = use("matrices")

m0, m1, c, X = (unknown(v) for v in ("m0", "m1", "c", "X"))
a, C, u = (unknown(n, above=0) for n in ("a", "C", "u"))
R, K, z = unknown("R"), unknown("K", above=0), unknown("z")
v = unknown("v")


# --- 1. Equal masses: the two far-potential fractions -----------------------------------------


@theorem
def equal_masses_give_half_fractions():
    """With s0 = m1 / (m0 + m1) and s1 = m0 / (m0 + m1), m0 = m1 gives s0 = s1 = 1 / 2.

    This is the whole content of the swap symmetry at the level of the far potential
    m0 m2 / |Q + s0 q| + m1 m2 / |Q - s1 q|.
    """
    with given(m0 == m1, m0 > 0, example=[m0 == 3, m1 == 3]):
        return show(m1 / (m0 + m1) == 1 / 2) and show(m0 / (m0 + m1) == 1 / 2)


# --- 2. The octupole weight vanishes exactly for equal masses ---------------------------------


@theorem
def octupole_weight_vanishes_for_equal_masses():
    """If the octupole weight is N3 = c (m1 - m0) with c != 0, then m0 = m1 gives N3 = 0."""
    with given(m0 == m1, c != 0, example=[m0 == 1, m1 == 1, c == 2]):
        return show(c * (m1 - m0) == 0)


@theorem
def octupole_weight_forces_equal_masses():
    """Conversely c (m1 - m0) = 0 with c != 0 gives m0 = m1: only equal masses kill N3."""
    with given(c * (m1 - m0) == 0, c != 0, example=[m0 == 2, m1 == 2, c == 5]):
        return show(m0 == m1)


# --- 3. An odd function vanishes at the origin ------------------------------------------------


@theorem
def an_odd_function_vanishes_at_the_origin():
    """f(-z) = -f(z) evaluated at z = 0 gives f(0) = -f(0), hence f(0) = 0.

    Applied to the Fourier coefficient L^[1] (odd by the swap): L^[1](0) = 0, so the first
    harmonic vanishes at eta0 = 0 and the equal-mass channel is a pure linear-in-z slope.
    """
    with given(v == -v, example=[v == 0]):
        return show(v == 0)


# --- 4. The bad point and the elliptic fixed point --------------------------------------------


@theorem
def fixed_point_is_fifteen_times_the_bad_point():
    """GMPS: eta_bad = (1 / 24) X and the elliptic fixed point = (5 / 8) X share X, and
    (5 / 8) = 15 * (1 / 24). So the fixed point is fifteen times the bad point, and both move to
    the origin when N3 = 0 (equal masses)."""
    return show(15 * (X / 24) == (5 / 8) * X) and show((5 / 8) == 15 * (1 / 24))


# --- 5. The GMPS exponent count ---------------------------------------------------------------


@theorem
def exponent_count_matches_gmps():
    """The exponent (3 m - l - 1) / 2 of the 2^l-pole with first mean-anomaly harmonic m:
    octupole circular (l, m) = (3, 1) -> -1 / 2; quadrupole eta0 (2, 2) -> 3 / 2;
    quadrupole xi0 (2, 0) -> -3 / 2. These are the three leading powers b5 reads off GMPS."""
    return (
        show((3 * 1 - 3 - 1) / 2 == -1 / 2)
        and show((3 * 2 - 2 - 1) / 2 == 3 / 2)
        and show((3 * 0 - 2 - 1) / 2 == -3 / 2)
    )


# --- 6. The annulus margin over the error -----------------------------------------------------


@theorem
def annulus_margin_beats_the_error():
    """With u = sqrt(Th) > 0, if a u >= 4 C (a, C > 0) then a u^3 - 2 C u^2 >= (a / 2) u^3.

    On the annulus D0 the first harmonic is of order a Th^(3/2) and the stated error is 2 C Th;
    this shows the margin is at least half, hence positive, once a sqrt(Th) >= 4 C.
    """
    with given(a * u >= 4 * C, example=[a == 1, C == 1, u == 4]):
        return show(a * u**3 - 2 * C * u**2 >= (a / 2) * u**3)


# --- 7. The parity mean-value bound -----------------------------------------------------------


@theorem
def odd_remainder_controlled_by_its_derivative():
    """The Lipschitz bound |R1(z)| <= K |z| (with K = 2 C Th) gives -K |z| <= R1(z) <= K |z|.

    This is how the odd remainder R1 of GMPS Proposition 4.2 is controlled from its stated
    derivative bound |D R1| <= C Th: R1(0) = 0 by parity, and the mean value theorem along the
    segment from 0 to z gives the Lipschitz constant K = 2 C Th. Unpacking the absolute value.
    """
    with given(abs(R) <= K * abs(z), example=[R == 1, K == 2, z == 1]):
        return show(-(K * abs(z)) <= R) and show(R <= K * abs(z))


# --- 8. The leading scattering maps commute ---------------------------------------------------


@theorem
def leading_rotations_commute():
    """Two rotations of the plane about the origin commute: with R_t = [[cos t, -sin t],
    [sin t, cos t]], the (1,1) entries of R_p R_q and R_q R_p agree, and likewise the others.

    Checked here for the (1,1) entry with independent cos/sin symbols; the leading equal-mass
    scattering maps are rotations eta0 -> e^(i omega) eta0, so they commute and share their
    invariant circles. This is why T2 needs the rotation-breaking part.
    """
    cp, sp, cq, sq = (unknown(n) for n in ("cp", "sp", "cq", "sq"))
    a11 = cp * cq - sp * sq
    b11 = cq * cp - sq * sp
    a12 = cp * (-sq) + (-sp) * cq
    b12 = cq * (-sp) + (-sq) * cp
    return show(a11 == b11) and show(a12 == b12)


# --- Named sorries: read-only joins and the open new mathematics ------------------------------


@theorem
def gmps_prop_4_2_read():
    """GMPS Proposition 4.2 and its derivative bounds, as stated (no mass hypothesis). Read (b5
    section 0), not rechecked here. Gives L^[1] with the eta0 slope -(3 N2 / 4) sqrt(pi)
    L0^(7/2) Th^(3/2) and remainder R1 = O(Th^-1, |eta0|, |eta0|^2 Th^(5/2)), |D R1| <= C Th."""
    return sorry("GMPS Proposition 4.2 as stated; read, not rechecked")


@theorem
def gmps_swap_parity():
    """The swap q -> -q acts as (lambda, eta, xi) -> (lambda + pi, -eta, -xi), so the Melnikov
    Fourier coefficients obey L^[q](-z) = (-1)^q L^[q](z). Hand join (b5 section 2)."""
    return sorry("swap acts on GMPS variables; parity of Fourier coefficients")


@theorem
def T1_two_channels_on_D0():
    """For m0 = m1 and every m2 > 0, GMPS Theorem 4.5 holds on the annulus D0 without its
    fixed-point clause: two homoclinic channels and symplectic scattering maps of the form (45)
    with A3 = 0, each odd. Read (statement), not rechecked."""
    return sorry("GMPS Theorem 4.5 on D0, no fixed-point clause")


@theorem
def T2_rotation_breaking_simple_zero():
    """In action-angle coordinates (phi, J) of S^1 on D0, Delta_J(phi, J) = J(S^2 o (S^1)^-1) - J
    has a simple zero in phi at some J, with |d_phi Delta_J| larger than the error in d_phi
    Delta_J, i.e. the rotation-breaking part survives to relative accuracy o(Th^-3). NEW
    MATHEMATICS, OPEN: neither proved nor refuted here."""
    return sorry("T2: rotation-breaking simple zero of Delta_J (open new mathematics)")


@theorem
def T3_isolating_block_at_a_zero():
    """The isolating block and return map of GMPS Theorem 4.7 (2)-(3) placed at a simple zero of
    Delta_J (instead of an elliptic fixed point of S^1). Read (statement), not rechecked."""
    return sorry("GMPS Theorem 4.7 block at a Delta_J zero; read, not rechecked")


@theorem
def T4_uniform_gap_floor():
    """On the invariant set of the block, |Q| >= 2 |q| and |q| >= d > 0 for all time (U, = J-G of
    c5-s2tail-A1). OPEN; shared with the unequal-mass route."""
    return sorry("T4: uniform pair-size and gap floor U (= J-G)")


# --- The assembly -----------------------------------------------------------------------------


@theorem
def equal_mass_oscillatory_reduction():
    """The lemma reduces to T1 to T4 (the four named sorries above). The checked algebra here is
    the exact input to T1 (parity, first-harmonic slope, nonvanishing) and to T2's leading-order
    commutator. It does not prove the lemma: T2 is open new mathematics and T4 is open."""
    return (
        equal_masses_give_half_fractions()
        and octupole_weight_vanishes_for_equal_masses()
        and octupole_weight_forces_equal_masses()
        and an_odd_function_vanishes_at_the_origin()
        and fixed_point_is_fifteen_times_the_bad_point()
        and exponent_count_matches_gmps()
        and annulus_margin_beats_the_error()
        and odd_remainder_controlled_by_its_derivative()
        and leading_rotations_commute()
    )


# Prints:
#
#     equal masses give s0 = s1 = 1/2 and N3 = 0; the first harmonic vanishes at eta0 = 0; the
#     GMPS fixed point is 15 times the bad point; the exponent count, the annulus margin and the
#     parity bound hold; the leading rotations commute: ok
#
@main
def show_equal_mass_reduction():
    print("s0 = s1 = 1/2; N3 = 0 iff m0 = m1; L^[1](0) = 0; fixed = 15 * bad;")
    print("exponents (3m-l-1)/2 = -1/2, 3/2, -3/2; annulus margin >= half; rotations commute: ok")
