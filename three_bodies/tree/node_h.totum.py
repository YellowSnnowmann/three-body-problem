"""Leaf B proof tree: the polar band H, H6 and H7, and their parts.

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

_h11_diameter_from_spin = use("../leaves/h11-diameter-from-spin")
_h312_closest_pair_trap = use("../leaves/h312-closest-pair-trap")
_h12_nearest_pair_trapped = use("../leaves/h12-nearest-pair-trapped")
_h13_slow_binding_rate = use("../leaves/h13-slow-binding-rate")
_h14_inner_eccentricity_b = use("../leaves/h14-inner-eccentricity-band")
_h311_floor_small_e = use("../leaves/h311-floor-small-eccentricity")
_h15_traverse_selection = use("../leaves/h15-traverse-selection")
_h313_traverse_extraction = use("../leaves/h313-traverse-extraction")
_h16_action_coordinate_i = use("../leaves/h16-action-coordinate-identity")
_h21_equivariant_normal_f = use("../leaves/h21-equivariant-normal-form")
_h21_return_map_d = use("../leaves/h21-return-map-differentiated")
_h22_inner_averaged_rates = use("../leaves/h22-inner-averaged-rates")
_h22_spin_rate_afl = use("../leaves/h22-spin-rate-and-frame-lock")
_h23_outer_eccentricity_d = use("../leaves/h23-outer-eccentricity-drift")
_h23_torque_integration_bp = use("../leaves/h23-torque-integration-by-parts")
_h24_slow_row_ct = use("../leaves/h24-slow-row-correction-terms")
_h24_lambda_assembly_as = use("../leaves/h24-lambda-assembly-and-saddle")
_h314_slow_drift_pr = use("../leaves/h314-slow-drift-per-revolution")
_h321_secular_alignment_a = use("../leaves/h321-secular-alignment-algebra")
_h322_limit_secular_e = use("../leaves/h322-limit-secular-equations")
_h323_diagonal_neighborhood_ = use("../leaves/h323-diagonal-neighborhood")
_h331_spin_mismatch_v = use("../leaves/h331-spin-mismatch-vanishes")
_h332_section_rates = use("../leaves/h332-section-rates")
_h41_section_chart_u = use("../leaves/h41-section-chart-uniform")
_h41_averaged_closeness_c = use("../leaves/h41-averaged-closeness-c8")
_h41_graph_transform_gap = use("../leaves/h41-graph-transform-gap")
_h42_exact_reduced_return = use("../leaves/h42-exact-reduced-return")
_h42_area_density_ac = use("../leaves/h42-area-density-and-crossing")
_h43_herman_normal_form = use("../leaves/h43-herman-normal-form")
_h43_herman_hypotheses_as = use("../leaves/h43-herman-hypotheses-and-separation")
_h44_tube_entry_growth = use("../leaves/h44-tube-entry-growth")
_h44_shadow_and_crossing = use("../leaves/h44-shadow-and-crossing")
_h5_hyperbolic_max_step = use("../leaves/h5-hyperbolic-max-step")
_h5_two_sided_ztd = use("../leaves/h5-two-sided-zero-threshold-decay")
_h5_graph_crossing_c = use("../leaves/h5-graph-crossing-contradiction")
_h7_effective_threshold_oi = use("../leaves/h7-effective-threshold-or-impossibility")
_h771_pole_order_table = use("../leaves/h771-pole-order-table")
_h773_fifth_pole_di = use("../leaves/h773-fifth-pole-determinant-independence")
_h774_apsidal_angle_c = use("../leaves/h774-apsidal-angle-contradiction")
_h77_degenerate_apsidal_c = use("../leaves/h77-degenerate-apsidal-cases")


@theorem
def leaf_h11_diameter_from_spin():
    """h11-diameter-from-spin. Bounded speeds, bounded nearest gap, diameter at least c/p.

    Leaf of H1. Proof: [h11-diameter-from-spin.md](../leaves/h11-diameter-from-spin.md). This
    calls `h11_chain` of its program. The program has no named `sorry` of its own (J1 is
    checked since 2026-12-17); its J3 rests on the intermediate value theorem, the named
    textbook sorry J5 of b4-f-foundations-validated-tracking, which `--sorries` lists.

    Joined by reading: that the called theorems state what H1 takes from this leaf.
    """
    return _h11_diameter_from_spin.h11_chain()


@theorem
def leaf_h312_closest_pair_trap():
    """h312. The closest-pair trap, with constants.

    Leaf of H1. Proof: [h312-closest-pair-trap.md](../leaves/h312-closest-pair-trap.md). This
    calls `the_closest_pair_is_the_same_at_every_time_of_the_prefix` of its program, which has
    no named `sorry` of its own: its J1a and J3 call h11's J1 (checked) and J3, which rests on
    the intermediate value theorem of b4-f-foundations-validated-tracking.

    Joined by reading: that the called theorems state what H1 takes from this leaf.
    """
    return _h312_closest_pair_trap.the_closest_pair_is_the_same_at_every_time_of_the_prefix()


@theorem
def leaf_h12_nearest_pair_trapped():
    """h12. The nearest pair is trapped (serves H1).

    Leaf of H1. Proof: [h12-nearest-pair-trapped.md](../leaves/h12-nearest-pair-trapped.md). This
    calls `the_nearest_pair_is_trapped` of its program, which has no named `sorry` of its own
    since 2026-12-17: its part (b) calls h311's J1 (note 89 (3), read) through h14 and checks
    the rest.

    Joined by reading: that the called theorems state what H1 takes from this leaf.
    """
    return _h12_nearest_pair_trapped.the_nearest_pair_is_trapped()


@theorem
def leaf_h13_slow_binding_rate():
    """h13. How fast can the outer binding change?.

    Leaf of H1. Proof: [h13-slow-binding-rate.md](../leaves/h13-slow-binding-rate.md). Its
    program lists no `sorry`; this calls `a_traverse_of_width_d_needs_long_time`. What it leaves
    open is in its .md, as joins by reading or as a sibling open leaf.

    Joined by reading: that the called theorems state what H1 takes from this leaf.
    """
    return _h13_slow_binding_rate.a_traverse_of_width_d_needs_long_time()


@theorem
def leaf_h14_inner_eccentricity_band():
    """h14. The inner binary is near circular in the band.

    Leaf of H1. Proof:
    [h14-inner-eccentricity-band.md](../leaves/h14-inner-eccentricity-band.md). This calls
    `band_dynamics_joins_are_open` of its program, which has no named `sorry` of its own since
    2026-12-17: J2 and J4 are checked (with h11's J1, h311's tide gradient and h15's rate steps),
    and J1 calls h311's J1 (note 89 (3), read), the one step `--sorries` lists.

    Joined by reading: that the called theorems state what H1 takes from this leaf.
    """
    return _h14_inner_eccentricity_b.band_dynamics_joins_are_open()


@theorem
def leaf_h311_floor_small_eccentricity():
    """h311. Small binary eccentricity from the distance floor.

    Leaf of H1. Proof:
    [h311-floor-small-eccentricity.md](../leaves/h311-floor-small-eccentricity.md). This calls
    `j1_periapsis_against_actual_distance`, `j2_tide_is_order_p6_and_binding_changes_slowly`,
    `j3_traverse_has_a_seven_unit_window`, `j4_a_priori_bounds_on_pair_size_and_spin` of its
    program, which together rest on 1 named `sorry` that the program lists (J1, note 89 (3),
    also called by h14's J1 and h12's part (b)) and, through J4 (h11's lemma since 2026-12-17),
    on the intermediate value theorem. J2 and J3 are shown, with the joins by reading at the top
    of the program.

    Joined by reading: that the called theorems state what H1 takes from this leaf.
    """
    return (
        _h311_floor_small_e.j1_periapsis_against_actual_distance()
        and _h311_floor_small_e.j2_tide_is_order_p6_and_binding_changes_slowly()
        and _h311_floor_small_e.j3_traverse_has_a_seven_unit_window()
        and _h311_floor_small_e.j4_a_priori_bounds_on_pair_size_and_spin()
    )


@theorem
def leaf_h15_traverse_selection():
    """h15-traverse-selection: pick the traverse of the band.

    Leaf of H1. Proof: [h15-traverse-selection.md](../leaves/h15-traverse-selection.md). This
    calls `traverse_exists_from_intermediate_values` of its program, which has no named `sorry` of
    its own since 2026-12-17: it calls Claim T of h5-graph-crossing-contradiction, the same lemma
    (shifted), a named sorry there.

    Joined by reading: that the called theorems state what H1 takes from this leaf.
    """
    return _h15_traverse_selection.traverse_exists_from_intermediate_values()


@theorem
def leaf_h313_traverse_extraction():
    """h313-traverse-extraction: from unbounded diameter to a long traverse.

    Leaf of H1. Proof: [h313-traverse-extraction.md](../leaves/h313-traverse-extraction.md). This
    calls `intermediate_value_selection_of_endpoints` of its program, which has no named `sorry`
    of its own since 2026-12-17: it calls h15's `traverse_exists_from_intermediate_values`, the
    same lemma, which calls Claim T of h5-graph-crossing-contradiction, a named sorry there.

    Joined by reading: that the called theorems state what H1 takes from this leaf.
    """
    return _h313_traverse_extraction.intermediate_value_selection_of_endpoints()


@theorem
def leaf_h16_action_coordinate_identity():
    """h16-action-coordinate-identity: tie the action t to the physical binding.

    Leaf of H1. Proof:
    [h16-action-coordinate-identity.md](../leaves/h16-action-coordinate-identity.md). This calls
    `estimates_of_one_h21_remainder` of its program, which has no named `sorry` of its own since
    2026-12-17: it calls the theorems of the two H21 leaves, which rest on their named sorries.

    Joined by reading: that the called theorems state what H1 takes from this leaf.
    """
    return _h16_action_coordinate_i.estimates_of_one_h21_remainder()


@theorem
def node_h1():
    """H1. Trap the identity of the nearest pair and find a compact band.

    Claim: The nearest pair keeps its identity on a safe prefix, and the motion lies in a compact
    band.

    Children: h11-diameter-from-spin, h312-closest-pair-trap, h12-nearest-pair-trapped,
    h13-slow-binding-rate, h14-inner-eccentricity-band, h311-floor-small-eccentricity,
    h15-traverse-selection, h313-traverse-extraction, h16-action-coordinate-identity.

    Joined by reading (a hand step, checked by no program): that the h1 leaves, and h311 to h313
    (which the inventory counts here), give H1 (notes 183 and 184; leaves/H-README.md and
    leaves/H-CLOSURE.md).
    """
    return (
        leaf_h11_diameter_from_spin()
        and leaf_h312_closest_pair_trap()
        and leaf_h12_nearest_pair_trapped()
        and leaf_h13_slow_binding_rate()
        and leaf_h14_inner_eccentricity_band()
        and leaf_h311_floor_small_eccentricity()
        and leaf_h15_traverse_selection()
        and leaf_h313_traverse_extraction()
        and leaf_h16_action_coordinate_identity()
    )


@theorem
def leaf_h21_equivariant_normal_form():
    """H21. The equivariant normal form to any fixed order.

    Leaf of H21. Proof:
    [h21-equivariant-normal-form.md](../leaves/h21-equivariant-normal-form.md). This calls
    `h21_order_counts`, `the_total_spin_is_kept_exactly` of its program, which together rest on
    all 3 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what H21 takes from this leaf.
    """
    return (
        _h21_equivariant_normal_f.h21_order_counts()
        and _h21_equivariant_normal_f.the_total_spin_is_kept_exactly()
    )


@theorem
def leaf_h21_return_map_differentiated():
    """h21-return-map-differentiated.

    Leaf of H21. Proof:
    [h21-return-map-differentiated.md](../leaves/h21-return-map-differentiated.md). This calls
    `truncated_hamiltonian_is_polynomial_in_p_with_smooth_coefficients`,
    `remainder_has_c9_bounds_in_unscaled_inner_and_scaled_outer_variables` of its program, which
    together rest on all 2 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what H21 takes from this leaf.
    """
    return (
        _h21_return_map_d.truncated_hamiltonian_is_polynomial_in_p_with_smooth_coefficients()
        and _h21_return_map_d.remainder_has_c9_bounds_in_unscaled_inner_and_scaled_outer_variables()
    )


@theorem
def node_h21():
    """H21. Remove the inner phase to arbitrary fixed order.

    Claim: An equivariant normal form that removes the inner phase to any fixed order, with the
    return map differentiated.

    Children: h21-equivariant-normal-form, h21-return-map-differentiated.

    Joined by reading (a hand step, checked by no program): that the two leaves are H21 (notes
    183 and 184; leaves/H-README.md and leaves/H-CLOSURE.md).
    """
    return leaf_h21_equivariant_normal_form() and leaf_h21_return_map_differentiated()


@theorem
def leaf_h22_inner_averaged_rates():
    """H22. The inner averaged rates.

    Leaf of H22. Proof: [h22-inner-averaged-rates.md](../leaves/h22-inner-averaged-rates.md).
    This calls `the_lemma_h22_rows_one_and_two` of its program, which together rest on all 1
    named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what H22 takes from this leaf.
    """
    return _h22_inner_averaged_rates.the_lemma_h22_rows_one_and_two()


@theorem
def leaf_h22_spin_rate_and_frame_lock():
    """H22. The spin rate and the orientation lock.

    Leaf of H22. Proof:
    [h22-spin-rate-and-frame-lock.md](../leaves/h22-spin-rate-and-frame-lock.md). This calls
    `the_lock_lemma_given_its_order_estimates` of its program, which together rest on the 3 named
    `sorry`s of its own that the program lists (J3, J4, J5; J2 is checked since 2026-12-17) and,
    since 2026-12-18, through J1, on the five sorries of the two H21 leaves (H21's normal form,
    which J1 calls).

    Joined by reading: that the called theorems state what H22 takes from this leaf.
    """
    return _h22_spin_rate_afl.the_lock_lemma_given_its_order_estimates()


@theorem
def node_h22():
    """H22. Determine the orientation and spin rates.

    Claim: The inner averaged rates, the spin rate and the orientation lock.

    Children: h22-inner-averaged-rates, h22-spin-rate-and-frame-lock.

    Joined by reading (a hand step, checked by no program): that the two leaves are H22 (notes
    183 and 184; leaves/H-README.md and leaves/H-CLOSURE.md).
    """
    return leaf_h22_inner_averaged_rates() and leaf_h22_spin_rate_and_frame_lock()


@theorem
def leaf_h23_outer_eccentricity_drift():
    """h23-outer-eccentricity-drift.

    Leaf of H23. Proof:
    [h23-outer-eccentricity-drift.md](../leaves/h23-outer-eccentricity-drift.md). This calls
    `the_remainders_and_the_exhaustion_of_p4_terms`,
    `the_p2_relative_corrections_to_dC_are_frozen_constants_up_to_p4_variation` of its program,
    which together rest on the 1 named `sorry` of its own that the program lists (J5) and, since
    2026-12-18, through its J3, on leaf h22-spin's J1 (H21), J3 and J5.

    Joined by reading: that the called theorems state what H23 takes from this leaf.
    """
    return (
        _h23_outer_eccentricity_d.the_remainders_and_the_exhaustion_of_p4_terms()
        and _h23_outer_eccentricity_d.the_p2_relative_corrections_to_dC_are_frozen_constants_up_to_p4_variation()  # noqa: E501
    )


@theorem
def leaf_h23_torque_integration_by_parts():
    """H23. The torque value by integration by parts.

    Leaf of H23. Proof:
    [h23-torque-integration-by-parts.md](../leaves/h23-torque-integration-by-parts.md). This
    calls `h23_torque_value` of its program, which together rest on the 2 named `sorry`s of its
    own that the program lists (R4, and R1 narrowed to |s| along a circuit) and, since 2026-12-18,
    through R1 and R2, on H21 (by leaf h22-spin's J1), h22-spin's J3 and J5,
    h22-inner-averaged-rates' remainders and h24-slow's completeness.

    Joined by reading: that the called theorems state what H23 takes from this leaf.
    """
    return _h23_torque_integration_bp.h23_torque_value()


@theorem
def node_h23():
    """H23. Compute the averaged torque at the locked orientation.

    Claim: The averaged torque at the locked orientation, and the drift of the outer
    eccentricity.

    Children: h23-outer-eccentricity-drift, h23-torque-integration-by-parts.

    Joined by reading (a hand step, checked by no program): that the two leaves are H23, with the
    corrected coefficient C_new (notes 183 and 184; leaves/H-README.md and leaves/H-CLOSURE.md).
    """
    return leaf_h23_outer_eccentricity_drift() and leaf_h23_torque_integration_by_parts()


@theorem
def leaf_h24_slow_row_correction_terms():
    """h24-slow-row-correction-terms.

    Leaf of H24. Proof:
    [h24-slow-row-correction-terms.md](../leaves/h24-slow-row-correction-terms.md). This calls
    `no_other_secular_term_of_relative_order_p4_enters` of its program, which together rest on
    all 1 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what H24 takes from this leaf.
    """
    return _h24_slow_row_ct.no_other_secular_term_of_relative_order_p4_enters()


@theorem
def leaf_h24_lambda_assembly_and_saddle():
    """h24-lambda-assembly-and-saddle.

    Leaf of H24. Proof:
    [h24-lambda-assembly-and-saddle.md](../leaves/h24-lambda-assembly-and-saddle.md). This calls
    `saddle_algebra` of its program, which together rest on the 1 named `sorry` of its own that
    the program lists (J2) and, since 2026-12-18, through J1, on h24-slow's completeness and on
    leaf h23's (4) (its R4, and through R1, R2 the sorries that h23 lists), and through J4 on
    H21's N1 and N2.

    Joined by reading: that the called theorems state what H24 takes from this leaf.
    """
    return _h24_lambda_assembly_as.saddle_algebra()


@theorem
def node_h24():
    """H24. Find the two expanding and two contracting directions.

    Claim: The linearized slow map has two expanding and two contracting directions (a saddle).

    Children: h24-slow-row-correction-terms, h24-lambda-assembly-and-saddle.

    Joined by reading (a hand step, checked by no program): that the two leaves are H24 (notes
    183 and 184; leaves/H-README.md and leaves/H-CLOSURE.md).
    """
    return leaf_h24_slow_row_correction_terms() and leaf_h24_lambda_assembly_and_saddle()


@theorem
def node_h2():
    """H2. Compute the motion over one revolution in the band.

    Claim: The motion over one revolution in the band, to the order that H3 and H4 need.

    Children: H21, H22, H23, H24.

    Joined by reading (a hand step, checked by no program): that H21 to H24 give the return map
    that H3 and H4 use (notes 183 and 184; leaves/H-README.md and leaves/H-CLOSURE.md).
    """
    return node_h21() and node_h22() and node_h23() and node_h24()


@theorem
def leaf_h314_slow_drift_per_revolution():
    """h314-slow-drift-per-revolution: the action of the normal form drifts by O(p^N).

    Leaf of H31. Proof:
    [h314-slow-drift-per-revolution.md](../leaves/h314-slow-drift-per-revolution.md). This calls
    `h314_slow_drift_per_revolution` of its program, which together rest on all 5 named `sorry`s
    that the program lists: 4 of its own (J2, J3, J4, J9), and its J5's rotation half, which is
    leaf h21's `the_total_spin_is_kept_exactly` (2026-12-17). Its J6 is shown in leaf h311, and
    its J7 from its J2 to J4 (2026-12-17).

    Joined by reading: that the called theorems state what H31 takes from this leaf.
    """
    return _h314_slow_drift_pr.h314_slow_drift_per_revolution()


@theorem
def node_h31():
    """H31. Small binary eccentricity from the distance floor.

    Claim: Small binary eccentricity from the distance floor, and the slow drift per revolution.
    The leaves h311 to h313 serve H31 by name but are counted under H1, as in
    m1-micro-inventory.md.

    Children: h314-slow-drift-per-revolution.

    Joined by reading (a hand step, checked by no program): that the slow drift per revolution is
    what H31 adds to H1 (notes 183 and 184; leaves/H-README.md and leaves/H-CLOSURE.md).
    """
    return leaf_h314_slow_drift_per_revolution()


@theorem
def leaf_h321_secular_alignment_algebra():
    """h321. The secular alignment algebra, with a quantitative bound.

    Leaf of H32. Proof:
    [h321-secular-alignment-algebra.md](../leaves/h321-secular-alignment-algebra.md). Its program
    lists no `sorry`; this calls `secular_alignment_algebra`. What it leaves open is in its .md,
    as joins by reading or as a sibling open leaf.

    Joined by reading: that the called theorems state what H32 takes from this leaf.
    """
    return _h321_secular_alignment_a.secular_alignment_algebra()


@theorem
def leaf_h322_limit_secular_equations():
    """h322. The limit secular equations on the central band (H32).

    Leaf of H32. Proof:
    [h322-limit-secular-equations.md](../leaves/h322-limit-secular-equations.md). This calls
    `h322_limit_secular_equations` of its program, which together rest on the 4 named `sorry`s of
    its own that the program lists (J1, J2, H1, H3; its H2 is shown since 2026-12-17) and, since
    2026-12-18, through J3, on leaf h311's J1 and the intermediate value theorem under h11.

    Joined by reading: that the called theorems state what H32 takes from this leaf.
    """
    return _h322_limit_secular_e.h322_limit_secular_equations()


@theorem
def leaf_h323_diagonal_neighborhood():
    """h323. The central traverse stays in a fixed neighborhood (H32, closing step of H3).

    Leaf of H32. Proof: [h323-diagonal-neighborhood.md](../leaves/h323-diagonal-neighborhood.md).
    This calls `the_sine_inequality_is_by_hand` of its program, which together rest on all 1
    named `sorry`s that the program lists: the bound 3 < pi < 16/5 on the exact pi (the sine
    inequality itself is shown from it).

    Joined by reading: that the called theorems state what H32 takes from this leaf.
    """
    return _h323_diagonal_neighborhood_.the_sine_inequality_is_by_hand()


@theorem
def node_h32():
    """H32. Alignment on the first two time scales.

    Claim: The secular alignment on the first two time scales, and the central traverse stays in
    a fixed neighbourhood.

    Children: h321-secular-alignment-algebra, h322-limit-secular-equations,
    h323-diagonal-neighborhood.

    Joined by reading (a hand step, checked by no program): that the three leaves are H32 (notes
    183 and 184; leaves/H-README.md and leaves/H-CLOSURE.md).
    """
    return (
        leaf_h321_secular_alignment_algebra()
        and leaf_h322_limit_secular_equations()
        and leaf_h323_diagonal_neighborhood()
    )


@theorem
def leaf_h331_spin_mismatch_vanishes():
    """h331. The scaled spin mismatch vanishes (H33).

    Leaf of H33. Proof:
    [h331-spin-mismatch-vanishes.md](../leaves/h331-spin-mismatch-vanishes.md). Its program lists
    no `sorry`; this calls `case_b_general_half_window_lam`. What it leaves open is in its .md,
    as joins by reading or as a sibling open leaf.

    Joined by reading: that the called theorems state what H33 takes from this leaf.
    """
    return _h331_spin_mismatch_v.case_b_general_half_window_lam()


@theorem
def leaf_h332_section_rates():
    """H332. The two section rates, with sources for each error.

    Leaf of H33. Proof: [h332-section-rates.md](../leaves/h332-section-rates.md). This calls
    `h332_section_rates` of its program, which together rest on the 2 named `sorry`s of its own
    that the program lists (J2, J3) and, since 2026-12-18, through J1, J4 and J5, on four of the
    five sorries of the two H21 leaves (all but `the_total_spin_is_kept_exactly`).

    Joined by reading: that the called theorems state what H33 takes from this leaf.
    """
    return _h332_section_rates.h332_section_rates()


@theorem
def node_h33():
    """H33. Control the scaled spin mismatch on the longer time scale.

    Claim: The scaled spin mismatch vanishes on the longer time scale, with the section rates.

    Children: h331-spin-mismatch-vanishes, h332-section-rates.

    Joined by reading (a hand step, checked by no program): that the two leaves are H33 (notes
    183 and 184; leaves/H-README.md and leaves/H-CLOSURE.md).
    """
    return leaf_h331_spin_mismatch_vanishes() and leaf_h332_section_rates()


@theorem
def node_h3():
    """H3. Force a long safe crossing into the local neighborhood.

    Claim: A long safe crossing of the band enters the local neighbourhood of the locked state.

    Children: H31, H32, H33.

    Joined by reading (a hand step, checked by no program): that H31 to H33 give H3 (notes 183
    and 184; leaves/H-README.md and leaves/H-CLOSURE.md).
    """
    return node_h31() and node_h32() and node_h33()


@theorem
def leaf_h41_section_chart_uniform():
    """h41. The section chart and the return map, and what is uniform in d.

    Leaf of H41. Proof: [h41-section-chart-uniform.md](../leaves/h41-section-chart-uniform.md).
    This calls `joins_of_the_remaining_steps` of its program, which together rest on all 2 named
    `sorry`s that the program lists.

    Joined by reading: that the called theorems state what H41 takes from this leaf.
    """
    return _h41_section_chart_u.joins_of_the_remaining_steps()


@theorem
def leaf_h41_averaged_closeness_c8():
    """h41-averaged-closeness-c8.

    Leaf of H41. Proof: [h41-averaged-closeness-c8.md](../leaves/h41-averaged-closeness-c8.md).
    This calls `the_remainder_vector_field_is_c9_small_with_fixed_loss`,
    `the_truncated_field_is_bounded_in_c9_in_the_scaled_chart`,
    `duhamel_formula_and_the_c8_difference_estimate` of its program, which together rest on all 3
    named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what H41 takes from this leaf.
    """
    return (
        _h41_averaged_closeness_c.the_remainder_vector_field_is_c9_small_with_fixed_loss()
        and _h41_averaged_closeness_c.the_truncated_field_is_bounded_in_c9_in_the_scaled_chart()
        and _h41_averaged_closeness_c.duhamel_formula_and_the_c8_difference_estimate()
    )


@theorem
def leaf_h41_graph_transform_gap():
    """h41. The graph transform with p-dependent constants.

    Leaf of H41. Proof: [h41-graph-transform-gap.md](../leaves/h41-graph-transform-gap.md). This
    calls `open_joins` of its program, which together rest on all 6 named `sorry`s that the
    program lists: its J1 to J4 and J6, and the Banach fixed point step of leaf
    h43-herman-hypotheses-and-separation, which its J5 calls (J5 and J7 are shown).

    Joined by reading: that the called theorems state what H41 takes from this leaf.
    """
    return _h41_graph_transform_gap.open_joins()


@theorem
def node_h41():
    """H41. Construct an invariant surface for the exact map.

    Claim: An invariant surface for the exact return map, with constants that may depend on d.

    Children: h41-section-chart-uniform, h41-averaged-closeness-c8, h41-graph-transform-gap.

    Joined by reading (a hand step, checked by no program): that the three leaves are H41; the
    chart is not uniform in d (notes 183 and 184; leaves/H-README.md and leaves/H-CLOSURE.md).
    """
    return (
        leaf_h41_section_chart_uniform()
        and leaf_h41_averaged_closeness_c8()
        and leaf_h41_graph_transform_gap()
    )


@theorem
def leaf_h42_exact_reduced_return():
    """h42-exact-reduced-return: the reduced return map is exact.

    Leaf of H42. Proof: [h42-exact-reduced-return.md](../leaves/h42-exact-reduced-return.md).
    Its program lists no `sorry` (since 2026-12-17 its three textbook facts are checked in the
    cases used); this calls `averaged_primitive_gives_the_same_periods`. What it leaves open is in
    its .md, as joins by reading.

    Joined by reading: that the called theorems state what H42 takes from this leaf.
    """
    return _h42_exact_reduced_return.averaged_primitive_gives_the_same_periods()


@theorem
def leaf_h42_area_density_and_crossing():
    """h42-area-density-and-crossing: the area form is positive, so curves meet their images.

    Leaf of H42. Proof:
    [h42-area-density-and-crossing.md](../leaves/h42-area-density-and-crossing.md). This calls
    `integer_of_size_below_one_is_zero`, `essential_curves_that_do_not_meet_cobound_an_annulus`,
    `the_area_of_that_annulus_is_zero_by_stokes_and_positive_by_density`,
    `a_continuous_essential_curve_has_a_smooth_essential_curve_nearby` of its program, which
    together rest on all 4 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what H42 takes from this leaf.
    """
    return (
        _h42_area_density_ac.integer_of_size_below_one_is_zero()
        and _h42_area_density_ac.essential_curves_that_do_not_meet_cobound_an_annulus()
        and _h42_area_density_ac.the_area_of_that_annulus_is_zero_by_stokes_and_positive_by_density()  # noqa: E501
        and _h42_area_density_ac.a_continuous_essential_curve_has_a_smooth_essential_curve_nearby()
    )


@theorem
def node_h42():
    """H42. Verify the area and intersection conditions.

    Claim: The reduced return map is exact, and the area form is positive, so curves meet their
    images.

    Children: h42-exact-reduced-return, h42-area-density-and-crossing.

    Joined by reading (a hand step, checked by no program): that the two leaves are H42 (notes
    183 and 184; leaves/H-README.md and leaves/H-CLOSURE.md).
    """
    return leaf_h42_exact_reduced_return() and leaf_h42_area_density_and_crossing()


@theorem
def leaf_h43_herman_normal_form():
    """h43. The graph map in Herman's twist form.

    Leaf of H43. Proof: [h43-herman-normal-form.md](../leaves/h43-herman-normal-form.md). This
    calls `the_lemma_h43_herman_normal_form` of its program, which together rest on all 3 named
    `sorry`s that the program lists.

    Joined by reading: that the called theorems state what H43 takes from this leaf.
    """
    return _h43_herman_normal_form.the_lemma_h43_herman_normal_form()


@theorem
def leaf_h43_herman_hypotheses_and_separation():
    """h43-herman-hypotheses-and-separation: Herman's theorem and the separating circle.

    Leaf of H43. Proof:
    [h43-herman-hypotheses-and-separation.md](../leaves/h43-herman-hypotheses-and-separation.md).
    This calls `the_lemma_h43_herman_hypotheses_and_separation` of its program, which together
    rest on all 5 named `sorry`s that the program lists: 2 of its own and 3 of leaf
    h42-area-density-and-crossing, the same textbook steps, which it calls since 2026-12-17.

    Joined by reading: that the called theorems state what H43 takes from this leaf.
    """
    return _h43_herman_hypotheses_as.the_lemma_h43_herman_hypotheses_and_separation()


@theorem
def node_h43():
    """H43. Obtain a separating invariant circle on the surface.

    Claim: Herman's theorem applies to the graph map and gives a separating invariant circle.

    Children: h43-herman-normal-form, h43-herman-hypotheses-and-separation.

    Joined by reading (a hand step, checked by no program): that the two leaves are H43, with the
    constants (5, 0.154) and threshold 5/16 (notes 183 and 184; leaves/H-README.md and
    leaves/H-CLOSURE.md).
    """
    return leaf_h43_herman_normal_form() and leaf_h43_herman_hypotheses_and_separation()


@theorem
def leaf_h44_tube_entry_growth():
    """h44. A long safe crossing enters the p^M tube.

    Leaf of H44. Proof: [h44-tube-entry-growth.md](../leaves/h44-tube-entry-growth.md). This
    calls `joins_of_the_tube_entry_lemma` of its program, which together rest on all 2 named
    `sorry`s that the program lists, both of leaf h5: `traverse_stays_in_the_neighbourhood`, which
    is its J1 (since 2026-12-17), and `exact_return_map_has_the_row_form`, which is its J2 (since
    2026-12-18, one text names both forms). Its J3 is shown, half in leaf h5.

    Joined by reading: that the called theorems state what H44 takes from this leaf.
    """
    return _h44_tube_entry_growth.joins_of_the_tube_entry_lemma()


@theorem
def leaf_h44_shadow_and_crossing():
    """h44-shadow-and-crossing: a finite traverse cannot cross the invariant circle.

    Leaf of H44. Proof: [h44-shadow-and-crossing.md](../leaves/h44-shadow-and-crossing.md). This
    calls `mean_value_form_of_the_w_map`, `the_graph_orbit_and_the_cylinder_lift`,
    `an_invariant_essential_circle_in_the_strip_separates_the_ends`,
    `the_interface_hypotheses_S_and_C` of its program, which together rest on all 3 named
    `sorry`s that the program lists: 2 of its own and the separation step of leaf
    h5-graph-crossing-contradiction, which it calls. Its mean value form of the w map is shown,
    with the mean value inequality of leaf h44-tube-entry-growth (both since 2026-12-17).

    Joined by reading: that the called theorems state what H44 takes from this leaf.
    """
    return (
        _h44_shadow_and_crossing.mean_value_form_of_the_w_map()
        and _h44_shadow_and_crossing.the_graph_orbit_and_the_cylinder_lift()
        and _h44_shadow_and_crossing.an_invariant_essential_circle_in_the_strip_separates_the_ends()
        and _h44_shadow_and_crossing.the_interface_hypotheses_S_and_C()
    )


@theorem
def node_h44():
    """H44. Compare a finite crossing to one orbit on that surface.

    Claim: A long safe crossing enters the p^M tube, and a finite traverse cannot cross the
    invariant circle.

    Children: h44-tube-entry-growth, h44-shadow-and-crossing.

    Joined by reading (a hand step, checked by no program): that the two leaves are H44 (notes
    183 and 184; leaves/H-README.md and leaves/H-CLOSURE.md).
    """
    return leaf_h44_tube_entry_growth() and leaf_h44_shadow_and_crossing()


@theorem
def node_h4():
    """H4. Prevent drift across the neighborhood for unbounded time.

    Claim: No orbit drifts across the neighbourhood, for unbounded time.

    Children: H41, H42, H43, H44.

    Joined by reading (a hand step, checked by no program): that H41 to H44 give a barrier that a
    finite crossing cannot pass (notes 183 and 184; leaves/H-README.md and leaves/H-CLOSURE.md).
    """
    return node_h41() and node_h42() and node_h43() and node_h44()


@theorem
def leaf_h5_hyperbolic_max_step():
    """h5. The hyperbolic maximum step.

    Leaf of H5. Proof: [h5-hyperbolic-max-step.md](../leaves/h5-hyperbolic-max-step.md). This
    calls `induction_closed_forward_for_unstable_type`, `ln_one_plus_x_at_least_half_x`,
    `exact_return_map_has_the_row_form`, `traverse_stays_in_the_neighbourhood` of its program,
    which together rest on all 2 named `sorry`s that the program lists
    (`ln_one_plus_x_at_least_half_x` is shown, with no `sorry`, and so is the chain induction
    `induction_closed_forward_for_unstable_type` since 2026-12-17). Both are also leaf h44-tube's
    J1 and J2 (since 2026-12-17 and 2026-12-18).

    Joined by reading: that the called theorems state what H5 takes from this leaf.
    """
    return (
        _h5_hyperbolic_max_step.induction_closed_forward_for_unstable_type()
        and _h5_hyperbolic_max_step.ln_one_plus_x_at_least_half_x()
        and _h5_hyperbolic_max_step.exact_return_map_has_the_row_form()
        and _h5_hyperbolic_max_step.traverse_stays_in_the_neighbourhood()
    )


@theorem
def leaf_h5_two_sided_zero_threshold_decay():
    """H5. Zero-threshold two-sided decay and the O(p^4) shadow error.

    Leaf of H5. Proof:
    [h5-two-sided-zero-threshold-decay.md](../leaves/h5-two-sided-zero-threshold-decay.md). This
    calls `explicit_constants_give_p_to_the_four` of its program, which rests on no `sorry`. The
    program's 1 named `sorry` (the glue over every index) is called by the sibling leaf
    `leaf_h5_two_sided_zero_threshold_decay_envelope`. What it leaves open is in its .md, as joins
    by reading or as that sibling open leaf.

    Joined by reading: that the called theorems state what H5 takes from this leaf.
    """
    return _h5_two_sided_ztd.explicit_constants_give_p_to_the_four()


@theorem
def leaf_h5_two_sided_zero_threshold_decay_envelope():
    """h5-two-sided-zero-threshold-decay, open: the pointwise envelope M_j <= C (1+a)^(-min(j, n-j))
    <= C exp(-kappa min(j, n-j)), joined over every index from Parts A, B and C without assuming
    their conclusions.

    Leaf of H5. Proof:
    [h5-two-sided-zero-threshold-decay.md](../leaves/h5-two-sided-zero-threshold-decay.md),
    section 8. This calls `the_pointwise_envelope_over_every_index` of its program, which rests on
    all 1 named `sorry` that the program lists: the glue over every index (the language has no
    family M_0..M_n, and `repeats` takes no power of an unknown), and J3's fixed-band (D1)/(G1)
    antecedents. Shown with no `sorry` (2026-12-17): the envelope and the shadow error at each
    node, with powers of an unknown and min(j, n-j); J4 for every power; the middle-node
    bookkeeping.

    Joined by reading: that the called theorems state what H5 takes from this leaf.
    """
    return _h5_two_sided_ztd.the_pointwise_envelope_over_every_index()


@theorem
def leaf_h5_graph_crossing_contradiction():
    """H5. Crossing contradiction and the radius conversion.

    Leaf of H5. Proof:
    [h5-graph-crossing-contradiction.md](../leaves/h5-graph-crossing-contradiction.md). This
    calls `the_circle_separates_the_two_ends_of_the_extended_cylinder`,
    `a_traverse_with_t_between_2d_and_5d_exists_if_t_turns_below_2d` of its program, which
    together rest on all 2 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what H5 takes from this leaf.
    """
    return (
        _h5_graph_crossing_c.the_circle_separates_the_two_ends_of_the_extended_cylinder()
        and _h5_graph_crossing_c.a_traverse_with_t_between_2d_and_5d_exists_if_t_turns_below_2d()
    )


@theorem
def node_h5():
    """H5. Exclude a crossing and convert binding to a radius bound.

    Claim: No safe prefix crosses the interval, and a bound on the binding gives a bound on the
    radius.

    Children: h5-hyperbolic-max-step, h5-two-sided-zero-threshold-decay,
    h5-two-sided-zero-threshold-decay (open), h5-graph-crossing-contradiction.

    Joined by reading (a hand step, checked by no program): that the three leaves are H5 (notes
    183 and 184; leaves/H-README.md and leaves/H-CLOSURE.md; ASSEMBLY-BLOCKER-TABLE.md, rows H5).
    """
    return (
        leaf_h5_hyperbolic_max_step()
        and leaf_h5_two_sided_zero_threshold_decay()
        and leaf_h5_two_sided_zero_threshold_decay_envelope()
        and leaf_h5_graph_crossing_contradiction()
    )


@theorem
def node_h():
    """H. Bound the diameter of every safe prefix in the stated family.

    Claim: High angular momentum, unequal inner pair, one fixed interval of outer binding: every
    safe prefix has a bounded diameter, by forbidding one crossing of the interval. H does not
    add the assumption of safety to D, and it does not supply S, T2 or T3.

    Children: H1, H2, H3, H4, H5.

    Joined by reading (a hand step, checked by no program): h1 traps the pair in a compact band;
    H2 computes the motion over one revolution there; H3 forces a long safe crossing into the
    local neighbourhood; H4 prevents drift across it; H5 excludes a crossing and converts binding
    to a radius bound (notes 183 and 184; leaves/H-README.md and leaves/H-CLOSURE.md).
    """
    return node_h1() and node_h2() and node_h3() and node_h4() and node_h5()


@theorem
def leaf_h61_center_the_action():
    """H61, open: center the action at its value at infinite separation and bound its angular drift,
    for high angular momentum and energy close to the binary circular value.

    Leaf of H6. Source: [185-b-shrinking-band.md](../notes/185-b-shrinking-band.md). It returns
    one `sorry` that names the open step in full. To close it, prove it here or in a leaf program
    and call that instead. To split it, make this a node that calls new leaves.
    """
    return sorry(
        "H61: center the action at its value at infinite separation and bound its angular "
        "drift, for high angular momentum and energy close to the binary circular value"
    )


@theorem
def leaf_h62_slow_equations_to_the_apocentre():
    """H62, open: extend the slow equations to the limiting apocentre.

    Leaf of H6. Source: [185-b-shrinking-band.md](../notes/185-b-shrinking-band.md). It returns
    one `sorry` that names the open step in full. To close it, prove it here or in a leaf program
    and call that instead. To split it, make this a node that calls new leaves.
    """
    return sorry("H62: extend the slow equations to the limiting apocentre")


@theorem
def leaf_h63_long_period():
    """H63, open: control the long period and its derivatives.

    Leaf of H6. Source: [185-b-shrinking-band.md](../notes/185-b-shrinking-band.md). It returns
    one `sorry` that names the open step in full. To close it, prove it here or in a leaf program
    and call that instead. To split it, make this a node that calls new leaves.
    """
    return sorry("H63: control the long period and its derivatives")


@theorem
def leaf_h64_carry_h3_and_h4():
    """H64, open: carry H3 and H4 through the loss of powers of the width, with uniform
    differentiated estimates and the full invariant circle argument of H4.

    Leaf of H6. Source: [185-b-shrinking-band.md](../notes/185-b-shrinking-band.md). It returns
    one `sorry` that names the open step in full. To close it, prove it here or in a leaf program
    and call that instead. To split it, make this a node that calls new leaves.
    """
    return sorry(
        "H64: carry H3 and H4 through the loss of powers of the width, with uniform "
        "differentiated estimates and the full invariant circle argument of H4"
    )


@theorem
def leaf_h65_one_maximum_bounds_all_turns():
    """H65, open: convert one physical maximum to a bound on all turns: a diameter bound
    proportional to one turn radius below an exponential cutoff.

    Leaf of H6. Source: [185-b-shrinking-band.md](../notes/185-b-shrinking-band.md). It returns
    one `sorry` that names the open step in full. To close it, prove it here or in a leaf program
    and call that instead. To split it, make this a node that calls new leaves.
    """
    return sorry(
        "H65: convert one physical maximum to a bound on all turns: a diameter bound "
        "proportional to one turn radius below an exponential cutoff"
    )


@theorem
def leaf_h66_thin_interval():
    """H66, open: confine any unbounded recurrent survivor to a thin interval of outer binding.

    Leaf of H6. Source: [185-b-shrinking-band.md](../notes/185-b-shrinking-band.md). It returns
    one `sorry` that names the open step in full. To close it, prove it here or in a leaf program
    and call that instead. To split it, make this a node that calls new leaves.
    """
    return sorry(
        "H66: confine any unbounded recurrent survivor to a thin interval of outer binding"
    )


@theorem
def node_h6():
    """H6. Keep the barrier as its width shrinks.

    Claim: A hand proposal extending H: the floor is one, the inner masses are unequal, and the
    outer binding may tend to zero; keep the barrier as the band's width shrinks.

    Children: H61 (open), H62 (open), H63 (open), H64 (open), H65 (open), H66 (open).

    Joined by reading (a hand step, checked by no program): that H61 to H66 keep the barrier
    through the loss of powers of the width, and that H65 turns one physical maximum into a bound
    on all turns (LEAF_B.md, section H6 and H7; note 185).
    """
    return (
        leaf_h61_center_the_action()
        and leaf_h62_slow_equations_to_the_apocentre()
        and leaf_h63_long_period()
        and leaf_h64_carry_h3_and_h4()
        and leaf_h65_one_maximum_bounds_all_turns()
        and leaf_h66_thin_interval()
    )


@theorem
def leaf_h771_pole_order_table():
    """H771 pole-order table for the reflected parabolic chart.

    Leaf of H77. Proof: [h771-pole-order-table.md](../leaves/h771-pole-order-table.md). Its
    program lists no `sorry`; this calls
    `the_two_signed_multipliers_cannot_combine_on_the_quadratic_rows`. What it leaves open is in
    its .md, as joins by reading or as a sibling open leaf.

    Joined by reading: that the called theorems state what H77 takes from this leaf.
    """
    return _h771_pole_order_table.the_two_signed_multipliers_cannot_combine_on_the_quadratic_rows()


@theorem
def leaf_h772_distinct_quadratic_zeros():
    """H772, open: compare poles at distinct quadratic zeros.

    Leaf of H77. Source: [187-b-apsidal-reflection.md](../notes/187-b-apsidal-reflection.md). It
    returns one `sorry` that names the open step in full. To close it, prove it here or in a leaf
    program and call that instead. To split it, make this a node that calls new leaves.
    """
    return sorry(
        "H772: compare poles at distinct quadratic zeros; no leaf exists, and c+ - c- nonzero "
        "is open (h771-pole-order-table.md, section 4)"
    )


@theorem
def leaf_h773_fifth_pole_determinant_independence():
    """h773. Independence of F6 at order six.

    Leaf of H77. Proof:
    [h773-fifth-pole-determinant-independence.md](../leaves/h773-fifth-pole-determinant-independence.md).
    This calls `taylor_functionals_separate_span_from_F6` of its program, which together rest on
    all 1 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what H77 takes from this leaf.
    """
    return _h773_fifth_pole_di.taylor_functionals_separate_span_from_F6()


@theorem
def leaf_h774_apsidal_angle_contradiction():
    """H774. The angle contradiction at an outer apsis.

    Leaf of H77. Proof:
    [h774-apsidal-angle-contradiction.md](../leaves/h774-apsidal-angle-contradiction.md). This
    calls `the_apsidal_family_contradicts_alignment` of its program, which together rest on all 1
    named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what H77 takes from this leaf.
    """
    return _h774_apsidal_angle_c.the_apsidal_family_contradicts_alignment()


@theorem
def leaf_h77_degenerate_apsidal_cases():
    """H77 degenerate apsidal cases.

    Leaf of H77. Proof:
    [h77-degenerate-apsidal-cases.md](../leaves/h77-degenerate-apsidal-cases.md). Its program
    lists no `sorry`; this calls `apsidal_binding_vanishes_only_at_zero_or_parabolic_speed`. What
    it leaves open is in its .md, as joins by reading or as a sibling open leaf.

    Joined by reading: that the called theorems state what H77 takes from this leaf.
    """
    return _h77_degenerate_apsidal_c.apsidal_binding_vanishes_only_at_zero_or_parabolic_speed()


@theorem
def leaf_h77_degenerate_apsidal_cases_plunge_and_order_seven():
    """h77-degenerate-apsidal-cases, open: the low angular momentum plunge of case (c), and the
    order-seven row of the pole table, are open.

    Leaf of H77. Source:
    [h77-degenerate-apsidal-cases.md](../leaves/h77-degenerate-apsidal-cases.md). It returns one
    `sorry` that names the open step in full. To close it, prove it here or in a leaf program and
    call that instead. To split it, make this a node that calls new leaves.
    """
    return sorry(
        "h77-degenerate-apsidal-cases: the low angular momentum plunge of case (c), and the "
        "order-seven row of the pole table, are open; the other cases rest on the open barrier "
        "H4 and on H6"
    )


@theorem
def node_h77():
    """H77. Handle exact outer apsides for separated spin projections.

    Claim: At an exact outer apsis with separated spin projections, the pole argument in the
    common time chart excludes the survivor; the two quadratics must have distinct zeros.

    Children: h771-pole-order-table, H772 (open), h773-fifth-pole-determinant-independence,
    h774-apsidal-angle-contradiction, h77-degenerate-apsidal-cases, h77-degenerate-apsidal-cases
    (open).

    Joined by reading (a hand step, checked by no program): that H771 to H774 and the degenerate
    cases cover every exact apsidal launch (note 187; LEAF_B.md, the paragraph after H7).
    """
    return (
        leaf_h771_pole_order_table()
        and leaf_h772_distinct_quadratic_zeros()
        and leaf_h773_fifth_pole_determinant_independence()
        and leaf_h774_apsidal_angle_contradiction()
        and leaf_h77_degenerate_apsidal_cases()
        and leaf_h77_degenerate_apsidal_cases_plunge_and_order_seven()
    )


@theorem
def leaf_h71_power_of_launch_radius():
    """H71, open: reach any fixed power of the launch radius in one circuit, for polynomial height
    and nonvanishing scaled radial and transverse speeds.

    Leaf of H7. Source: [186-b-rational-returns.md](../notes/186-b-rational-returns.md). It
    returns one `sorry` that names the open step in full. To close it, prove it here or in a leaf
    program and call that instead. To split it, make this a node that calls new leaves.
    """
    return sorry(
        "H71: reach any fixed power of the launch radius in one circuit, for polynomial height "
        "and nonvanishing scaled radial and transverse speeds"
    )


@theorem
def leaf_h72_transport_expansions():
    """H72, open: transport both finite energy expansions back to launch.

    Leaf of H7. Source: [186-b-rational-returns.md](../notes/186-b-rational-returns.md). It
    returns one `sorry` that names the open step in full. To close it, prove it here or in a leaf
    program and call that instead. To split it, make this a node that calls new leaves.
    """
    return sorry("H72: transport both finite energy expansions back to launch")


@theorem
def leaf_h73_height_descent():
    """H73, open: exclude the simultaneous vanishing of both expansions by height descent, with tilt
    and projection bounds.

    Leaf of H7. Source: [186-b-rational-returns.md](../notes/186-b-rational-returns.md). It
    returns one `sorry` that names the open step in full. To close it, prove it here or in a leaf
    program and call that instead. To split it, make this a node that calls new leaves.
    """
    return sorry(
        "H73: exclude the simultaneous vanishing of both expansions by height descent, with "
        "tilt and projection bounds"
    )


@theorem
def leaf_h74_all_time_alternatives():
    """H74, open: deduce the all-time alternatives under NOHIT, deriving the bounds of H71 to H73
    for a putative unbounded recurrent survivor.

    Leaf of H7. Source: [186-b-rational-returns.md](../notes/186-b-rational-returns.md). It
    returns one `sorry` that names the open step in full. To close it, prove it here or in a leaf
    program and call that instead. To split it, make this a node that calls new leaves.
    """
    return sorry(
        "H74: deduce the all-time alternatives under NOHIT, deriving the bounds of H71 to H73 "
        "for a putative unbounded recurrent survivor"
    )


@theorem
def leaf_h75_finite_detection():
    """H75, open: force finite detection when the spin misses its target, excluding the bounded
    survivor and invoking F2.

    Leaf of H7. Source: [186-b-rational-returns.md](../notes/186-b-rational-returns.md). It
    returns one `sorry` that names the open step in full. To close it, prove it here or in a leaf
    program and call that instead. To split it, make this a node that calls new leaves.
    """
    return sorry(
        "H75: force finite detection when the spin misses its target, excluding the bounded "
        "survivor and invoking F2"
    )


@theorem
def leaf_h76_later_excursions():
    """H76, open: bound all later excursions by a power of the launch radius, from the launch height
    bound and H64.

    Leaf of H7. Source: [186-b-rational-returns.md](../notes/186-b-rational-returns.md). It
    returns one `sorry` that names the open step in full. To close it, prove it here or in a leaf
    program and call that instead. To split it, make this a node that calls new leaves.
    """
    return sorry(
        "H76: bound all later excursions by a power of the launch radius, from the launch "
        "height bound and H64"
    )


@theorem
def leaf_h7_effective_threshold_or_impossibility():
    """h7-effective-threshold-or-impossibility. Can the thresholds in H6 and H7 be made effective?.

    Leaf of H7. Proof:
    [h7-effective-threshold-or-impossibility.md](../leaves/h7-effective-threshold-or-impossibility.md).
    This calls `bezout_lowers_dimension_and_multiplies_degree`,
    `descent_runs_on_every_irreducible_subvariety`,
    `no_algebraic_arc_of_the_series_with_all_orders_vanishing`,
    `dynamical_constants_are_explicit` of its program, which together rest on all 4 named
    `sorry`s that the program lists.

    Joined by reading: that the called theorems state what H7 takes from this leaf.
    """
    return (
        _h7_effective_threshold_oi.bezout_lowers_dimension_and_multiplies_degree()
        and _h7_effective_threshold_oi.descent_runs_on_every_irreducible_subvariety()
        and _h7_effective_threshold_oi.no_algebraic_arc_of_the_series_with_all_orders_vanishing()
        and _h7_effective_threshold_oi.dynamical_constants_are_explicit()
    )


@theorem
def node_h7():
    """H7. Exclude that interval on a family of rational inputs.

    Claim: A hand proposal: using the height of the initial fractions only, exclude the thin
    interval of H66 on a family of rational inputs. The thresholds are ineffective.

    Children: H71 (open), H72 (open), H73 (open), H74 (open), H75 (open), H76 (open), H77,
    h7-effective-threshold-or-impossibility.

    Joined by reading (a hand step, checked by no program): that H71 to H77 exclude every
    unbounded recurrent survivor of H66 on the family, and the bounded survivor by F2 (LEAF_B.md,
    section H6 and H7; note 186).
    """
    return (
        leaf_h71_power_of_launch_radius()
        and leaf_h72_transport_expansions()
        and leaf_h73_height_descent()
        and leaf_h74_all_time_alternatives()
        and leaf_h75_finite_detection()
        and leaf_h76_later_excursions()
        and node_h77()
        and leaf_h7_effective_threshold_or_impossibility()
    )
