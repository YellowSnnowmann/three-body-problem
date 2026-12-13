"""Lemma b4-o-oscillatory-b6-hn2-compact-certificate: decide HN2 of the O3 passage.

Group `o-oscillatory`, node O (O1, O2, O3).  Residual covered: **o-oscillatory-r31**
(HN2 of `r2-g8-o-close-encounter-transitions`).  The task: exhibit a finite T1 to T6
certificate over the **phase-saturated** re-entry set Q, or prove it unsatisfiable and
replace it with a phase-sliced family.

This revision is the SECOND decision.  The first decision (kept in the .md) reduced HN2 to the
separation `Q meets Sigma_c = empty` and argued the deep encounters force a colliding phase, but
only through one unproved winding join.  The new content here is a proof that does NOT need that
join for the direction that matters, and that localises the obstruction:

  * R1  the triangle inequality turns the OUTER gaps into `R - c|q|` (R = distance of body 3 to
        the pair centre, |q| the pair gap).  This is exact.
  * R2  a passage that keeps R >= rho > c Qbar has every OUTER gap > d.  This is a SUFFICIENT
        condition for the outer-gap half of HN2's clearance; the inner (pair) gap is a separate
        premise, and the argument never mentions Sigma_c.
  * R3  a body-3 (outer) collision forces the width to vanish: R <= c|q| at the collision.  Exact.
  * R4  hence any OUTER collision has R <= c Qbar: the obstruction lives INSIDE the pair band
        (the deep regime).  This is the NECESSARY form for outer collisions only; an inner (1,2)
        collision (|q| -> 0) and a non-exit are NOT covered (see the .md, section 4 remark).
  * I1  the inner (pair) gap floor is the launch/HN1 data (kept).  Read on the EXCURSION
        (R >= S1) only; on the compact passage it is an explicit premise, not supplied here.
  * C1  the deep-encounter arithmetic: R* < c q0 puts the third body's pericentre inside the
        body-1 ellipse (the leading-order criterion for the crossing, a join).

Exact arithmetic only (no float; no chemlean rule changed).  Does NOT touch chemlean and does
not edit any h-*, r3-*, h4-* or CORE-H-* file.

Named SORRIES (the open dynamical / validated-flow inputs; the .md carries them):
  * the pair ellipse is met by a deep third body (the leading-order crossing join);
  * the miss distance changes sign on the phase circle (the general winding join);
  * the passage exits while the width stays positive (ODE continuity of the exit);
  * Sigma_c is closed on the bounded section (continuity);
  * the validated flow supplies T1 to T6 on a box inside the safe open set U (Q1 to Q4);
  * the generic exit and sign pair hold (T3, T6);
  * the winding equation pins the re-entry phase (note 142);
  * the actual re-entry points avoid the collision set (the orbit's gap floor, O1/O3).

Joins made by reading, NOT checked here:
  J-T.  The T1 to T6 certificate of o4 section 3, reused as the interface.
  J-Q.  The ODE substrate Q1 to Q3 and Moore's inclusion Q4 of r2-g8-o-validated-flow 3 to 6.
  J-drift. The uniform-in-B drift and strict floor of b4-o-oscillatory-cycle-drift.
  J-wind. The integer winding equation of note 142 section 2, which fixes the re-entry phase.
  J-part. A finite partition of a set is a cover, so a point of the set lies in some piece.
No paper was used.  Nothing rests on a source that was not opened.
"""

from chemlean import *

# --- scalars of the certificate ----------------------------------------------------------------
d = unknown("d", above=0)  # the hit distance (> 0)
gl = unknown("gl", above=0)  # a T2 gap lower bound lo(|r_ij|^2)(W') asserted > d^2
lo_p = unknown("lo_p")  # a gap lower bound of a certified piece; may be 0 (a collision inside)
rho = unknown("rho", above=0)  # outer distance floor: R >= rho through the passage
Qb = unknown("Qb", above=0)  # pair gap ceiling: |q| <= Qb through the passage
qa = unknown("qa", above=0)  # a value of |q| (the pair gap)
c = unknown("c", above=0)  # the pair mass fraction max(m1,m2)/kappa (< 1 in the real problem)
R = unknown("R", above=0)  # distance of body 3 to the pair centre Y
gap = unknown("gap")  # an outer gap |x3 - xi|; may be 0 at a collision
q_lo = unknown("q_lo", above=0)  # inner (pair) gap floor
sep = unknown("sep", above=0)  # |z - y| for z in the collision set
r_b = unknown("r_b", above=0)  # box radius about the re-entry point
delta = unknown("delta", above=0)  # distance from the box centre to the collision set
ell = unknown("ell", above=0)  # diameter of one phase cover box
N = unknown("N", above=0)  # number of phase cover boxes
# deep-encounter scalars
Rstar = unknown("Rstar", above=0)  # third body outer pericentre radius
q0 = unknown("q0", above=0)  # pair pericentre (inner edge of the body-1 ellipse)
Q0 = unknown("Q0", above=0)  # pair apocentre (outer edge of the body-1 ellipse)


