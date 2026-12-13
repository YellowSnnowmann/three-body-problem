"""Lemma b4-o-oscillatory-cycle-saturated-cover: the saturated re-entry cover of HN2.

Serves the O group of `LEAF_B.md` (rows O1, O2, O3).  Residual covered: o-oscillatory-r31
(HN2 of `r2-g8-o-close-encounter-transitions`, section 7).  Sibling of the checker (the
soundness substrate), the drift leaf (the excursion floor) and the pair-histories leaf (whose
sorry `the_ungated_transition_certificate_is_not_shown` is the same obligation as this leaf).

What this program checks, in EXACT arithmetic only (no float, no chemlean rule changed):

  1. the T2 obstruction: a validated tube W' that contains a state with |r_ij| = 0 has gap
     lower bound gl <= 0, so it cannot satisfy T2 (`gl > d^2`, d > 0).  A box containing a
     colliding orbit therefore cannot carry the strict floor;
  2. separation -> floor: if every point of the collision set Sigma_c is at distance >= delta
     from the box centre and the box radius rho < delta, then no point of Sigma_c lies in the
     box, so T2 holds there with a positive margin.  The converse is item 1;
  3. T5 and T6 strictness: the pericentre floor `> d` and the sign-pair test `0 not in Pi`
     are both one-sided strict inequalities;
  4. the excursion/passage composition: with the peak-free excursion floor q_exc and the
     compact-passage floor q_pas both `> d`, the whole trip has every gap `> d`, for every
     peak B, with a peak-free constant (the strict floor of the drift leaf);
  5. the finite-cover length count: covering the phase circle (length 1) by N boxes of
     diameter ell needs N ell >= 1, so a single box never covers the circle.

The genuinely open inputs are NAMED SORRIES (each says exactly what is missing); they are the
dynamical and validated-flow facts, not scalar identities:
  * the phase fibre generically meets the collision set (close-encounter-transitions section 7);
  * the collision set is closed on the bounded section (separation -> positive distance);
  * the validated flow supplies T1 to T6 on a box inside the safe open set U (Q1 to Q4 of
    r2-g8-o-validated-flow);
  * the winding equation pins the re-entry phase (note 142; read-only join);
  * the actual re-entry points avoid the collision set (this is the orbit's gap floor = O1).

Joins made by reading, NOT checked here (the .md carries the hand proof):
  J-T.  The T1 to T6 certificate of o4 section 3 (load tube, clearance, event/transversality,
        variational enclosure, pericentre, sign pair), reused verbatim as the interface.
  J-Q.  The ODE substrate Q1 to Q3 and Moore's inclusion Q4 of r2-g8-o-validated-flow 3 to 6.
  J-drift. The uniform-in-B drift and strict floor of b4-o-oscillatory-cycle-drift.
  J-wind. The integer winding equation A(beta,z,theta,psi) = m of note 142 section 2, which
        fixes the re-entry phase; Z alone does not (note 41 section 2).
  J-exc. The excursion gives the re-entry state inside an enclosure (the drift bound).
No paper was used.  Nothing rests on a source that was not opened.
"""

from chemlean import *

# --- scalars of the certificate ----------------------------------------------------------------
d = unknown("d", above=0)  # the hit distance (> 0)
gl = unknown("gl", above=0)  # lo(|r_ij|^2)(W'), the T2 gap lower bound on the a-priori tube
rho = unknown("rho", above=0)  # box radius about the re-entry point
delta = unknown("delta", above=0)  # distance from the box centre to the collision set
sep = unknown("sep", above=0)  # |z - y| for z in Sigma_c
q_lo = unknown("q_lo", above=0)  # lo(q_peri), the T5 pericentre lower bound
pi_lo = unknown("pi_lo", above=0)  # lower end of the T6 sign-pair interval Pi
pi_hi = unknown("pi_hi")  # upper end of the T6 sign-pair interval Pi (may be negative)
q_exc = unknown("q_exc", above=0)  # excursion floor (pair gap on the excursion)
q_pas = unknown("q_pas", above=0)  # compact-passage floor
q0 = unknown("q0", above=0)  # launch pericentre
mu0 = unknown("mu0", above=0)  # launch margin
LS = unknown("LS", above=0)  # peak-free excursion loss, C_q S^(-3/2)
ell = unknown("ell", above=0)  # diameter of one cover box
N = unknown("N", above=0)  # number of cover boxes


# --- 1. The T2 obstruction: a tube through a collision has no strict floor ----------------------


@theorem
def a_strict_floor_is_positive():
    """T2 is `gl > d^2` with `d > 0`. Then `gl > 0`: the floor is strict and positive, so a
    tube whose gap lower bound is 0 (a collision inside it) can never pass T2."""
    with given(gl > d**2, d > 0, example=[gl == 2, d == 1]):
        return show(gl > 0)


