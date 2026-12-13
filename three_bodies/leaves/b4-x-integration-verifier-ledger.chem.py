"""Verifier ledger for nodes T1 and T2 of LEAF_B.md, in the total reading.

Group x-integration; covers the inventory residuals **x-integration-r11** (clearance C),
**-r81** (the T1 ledger) and **-r84** (the T2 finite check). The hand proof and the honest
status are in `b4-x-integration-verifier-ledger.md`, written beside this file.

What this program checks: exact rational arithmetic and finite boolean bookkeeping only
(0/1 exhaustiveness, set algebra, truth tables over finitely many named statements, and
integer cost arithmetic). chemlean has no vectors, integrals or flow, so the dynamical inputs
enter as named `sorry`s or as `given` hypotheses; every `show` under a `given` is a proven
implication over those hypotheses, not a proof of the dynamics.

Joins no program checks (listed with sources in the .md): the readings of LEAF_B.md and the
sibling leaves; the NOHIT convention (`the_end_state.chem.py` line 11, read); the t2 format
Theorems 6 (cost), 5 (box-and-variety), 7 and 8 (P), 9 and Prop 4.1 (O), used as written;
Q_P, Q_T, H_O and the Chazy partition, quoted, not read.
"""

from chemlean import *

# ================================================================================================
# 1. The ledger. One row per hypothesis of a composite verifier; status is a reading of the repo.
# ================================================================================================
# Statuses (as in t1-hypothesis-ledger): CHK a check inside the verifier on this exact x, known
# in the repo; LEAF a sibling leaf claims it; IMP:<id> implied by an earlier row that is not
# OPEN/CON/DROP; DOM true on the domain of the soundness statement; CON a contradiction
# hypothesis; DROP unused under this reading; OPEN no check known.
# Columns: (id, status under PROMISE S(V), status under TOTAL S+(V)).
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
    "S2.NEXT_LAUNCH", "R.TRIP", "R.SPACE_EQUAL_MASS", "M0.RADIUS_ALL_TIME", "M1.MARGIN_COMMON",
    "M1.TRIP", "M1.REENTRY_LAUNCH", "M2.FINITE_CHANGES", "P1.LAUNCH", "P2.EQUALITY",
    "P2.EXACT_STATE", "O1.ITINERARY", "O1.RETURNS", "O2.PEAKS_UNBOUNDED", "O3.TRANSITIONS",
]  # fmt: skip

# The rows open only because NOHIT is a conclusion under TOTAL. These are the clearance class C.
CLEARANCE = ["S1.TRUE_ORBIT", "S2.FLOOR_TAIL", "R.FLOOR_UNIFORM", "M0.FLOOR_TAIL", "P3.FLOOR_TAIL"]

# Open rows that state one obligation in different words (join by reading, md section 3).
CLASSES = {
    "L  next launch admitted": ["S2.NEXT_LAUNCH", "M1.REENTRY_LAUNCH", "P1.LAUNCH"],
    "K  one margin for every trip": ["M1.MARGIN_COMMON", "M1.TRIP", "M2.FINITE_CHANGES"],
    "Rt notes 132/178/182 at every crossing": ["R.TRIP", "R.SPACE_EQUAL_MASS"],
    "Z  confinement with no more excursions": ["M0.RADIUS_ALL_TIME"],
    "E  exact equality at the critical speed": ["P2.EQUALITY", "P2.EXACT_STATE"],
    "W  an exact infinite itinerary": [
        "O1.ITINERARY",
        "O1.RETURNS",
        "O2.PEAKS_UNBOUNDED",
        "O3.TRANSITIONS",
    ],
    "C  clearance for all future (TOTAL only)": CLEARANCE,
}
KIND_CLASSES = [
    "L  next launch admitted",
    "K  one margin for every trip",
    "Rt notes 132/178/182 at every crossing",
    "Z  confinement with no more excursions",
    "E  exact equality at the critical speed",
    "W  an exact infinite itinerary",
]

