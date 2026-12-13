"""Lemma r2-g2-m1-assembly-with-s2-interface (serves g2-m1, kind reduction).

See r2-g2-m1-assembly-with-s2-interface.md.  This file checks only exact finite arithmetic
behind the assembly.  The assembly itself is a reduction by reading.

JOINS BY READING (no program checks them; the md lists them with sources):
  A1  planar slow reduction (leaf r2-g2-m1-planar-slow-reduction): hand joins J-OC, J-REV, J-RET,
      J-RETRO, J-SEC.  Covers the half map P only.  Read.
  A2  leg is a time-tau secular flow: leaf NOT in the repo.  Taken from the task text.
  A3  twist and level-set floor: only the floor leaf exists (fixed-axis model).  Twist is not shown.
  A4  Moser trapping, non-autonomous form: leaf NOT in the repo.  Taken from the task text.
  A5  S2 interface: hypothesis.  Corrected in the md (it cannot hold in the M1 box).
  A6  L is exactly kept: hypothesis added by this lemma.  Without it the assembly is false as posed.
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


def ceil_div(a, b):
    return -((-a) // b) if isinstance(a, int) else -((-a.numerator * b.denominator) // (a.denominator * b.numerator))


@theorem
def constant_loss_pattern_crosses_the_floor_at_the_predicted_trip():
    """Pattern P1 of md section 6: d_n = -C/sigma, sigma = S^(3/2) a fixed rational.  Margin u_n = u0 - n C/sigma.
    First n with u_n <= level is ceil((u0 - level) sigma / C).  Checked on a grid of exact data."""
    for sigma in (Q(8), Q(125), Q(1000)):
        for C in (Q(1), Q(3, 2)):
            u0, level = Q(1, 2), Q(1, 5)
            step = C / sigma
            n = first_crossing(u0, level, step)
            pred = -((-(u0 - level) * sigma / C).__floor__())
            if n != pred:
                return False
            if not (u0 - n * step <= level < u0 - (n - 1) * step):
                return False
    return True


@theorem
def loss_is_not_summable_for_any_fixed_S():
    """A constant positive step has partial sums N*rho, which pass any bound B at N > B/rho.  So no bound of the
    form |d_n| <= C S^(-3/2) (or C S^(-3)) with S fixed closes anything by summing.  Exact on a grid."""
    for rho in (Q(1, 8), Q(1, 1000)):
        for B in (Q(1), Q(7, 3)):
            N = (B / rho).__floor__() + 1
            if not N * rho > B:
                return False
    return True


@theorem
def even_the_best_case_S3_per_trip_crosses_after_order_S3_trips():
    """Pattern P2 (only the interface Psi drifts, |d_n| = C S^-3).  Crossing needs about (u0-level) S^3/C trips.
    Exact for S = 5, 10: n* = ceil((u0 - level) S^3 / C)."""
    for S in (Q(5), Q(10)):
        C, u0, level = Q(1), Q(1, 2), Q(1, 5)
        step = C / S**3
        n = first_crossing(u0, level, step)
        pred = -((-(u0 - level) * S**3 / C).__floor__())
        if n != pred or n < (u0 - level) * S**3 / C:
            return False
    return True


@theorem
def gap_floor_follows_from_the_eccentricity_bound_with_a_fixed():
    """If a = a0 (A6) and e <= 1 - (d + eta)/a0 then a0 (1 - e) >= d + eta.  Exact identity on a grid.
    With a != a0 it fails: a = a0 (1 - delta) gives a (1 - e) = (1 - delta)(d + eta) at the same e, below d + eta."""
    for a0 in (Q(1), Q(3, 2)):
        for d, eta in ((Q(1, 10), Q(1, 100)), (Q(1, 5), Q(1, 50))):
            e = 1 - (d + eta) / a0
            if a0 * (1 - e) != d + eta:
                return False
            delta = Q(1, 100)
            a = a0 * (1 - delta)
            if not a * (1 - e) < d + eta:
                return False
    return True


@theorem
def a_drift_of_L_of_size_S_minus_3_per_trip_moves_a_by_order_one_in_S3_trips():
    """A6 is needed.  a ~ L^2.  If L drifts by S^-3 per trip with a fixed sign, after n trips dL = n S^-3.
    At n = S^3 this is 1.  Exact: S = 4, n = 64."""
    S = Q(4)
    n = S**3
    return n * S ** (-3) == 1


@theorem
def a_reflection_conjugates_a_rotation_to_its_inverse_and_does_not_commute_with_it():
    """Reversing symmetry wording.  rho = diag(1,-1), Psi = rotation by theta with cos = 3/5, sin = 4/5 (exact).
    Then rho Psi rho = Psi^-1, and rho Psi != Psi rho.  So "Psi commutes with rho" is wrong; the true condition
    is rho Psi rho = Psi^-1."""
    c, s = Q(3, 5), Q(4, 5)
    Psi = ((c, -s), (s, c))
    Pinv = ((c, s), (-s, c))
    rho = ((Q(1), Q(0)), (Q(0), Q(-1)))

    def mul(A, B):
        return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))

    conj = mul(mul(rho, Psi), rho)
    return conj == Pinv and mul(rho, Psi) != mul(Psi, rho)


@theorem
def tide_at_a_pericentre_of_order_one_is_far_above_the_tide_at_the_section():
    """A5 cannot hold in the M1 box.  The tide scales like R^-3.  At R = S it is S^-3.  At an outer pericentre
    r_p = 2 (order one) it is r_p^-3.  Ratio (S/r_p)^3 > 1 for S > r_p.  Exact for S = 50, 100, 1000."""
    rp = Q(2)
    return all((S / rp) ** 3 > 10**4 for S in (Q(50), Q(100), Q(1000)))


@theorem
def size_ratios_of_the_leg_terms_are_negative_powers_of_S():
    """From the planar leaf section 8: twist S^-1/2, kick S^-3/2, interface Psi - id of size S^-3.  Exponents are
    exact Fractions: kick/twist = S^-1, interface/twist = S^-5/2, interface/kick = S^-3/2.  All negative."""
    tw, kick, psi = Q(-1, 2), Q(-3, 2), Q(-3)
    return (kick - tw, psi - tw, psi - kick) == (Q(-1), Q(-5, 2), Q(-3, 2))


@theorem
def class_B_dichotomy_for_a_fixed_per_trip_bound():
    """md section 6: u_{n+1} = u_n + d_n, |d_n| <= rho_n.  If sum rho_n = T finite then |u_n - u_0| <= T.
    Exact check with rho_n = 1/(n(n+1)) (telescopes to 1 - 1/(N+1) < 1) and the divergent rho_n = const."""
    for N in range(1, 200):
        if sum(Q(1, n * (n + 1)) for n in range(1, N + 1)) != 1 - Q(1, N + 1):
            return False
    return True


# ---- Named sorries.  Each is a step the lemma does not show. ----


@theorem
def trapping_region_between_two_invariant_circles_is_invariant():
    """Topological step (md section 4, step 3): a homeomorphism of the cylinder S^1 x R that fixes two disjoint
    essential Jordan curves maps the bounded component between them to itself.  Hand proof in the md; not
    formalised here."""
    return sorry("topological lemma: homeomorphism fixing two essential circles preserves the annulus between them")


@theorem
def moser_trapping_non_autonomous_form_A4():
    """HYPOTHESIS A4, not shown.  There exist C^1 essential curves Gamma_-, Gamma_+ inside K_{d+eta}, each invariant
    under the 2D return map F_L = Psi o P.  Leaf not in the repo."""
    return sorry("A4: invariant circles of the 2D return map (Moser twist theorem); needs twist != 0 (A3)")


@theorem
def exact_L_conservation_A6():
    """HYPOTHESIS A6, added.  The 4D return map keeps L exactly, or L-drift is confined for all n.  Not implied by
    A1 to A5.  The planar leaf (section 7) says the compact map C does not keep L."""
    return sorry("A6: L confined for all trips; open, equivalent in strength to the M1 margin itself")


@theorem
def interface_A5_psi_is_near_identity_and_reversible():
    """HYPOTHESIS A5, corrected form in the md section 3.  Not shown, and not provable in the M1 box."""
    return sorry("A5: S2 supplies Psi, near identity in the hierarchical regime only; open")
