"""Leaf B proof tree: M and its parts M0, M1, M2.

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

_node_h = use("node_h")
_m0_confinement_bound = use("../leaves/m0-confinement-bound")
_m0_pair_floor_from_spin = use("../leaves/m0-pair-floor-from-spin")
_m0_dichotomy_last_trip = use("../leaves/m0-dichotomy-last-trip")
_m0_recurrence_excludes_n = use("../leaves/m0-recurrence-excludes-nothing")
_m0_tail_spin_floor = use("../leaves/m0-tail-spin-floor")
_m1o_quadrupole_secular_c = use("../leaves/m1o-quadrupole-secular-classification")
_m1o_equal_mass_ov = use("../leaves/m1o-equal-mass-octupole-vanishing")
_m1o_reentry_same_pgf = use("../leaves/m1o-reentry-same-pair-gap-floor")
_m1o_no_summable_shortcut = use("../leaves/m1o-no-summable-shortcut")
_m1o_equal_mass_cl = use("../leaves/m1o-equal-mass-circular-launch")
_m1o_outside_band_l = use("../leaves/m1o-outside-band-lyapunov")
_m1o_trip_map_normal_form = use("../leaves/m1o-trip-map-normal-form")
_m1o_trip_net_si = use("../leaves/m1o-trip-net-signed-invariant")
_b4_m1_margin_amibd = use("../leaves/b4-m1-margin-a2-margin-iff-bounded-diameter")
_b4_m1_margin_crptlapc = use("../leaves/b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes")
_m2_turn_margin_formula = use("../leaves/m2-turn-margin-formula")
_m2_gate_exact_decision = use("../leaves/m2-gate-exact-decision")
_m2_frozen_reduces_to_m1 = use("../leaves/m2-frozen-reduces-to-M1")
_m2_infinite_switches_t = use("../leaves/m2-infinite-switches-time")
_m2_band_transfer = use("../leaves/m2-band-transfer")


@theorem
def leaf_m0_confinement_bound():
    """Leaf m0-confinement-bound: the tail lies in an explicit compact set.

    Leaf of M0. Proof: [m0-confinement-bound.md](../leaves/m0-confinement-bound.md). Its program
    lists no `sorry`; this calls `the_whole_lemma`. What it leaves open is in its .md, as joins
    by reading or as a sibling open leaf.

    Joined by reading: that the called theorems state what M0 takes from this leaf.
    """
    return _m0_confinement_bound.the_whole_lemma()


@theorem
def leaf_m0_pair_floor_from_spin():
    """m0-pair-floor-from-spin.

    Leaf of M0. Proof: [m0-pair-floor-from-spin.md](../leaves/m0-pair-floor-from-spin.md). Its
    program lists no `sorry`; this calls `spin_lower_bound_gives_distance_floor`. What it leaves
    open is in its .md, as joins by reading or as a sibling open leaf.

    Joined by reading: that the called theorems state what M0 takes from this leaf.
    """
    return _m0_pair_floor_from_spin.spin_lower_bound_gives_distance_floor()


@theorem
def leaf_m0_pair_floor_from_spin_eps_sign():
    """m0-pair-floor-from-spin, open: eps <= 0 on the whole interval, which the pair floor from spin
    needs, is not derived.

    Leaf of M0. Source: [m0-pair-floor-from-spin.md](../leaves/m0-pair-floor-from-spin.md). Since
    2026-12-18 this calls `the_open_core` of m0-tail-spin-floor, whose open step states, with a
    floor on the pair spin, eps <= 0 for the close pair at every near-encounter of the tail
    [t0, infinity).

    Joined by reading: M0 uses the pair floor only at the near-encounters of the tail
    (m0-tail-spin-floor.md section 7, item 5), and the floor needs eps <= 0 only at the time where
    it gives the floor (`floor_non_strict` and `spin_lower_bound_gives_distance_floor` take it at
    one time). So the interval here is a near-encounter of the tail, where `the_open_core` states
    eps <= 0.
    """
    return _m0_tail_spin_floor.the_open_core()


@theorem
def leaf_m0_dichotomy_last_trip():
    """Leaf m0-dichotomy-last-trip: the last trip, and M0 as an infinite compact tail.

    Leaf of M0. Proof: [m0-dichotomy-last-trip.md](../leaves/m0-dichotomy-last-trip.md). This
    calls `the_last_trip_dichotomy` of its program, which rests on the 2 named `sorry`s that the
    program lists: since 2026-12-18 they are J4 and J5 of b4-f-foundations-validated-tracking (the
    mean value and intermediate value theorems, open under F1); the program has none of its own.

    Joined by reading: that the called theorems state what M0 takes from this leaf.
    """
    return _m0_dichotomy_last_trip.the_last_trip_dichotomy()


@theorem
def leaf_m0_recurrence_excludes_nothing():
    """m0-recurrence-excludes-nothing: recurrence and virial do not discharge M0.

    Leaf of M0. Proof:
    [m0-recurrence-excludes-nothing.md](../leaves/m0-recurrence-excludes-nothing.md). This calls
    `recurrence_needs_a_finite_invariant_measure_that_is_not_shown`,
    `every_rational_start_is_in_a_null_set`,
    `a_rational_start_that_is_not_confined_exists_next_to_a_confined_one` of its program, which
    together rest on the 3 named `sorry`s that the program lists: since 2026-12-18 one of them is
    `countable_change_keeps_null` of r7-soft-exclusion-impossible (open under R), which
    `every_rational_start_is_in_a_null_set` calls.

    Joined by reading: that the called theorems state what M0 takes from this leaf.
    """
    return (
        _m0_recurrence_excludes_n.recurrence_needs_a_finite_invariant_measure_that_is_not_shown()
        and _m0_recurrence_excludes_n.every_rational_start_is_in_a_null_set()
        and _m0_recurrence_excludes_n.a_rational_start_that_is_not_confined_exists_next_to_a_confined_one()  # noqa: E501
    )


@theorem
def leaf_m0_tail_spin_floor():
    """m0-tail-spin-floor: the infinite compact tail, and what a certificate J can be.

    Leaf of M0. Proof: [m0-tail-spin-floor.md](../leaves/m0-tail-spin-floor.md). This calls
    `liouville_measure_is_invariant`, `only_collisions_stop_the_flow`,
    `min_gap_is_continuous_through_collision`, `the_open_core` of its program, which together
    rest on the 4 named `sorry`s that the program lists: since 2026-12-18 one of them is J3 of
    s2-compact-spin-bootstrap (open under S2), which `only_collisions_stop_the_flow` calls.

    Joined by reading: that the called theorems state what M0 takes from this leaf.
    """
    return (
        _m0_tail_spin_floor.liouville_measure_is_invariant()
        and _m0_tail_spin_floor.only_collisions_stop_the_flow()
        and _m0_tail_spin_floor.min_gap_is_continuous_through_collision()
        and _m0_tail_spin_floor.the_open_core()
    )


@theorem
def node_m0():
    """M0. No more distant excursions.

    Claim: With no later passage beyond S_1, prove confinement for all later times and still
    prove S2. Silence from an event search does not prove this case.

    Children: m0-confinement-bound, m0-pair-floor-from-spin, m0-pair-floor-from-spin (open),
    m0-dichotomy-last-trip, m0-recurrence-excludes-nothing, m0-tail-spin-floor.

    Joined by reading (a hand step, checked by no program): that confinement and the floor on the
    infinite compact tail are the whole of M0 (LEAF_B.md, row M0).
    """
    return (
        leaf_m0_confinement_bound()
        and leaf_m0_pair_floor_from_spin()
        and leaf_m0_pair_floor_from_spin_eps_sign()
        and leaf_m0_dichotomy_last_trip()
        and leaf_m0_recurrence_excludes_nothing()
        and leaf_m0_tail_spin_floor()
    )


@theorem
def leaf_m1o_quadrupole_secular_classification():
    """Lemma m1o-quadrupole-secular-classification (node M1, kind textbook).

    Leaf of M1. Proof:
    [m1o-quadrupole-secular-classification.md](../leaves/m1o-quadrupole-secular-classification.md).
    This calls `torque_is_phi_omega`, `classification_rests_on` of its program, which together
    rest on all 4 named `sorry`s that the program lists (`torque_is_phi_omega` is shown for every
    state, with no `sorry`).

    Joined by reading: that the called theorems state what M1 takes from this leaf.
    """
    return (
        _m1o_quadrupole_secular_c.torque_is_phi_omega()
        and _m1o_quadrupole_secular_c.classification_rests_on()
    )


@theorem
def leaf_m1o_equal_mass_octupole_vanishing():
    """Leaf m1o-equal-mass-octupole-vanishing: equal masses and the trip torque.

    Leaf of M1. Proof:
    [m1o-equal-mass-octupole-vanishing.md](../leaves/m1o-equal-mass-octupole-vanishing.md). This
    calls
    `the_net_change_over_one_trip_has_no_r_to_the_minus_four_term_and_is_fixed_at_r_to_the_minus_five`
    of its program, which together rest on all 2 named `sorry`s that the program lists (the
    Poisson brackets of s and A are shown for every Kepler state, with no `sorry`).

    Joined by reading: that the called theorems state what M1 takes from this leaf.
    """
    return _m1o_equal_mass_ov.the_net_change_over_one_trip_has_no_r_to_the_minus_four_term_and_is_fixed_at_r_to_the_minus_five()  # noqa: E501


@theorem
def leaf_m1o_reentry_same_pair_gap_floor():
    """m1o-reentry-same-pair-gap-floor: same-pair re-entry.

    Leaf of M1. Proof:
    [m1o-reentry-same-pair-gap-floor.md](../leaves/m1o-reentry-same-pair-gap-floor.md). This
    calls `c_k_bounds_of_the_launch_to_reentry_map`,
    `the_inbound_crossing_is_a_launch_of_the_next_trip`,
    `per_trip_losses_combine_to_a_common_margin` of its program, which together rest on the 3
    named `sorry`s that the program lists: since 2026-12-18 one of them is c2's
    `the_compact_phase_pair_identity`.

    Joined by reading: that the called theorems state what M1 takes from this leaf.
    """
    return (
        _m1o_reentry_same_pgf.c_k_bounds_of_the_launch_to_reentry_map()
        and _m1o_reentry_same_pgf.the_inbound_crossing_is_a_launch_of_the_next_trip()
        and _m1o_reentry_same_pgf.per_trip_losses_combine_to_a_common_margin()
    )


@theorem
def leaf_m1o_no_summable_shortcut():
    """m1o-no-summable-shortcut: no summability proof closes M1.

    Leaf of M1. Proof: [m1o-no-summable-shortcut.md](../leaves/m1o-no-summable-shortcut.md). This
    calls `divergence_for_every_unbounded_growth_rate_of_the_partial_sums`,
    `sign_pattern_with_unbounded_oscillation`, `a_real_orbit_realises_a_divergent_member` of its
    program, which together rest on the 1 named `sorry` that the program lists
    (`divergence_for_every_unbounded_growth_rate_of_the_partial_sums` is shown, and since
    2026-12-18 `sign_pattern_with_unbounded_oscillation` too, with no `sorry`).

    Joined by reading: that the called theorems state what M1 takes from this leaf.
    """
    return (
        _m1o_no_summable_shortcut.divergence_for_every_unbounded_growth_rate_of_the_partial_sums()
        and _m1o_no_summable_shortcut.sign_pattern_with_unbounded_oscillation()
        and _m1o_no_summable_shortcut.a_real_orbit_realises_a_divergent_member()
    )


@theorem
def leaf_m1o_equal_mass_circular_launch():
    """m1o-equal-mass-circular-launch: equal masses at a circular limit.

    Leaf of M1. Proof:
    [m1o-equal-mass-circular-launch.md](../leaves/m1o-equal-mass-circular-launch.md). This calls
    `corrected_lemma_L_at_equal_masses` of its program, which together rest on all 6 named
    `sorry`s that the program lists.

    Joined by reading: that the called theorems state what M1 takes from this leaf.
    """
    return _m1o_equal_mass_cl.corrected_lemma_L_at_equal_masses()


@theorem
def leaf_m1o_outside_band_lyapunov():
    """m1o-outside-band-lyapunov: common-margin transfer outside the polar band.

    Leaf of M1. Proof: [m1o-outside-band-lyapunov.md](../leaves/m1o-outside-band-lyapunov.md).
    This calls `budget_is_exhausted_for_every_budget`, `invariant_circle_exists_in_the_trip_map`,
    `exact_start_lies_on_such_a_set` of its program, which together rest on all 2 named `sorry`s
    that the program lists.

    Joined by reading: that the called theorems state what M1 takes from this leaf.
    """
    return (
        _m1o_outside_band_l.budget_is_exhausted_for_every_budget()
        and _m1o_outside_band_l.invariant_circle_exists_in_the_trip_map()
        and _m1o_outside_band_l.exact_start_lies_on_such_a_set()
    )


@theorem
def leaf_m1o_trip_map_normal_form():
    """m1o-trip-map-normal-form: a normal form for the one-trip map.

    Leaf of M1. Proof: [m1o-trip-map-normal-form.md](../leaves/m1o-trip-map-normal-form.md). This
    calls `far_leg_normal_form_to_every_order`, `compact_phase_is_not_removable_by_averaging`,
    `next_launch_map_regularity` of its program, which together rest on all 3 named `sorry`s that
    the program lists.

    Joined by reading: that the called theorems state what M1 takes from this leaf.
    """
    return (
        _m1o_trip_map_normal_form.far_leg_normal_form_to_every_order()
        and _m1o_trip_map_normal_form.compact_phase_is_not_removable_by_averaging()
        and _m1o_trip_map_normal_form.next_launch_map_regularity()
    )


@theorem
def leaf_m1o_trip_net_signed_invariant():
    """Lemma m1o-trip-net-signed-invariant (node M1, kind new-math).

    Leaf of M1. Proof:
    [m1o-trip-net-signed-invariant.md](../leaves/m1o-trip-net-signed-invariant.md). This calls
    `boundary_term_dominates`, `normalised_action_net_change_is_exponentially_small` of its
    program, which together rest on all 2 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what M1 takes from this leaf.
    """
    return (
        _m1o_trip_net_si.boundary_term_dominates()
        and _m1o_trip_net_si.normalised_action_net_change_is_exponentially_small()
    )


@theorem
def leaf_b4_m1_margin_a2_margin_iff_bounded_diameter():
    """b4-m1-margin-a2: a uniform turn margin is exactly bounded diameter with a strict gap floor.

    Leaf of M1, margin iff bounded diameter. Proof:
    [b4-m1-margin-a2-margin-iff-bounded-diameter.md](../leaves/b4-m1-margin-a2-margin-iff-bounded-diameter.md).
    This calls `DR_uniform_in_B`, `one_period_osculating_proximity` of its program, which
    together rest on the 3 named `sorry`s that the program lists: since 2026-12-17
    `DR_uniform_in_B` calls `dr_uniform_in_B` of b4-m1-margin-c1-drift-uniform-in-b, whose
    `calculus_segment_bounds` calls s1-tidal-force-and-potential-bounds-general, so two of them
    are that leaf's (open under S1).

    Joined by reading: that the called theorems state what M1 takes from this leaf, and the
    program's J-DR (c1's theorem is the DR of the launch margin).
    """
    return (
        _b4_m1_margin_amibd.DR_uniform_in_B()
        and _b4_m1_margin_amibd.one_period_osculating_proximity()
    )


@theorem
def leaf_b4_m1_margin_c2_reentry_per_trip_loss_and_pair_changes():
    """b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes.

    Leaf of M1, per-trip loss and pair changes. Proof:
    [b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes.md](../leaves/b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes.md).
    This calls `the_compact_phase_pair_identity`,
    `energy_exponent_three_sharpness_needs_the_averaged_remainder`,
    `launch_map_uniform_polynomial_bound`, `finite_changes_on_ungated_levels` of its program,
    which together rest on all 4 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what M1 takes from this leaf.
    """
    return (
        _b4_m1_margin_crptlapc.the_compact_phase_pair_identity()
        and _b4_m1_margin_crptlapc.energy_exponent_three_sharpness_needs_the_averaged_remainder()
        and _b4_m1_margin_crptlapc.launch_map_uniform_polynomial_bound()
        and _b4_m1_margin_crptlapc.finite_changes_on_ungated_levels()
    )


@theorem
def node_m1():
    """M1. Same inner pair on consecutive trips.

    Claim: With the same binary and a returning visit, propagate membership through re-entry and
    the next launch, preserving one common margin. A sum of independent absolute error bounds can
    diverge.

    Children: H, H6, H7, m1o-quadrupole-secular-classification,
    m1o-equal-mass-octupole-vanishing, m1o-reentry-same-pair-gap-floor, m1o-no-summable-shortcut,
    m1o-equal-mass-circular-launch, m1o-outside-band-lyapunov, m1o-trip-map-normal-form,
    m1o-trip-net-signed-invariant, b4-m1-margin-a2-margin-iff-bounded-diameter,
    b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes.

    Joined by reading (a hand step, checked by no program): that H (one energy interval of outer
    binding), H6 and H7 (binding that tends to zero) and the m1o leaves cover every same-pair
    trip, inside and outside the polar band, for equal and unequal inner masses (LEAF_B.md, row
    M1 and section H; CORE-c2-m1.md). H6 and H7 are placed here because LEAF_B.md gives them as
    extensions of H and no parent of their own.
    """
    return (
        _node_h.node_h()
        and _node_h.node_h6()
        and _node_h.node_h7()
        and leaf_m1o_quadrupole_secular_classification()
        and leaf_m1o_equal_mass_octupole_vanishing()
        and leaf_m1o_reentry_same_pair_gap_floor()
        and leaf_m1o_no_summable_shortcut()
        and leaf_m1o_equal_mass_circular_launch()
        and leaf_m1o_outside_band_lyapunov()
        and leaf_m1o_trip_map_normal_form()
        and leaf_m1o_trip_net_signed_invariant()
        and leaf_b4_m1_margin_a2_margin_iff_bounded_diameter()
        and leaf_b4_m1_margin_c2_reentry_per_trip_loss_and_pair_changes()
    )


@theorem
def leaf_m2_turn_margin_formula():
    """m2-turn-margin-formula: the margin at a turn and the size R.

    Leaf of M2. Proof: [m2-turn-margin-formula.md](../leaves/m2-turn-margin-formula.md). Its
    program lists no `sorry`; this calls `jacobi_split`, `tide_is_small`. What it leaves open is
    in its .md, as joins by reading.

    Joined by reading: that the called theorems state what M2 takes from this leaf.
    """
    return _m2_turn_margin_formula.jacobi_split() and _m2_turn_margin_formula.tide_is_small()


@theorem
def leaf_m2_gate_exact_decision():
    """M2 gate decision for every exact input and every middle body.

    Leaf of M2. Proof: [m2-gate-exact-decision.md](../leaves/m2-gate-exact-decision.md). This
    calls `note_107_mechanics`, `what_is_left_after_the_gate_is_not_shown_here` of its program,
    which together rest on the 1 named `sorry` that the program lists (`note_107_mechanics` is
    shown for every state by `m2-note-107-gate`, with no `sorry`).

    Joined by reading: that the called theorems state what M2 takes from this leaf.
    """
    return (
        _m2_gate_exact_decision.note_107_mechanics()
        and _m2_gate_exact_decision.what_is_left_after_the_gate_is_not_shown_here()
    )


@theorem
def leaf_m2_frozen_reduces_to_m1():
    """m2-frozen-reduces-to-M1: after the gate freezes the pair.

    Leaf of M2. Proof: [m2-frozen-reduces-to-M1.md](../leaves/m2-frozen-reduces-to-M1.md). This
    calls `note_107_gate_and_concavity`, `case_two_has_no_diameter_bound`,
    `m1_fixed_pair_diameter` of its program, which together rest on all 3 named `sorry`s that the
    program lists (sections 1 and 2 of note 107 are shown by `m2-note-107-gate`; its section 4 is
    the sorry of `note_107_gate_and_concavity`).

    Joined by reading: that the called theorems state what M2 takes from this leaf.
    """
    return (
        _m2_frozen_reduces_to_m1.note_107_gate_and_concavity()
        and _m2_frozen_reduces_to_m1.case_two_has_no_diameter_bound()
        and _m2_frozen_reduces_to_m1.m1_fixed_pair_diameter()
    )


@theorem
def leaf_m2_infinite_switches_time():
    """m2-infinite-switches-time: a switch of side costs time with jk bound.

    Leaf of M2. Proof: [m2-infinite-switches-time.md](../leaves/m2-infinite-switches-time.md).
    This calls `jacobi_split`, `note_107_gate`, `switches_versus_turns_beyond_S1` of its program,
    which together rest on the 1 named `sorry` that the program lists (`note_107_gate` is shown
    for every state by `m2-note-107-gate`, with no `sorry`).

    Joined by reading: that the called theorems state what M2 takes from this leaf.
    """
    return (
        _m2_infinite_switches_t.jacobi_split()
        and _m2_infinite_switches_t.note_107_gate()
        and _m2_infinite_switches_t.switches_versus_turns_beyond_S1()
    )


@theorem
def leaf_m2_band_transfer():
    """m2-band-transfer: carrying the margin across a change of binary.

    Leaf of M2. Proof: [m2-band-transfer.md](../leaves/m2-band-transfer.md). This calls
    `the_example_state_lies_on_a_safe_orbit_with_an_earlier_turn_of_margin_e`,
    `the_gate_forces_y_below_t_in_the_band`, `the_sandwich_holds_at_every_turn_beyond_S1`,
    `a_uniform_psi_of_e_over_all_orbits_of_one_level_excludes_unbounded_returns`,
    `the_carry_across_one_compact_stretch_for_a_given_orbit` of its program, which together rest
    on all 3 named `sorry`s that the program lists (`the_gate_forces_y_below_t_in_the_band` is
    shown for every state by `m2-note-107-gate`, and since 2026-12-18 the turn hypotheses of
    `the_sandwich_holds_at_every_turn_beyond_S1` from `fact_what_is_left`, with no `sorry`).

    Joined by reading: that the called theorems state what M2 takes from this leaf.
    """
    return (
        _m2_band_transfer.the_example_state_lies_on_a_safe_orbit_with_an_earlier_turn_of_margin_e()
        and _m2_band_transfer.the_gate_forces_y_below_t_in_the_band()
        and _m2_band_transfer.the_sandwich_holds_at_every_turn_beyond_S1()
        and _m2_band_transfer.a_uniform_psi_of_e_over_all_orbits_of_one_level_excludes_unbounded_returns()  # noqa: E501
        and _m2_band_transfer.the_carry_across_one_compact_stretch_for_a_given_orbit()
    )


@theorem
def node_m2():
    """M2. Changes of the inner pair.

    Claim: Carry the same margin across every change of the nearest binary, or rule the changes
    out.

    Children: m2-turn-margin-formula, m2-gate-exact-decision, m2-frozen-reduces-to-M1,
    m2-infinite-switches-time, m2-band-transfer.

    Joined by reading (a hand step, checked by no program): that the gate, the frozen case and
    the band transfer cover every change (LEAF_B.md, row M2).
    """
    return (
        leaf_m2_turn_margin_formula()
        and leaf_m2_gate_exact_decision()
        and leaf_m2_frozen_reduces_to_m1()
        and leaf_m2_infinite_switches_time()
        and leaf_m2_band_transfer()
    )


@theorem
def node_m():
    """M. Keep a common positive margin on all turns.

    Claim: One positive lower bound on u (the energy of the inner pair minus the total energy)
    holds at every turn.

    Children: M0, M1, M2.

    Joined by reading (a hand step, checked by no program): that every later time has no more
    distant excursions (M0), or the same inner pair on consecutive trips (M1), or a change of
    inner pair (M2), and that the three margins combine to one (LEAF_B.md, 'B to the encounter
    problems').
    """
    return node_m0() and node_m1() and node_m2()