# --- R. The width test: the outer gaps are R - c|q|, exact, and it decides the clearance -------


@theorem
def a_strict_floor_is_positive():
    """T2 is `gl > d^2` with `d > 0`.  Then `gl > 0`: the floor is strict and positive, so a
    tube whose gap lower bound is 0 (a collision inside it) can never pass T2."""
    with given(gl > d**2, d > 0, example=[gl == 2, d == 1]):
        return show(gl > 0)


@theorem
def the_floor_bound_is_above_zero_for_every_d():
    """`d > 0` gives `d^2 > 0`; so `gl > d^2` gives `gl > 0` (the bound alone)."""
    with given(d > 0, example=[d == 1]):
        return show(d**2 > 0)


@theorem
def a_piece_with_a_colliding_state_fails_the_strict_floor():
    """A certified piece that contains a state with `|r_ij| = 0` has gap lower bound `lo_p <= 0`
    (the gap is >= 0 everywhere, so its lower bound over the piece is at most 0).  With `d > 0`
    this gives `lo_p < d^2`, i.e. T2 (`lo_p > d^2`) fails.  Unconditional obstruction."""
    with given(lo_p <= 0, d > 0, example=[lo_p == 0, d == 1]):
        return show(lo_p < d**2)


@theorem
def the_triangle_gives_the_outer_gap_floor():
    """The only gap identity here that is exact for the real field.  With `x1 = Y + (m2/kappa) q`
    (q the pair gap) the triangle inequality gives `|x3 - x1| >= R - (m2/kappa)|q|`; writing
    `c = max(m1, m2)/kappa` this is `gap >= R - c qa`.  Combined with the certified floors
    `R >= rho` and `qa <= Qb` it gives `gap >= rho - c Qb`."""
    with given(
        gap >= R - c * qa,
        rho <= R,
        qa <= Qb,
        c > 0,
        example=[gap == 3, R == 4, c == exact("1/2"), qa == 2, rho == 3, Qb == 3],
    ):
        return show(gap >= rho - c * Qb)


@theorem
def the_wide_passage_keeps_every_gap_above_d():
    """`gap >= rho - c Qb` with `rho - c Qb > d` and `d > 0` gives `gap > d`: the outer gap is
    strictly above the hit distance.  This is the clearance half of HN2, obtained WITHOUT any
    statement about the collision set."""
    with given(
        gap >= rho - c * Qb,
        rho - c * Qb > d,
        d > 0,
        example=[gap == 3, rho == 4, c == exact("1/2"), Qb == 3, d == 1],
    ):
        return show(gap > d)


@theorem
def a_collision_forces_the_width_to_vanish():
    """If a body-3 outer gap is 0 (a collision of body 3 with body 1 or 2) and `gap >= R - c qa`,
    then `R - c qa <= 0`, so `R <= c qa`: at the collision the third body is no farther from the
    pair centre than the pair itself.  Exact."""
    with given(
        gap == 0, gap >= R - c * qa, c > 0, example=[gap == 0, R == 1, c == exact("1/2"), qa == 2]
    ):
        return show(c * qa >= R)


@theorem
def the_obstruction_lives_inside_the_pair_band():
    """`R <= c qa` and `qa <= Qb` give `R <= c Qb`: an OUTER-colliding passage keeps the third
    body inside the pair band `{|x3 - Y| <= c Qb}`.  This localises every body-3 collision to the
    DEEP regime `R <= c Qb`; outside it no body-3 collision occurs (R2).  An inner (1,2) collision
    (`|q| -> 0`) is not localised by this: there `R` is unconstrained."""
    with given(c * qa >= R, qa <= Qb, c > 0, example=[R == 1, c == exact("1/2"), qa == 2, Qb == 3]):
        return show(c * Qb >= R)


