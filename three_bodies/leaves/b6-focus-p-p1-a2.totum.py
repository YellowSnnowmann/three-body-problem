"""Leaf b6-focus-p-p1-a2: the P1 child, the boundary obstruction and the conditional repair.

Parent P: recognise a final zero-speed escape.  Child p1 (LEAF_B.md): "Find an outward
crossing whose entire past since launch is certified and for which P2 and P3 can be
checked."  The residual is the validated-prefix completeness and the effective-section /
critical-shot analysis: Picard inclusion, interval extension/Newton, Taylor remainder,
exponential domination, Gronwall/MVT transport, persistence, cone improvement, shot
existence and spin floor.

This program checks only exact scalar arithmetic.  It proves no dynamical statement and
carries no `sorry`.  The result is a reduction: the child is provable under a positive
gap margin, and it is not provable, by any sound open (enclosure) certificate, on the
closed floor {g >= d} of NOHIT.  The proofs, the reading joins and the named blockers are
in b6-focus-p-p1-a2.md.

JOINS MADE BY READING (no program checks them):
  J1. NOHIT(x0, d) is r_ij >= d for all t >= 0 (the_end_state.totum.py line 11 and
      negative_energy_tree.totum.py line 9).  The certified prefix floor is r_ij > d
      (p1-certified-prefix.md, CERT result 1).  The mismatch is the obstruction.
  J2. CERT acceptance is open in the start: it is the existence of a finite list of boxes
      whose per-step inequalities are strict; the true flow is continuous (J-R of
      b4-a-admission-p2-separation-certificate) so a small perturbation keeps the same
      boxes valid.  Hand step, section 2 of the .md.
  J3. Certified-prefix completeness is stated only under a margin delta > 0
      (p1-certified-prefix.md, "completeness under a margin").
  J4. The certified crossing gives only an enclosure of the state, never an exact state;
      it cannot by itself prove P2 equality (p1-certified-prefix.md section 5).
  J5. The effective S0 of p1-effective-section depends on the crossing inner energy eps0:
      a = 4 A/(n |eps0|) and S0 >= 4a (p1-effective-section.md section 2, defect 1).
  J6. Under E < 0 and R' -> 0 the inner energy obeys M_in eps = E - T_out + W_far and
      tends to E < 0 (p3-limit-clearance-total.md Part IV, the Jacobi split J-B).
  J7. H16 (note 16, a hand proof under review) supplies the existence and uniqueness of
      v* and the critical shot.  The notes were not read here; H16 enters only as a named
      dependency.
  J8. The spin-floor chain is note 16 section 6, with the scalar core checked below.
Sources read for this leaf: p1-certified-prefix.md, p1-effective-section.md,
p1-zero-speed-iff-gap-zero.md, b4-x-integration-p-node.md,
b4-x-integration-fix-poq-assembly.md, b4-a-admission-p2-separation-certificate.md,
b4-a-admission-p3-limit-clearance-total.md, b6-focus-p-p2-a1.totum.py, and the
definitions in the_end_state.totum.py and general_theorem.totum.py.
No external paper was read; none is used.  No float is used.
"""

from fractions import Fraction as Q

from totum import *

# ===================================================================== 1. the closed floor
#
# NOHIT(d) is the closed condition g >= d.  The certified prefix proves g > d.  These
# three exact facts are the whole boundary obstruction.


@theorem
def the_closed_floor_does_not_give_the_strict_floor():
    """g = d satisfies NOHIT (g >= d) but not g > d.  So an orbit whose minimum gap is
    exactly d is admitted by NOHIT and refused by the strict-floor certificate."""
    d = unknown("d")
    g = d
    return show(g >= d) and show(not (g > d))


@theorem
def a_positive_margin_is_not_a_consequence_of_no_hit():
    """NOHIT (g >= d) does not imply g >= d + delta for any delta > 0: the value d refutes
    it.  So the margin hypothesis of the prefix completeness is strictly stronger than the
    promised no-hit."""
    d, delta = unknown("d"), unknown("delta")
    with given(delta > 0):
        return show(not (d >= d + delta))


@theorem
def a_margin_floor_is_above_the_hit_floor():
    """g >= d + delta with delta > 0 gives g > d, which is what the prefix floor needs."""
    d, delta, g = unknown("d"), unknown("delta"), unknown("g")
    with given(delta > 0, g >= d + delta):
        return show(g > d)


