"""Leaf B proof tree: the root D, and F, Q and T with their parts.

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

_node_b = use("node_b")
_node_po = use("node_po")
_b4_f_foundations_vt = use("../leaves/b4-f-foundations-validated-tracking")
_b4_f_foundations_tkasj = use("../leaves/b4-f-foundations-three-kinds-and-search-joins")
_f2_model_to_code = use("../leaves/f2-model-to-code")
_b4_f_foundations_fcopo = use("../leaves/b4-f-foundations-f3-clearance-of-parabolic-orbits")
_f3_lagrange_test_gap = use("../leaves/f3-lagrange-test-gap")
_f3_allpart_fails_aacc = use("../leaves/f3-allpart-fails-at-any-central-config")
_f3_exact_homothetic_c = use("../leaves/f3-exact-homothetic-clearance")
_f3_no_rational_lc = use("../leaves/f3-no-rational-lagrange-cp")
_f3_cp_structure = use("../leaves/f3-cp-structure")
_f3_never_near_wnpe = use("../leaves/f3-never-near-without-negative-pair-energy")
_f3_pair_tail_integrals = use("../leaves/f3-pair-tail-integrals")
_f3_verdict_semantics_cp = use("../leaves/f3-verdict-semantics-cp")
_f3_no_open_cnec = use("../leaves/f3-no-open-clearance-near-euler-cp")
_b4_t_termination_sl = use("../leaves/b4-t-termination-soundness-ledger")
_t1_sign_and_ev = use("../leaves/t1-sign-and-equality-verifier")
_t1_hypothesis_ledger = use("../leaves/t1-hypothesis-ledger")
_t1_invariant_set_i = use("../leaves/t1-invariant-set-induction")
_b4_t_termination_fvd = use("../leaves/b4-t-termination-finite-validation-dovetail")
_t2_dovetail_semidecision = use("../leaves/t2-dovetail-semidecision")
_t2_finite_checkability_ow = use("../leaves/t2-finite-checkability-of-witnesses")
_b4_t_termination_c = use("../leaves/b4-t-termination-coverage")
_t3_necessary_semidecidability_ = use("../leaves/t3-necessary-semidecidability")


@theorem
def leaf_b4_f_foundations_validated_tracking():
    """b4-f-foundations-validated-tracking: a validated finite-tracking theorem, and the boundary
    decision it cannot supply.

    Leaf of F1, the validated finite-tracking theorem. Proof:
    [b4-f-foundations-validated-tracking.md](../leaves/b4-f-foundations-validated-tracking.md).
    This calls `picard_lindelof_local_existence_and_uniqueness`,
    `the_interval_value_contains_the_range`, `taylor_remainder_with_integral_form`,
    `mean_value_theorem_for_a_C1_crossing`,
    `intermediate_value_theorem_for_a_continuous_crossing`,
    `levi_civita_and_ks_regularize_a_binary_collision`,
    `no_enclosure_rule_decides_a_transcendental_boundary_equality` of its program, which together
    rest on the 6 named `sorry`s that the program lists (J6 is now shown; it rests on J1).

    Joined by reading: that the called theorems state what F1 takes from this leaf.
    """
    return (
        _b4_f_foundations_vt.picard_lindelof_local_existence_and_uniqueness()
        and _b4_f_foundations_vt.the_interval_value_contains_the_range()
        and _b4_f_foundations_vt.taylor_remainder_with_integral_form()
        and _b4_f_foundations_vt.mean_value_theorem_for_a_C1_crossing()
        and _b4_f_foundations_vt.intermediate_value_theorem_for_a_continuous_crossing()
        and _b4_f_foundations_vt.levi_civita_and_ks_regularize_a_binary_collision()
        and _b4_f_foundations_vt.no_enclosure_rule_decides_a_transcendental_boundary_equality()
    )


@theorem
def node_f1():
    """F1. Exact sign and finite tracking.

    Claim: Decide the sign of the energy of an exact rational start (equality first, then a
    strict sign by rational intervals), and track the motion with validated enclosures over any
    finite time.

    Children: b4-f-foundations-validated-tracking.

    Joined by reading (a hand step, checked by no program): that the validated-tracking theorem,
    with the radical sign test of node A, is the whole of F1. The assembly review says that no
    importable theorem yet states F1's missing conclusions (ASSEMBLY-BLOCKER-TABLE.md, row F1).
    """
    return leaf_b4_f_foundations_validated_tracking()


@theorem
def leaf_b4_f_foundations_three_kinds_and_search_joins():
    """b4-f-foundations-three-kinds-and-search-joins.

    Leaf of F2, the three kinds and the search joins. Proof:
    [b4-f-foundations-three-kinds-and-search-joins.md](../leaves/b4-f-foundations-three-kinds-and-search-joins.md).
    Its program lists no `sorry`; this calls
    `the_motion_goes_on_for_ever_under_a_positive_floor`. What it leaves open is in its .md, as
    joins by reading or as a sibling open leaf.

    Joined by reading: that the called theorems state what F2 takes from this leaf.
    """
    return _b4_f_foundations_tkasj.the_motion_goes_on_for_ever_under_a_positive_floor()


@theorem
def leaf_f2_model_to_code():
    """F2, open: certify that the executed HIT/ESC search is the checked formula and returns the
    checked witness.

    Leaf of F2. Source: [ASSEMBLY-BLOCKER-TABLE.md](../leaves/ASSEMBLY-BLOCKER-TABLE.md); proof:
    [f2-model-to-code.md](../leaves/f2-model-to-code.md). This calls
    `the_floor_arithmetic_of_the_restart_model`, `the_executed_search_is_the_checked_formula` of
    its program, which together rest on the 1 named `sorry` that the program lists. Since
    2026-12-17 the integer and floor arithmetic of the restart model is checked there, for every
    bit count and every number of restarts, and the `sorry` keeps the model-to-code reading and
    first-event reachability.

    Joined by reading: that the called theorems state what F2 takes from this leaf.
    """
    return (
        _f2_model_to_code.the_floor_arithmetic_of_the_restart_model()
        and _f2_model_to_code.the_executed_search_is_the_checked_formula()
    )


@theorem
def node_f2():
    """F2. Hit or positive-speed escape.

    Claim: Under a hit, or a positive-speed escape from a bound pair, the corresponding search
    ends with that answer. A positive-speed escape alone does not certify the later clearance of
    the pair.

    Children: b4-f-foundations-three-kinds-and-search-joins, F2 (open).

    Joined by reading (a hand step, checked by no program): that the three kinds and the search
    joins of the leaf are the tests that `any_start` runs (LEAF_B.md, F1 and F2 bullet;
    ASSEMBLY-BLOCKER-TABLE.md, row F2).
    """
    return leaf_b4_f_foundations_three_kinds_and_search_joins() and leaf_f2_model_to_code()


@theorem
def leaf_b4_f_foundations_f3_clearance_of_parabolic_orbits():
    """b4-f-foundations-f3-clearance-of-parabolic-orbits.

    Leaf of F3, the clearance of parabolic orbits. Proof:
    [b4-f-foundations-f3-clearance-of-parabolic-orbits.md](../leaves/b4-f-foundations-f3-clearance-of-parabolic-orbits.md).
    This calls `the_parabolic_minimum_gap_is_attained`, `conditional_report_is_sound`,
    `no_bounded_orbit_at_zero_energy`, `clearance_on_the_residual_branch_is_the_gap_comparison`,
    `effective_clearance_on_the_residual_branch` of its program, which together rest on all 2
    named `sorry`s that the program lists (since 2026-12-17 its three read joins are calls to
    fact_what_is_left).

    Joined by reading: that the called theorems state what F3 takes from this leaf.
    """
    return (
        _b4_f_foundations_fcopo.the_parabolic_minimum_gap_is_attained()
        and _b4_f_foundations_fcopo.conditional_report_is_sound()
        and _b4_f_foundations_fcopo.no_bounded_orbit_at_zero_energy()
        and _b4_f_foundations_fcopo.clearance_on_the_residual_branch_is_the_gap_comparison()
        and _b4_f_foundations_fcopo.effective_clearance_on_the_residual_branch()
    )


@theorem
def leaf_f3_lagrange_test_gap():
    """Lemma f3-lagrange-test-gap (node F3).

    Leaf of F3. Proof: [f3-lagrange-test-gap.md](../leaves/f3-lagrange-test-gap.md). Its program
    lists no `sorry`; this calls `a_rational_grid_has_best_whole_test_ratio_3_over_8`. What it
    leaves open is in its .md, as joins by reading or as a sibling open leaf.

    Joined by reading: that the called theorems state what F3 takes from this leaf.
    """
    return _f3_lagrange_test_gap.a_rational_grid_has_best_whole_test_ratio_3_over_8()


@theorem
def leaf_f3_allpart_fails_at_any_central_config():
    """Lemma f3-allpart-fails-at-any-central-config (node F3).

    Leaf of F3. Proof:
    [f3-allpart-fails-at-any-central-config.md](../leaves/f3-allpart-fails-at-any-central-config.md).
    Its program lists no `sorry`; this calls
    `euler_symmetric_two_inner_pairs_are_alike_and_all_three_fail`. What it leaves open is in its
    .md, as joins by reading or as a sibling open leaf.

    Joined by reading: that the called theorems state what F3 takes from this leaf.
    """
    return _f3_allpart_fails_aacc.euler_symmetric_two_inner_pairs_are_alike_and_all_three_fail()


@theorem
def leaf_f3_exact_homothetic_clearance():
    """F3 leaf: exact clearance on a homothetic parabolic orbit.

    Leaf of F3. Proof:
    [f3-exact-homothetic-clearance.md](../leaves/f3-exact-homothetic-clearance.md). Its program
    lists no `sorry` (since 2026-12-17); this calls `a_is_a_central_configuration`, which shows
    which configurations are central: the equilateral ones, Euler's collinear ones (from
    b4-f-foundations-euler-cc-and-homothetic-clearance, which the program uses), and no others.
    What it leaves open is in its .md, as joins by reading.

    Joined by reading: that the called theorems state what F3 takes from this leaf.
    """
    return _f3_exact_homothetic_c.a_is_a_central_configuration()


@theorem
def leaf_f3_no_rational_lagrange_cp():
    """f3-no-rational-lagrange-cp: a rational equilateral start never has E = 0.

    Leaf of F3. Proof: [f3-no-rational-lagrange-cp.md](../leaves/f3-no-rational-lagrange-cp.md).
    This calls `energy_zero_needs_every_distance_rational_on_examples`,
    `lagrange_start_with_rational_data_never_has_energy_zero` of its program, which together rest
    on the 2 named `sorry`s that the program lists: its descent, and (since 2026-12-17, a call
    instead of a copy) `sqrt_independence` of a1-sqrt-independence, a step of node A.

    Joined by reading: that the called theorems state what F3 takes from this leaf.
    """
    return (
        _f3_no_rational_lc.energy_zero_needs_every_distance_rational_on_examples()
        and _f3_no_rational_lc.lagrange_start_with_rational_data_never_has_energy_zero()
    )


@theorem
def leaf_f3_cp_structure():
    """Leaf f3-cp-structure: completely parabolic orbits at E = 0.

    Leaf of F3. Proof: [f3-cp-structure.md](../leaves/f3-cp-structure.md). Its program lists no
    `sorry`; this calls `radial_law_squared`. What it leaves open is in its .md, as joins by
    reading or as a sibling open leaf.

    Joined by reading: that the called theorems state what F3 takes from this leaf.
    """
    return _f3_cp_structure.radial_law_squared()


@theorem
def leaf_f3_cp_structure_cited_structure():
    """f3-cp-structure, open: the structure of the completely parabolic set at E = 0 (part C) rests
    on the cited theorems H1, H3 and H4, which were not read.

    Leaf of F3. Source: [f3-cp-structure.md](../leaves/f3-cp-structure.md). It returns one
    `sorry` that names the open step in full. To close it, prove it here or in a leaf program and
    call that instead. To split it, make this a node that calls new leaves.
    """
    return sorry(
        "f3-cp-structure: the structure of the completely parabolic set at E = 0 (part C) rests"
        " on the cited theorems H1, H3 and H4, which were not read; and the hypothesis HE' of "
        "part D is open"
    )


@theorem
def leaf_f3_never_near_without_negative_pair_energy():
    """f3-never-near-without-negative-pair-energy.

    Leaf of F3. Proof:
    [f3-never-near-without-negative-pair-energy.md](../leaves/f3-never-near-without-negative-pair-energy.md).
    This calls `spin_tail_is_finite_when_the_pair_grows_slower_than_linearly` of its program,
    which together rest on all 1 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what F3 takes from this leaf.
    """
    return _f3_never_near_wnpe.spin_tail_is_finite_when_the_pair_grows_slower_than_linearly()


@theorem
def leaf_f3_pair_tail_integrals():
    """f3-pair-tail-integrals: how far a loose pair's spin and energy can drift.

    Leaf of F3. Proof: [f3-pair-tail-integrals.md](../leaves/f3-pair-tail-integrals.md). This
    calls `the_tidal_bound_and_the_spin_and_energy_rates`,
    `the_integral_of_the_bound_bounds_the_drift` of its program, which rest on no `sorry` since
    2026-12-18 (since 2026-12-17 the spin and energy rates are checked, and so is the tidal bound,
    in pieces joined by reading, J-tide of the program; since 2026-12-18 the integration of the
    rate bounds and the bootstrap are checked by `lasts`, joined by reading, J-drift).

    Joined by reading: that the called theorems state what F3 takes from this leaf.
    """
    return (
        _f3_pair_tail_integrals.the_tidal_bound_and_the_spin_and_energy_rates()
        and _f3_pair_tail_integrals.the_integral_of_the_bound_bounds_the_drift()
    )


@theorem
def leaf_f3_verdict_semantics_cp():
    """f3-verdict-semantics-cp: what the F3 verdict may say at E = 0.

    Leaf of F3. Proof: [f3-verdict-semantics-cp.md](../leaves/f3-verdict-semantics-cp.md). This
    calls `conditional_report_is_sound`, `no_bounded_orbit_at_zero_energy`,
    `f3_clearance_of_parabolic_orbits` of its program, which together rest on the 2 named
    `sorry`s that the program lists (since 2026-12-17 its two read joins are calls to
    fact_what_is_left). Both are steps of b4-f-foundations-f3-clearance-of-parabolic-orbits
    (the attainment, and `effective_clearance_on_the_residual_branch`): since 2026-12-18 the
    open step of this program is a call to that one, which covers homothetic starts too.

    Joined by reading: that the called theorems state what F3 takes from this leaf.
    """
    return (
        _f3_verdict_semantics_cp.conditional_report_is_sound()
        and _f3_verdict_semantics_cp.no_bounded_orbit_at_zero_energy()
        and _f3_verdict_semantics_cp.f3_clearance_of_parabolic_orbits()
    )


@theorem
def leaf_f3_no_open_clearance_near_euler_cp():
    """f3-no-open-clearance-near-euler-cp: clearance is not open near an Euler CP.

    Leaf of F3. Proof:
    [f3-no-open-clearance-near-euler-cp.md](../leaves/f3-no-open-clearance-near-euler-cp.md).
    This calls `euler_equilibrium_is_hyperbolic_in_the_shape_direction`,
    `unstable_branch_leaves_a_bound_pair_with_small_spin`, `no_open_clearance_near_euler_cp` of
    its program, which together rest on all 3 named `sorry`s that the program lists (since
    2026-12-17 the third is `the_pair_returns_to_its_pericentre_after_the_departure`, and the
    reduction is a join that calls it).

    Joined by reading: that the called theorems state what F3 takes from this leaf.
    """
    return (
        _f3_no_open_cnec.euler_equilibrium_is_hyperbolic_in_the_shape_direction()
        and _f3_no_open_cnec.unstable_branch_leaves_a_bound_pair_with_small_spin()
        and _f3_no_open_cnec.no_open_clearance_near_euler_cp()
    )


@theorem
def node_f3():
    """F3. Zero-energy classification and clearance.

    Claim: On the zero-energy branch, with no hit and no escape with speed to spare, all three
    part; and when the output needs a clearance verdict (no later hit), it is supplied, with a
    finite whole-future certificate for strict clearance and a decision of attained ties m(x) =
    d.

    Children: b4-f-foundations-f3-clearance-of-parabolic-orbits, f3-lagrange-test-gap,
    f3-allpart-fails-at-any-central-config, f3-exact-homothetic-clearance,
    f3-no-rational-lagrange-cp, f3-cp-structure, f3-cp-structure (open),
    f3-never-near-without-negative-pair-energy, f3-pair-tail-integrals, f3-verdict-semantics-cp,
    f3-no-open-clearance-near-euler-cp.

    Joined by reading (a hand step, checked by no program): that the clearance leaf and the f3
    lemmas cover every exact start of the zero-energy branch (LEAF_B.md, F3 bullet;
    ASSEMBLY-BLOCKER-TABLE.md, row F3).
    """
    return (
        leaf_b4_f_foundations_f3_clearance_of_parabolic_orbits()
        and leaf_f3_lagrange_test_gap()
        and leaf_f3_allpart_fails_at_any_central_config()
        and leaf_f3_exact_homothetic_clearance()
        and leaf_f3_no_rational_lagrange_cp()
        and leaf_f3_cp_structure()
        and leaf_f3_cp_structure_cited_structure()
        and leaf_f3_never_near_without_negative_pair_energy()
        and leaf_f3_pair_tail_integrals()
        and leaf_f3_verdict_semantics_cp()
        and leaf_f3_no_open_clearance_near_euler_cp()
    )


@theorem
def node_f():
    """F. Route cases with a finite witness or a settled energy sign.

    Claim: Decide the exact sign of the energy of an exact start; find every hit and every
    positive-speed escape in finite time; and on the zero-energy branch classify the motion and
    supply the clearance verdict.

    Children: F1, F2, F3.

    Joined by reading (a hand step, checked by no program): that F1's exact sign and validated
    tracking are what F2's search and F3's branch need, and that F1 to F3 send every start either
    to an answer or on to Q (negative energy, no hit, no positive-speed departure). LEAF_B.md,
    the F1, F2 and F3 bullets of 'D to Q'.
    """
    return node_f1() and node_f2() and node_f3()


@theorem
def node_q():
    """Q. Separate the remaining negative-energy motions.

    Claim: Under negative energy, no hit and no positive-speed departure, recognize which of B
    (safe and bounded), P (a final zero-speed escape) or O (arbitrarily large returns) holds.

    Children: B, P, O.

    Joined by reading (a hand step, checked by no program): that B, P and O are the alternatives,
    by the classification `general_theorem.what_goes_on_for_ever_is_one_of_three_kinds` (it
    cannot be called here, as the general theorem calls this tree). They are promises for the
    split, not an oracle that a solver has (LEAF_B.md, Q bullet).
    """
    return _node_b.node_b() and _node_po.node_p() and _node_po.node_o()


@theorem
def leaf_b4_t_termination_soundness_ledger():
    """b4-t-termination-soundness-ledger: S+ is the witness format, not the seven classes.

    Leaf of T1, the soundness ledger. Proof:
    [b4-t-termination-soundness-ledger.md](../leaves/b4-t-termination-soundness-ledger.md). This
    calls `the_residual_of_soundness_is_the_witness_format_not_the_seven_true_orbit_classes` of
    its program, which together rest on all 1 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what T1 takes from this leaf.
    """
    return _b4_t_termination_sl.the_residual_of_soundness_is_the_witness_format_not_the_seven_true_orbit_classes()  # noqa: E501


@theorem
def leaf_t1_sign_and_equality_verifier():
    """T1: exact sign and exact equality.

    Leaf of T1. Proof:
    [t1-sign-and-equality-verifier.md](../leaves/t1-sign-and-equality-verifier.md). This calls
    `sqrt_independence_for_zero_test`, `critical_speed_equality_is_not_algebraic` of its program,
    which together rest on the 2 named `sorry`s that the program lists, both of node A and so
    listed once: `sqrt_independence` of a1-sqrt-independence, which
    `sqrt_independence_for_zero_test` calls, and `the_critical_speed_is_not_in_the_table` of
    a5-kepler-state-table, which `critical_speed_equality_is_not_algebraic` calls. The program
    has no named `sorry` of its own since 2026-12-18.

    Joined by reading: that the called theorems state what T1 takes from this leaf, and the
    program's J2-a1 (a1's `sqrt_independence` states the same independence) and J4-a5 (a5's
    record of v* is the same record).
    """
    return (
        _t1_sign_and_ev.sqrt_independence_for_zero_test()
        and _t1_sign_and_ev.critical_speed_equality_is_not_algebraic()
    )


@theorem
def leaf_t1_hypothesis_ledger():
    """T1: the hypothesis ledger.

    Leaf of T1. Proof: [t1-hypothesis-ledger.md](../leaves/t1-hypothesis-ledger.md). This calls
    `under_the_promise_the_ledger_has_no_row_that_is_only_assumed`,
    `under_the_total_reading_the_ledger_has_no_row_that_is_only_assumed` of its program, which
    together rest on all 2 named `sorry`s that the program lists.

    Joined by reading: that the called theorems state what T1 takes from this leaf.
    """
    return (
        _t1_hypothesis_ledger.under_the_promise_the_ledger_has_no_row_that_is_only_assumed()
        and _t1_hypothesis_ledger.under_the_total_reading_the_ledger_has_no_row_that_is_only_assumed()  # noqa: E501
    )


@theorem
def leaf_t1_invariant_set_induction():
    """T1: one induction over trips (safe family, map Phi, margin).

    Leaf of T1. Proof: [t1-invariant-set-induction.md](../leaves/t1-invariant-set-induction.md).
    This calls `the_induction_over_real_states`, `the_unseen_inputs_are_the_leaves` of its
    program, which together rest on the 1 named `sorry` that the program lists, and on its
    join by reading J-IND (the hand induction of the md, section 3).

    Joined by reading: that the called theorems state what T1 takes from this leaf.
    """
    return (
        _t1_invariant_set_i.the_induction_over_real_states()
        and _t1_invariant_set_i.the_unseen_inputs_are_the_leaves()
    )


@theorem
def node_t1():
    """T1. Every accepted certificate implies its stated answer.

    Claim: For a candidate verifier for any output, its hypotheses refer to this exact input and
    its whole relevant future; conditional statements have independent proofs of their
    conditions.

    Children: b4-t-termination-soundness-ledger, t1-sign-and-equality-verifier,
    t1-hypothesis-ledger, t1-invariant-set-induction.

    Joined by reading (a hand step, checked by no program): that the soundness ledger and the t1
    leaves cover each verifier format (ASSEMBLY-BLOCKER-TABLE.md, row T1).
    """
    return (
        leaf_b4_t_termination_soundness_ledger()
        and leaf_t1_sign_and_equality_verifier()
        and leaf_t1_hypothesis_ledger()
        and leaf_t1_invariant_set_induction()
    )


@theorem
def leaf_b4_t_termination_finite_validation_dovetail():
    """b4-t-termination: total finite validators, a dovetailed semidecision, and its obstruction.

    Leaf of T2, the dovetailed semidecision. Proof:
    [b4-t-termination-finite-validation-dovetail.md](../leaves/b4-t-termination-finite-validation-dovetail.md).
    This calls `soundness_of_a_verifier_is_the_t1_obligation` of its program (H_S), which has no
    `sorry` of its own: H_S is T1's claim, so it calls the theorems of T1's four leaves and rests
    on their 6 named `sorry`s, the same steps as under node T1.

    Joined by reading: that the called theorems state what T2 takes from this leaf, and the
    program's J-T1 (H_S is T1's claim for the verifiers of its list).
    """
    return _b4_t_termination_fvd.soundness_of_a_verifier_is_the_t1_obligation()


@theorem
def leaf_t2_dovetail_semidecision():
    """T2: the dovetailed search is a semi-decision.

    Leaf of T2. Proof: [t2-dovetail-semidecision.md](../leaves/t2-dovetail-semidecision.md). This
    calls `soundness_of_a_verifier_and_exclusivity_of_the_answers` of its program, which takes
    H_S from b4-t-termination-finite-validation-dovetail (the same step as in that leaf, which
    rests on the 6 named `sorry`s of T1's leaves) and H_X from that program's theorem
    `the_three_kinds_are_pairwise_disjoint_and_cover`.

    Joined by reading: that the called theorems state what T2 takes from this leaf.
    """
    return _t2_dovetail_semidecision.soundness_of_a_verifier_and_exclusivity_of_the_answers()


@theorem
def leaf_t2_finite_checkability_of_witnesses():
    """T2: finite checkability of witnesses.

    Leaf of T2. Proof:
    [t2-finite-checkability-of-witnesses.md](../leaves/t2-finite-checkability-of-witnesses.md).
    This calls `taylor_recurrence_is_the_derivative_of_the_flow`,
    `picard_inclusion_gives_existence_and_containment`, `interval_extension_encloses_the_range`,
    `validated_chains_exist_with_width_tending_to_zero`,
    `metzler_comparison_gives_forward_invariance_of_a_vector_barrier`,
    `parabolic_infinity_has_an_analytic_stable_manifold_of_codimension_one`,
    `the_stable_manifold_of_parabolic_infinity_accumulates_on_itself`,
    `the_set_of_kind_o_has_empty_interior`,
    `an_algebraic_invariant_variety_carries_an_open_piece_of_kind_p`,
    `the_closed_graph_of_boxes_for_kind_b_and_a_rule_for_kind_o_exist_over_q` of its program,
    which together rest on all 9 named `sorry`s that the program lists: 8 of its own, and
    `validated_step_existence_and_inclusion` of p1-certified-prefix, which
    `picard_inclusion_gives_existence_and_containment` calls since 2026-12-18 (the same step as
    under node P1, so it is listed once); and on its joins by reading J-IA
    (`interval_extension_encloses_the_range`: induction on the build of a box) and J-P1 (p1's
    validated step at t2's polynomial field and box).

    Joined by reading: that the called theorems state what T2 takes from this leaf.
    """
    return (
        _t2_finite_checkability_ow.taylor_recurrence_is_the_derivative_of_the_flow()
        and _t2_finite_checkability_ow.picard_inclusion_gives_existence_and_containment()
        and _t2_finite_checkability_ow.interval_extension_encloses_the_range()
        and _t2_finite_checkability_ow.validated_chains_exist_with_width_tending_to_zero()
        and _t2_finite_checkability_ow.metzler_comparison_gives_forward_invariance_of_a_vector_barrier()  # noqa: E501
        and _t2_finite_checkability_ow.parabolic_infinity_has_an_analytic_stable_manifold_of_codimension_one()  # noqa: E501
        and _t2_finite_checkability_ow.the_stable_manifold_of_parabolic_infinity_accumulates_on_itself()  # noqa: E501
        and _t2_finite_checkability_ow.the_set_of_kind_o_has_empty_interior()
        and _t2_finite_checkability_ow.an_algebraic_invariant_variety_carries_an_open_piece_of_kind_p()  # noqa: E501
        and _t2_finite_checkability_ow.the_closed_graph_of_boxes_for_kind_b_and_a_rule_for_kind_o_exist_over_q()  # noqa: E501
    )


@theorem
def node_t2():
    """T2. Finite enumeration and validation.

    Claim: Dovetail all searches by code length and running time; check each returned witness in
    finitely many operations; no branch waits for a failed search to end.

    Children: b4-t-termination-finite-validation-dovetail, t2-dovetail-semidecision,
    t2-finite-checkability-of-witnesses.

    Joined by reading (a hand step, checked by no program): that the dovetail and the finite
    checks are the procedure T needs (ASSEMBLY-BLOCKER-TABLE.md, row T2).
    """
    return (
        leaf_b4_t_termination_finite_validation_dovetail()
        and leaf_t2_dovetail_semidecision()
        and leaf_t2_finite_checkability_of_witnesses()
    )


@theorem
def leaf_b4_t_termination_coverage():
    """b4-t-termination-coverage: T3, coverage of every rational input (escalated).

    Leaf of T3, coverage of every rational input. Proof:
    [b4-t-termination-coverage.md](../leaves/b4-t-termination-coverage.md). This calls
    `chazy_trichotomy_on_X`, `witness_search_is_semidecision`, `flow_computable_on_X`,
    `escape_two_quantifiers`, `reduced_herman_on_M_full`, `h0_Mc`,
    `vx_is_computable_from_the_start`, `no_certificate_outside_kepler_homographic_sitnikov`,
    `um_universal_machine_in_flow`, `robust_scheme_incompleteness_input_N27`,
    `a_fixed_finite_machine_can_have_undecidable_finite_input_behaviour` of its program, which
    together rest on all 10 named `sorry`s that the program lists: 7 of its own, and 3 that
    `flow_computable_on_X` reaches through t3-necessary-semidecidability and
    t2-finite-checkability-of-witnesses (the same steps as under T2, so each is listed once; one
    of them is p1-certified-prefix's validated step, which t2 calls since 2026-12-18).
    `chazy_trichotomy_on_X` and `escape_two_quantifiers` rest on no `sorry`, and
    `robust_scheme_incompleteness_input_N27` calls `witness_search_is_semidecision`.

    Joined by reading: that the called theorems state what T3 takes from this leaf, the
    program's J-dup (the three steps taken from t3-necessary-semidecidability state the same) and
    J-E (Theorem E of r2-g9-t3-hardness-or-collapse, read and checked in its md, section 9).
    """
    return (
        _b4_t_termination_c.chazy_trichotomy_on_X()
        and _b4_t_termination_c.witness_search_is_semidecision()
        and _b4_t_termination_c.flow_computable_on_X()
        and _b4_t_termination_c.escape_two_quantifiers()
        and _b4_t_termination_c.reduced_herman_on_M_full()
        and _b4_t_termination_c.h0_Mc()
        and _b4_t_termination_c.vx_is_computable_from_the_start()
        and _b4_t_termination_c.no_certificate_outside_kepler_homographic_sitnikov()
        and _b4_t_termination_c.um_universal_machine_in_flow()
        and _b4_t_termination_c.robust_scheme_incompleteness_input_N27()
        and _b4_t_termination_c.a_fixed_finite_machine_can_have_undecidable_finite_input_behaviour()
    )


@theorem
def leaf_t3_necessary_semidecidability():
    """t3: what a decision method needs, and the arithmetical class of each kind.

    Leaf of T3. Proof:
    [t3-necessary-semidecidability.md](../leaves/t3-necessary-semidecidability.md). This calls
    `flow_computable_on_X`, `escape_two_quantifiers`, `chazy_trichotomy_on_X` of its program,
    which has no `sorry` of its own: `flow_computable_on_X` rests on the 3 named `sorry`s that
    the theorems of t2-finite-checkability-of-witnesses it calls rest on (the same steps as under
    T2; one is p1-certified-prefix's validated step, which t2 calls since 2026-12-18), and the
    other two call checked theorems of `fact_what_is_left`.

    Joined by reading: that the called theorems state what T3 takes from this leaf, and the
    program's J1-T2, J2-W and J3-W (its md, section 9).
    """
    return (
        _t3_necessary_semidecidability_.flow_computable_on_X()
        and _t3_necessary_semidecidability_.escape_two_quantifiers()
        and _t3_necessary_semidecidability_.chazy_trichotomy_on_X()
    )


@theorem
def node_t3():
    """T3. Coverage of every remaining rational input.

    Claim: For the actual verifier list, at least one valid certificate exists for every input.

    Children: b4-t-termination-coverage, t3-necessary-semidecidability.

    Joined by reading (a hand step, checked by no program): that coverage by B, P and O
    certificates is coverage of every input that reaches Q (ASSEMBLY-BLOCKER-TABLE.md, row T3;
    CORE-c4-t3.md).
    """
    return leaf_b4_t_termination_coverage() and leaf_t3_necessary_semidecidability()


@theorem
def node_t():
    """T. Combine sound certificates with a proof of termination.

    Claim: Every accepted certificate implies its answer (T1); the certificates are enumerated
    and checked in finite time, dovetailed so that no branch waits on a failed search (T2); and
    every remaining rational input has at least one valid certificate (T3).

    Children: T1, T2, T3.

    Joined by reading (a hand step, checked by no program): that T1 to T3 together give a
    procedure that halts on every input with a true answer (LEAF_B.md, 'P, O and termination').
    """
    return node_t1() and node_t2() and node_t3()


@theorem
def node_d():
    """D. Decide every required fate in finite time.

    Claim: For every exact start (rational masses, positions, velocities, gravity and hit
    distance, as in `what_is_left_is_open`) with energy of 0 or below, a finite calculation tells
    whether the three stay within some size, or one leaves with no speed to spare, or one swings
    out for ever. Asymmetric data and all three choices of the far body are allowed. Finite
    integration is evidence only up to its certified end, unless joined to a theorem about the
    future.

    Children: F, Q, T.

    Joined by reading (a hand step, checked by no program): f settles the energy sign, the cases
    with a finite witness (a hit, a positive-speed escape) and the zero-energy branch. Q splits
    what is left at negative energy into B, P and O, each recognized by a sound certificate. T
    dovetails those certificate searches into one procedure that ends on every input. That these
    cover every start, and that their outputs make up the answer that D asks for, is a hand step
    (LEAF_B.md, 'D to Q').
    """
    return node_f() and node_q() and node_t()
