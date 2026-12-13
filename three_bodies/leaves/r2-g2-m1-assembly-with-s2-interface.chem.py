"""Lemma r2-g2-m1-assembly-with-s2-interface (serves g2-m1, kind reduction).

See r2-g2-m1-assembly-with-s2-interface.md.  This file checks only the exact finite arithmetic
behind the assembly.  The assembly itself, Lemma T (trapping between graphs) and Lemma NS (KAM tori
do not separate) are hand proofs in the md.

JOINS BY READING (no program checks them; the md lists them with sources):
  A1  planar slow reduction (r2-g2-m1-planar-slow-reduction): its hand joins stay.  Covers the
      excursion map P only.  Read.
  A2  leg is a secular flow (r2-g2-m1-leg-is-secular-flow): refuted as stated there (F2, F3, F5, F6).
      Read.  Only C1 (leg time) and C5 (planar frozen axis flow reaches e = 1) are used.
  A3  twist and floor: planar twist from the swept angle (r2-g2-m1-twist-nondegeneracy, section 7),
      conditional on J8'.  The fixed-axis level-set floor is empty in the plane (polar slice).  Read.
  A4  Moser trapping (r2-g2-m1-moser-trapping-planar): non-autonomous form refuted there (Theorem 1).
      Read.  Used here only in the form "one autonomous map", as a hypothesis.
  A5  S2 interface: false in the M1 box as stated; corrected to A5' (md section 2).
  A6  an exact second integral: hypothesis added here.  Lemma NS shows it cannot be dropped on this route.
  J8  ratio U/F = 3 S/(1 + 2 mu) of the two excursion integrals: from the Moser leaf section 6 (its J4).
No float is used.  Every number below is an exact Fraction.
"""

from fractions import Fraction as Q

from chemlean import *


def first_crossing(u0, level, step, cap=10**7):
    """Least n with u0 - n*step <= level, by stepping.  Exact."""
    u, n = Q(u0), 0
    while u > level and n < cap:
        u -= step
        n += 1
    return n


def ceil_q(x):
    return -((-x).__floor__())


# ---------------------------------------------------------------- 1. counts and wording


@theorem
def planar_reduced_problem_has_three_degrees_of_freedom():
    """md section 2.3.  Planar three bodies after the centre of mass: 8 dimensions.  Fix J and divide by the
    rotations: 6, so 3 degrees of freedom.  Energy level: 5.  Section: 4.  Invariant tori of the flow have
    dimension 3 inside the 5-dimensional level (codimension 2).  With one more exact integral (A6): 2 degrees
    of freedom, level 3, tori 2 (codimension 1)."""
    dofs = (8 - 1 - 1) // 2
    level = 2 * dofs - 1
    section = level - 1
    codim_without = level - dofs
    codim_with = (2 * (dofs - 1) - 1) - (dofs - 1)
    return (dofs, level, section, codim_without, codim_with) == (3, 5, 4, 2, 1)


@theorem
def a_reflection_conjugates_a_rotation_to_its_inverse_and_does_not_commute_with_it():
    """Reversing symmetry wording (md 2.2).  rho = diag(1,-1), Psi = rotation with cos = 3/5, sin = 4/5.
    Then rho Psi rho = Psi^-1, and rho Psi != Psi rho.  The right condition is rho Psi rho = Psi^-1."""
    c, s = Q(3, 5), Q(4, 5)
    Psi = ((c, -s), (s, c))
    Pinv = ((c, s), (-s, c))
    rho = ((Q(1), Q(0)), (Q(0), Q(-1)))

    def mul(A, B):
        return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))

    return mul(mul(rho, Psi), rho) == Pinv and mul(rho, Psi) != mul(Psi, rho)


@theorem
def tide_at_a_pericentre_of_order_one_is_far_above_the_tide_at_the_section():
    """A5 cannot hold in the M1 box (md 2.1).  Tide ~ R^-3.  At R = S it is S^-3, at an outer pericentre
    r_p = 2 it is r_p^-3.  Ratio (S/r_p)^3 exceeds 10^4 for S = 50, 100, 1000."""
    rp = Q(2)
    return all((S / rp) ** 3 > 10**4 for S in (Q(50), Q(100), Q(1000)))


@theorem
def size_ratios_of_the_leg_terms_are_negative_powers_of_S():
    """Exponents (planar leaf section 8, hand sizes): twist S^-1/2, kick S^-3/2, Psi - id S^-3.
    kick/twist = S^-1, Psi/twist = S^-5/2, Psi/kick = S^-3/2."""
    tw, kick, psi = Q(-1, 2), Q(-3, 2), Q(-3)
    return (kick - tw, psi - tw, psi - kick) == (Q(-1), Q(-5, 2), Q(-3, 2))


# ---------------------------------------------------------------- 2. Lemma NS, the arithmetic step