@theorem
def a_smaller_floor_does_not_prove_the_hit_floor():
    """A certificate at a smaller floor d - eta (eta > 0) proves only g > d - eta, and that
    is compatible with g < d (witness g = d - eta/2).  Shrinking the floor does not prove
    NOHIT at land d."""
    d, eta = unknown("d"), unknown("eta")
    with given(eta > 0):
        g = d - eta / 2
        return show(g > d - eta) and show(g < d)


# ============================================================== 2. no sound open certificate
#
# Acceptance by an enclosure certificate is open in the gap.  If it met the closed floor at
# d it would accept a gap below d, which is a hit, contradicting soundness.  This is the
# same structure as Theorem D of the p-node and Theorem R' of b4-a-admission.


@theorem
def an_open_acceptance_that_meets_the_boundary_holds_a_violation():
    """If the acceptance set is open with radius eta > 0 around d, it contains
    g = d - eta/2 < d.  So a robust certificate meeting the boundary is unsound."""
    d, eta = unknown("d"), unknown("eta")
    with given(eta > 0):
        g = d - eta / 2
        return show(g < d) and show(g > d - eta)


@theorem
def no_open_acceptance_is_sound_and_meets_the_boundary():
    """Model of the impossibility.  An acceptance set A = (lo, hi) with lo < d < hi and a
    soundness rule "every accepted g satisfies g >= d" cannot both hold: g = (lo + d)/2
    lies in (lo, hi) and is below d."""
    d, lo, hi = unknown("d"), unknown("lo"), unknown("hi")
    with given(lo < d, d < hi):
        g = (lo + d) / 2
        return show(lo < g) and show(g < d) and show(g < hi)


# ============================================================ 3. the conditional positive route
#
# Under a margin the classical argument closes: Picard inclusion, a finite step count, and
# soundness of the floor.  These are exact scalar steps.


@theorem
def the_start_radius_plus_the_step_stays_in_the_box():
    """X0 of radius eps, |f| <= F on B of radius rho.  X0 + [0,h] f(B) is inside B when
    eps + h F <= rho.  (With h F <= rho alone it can fail; see the next theorem.)"""
    eps, F, rho, h = (unknown(x, above=0) for x in ("eps", "F", "rho", "h"))
    with given(F > 0, rho > 0, h > 0, h <= (rho - eps) / F):
        return show(eps + h * F <= rho)


@theorem
def picard_inclusion_needs_the_start_radius_too():
    """Exact witness that h F <= rho is not enough: eps = F = rho = h = 1 gives hF = 1 <= rho
    but eps + hF = 2 > rho."""
    eps, F, rho, h = Q(1), Q(1), Q(1), Q(1)
    return show(h * F <= rho) and show(not (eps + h * F <= rho))


@theorem
def a_fixed_step_covers_a_finite_interval_in_finitely_many_steps():
    """Steps of size h > 0 covering [0, Time]: steps*h >= Time and (steps-1)*h < Time give
    steps < Time/h + 1.  This is the finite prefix count."""
    h, Time, steps = unknown("h"), unknown("Time"), unknown("steps")
    with given(h > 0, Time > 0, steps * h >= Time, (steps - 1) * h < Time):
        return show(steps < Time / h + 1)


@theorem
def an_enclosure_above_the_floor_is_a_true_floor():
    """If the true gap g is enclosed above by lo and lo > d, then g > d.  This is the
    soundness of one step's floor test."""
    lo, g, d = unknown("lo"), unknown("g"), unknown("d")
    with given(g >= lo, lo > d):
        return show(g > d)


# ============================================================ 4. the effective section
#
# The crossing energy eps0 is not known before the crossing, and the threshold depends on
# it.  The tail energy bound repairs the dependence, but only once the tail is available.


@theorem
def the_section_threshold_grows_as_the_crossing_energy_shrinks():
    """a = 4 A/(n |eps0|) (from W = n |eps0|/2 and a = 2A/W).  At A = n = 1, |eps0| = 1/2
    gives a = 8 and |eps0| = 1/4 gives a = 16.  Halving the binding energy doubles the
    major axis, so no bound on S0 independent of eps0 follows from the formula."""
    A, n, e1, e2 = Q(1), Q(1), Q(1, 2), Q(1, 4)
    a1 = 4 * A / (n * e1)
    a2 = 4 * A / (n * e2)
    return show(a1 == 8) and show(a2 == 16) and show(a2 > a1)


