"""Leaf B proof tree: P and O, and their parts.

One theorem per node of LEAF_B.md (named `node_<id>`), built only from its children, and
one theorem per leaf (named `leaf_<id>`). A leaf either calls the theorems of its program
in `three_bodies/leaves/`, so that the program's own named `sorry`s show in `--sorries`, or
returns one `sorry` that names the open step. No node holds a `sorry` of its own.

Joined by reading, and checked by no program:

- the join of each node from its children, given in that node's docstring;
- that the theorems a leaf calls state what its node takes from that leaf.

`uv run python three_bodies/tree/frontier.py` prints the open leaves under each node.
"""

from totum import *

_b4_p_parabolic_asaacs = use("../leaves/b4-p-parabolic-a5-section-admissibility-and-critical-shot")
_p1_zero_speed_igz = use("../leaves/p1-zero-speed-iff-gap-zero")
_p1_certified_prefix = use("../leaves/p1-certified-prefix")
_p1_certified_prefix_ct = use("../leaves/p1-certified-prefix-crossing-time")
_b4_p_parabolic_bcse = use("../leaves/b4-p-parabolic-b2-computable-separation-equivalence")
_p2_equality_is_sm = use("../leaves/p2-equality-is-stable-manifold")
_b4_p_parabolic_albecr = use("../leaves/b4-p-parabolic-a7-limit-binary-exists-corrected-rate")
_p3_limit_binary_exists = use("../leaves/p3-limit-binary-exists")
_p3_strict_limit_c = use("../leaves/p3-strict-limit-clearance")
_b4_o_oscillatory_ars = use("../leaves/b4-o-oscillatory-a1-rational-start")
_o3_sitnikov_prototype_m = use("../leaves/o3-sitnikov-prototype-model")
_b4_o_oscillatory_apd = use("../leaves/b4-o-oscillatory-a5-peak-divergence")
_o4_derivative_or_stc = use("../leaves/o4-derivative-or-sign-test-checkable")
_o6_peaks_diverge_ac = use("../leaves/o6-peaks-diverge-along-cycle")
_b4_o_oscillatory_bgp = use("../leaves/b4-o-oscillatory-b8-gate-pairchange")


@theorem
def leaf_b4_p_parabolic_a5_section_admissibility_and_critical_shot():
    """b4-p-parabolic-a5: section admissibility and the critical shot (escalation).

    Leaf of P1, section admissibility and the critical shot. Proof:
    [b4-p-parabolic-a5-section-admissibility-and-critical-shot.md](../leaves/b4-p-parabolic-a5-section-admissibility-and-critical-shot.md).
    Its program lists no `sorry`; this calls `the_tidal_radial_condition_is_met_above_its_cube`.
    What it leaves open is in its .md, as joins by reading or as a sibling open leaf.

    Joined by reading: that the called theorems state what P1 takes from this leaf.
    """
    return _b4_p_parabolic_asaacs.the_tidal_radial_condition_is_met_above_its_cube()


@theorem
def leaf_b4_p_parabolic_a5_section_admissibility_and_critical_shot_hs_ht_hu():
    """b4-p-parabolic-a5-section-admissibility-and-critical-shot, open: the estimates HS (the
    spin-loss rate, collision-freeness of the family), HT (the transport bound) and HU (the
    uniform tidal estimate), which are hand estimates of notes 15 and 16 under review.

    Leaf of P1. Source:
    [b4-p-parabolic-a5-section-admissibility-and-critical-shot.md](../leaves/b4-p-parabolic-a5-section-admissibility-and-critical-shot.md).
    It returns one `sorry` that names the open step in full. To close it, prove it here or in a
    leaf program and call that instead. To split it, make this a node that calls new leaves.
    """
    return sorry(
        "b4-p-parabolic-a5-section-admissibility-and-critical-shot: the estimates HS (the "
        "spin-loss rate, collision-freeness of the family), HT (the transport bound) and HU "
        "(the uniform tidal estimate), which are hand estimates of notes 15 and 16 under "
        "review; r13 is reduced to HS, r12 to HT, r14 to HU"
    )