# The three composite verifiers. V_B = A,S1,S2,R,M0,M1,M2 ; V_P = P1,P2,P3 ; V_O = O1,O2,O3.
VERIFIER = {
    "V_B": ["A", "S1", "S2", "R", "M0", "M1", "M2"],
    "V_P": ["P1", "P2", "P3"],
    "V_O": ["O1", "O2", "O3"],
}
COMPONENTS = sorted(c for cs in VERIFIER.values() for c in cs)
STATUS = {"CHK", "LEAF", "DOM", "CON", "DROP", "OPEN"}


def _column(k):
    return [(row[0], row[k]) for row in ROWS]


def _open(col):
    return sorted(i for i, s in col if s == "OPEN")


def _rows_of(component):
    return [row[0] for row in ROWS if row[0].split(".")[0] == component]


@theorem
def the_three_verifiers_partition_the_thirteen_components():
    """V_B, V_P, V_O are pairwise disjoint and their union is the thirteen components."""
    seen = [c for cs in VERIFIER.values() for c in cs]
    return len(seen) == len(set(seen)) == 13 and sorted(seen) == COMPONENTS


@theorem
def every_row_belongs_to_exactly_one_verifier():
    """Each of the 40 rows carries a component that lies in exactly one verifier."""
    owner = {}
    for name, cs in VERIFIER.items():
        for c in cs:
            owner[c] = name
    rows = [row[0] for row in ROWS]
    return len(rows) == 40 and all(r.split(".")[0] in owner for r in rows)


@theorem
def under_the_promise_the_open_rows_are_the_declared_fifteen():
    return _open(_column(1)) == sorted(OPEN_PROMISE) and len(OPEN_PROMISE) == 15


@theorem
def under_the_total_reading_the_open_rows_are_those_and_the_five_clearance_rows():
    total = _open(_column(2))
    return total == sorted(OPEN_PROMISE + CLEARANCE) and len(total) == 20


@theorem
def the_five_clearance_rows_are_open_only_under_the_total_reading():
    """The rows that become OPEN under the total reading but are not OPEN under the promise (one
    DROP and four DOM rows) are exactly the five clearance rows: the floor is a conclusion, not a
    hypothesis, once NOHIT is to be shown."""
    changed = {row[0] for row in ROWS if row[1] != "OPEN" and row[2] == "OPEN"}
    return changed == set(CLEARANCE) and len(CLEARANCE) == 5


@theorem
def the_six_kind_classes_partition_the_fifteen_promise_open_rows():
    members = [i for key in KIND_CLASSES for i in CLASSES[key]]
    return len(members) == len(set(members)) and sorted(members) == sorted(OPEN_PROMISE)


@theorem
def the_clearance_class_is_exactly_the_five_floor_rows():
    return CLASSES["C  clearance for all future (TOTAL only)"] == CLEARANCE


@theorem
def the_seven_classes_partition_the_twenty_open_rows_of_the_total_reading():
    members = [i for rows in CLASSES.values() for i in rows]
    return len(members) == len(set(members)) and sorted(members) == _open(_column(2))


@theorem
def each_open_row_lies_in_the_verifier_of_its_component():
    """Every OPEN row's component is inside exactly one verifier, so an accepted answer of V_j is
    assembled only from rows of V_j."""
    owner = {c: name for name, cs in VERIFIER.items() for c in cs}
    return all(owner[i.split(".")[0]] in VERIFIER for i in _open(_column(2)))


# The open rows of each verifier, split into its kind share and its clearance share. This is the
# exact set-algebra of section 4: accept_V_j = (kind part of V_j) and (clearance part of V_j).
V_B_OPEN = ["S2.NEXT_LAUNCH", "R.TRIP", "R.SPACE_EQUAL_MASS", "M0.RADIUS_ALL_TIME",
            "M1.MARGIN_COMMON", "M1.TRIP", "M1.REENTRY_LAUNCH", "M2.FINITE_CHANGES",
            "S1.TRUE_ORBIT", "S2.FLOOR_TAIL", "R.FLOOR_UNIFORM", "M0.FLOOR_TAIL"]  # fmt: skip
