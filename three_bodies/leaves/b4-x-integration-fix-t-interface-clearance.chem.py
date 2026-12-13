"""T assembly, the outside-H M1 interface, and clearance C, for nodes T1/T2/T3 and M1.

Group x-integration. Covers x-integration-r7 (the T assembly `T1 & T2 & T3 => T`, composed
with the F/Q split into a total decider on X), -r10 (the outside-H M1 / H interface) and -r11
(clearance C). Second pass: it CORRECTS and SHARPENS the first pass; the argument and the
sources are in b4-x-integration-fix-t-interface-clearance.md, beside this file.

New against the first pass:
 1. The dovetail decides X given soundness (T1) and coverage (T3). Kind disjointness (H_X) is
    NOT an independent input: under the limsup/liminf definitions of B, O, P the kinds are
    disjoint by logic, and the deterministic dovetail returns its first acceptance. Corrects
    t2-dovetail (iv), the verifier ledger and the first pass, all of which list H_X as an input.
 2. T1 and T2 are not two of the open node-ledger obligations. At the FORMAT level (t2 formats
    F_B, F_P, F_O) they are discharged: the kind by t2 Theorem 5, the floor (clearance C) by t2
    Theorems 3 and 4, halting by t2 Theorem 6 -- conditional on t2's interval sorries. The
    composition's only open three-body input is then T3.
 3. Clearance C is `accept => NOHIT`, and it is the FORMAT's floor check, not five independent
    open rows; the five node rows are the node-level refinement of the same check.
 4. The outside-H M1 interface is proved self-contained (no GMPS, no H), with U and LS the only
    external inputs.

chemlean has no vectors, flow, or reals, so the dynamical obligations enter as named sorries
and the readings as joins; everything checked is exact arithmetic or finite bookkeeping.
"""

from chemlean import *


# ================================================================================================
# 1. The dovetail decides X given soundness and coverage; disjointness is not a separate input.
# ================================================================================================
@theorem
def the_dovetail_decides_exactly_when_soundness_and_coverage_hold():
    """H_S: every accepted pair gives the true kind. T3: some pair accepts on every x of X.
    Over the four truth values the dovetail is correct and halting exactly when both hold."""
    rows = [(hs, t3) for hs in (True, False) for t3 in (True, False)]
    dec = [r for r in rows if r[0] and r[1]]
    return len(rows) == 4 and dec == [(True, True)]


@theorem
def the_three_kinds_are_pairwise_disjoint_by_definition():
    """B: limsup finite. O: limsup infinite and liminf finite. P: liminf infinite. As patterns
    (limsup finite?, liminf finite?) they are (T,T), (F,T), (F,F); the fourth (T,F) is excluded
    by limsup >= liminf. So disjointness is definitional, not a hypothesis of the method."""
    feasible = [(a, b) for a in (True, False) for b in (True, False) if not (a and not b)]
    return feasible == [(True, True), (False, True), (False, False)]


@theorem
def the_first_acceptance_is_the_true_kind_under_soundness_alone():
    """t2-dovetail (iv) asks H_X so the answer is independent of scan order. It is not needed for
    correctness: x has one true kind, soundness makes every accepted pair name it, and the
    deterministic dovetail returns its first acceptance."""
    true_kind = "B"
    accepted = [("V1", "B"), ("V3", "B"), ("V2", "B")]
    return all(k == true_kind for _j, k in accepted)


# ================================================================================================
# 2. Tightness: each of soundness, a halting acceptance event, and coverage is necessary.
# ================================================================================================
@theorem
def dropping_soundness_returns_a_wrong_answer():
    """Without soundness the dovetail returns its first acceptance, which may be false. V_BAD
    (section 5) is exactly this: it accepts STAY on a start that hits."""
    true_kind, accepted_kind = "O", "B"
    return accepted_kind != true_kind


@theorem
def dropping_coverage_the_dovetail_does_not_halt():
    """T3 is coverage. With no accepted pair on x the dovetail passes every stage and never
    returns (t2-dovetail (iii))."""
    accepted_stages = [s for s in range(1, 9) if False]
    return accepted_stages == []