@theorem
def leaf_p1_zero_speed_iff_gap_zero():
    """P1: zero speed escape iff a crossing has gap zero.

    Leaf of P1. Proof: [p1-zero-speed-iff-gap-zero.md](../leaves/p1-zero-speed-iff-gap-zero.md).
    This calls `p1_zero_speed_iff_gap_zero` of its program, which together rest on all 1 named
    `sorry`s that the program lists.

    Joined by reading: that the called theorems state what P1 takes from this leaf.
    """
    return _p1_zero_speed_igz.p1_zero_speed_iff_gap_zero()


@theorem
def leaf_p1_certified_prefix():
    """P1 certified prefix: a verified enclosure of a finite stretch of orbit.

    Leaf of P1. Proof: [p1-certified-prefix.md](../leaves/p1-certified-prefix.md). This calls
    `validated_step_existence_and_inclusion`, `enclosure_width_tends_to_zero_as_precision_grows`,
    `spatial_kustaanheimo_stiefel_identities` of its program, which together rest on the 2 named
    `sorry`s that the program lists (the KS identities are now shown), and
    `interval_newton_isolates_the_crossing_time` of p1-certified-prefix-crossing-time. Since
    2026-12-17 that step is no longer a `sorry`: it calls section 3 of
    b4-f-foundations-validated-tracking, so it rests on J2, J4 and J5 there, which F1 already
    lists. It sits in its own program because validated-tracking uses p1-certified-prefix.

    Joined by reading: that the called theorems state what P1 takes from this leaf.
    """
    return (
        _p1_certified_prefix.validated_step_existence_and_inclusion()
        and _p1_certified_prefix.enclosure_width_tends_to_zero_as_precision_grows()
        and _p1_certified_prefix.spatial_kustaanheimo_stiefel_identities()
        and _p1_certified_prefix_ct.interval_newton_isolates_the_crossing_time()
    )


@theorem
def node_p1():
    """P1. Locate the last outward leg.

    Claim: For a candidate rational start, find an outward crossing whose entire past since
    launch is certified and for which P2 and P3 can be checked.

    Children: b4-p-parabolic-a5-section-admissibility-and-critical-shot,
    b4-p-parabolic-a5-section-admissibility-and-critical-shot (open), p1-zero-speed-iff-gap-zero,
    p1-certified-prefix.

    Joined by reading (a hand step, checked by no program): that the section admissibility, the
    critical shot and the certified prefix give P1 (LEAF_B.md, row P1).
    """
    return (
        leaf_b4_p_parabolic_a5_section_admissibility_and_critical_shot()
        and leaf_b4_p_parabolic_a5_section_admissibility_and_critical_shot_hs_ht_hu()
        and leaf_p1_zero_speed_iff_gap_zero()
        and leaf_p1_certified_prefix()
    )


@theorem
def leaf_b4_p_parabolic_b2_computable_separation_equivalence():
    """b4-p-parabolic-b2. Equality is decidable iff a computable separation exists.

    Leaf of P2, equality is decidable iff a computable separation exists. Proof:
    [b4-p-parabolic-b2-computable-separation-equivalence.md](../leaves/b4-p-parabolic-b2-computable-separation-equivalence.md).
    This calls `the_global_version_needs_j6_and_a7` of its program, which together rest on all 3
    named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what P2 takes from this leaf.
    """
    return _b4_p_parabolic_bcse.the_global_version_needs_j6_and_a7()


@theorem
def leaf_p2_equality_is_stable_manifold():
    """P2. Equality at the threshold is the zero of a C^1 function on the section.

    Leaf of P2. Proof:
    [p2-equality-is-stable-manifold.md](../leaves/p2-equality-is-stable-manifold.md). This calls
    `the_critical_speed_is_real_analytic_in_all_data`,
    `a_returning_crossing_can_later_escape_parabolically` of its program, which together rest on
    all 2 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what P2 takes from this leaf.
    """
    return (
        _p2_equality_is_sm.the_critical_speed_is_real_analytic_in_all_data()
        and _p2_equality_is_sm.a_returning_crossing_can_later_escape_parabolically()
    )


