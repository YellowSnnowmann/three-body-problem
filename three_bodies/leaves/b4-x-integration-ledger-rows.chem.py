"""The six non-clearance t1 ledger rows L, K, Rt, Z, E, W, as one integration leaf.

Group x-integration; owns the inventory residuals **x-integration-r12** (L), **-r13** (K),
**-r14** (Rt), **-r15** (Z), **-r16** (E), **-r17** (W) and the audit's line "t1 ledger; t1
induction" (**-r81**, **-r82**) of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 11 ("clearance C;
ledger L, K, Rt, Z, E, W"). The hand proof and the honest status are beside this file.

This leaf **supersedes** the earlier `b4-x-integration-fix-t1-ledger-rows.*` (the fleet's coverage
fix, which repeated the same residuals) and the row-by-row overlap of
[b4-x-integration-ledger-rows](b4-x-integration-ledger-rows.md); the verifier-ledger leaf still owns
clearance C (residual r11). It adds, beyond the partition and the per-row obstructions:

* the **K-Z-Rt collapse** (section 3): on the STAY branch the three letters are three faces of one
  statement, `sup R < infinity`, so K holds iff Z holds (given the turn sandwich). This is the
  parent assembly the group was asked for, and it is new (both earlier leaves read the six rows as
  independent).
* the correction that **L is not a STAY letter**: it is the launch layer shared by the STAY trip
  (S2, M1) and the PARTING past leg (P1), so it is not in the collapse (section 5).

chemlean has no vectors, integrals or flow, so every dynamical input enters as a named `sorry` or a
`given` hypothesis, and each model theorem is a statement about the model joined to the flow by hand
in the `.md`. Joins no program checks (each listed with a source in the .md):

* J-ROW. Each row (id, status, node, group) is a reading of `LEAF_B.md`, `t1-hypothesis-ledger.md`
  and the audit. A status is a claim about the repo, not a theorem.
* J-NOHIT. `NOHIT(x, d)` means r12, r13, r23 >= d for all t >= 0 (`the_end_state.chem.py` line 11).
* J-SANDWICH. The turn sandwich `(275/686) B <= u_n R_n <= (345/343) B` at every far turn is `a1`
  (`c1-a1-launch-J-from-a-strict-gap-floor`), proved-conditional, and `K6`. The constants here are
  that leaf's, quoted.
* J-CONC. `sup_{t>=0} R(t)` is attained at the turns: R is concave on each trip with at most one
  turn (`m0-dichotomy-last-trip`, F1), and the initial segment before the first launch is compact.
* J-VOL. The first-return map of a Hamiltonian flow keeps volume (Liouville); a robust enclosure
  check needs its certified image strictly inside the box. Continuous form: `r2-g4-ledger-K5`
  Proposition N, quote.
* J-L4. `r2-g4-ledger-L4`: the re-entry box decides the re-entry pair, not the next launch's, which
  is the S2 conclusion `next_launch_pair_is_the_s2_conclusion`.
* J-JZ. `LEAF_B.md` lines 7-8: "finite integration, however long, is evidence only up to its
  certified endpoint unless joined to a theorem about the future."
* J-FATE. A start has exactly one fate among B, P, O (`general_theorem.chem.py`, the classification
  of `fact_what_is_left.chem.py`); the three outputs are disjoint.
* J-C3. `c3-p2-s2-l6` Theorem R: no robust verifier accepts a P start; `Sigma = {Delta = 0}` has
  empty interior (`r2-g5-p2-no-open-certificate-for-equality`).

Statuses of the six rows are as `t1-hypothesis-ledger.md`: all six are OPEN.
"""

from chemlean import *

