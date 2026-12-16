"""Leaf b4-x-integration-o-node: the node-O assembly, its soundness, and the exact open core.

Group x-integration (cross-node completeness), node O of LEAF_B.md (O1, O2, O3). Residuals
of B-NONH-AUDIT.md section 11 (r71-r80: o1; o2; o3; o4; o6; o5; o7; o8; close encounters;
r2-g8 machinery). See b4-x-integration-o-node.md for the hand proof, the source audit and the
impossibility redirects.

This program holds exact rational arithmetic for the finite pieces only. New in this pass (see
the note, sections 3 and 4):

  (C1) the sound assembly is a pure theorem on (N1) to (N5); the checker CS is a SEPARATE
       certification obligation, not part of the implication (node_o_assembly_sound vs
       node_o_certification);
  (C2) O2 (peaks unbounded) is exactly "the o6 binding tends to 0" -- both pointwise halves;
  (C3) a fixed-ratio rule certifies NOT just beta_k -> 0 (O2) but geometric decay
       beta_k <= beta_0 * rho^k with rho = 4 / (3 lam) < 1; and a sub-geometric decay beats
       every fixed ratio. So the rule form is strictly stronger than O2, and completeness of the
       rule form needs the geometric strengthening.

Still checked here (unchanged pieces):

  1. the O2 route that is NOT refuted: binding contraction forces peak growth with ratio
     lam = 3 mu / 4 (on o6's `3 / 4 <= beta M <= 1`);
  2. the threshold mu > 4 / 3, so peak growth needs mu > 4 / 3;
  3. the Bernoulli growth of peaks, and that any ratio above 1 crosses any preset bound;
  4. the trip-time floor T0 >= 3 / 2 (o2 + finite-cycle-rule);
  5. the two dimension counts of the symmetric self-return question (o5 section 3) and the
     symmetric-passage question (r2-g8-o-transversality-m3pos section 5);
  6. the extra section dimensions of the planar problem over Sitnikov (o3 section 5);
  7. the denominator bound of o7 Lemma 4, cleared to a square.

Joins made by reading (no program here checks them), each a named sorry below where load-bearing:
  - `note_41_visit_bounds`: the R'' window -2/R^2 <= R'' <= -1/(2 R^2) on a returning visit,
    and |h| < H with the pair nearest (note 41 section 1). This is o2's hypothesis H and o6's J2.
  - `the_checker_is_sound_CS`: a finite certificate for the semantic hypotheses (N1) to (N5)
    of the finite cycle rule implies them for real states (validated enclosures, leaves a6, a7).
  - `existence_of_a_rule_set_N_for_a_kind_O_start`: completeness of the O verifier. Not implied
    by soundness; o7 Lemma 2 and r2-g8-o-rational-start-in-N section 6 make membership Pi^0_2.
  - `the_sitnikov_shift_theorem_T`: the quoted theorem of o3 / r2-g8-o-sitnikov-statement.
  - `a_symmetric_self_return_edge_exists` (E*), `the_sign_test_of_note_143_section_7` (F*) (o5).
  - `the_saturated_passage_certificate_HN2` (HN2), `the_closure_of_the_passage_map_HN3` (HN3)
    (r2-g8-o-close-encounter-transitions).
  - `a_symmetric_passage_exists` (E-sym) (r2-g8-o-transversality-m3pos).

Sources read in this repository: LEAF_B.md; leaves o1, o2, o4, o5, o6, o7, o8; r2-g8-o-*;
t1-invariant-set-induction; B-NONH-AUDIT.md; CONTINUE.md; ROUND2.md; README.md; CORE-c4-t3.md.
Notes 41, 142, 143 as read by those leaves. Nothing outside the repository is used as a proof.
"""

from totum import *

# --- (C2) O2 is exactly "the binding vanishes" (o6's sandwich, both halves) ----------------

M, b, X = (unknown(x, above=0) for x in ("M", "b", "X"))