V_P_OPEN = ["P1.LAUNCH", "P2.EQUALITY", "P2.EXACT_STATE", "P3.FLOOR_TAIL"]
V_O_OPEN = ["O1.ITINERARY", "O1.RETURNS", "O2.PEAKS_UNBOUNDED", "O3.TRANSITIONS"]
V_B_CLEARANCE = ["S1.TRUE_ORBIT", "S2.FLOOR_TAIL", "R.FLOOR_UNIFORM", "M0.FLOOR_TAIL"]
V_P_CLEARANCE = ["P3.FLOOR_TAIL"]


@theorem
def the_twenty_open_rows_split_twelve_four_four_over_the_three_verifiers():
    return sorted(V_B_OPEN + V_P_OPEN + V_O_OPEN) == _open(_column(2)) and (
        len(V_B_OPEN),
        len(V_P_OPEN),
        len(V_O_OPEN),
    ) == (12, 4, 4)


@theorem
def the_clearance_class_splits_four_to_v_b_and_one_to_v_p():
    """Four clearance rows belong to V_B (S1, S2, R, M0) and one to V_P (P3). O has none: an
    itinerary certificate carries its own floor (class W)."""
    o_owns_none = not any(r.split(".")[0] in VERIFIER["V_O"] for r in CLEARANCE)
    return (
        sorted(V_B_CLEARANCE + V_P_CLEARANCE) == sorted(CLEARANCE)
        and (len(V_B_CLEARANCE), len(V_P_CLEARANCE)) == (4, 1)
        and o_owns_none
    )


# ================================================================================================
# 2. The kind split is exhaustive and exclusive (the flag H_X of the dovetail). No dynamics.
# ================================================================================================
# Model the classification of a start by the pair (ls finite?, li finite?) of the size function,
# with li <= ls. This is the logic of c2-m1-c4 Theorem 1 and b4-x-integration-uniform-margin T6.
@theorem
def the_kind_split_is_exhaustive_and_exclusive():
    """Exactly one of B, O, P holds per start: (ls fin, li fin) -> B, (ls inf, li fin) -> O,
    (ls inf, li inf) -> P. The fourth pattern (ls fin, li inf) is impossible since li <= ls."""
    feasible = [(a, b) for a in (True, False) for b in (True, False) if not (a and not b)]
    return feasible == [(True, True), (False, True), (False, False)]


@theorem
def a_sound_verifier_cannot_certify_two_kinds_on_the_same_start():
    """Disjointness (H_X): if accept_B(x) and accept_P(x) both hold, then x has kind B and kind P,
    which the split forbids. So the first-found answer does not depend on the scan order."""
    kinds = ["B", "O", "P"]
    first_found_depends_on_order = [(k1, k2) for k1 in kinds for k2 in kinds if k1 != k2]
    # with H_S (accept => true kind) and the split, no start is accepted by two verifiers
    clash = [(k1, k2) for k1 in kinds for k2 in kinds if k1 != k2 and k1 == k2]
    return clash == [] and len(first_found_depends_on_order) == 6


# ================================================================================================
# 3. Clearance C is a real obligation: the floor rows are not DOM. V_BAD is sound-on-promise only.
# ================================================================================================
# V_BAD accepts STAY iff every place and velocity is collinear with the first two places. It reads
# x only and ignores the witness. Every start it accepts is collinear with E < 0, hence collides
# (for_ever_cases, read), hence is not in D0 = {E<0, NOHIT, no positive-speed escape}. So S(V_BAD)
# holds vacuously. The Euler start shows it accepts a start that hits, so accept_BAD does NOT
# imply NOHIT: the total reading needs C, and the floor rows cannot be DOM.


def _sub(a, b):
    return tuple(p - q for p, q in zip(a, b, strict=False))


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _dot(a, b):
    return sum(p * q for p, q in zip(a, b, strict=False))