@theorem
def the_wide_passage_meets_no_outer_collision():
    """Assembly of R1, R2, R3.  If a passage keeps `R >= rho` and `qa <= Qb` with `rho - c Qb > d`
    then every outer gap is `> d > 0`, so no body-3 collision can occur on it; and a body-3
    collision, if one occurred, would force `R <= c Qb` (R3, R4), contradicting `R >= rho > c Qb`.
    So the wide passage meets no OUTER collision, and every body-3 collision lies in the
    complementary deep set.  This says nothing about an inner (1,2) collision."""
    return (
        the_triangle_gives_the_outer_gap_floor()
        and the_wide_passage_keeps_every_gap_above_d()
        and a_collision_forces_the_width_to_vanish()
        and the_obstruction_lives_inside_the_pair_band()
    )


# --- I. The inner (pair) clearance is the launch data ------------------------------------------


@theorem
def the_inner_gap_floor_is_the_launch_data():
    """The scalar step of I1.  Where the drift floor holds, `qa = |q|` is bounded below by `q_lo`,
    and `q_lo > d` (`HN1`: the launch pericentre `q0 > d + mu0`, and the drift floor
    `qa >= q0 - L_S > d`), so `qa > d`.  The drift floor is read ON THE EXCURSION (`R >= S1`,
    drift leaf section 5); on the compact passage it is an explicit premise, not supplied."""
    with given(qa >= q_lo, q_lo > d, d > 0, example=[qa == 3, q_lo == 2, d == 1]):
        return show(qa > d)


# --- S. Separation and the no-partition corollary (kept, now with the correct proof shape) -----


@theorem
def a_box_inside_the_separation_ball_avoids_the_collision_set():
    """If every collision-set point has `|z - y| >= delta` and the box radius `r_b < delta`, then
    every collision-set point has `|z - y| > r_b`: the box meets no collision."""
    with given(sep >= delta, r_b < delta, example=[sep == 2, delta == 2, r_b == 1]):
        return show(sep > r_b)


@theorem
def the_separation_margin_is_positive():
    """`r_b < delta`, `r_b >= 0` gives a strictly positive margin `delta - r_b > 0`."""
    with given(r_b < delta, r_b >= 0, example=[r_b == 1, delta == 2]):
        return show(delta - r_b > 0)


@theorem
def a_finite_cover_of_the_circle_has_total_length_at_least_one():
    """Covering the phase circle (length 1) by N boxes each of diameter ell (exact 1/2) needs
    `N ell >= 1`, i.e. `N >= 2`.  One box never covers a phase circle, so a phase-fibre
    certificate is genuinely a family."""
    with given(N * ell >= 1, ell == exact("1/2"), example=[N == 2, ell == exact("1/2")]):
        return show(N >= 2)


@theorem
def no_finite_partition_of_the_saturated_set_carries_the_certificate():
    """Theorem C of the .md.  A finite partition into pieces is a cover (join J-part), so a
    colliding state `y*` lies in some piece; that piece fails T2 by the strict-floor obstruction.
    Hence the task's literal replacement (a phase-sliced family over a finite partition of the
    saturated Q) is impossible when `Q meets Sigma_c` is nonempty; the slices must EXCLUDE
    Sigma_c.  This is the contrapositive of the cover statement, not an independent theorem."""
    return a_piece_with_a_colliding_state_fails_the_strict_floor()


# --- D. The deep-encounter arithmetic and the bounding of the failure locus --------------------


@theorem
def the_deep_pericentre_reaches_inside_the_body_one_ellipse():
    """If the third body's outer pericentre drops inside the inner edge of the body-1 ellipse,
    `Rstar < c q0`, then `Rstar < c Q0`: the third body reaches inside the band traced by body 1,
    so (join) its path crosses the body-1 ellipse.  This is the purely arithmetic part of the
    deep-encounter criterion of the first decision."""
    with given(
        Rstar < c * q0, q0 <= Q0, c > 0, example=[Rstar == 1, c == exact("1/2"), q0 == 3, Q0 == 4]
    ):
        return show(Rstar < c * Q0)


# --- G. The named sorries: the open dynamical / validated-flow inputs --------------------------


@theorem
def the_pair_ellipse_is_met_by_a_deep_third_body():
    """OPEN (leading-order join).  In the frozen-pair limit (deep = fast pericentre passage) the
    third body follows a fixed curve; if its pericentre lies inside the body-1 ellipse then the
    curve and the ellipse cross transversally, and there is a phase whose body 1 sits on the
    crossing point.  The pair moves slowly during the encounter, so a phase exists with a genuine
    collision (a sign change of the miss distance).  This is sharper than the first decision's
    "winding" sorry: it is the single crossing hypothesis, not a full-turn winding."""
    return sorry(
        "a deep third body (Rstar inside the body-1 ellipse) crosses it, so some phase collides"
    )