@theorem
def a_binding_below_three_over_four_X_needs_a_peak_above_X():
    """o6 lower (3 <= 4 b M): 4 b M >= 3 and 4 b X <= 3 with b > 0 give M >= X.

    This is o6 Corollary 2 in pointwise form: a binding below 3 / (4 X) forces a peak above X.
    """
    with given(
        4 * b * M >= 3,
        4 * b * X <= 3,
        b > 0,
        example=[M == 4, b == 1 / 4, X == 3],
    ):
        return show(M >= X)


@theorem
def a_peak_at_or_below_X_needs_a_binding_at_least_three_over_four_X():
    """o6 lower (3 <= 4 b M): 4 b M >= 3 and M <= X with b > 0 give 4 b X >= 3.

    The converse half: a peak at most X forces the binding at least 3 / (4 X). Together with the
    theorem above, peaks unbounded is exactly the binding tending to 0.
    """
    with given(
        4 * b * M >= 3,
        M <= X,
        b > 0,
        example=[M == 4, b == 1 / 4, X == 5],
    ):
        return show(4 * b * X >= 3)


@theorem
def o2_is_exactly_the_binding_vanishing():
    """Peaks unbounded (O2) <=> the o6 binding tends to 0. Both pointwise halves, assembled.

    With 3 / 4 <= beta M <= 1 (o6), M >= X iff beta <= ... : the two theorems above give each
    direction. So O2 is a statement about ONE scalar, the binding at the peak.
    """
    return (
        a_binding_below_three_over_four_X_needs_a_peak_above_X()
        and a_peak_at_or_below_X_needs_a_binding_at_least_three_over_four_X()
    )


# --- 1, 2. binding contraction gives peak growth; the threshold mu > 4 / 3 ----------------

M1, M2, b1, b2, mu, lam = (unknown(x, above=0) for x in ("M1", "M2", "b1", "b2", "mu", "lam"))


@theorem
def binding_contraction_forces_peak_growth():
    """b1 M1 <= 1, 4 b2 M2 >= 3, mu b2 <= b1 give M2 >= (3 mu / 4) M1.

    beta M <= 1 and 4 beta M >= 3 are the o6 leaf (its two joins J1, J2). mu b2 <= b1 is the
    binding contraction beta(F y) <= beta(y) / mu. Then b2 M1 <= 1 / mu, so
    (3 mu / 4) b2 M1 <= 3 / 4 <= b2 M2, and dividing by b2 > 0 gives the claim.
    """
    with given(
        b1 * M1 <= 1,
        4 * b2 * M2 >= 3,
        mu * b2 <= b1,
        example=[M1 == 2, b1 == 1 / 2, b2 == 1 / 8, M2 == 8, mu == 4],
    ):
        return (
            show(mu * b2 * M1 <= 1)
            and show(b2 * M2 >= (3 * mu / 4) * b2 * M1)
            and show((3 * mu / 4) * M1 <= M2)
        )


@theorem
def the_binding_contraction_threshold():
    """lam = 3 mu / 4 > 1 exactly when mu > 4 / 3. So peak growth needs mu > 4 / 3.

    This is the cost of o6's lower constant 3 / 4: a contraction by mu <= 4 / 3 gives no peak
    growth by this route.
    """
    with given(mu > 4 / 3, example=[mu == 2]):
        return show(3 * mu / 4 > 1)


# --- (C3) a fixed-ratio rule forces geometric binding decay --------------------------------