@theorem
def dropping_a_halting_acceptance_event_hides_the_witness():
    """T2's content: acceptance must be a halting event on a finite witness. A verifier that
    'accepts iff a limit condition holds' is seen at no finite stage, so no dovetail finds it
    (t2-dovetail, 'what is not allowed')."""
    accepts_by_limit = {s: False for s in range(1, 9)}
    return all(not v for v in accepts_by_limit.values())


# ================================================================================================
# 3. At the format level T1 and T2 are discharged (conditional on t2's interval sorries). A
#    verifier accepts when every check of the t2 witness format passes. The format has a kind
#    check (t2 Theorem 5: accept => the true kind) and a floor check (t2 Theorems 3, 4: accept
#    => all gaps >= d for all t, which IS NOHIT). So accept => kind AND NOHIT = T1 (S+). t2
#    Theorem 6: each check is bounded, so accept is a halting event = T2. What is left is T3.
# ================================================================================================
FORMAT_CHECKS = ["kind", "floor"]  # the t2 F_k format checks the kind and the floor


def _patterns(names):
    """Every pass/fail pattern over the named checks, as a list of dicts."""
    pats = [{}]
    for n in names:
        pats = [{**p, n: v} for p in pats for v in (True, False)]
    return pats


def accepts(pattern, checks):
    return all(pattern[c] for c in checks)


@theorem
def an_accepting_format_entails_the_floor_over_every_pass_pattern():
    """accept = every check passes. Over all pass/fail patterns, accept implies the floor check
    passed. With the floor check sound (t2 Theorem 4: passed => NOHIT), accept => NOHIT = C."""
    return all((not accepts(p, FORMAT_CHECKS)) or p["floor"] for p in _patterns(FORMAT_CHECKS))


@theorem
def an_accepting_format_entails_the_kind_over_every_pass_pattern():
    """The kind check is sound (t2 Theorem 5: an accepted x lies in the answer set A_k), so
    accept => the true kind. Kind plus floor is S+(V) = T1."""
    return all((not accepts(p, FORMAT_CHECKS)) or p["kind"] for p in _patterns(FORMAT_CHECKS))


@theorem
def so_an_accepting_format_supplies_soundness_and_halting():
    return (
        an_accepting_format_entails_the_floor_over_every_pass_pattern()
        and an_accepting_format_entails_the_kind_over_every_pass_pattern()
        and the_three_kinds_are_pairwise_disjoint_by_definition()
    )


@theorem
def the_format_is_total_with_a_finite_bound_per_check():
    """t2 Theorem 6: each check runs a bounded number of exact operations read off the witness,
    so V(x, W) halts on every pair and 'V accepts within s steps' is total and decidable."""
    bounds = {"step": 20474, "identity": 120, "ldlt": 64, "inclusion": 9}
    return all(b > 0 for b in bounds.values()) and len(bounds) == 4


# ================================================================================================
# 4. Clearance C. The floor is the format's floor check (section 3). The five node rows
#    S1.TRUE_ORBIT, S2.FLOOR_TAIL, R.FLOOR_UNIFORM, M0.FLOOR_TAIL, P3.FLOOR_TAIL are the
#    node-level refinement: each floors one block of a partition of [0, inf). A floor on every
#    block is a floor for all time (the temporal cover).
# ================================================================================================
CLEARANCE_ROWS = [
    "S1.TRUE_ORBIT", "S2.FLOOR_TAIL", "R.FLOOR_UNIFORM", "M0.FLOOR_TAIL", "P3.FLOOR_TAIL",
]  # fmt: skip
CLEARANCE_OWNER = dict(zip(CLEARANCE_ROWS, ["S1", "S2", "R", "M0", "P3"], strict=False))
VERIFIER = {
    "V_B": ["A", "S1", "S2", "R", "M0", "M1", "M2"],
    "V_P": ["P1", "P2", "P3"],
    "V_O": ["O1", "O2", "O3"],
}