@theorem
def the_miss_distance_changes_sign_on_the_phase_circle():
    """OPEN (general winding join).  For a slow datum in the delta-box the collision set meets the
    inner-phase circle: the signed miss distance of body 3 on the circle changes sign, so by the
    intermediate value theorem some phase collides.  This is the general form; it is NOT implied
    by the deep arithmetic alone (a shallow datum has no sign change), and it is not forced by any
    soft argument (r2-g8 section 7 is a hand count)."""
    return sorry(
        "the signed miss distance on the phase circle changes sign (the general winding join)"
    )


@theorem
def the_passage_exits_while_the_width_stays_positive():
    """OPEN (ODE continuity).  If a passage starts at `R = S1`, `R' <= 0`, with `R >= rho > 0`
    throughout and every gap bounded below, then `R` has a minimum, turns, and returns to
    `R = S1` going out: the exit time `tau(y)` exists and is finite.  This is what upgrades the
    clearance (R2) to the existence of the passage."""
    return sorry(
        "the passage exits: R concave-bounded below, so R has a turning point and returns to S1"
    )


@theorem
def the_generic_exit_and_sign_pair_hold():
    """OPEN (genericity).  The section sitting `ds . f` excludes 0 at the exit (T3) and the sign
    pair `Pi = Lam_out . DP . A_in` excludes 0 (T6) on the safe boxes.  These are the two
    non-clearance items of the certificate; they are separate from the collision analysis."""
    return sorry("T3 transversality and T6 sign pair hold on the safe boxes")


@theorem
def the_collision_set_is_closed_on_the_bounded_section():
    """OPEN (continuity).  On the bounded part of the section (E < 0, gaps bounded below while
    `R = S1`) Sigma_c is closed, so a point off Sigma_c has distance delta > 0 and a box of radius
    < delta avoids it."""
    return sorry("Sigma_c is closed on the bounded part of the section (continuity of the flow)")


@theorem
def the_validated_flow_supplies_T1_to_T6_on_a_safe_box():
    """OPEN (validated flow, Q1 to Q4).  On a rational box B inside the safe open set U, the
    validated flow, variational enclosure and implicit-function hitting time produce T1 to T6."""
    return sorry(
        "T1 to T6 of o4 on a rational box inside the safe set U (Q1 to Q4 of validated-flow)"
    )


@theorem
def the_winding_equation_pins_the_re_entry_phase():
    """OPEN (read-only, note 142 section 2).  A genuine finite trip satisfies the integer winding
    equation A(beta, z, theta, psi) = m, which fixes the re-entry phase psi; Z alone does not.
    So the actual re-entry points are phase-local, one phase per trip."""
    return sorry(
        "the winding equation A(beta,z,theta,psi)=m pins the re-entry phase (note 142 section 2)"
    )


@theorem
def the_actual_re_entry_points_avoid_the_collision_set():
    """OPEN (this is O1/O3 itself).  For the orbit of the exact rational start x0, every re-entry
    state y_k lies off Sigma_c, so its compact passage has a strict floor and a unique transverse
    exit.  Equivalently the orbit's compact passages never collide."""
    return sorry(
        "the actual re-entry points avoid the collision set: the orbit's gap floor (O1/O3)"
    )


# --- H. Assembly: what is shown, and what the open objects are ---------------------------------


@theorem
def HN2_holds_when_the_passage_stays_wide():
    """The NEW positive route.  If the certified enclosures give `R >= rho` and `|q| <= Qb` with
    `rho - c Qb > d` on a finite box cover of Q, AND the inner gap stays above `d` on the cover,
    then (R1, R2, I1) every gap is `> d`; with the exit (the exit sorry) and T3/T6 (the generic
    sorry) HN2 HOLDS.  No collision-set analysis is used, and the conditions are a finite interval
    check on the rule.  The inner floor on the compact passage is a premise here; J-drift supplies
    it only on the excursion."""
    return (
        the_wide_passage_meets_no_outer_collision()
        and the_inner_gap_floor_is_the_launch_data()
        and the_passage_exits_while_the_width_stays_positive()
        and the_generic_exit_and_sign_pair_hold()
    )