@theorem
def peak_growth_forces_geometric_binding_decay():
    """M2 >= lam M1, 4 b1 M1 >= 3, b2 M2 <= 1, b1, M1, lam > 0 give 3 lam b2 <= 4 b1.

    That is b2 <= 4 b1 / (3 lam). So a fixed-ratio peak growth with ratio lam forces the binding
    to fall by the fixed factor rho = 4 / (3 lam) per trip. The upper sandwich (b2 M2 <= 1) and
    the lower sandwich (4 b1 M1 >= 3) are o6; M2 >= lam M1 is (N3).
    """
    with given(
        lam * M1 <= M2,
        4 * b1 * M1 >= 3,
        b2 * M2 <= 1,
        b1 > 0,
        M1 > 0,
        lam > 0,
        example=[M1 == 2, M2 == 4, b1 == 1 / 2, b2 == 1 / 8, lam == 2],
    ):
        return show(3 * lam * b2 <= 4 * b1)


@theorem
def the_geometric_ratio_is_below_one_when_lambda_beats_four_thirds():
    """rho = 4 / (3 lam) < 1 exactly when lam > 4 / 3. So a fixed-ratio rule has rho < 1."""
    with given(lam > 4 / 3, example=[lam == 2]):
        return show(3 * lam > 4)


k, rho = unknown("k", above=0), unknown("rho", above=0)


@theorem
def a_subgeometric_decay_beats_every_fixed_ratio():
    """rho < 1, rho >= 0, k (1 - rho) > rho give k > rho (k + 1), i.e. k / (k + 1) > rho.

    The binding 1 / (k + 1) tends to 0 (so O2 holds) but its step ratio k / (k + 1) tends to 1, so
    no fixed ratio rho < 1 bounds every step. Hence a fixed-lambda rule (rho = 4 / (3 lam)) cannot
    certify a sub-geometric binding decay: the rule form is strictly stronger than O2.
    """
    with given(
        rho < 1,
        rho >= 0,
        k + 1 > 0,
        k * (1 - rho) > rho,
        k >= 0,
        example=[rho == 1 / 2, k == 2],
    ):
        return show(k > rho * (k + 1))


@theorem
def node_o_rule_forces_geometric_binding_decay():
    """A fixed-lambda rule certifies geometric decay beta_k <= beta_0 rho^k, rho = 4/(3 lam) < 1.

    Strictly stronger than O2 (beta_k -> 0), which a sub-geometric decay already gives. So a
    rule-form completeness proof must first prove the geometric strengthening of every kind-O
    start; otherwise the rule form cannot be complete (section 4 of the note).
    """
    return (
        peak_growth_forces_geometric_binding_decay()
        and the_geometric_ratio_is_below_one_when_lambda_beats_four_thirds()
        and a_subgeometric_decay_beats_every_fixed_ratio()
    )


# --- 3. Bernoulli peak growth, and crossing any bound -------------------------------------

m, m0, kk, B = (unknown(x, above=0) for x in ("m", "m0", "kk", "B"))


@theorem
def one_step_of_the_peak_ratio():
    """m >= m0 (1 + kk (lam - 1)) and m2 >= lam m give m2 >= m0 (1 + (kk + 1) (lam - 1))."""
    m2 = unknown("m2", above=0)
    with given(
        m >= m0 * (1 + kk * (lam - 1)),
        m2 >= lam * m,
        kk >= 0,
        lam > 1,
        m0 > 0,
        example=[m == 4, m0 == 2, kk == 1, lam == 2, m2 == 9],
    ):
        return show(m2 >= m0 * (1 + (kk + 1) * (lam - 1)))


@theorem
def the_peak_lower_bound_after_k_trips():
    """m >= m0 (1 + kk (lam - 1)), kk >= 0, lam > 1, m0 > 0 give m >= kk m0 (lam - 1)."""
    with given(
        m >= m0 * (1 + kk * (lam - 1)),
        kk >= 0,
        lam > 1,
        m0 > 0,
        example=[m == 6, m0 == 2, kk == 2, lam == 2],
    ):
        return show(m >= kk * m0 * (lam - 1))