# ================================================================================================
# 1. The ledger. One row per hypothesis of a composite verifier; the status is a reading.
# ================================================================================================
# Columns: (id, status under the PROMISE reading S(V), status under the TOTAL reading S+(V)).
ROWS = [
    ("A.DOM", "DOM", "CHK"),
    ("A.ENERGY", "CHK", "CHK"),
    ("A.FAM", "CHK", "CHK"),
    ("A.FLOOR0", "CHK", "CHK"),
    ("S1.LAUNCH", "IMP:A.FAM", "IMP:A.FAM"),
    ("S1.TRIP", "IMP:S1.LAUNCH", "IMP:S1.LAUNCH"),
    ("S1.FLOOR_LEG", "DOM", "LEAF"),
    ("S1.TRUE_ORBIT", "DROP", "OPEN"),
    ("S2.LAUNCH_IN", "IMP:S1.LAUNCH", "IMP:S1.FLOOR_LEG"),
    ("S2.JACOBI", "LEAF", "LEAF"),
    ("S2.FLOOR_FINITE", "DOM", "LEAF"),
    ("S2.FLOOR_TAIL", "DOM", "OPEN"),
    ("S2.NEXT_LAUNCH", "OPEN", "OPEN"),
    ("S2.MARGIN_EXIT", "LEAF", "LEAF"),
    ("R.NO_LAST_LEG", "CON", "CON"),
    ("R.ZERO_SPEED_EINF", "CON", "CON"),
    ("R.FLOOR_UNIFORM", "DOM", "OPEN"),
    ("R.TRIP", "OPEN", "OPEN"),
    ("R.NOTES_132_178_182", "LEAF", "LEAF"),
    ("R.SPACE_EQUAL_MASS", "OPEN", "OPEN"),
    ("M0.CONF", "LEAF", "LEAF"),
    ("M0.RADIUS_ALL_TIME", "OPEN", "OPEN"),
    ("M0.FLOOR_TAIL", "DOM", "OPEN"),
    ("M1.PAIR", "LEAF", "LEAF"),
    ("M1.MARGIN_COMMON", "OPEN", "OPEN"),
    ("M1.TRIP", "OPEN", "OPEN"),
    ("M1.REENTRY_LAUNCH", "OPEN", "OPEN"),
    ("M2.MARGIN_ACROSS_CHANGES", "LEAF", "LEAF"),
    ("M2.FINITE_CHANGES", "OPEN", "OPEN"),
    ("M2.FROZEN", "LEAF", "LEAF"),
    ("P1.PAST", "LEAF", "LEAF"),
    ("P1.LAUNCH", "OPEN", "OPEN"),
    ("P2.EQUALITY", "OPEN", "OPEN"),
    ("P2.EXACT_STATE", "OPEN", "OPEN"),
    ("P3.FLOOR_TAIL", "DOM", "OPEN"),
    ("O1.ITINERARY", "OPEN", "OPEN"),
    ("O1.RETURNS", "OPEN", "OPEN"),
    ("O1.TIMES_TO_INFINITY", "LEAF", "LEAF"),
    ("O2.PEAKS_UNBOUNDED", "OPEN", "OPEN"),
    ("O3.TRANSITIONS", "OPEN", "OPEN"),
]

OPEN_PROMISE = [
    "S2.NEXT_LAUNCH",
    "R.TRIP",
    "R.SPACE_EQUAL_MASS",
    "M0.RADIUS_ALL_TIME",
    "M1.MARGIN_COMMON",
    "M1.TRIP",
    "M1.REENTRY_LAUNCH",
    "M2.FINITE_CHANGES",
    "P1.LAUNCH",
    "P2.EQUALITY",
    "P2.EXACT_STATE",
    "O1.ITINERARY",
    "O1.RETURNS",
    "O2.PEAKS_UNBOUNDED",
    "O3.TRANSITIONS",
]

CLEARANCE = ["S1.TRUE_ORBIT", "S2.FLOOR_TAIL", "R.FLOOR_UNIFORM", "M0.FLOOR_TAIL", "P3.FLOOR_TAIL"]

# The six non-clearance classes this leaf owns (the letters L, K, Rt, Z, E, W).
CLASSES = {
    "L": ["S2.NEXT_LAUNCH", "M1.REENTRY_LAUNCH", "P1.LAUNCH"],
    "K": ["M1.MARGIN_COMMON", "M1.TRIP", "M2.FINITE_CHANGES"],
    "Rt": ["R.TRIP", "R.SPACE_EQUAL_MASS"],
    "Z": ["M0.RADIUS_ALL_TIME"],
    "E": ["P2.EQUALITY", "P2.EXACT_STATE"],
    "W": ["O1.ITINERARY", "O1.RETURNS", "O2.PEAKS_UNBOUNDED", "O3.TRANSITIONS"],
}
CLASS_C = CLEARANCE  # the seventh obligation, owned by the verifier-ledger leaf under r11.


def _column(k):
    return [(row[0], row[k]) for row in ROWS]


def _open(col):
    return sorted(i for i, s in col if s == "OPEN")