@theorem
def HN2_can_only_fail_on_a_deep_passage():
    """The NEW necessary form (outer collisions).  Corollary A' says HN2 fails iff Q meets
    Sigma_c.  By R3/R4 every OUTER-colliding state of Q has `R <= c Qb` at the collision: the
    third body has entered the pair band.  Conversely, if a finite cover certifies `R >= rho`,
    `|q| <= Qb` with `rho - c Qb > d`, together with an inner floor `|q| > d` on the cover and the
    exit (J-exit), then HN2 holds (the positive route).  D1 says nothing about an inner collision
    (`|q| -> 0`) or a non-exit; those are not chained here, so this localises the OUTER-gap part
    only.  The exact converse is a trichotomy: outer collision, inner collision, non-exit."""
    return (
        the_obstruction_lives_inside_the_pair_band()
        and a_collision_forces_the_width_to_vanish()
        and the_pair_ellipse_is_met_by_a_deep_third_body()
    )


@theorem
def the_deep_encounter_is_the_only_obstruction():
    """Assembly.  Combining the positive route (wide) and the necessary form (deep), the OUTER-gap
    part of the decision of HN2 reduces to: compute `min_Q (R - c|q|)`; if it exceeds `d`, and the
    inner gap stays above `d` on the passage, and the exit exists, then HN2 holds; an
    OUTER-collision failure can only occur where the third body drives inside the pair band,
    R <= c Qb.  The inner-gap collision and the non-exit cases are not reached by D1, so this
    localises the OUTER-gap part; the clause is a FINITE computation on the rule, not a soft
    existence statement.  The full converse remains the trichotomy (outer collision / inner
    collision / non-exit)."""
    return (
        HN2_holds_when_the_passage_stays_wide()
        and HN2_can_only_fail_on_a_deep_passage()
        and the_miss_distance_changes_sign_on_the_phase_circle()
        and the_validated_flow_supplies_T1_to_T6_on_a_safe_box()
    )


@theorem
def the_phase_local_family_is_the_correct_replacement():
    """Theorem E of the .md.  Since a finite partition of Q cannot carry the certificate, and the
    saturated certificate is strictly stronger than needed, the correct object is the phase-local
    family: certify the finitely many actual re-entry points y_k, each iff it lies off Sigma_c.
    The excluded phases are the colliding ones (hit orbits, outside the O branch).  Equivalent to
    the orbit's safety (O1/O3), so it is not a free premise.  Joined by reading from G."""
    return (
        the_winding_equation_pins_the_re_entry_phase()
        and the_validated_flow_supplies_T1_to_T6_on_a_safe_box()
        and the_actual_re_entry_points_avoid_the_collision_set()
    )


@theorem
def HN2_is_exactly_the_separation_of_Q_from_the_collision_set():
    """Theorem B of the .md.  A finite box cover of the saturated Q carries T1 to T6 iff
    `Q meets Sigma_c = empty`: forward by the strict-floor obstruction (a colliding state kills
    T2), backward by separation (closed Sigma_c, a Lebesgue cover).  Joined by reading from the
    collision-set item.  This is the first decision's reduction, kept; the new content of this
    revision is the wide/deep split that decides it in the wide case and localises the rest."""
    return (
        a_piece_with_a_colliding_state_fails_the_strict_floor()
        and a_box_inside_the_separation_ball_avoids_the_collision_set()
        and the_collision_set_is_closed_on_the_bounded_section()
    )


# Prints:
#
#     b4-o b6 HN2 (2nd decision): the width test R - c|q| is exact; a wide passage (R >= rho > c Qb)
#     has every outer gap > d and meets no outer collision (NEW positive route); an outer collision
#     forces R <= c|q|, so every outer-collision failure is DEEP (NEW necessary form).
#     Separation, no-partition and the deep-encounter arithmetic ok; inner clearance on the
#     excursion from launch ok.  The compact-passage inner floor and non-exit case stay open.
#     8 named sorries: deep crossing, winding sign change, exit, T3/T6, Sigma_c closed, validated
#     T1-T6, winding pins phase, actual re-entry avoids Sigma_c.  No float; no rule changed.
#
@main
def show_result():
    print(
        "b4-o b6 HN2 (2nd decision): the width test R - c|q| is exact; a wide passage "
        "(R >= rho > c Qb)"
    )
    print(
        "has every outer gap > d and meets no outer collision (NEW positive route); an outer "
        "collision forces"
    )
    print(
        "R <= c|q|, so every outer-collision failure is DEEP (NEW necessary form).  "
        "Separation, no-partition"
    )
    print("and the deep-encounter arithmetic ok; inner clearance on the excursion from launch ok.")
    print("The compact-passage inner floor and the non-exit case stay open (.md section 4).")
    print(
        "8 named sorries: deep crossing, winding sign change, exit, T3/T6, Sigma_c closed, "
        "validated"
    )
    print("T1-T6, winding pins phase, actual re-entry avoids Sigma_c.  No float; no rule changed.")