@theorem
def any_ratio_above_one_crosses_any_bound():
    """kk m0 (lam - 1) >= B and m >= kk m0 (lam - 1) give m >= B: a peak above any preset bound.

    A rule accepted with (N3) `M(F y) >= lam M(y)`, lam > 1, has peaks above every bound
    (finite-cycle-rule.md Theorem 1 item 4).
    """
    with given(
        m >= kk * m0 * (lam - 1),
        kk * m0 * (lam - 1) >= B,
        example=[m == 6, kk == 2, m0 == 2, lam == 2, B == 4],
    ):
        return show(m >= B)


# --- 4. the trip-time floor T0 >= 3 / 2 ----------------------------------------------------

w, cS, T0, s, c, tau = (unknown(x, above=0) for x in ("w", "cS", "T0", "s", "c", "tau"))
# The time t and the trip count n start at 0, so they are not above 0; `keeps` carries n >= 0.
t, n = unknown("t"), unknown("n")


@theorem
def a_small_T0_forces_a_bounded_number_of_trips():
    """Trip time between (3 / 2) w - 5 cS and T0 w, T0 < 3 / 2, gives a bound on k. (Prop 2.)

    With w >= m0 (1 + kk (lam - 1)) the peaks must grow for all k, so an accepted rule has
    T0 >= 3 / 2, in fact T0 >= pi / 2 from o2.
    """
    with given(
        (3 / 2) * w - 5 * cS <= T0 * w,
        T0 < 3 / 2,
        w >= m0 * (1 + kk * (lam - 1)),
        kk >= 0,
        lam > 1,
        m0 > 0,
        example=[w == 4, cS == 1, T0 == 1, m0 == 1, kk == 1, lam == 2],
    ):
        return show((3 / 2 - T0) * m0 * (lam - 1) * kk <= 5 * cS)


@theorem
def the_trip_times_diverge():
    """If trip n lasts at least s n - c, then t_n >= (s / 2)(n^2 - n) - c n; so t_n -> infinity.

    The least trip time is o2's visit lower bound; the divergent sum excludes Zeno
    (finite-cycle-rule.md section 4, Steps 3 and 4).
    """
    return repeats(
        [(t, t + tau), (n, n + 1)],
        start=[(t, 0), (n, 0)],
        keeps=[t >= (s / 2) * (n * n - n) - c * n, n >= 0],
        new=[tau],
        each=[tau >= s * n - c],
    )


# --- 5, 6. dimension counts ----------------------------------------------------------------


@theorem
def the_e_star_count_leaves_no_free_parameter():
    """o5 section 3: 4-parameter slice; fixing E and L leaves 2; two conditions leave 0.

    The two conditions are "outer binding zero at +inf" and "A on the axis" (class 1) or
    "A perpendicular to the axis" (class 2). A dimension count, not a proof of existence.
    """
    return (4 - 2 - 2 == 0)


@theorem
def the_e_sym_count_leaves_one_parameter():
    """transversality section 5: unknowns 4 (a point of Z_in plus a flow time), equations codim 3.

    Energy level dimension 5; Z_in = {beta_in = 0} has dimension 3 = 5 - 2; Fix(R) in the level
    has dimension 2. So the solutions, if any, form a 1-parameter family: 4 - 3 = 1.
    """
    return (4 - 3 == 1) and (5 - 2 == 3)


@theorem
def the_planar_section_has_two_more_dimensions_than_sitnikov():
    """o3 section 5: planar 12 - 4 = 8, minus L and rotation = 6, minus E = 5, minus section = 4.

    The Sitnikov section has dimension 2, so the planar problem has 2 extra directions.
    """
    return ((12 - 4 - 1 - 1 - 1 - 1) - 2 == 2)


# --- 7. the denominator bound (o7 Lemma 4) -------------------------------------------------

a, bb, p, q = (unknown(x) for x in ("a", "bb", "p", "q"))