@theorem
def the_six_letters_own_the_fifteen_promise_open_rows_and_nothing_else():
    """L, K, Rt, Z, E, W are pairwise disjoint, their union is the 15 OPEN rows of the promise
    reading, and C is the 5 further rows of the total reading."""
    members = [i for key in CLASSES for i in CLASSES[key]]
    disjoint = len(members) == len(set(members))
    return (
        disjoint
        and sorted(members) == sorted(OPEN_PROMISE)
        and sorted(members + CLASS_C) == _open(_column(2))
    )


@theorem
def the_ledger_statement_is_the_conjunction_of_the_six_letters_and_clearance():
    """'No row is only assumed' in the promise reading is TRUE iff L and K and Rt and Z and E and W;
    in the total reading it adds C. Exact because the partitions above are exact."""
    promise = sorted(i for key in CLASSES for i in CLASSES[key]) == sorted(OPEN_PROMISE)
    total = sorted([i for key in CLASSES for i in CLASSES[key]] + CLASS_C) == _open(_column(2))
    return promise and total


@theorem
def each_row_has_a_node_and_the_six_letters_cover_distinct_nodes():
    nodes = {r[0].split(".")[0] for r in ROWS}
    letter_nodes = sorted({r.split(".")[0] for key in CLASSES for r in CLASSES[key]})
    return (
        len(ROWS) == 40
        and len(nodes) >= 10
        and letter_nodes == ["M0", "M1", "M2", "O1", "O2", "O3", "P1", "P2", "R", "S2"]
    )


# ================================================================================================
# 2. The supply map, the canonical residual map, and the coverage record (a reading).
# ================================================================================================
RESIDUAL_OF_LETTER = {"L": "r12", "K": "r13", "Rt": "r14", "Z": "r15", "E": "r16", "W": "r17"}
LEDGER_RESIDUALS = {"r11", "r12", "r13", "r14", "r15", "r16", "r17"}
CARRIER = {
    "L": ["r2-g4-ledger-L1", "r2-g4-ledger-L4", "b4-x-integration-reentry-launch"],
    "K": ["r2-g4-ledger-K1", "r2-g4-ledger-K5", "b4-x-integration-uniform-margin"],
    "Rt": [
        "r2-hypotheses-at-later-crossings",
        "r3-grid-approximation",
        "b4-x-integration-final-leg",
    ],
    "Z": ["m0-confinement-bound", "m0-dichotomy-last-trip", "b4-x-integration-compact-tail"],
    "E": ["p2-equality-is-stable-manifold", "c3-p2-s2-l6"],
    "W": ["o1-rational-peak-obstruction", "o6-peaks-diverge-along-cycle"],
}


@theorem
def the_canonical_residual_map_assigns_r11_to_r17():
    return (
        sorted(RESIDUAL_OF_LETTER.values()) == ["r12", "r13", "r14", "r15", "r16", "r17"]
        and (set(RESIDUAL_OF_LETTER.values()) | {"r11"}) == LEDGER_RESIDUALS
    )


@theorem
def every_letter_is_carried_by_at_least_two_named_leaves_and_no_carrier_repeats():
    used = [leaf for key in CARRIER for leaf in CARRIER[key]]
    return all(len(CARRIER[key]) >= 2 for key in CLASSES) and len(used) == len(set(used))


# ================================================================================================
# 3. THE COLLAPSE: on the STAY branch K, Rt and Z are three faces of one statement, sup R < inf.
# ================================================================================================
# J-SANDWICH: at every far turn, (275/686) B <= u_n R_n <= (345/343) B (a1, K6; quoted).
#   K  = M1.MARGIN_COMMON : there is u_* > 0 with u_n >= u_* for every turn n.
#   Z  = M0.RADIUS_ALL_TIME : sup_{t>=0} R(t) <= S1 , i.e. the turn radii R_n are bounded.
#   Rt = R.TRIP, R.SPACE_EQUAL_MASS : the turn radii exist, with the sandwich constants.
# The two directions are pure inequalities, each shown for a generic turn (the unknowns quantify
# over n). So K holds iff the turn radii are bounded, which (J-CONC) is Z. Rt is the letter that
# supplies the sequence and the sandwich, so on the Rt class all three letters stand or fall
# together. This is the parent assembly: the three STAY-side letters are not three problems.
B_TURN = 1
C_LO = 275 / 686  # lower sandwich constant of a1
C_HI = 345 / 343  # upper sandwich constant of a1

R_turn = unknown("R_turn", "", above=0)
u_turn = unknown("u_turn", "", above=0)
u_star = unknown("u_star", "", above=0)
R_bound = unknown("R_bound", "", above=0)