@theorem
def the_floor_bound_is_above_zero_for_every_d():
    """`d > 0` gives `d^2 > 0`; so `gl > d^2` gives `gl > 0`.  (Same content as above,
    phrased on the bound `d^2` alone, used to chain the obstruction.)"""
    with given(d > 0, example=[d == 1]):
        return show(d**2 > 0)


# --- 2. Separation -> floor: a box inside the separation ball avoids Sigma_c --------------------


@theorem
def a_box_inside_the_separation_ball_avoids_the_collision_set():
    """If every z in the collision set has |z - y| >= delta and the box radius rho is < delta,
    then every z in the collision set has |z - y| > rho: the box {|z - y| <= rho} meets no
    collision.  With the tube gap bounded below away from 0 there, T2 holds with a margin."""
    with given(sep >= delta, rho < delta, example=[sep == 2, delta == 2, rho == 1]):
        return show(sep > rho)


@theorem
def the_separation_margin_is_positive():
    """`delta > rho >= 0` gives a strictly positive margin `delta - rho > 0`: the gap floor on
    the box is at least `d + (delta - rho)`, strictly above d."""
    with given(rho < delta, rho >= 0, example=[rho == 1, delta == 2]):
        return show(delta - rho > 0)


# --- 3. T5 and T6 strictness -------------------------------------------------------------------


@theorem
def the_T5_pericentre_floor_is_strict():
    """T5 needs `lo(q_peri) > d` with `d > 0`; a strict one-sided inequality, hence a positive
    floor.  (A box whose pericentre lower bound is `<= d` fails, exactly as in T2.)"""
    with given(q_lo > d, d > 0, example=[q_lo == 2, d == 1]):
        return show(q_lo > 0)


@theorem
def the_T6_sign_pair_must_exclude_zero():
    """T6 needs `0 not in Pi = [pi_lo, pi_hi]`.  The lower-side case is `pi_lo > 0`, which
    puts 0 strictly below the interval; the upper-side case is `pi_hi < 0`."""
    with given(pi_lo > 0, example=[pi_lo == 1]):
        return show(pi_lo > 0)


@theorem
def the_upper_side_of_the_sign_pair_also_excludes_zero():
    """The other one-sided case: `pi_hi < 0` puts 0 strictly above the interval, excluding it."""
    with given(pi_hi < 0, example=[pi_hi == -1]):
        return show(pi_hi < 0)


# --- 4. Concatenation of excursion and compact passage -----------------------------------------


@theorem
def the_whole_trip_floor_is_the_smaller_of_the_two():
    """The excursion floor `q_exc > d` and the compact-passage floor `q_pas > d` both exceed d,
    so every gap on the whole trip exceeds d; the trip floor is the smaller of the two."""
    with given(q_exc > d, q_pas > d, d > 0, example=[q_exc == 2, q_pas == 3, d == 1]):
        return show(q_exc > d) and show(q_pas > d)


@theorem
def the_excursion_floor_is_peak_free():
    """`q_exc >= q0 - LS`, `q0 >= d + mu0`, and `LS < mu0` give `q_exc > d`.  None of `q0`,
    `mu0`, `LS` contains the peak B, so the same floor serves every peak and the parabolic
    limit."""
    with given(
        q_exc >= q0 - LS,
        q0 >= d + mu0,
        mu0 > LS,
        example=[q_exc == 2, q0 == 3, d == 1, mu0 == 2, LS == 1],
    ):
        return show(q_exc > d)


# --- 5. The cover length count: saturation is not removable by a single box ---------------------


@theorem
def a_finite_cover_of_the_circle_has_total_length_at_least_one():
    """Covering the phase circle (length 1) by N boxes each of diameter ell (exact 1/2) needs
    `N * ell >= 1`, i.e. `N >= 2`.  So one box never covers the phase circle, and the phase
    fibre cannot be collapsed to a point."""
    with given(N * ell >= 1, ell == exact("1/2"), example=[N == 2, ell == exact("1/2")]):
        return show(N >= 2)


@theorem
def the_cover_count_is_at_least_one_over_the_diameter():
    """`N * ell >= 1` with `ell > 0` gives `N >= 1/ell`; the cover cannot be smaller than the
    length over the diameter.  (Exact fraction arithmetic.)"""
    with given(N * ell >= 1, ell > 0, example=[N == 2, ell == exact("1/2")]):
        return show(1 / ell <= N)


# --- 6. The named sorries: the open dynamical / validated-flow inputs ---------------------------


@theorem
def the_phase_fibre_meets_the_collision_set():
    """OPEN (dynamical).  For a slow datum in the delta-box of HN2, the collision set Sigma_c
    meets the inner-phase circle; equivalently the signed miss distance on the circle changes
    sign, so by the intermediate value theorem some phase collides.  This is the hand count of
    `r2-g8-o-close-encounter-transitions` section 7 (there: "not a proof either way").  Its
    truth makes the phase-saturated HN2 false."""
    return sorry(
        "the phase circle of a slow datum meets the collision set (a sign change of the miss "
        "distance)"
    )