@theorem
def a_long_enough_integer_vector_stretches_any_difference_past_two_pi():
    """Lemma NS step 2 (md section 3).  If two frequency vectors differ by delta != 0 in a coordinate, then
    k = (N, 0) with N = ceil(7/|delta|) has |k.(w_b - w_a)| = N |delta| >= 7 > 2 pi.  (2 pi < 7 uses
    pi < 22/7, Archimedes, a recalled fact: 44/7 < 7.)  Exact on a grid of delta."""
    if not Q(44, 7) < 7:
        return False
    for delta in (Q(1, 3), Q(-2, 7), Q(1, 1000), Q(5)):
        N = ceil_q(Q(7) / abs(delta))
        if not N * abs(delta) >= 7:
            return False
    return True


# ---------------------------------------------------------------- 3. the corrected assembly


@theorem
def level_curve_of_twist_plus_small_term_is_thin_in_G():
    """Lemma W (md section 4).  If U v(G1) + F w1 = U v(G2) + F w2, |w_i| <= W and v has slope >= V0, then
    |G1 - G2| <= 2 F W/(U V0).  Checked with v(G) = G^3 + G (slope >= 1), U = 1, on a grid: w2 is solved
    from the level equation, and the bound is checked whenever |w2| <= W."""
    U, V0, W = Q(1), Q(1), Q(1)

    def v(G):
        return G**3 + G

    count = 0
    for F in (Q(1, 10), Q(1, 100)):
        for G1 in (Q(i, 20) for i in range(-10, 11)):
            for G2 in (Q(j, 400) for j in range(-200, 201, 7)):
                for w1 in (Q(-1), Q(0), Q(1, 2), Q(1)):
                    w2 = (U * (v(G1) - v(G2)) + F * w1) / F
                    if abs(w2) <= W:
                        count += 1
                        if not abs(G1 - G2) <= 2 * F * W / (U * V0):
                            return False
    return count > 0


@theorem
def with_the_planar_ratio_the_level_curve_width_is_order_one_over_S():
    """Lemma W with U/F = 3 S/(1 + 2 mu) (Moser leaf section 6, its join J4): width <= 2 W (1 + 2 mu)/(3 S V0).
    For mu <= 3/4 this is <= 5 W/(3 S V0) < eta once S > 5 W/(3 V0 eta).  Exact on a grid."""
    for W, V0, eta in ((Q(1), Q(1), Q(1, 100)), (Q(15, 2), Q(1, 3), Q(1, 50))):
        S = ceil_q(5 * W / (3 * V0 * eta)) + 1
        for mu in (Q(0), Q(1, 10), Q(1, 2), Q(3, 4)):
            width = 2 * W * (1 + 2 * mu) / (3 * S * V0)
            if not width < eta:
                return False
    return True


@theorem
def gap_floor_survives_a_dressing_of_size_S_minus_3():
    """md section 4 step 4.  If the dressed state has a0 (1 - e) >= d + 2 eta and the true gap differs by at
    most C S^-3, then the true gap is >= d + eta once S^3 >= C/eta.  Exact on a grid."""
    for C, eta, d in ((Q(1), Q(1, 100), Q(1, 10)), (Q(7), Q(1, 20), Q(1, 5))):
        S = 1
        while Q(S) ** 3 < C / eta:
            S += 1
        if not (d + 2 * eta) - C / Q(S) ** 3 >= d + eta:
            return False
    return True


@theorem
def gap_floor_follows_from_the_eccentricity_bound_with_a_fixed():
    """If a = a0 and e <= 1 - (d + eta)/a0 then a0 (1 - e) >= d + eta.  With a = a0 (1 - delta) at the same e
    it fails.  Exact on a grid."""
    for a0 in (Q(1), Q(3, 2)):
        for d, eta in ((Q(1, 10), Q(1, 100)), (Q(1, 5), Q(1, 50))):
            e = 1 - (d + eta) / a0
            if a0 * (1 - e) != d + eta:
                return False
            if not a0 * (1 - Q(1, 100)) * (1 - e) < d + eta:
                return False
    return True


# ---------------------------------------------------------------- 4. without A4 or A6


@theorem
def constant_loss_pattern_crosses_the_floor_at_the_predicted_trip():
    """Pattern P1 (md section 6): d_n = -C/sigma, sigma = S^(3/2).  First n with u_n <= level is
    ceil((u0 - level) sigma / C).  Exact on a grid."""
    for sigma in (Q(8), Q(125), Q(1000)):
        for C in (Q(1), Q(3, 2)):
            u0, level = Q(1, 2), Q(1, 5)
            step = C / sigma
            n = first_crossing(u0, level, step)
            if n != ceil_q((u0 - level) * sigma / C):
                return False
            if not (u0 - n * step <= level < u0 - (n - 1) * step):
                return False
    return True