@theorem
def a_tail_energy_deficit_gives_a_uniform_inner_energy_floor():
    """E = -e < 0 and the Jacobi split M_in eps = -e - T_out + W_far.  If T_out and W_far
    are each at most e/4 then M_in eps <= -e/2, so eps <= -e/(2 M_in) < 0.  This is the
    repair of the eps0 dependence, conditional on the tail estimates (J6)."""
    e, Min, Tout, Wfar = (unknown(x, above=0) for x in ("e", "M_in", "T_out", "W_far"))
    eps = unknown("eps")
    with given(e > 0, Min > 0, Tout <= e / 4, Wfar <= e / 4, Min * eps == -e - Tout + Wfar):
        return show(Min * eps <= -e / 2) and show(eps <= -e / (2 * Min))


@theorem
def a_uniform_inner_energy_floor_bounds_the_section_threshold():
    """|eps0| >= e/(2 M_in) gives a = 4A/(n|eps0|) <= 8 A M_in/(n e), so S0 >= 4a is
    bounded uniformly once the tail floor is available.  The 'once' is the effectivity
    gap: no explicit time threshold is proved (H_conv / H_R of P3)."""
    A, n, e, Min, eps0 = (unknown(x, above=0) for x in ("A", "n", "e", "M_in", "eps0"))
    with given(A > 0, n > 0, e > 0, Min > 0, eps0 >= e / (2 * Min)):
        return show(4 * A / (n * eps0) <= 8 * A * Min / (n * e))


# ============================================================ 5. critical shot and spin floor


@theorem
def the_crossing_speed_is_at_most_two_over_root_S():
    """An unresolved ascent has R'^2 <= 4/S (note 16 section 1), so R'^2 S <= 4 and
    R' <= 2/sqrt S < 3/sqrt S.  The existence of the critical speed in [0, 3/sqrt S] is
    the intermediate-value step of note 16 section 2 (H16), not checked."""
    S, Rp = unknown("S", above=0), unknown("Rp", above=0)
    with given(Rp**2 <= 4 / S):
        return show(Rp**2 * S <= 4)


@theorem
def the_spin_floor_chain_gives_the_inward_acceleration():
    """4 sigma^2/n^2 <= k d/4 and r >= d give 4 sigma^2/(n^2 r^3) <= k/(4 r^2); with
    r <= a the radial acceleration is -k/r^2 + k/(4r^2) + k/(4a^2) <= -k/(2a^2).  This is
    the scalar core of the spin floor from the hit distance d (note 16 section 6)."""
    k, r, d, a, s2 = (unknown(x, above=0) for x in ("k", "r", "d", "a", "4sigma^2 over n^2"))
    with given(r >= d, r <= a, s2 <= k * d / 4):
        return show(s2 / r**3 <= k / (4 * r**2)) and show(
            -k / r**2 + k / (4 * r**2) + k / (4 * a**2) <= -k / (2 * a**2)
        )


# ================================================ 6. P2 is not checkable in the strong sense


@theorem
def an_enclosure_through_zero_holds_both_signs():
    """A bracket [lo, hi] with lo < 0 < hi holds a negative value lo/2 and a positive value
    hi/2.  No positive-width enclosure proves a computed real equals zero.  Hence the
    crossing enclosure of the prefix cannot by itself decide P2 (J4); it only supplies a
    bracket."""
    lo, hi = unknown("lo"), unknown("hi")
    with given(lo < 0, hi > 0):
        return show(lo / 2 < 0) and show(hi / 2 > 0)


# ================================================ 7. a tangency defeats the crossing test


@theorem
def a_tangency_has_no_positive_derivative_margin():
    """g(t) = (t - t*)^2 has g(t*) = 0, g'(t*) = 0 and g >= 0: it is not an outward sign
    change.  For every c > 0 there is a time within c/3 of t* whose derivative 2(t-t*) is
    below c, so no shrinking box makes the derivative enclosure positive.  The transversal
    interval-Newton step of CERT therefore cannot certify a step through a tangency."""
    c = unknown("c")
    with given(c > 0):
        return show(2 * (c / 3) < c) and show((c / 3) ** 2 >= 0)


# Prints:
#
#     b6-focus-p-p1-a2: P1 reduced; strict-floor completeness blocked by the closed NOHIT
#     boundary; conditional repair checked.  No sorry.
#
@main
def report():
    print(
        "b6-focus-p-p1-a2: P1 reduced; strict-floor completeness blocked by the closed "
        "NOHIT boundary; conditional repair checked.  No sorry."
    )