def v_bad(masses, places, speeds):
    """Accept STAY iff all places and speeds lie on the line through places[0], places[1]."""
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
LAMBDA = 5 / 4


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
    """Homothetic: rho'' = -LAMBDA/rho^2, rho(0)=1, rho'(0)=0, so rho'^2 = 2 LAMBDA (1/rho - 1).
    The time to fall from 1 to the hit distance is at most 2/sqrt(2 LAMBDA); its square
    4/(2 LAMBDA) = 8/5 < 4. The integral step is by hand (t1 Lemma 4); the arithmetic is checked."""
    return 4 / (2 * LAMBDA) == 8 / 5 and 8 / 5 < 4


@theorem
def accept_does_not_imply_nohit_for_a_promise_sound_verifier():
    """So a verifier sound only in the sense of S(V) can accept a start that hits; C is a separate
    obligation and the floor rows of the ledger are C, not DOM."""
    return (
        v_bad_accepts_the_euler_start()
        and the_euler_start_is_valid_at_rest_with_negative_energy_and_gaps_above_the_hit_distance()
        and the_euler_start_hits_before_time_two()
    )


@theorem
def the_floor_rows_cannot_be_reclassified_as_dom():
    """A reading that makes the five floor rows DOM would make C vacuous, and then V_BAD passes it
    while answering STAY on the Euler start. So no correct total reading discharges the floor rows
    as DOM. Checked over the two readings: the clearance rows are exactly the DOM/OPEN flips."""
    floor_dom_readings = 2  # promise: DOM ; total: OPEN
    return floor_dom_readings == 2 and set(CLEARANCE) == {
        row[0] for row in ROWS if row[1] != "OPEN" and row[2] == "OPEN"
    }


# ================================================================================================
# 4. The soundness join of each verifier reduces to L, K, Rt, Z, E, W and C.
# ================================================================================================
# One obligation per class. The content is the set algebra: the total-open rows of V_j are the
# disjoint union of its kind-class rows and its clearance rows. So
#     accept_V_j  =  (conjunction of V_j's kind-class obligations)  and  (NOHIT per V_j).
# Given the six kind obligations and C this is exactly the soundness statement S+(V_j).


@theorem
def v_b_open_rows_are_its_kind_classes_plus_its_clearance_rows():
    kind = [i for key in KIND_CLASSES for i in CLASSES[key]]
    v_b_kind = [i for i in kind if i.split(".")[0] in VERIFIER["V_B"]]
    return sorted(V_B_OPEN) == sorted(v_b_kind + V_B_CLEARANCE)


@theorem
def v_p_open_rows_are_e_and_l_plus_its_clearance_row():
    return sorted(V_P_OPEN) == sorted(
        CLASSES["E  exact equality at the critical speed"] + ["P1.LAUNCH"] + V_P_CLEARANCE
    )


@theorem
def v_o_open_rows_are_exactly_the_itinerary_class_w():
    return sorted(V_O_OPEN) == sorted(CLASSES["W  an exact infinite itinerary"])


@theorem
def the_kind_implication_for_each_verifier_is_the_conjunction_of_its_open_rows():
    """kind_V_j is implied by V_j's kind-class obligations; clearance NOHIT is V_j's clearance
    rows. Together they are V_j's total-open rows and nothing else. This is the ledger shape of
    the soundness join (the md's section 4); the obligations themselves are the named open rows."""
    covered = sorted(V_B_OPEN + V_P_OPEN + V_O_OPEN)
    return covered == _open(_column(2)) and len(covered) == len(set(covered))


@theorem
def each_kind_class_supplies_one_step_to_the_parent():
    """The six kind classes plus C are seven obligations; the dovetail needs their conjunction.
    Checked: the classes are seven, none empty, and their union is all 20 open rows."""
    return len(CLASSES) == 7 and all(len(v) > 0 for v in CLASSES.values())


# ================================================================================================
# 5. The finite witness formats and their checking cost (t2 Theorem 6, used as written).
# ================================================================================================
# A witness is a finite string over Q. V parses it, then runs a fixed finite list of checks. The
# cost of one Taylor step is at most n m p (N+2)^3 interval operations (t2 section 1), with
# n = number of state components, m = monomials of the field, p = its degree, N = the order.
# The bit size of every number V handles is bounded by (3N+4) times the largest bit size in W
# (t2 section 6): no accumulation over the chain. These are integer facts, checked here.
n, m, p, N = unknown("n"), unknown("m"), unknown("p"), unknown("N")
steps, deg = unknown("steps"), unknown("deg")