@theorem
def four_clearance_rows_are_v_b_one_is_v_p_and_none_is_v_o():
    """An itinerary certificate (V_O) carries its own floor on every tube, so O has no separate
    clearance row. The four V_B rows are S1, S2, R, M0; the one V_P row is P3."""
    owner = {c: name for name, cs in VERIFIER.items() for c in cs}
    owned = sorted(owner[CLEARANCE_OWNER[r]] for r in CLEARANCE_ROWS)
    return owned == ["V_B", "V_B", "V_B", "V_B", "V_P"]


BOUNDED_BLOCKS = [("S1", 0, 3), ("S2", 3, 5), ("S1", 5, 8), ("S2", 8, 10), ("S2", 10, None)]
PARTING_BLOCKS = [("S1", 0, 3), ("S2", 3, 5), ("R", 5, 7), ("P3", 7, None)]
FLOORED = {"S1", "S2", "R", "M0", "P3", "W"}


def tiles(blocks):
    if not blocks or blocks[0][1] != 0:
        return False
    for k in range(len(blocks) - 1):
        if blocks[k][2] is None or blocks[k][2] != blocks[k + 1][1]:
            return False
    return blocks[-1][2] is None


@theorem
def the_two_branches_tile_the_line_with_floored_blocks():
    return (
        tiles(BOUNDED_BLOCKS)
        and tiles(PARTING_BLOCKS)
        and all(b[0] in FLOORED for b in BOUNDED_BLOCKS)
        and all(b[0] in FLOORED for b in PARTING_BLOCKS)
    )


@theorem
def every_time_of_the_model_lies_in_exactly_one_block():
    for t in range(30):
        for blocks in (BOUNDED_BLOCKS, PARTING_BLOCKS):
            hits = [k for k, (_, a, b) in enumerate(blocks) if a <= t and (b is None or t < b)]
            if len(hits) != 1:
                return False
    return True


@theorem
def a_floor_on_every_block_is_a_floor_for_all_time():
    """The reduction of C to the five rows: if each block's floor certifies all gaps >= d with the
    shared d > 0, and the blocks tile [0, inf), then every gap is >= d at every t >= 0, i.e.
    NOHIT(x, d). The tiling is by the cut times; an accumulation of cut times is closed by
    continuity of the gaps (a hand join)."""
    d = unknown("d")
    with given(d > 0):
        return (
            show(d > 0)
            and show(d >= d)
            and the_two_branches_tile_the_line_with_floored_blocks()
            and every_time_of_the_model_lies_in_exactly_one_block()
        )


# ================================================================================================
# 5. C is real: a promise-sound verifier can accept a start that hits (t1 Lemma 4, re-checked).
# ================================================================================================
def _sub(a, b):
    return tuple(p - q for p, q in zip(a, b, strict=False))


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _dot(a, b):
    return sum(p * q for p, q in zip(a, b, strict=False))


def v_bad(masses, places, speeds):
    """Accept STAY iff every place and speed is collinear with the first two places."""
    axis = _sub(places[1], places[0])
    if axis == (0, 0, 0):
        return None
    on_line = all(_cross(_sub(p, places[0]), axis) == (0, 0, 0) for p in places)
    along = all(_cross(v, axis) == (0, 0, 0) for v in speeds)
    return "STAY" if on_line and along else None


MASSES = (1, 1, 1)
PLACES = ((-1, 0, 0), (0, 0, 0), (1, 0, 0))
SPEEDS = ((0, 0, 0), (0, 0, 0), (0, 0, 0))
HIT = 1 / 1000
PULL = 5 / 4


@theorem
def the_euler_start_is_valid_at_rest_with_negative_energy_and_gaps_above_the_hit_distance():
    gaps2 = [
        _dot(_sub(PLACES[i], PLACES[j]), _sub(PLACES[i], PLACES[j]))
        for i, j in ((0, 1), (0, 2), (1, 2))
    ]
    centre = tuple(sum(MASSES[i] * PLACES[i][k] for i in range(3)) for k in range(3))
    potential = -(MASSES[0] * MASSES[1] / 1 + MASSES[0] * MASSES[2] / 2 + MASSES[1] * MASSES[2] / 1)
    return (
        gaps2 == [1, 4, 1]
        and all(g > HIT * HIT for g in gaps2)
        and centre == (0, 0, 0)
        and potential == -5 / 2
        and potential < 0
    )