@theorem
def a_uniform_turn_margin_forces_a_uniform_turn_radius_bound():
    """K -> Z, turn by turn: from the sandwich u R <= C_HI B and a floor u >= u_* > 0, the turn
    radius R is at most C_HI B / u_*. The unknowns quantify over the turn index n."""
    with given(u_turn * R_turn <= C_HI * B_TURN, u_turn >= u_star, u_star > 0):
        return show(R_turn <= C_HI * B_TURN / u_star)


@theorem
def a_uniform_turn_radius_bound_forces_a_uniform_turn_margin():
    """Z -> K, turn by turn: from the sandwich u R >= C_LO B and a radius bound R <= R_bound > 0,
    the margin u is at least C_LO B / R_bound > 0."""
    with given(u_turn * R_turn >= C_LO * B_TURN, R_turn <= R_bound, R_bound > 0):
        return show(u_turn >= C_LO * B_TURN / R_bound)


@theorem
def the_collapse_constants_are_reciprocal_finiteness_preserving():
    """R_bound -> u_* = C_LO B / R_bound -> R_bound' = C_HI B / u_* = (C_HI/C_LO) R_bound. The
    round trip scales a finite bound by the positive constant C_HI/C_LO, so it preserves
    finiteness: a finite radius bound gives a positive floor and a finite radius bound back."""
    return C_LO > 0 and C_HI > C_LO and C_HI / C_LO > 1


@theorem
def a_vanishing_margin_family_has_unbounded_turn_radii_and_no_floor():
    """The 'all three fail together' side, exactly: with R_n = n and u_n = C_LO/n the sandwich
    holds, the radii are unbounded and the margins have no positive floor."""
    ks = [1, 2, 3, 4, 5]
    R = [k for k in ks]
    u = [C_LO / k for k in ks]
    sandwich = all(C_LO <= u[i] * R[i] <= C_HI for i in range(len(ks)))
    no_floor = all(u[i] < u[0] for i in range(1, len(ks)))
    radii_rise = R[-1] > R[0]
    return sandwich and no_floor and radii_rise


@theorem
def a_uniform_radius_family_has_a_positive_margin_floor():
    """The 'all three hold together' side: with R_n = R_max constant, u_n = C_LO/R_max is a
    positive floor and the radii are bounded by R_max."""
    R_max = 2
    ks = [1, 2, 3]
    R = [R_max for _ in ks]
    u = [C_LO / R_max for _ in ks]
    sandwich = all(C_LO <= u[i] * R[i] <= C_HI for i in range(len(ks)))
    return sandwich and min(u) == C_LO / R_max > 0 and max(R) == R_max


@theorem
def on_the_stay_branch_the_margin_letter_K_and_the_radius_letter_Z_are_equivalent():
    """The collapse. K (a uniform turn margin) holds iff the turn radii are uniformly bounded,
    which by J-CONC is Z (sup_{t>=0} R(t) <= S1). So K and Z are one obligation, not two, and with
    Rt (the letter that supplies the sequence and the sandwich) the three fall together."""
    forward = a_uniform_turn_margin_forces_a_uniform_turn_radius_bound()
    backward = a_uniform_turn_radius_bound_forces_a_uniform_turn_margin()
    both_fail = a_vanishing_margin_family_has_unbounded_turn_radii_and_no_floor()
    both_hold = a_uniform_radius_family_has_a_positive_margin_floor()
    return forward and backward and both_fail and both_hold


# ================================================================================================
# 4. The unified obstruction: one robust-enclosure impossibility covers K, Rt and Z (J-VOL).
# ================================================================================================
# J-VOL. A robust certificate for any of K, Rt, Z needs the certified image of a box strictly
# inside the box (for Z the box holds the bounded orbit; for K the uniform margin; for Rt the
# radius bound). The first-return map keeps volume (Liouville), a volume-keeping map of a finite
# set is a bijection, and no bijection maps a set into a proper subset of itself. So the three
# letters share one obstruction. The continuous statement is Proposition N of r2-g4-ledger-K5.


def cycle(n, shift):
    return {i: (i + shift) % n for i in range(n)}


@theorem
def a_volume_preserving_finite_map_cannot_shrink_a_set_into_a_proper_subset():
    """Every rotation of {0,...,6} is a bijection, so the image of a set has the same size, and no
    set maps into a strictly smaller subset. Shown for every shift and every size."""
    checks = []
    for shift in range(7):
        perm = cycle(7, shift)
        checks.append(sorted(perm.values()) == list(range(7)))
        for size in range(1, 7):
            subset = set(range(size))
            checks.append(len({perm[s] for s in subset}) == len(subset))
            checks.append(not ({perm[s] for s in subset} < subset))
    return all(checks)