@theorem
def node_p2():
    """P2. Certify equality at the escape threshold.

    Claim: For the actual crossing state, usually known only by approximation, prove that the
    radial speed equals the critical value, or give another proof of departure with speed tending
    to zero. Narrow brackets do not prove equality.

    Children: b4-p-parabolic-b2-computable-separation-equivalence,
    p2-equality-is-stable-manifold.

    Joined by reading (a hand step, checked by no program): that a computable separation, if it
    exists, decides equality (LEAF_B.md, row P2; CORE-c3-p2.md).
    """
    return (
        leaf_b4_p_parabolic_b2_computable_separation_equivalence()
        and leaf_p2_equality_is_stable_manifold()
    )


@theorem
def leaf_b4_p_parabolic_a7_limit_binary_exists_corrected_rate():
    """b4-p-parabolic-a7: the P3 limit binary and its exact rates.

    Leaf of P3, the P3 limit binary. Proof:
    [b4-p-parabolic-a7-limit-binary-exists-corrected-rate.md](../leaves/b4-p-parabolic-a7-limit-binary-exists-corrected-rate.md).
    Its program lists no `sorry`; this calls
    `the_phase_condition_is_one_real_equation_in_the_limit_elements`. What it leaves open is in
    its .md, as joins by reading or as a sibling open leaf.

    Joined by reading: that the called theorems state what P3 takes from this leaf.
    """
    return _b4_p_parabolic_albecr.the_phase_condition_is_one_real_equation_in_the_limit_elements()


@theorem
def leaf_b4_p_parabolic_a7_limit_binary_exists_corrected_rate_h_phase():
    """b4-p-parabolic-a7-limit-binary-exists-corrected-rate, open: H_phase, the phase condition of
    the note-132 route, which the equality does not imply.

    Leaf of P3. Source:
    [b4-p-parabolic-a7-limit-binary-exists-corrected-rate.md](../leaves/b4-p-parabolic-a7-limit-binary-exists-corrected-rate.md).
    It returns one `sorry` that names the open step in full. To close it, prove it here or in a
    leaf program and call that instead. To split it, make this a node that calls new leaves.
    """
    return sorry(
        "b4-p-parabolic-a7-limit-binary-exists-corrected-rate: H_phase, the phase condition of "
        "the note-132 route, which the equality does not imply"
    )


@theorem
def leaf_p3_limit_binary_exists():
    """P3a: a zero-speed escape has a limiting binary.

    Leaf of P3. Proof: [p3-limit-binary-exists.md](../leaves/p3-limit-binary-exists.md). This
    calls `p3_limit_binary_exists` of its program, which together rest on all 1 named `sorry`s
    that the program lists.

    Joined by reading: that the called theorems state what P3 takes from this leaf.
    """
    return _p3_limit_binary_exists.p3_limit_binary_exists()


@theorem
def leaf_p3_strict_limit_clearance():
    """P3 strict limit clearance: the floor on the tail when rho_inf > d.

    Leaf of P3. Proof: [p3-strict-limit-clearance.md](../leaves/p3-strict-limit-clearance.md).
    This calls `the_osculating_elements_converge_with_explicit_rate`,
    `the_far_body_stays_beyond_S0_after_the_crossing`,
    `the_vector_triangle_inequality_for_the_far_gap`,
    `the_finite_interval_from_the_crossing_to_the_tail_time` of its program, which together rest
    on the 3 named `sorry`s that the program lists (the triangle inequality is now shown; since
    2026-12-17 the far-body step is a call to part (a) of p1-zero-speed-iff-gap-zero, so one of the
    three is that program's, a step of P1).

    Joined by reading: that the called theorems state what P3 takes from this leaf.
    """
    return (
        _p3_strict_limit_c.the_osculating_elements_converge_with_explicit_rate()
        and _p3_strict_limit_c.the_far_body_stays_beyond_S0_after_the_crossing()
        and _p3_strict_limit_c.the_vector_triangle_inequality_for_the_far_gap()
        and _p3_strict_limit_c.the_finite_interval_from_the_crossing_to_the_tail_time()
    )