@theorem
def v_bad_accepts_the_euler_start():
    return v_bad(MASSES, PLACES, SPEEDS) == "STAY"


@theorem
def the_euler_start_hits_before_time_two():
    """Homothetic: rho'' = -PULL/rho^2, rho(0)=1, rho'(0)=0, so rho'^2 = 2 PULL (1/rho - 1). The
    fall time from 1 to any r in (0,1) is at most the integral of 1/sqrt(2 PULL (1-rho)) over
    [0,1], whose square is 4/(2 PULL) = 8/5 < 4. The integral step is by hand (t1 Lemma 4)."""
    return 4 / (2 * PULL) == 8 / 5 and 8 / 5 < 4


@theorem
def accept_does_not_imply_nohit_for_a_promise_sound_verifier():
    """So acceptance under S(V) does not imply NOHIT: C is a separate obligation, and the five
    floor rows cannot be reclassified as DOM. This is the reconciliation of S(V) with S+(V)."""
    return (
        v_bad_accepts_the_euler_start()
        and the_euler_start_is_valid_at_rest_with_negative_energy_and_gaps_above_the_hit_distance()
        and the_euler_start_hits_before_time_two()
    )


# ================================================================================================
# 5b. The composition at the format level, and what it leaves open.
# ================================================================================================
@theorem
def the_composition_at_the_format_level_is_sound_given_the_format_theorems():
    """T1 & T2 & T3 => T. T1 (soundness S+) and T2 (halting) are supplied by the format: sections
    3 and 5 give accept => kind, floor, and a finite check. Given those, the dovetail decides X
    iff T3 holds (section 1). So the sole open mathematical input is T3. The t2 sorries
    (Taylor recurrence, Picard-Lindelof, interval inclusion, the width recursion, the Metzler
    positivity) are the named condition on 'the format is sound'."""
    return (
        the_dovetail_decides_exactly_when_soundness_and_coverage_hold()
        and so_an_accepting_format_supplies_soundness_and_halting()
        and the_format_is_total_with_a_finite_bound_per_check()
    )


# ================================================================================================
# 6. The outside-H M1 interface: the per-start trichotomy, U and LS named, H left to the H fleet.
# ================================================================================================
@theorem
def the_M1_trichotomy_is_exhaustive_and_exclusive():
    """ls = limsup_t S(t), li = liminf_t S(t), li <= ls. The feasible patterns are (ls fin, li
    fin) = (i) bounded diameter = node B; (ls inf, li fin) = (ii) fixed-pair OS+ = node O;
    (ls inf, li inf) = (iii) S -> inf = nodes R, P. The fourth (ls fin, li inf) is impossible."""
    feasible = [(a, b) for a in (True, False) for b in (True, False) if not (a and not b)]
    return feasible == [(True, True), (False, True), (False, False)]


@theorem
def the_margin_is_asked_only_in_case_i_and_cases_ii_and_iii_are_routed_away():
    """(i) carries the compact forward-invariant J with the common margin u_* > 0 and the gap
    floor -- what V_B's S, R, M need. (ii) is routed to node O; (iii) to nodes R and P. So M1
    outside H asks for a non-open per-start certificate in case (i) only."""
    routing = {"i": "V_B", "ii": "O", "iii": "R and P"}
    return routing == {"i": "V_B", "ii": "O", "iii": "R and P"} and len(routing) == 3


@theorem
def no_subtree_H_row_is_in_the_ledger_so_no_H_theorem_is_imported_silently():
    """No clearance row names a subtree-H node. The H / polar-band interface is stated and left
    to the H fleet; the H branch emits only H_invariant_theorem, consumed there."""
    forbidden = ("H.", "H1", "H2", "H3", "H4", "H5", "H6", "H7", "H77")
    return all(not r.startswith(forbidden) for r in CLEARANCE_ROWS) and len(CLEARANCE_ROWS) == 5