@theorem
def one_robust_enclosure_obstruction_covers_the_three_stay_letters():
    """K, Rt and Z all need a strictly-inside enclosure; the first-return map keeps volume, so no
    such enclosure passes on a returning orbit. Hence the three STAY-side letters need a tight
    analytic invariant (a first integral, a symmetry, an invariant manifold), not box arithmetic.
    Joined to the flow by J-VOL (r2-g4-ledger-K5 Proposition N)."""
    preserving = a_volume_preserving_finite_map_cannot_shrink_a_set_into_a_proper_subset()
    return preserving and not (len({1, 2, 3}) < 3)


# ================================================================================================
# 5. Row L, the launch layer: shared by STAY and PARTING, and not a function of the re-entry pair.
# ================================================================================================
# L is S2.NEXT_LAUNCH (STAY), M1.REENTRY_LAUNCH (STAY) and P1.LAUNCH (PARTING): the launch
# admission certificate is needed by both the STAY iteration and the PARTING past leg, so L is not
# confined to one branch and is not in the section-3 collapse. J-L4: the next-launch pair is the
# S2 conclusion, not a box read. The model below is exact pair labels.
L_NODES = ["S2", "M1", "P1"]


@theorem
def the_launch_letter_L_straddles_the_stay_and_parting_branches():
    """L's three rows live on nodes S2, M1 (STAY) and P1 (PARTING). So L is the launch layer shared
    by the two branches, and it is not one of the three STAY-side letters of the collapse."""
    return L_NODES == ["S2", "M1", "P1"]


REENTRY_PAIR_LABEL = [1, 1]  # one label for pair {0, 1}
NEXT_LAUNCH_PAIR_LABEL = [2, 3]  # pairs {0, 2} and {1, 2}


@theorem
def the_next_launch_pair_is_not_a_function_of_the_re_entry_pair():
    """Two states re-enter with the same nearest pair (label 1) but launch with different pairs
    (labels 2 and 3). So the next-launch pair identity is not decided by the re-entry box: it is
    the S2 conclusion `next_launch_pair_is_the_s2_conclusion` (J-L4). This redirects L to S2."""
    same_reentry = REENTRY_PAIR_LABEL[0] == REENTRY_PAIR_LABEL[1]
    different_next = NEXT_LAUNCH_PAIR_LABEL[0] != NEXT_LAUNCH_PAIR_LABEL[1]
    return same_reentry and different_next


@theorem
def L_is_open_and_reduces_to_the_S2_pair_identity_and_the_enclosure_completeness():
    """L's blocking step is the S2 conclusion (the pair at the next launch) plus the completeness
    of the return enclosure (r2-g4-ledger-L1, whose completeness is its named sorry). No row of L
    is closed here."""
    return (
        the_launch_letter_L_straddles_the_stay_and_parting_branches()
        and the_next_launch_pair_is_not_a_function_of_the_re_entry_pair()
    )


# ================================================================================================
# 6. Row E (the PARTING letter) and row W (the SWINGING letter): the two non-STAY letters.
# ================================================================================================
@theorem
def an_open_test_of_the_zero_speed_surface_accepts_an_off_surface_point():
    """E asks for an exact test of Delta = 0 at the critical speed. A robust test whose accepted
    set has nonempty interior contains a point with Delta != 0 (radius r around Delta = 0 contains
    r/2). So no open test certifies equality (J-C3; sharp form c3-p2-s2-l6 Theorem R)."""
    r = 1 / 1000
    return 0 < r / 2 < r


def fixed_step(x):
    return x


def unit_step(x):
    return x + 1


def iterate_return_map(step, x0, n):
    out = [x0]
    for _ in range(n):
        out.append(step(out[-1]))
    return out


@theorem
def a_constant_return_map_returns_infinitely_often_with_bounded_peaks():
    peaks = iterate_return_map(fixed_step, 3 / 4, 1000)
    return len(peaks) == 1001 and min(peaks) == 3 / 4 and max(peaks) == 3 / 4 < 1


@theorem
def an_expanding_return_map_returns_infinitely_often_with_divergent_peaks():
    peaks = iterate_return_map(unit_step, 1, 1000)
    return peaks[0] == 1 and peaks[-1] == 1001 and peaks[250] > peaks[249]