@theorem
def node_p3():
    """P3. Certify future clearance of the remaining binary.

    Claim: For that departure, verify the floor on the whole tail, including equality at the
    limiting periapse.

    Children: b4-p-parabolic-a7-limit-binary-exists-corrected-rate,
    b4-p-parabolic-a7-limit-binary-exists-corrected-rate (open), p3-limit-binary-exists,
    p3-strict-limit-clearance.

    Joined by reading (a hand step, checked by no program): that the limit binary and its rates,
    with the strict limit clearance, give the floor on the tail; the departure hypotheses H1 to
    H5 of the limit-binary leaf are P1 and P2's obligations (LEAF_B.md, row P3).
    """
    return (
        leaf_b4_p_parabolic_a7_limit_binary_exists_corrected_rate()
        and leaf_b4_p_parabolic_a7_limit_binary_exists_corrected_rate_h_phase()
        and leaf_p3_limit_binary_exists()
        and leaf_p3_strict_limit_clearance()
    )


@theorem
def node_p():
    """P. Recognize a final zero-speed escape.

    Claim: For a start of kind P, certify that one body leaves with speed tending to zero and the
    other two never come within d.

    Children: P1, P2, P3.

    Joined by reading (a hand step, checked by no program): that P1 finds the last outward leg,
    P2 certifies that it is exactly at the escape threshold, and P3 certifies the clearance of
    the binary that remains (LEAF_B.md, 'P, O and termination').
    """
    return node_p1() and node_p2() and node_p3()


@theorem
def leaf_b4_o_oscillatory_a1_rational_start():
    """b4-o-oscillatory-a1-rational-start: the exact rational start, and why its shape cannot yield
    one.

    Leaf of O1, the exact rational start. Proof:
    [b4-o-oscillatory-a1-rational-start.md](../leaves/b4-o-oscillatory-a1-rational-start.md).
    This calls `nonzero_integer_is_at_least_one`, `the_rational_start_arithmetic` of its program,
    which together rest on the 3 named `sorry`s that the program lists: its own Gauss descent,
    and (since 2026-12-18, calls instead of copies) `integer_of_size_below_one_is_zero` of
    h42-area-density-and-crossing, a step of node H, and `three_is_not_a_sum_of_two_squares` of
    f3-no-rational-lagrange-cp, a step of node F3.

    Joined by reading: that the called theorems state what O1 takes from this leaf.
    """
    return (
        _b4_o_oscillatory_ars.nonzero_integer_is_at_least_one()
        and _b4_o_oscillatory_ars.the_rational_start_arithmetic()
    )


@theorem
def leaf_o3_sitnikov_prototype_model():
    """o3: the Sitnikov prototype for node O1/O2/O3.

    Leaf of O1. Proof:
    [o3-sitnikov-prototype-model.md](../leaves/o3-sitnikov-prototype-model.md). This calls
    `parabolic_infinity_manifolds`, `melnikov_simple_zeros`, `sitnikov_shift` of its program,
    which together rest on all 3 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what O1 takes from this leaf.
    """
    return (
        _o3_sitnikov_prototype_m.parabolic_infinity_manifolds()
        and _o3_sitnikov_prototype_m.melnikov_simple_zeros()
        and _o3_sitnikov_prototype_m.sitnikov_shift()
    )


@theorem
def node_o1():
    """O1. Certify infinitely many returns of this orbit.

    Claim: For an exact start and a proposed infinite itinerary, every chosen excursion returns
    safely and the intervening times tend to infinity.

    Children: b4-o-oscillatory-a1-rational-start, o3-sitnikov-prototype-model.

    Joined by reading (a hand step, checked by no program): that the rational start and the
    Sitnikov prototype give O1 (LEAF_B.md, row O1). The hand-proved leaf
    o1-rational-peak-obstruction has no program.
    """
    return leaf_b4_o_oscillatory_a1_rational_start() and leaf_o3_sitnikov_prototype_model()


@theorem
def leaf_b4_o_oscillatory_a5_peak_divergence():
    """b4-o-oscillatory-a5-peak-divergence: the binding at a peak, the tidal-work identity for its
    contraction, and the computable divergent peak sequence.

    Leaf of O2, peak divergence. Proof:
    [b4-o-oscillatory-a5-peak-divergence.md](../leaves/b4-o-oscillatory-a5-peak-divergence.md).
    This calls `the_cycle_contracts_the_binding`, `the_actual_rational_start_is_admitted`,
    `the_note_143_hypotheses_hold` of its program, which together rest on all 3 named `sorry`s
    that the program lists.

    Joined by reading: that the called theorems state what O2 takes from this leaf.
    """
    return (
        _b4_o_oscillatory_apd.the_cycle_contracts_the_binding()
        and _b4_o_oscillatory_apd.the_actual_rational_start_is_admitted()
        and _b4_o_oscillatory_apd.the_note_143_hypotheses_hold()
    )