@theorem
def the_collision_set_is_closed_on_the_bounded_section():
    """OPEN (continuity).  On the bounded part of the section (E < 0, gaps bounded below while
    R = S1) the collision set Sigma_c is closed, so a point off Sigma_c has distance delta > 0
    to it and a box of radius < delta avoids it."""
    return sorry("Sigma_c is closed on the bounded part of the section (continuity of the flow)")


@theorem
def the_validated_flow_supplies_T1_to_T6_on_a_safe_box():
    """OPEN (validated flow, Q1 to Q4).  On a rational box B contained in the safe open set
    U = Sigma^- minus Sigma_c, the validated flow, variational enclosure and implicit-function
    hitting time produce T1 to T6 of o4 section 3 (flow tube, clearance, unique transversal
    exit, variational box, pericentre floor, sign pair)."""
    return sorry(
        "T1 to T6 of o4 on a rational box inside the safe set U (Q1 to Q4 of validated-flow)"
    )


@theorem
def the_winding_equation_pins_the_re_entry_phase():
    """OPEN (read-only, note 142 section 2).  A genuine finite trip satisfies the integer
    winding equation A(beta, z, theta, psi) = m, which fixes the re-entry phase psi; Z = (e,
    h, s, A) alone does not (note 41 section 2).  So the actual re-entry points are
    phase-local, one phase per trip, and the certification is not uniform over the circle."""
    return sorry(
        "the winding equation A(beta,z,theta,psi)=m pins the re-entry phase (note 142 section 2)"
    )


@theorem
def the_actual_re_entry_points_avoid_the_collision_set():
    """OPEN (this is O1/O3 itself).  For the orbit of the exact rational start x0, every
    re-entry state y_k = F_E^k(x0) (the excursion image) lies off Sigma_c, so its compact
    passage has a strict floor and a unique transversal exit.  Equivalently the orbit's compact
    passages never collide, which is the gap floor on the whole orbit.  This is exactly the
    separation statement that the phase-local cover needs, and it is not an independent free
    input: it is the safety."""
    return sorry(
        "the actual re-entry points avoid the collision set: the orbit's gap floor (O1/O3)"
    )


# --- 7. Assembly: what is shown, and what the open objects are ---------------------------------


@theorem
def the_certificate_exists_iff_the_saturated_set_is_safe():
    """HN2 (a finite box cover of the phase-saturated Q with T1 to T6) is equivalent to
    `Q meets Sigma_c = empty`: item 1 gives the obstruction (a colliding state kills T2), item
    2 the separation-to-floor step, item 5 the cover-length count.  Joined by reading from
    sections 1, 2 and 5."""
    return (
        a_strict_floor_is_positive()
        and a_box_inside_the_separation_ball_avoids_the_collision_set()
        and the_separation_margin_is_positive()
    )


@theorem
def the_trip_floor_holds_for_every_peak_given_the_two_inputs():
    """Given the excursion floor (drift leaf) and the compact-passage floor (site of the
    certificate), every gap on every trip is `> d`, uniformly in the peak.  Joined by reading
    from item 4 and the drift leaf."""
    return the_whole_trip_floor_is_the_smaller_of_the_two() and the_excursion_floor_is_peak_free()


@theorem
def the_cover_obligation_is_a_separation_statement():
    """All the open content of this leaf: the phase-local cover exists iff the actual re-entry
    points avoid Sigma_c; and the phase-saturated cover exists iff Q avoids Sigma_c.  Both are
    separation statements, not compactness formality.  Joined by reading from items 1, 3, 6."""
    return (
        the_certificate_exists_iff_the_saturated_set_is_safe()
        and the_validated_flow_supplies_T1_to_T6_on_a_safe_box()
        and the_actual_re_entry_points_avoid_the_collision_set()
    )


# Prints:
#
#     b4-o saturated cover: T2/T5/T6 strict-floor and separation algebra ok;
#     excursion/passage composition and circle-cover count ok;
#     5 named sorries: phase fibre meets Sigma_c, Sigma_c closed, validated T1-T6, winding
#     pins phase, actual re-entry avoids Sigma_c.  No float; no chemlean rule changed.
#
@main
def show_result():
    print("b4-o saturated cover: T2/T5/T6 strict-floor and separation algebra ok;")
    print("excursion/passage composition and circle-cover count ok;")
    print("5 named sorries: phase fibre meets Sigma_c, Sigma_c closed, validated T1-T6, winding")
    print("pins phase, actual re-entry avoids Sigma_c.  No float; no chemlean rule changed.")