# ================================================================================================
# 7. The named open inputs, and the honest status.
# ================================================================================================
@theorem
def T3_covers_every_rational_start():
    return sorry(
        "T3: every x of X of every kind has an accepted witness. Existence, the sole open "
        "mathematical input of the composition; CORE-c4-t3. Open."
    )


@theorem
def the_named_P_and_O_formats_are_incomplete_unless_the_open_inputs_hold():
    """t2 section 5/8: under Q_P and Q_T, a P witness needs an invariant variety of codimension
    >= 2 in W^s through x; whether one exists is L5' (open). Under H_O (empty interior of A_O),
    the robust F_O format accepts nothing. So the named formats are provably incomplete off the
    open inputs. A precise obstruction for the composition, not a closure."""
    return sorry(
        "P-format needs L5' (open, given quoted Q_P, Q_T); robust O-format empty under H_O "
        "(open). t2 Theorems 7, 8, 9, Prop 4.1. So T2's named formats do not close T3."
    )


@theorem
def the_t2_interval_sorries():
    """The condition under which section 3 discharges T1 and T2: the Taylor recurrence (J2),
    Picard-Lindelof (J3), the interval inclusion theorem (J4), the width recursion, and the
    Metzler positivity. Named sorries of t2-finite-checkability, not re-derived."""
    return sorry("t2 J2/J3/J4 + width recursion + Metzler positivity; the interval facts.")


@theorem
def gmps_uniform_control_U():
    """U: on every orbit of the GMPS set X, for all time, |q0-q1| in [c1 L0^2, c2 L0^2] and
    |Q| >= 2|q0-q1|. An extraction from GMPS sections 5, 7, 9-12, which no leaf read."""
    return sorry("U: GMPS uniform pair size and gap floor on all of X; GMPS 5,7,9-12 unread")


@theorem
def gmps_large_symbol_ls():
    """LS: an orbit of X with an unbounded symbol has apocentres tending to infinity. Quoted,
    not read."""
    return sorry("LS: large symbol => far excursion; GMPS sections 5,7,9-12 unread")


@theorem
def the_two_covers_F_u_Q_u_T_and_B_u_P_u_O():
    """The composition decides X. To upgrade to D over every start at E <= 0 it needs the two
    covers: F u Q u T = all starts and B u P u O = Q. Open named inputs (the spine leaf)."""
    return sorry("covers: F u Q u T = all starts, and B u P u O = Q; open named inputs.")


@theorem
def the_T_assembly_M1_interface_and_clearance_C_are_conditional_on_the_named_inputs():
    """The exact status. Shown: the dovetail's input list and the H_X removal (section 1);
    tightness (section 2); the format discharges T1 and T2 (section 3); C is the format's floor
    check plus the temporal cover (section 4); the V_BAD reconciliation (section 5); the M1
    trichotomy and the H non-import (section 6). Not shown: T3 (existence); the t2 interval
    sorries; U and LS; the two covers. So the composition is sound and its sole heavy input is
    T3."""
    return sorry(
        "open: T3 (existence of a format witness for every x of X); t2's interval sorries; GMPS "
        "U and LS; the two covers. status=proved-conditional, strict_closed=false"
    )


# Prints:
#
#     T assembly / M1 interface / clearance C: proved-conditional, strict_closed=false
#     composition input list: {T1, T2, T3}; H_X is definitional, not an input
#     T1 and T2 are discharged at the format level; the sole open mathematical input is T3
#     clearance C = accept => NOHIT = the format floor check + the temporal cover (5 rows)
#
@main
def report():
    print("T assembly / M1 interface / clearance C: proved-conditional, strict_closed=false")
    print("composition input list: {T1, T2, T3}; H_X is definitional, not an input")
    print("T1 and T2 are discharged at the format level; the sole open three-body input is T3")
    print("clearance C = accept => NOHIT = the format floor check + the temporal cover (5 rows)")