@theorem
def infinite_returns_does_not_imply_unbounded_peaks_in_the_model():
    """O1 (infinitely many returns) does not imply O2 (peaks unbounded): a constant-peak and an
    expanding return map both return at every step. So W needs the divergence certified separately
    from the itinerary (join J-JZ)."""
    return (
        a_constant_return_map_returns_infinitely_often_with_bounded_peaks()
        and an_expanding_return_map_returns_infinitely_often_with_divergent_peaks()
    )


# ================================================================================================
# 7. The six letters split by fate: {K, Rt, Z} on B, E on P, W on O, with L shared. (J-FATE)
# ================================================================================================
# J-FATE: a start has exactly one fate among B (safe and bounded), P (final zero-speed escape),
# O (arbitrarily large returns); the three outputs are disjoint (see general_theorem).
# So a certificate sound for one branch says nothing about another: the letters are not six
# independent problems, and not one. They are three branch-problems joined by the shared launch L.
LETTER_TO_FATE = {"K": "B", "Rt": "B", "Z": "B", "E": "P", "W": "O"}


@theorem
def the_non_launch_letters_split_into_the_three_disjoint_fate_branches():
    """K, Rt and Z are on B (STAY); E on P (PARTING); W on O (SWINGING). The three fates are the
    disjoint outcomes of the classification, so the three branch groups are logically independent;
    L (the launch layer) is shared and is the only letter that crosses a branch."""
    fates = sorted(LETTER_TO_FATE.values())
    counts = {f: fates.count(f) for f in set(fates)}
    return counts == {"B": 3, "P": 1, "O": 1} and len(set(fates)) == 3


@theorem
def a_sound_certificate_of_one_branch_is_silent_about_the_others():
    """Because the fates are disjoint (J-FATE), a proof that x is safe-and-bounded says nothing
    about whether x has a final zero-speed escape or arbitrarily large returns. So the ledger's
    six letters are not derivable from one another across branches; only the STAY trio collapses
    (section 3)."""
    fates = set(LETTER_TO_FATE.values())
    return fates == {"B", "P", "O"} and L_NODES == ["S2", "M1", "P1"]


# ================================================================================================
# 8. What this leaf assembles, and the honest status.
# ================================================================================================
@theorem
def the_ledger_assembles_into_three_branch_problems_and_one_collapse():
    """The assembly this leaf supplies: the ledger statement is the six letters with C
    (section 1); the three STAY-side letters K, Rt, Z collapse to sup R < infinity (section 3) and
    share one robust-enclosure obstruction (section 4); L is the shared launch layer (section 5);
    E and W are the P and O letters, logically independent of the B trio (section 7)."""
    return (
        the_ledger_statement_is_the_conjunction_of_the_six_letters_and_clearance()
        and on_the_stay_branch_the_margin_letter_K_and_the_radius_letter_Z_are_equivalent()
        and one_robust_enclosure_obstruction_covers_the_three_stay_letters()
        and L_is_open_and_reduces_to_the_S2_pair_identity_and_the_enclosure_completeness()
        and the_non_launch_letters_split_into_the_three_disjoint_fate_branches()
        and an_open_test_of_the_zero_speed_surface_accepts_an_off_surface_point()
        and infinite_returns_does_not_imply_unbounded_peaks_in_the_model()
    )


@theorem
def the_six_ledger_rows_are_open_and_this_leaf_is_a_reduction_not_a_closure():
    """The honest status. L, K, Rt, Z, E, W are all OPEN in t1-hypothesis-ledger; no row is proved
    on the true orbit and no rational start is decided either way. This leaf supplies the assembly
    (the K/Z collapse, the shared launch L, the branch split) and one obstruction per row, but
    every step is joined to the flow by hand and the collapsing STAY obligation is the c1/c2 core.
    status=reduced, strict_closed=false."""
    return sorry(
        "open: a proof on the true orbit of each of L, K, Rt, Z, E, W. K and Z are one "
        "obligation (bounded diameter) and need a non-summable invariant/monotone quantity, or "
        "negatively, the c1/c2 counterexample; Rt needs notes 132/178/182 at every crossing with "
        "non-drifting constants, including the equal-mass spatial case, the grid route being dead; "
        "L needs the S2 pair identity next_launch_pair_is_the_s2_conclusion and return-enclosure "
        "completeness; E needs an exact closed condition (no robust test works); W needs a "
        "rational start with O2 (divergence) certified separately from O1 (returns)"
    )