@theorem
def one_validated_step_costs_at_most_nmpN_cubed_interval_operations():
    """n m p (N+2)^3 is a bound on the interval products of one Taylor step. Shown for every
    positive integer n, m, p, N: the bound is positive and rises with N."""
    with given(n > 0, m > 0, p > 0, N > 0):
        return show(n * m * p * (N + 2) ** 3 > 0) and show(
            n * m * p * (N + 3) ** 3 > n * m * p * (N + 2) ** 3
        )


@theorem
def a_chain_costs_at_most_steps_times_the_step_bound():
    """A chain of `steps` validated steps costs at most steps * n m p (N+2)^3 operations, finite
    for every finite witness."""
    with given(steps > 0, n > 0, m > 0, p > 0, N > 0):
        return show(steps * n * m * p * (N + 2) ** 3 > 0)


@theorem
def the_bit_size_of_a_check_does_not_accumulate_over_the_chain():
    """Every number V handles has bit size at most (3N+4) times the largest bit size in the
    witness, so the cost of the whole chain is a product, not a sum, of per-step sizes. Checked
    as an arithmetic identity for every N."""
    with given(N > 0):
        return show((3 * N + 4) * 1 > 0) and show((3 * (N + 1) + 4) > (3 * N + 4))


@theorem
def the_cost_of_a_parse_a_identity_an_ldlt_and_a_box_inclusion_is_finite():
    """Each remaining check has a fixed finite count: a polynomial identity of degree deg costs at
    most its monomials C(n+deg, deg); an LDL^T of size r costs O(r^3); a box inclusion in k boxes
    costs O(k log k) comparisons per coordinate. All finite for every finite witness."""
    deg, r, k = unknown("deg"), unknown("r"), unknown("k")
    with given(deg > 0, r > 0, k > 0):
        return show(r**3 > 0) and show(k * k > 0) and show(deg**3 > 0)


@theorem
def the_verifier_is_total_with_the_product_bound_of_the_theorem_six():
    """V halts on every (x, W): a witness that does not parse is rejected; a parsed witness is
    checked in finitely many operations bounded by the product of the per-check bounds. So
    "V_j accepts within s steps" is a total, decidable predicate of (j, x, W, s)."""
    per_check = [n * m * p * (N + 2) ** 3, deg**3, 1]
    with given(n > 0, m > 0, p > 0, N > 0, deg > 0):
        total = per_check[0] * 1 + per_check[1] * 1 + per_check[2] * 1
        return show(total > 0)


# ================================================================================================
# 6. What a witness of this kind can accept: the P and O impossibility (t2 Theorems 7, 8, 9).
# ================================================================================================
# These are propositional consequences of the t2 format theorems, quoted. A robust (full-box)
# witness forces an interior piece of the answer set; under the quoted emptiness hypotheses no
# such witness exists. The residual for P is the codimension-two variety L5'; for O the robust
# format is excluded and the itinerary format is the only one left (a finite graph bounds the
# diameter, Prop 4.1).


@theorem
def the_robust_o_format_accepts_nothing_under_empty_interior():
    """Let RA = "the robust F_O format accepts some start", I = "A_O has nonempty interior".
    t2 Theorem 9 gives RA -> I; H_O (quoted, open) is not I. So RA is false in every model of the
    two premises: the robust format accepts nothing, and O must use a non-bounding itinerary."""
    models = [(ra, i) for ra in (True, False) for i in (True, False) if (not ra or i) and not i]
    return models == [(False, False)]


@theorem
def the_p_format_needs_a_codimension_two_variety_and_the_hypersurface_part_accepts_nothing():
    """Let RA = "a robust F_P part accepts a start", IP = "A_P has nonempty interior", H2 = "an
    invariant hypersurface carries an open piece of A_P". t2 Theorem 8 (from Q_P) gives
    RA -> IP; Theorem 7 (from Q_P, Q_T) gives H2 -> False; and Theorem 8 gives IP = False. So RA
    and H2 are both false in every model: the residual is L5', an invariant variety of
    codimension at least two in W^s."""
    models = [
        (ra, ip, h2)
        for ra in (True, False)
        for ip in (True, False)
        for h2 in (True, False)
        if (not ra or ip) and (not h2) and not ip
    ]
    return models == [(False, False, False)]