@theorem
def even_the_best_case_S3_per_trip_crosses_after_order_S3_trips():
    """Pattern P2 (|d_n| = C S^-3, the Moser leaf's Theorem 1 class).  n* = ceil((u0 - level) S^3 / C)."""
    for S in (Q(5), Q(10)):
        C, u0, level = Q(1), Q(1, 2), Q(1, 5)
        n = first_crossing(u0, level, C / S**3)
        if n != ceil_q((u0 - level) * S**3 / C):
            return False
    return True


@theorem
def in_the_moser_counterexample_the_eccentricity_rises_every_step():
    """P2 realised (md section 6).  Moser leaf Theorem 1 with the phase flipped: G_n = G0 - n tau^2, L fixed.
    e^2 = 1 - G^2/L^2 rises strictly at every step while G_n > 0.  Exact for tau^2 = 1/1000, G0 = 1/2, L = 1."""
    t2, G0, L = Q(1, 1000), Q(1, 2), Q(1)
    prev = 1 - G0**2 / L**2
    for n in range(1, 400):
        G = G0 - n * t2
        e2 = 1 - G**2 / L**2
        if not e2 > prev:
            return False
        prev = e2
    return True


@theorem
def polar_plane_cubic_is_positive_below_its_first_root():
    """P1 in the frozen-axis polar model (md section 6, from CLASS (F) and leg leaf C5).
    R3 = x (F + 5 - 6x)(10 - F - 9x) > 0 on 0 < x < min((F+5)/6, (10-F)/9) for -5 < F < 10, so x runs to 0.
    Exact on a grid of F and x."""
    for F in (Q(-4), Q(-1), Q(0), Q(2), Q(9)):
        xmax = min((F + 5) / 6, (10 - F) / 9)
        for i in range(1, 50):
            x = xmax * Q(i, 50)
            if not x * (F + 5 - 6 * x) * (10 - F - 9 * x) > 0:
                return False
    return True


@theorem
def loss_is_not_summable_for_any_fixed_S():
    """A constant step rho > 0 passes any bound B after N = floor(B/rho) + 1 steps."""
    for rho in (Q(1, 8), Q(1, 1000)):
        for B in (Q(1), Q(7, 3)):
            if not ((B / rho).__floor__() + 1) * rho > B:
                return False
    return True


@theorem
def class_B_dichotomy_for_a_fixed_per_trip_bound():
    """Summable side of the dichotomy: rho_n = 1/(n(n+1)) telescopes to 1 - 1/(N+1) < 1."""
    return all(sum(Q(1, n * (n + 1)) for n in range(1, N + 1)) == 1 - Q(1, N + 1) for N in range(1, 200))


# ---------------------------------------------------------------- named sorries


@theorem
def region_between_two_invariant_graphs_is_forward_invariant():
    """Lemma T (md section 4).  F injective and continuous on B, B the closed region between two disjoint
    graphs Gamma_- < Gamma_+ over T^k, F(Gamma_pm) = Gamma_pm.  Then F(B) is inside B.  Hand proof in the md
    (closure argument, three components); not formalised here."""
    return sorry("Lemma T: a map fixing two disjoint invariant graphs keeps the region between them")


@theorem
def kam_tori_do_not_separate_the_four_dimensional_section():
    """Lemma NS (md section 3).  The union of non-resonant invariant 2-tori of the 4D return map does not
    separate it.  Hand proof in the md.  Rests on recalled plane topology (an arc does not separate the
    sphere; a compact set separating two points has a component that separates them; Janiszewski), and on
    the KAM conjugacy being a homeomorphism of T^2 x A (Poschel).  None read."""
    return sorry("Lemma NS: KAM 2-tori of a 4D map do not separate (recalled plane topology, unread)")


@theorem
def A4_invariant_graphs_of_one_autonomous_map():
    """HYPOTHESIS A4 (autonomous form).  On each level of the integral of A6, two disjoint invariant graphs
    Gamma_pm inside the admissible set, enclosing the launches.  Moser's theorem for one map would supply them
    from twist and C^l closeness; constants not computed; the twist rests on J8' of the twist leaf."""
    return sorry("A4: invariant graphs of one autonomous map on each level of the A6 integral")


@theorem
def A6_exact_second_integral():
    """HYPOTHESIS A6.  The 4D return map has an exact integral L~ = L + O(S^-3) whose levels are 3D.
    Lemma NS shows the invariant-curve route needs it.  No leaf supplies it; the compact phase is not
    shown to keep anything (planar leaf section 7)."""
    return sorry("A6: exact second integral of the planar return map; open")


@theorem
def A5_corrected_interface():
    """HYPOTHESIS A5' (md section 2.1).  The compact passage C is defined on the admissible set, injective,
    reversible (rho C rho = C^-1), and keeps the A6 integral.  Not near the identity in the M1 box."""
    return sorry("A5': S2 supplies the compact passage with these properties; open")