@theorem
def the_denominator_bound_cleared():
    """(a q - bb p)^2 >= 1 gives ((a / bb - p / q)(bb q))^2 >= 1, bb, q > 0. (o7 Lemma 4.)"""
    with given(
        bb > 0,
        q > 0,
        (a * q - bb * p) ** 2 >= 1,
        example=[a == 1, bb == 2, p == 1, q == 3],
    ):
        return show(((a / bb - p / q) * (bb * q)) ** 2 >= 1)


# --- the open or hand steps ----------------------------------------------------------------


@theorem
def note_41_visit_bounds():
    """note 41 section 1: on a returning visit -2/R^2 <= R'' <= -1/(2 R^2), |h| < H, S > 2 H^2.

    This is o2's hypothesis H and J2 of o6. Not shown here.
    """
    return sorry(
        "note 41 section 1: the R'' window on a returning visit, and |h| < H with the pair nearest"
    )


@theorem
def the_checker_is_sound_CS():
    """A finite certificate (rational boxes, validated enclosures) implies (N1) to (N5).

    It implies them for real states.
    """
    return sorry(
        "OPEN: soundness of the verifier of (N1) to (N5) for real states, by validated enclosures"
        " (leaves a6, a7). The existence of a box set N that passes is a separate leaf"
    )


@theorem
def existence_of_a_rule_set_N_for_a_kind_O_start():
    """Completeness: every rational start of kind O admits a sound finite-cycle rule set N.

    Not implied by soundness. By o7 Lemma 2 and r2-g8-o-rational-start-in-N section 6 (iii),
    membership of a rational start in the set of a rule is Pi^0_2, not semi-decidable, so a
    finite certificate is not guaranteed to exist for a given kind-O start. C3 sharpens the
    demand: a finite-cycle rule forces GEOMETRIC peak growth, stricter than kind O.
    """
    return sorry(
        "OPEN: completeness of the O verifier: a certified rule set N (or any finite certificate of"
        " infinitely many returns with divergent peaks) for every rational kind-O start."
        " W2/W3 of o7; equivalently the existence of N, a separate leaf, AND (by C3)"
        " geometric peak growth"
    )


@theorem
def kind_o_forces_geometric_peak_growth():
    """The geometric strengthening of O2, needed by the rule form. Open, strictly stronger than O2.

    O2 asks only M_k -> infinity. A fixed-ratio rule (N3) asks M(F y) >= lam M(y) with a fixed
    lam > 1 on the rule set, hence M_k >= lam^k M_0. If some kind-O start has M_(k+1) / M_k -> 1
    (sub-geometric growth), no finite-cycle rule certifies it. So the rule form is complete only if
    every kind-O start has the fixed-ratio form. Whether that holds is open.
    """
    return sorry(
        "OPEN: kind O forces geometric peak growth, M(F y) >= lam M(y) with a fixed lam > 1 on a"
        " rule set. Strictly stronger than O2 (M_k -> infinity); a sub-geometric decay beats every"
        " fixed ratio, so it is exactly what completeness of the finite-cycle rule form requires"
    )


@theorem
def the_rule_form_needs_the_geometric_strengthening():
    """C3: a fixed-ratio rule certifies geometric peak growth, hence (via C2) binding decay.

    Thus the rule form's completeness is equivalent to: every rational kind-O start has the
    geometric strengthening. This is a named open input, separate from the existence of N.
    """
    return kind_o_forces_geometric_peak_growth() and node_o_rule_forces_geometric_binding_decay()


@theorem
def the_sitnikov_shift_theorem_T():
    """o3 / r2-g8-o-sitnikov-statement: the shift theorem for the Sitnikov prototype.

    Quoted, not shown.
    """
    return sorry(
        "quoted, source unread as a proof: o3 Theorem T (Sitnikov 1960; Alekseev 1968-69;"
        " Moser 1973) and H1 to H4. Nothing in node O rests on it as a proof"
    )