@theorem
def leaf_o4_derivative_or_sign_test_checkable():
    """o4: the derivative or sign test of note 143 is a finite check.

    Leaf of O2. Proof:
    [o4-derivative-or-sign-test-checkable.md](../leaves/o4-derivative-or-sign-test-checkable.md).
    This calls `the_flow_tube_and_variational_enclosure_are_sound`,
    `the_binding_covector_box_is_certified`, `the_duality_in_dimension_n_is_note_143_section_2`
    of its program, which together rest on all 3 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what O2 takes from this leaf.
    """
    return (
        _o4_derivative_or_stc.the_flow_tube_and_variational_enclosure_are_sound()
        and _o4_derivative_or_stc.the_binding_covector_box_is_certified()
        and _o4_derivative_or_stc.the_duality_in_dimension_n_is_note_143_section_2()
    )


@theorem
def leaf_o6_peaks_diverge_along_cycle():
    """O6 leaf: the peak of a trip is fixed by its binding.

    Leaf of O2. Proof:
    [o6-peaks-diverge-along-cycle.md](../leaves/o6-peaks-diverge-along-cycle.md). This calls
    `binding_at_the_peak`, `visit_hypotheses` of its program, which together rest on all 1 named
    `sorry`s that the program lists.

    Joined by reading: that the called theorems state what O2 takes from this leaf.
    """
    return _o6_peaks_diverge_ac.binding_at_the_peak() and _o6_peaks_diverge_ac.visit_hypotheses()


@theorem
def node_o2():
    """O2. Certify that a subsequence of their peaks diverges.

    Claim: For the returns of O1, for every bound some return peak exceeds it.

    Children: b4-o-oscillatory-a5-peak-divergence, o4-derivative-or-sign-test-checkable,
    o6-peaks-diverge-along-cycle.

    Joined by reading (a hand step, checked by no program): that the peak divergence and the sign
    test give O2 (LEAF_B.md, row O2). The hand-proved leaf o2-visit-peak-time-lower-bound has no
    program.
    """
    return (
        leaf_b4_o_oscillatory_a5_peak_divergence()
        and leaf_o4_derivative_or_sign_test_checkable()
        and leaf_o6_peaks_diverge_along_cycle()
    )


@theorem
def leaf_b4_o_oscillatory_b8_gate_pairchange():
    """b4-o-oscillatory-b8-gate-pairchange: the gate, pair changes, and the next-launch pair.

    Leaf of O3, the gate and pair changes. Proof:
    [b4-o-oscillatory-b8-gate-pairchange.md](../leaves/b4-o-oscillatory-b8-gate-pairchange.md).
    This calls `b4_o_oscillatory_b8_gate_pairchange_assembly` of its program, which together rest
    on all 1 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what O3 takes from this leaf.
    """
    return _b4_o_oscillatory_bgp.b4_o_oscillatory_b8_gate_pairchange_assembly()


@theorem
def node_o3():
    """O3. Verify the transitions through close encounters.

    Claim: For the proposed passage rule of O1, validate all compact transitions, including
    changes of pair, and identify the prescribed rational start.

    Children: b4-o-oscillatory-b8-gate-pairchange.

    Joined by reading (a hand step, checked by no program): that the gate and the pair changes
    are all the transitions (LEAF_B.md, row O3).
    """
    return leaf_b4_o_oscillatory_b8_gate_pairchange()


@theorem
def node_o():
    """O. Recognize arbitrarily large returns.

    Claim: For a start of kind O, certify infinitely many safe returns whose peaks are unbounded.

    Children: O1, O2, O3.

    Joined by reading (a hand step, checked by no program): that O1 to O3 together certify an
    oscillatory orbit (LEAF_B.md, 'P, O and termination').
    """
    return node_o1() and node_o2() and node_o3()
