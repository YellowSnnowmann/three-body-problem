"""Leaf B proof tree: B and its parts A, S, S1, S2 and R.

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

_node_m = use("node_m")
_a1_sqrt_independence = use("../leaves/a1-sqrt-independence")
_a2_radical_sign_sound = use("../leaves/a2-radical-sign-sound")
_a3_multiquad_reduction = use("../leaves/a3-multiquad-reduction")
_a4_sign_tower = use("../leaves/a4-sign-tower")
_a5_kepler_state_table = use("../leaves/a5-kepler-state-table")
_a6_parametric_family_qe = use("../leaves/a6-parametric-family-qe")
_a7_section_propagation = use("../leaves/a7-section-propagation")
_b4_a_admission_ap = use("../leaves/b4-a-admission-assembled-predicate")
_s1_far_gaps_api = use("../leaves/s1-far-gaps-and-pair-identity")
_s1_tidal_force_apbg = use("../leaves/s1-tidal-force-and-potential-bounds-general")
_s1_spin_and_edwe = use("../leaves/s1-spin-and-energy-drift-whole-excursion")
_s1_averaging_remainder_mr = use("../leaves/s1-averaging-remainder-many-revolutions")
_s1_escape_and_reh = use("../leaves/s1-escape-and-return-endpoint-hypotheses")
_s1_compact_launch_siv = use("../leaves/s1-compact-launch-set-interval-validation")
_s1_degenerate_torque_ahe = use("../leaves/s1-degenerate-torque-and-high-eccentricity")
_b4_s1_excursions_pa = use("../leaves/b4-s1-excursions-parent-assembly")
_s2_jacobi_change_map = use("../leaves/s2-jacobi-change-map")
_s2_hysteresis_dwell_time = use("../leaves/s2-hysteresis-dwell-time")
_s2_validated_segment_f = use("../leaves/s2-validated-segment-floor")
_s2_exit_margin_lipschitz = use("../leaves/s2-exit-margin-lipschitz")
_s2_compact_spin_b = use("../leaves/s2-compact-spin-bootstrap")
_s2_switch_gate_al = use("../leaves/s2-switch-gate-all-levels")
_s2_switch_certificate_c = use("../leaves/s2-switch-certificate-carry")
_s2_compact_tail_ol = use("../leaves/s2-compact-tail-omega-limit")
_s2_tail_sufficient_i = use("../leaves/s2-tail-sufficient-invariant")
_b4_s2_tail_batsapa = use("../leaves/b4-s2-tail-b4-analytic-total-s2-and-parent-assembly")
_r1_parabolic_asymptotics = use("../leaves/r1-parabolic-asymptotics")
_r3_grid_approximation = use("../leaves/r3-grid-approximation")
_r6_forced_eccentricity = use("../leaves/r6-forced-eccentricity")
_r7_soft_exclusion_i = use("../leaves/r7-soft-exclusion-impossible")
_b4_r_return_cowtw = use("../leaves/b4-r-return-certificate-obstructions-w-torus-wall")
_b4_r_return_sprc = use("../leaves/b4-r-return-statement-p-radial-circular")
_b4_r_return_cls = use("../leaves/b4-r-return-circular-limit-sorries")
_b4_r_return_bf = use("../leaves/b4-r-return-boundary-families")


@theorem
def leaf_a1_sqrt_independence():
    """a1: square roots of positive rationals are independent.

    Leaf of A. Proof: [a1-sqrt-independence.md](../leaves/a1-sqrt-independence.md). This calls
    `sqrt_independence` of its program, which together rest on all 1 named `sorry`s that the
    program lists.

    Joined by reading: that the called theorems state what A takes from this leaf.
    """
    return _a1_sqrt_independence.sqrt_independence()


@theorem
def leaf_a2_radical_sign_sound():
    """A2: `radical_sign` is sound.

    Leaf of A. Proof: [a2-radical-sign-sound.md](../leaves/a2-radical-sign-sound.md). This calls
    `a_nonzero_sum_halts_and_zero_returns_zero` of its program, which has no named `sorry` of
    its own since 2026-12-17: Lemma a1 is a1's `sqrt_independence` (its one sorry), and the
    termination that rests on it is checked.

    Joined by reading: that the called theorems state what A takes from this leaf, and the
    program's J3 (a1's statement and zero test are a2's Lemma a1).
    """
    return _a2_radical_sign_sound.a_nonzero_sum_halts_and_zero_returns_zero()


@theorem
def leaf_a3_multiquad_reduction():
    """a3: polynomials in inverse pair distances are exact elements of K.

    Leaf of A. Proof: [a3-multiquad-reduction.md](../leaves/a3-multiquad-reduction.md). This
    calls `every_polynomial_in_inverse_distances_lies_in_the_span`,
    `the_d_form_product_is_a_ring_product_for_every_class_set`,
    `sqrt_independence_needed_for_zero_test` of its program, which together rest on the 2
    named `sorry`s of the program and, since 2026-12-17, on a1's `sqrt_independence`: the third
    was a copy of it.

    Joined by reading: that the called theorems state what A takes from this leaf, and the
    program's J1 (a1's claim is the zero test of the d-form).
    """
    return (
        _a3_multiquad_reduction.every_polynomial_in_inverse_distances_lies_in_the_span()
        and _a3_multiquad_reduction.the_d_form_product_is_a_ring_product_for_every_class_set()
        and _a3_multiquad_reduction.sqrt_independence_needed_for_zero_test()
    )


@theorem
def leaf_a4_sign_tower():
    """a4-sign-tower: exact sign and zero test for nested square roots.

    Leaf of A. Proof: [a4-sign-tower.md](../leaves/a4-sign-tower.md). This calls
    `the_decision_is_correct_for_every_tower` of its program, which together rest on all 1 named
    `sorry`s that the program lists.

    Joined by reading: that the called theorems state what A takes from this leaf.
    """
    return _a4_sign_tower.the_decision_is_correct_for_every_tower()


@theorem
def leaf_a5_kepler_state_table():
    """a5: the Kepler state table at t = 0.

    Leaf of A. Proof: [a5-kepler-state-table.md](../leaves/a5-kepler-state-table.md). This calls
    `the_critical_speed_is_not_in_the_table` of its program, which together rest on all 1 named
    `sorry`s that the program lists.

    Joined by reading: that the called theorems state what A takes from this leaf.
    """
    return _a5_kepler_state_table.the_critical_speed_is_not_in_the_table()


@theorem
def leaf_a6_parametric_family_qe():
    """a6: membership in a parametric semialgebraic family is decidable.

    Leaf of A. Proof: [a6-parametric-family-qe.md](../leaves/a6-parametric-family-qe.md). This
    calls `tarski_seidenberg` of its program, which together rest on all 1 named `sorry`s that
    the program lists.

    Joined by reading: that the called theorems state what A takes from this leaf.
    """
    return _a6_parametric_family_qe.tarski_seidenberg()


@theorem
def leaf_a7_section_propagation():
    """a7: from the start to the section point.

    Leaf of A. Proof: [a7-section-propagation.md](../leaves/a7-section-propagation.md). This
    calls `validated_enclosure_converges`, `transversal_first_crossing_enclosure`,
    `boundary_equality_for_transcendental_images` of its program. Since 2026-12-17 the program
    has 2 named `sorry`s of its own, the certified bracket of a crossing and H-bd: the
    convergence is the (E) half of b4-f-foundations-validated-tracking, and interval Newton is
    its section 3, so the other steps that `--sorries` lists are that program's J1 to J5.

    Joined by reading: that the called theorems state what A takes from this leaf, and the
    program's J5 to J7 (validated-tracking states these steps).
    """
    return (
        _a7_section_propagation.validated_enclosure_converges()
        and _a7_section_propagation.transversal_first_crossing_enclosure()
        and _a7_section_propagation.boundary_equality_for_transcendental_images()
    )


@theorem
def leaf_b4_a_admission_assembled_predicate():
    """b4-a-admission-assembled-predicate: the node-A predicate, assembled over a1-a7.

    Leaf of A, the node-A predicate, assembled. Proof:
    [b4-a-admission-assembled-predicate.md](../leaves/b4-a-admission-assembled-predicate.md).
    This calls `the_open_disjuncts_are_named`,
    `the_component_stack_sorries_are_inherited_not_hidden` of its program, which together rest on
    the 4 named `sorry`s of the program and, since 2026-12-17, on the sorries of a1, a4 and a6
    that it had copied: it now calls `sqrt_independence`, `the_decision_is_correct_for_every_tower`
    and `tarski_seidenberg`. Since 2026-12-18 it also calls a5's
    `the_critical_speed_is_not_in_the_table` (a5*) and, for the Tail disjunct, the NB floor and
    statement P of b4-s2-tail-b4-analytic-total-s2-and-parent-assembly and the open core of
    m0-tail-spin-floor.

    Joined by reading: that the called theorems state what A takes from this leaf, and the
    program's J5 and J6 (the called theorems state the steps that were copies).
    """
    return (
        _b4_a_admission_ap.the_open_disjuncts_are_named()
        and _b4_a_admission_ap.the_component_stack_sorries_are_inherited_not_hidden()
    )


@theorem
def node_a():
    """A. Verify the initial state meets the certificate.

    Claim: For an exact input and a specified family or invariant set, decide membership with its
    actual hypotheses. This starts the induction; it does not prove that a suitable set exists.

    Children: a1-sqrt-independence, a2-radical-sign-sound, a3-multiquad-reduction, a4-sign-tower,
    a5-kepler-state-table, a6-parametric-family-qe, a7-section-propagation,
    b4-a-admission-assembled-predicate.

    Joined by reading (a hand step, checked by no program): that the assembled predicate is the
    conjunction of a1 to a7, and that it is the membership test that S, R and M read
    (b4-a-admission-assembled-predicate.md).
    """
    return (
        leaf_a1_sqrt_independence()
        and leaf_a2_radical_sign_sound()
        and leaf_a3_multiquad_reduction()
        and leaf_a4_sign_tower()
        and leaf_a5_kepler_state_table()
        and leaf_a6_parametric_family_qe()
        and leaf_a7_section_propagation()
        and leaf_b4_a_admission_assembled_predicate()
    )


@theorem
def leaf_s1_far_gaps_and_pair_identity():
    """S1 leaf: far gaps and the osculating pair threshold.

    Leaf of S1. Proof:
    [s1-far-gaps-and-pair-identity.md](../leaves/s1-far-gaps-and-pair-identity.md). Its program
    lists no `sorry`; this calls `strict_counterexample`. What it leaves open is in its .md, as
    joins by reading or as a sibling open leaf.

    Joined by reading: that the called theorems state what S1 takes from this leaf.
    """
    return _s1_far_gaps_api.strict_counterexample()


@theorem
def leaf_s1_tidal_force_and_potential_bounds_general():
    """s1: tidal force and potential bounds, for all masses.

    Leaf of S1. Proof:
    [s1-tidal-force-and-potential-bounds-general.md](../leaves/s1-tidal-force-and-potential-bounds-general.md).
    This calls `taylor_remainder_and_segment_steps` of its program, which together rest on all 2
    named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what S1 takes from this leaf.
    """
    return _s1_tidal_force_apbg.taylor_remainder_and_segment_steps()


@theorem
def leaf_s1_spin_and_energy_drift_whole_excursion():
    """Leaf s1-spin-and-energy-drift-whole-excursion: energy and spin over a whole excursion.

    Leaf of S1. Proof:
    [s1-spin-and-energy-drift-whole-excursion.md](../leaves/s1-spin-and-energy-drift-whole-excursion.md).
    This calls `averaging_remainder_note_87_section_3`, `quartic_equals_true_integral` of its
    program, which together rest on all 2 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what S1 takes from this leaf.
    """
    return (
        _s1_spin_and_edwe.averaging_remainder_note_87_section_3()
        and _s1_spin_and_edwe.quartic_equals_true_integral()
    )


@theorem
def leaf_s1_averaging_remainder_many_revolutions():
    """s1: the averaging remainder over many inner revolutions.

    Leaf of S1. Proof:
    [s1-averaging-remainder-many-revolutions.md](../leaves/s1-averaging-remainder-many-revolutions.md).
    This calls `analysis_steps`, `outer_arc_perturbation_join` of its program, which together
    rest on all 2 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what S1 takes from this leaf.
    """
    return (
        _s1_averaging_remainder_mr.analysis_steps()
        and _s1_averaging_remainder_mr.outer_arc_perturbation_join()
    )


@theorem
def leaf_s1_escape_and_return_endpoint_hypotheses():
    """s1-escape-and-return-endpoint-hypotheses.

    Leaf of S1. Proof:
    [s1-escape-and-return-endpoint-hypotheses.md](../leaves/s1-escape-and-return-endpoint-hypotheses.md).
    This calls `s1_hands_over_margin` of its program, which has no named `sorry` of its own:
    since 2026-12-17 its DR, `drift_over_excursion`, calls `dr_uniform_in_B` of
    b4-m1-margin-c1-drift-uniform-in-b, whose `calculus_segment_bounds` is now the step of
    s1-tidal-force-and-potential-bounds-general, so it rests on that leaf's 2 named `sorry`s.

    Joined by reading: that the called theorems state what S1 takes from this leaf, and the
    program's J-DR (c1's theorem is the DR of the hand-over, gamma = 3/2).
    """
    return _s1_escape_and_reh.s1_hands_over_margin()


@theorem
def leaf_s1_compact_launch_set_interval_validation():
    """S1 middle region: no interval integration is needed.

    Leaf of S1. Proof:
    [s1-compact-launch-set-interval-validation.md](../leaves/s1-compact-launch-set-interval-validation.md).
    This calls `launches_in_the_grazing_band` of its program, which together rest on all 1 named
    `sorry`s that the program lists.

    Joined by reading: that the called theorems state what S1 takes from this leaf.
    """
    return _s1_compact_launch_siv.launches_in_the_grazing_band()


@theorem
def leaf_s1_degenerate_torque_and_high_eccentricity():
    """Leaf s1-degenerate-torque-and-high-eccentricity: the grazing band and its next order.

    Leaf of S1. Proof:
    [s1-degenerate-torque-and-high-eccentricity.md](../leaves/s1-degenerate-torque-and-high-eccentricity.md).
    This calls `the_band_cannot_be_closed_by_any_finite_order_of_the_same_expansion`,
    `the_next_order_coefficient_of_J_at_S_to_the_minus_five_halves_with_a_remainder_of_order_S_to_the_minus_three`,
    `the_equality_J_equals_zero_for_exact_rational_data_is_decided` of its program, which
    together rest on all 3 named `sorry`s that the program lists. Since 2026-12-17 the first
    is split: the strict fall of J0 in d is shown, and the sorry keeps the continuity of
    min B_k in d and names the change of sign that its intermediate value step needs.

    Joined by reading: that the called theorems state what S1 takes from this leaf.
    """
    return (
        _s1_degenerate_torque_ahe.the_band_cannot_be_closed_by_any_finite_order_of_the_same_expansion()
        and _s1_degenerate_torque_ahe.the_next_order_coefficient_of_J_at_S_to_the_minus_five_halves_with_a_remainder_of_order_S_to_the_minus_three()  # noqa: E501
        and _s1_degenerate_torque_ahe.the_equality_J_equals_zero_for_exact_rational_data_is_decided()  # noqa: E501
    )


@theorem
def leaf_b4_s1_excursions_parent_assembly():
    """b4-s1-excursions-parent-assembly: the S1 parent theorem for one admitted launch.

    Leaf of S1, the S1 parent theorem for one admitted launch. Proof:
    [b4-s1-excursions-parent-assembly.md](../leaves/b4-s1-excursions-parent-assembly.md). This
    calls `admitted_launch_assembly`, which rests on no `sorry`: DR and the grazing band enter it
    as hypotheses, and are the next leaf. What else it leaves open is in its .md, as joins by
    reading.

    Joined by reading: that the called theorems state what S1 takes from this leaf.
    """
    return _b4_s1_excursions_pa.admitted_launch_assembly()


@theorem
def leaf_b4_s1_excursions_parent_assembly_assumed_inputs():
    """b4-s1-excursions-parent-assembly, open: DR, the one-excursion drift, uniform in the launch
    radius, and the grazing launch band outside the spin margin; both enter the assembly as
    assumptions.

    Leaf of S1. Source:
    [b4-s1-excursions-parent-assembly.md](../leaves/b4-s1-excursions-parent-assembly.md). This
    calls `the_drift_input_DR`, `the_grazing_band_input` of its program (until 2026-12-17 it
    returned one `sorry` for both). DR is `dr_uniform_in_B` of
    b4-m1-margin-c1-drift-uniform-in-b, a hand proof at exponent 3/2 with its scalar steps and
    its clock integral checked; its `calculus_segment_bounds` is, since 2026-12-17, the step of
    s1-tidal-force-and-potential-bounds-general, so DR rests on that leaf's 2 named `sorry`s
    (c1's J-tide). The band is the 1 named `sorry` of this leaf's program.

    Joined by reading: that the called theorems state what S1 takes from this leaf, and the
    program's J-DR (c1's theorem is the (DR) of the assembly).
    """
    return (
        _b4_s1_excursions_pa.the_drift_input_DR() and _b4_s1_excursions_pa.the_grazing_band_input()
    )


@theorem
def node_s1():
    """S1. Inner passages during an excursion.

    Claim: For an admitted exterior launch, keep all gaps at least d up to re-entry, or for the
    entire final leg. A spin value at one endpoint does not suffice.

    Children: s1-far-gaps-and-pair-identity, s1-tidal-force-and-potential-bounds-general,
    s1-spin-and-energy-drift-whole-excursion, s1-averaging-remainder-many-revolutions,
    s1-escape-and-return-endpoint-hypotheses, s1-compact-launch-set-interval-validation,
    s1-degenerate-torque-and-high-eccentricity, b4-s1-excursions-parent-assembly,
    b4-s1-excursions-parent-assembly (open).

    Joined by reading (a hand step, checked by no program): that the leaves cover every
    excursion: compact launch, grazing band, degenerate and high eccentricity, and the final leg
    (ASSEMBLY-BLOCKER-TABLE.md, row S1).
    """
    return (
        leaf_s1_far_gaps_and_pair_identity()
        and leaf_s1_tidal_force_and_potential_bounds_general()
        and leaf_s1_spin_and_energy_drift_whole_excursion()
        and leaf_s1_averaging_remainder_many_revolutions()
        and leaf_s1_escape_and_return_endpoint_hypotheses()
        and leaf_s1_compact_launch_set_interval_validation()
        and leaf_s1_degenerate_torque_and_high_eccentricity()
        and leaf_b4_s1_excursions_parent_assembly()
        and leaf_b4_s1_excursions_parent_assembly_assumed_inputs()
    )


@theorem
def leaf_s2_jacobi_change_map():
    """S2: the Jacobi change (i,j;k) to (i,k;j).

    Leaf of S2. Proof: [s2-jacobi-change-map.md](../leaves/s2-jacobi-change-map.md). Its program
    lists no `sorry`; this calls `the_frobenius_square_is_at_most_three`. What it leaves open is
    in its .md, as joins by reading or as a sibling open leaf.

    Joined by reading: that the called theorems state what S2 takes from this leaf.
    """
    return _s2_jacobi_change_map.the_frobenius_square_is_at_most_three()


@theorem
def leaf_s2_hysteresis_dwell_time():
    """S2 leaf: dwell time and finiteness for hysteresis changes of the far body.

    Leaf of S2. Proof: [s2-hysteresis-dwell-time.md](../leaves/s2-hysteresis-dwell-time.md). Its
    program lists no `sorry`; this calls `the_dwell_time_is_the_gap_change_over_twice_the_speed`.
    What it leaves open is in its .md, as joins by reading or as a sibling open leaf.

    Joined by reading: that the called theorems state what S2 takes from this leaf.
    """
    return _s2_hysteresis_dwell_time.the_dwell_time_is_the_gap_change_over_twice_the_speed()


@theorem
def leaf_s2_transversal_exit_section_repaired_claim():
    """s2-transversal-exit-section, open: a transversal exit section for every admitted segment,
    with the label jump of R at a switch handled (Claim A and Part B are wrong as written for a
    jump, by the adversarial check).

    Leaf of S2. Source:
    [s2-transversal-exit-section.md](../leaves/s2-transversal-exit-section.md). It returns one
    `sorry` that names the open step in full. To close it, prove it here or in a leaf program and
    call that instead. To split it, make this a node that calls new leaves.
    """
    return sorry(
        "s2-transversal-exit-section: a transversal exit section for every admitted segment, "
        "with the label jump of R at a switch handled (Claim A and Part B are wrong as written "
        "for a jump, by the adversarial check); no program exists for this leaf"
    )


@theorem
def leaf_s2_validated_segment_floor():
    """S2 lemma: validated segment floor.

    Leaf of S2. Proof: [s2-validated-segment-floor.md](../leaves/s2-validated-segment-floor.md).
    This calls `validated_enclosure_width_tends_to_zero`,
    `exit_time_enclosure_by_interval_newton`, `spatial_ks_equations_with_third_body` of its
    program, which has no named `sorry` of its own since 2026-12-17: the third, the spatial KS
    system with the third body, is shown, and the first two are a7-section-propagation's
    `validated_enclosure_converges` and `transversal_first_crossing_enclosure`. They rest on
    a7's certified bracket and on J1 to J5 of b4-f-foundations-validated-tracking.

    Joined by reading: that the called theorems state what S2 takes from this leaf, and the
    program's J-KS (physical time, the constraints at the start, the Jacobi form, p1's lift)
    and J-a7 (Parts D and E are a7's steps for this field and this crossing).
    """
    return (
        _s2_validated_segment_f.validated_enclosure_width_tends_to_zero()
        and _s2_validated_segment_f.exit_time_enclosure_by_interval_newton()
        and _s2_validated_segment_f.spatial_ks_equations_with_third_body()
    )


@theorem
def leaf_s2_exit_margin_lipschitz():
    """S2: the exit margin is Lipschitz on an enclosure.

    Leaf of S2. Proof: [s2-exit-margin-lipschitz.md](../leaves/s2-exit-margin-lipschitz.md). This
    calls `the_gradient_bound_and_the_mean_value_inequality` of its program, which together rest
    on all 1 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what S2 takes from this leaf.
    """
    return _s2_exit_margin_lipschitz.the_gradient_bound_and_the_mean_value_inequality()


@theorem
def leaf_s2_compact_spin_bootstrap():
    """Leaf S2: a spin bootstrap on a compact segment.

    Leaf of S2. Proof: [s2-compact-spin-bootstrap.md](../leaves/s2-compact-spin-bootstrap.md).
    This calls `the_whole_chain_for_all_three_pairs` of its program, which together rest on all 1
    named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what S2 takes from this leaf.
    """
    return _s2_compact_spin_b.the_whole_chain_for_all_three_pairs()


@theorem
def leaf_s2_switch_gate_all_levels():
    """S2 switch gate on all 195 levels.

    Leaf of S2. Proof: [s2-switch-gate-all-levels.md](../leaves/s2-switch-gate-all-levels.md).
    This calls `the_gate_does_not_control_a_transfer_beyond_the_band` of its program, which
    together rest on all 1 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what S2 takes from this leaf.
    """
    return _s2_switch_gate_al.the_gate_does_not_control_a_transfer_beyond_the_band()


@theorem
def leaf_s2_switch_certificate_carry():
    """S2: carrying a certificate across a change of binary.

    Leaf of S2. Proof:
    [s2-switch-certificate-carry.md](../leaves/s2-switch-certificate-carry.md). This calls
    `the_gate_itself_is_note_107`, `the_margin_across_a_compact_segment_with_switches` of its
    program, which together rest on the 1 named `sorry` that the program lists
    (`the_gate_itself_is_note_107` is shown for every state by `m2-note-107-gate`).

    Joined by reading: that the called theorems state what S2 takes from this leaf.
    """
    return (
        _s2_switch_certificate_c.the_gate_itself_is_note_107()
        and _s2_switch_certificate_c.the_margin_across_a_compact_segment_with_switches()
    )


@theorem
def leaf_s2_compact_tail_omega_limit():
    """S2 leaf: the infinite compact tail and its omega-limit set.

    Leaf of S2. Proof:
    [s2-compact-tail-omega-limit.md](../leaves/s2-compact-tail-omega-limit.md). This calls
    `tail_lemma_needs_compactness`, `regularised_space_facts`, `inertia_stays_away_from_zero` of
    its program, which together rest on all 3 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what S2 takes from this leaf.
    """
    return (
        _s2_compact_tail_ol.tail_lemma_needs_compactness()
        and _s2_compact_tail_ol.regularised_space_facts()
        and _s2_compact_tail_ol.inertia_stays_away_from_zero()
    )


@theorem
def leaf_s2_tail_sufficient_invariant():
    """s2-tail-sufficient-invariant: what a finite check of an invariant set can be.

    Leaf of S2. Proof:
    [s2-tail-sufficient-invariant.md](../leaves/s2-tail-sufficient-invariant.md). This calls
    `a_set_that_is_closed_forward_invariant_and_has_a_strict_barrier_is_invariant_both_ways`,
    `no_local_maximum_of_the_potential_on_the_shape_sphere`,
    `the_hill_component_of_any_start_reaches_a_vanishing_gap`,
    `no_strict_barrier_certifies_any_regular_start`, `a_rational_point_on_a_kam_torus`,
    `a_posteriori_kam_for_three_degrees_of_freedom`,
    `the_floored_set_has_empty_interior_in_every_level` of its program, which together rest on
    the 5 named `sorry`s of the program and, since 2026-12-18, on two of
    b4-r-return-certificate-obstructions-w-torus-wall (its three-angle a posteriori KAM step and
    its rational anchor), which the KAM and rational-point theorems now call.

    Joined by reading: that the called theorems state what S2 takes from this leaf, and the
    program's J6 and J7 (the torus-wall theorems state those two steps).
    """
    return (
        _s2_tail_sufficient_i.a_set_that_is_closed_forward_invariant_and_has_a_strict_barrier_is_invariant_both_ways()
        and _s2_tail_sufficient_i.no_local_maximum_of_the_potential_on_the_shape_sphere()
        and _s2_tail_sufficient_i.the_hill_component_of_any_start_reaches_a_vanishing_gap()
        and _s2_tail_sufficient_i.no_strict_barrier_certifies_any_regular_start()
        and _s2_tail_sufficient_i.a_rational_point_on_a_kam_torus()
        and _s2_tail_sufficient_i.a_posteriori_kam_for_three_degrees_of_freedom()
        and _s2_tail_sufficient_i.the_floored_set_has_empty_interior_in_every_level()
    )


@theorem
def leaf_b4_s2_tail_b4_analytic_total_s2_and_parent_assembly():
    """b4-s2-tail-b4: the total S2 decision procedure and its parent assembly.

    Leaf of S2, the S2 decision and its assembly. Proof:
    [b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.md](../leaves/b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.md).
    This calls `the_parent_implication_over_the_stated_premises` of its program, which together
    rest on the 7 named `sorry`s of the program and, since 2026-12-18, on what two of its steps
    call: the hit-or-escape step calls node F2's two leaves (f2-model-to-code's sorry) and a7's
    `validated_enclosure_converges`; the field-sign step calls node A's components a1 to a6 and
    t1's zero test.

    Joined by reading: that the called theorems state what S2 takes from this leaf, and the
    program's J-F2 and J-A (those calls state the two steps).
    """
    return _b4_s2_tail_batsapa.the_parent_implication_over_the_stated_premises()


@theorem
def node_s2():
    """S2. Compact encounters and transfers.

    Claim: For an admitted inward crossing, or the initial compact state, keep all gaps at least
    d until the next launch, including an infinite compact tail if there is none; return a valid
    certificate for the next launch. A transfer uses the new Jacobi variables.

    Children: s2-jacobi-change-map, s2-hysteresis-dwell-time, s2-transversal-exit-section (open),
    s2-validated-segment-floor, s2-exit-margin-lipschitz, s2-compact-spin-bootstrap,
    s2-switch-gate-all-levels, s2-switch-certificate-carry, s2-compact-tail-omega-limit,
    s2-tail-sufficient-invariant, b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.

    Joined by reading (a hand step, checked by no program): that the leaves cover the spin floor,
    the pair identity, every switch and the compact tail (ASSEMBLY-BLOCKER-TABLE.md, row S2).
    """
    return (
        leaf_s2_jacobi_change_map()
        and leaf_s2_hysteresis_dwell_time()
        and leaf_s2_transversal_exit_section_repaired_claim()
        and leaf_s2_validated_segment_floor()
        and leaf_s2_exit_margin_lipschitz()
        and leaf_s2_compact_spin_bootstrap()
        and leaf_s2_switch_gate_all_levels()
        and leaf_s2_switch_certificate_carry()
        and leaf_s2_compact_tail_omega_limit()
        and leaf_s2_tail_sufficient_invariant()
        and leaf_b4_s2_tail_b4_analytic_total_s2_and_parent_assembly()
    )


@theorem
def node_s():
    """S. Keep the distance floor at every time.

    Claim: All gaps stay at least d for all time.

    Children: S1, S2.

    Joined by reading (a hand step, checked by no program): that an excursion bound (S1) and a
    compact-segment bound (S2) cover every moment: each moment is in an excursion beyond S_1 or
    in a compact segment (M2-PARENT-INVENTORY.md, 'Nearest parent: S').
    """
    return node_s1() and node_s2()


@theorem
def leaf_r1_parabolic_asymptotics():
    """R1. Parabolic asymptotics of a final zero-speed departure.

    Leaf of R. Proof: [r1-parabolic-asymptotics.md](../leaves/r1-parabolic-asymptotics.md). Its
    program lists no `sorry`; this calls `the_circular_inner_orbit_has_spin_squared_kappa_a`.
    What it leaves open is in its .md, as joins by reading or as a sibling open leaf.

    Joined by reading: that the called theorems state what R takes from this leaf.
    """
    return _r1_parabolic_asymptotics.the_circular_inner_orbit_has_spin_squared_kappa_a()


@theorem
def leaf_r2_hypotheses_at_later_crossings_later_crossings():
    """r2-hypotheses-at-later-crossings, open: the hypotheses of notes 132, 178 and 182 hold at
    every later crossing.

    Leaf of R. Source:
    [r2-hypotheses-at-later-crossings.md](../leaves/r2-hypotheses-at-later-crossings.md). It
    returns one `sorry` that names the open step in full. To close it, prove it here or in a leaf
    program and call that instead. To split it, make this a node that calls new leaves.
    """
    return sorry(
        "r2-hypotheses-at-later-crossings: the hypotheses of notes 132, 178 and 182 hold at "
        "every later crossing; this rests on the hand notes 41, 132, 178 and 182, and for equal"
        " inner masses in space on note 179, whose proof was not read; no program exists for "
        "this leaf"
    )


@theorem
def leaf_r3_grid_approximation():
    """r3-grid-approximation.

    Leaf of R. Proof: [r3-grid-approximation.md](../leaves/r3-grid-approximation.md). This calls
    `nearest_integer_exists`, `product_difference`, `r3_reconstruction_height` of its program,
    which together rest on all 3 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what R takes from this leaf.
    """
    return (
        _r3_grid_approximation.nearest_integer_exists()
        and _r3_grid_approximation.product_difference()
        and _r3_grid_approximation.r3_reconstruction_height()
    )


@theorem
def leaf_r6_forced_eccentricity():
    """Lemma r6-forced-eccentricity.

    Leaf of R. Proof: [r6-forced-eccentricity.md](../leaves/r6-forced-eccentricity.md). This
    calls `averaging_remainder_is_small`, `outer_orbit_corrections_are_relatively_small`,
    `the_equal_mass_case_is_circular_to_all_orders_in_the_mean` of its program, which together
    rest on all 3 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what R takes from this leaf.
    """
    return (
        _r6_forced_eccentricity.averaging_remainder_is_small()
        and _r6_forced_eccentricity.outer_orbit_corrections_are_relatively_small()
        and _r6_forced_eccentricity.the_equal_mass_case_is_circular_to_all_orders_in_the_mean()
    )


@theorem
def leaf_r7_soft_exclusion_impossible():
    """r7-soft-exclusion-impossible.

    Leaf of R. Proof:
    [r7-soft-exclusion-impossible.md](../leaves/r7-soft-exclusion-impossible.md). This calls
    `countable_change_keeps_null`, `parabolic_escape_exists_on_shell`,
    `parabolic_escape_is_null_in_phase_space` of its program, which together rest on all 3 named
    `sorry`s that the program lists.

    Joined by reading: that the called theorems state what R takes from this leaf.
    """
    return (
        _r7_soft_exclusion_i.countable_change_keeps_null()
        and _r7_soft_exclusion_i.parabolic_escape_exists_on_shell()
        and _r7_soft_exclusion_i.parabolic_escape_is_null_in_phase_space()
    )


@theorem
def leaf_b4_r_return_certificate_obstructions_w_torus_wall():
    """b4-r-return-certificate-obstructions-w-torus-wall: hypothesis W, and the torus-or-wall
    certificate at node R/M0.

    Leaf of R, Claim W, the torus or the wall. Proof:
    [b4-r-return-certificate-obstructions-w-torus-wall.md](../leaves/b4-r-return-certificate-obstructions-w-torus-wall.md).
    This calls `an_a_posteriori_kam_theorem_for_the_flow_with_three_angles`,
    `the_prescribed_rational_point_lies_on_a_true_invariant_torus`,
    `the_floored_component_contains_a_separating_compact_invariant_hypersurface`, `hypothesis_W`,
    `the_fibre_has_no_compact_open_and_closed_part`,
    `no_first_integral_lies_beyond_the_classical_ones` of its program, which together rest on all
    6 named `sorry`s that the program lists. C2 Theorem D's algebra is checked for every mass, and
    its topology is the sixth (`the_fibre_has_no_compact_open_and_closed_part`, J5-D).

    Joined by reading: that the called theorems state what R takes from this leaf.
    """
    return (
        _b4_r_return_cowtw.an_a_posteriori_kam_theorem_for_the_flow_with_three_angles()
        and _b4_r_return_cowtw.the_prescribed_rational_point_lies_on_a_true_invariant_torus()
        and _b4_r_return_cowtw.the_floored_component_contains_a_separating_compact_invariant_hypersurface()  # noqa: E501
        and _b4_r_return_cowtw.hypothesis_W()
        and _b4_r_return_cowtw.the_fibre_has_no_compact_open_and_closed_part()
        and _b4_r_return_cowtw.no_first_integral_lies_beyond_the_classical_ones()
    )


@theorem
def leaf_b4_r_return_statement_p_radial_circular():
    """b4-r-return-statement-p-radial-circular.

    Leaf of R, Statement P. Proof:
    [b4-r-return-statement-p-radial-circular.md](../leaves/b4-r-return-statement-p-radial-circular.md).
    This calls `subleading_tie_set_after_order_nine`, `transfer_of_the_first_leg_to_records` of
    its program, which together rest on all 2 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what R takes from this leaf.
    """
    return (
        _b4_r_return_sprc.subleading_tie_set_after_order_nine()
        and _b4_r_return_sprc.transfer_of_the_first_leg_to_records()
    )


@theorem
def leaf_b4_r_return_circular_limit_sorries():
    """b4-r-return-circular-limit-sorries.

    Leaf of R, sorry C, the circular limit. Proof:
    [b4-r-return-circular-limit-sorries.md](../leaves/b4-r-return-circular-limit-sorries.md).
    This calls `the_circular_first_leg_residual_after_the_forcing_and_the_leading_order` of its
    program, which together rest on all 1 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what R takes from this leaf.
    """
    return (
        _b4_r_return_cls.the_circular_first_leg_residual_after_the_forcing_and_the_leading_order()
    )


@theorem
def leaf_b4_r_return_boundary_families():
    """b4-r-return-boundary-families: the two boundary families of node R, classified as far as they
    go.

    Leaf of R, the two boundary families. Proof:
    [b4-r-return-boundary-families.md](../leaves/b4-r-return-boundary-families.md). This calls
    `the_flow_scales_with_the_start`,
    `kepler_orbits_exist_and_are_periodic_for_each_eccentricity` of its program, which together
    rest on the 2 named `sorry`s that the program lists, both of
    b4-f-foundations-validated-tracking and the same steps as under node F1: J1
    (Picard-Lindelof), which both call, and J4 (the mean value theorem), which the Kepler step
    calls. The program has no named `sorry` of its own since 2026-12-18: the Kepler ellipse is
    checked for every case by its eccentric anomaly.

    Joined by reading: that the called theorems state what R takes from this leaf, and the
    program's J-scale (the change of time and the sum of the pulls, its md section 2) and
    J-kepler (its md section 12).
    """
    return (
        _b4_r_return_bf.the_flow_scales_with_the_start()
        and _b4_r_return_bf.kepler_orbits_exist_and_are_periodic_for_each_eccentricity()
    )


@theorem
def node_r():
    """R. Exclude a last outward leg with no return.

    Claim: For a launch reached by the same orbit, at any trip index, force a return or already
    have a global radius bound.

    Children: r1-parabolic-asymptotics, r2-hypotheses-at-later-crossings (open),
    r3-grid-approximation, r6-forced-eccentricity, r7-soft-exclusion-impossible,
    b4-r-return-certificate-obstructions-w-torus-wall, b4-r-return-statement-p-radial-circular,
    b4-r-return-circular-limit-sorries, b4-r-return-boundary-families.

    Joined by reading (a hand step, checked by no program): that the leaves cover every later
    crossing, including the circular limit and the boundary families (LEAF_B.md, row R).
    """
    return (
        leaf_r1_parabolic_asymptotics()
        and leaf_r2_hypotheses_at_later_crossings_later_crossings()
        and leaf_r3_grid_approximation()
        and leaf_r6_forced_eccentricity()
        and leaf_r7_soft_exclusion_impossible()
        and leaf_b4_r_return_certificate_obstructions_w_torus_wall()
        and leaf_b4_r_return_statement_p_radial_circular()
        and leaf_b4_r_return_circular_limit_sorries()
        and leaf_b4_r_return_boundary_families()
    )


@theorem
def node_b():
    """B. Safe and bounded.

    Claim: For a start of kind B, certify that no two bodies ever come within d and that the
    diameter stays bounded for all time.

    Children: A, S, R, M.

    Joined by reading (a hand step, checked by no program): a starts the induction; S keeps the
    floor at every time; and under NOHIT, R and M together are equivalent to a bounded diameter
    (LEAF_B.md, 'B to the encounter problems').
    """
    return node_a() and node_s() and node_r() and _node_m.node_m()