@theorem
def a_symmetric_self_return_edge_exists():
    """(E*) o5: a safe S-symmetric orbit, parabolic at +inf, with Z fixed by S_*.

    Open, not refuted.
    """
    return sorry(
        "OPEN: o5 condition (E*), the existence of a matched symmetric orbit for some data"
    )


@theorem
def the_sign_test_of_note_143_section_7():
    """(F*) o5: F takes positive values near psi0, so note 143 section 7's sign test holds."""
    return sorry(
        "OPEN: o5 condition (F*), the one-sided sign test of note 143 section 7 for the cycle"
    )


@theorem
def the_saturated_passage_certificate_HN2():
    """HN2 of r2-g8-o-close-encounter-transitions: one certificate over a phase circle.

    Its section 7 shows HN2 is false for any Q that contains a colliding orbit, and it may be
    unsatisfiable for deep encounters. It is stated here as the open input it is. It is a SAFETY
    obligation (gaps > d on the compact passage), not a peak-divergence (O2) obligation.
    """
    return sorry(
        "OPEN, and FALSE for a Q holding a colliding orbit: the phase-saturated compact-passage"
        " certificate HN2 (r2-g8-o-close-encounter-transitions section 7)"
    )


@theorem
def a_symmetric_passage_exists():
    """(E-sym) transversality section 5: an R-symmetric passage from Z_in, all gaps >= d.

    Open.
    """
    return sorry("OPEN: E-sym, a symmetric homoclinic passage for the real flow at positive masses")


@theorem
def the_closure_of_the_passage_map_HN3():
    """HN3: the exit state is in N again, so the rule holds for every trip.

    It is the return-map closure F(N) in N, the membership-propagation (same pair, one common
    constant) that LEAF_B calls M1, on the O-side rule set. Needed for O1 ("every chosen
    excursion returns safely"), not for O2 (peak divergence). See the note, section 5.
    """
    return sorry(
        "OPEN: HN3 / the closure F(N) in N of the finite cycle rule; the invariant-set induction"
    )


# --- the node-O goal -----------------------------------------------------------------------


@theorem
def node_o_assembly_sound():
    """(N1) to (N5) => kind O: the PURE arithmetic core, no checker.

    This is finite-cycle-rule Theorem 1 (semantic): a rule with lam > 1 gives M_k >= lam^k M_0 ->
    infinity (peaks), the trip times add to infinity (no Zeno), and by o1 (D and R share the
    limsup) the orbit is case (W) = kind 3 of the general theorem. The arithmetic core re-checked
    here: a route to (N3) (binding_contraction_forces_peak_growth), the Bernoulli crossing of any
    bound, the T0 floor, and the divergent trip sum. CS is NOT used by the implication; it is the
    certification step, node_o_certification.
    """
    return (
        binding_contraction_forces_peak_growth()
        and the_peak_lower_bound_after_k_trips()
        and any_ratio_above_one_crosses_any_bound()
        and a_small_T0_forces_a_bounded_number_of_trips()
        and the_trip_times_diverge()
    )


@theorem
def node_o_certification():
    """The separate certification step: a finite certificate implies (N1) to (N5) for real states.

    This is CS (leaves a6, a7). It is needed to RUN a rule, not to draw kind O from one. The
    earlier version of this leaf folded it into the soundness theorem; that is corrected here.
    """
    return the_checker_is_sound_CS()


@theorem
def node_o_completeness_open():
    """The other half of node O: every rational kind-O start has a certificate. Open.

    C3 adds that a finite-cycle-rule certificate forces geometric peak growth, which is strictly
    an extra demand on top of kind O.
    """
    return existence_of_a_rule_set_N_for_a_kind_O_start()


@theorem
def node_o_closed():
    """Node O closes iff soundness, certification and completeness all hold.

    Soundness (node_o_assembly_sound) is shown modulo note_41_visit_bounds; certification (CS) and
    completeness are open. So the node is not closed.
    """
    return node_o_assembly_sound() and node_o_certification() and node_o_completeness_open()