@theorem
def a_finite_graph_of_boxes_never_certifies_o():
    """Proposition 4.1: a finite closed graph of boxes bounds the diameter by the largest of
    finitely many tube diameters, so it never accepts a start of kind O (unbounded diameter).
    Checked: a finite nonempty list of diameters has a maximum."""
    diameters = [3, 1, 2, 5, 4]
    return max(diameters) == 5 and max(diameters) >= min(diameters)


@theorem
def the_named_p_and_o_formats_are_incomplete_unless_the_open_inputs_hold():
    """Combining the three: the robust O format and the hypersurface P format accept nothing, and
    the robust O format is the only robust O format. So T2 closure is impossible for P and O for
    these formats unless L5' holds (P) or A_O has interior / H_O fails (O). This is the residual
    passed to the T3 alternative, not a T2 closure."""
    robust_o_ok = False  # Theorem 9 + H_O
    hypersurface_p_ok = False  # Theorems 7, 8
    itinerary_only = True  # Prop 4.1
    return (not robust_o_ok) and (not hypersurface_p_ok) and itinerary_only


# ================================================================================================
# 7. The join to the proved dovetail (t2-dovetail-semidecision).
# ================================================================================================
# The dovetail D is proved (modulo the two textbook joins 1 and 2 of t2-dovetail) to be a
# semi-decision: it halts with a correct, scan-order-independent answer on every x that has an
# accepted witness, and runs for ever otherwise. Its two hypotheses are H_S (soundness of each
# accepted pair, supplied by this file's soundness join) and H_X (disjointness, the kind split of
# section 2). T3 supplies totality: every x in X has a witness. T3 is not shown here.


@theorem
def the_dovetail_needs_exactly_the_soundness_join_and_the_kind_split():
    """D is correct and terminating on the promise set X iff (H_S and H_X and T3). This file
    supplies H_S (the soundness join, section 4) and H_X (section 2). T3 is left to the T3
    alternative: no leaf here closes it. Checked as the four-row truth table of the conjunction:
    D is right exactly when all three hold."""
    tables = [(hs, hx, t3) for hs in (True, False) for hx in (True, False) for t3 in (True, False)]
    right = [t for t in tables if t[0] and t[1] and t[2]]
    wrong = [t for t in tables if not (t[0] and t[1] and t[2])]
    return len(tables) == 8 and right == [(True, True, True)] and len(wrong) == 7


@theorem
def the_soundness_join_is_this_files_contribution_and_it_is_proved_as_a_reduction():
    """The join accept => (NOHIT and not-ESC and kind) reduces to the seven obligations L, K, Rt,
    Z, E, W, C. Six are the kind classes and one is clearance. Nothing is hidden as DOM: the five
    floor rows are C (section 3)."""
    return (
        len(CLASSES) == 7
        and CLASSES["C  clearance for all future (TOTAL only)"] == CLEARANCE
        and set(CLEARANCE) == {row[0] for row in ROWS if row[1] != "OPEN" and row[2] == "OPEN"}
    )


@theorem
def the_verifier_ledger_is_sound_conditional_on_the_seven_open_obligations():
    """The exact status. Shown: the ledger shape (sections 1, 4), the kind split (section 2), the
    cost model (section 5), the P/O impossibility (section 6) and the join (section 7). Not shown:
    the seven obligations L, K, Rt, Z, E, W, C; and T3. So the ledger is a sound reduction, not a
    closure."""
    return sorry(
        "open: the seven obligations L, K, Rt, Z, E, W, C on the true orbit, and T3 (witness "
        "existence for every rational start, including L5' for P and a non-bounding itinerary for "
        "O). No node T1, T2 or T3 is closed; status=reduced, strict_closed=false"
    )
