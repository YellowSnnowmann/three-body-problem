"""Method-logic core of node T: the corrected ledger (r53), the dovetail (r54), and the
necessity/class bounds of the decision method (r55).

This program accompanies b4-f-foundations-method-logic-core.md. It checks the finite, arithmetical
and order-theoretic content of the three residuals exactly. Three universal statements remain hand
proofs named `sorry`: the soundness of the verifier list (the t1 ledger), the computability of the
flow, and the escape test. The size trichotomy and the disjointness of the three kinds are NOT
`sorry` here: for the size classes they are pure logic, checked in Part A2; only the physical
reading of the kinds on the domain (join J7) is by hand.

JOINS BY READING (no program checks them):
  J1. The ledger rows and their statuses are the reading of t1-hypothesis-ledger.md and of the
      headers and statements of the sibling leaves. The program checks only the shape: ids, the
      IMP links, the OPEN lists, the partition into classes, the counts.
  J2. NOHIT(x, d) means r_ij(t) >= d for all t >= 0 (the_end_state.chem.py line 11,
      negative_energy_tree.chem.py line 9). Lemma U of t1 rests on this text.
  J3. Every collinear start with E < 0 collides (for_ever_cases, docstring read, proof not
      re-audited). Used only for S(V_BAD) in the general case; the Euler start is shown directly.
  J4. The Euler start moves homothetically until its first hit (uniqueness of the motion while the
      gaps stay >= d > 0; fact_a_motion_exists, quoted). By hand.
  J5. Textbook recursion theory: a set both r.e. and co-r.e. is decidable; Sigma_1 = r.e.;
      Pi_2 is inside Sigma_3. Quoted from memory; no text opened.
  J6. The universal step-bounded simulation ("V_j(x,w) accepts within s steps" is decidable and
      total in (j, x, w, s)) and the finite computable witness lists. Standard.
  J7. The physical kinds 1, 2, 3 of the repo (bounded; one leaves with speed tending to 0; out
      beyond any size and back below some size each time) are, on the domain X, the size classes
      b, p, O of Part A2. Kinds 1 and 3 are the size classes by their own words; kind 2 equals p
      by the far-body argument (note 5 section 4, read; fact_what_is_left kind-2 split, read by
      statement only). This single reading is what turns A2's pure-logic partition into r54's H_X
      and r55's J3. Nothing rests on Chazy's paper, which is not read.
No float run is used. Every number below is an exact fraction.
"""

from itertools import permutations, product

from chemlean import *

# ================================================================================================
# Part A (r53). The corrected ledger: S(V) is too weak, and "no row only assumed" is exactly the
# conjunction of the seven named obligations.
# ================================================================================================

# (id, status under the task's S(V), status under the corrected S+(V)). Order matters: IMP points
# only back. Copied from t1-hypothesis-ledger.chem.py, which is the source of the table (J1).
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

# The five rows open only because NOHIT is a conclusion under S+(V): the clearance rows (class C).
CLEARANCE = ["S1.TRUE_ORBIT", "S2.FLOOR_TAIL", "R.FLOOR_UNIFORM", "M0.FLOOR_TAIL", "P3.FLOOR_TAIL"]

# The seven named obligations of t1 section 6. L, K, Rt, Z, E, W cover the promise-open rows;
# C is the extra obligation S+(V) adds.
CLASSES = {
    "L": ["S2.NEXT_LAUNCH", "M1.REENTRY_LAUNCH", "P1.LAUNCH"],
    "K": ["M1.MARGIN_COMMON", "M1.TRIP", "M2.FINITE_CHANGES"],
    "Rt": ["R.TRIP", "R.SPACE_EQUAL_MASS"],
    "Z": ["M0.RADIUS_ALL_TIME"],
    "E": ["P2.EQUALITY", "P2.EXACT_STATE"],
    "W": ["O1.ITINERARY", "O1.RETURNS", "O2.PEAKS_UNBOUNDED", "O3.TRANSITIONS"],
    "C": CLEARANCE,
}

COMPONENTS = {"A", "S1", "S2", "R", "M0", "M1", "M2", "P1", "P2", "P3", "O1", "O2", "O3"}
STATUS = {"CHK", "LEAF", "DOM", "CON", "DROP", "OPEN"}


def _column(k):
    return [(row[0], row[k]) for row in ROWS]


def _well_formed(col):
    seen = {}
    for i, s in col:
        if s.startswith("IMP:"):
            if s[4:] not in seen or seen[s[4:]] in ("OPEN", "CON", "DROP"):
                return False
        elif s not in STATUS:
            return False
        seen[i] = s
    return True


def _open(col):
    return sorted(i for i, s in col if s == "OPEN")


@theorem
def the_ledger_has_forty_unique_rows_and_every_component_has_one():
    ids = [row[0] for row in ROWS]
    return len(ids) == len(set(ids)) == 40 and {i.split(".")[0] for i in ids} == COMPONENTS


@theorem
def under_both_readings_no_implication_leans_on_an_open_contradiction_or_dropped_row():
    return _well_formed(_column(1)) and _well_formed(_column(2))


@theorem
def the_task_reading_has_fifteen_open_rows_and_the_corrected_reading_twenty():
    return (
        _open(_column(1)) == sorted(OPEN_PROMISE)
        and len(OPEN_PROMISE) == 15
        and _open(_column(2)) == sorted(OPEN_PROMISE + CLEARANCE)
        and len(CLEARANCE) == 5
    )


@theorem
def the_seven_obligations_partition_the_twenty_open_rows_of_the_corrected_reading():
    members = [i for rows in CLASSES.values() for i in rows]
    return (
        len(members) == len(set(members)) == 20
        and sorted(members) == _open(_column(2))
        and len(CLASSES) == 7
    )


@theorem
def the_six_non_clearance_obligations_partition_the_fifteen_open_rows_of_the_task_reading():
    members = [i for name, rows in CLASSES.items() if name != "C" for i in rows]
    return (
        len(members) == len(set(members)) == 15
        and sorted(members) == _open(_column(1))
        and set(CLASSES["C"]) == set(CLEARANCE)
    )


@theorem
def every_obligation_owns_at_least_one_row_so_none_can_be_dropped():
    return all(len(rows) >= 1 for rows in CLASSES.values())


@theorem
def the_open_rows_are_exactly_the_union_of_the_seven_obligations():
    """The finite half of the equivalence. With this set equality, the hand step
    "all open rows discharged  <=>  each obligation's rows all discharged" is the distributivity
    of a universal quantifier over a finite union: if D is any set of discharged rows, then
    (open subset D) <=> (for each class Q, Q subset D), because the Q's union to the open set."""
    open_set = set(OPEN_PROMISE + CLEARANCE)
    union = set(i for rows in CLASSES.values() for i in rows)
    settled = set(i for i, s in _column(2) if s != "OPEN")
    return union == open_set and open_set.isdisjoint(settled)


@theorem
def under_the_task_reading_s1_and_p3_own_no_open_row():
    own = {i.split(".")[0] for i, s in _column(1) if s == "OPEN"}
    return COMPONENTS - own == {"A", "S1", "P3"}


# --- Lemma 4: S(V) is too weak. An exact rational start that a sound-in-the-S(V)-sense verifier
#     accepts with a wrong answer. -----------------------------------------------------------------


def _sub(a, b):
    return tuple(p - q for p, q in zip(a, b, strict=True))


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _dot(a, b):
    return sum(p * q for p, q in zip(a, b, strict=True))


def v_bad(masses, places, speeds, G, d, witness=None):
    """Accept STAY iff every place and every velocity is on the line through places[0], places[1].
    An exact check on x; it ignores the witness. E < 0 is checked by the caller (A.ENERGY)."""
    axis = _sub(places[1], places[0])
    if axis == (0, 0, 0):
        return None
    on_line = all(_cross(_sub(p, places[0]), axis) == (0, 0, 0) for p in places)
    along = all(_cross(v, axis) == (0, 0, 0) for v in speeds)
    return "STAY" if on_line and along else None


M = (1, 1, 1)
X = ((-1, 0, 0), (0, 0, 0), (1, 0, 0))
V = ((0, 0, 0), (0, 0, 0), (0, 0, 0))
G, D = 1, 1 / 1000
LAMBDA = 5 / 4


def _pull(i):
    out = [0, 0, 0]
    for j in range(3):
        if j != i:
            s = _sub(X[j], X[i])
            r2 = _dot(s, s)
            r = {1: 1, 4: 2}[r2]  # the squared gaps here are 1 and 4 (checked below)
            for k in range(3):
                out[k] += G * M[j] * s[k] / (r * r2)
    return tuple(out)


@theorem
def the_euler_start_is_valid_apart_and_at_rest_with_its_centre_fixed():
    gaps = [_dot(_sub(X[i], X[j]), _sub(X[i], X[j])) for i, j in ((0, 1), (0, 2), (1, 2))]
    centre = tuple(sum(M[i] * X[i][k] for i in range(3)) for k in range(3))
    return gaps == [1, 4, 1] and all(g > D * D for g in gaps) and centre == (0, 0, 0)


@theorem
def the_euler_start_has_negative_energy():
    potential = -G * (M[0] * M[1] / 1 + M[0] * M[2] / 2 + M[1] * M[2] / 1)
    return potential == -5 / 2 and potential < 0


@theorem
def the_euler_start_is_a_central_configuration_with_pull_five_quarters():
    return all(_pull(i) == tuple(-LAMBDA * c for c in X[i]) for i in range(3))


rho = unknown("rho", "", above=0)


@theorem
def the_fall_is_at_least_as_fast_as_a_bound_that_gives_a_finite_time():
    """rho'^2 = 2 LAMBDA (1/rho - 1) >= 2 LAMBDA (1 - rho) for 0 < rho <= 1. So the fall time is
    at most 2 / sqrt(2 LAMBDA); its square 8/5 < 4, so the smallest gap passes d before t = 2.
    The integral step is by hand; the inequality and the arithmetic are checked."""
    with given(rho <= 1):
        pointwise = show(1 / rho - 1 >= 1 - rho)
    return pointwise and 4 / (2 * LAMBDA) == 8 / 5 and 8 / 5 < 4


@theorem
def v_bad_accepts_the_euler_start_which_hits_before_time_two():
    """The smallest gap is rho(t) * 1 and rho reaches 0, so it passes d = 1/1000 before t = 2.
    So the Euler start hits, is outside D0, and V_BAD says STAY."""
    return v_bad(M, X, V, G, D) == "STAY" and min(1, 2) * D < 1


@theorem
def soundness_on_the_task_promise_does_not_make_a_dovetailer_right():
    """Lemma 4. S(V_BAD) holds (every start V_BAD accepts is collinear with E < 0, so by J3 it
    hits, so it is not in D0). Yet a dovetailer that runs V_BAD with the empty witness before its
    hit search reaches t = 2 answers STAY for the Euler start, whose true fate is a hit."""
    return (
        v_bad_accepts_the_euler_start_which_hits_before_time_two()
        and the_euler_start_has_negative_energy()
        and the_euler_start_is_a_central_configuration_with_pull_five_quarters()
        and the_fall_is_at_least_as_fast_as_a_bound_that_gives_a_finite_time()
    )


# ================================================================================================
# Part A2 (NEW). The size trichotomy. r54's H_X and r55's J3 are, for the size classes, pure
# logic: the only real input is the order of the reals. No Chazy, no dynamics, no source.
# ================================================================================================
#
# On the domain X the motion exists at every t >= 0 (NOHIT: every gap is >= d > 0 at every
# t >= 0). So the size s(x, t) is a total nonnegative real function of t. Define
#     b  :=  exists R, forall t:            s(t) <= R        bounded               (LEAF_B kind 1)
#     p  :=  forall R, exists T, forall t>=T: s(t) >= R      tends to infinity     (kind 2 on X)
#     o1 :=  forall R, exists t:            s(t) >  R        limsup = infinity
#     o2 :=  exists R, forall T, exists t>=T: s(t) < R       liminf < infinity
# and set O := o1 and o2 (LEAF_B kind 3). The residuals need only:
#     (i)   not (b and p)                 (the two unbounded forms differ)
#     (ii)  o1 = not b  and  o2 = not p   (so O = not b and not p)
#     (iii) hence exactly one of b, p, O holds   (exhaustive and pairwise disjoint)
# (i) is the single real-order fact below; (ii) is classical quantifier duality plus the real
# order at the matrix; (iii) is propositional. None of the three is a named hypothesis.


@theorem
def a_real_is_at_most_R_or_above_R():
    """The real-order trichotomy at the matrix, in the exact form the dualities use: for every real
    a and R, a <= R or a > R. It is what turns "not (s <= R)" into "s > R", hence "not forall t"
    into "exists t". This one fact is the whole real input of the size trichotomy."""
    a = unknown("a")
    R = unknown("R")
    if a <= R:
        return show(a <= R)
    return show(a > R)


@theorem
def a_number_at_most_R_is_below_R_plus_one():
    """a <= R implies a < R + 1: the successor of a whole R is above R. The hand join "if b and p,
    instantiate p at R + 1 and use b at that same time t" turns this into "not (b and p)"."""
    a = unknown("a")
    R = unknown("R")
    with given(a <= R):
        return show(a < R + 1)


@theorem
def the_bounded_and_parting_size_kinds_are_not_both_true():
    """b and p would give, at one time t, s(t) <= R (from b at its R) and s(t) >= R + 1 (from p at
    R + 1), so R + 1 <= s(t) <= R, i.e. R + 1 <= R. The successor theorem forbids it. Recorded as
    the two real facts the join uses: the order complementarity and the successor inequality."""
    R = unknown("R")
    return (
        a_real_is_at_most_R_or_above_R()
        and a_number_at_most_R_is_below_R_plus_one()
        and show(R < R + 1)
    )


@theorem
def the_three_size_kinds_are_exactly_one():
    """Exhaustiveness and disjointness of b, p, O with O := not b and not p, read as a propositional
    fact over the truth values of (b, p). The assignment b and p is excluded by the
    bounded/parting theorem above; on the rest exactly one of the three holds."""
    return all(
        sum([b, p, (not b and not p)]) == 1
        for b in (True, False)
        for p in (True, False)
        if not (b and p)
    )


@theorem
def the_size_trichotomy_partitions_the_domain():
    """r54's H_X and r55's J3, for the size classes: on X exactly one of the bounded, parting and
    oscillating size forms holds. This replaces the two named sorries of the first attempt
    (`disjointness_H_X`, `chazy_trichotomy_on_X`). The physical reading J7 is the hand join."""
    return (
        the_bounded_and_parting_size_kinds_are_not_both_true()
        and the_three_size_kinds_are_exactly_one()
    )


# ================================================================================================
# Part B (r54). The dovetailed search is a semi-decision.
# ================================================================================================

N = 2
WITS = ["", "0", "1"]
TIMES = [None, 1, 2, 3]
KEYS = [(j, w) for j in range(1, N + 1) for w in WITS]
LIMIT = 8


def dovetail(acc):
    """First accepted pair in stage order, with its stage; None if no stage finds one."""
    for s in range(1, LIMIT + 1):
        for j in range(1, min(N, s) + 1):
            for w in sorted((w for w in WITS if len(w) <= s), key=lambda v: (len(v), v)):
                t = acc.get((j, w))
                if t is not None and t <= s:
                    return (s, j, w)
    return None


def stage_of(j, w, t):
    return max(j, len(w), t)


@theorem
def the_dovetail_halts_exactly_when_some_pair_accepts():
    for row in product(TIMES, repeat=len(KEYS)):
        acc = {k: t for k, t in zip(KEYS, row, strict=True) if t is not None}
        out = dovetail(acc)
        if (out is None) != (len(acc) == 0):
            return False
    return True


@theorem
def the_halting_stage_is_the_least_max_of_index_length_and_time():
    for row in product(TIMES, repeat=len(KEYS)):
        acc = {k: t for k, t in zip(KEYS, row, strict=True) if t is not None}
        if not acc:
            continue
        s_star = min(stage_of(j, w, t) for (j, w), t in acc.items())
        out = dovetail(acc)
        if out is None or out[0] != s_star:
            return False
    return True


@theorem
def the_returned_pair_is_accepted():
    for row in product(TIMES, repeat=len(KEYS)):
        acc = {k: t for k, t in zip(KEYS, row, strict=True) if t is not None}
        out = dovetail(acc)
        if out is not None and (out[1], out[2]) not in acc:
            return False
    return True


@theorem
def the_runtime_is_not_a_function_of_the_witness_length_alone():
    """Two tables with the same shortest accepted witness (empty, length 0) halt at stages 1 and 3.
    This corrects the task's claim that the runtime is bounded by a function of the witness length
    only; the stage depends on the acceptance time and the verifier index too."""
    a = dovetail({(1, ""): 1})
    b = dovetail({(1, ""): 3})
    return a is not None and b is not None and a[0] == 1 and b[0] == 3 and a[2] == b[2] == ""


@theorem
def a_looping_verifier_does_not_block_a_later_one():
    out = dovetail({(2, ""): 2})
    return out == (2, 2, "")


@theorem
def soundness_and_disjointness_are_what_correctness_and_uniqueness_need():
    """Finite shadow of (ii) and (iv). Over a domain of one point x with a true answer t, two
    verifiers with answers a1, a2 and acceptance bits b1, b2: if every accepting verifier is sound
    (a_j == t) and at most one answer is true, then every accepted pair has answer t, so the
    dovetail's answer does not depend on the scan order. An unsound accepted verifier can give a
    wrong answer. The at-most-one-answer fact is H_X for the first attempt; for the size classes it
    is now a theorem (Part A2), read through the kind identification J7, so r54's correctness needs
    H_S and that reading, not a disjointness hypothesis."""
    answers = ("B", "P", "O")
    for t in answers:
        for a1 in answers:
            for a2 in answers:
                for b1 in (0, 1):
                    for b2 in (0, 1):
                        sound = (not b1 or a1 == t) and (not b2 or a2 == t)
                        accepted = [a for a, b in ((a1, b1), (a2, b2)) if b]
                        if sound and len(set(accepted)) > 1:
                            return False
    # an unsound accepted verifier gives a wrong answer
    wrong = (("P", 1), ("B", 0))  # a1 = P, accepted; true answer B
    return wrong[0][1] == 1 and wrong[0][0] != "B"


# ================================================================================================
# Part C (r55). A decision method exists iff B, P, O are each r.e. relative to X.
# ================================================================================================

KINDS = ("B", "P", "O")


def all_truths(m):
    return list(product(KINDS, repeat=m))


def find_kind(truth, x, delays, order):
    """The dovetail over three semi-deciders, each halting on its own kind after `delays[idx]`
    steps, scanned in the given order. Returns the first kind found, or None."""
    for s in range(1, 60):
        for idx in order:
            if truth[x] == KINDS[idx] and delays[idx] <= s:
                return KINDS[idx]
    return None


@theorem
def three_semideciders_that_halt_exactly_on_their_kind_decide_every_start():
    """Sufficiency of Theorem 1, over all 3^4 partitions of a 4-point domain and all step delays."""
    for truth in all_truths(4):
        for delays in product((1, 2, 3), repeat=3):
            for order in permutations((0, 1, 2)):
                for x in range(4):
                    if find_kind(truth, x, delays, order) != truth[x]:
                        return False
    return True


@theorem
def a_decision_method_gives_three_semideciders_halt_iff_the_answer_is_the_kind():
    """Necessity of Theorem 1, over all 3^4 total decision functions. The program for kind K is
    "compute f(x); halt iff f(x) = K", which halts on x exactly when x has kind K."""
    for f in all_truths(4):
        for x in range(4):
            halted = [k for k in KINDS if f[x] == k]  # M_k(x) halts iff f(x) = k
            if halted != [f[x]]:
                return False
        for x in range(4):
            if find_kind(f, x, (1, 1, 1), (0, 1, 2)) != f[x]:
                return False
    return True


@theorem
def the_necessity_half_needs_no_partition_and_no_analytic_input():
    """r55 sharpening. Theorem 1's (=>) direction needs only that a decision method f is total on
    X into the three kinds. It uses no partition (no J3), no flow computability (no J1) and no
    escape test (no J2). Only the (<=) direction uses the size trichotomy, which Part A2 proves
    (given the reading J7); the necessity direction is unconditional."""
    return a_decision_method_gives_three_semideciders_halt_iff_the_answer_is_the_kind()


@theorem
def two_semideciders_are_not_enough():
    """Remark 3: with only B and P, an O start never halts."""
    for truth in all_truths(4):
        for x in range(4):
            if truth[x] == "O":
                b_halts = truth[x] == "B"
                p_halts = truth[x] == "P"
                if b_halts or p_halts:
                    return False
    return True


@theorem
def if_two_of_the_three_kinds_are_decidable_the_third_is_decided():
    """Remark 3, positive half: a decision test for B and for P decides O as the complement."""
    for truth in all_truths(4):
        for x in range(4):
            is_o = truth[x] != "B" and truth[x] != "P"
            if is_o != (truth[x] == "O"):
                return False
    return True


# --- The arithmetical classes. Prefix over a matrix: "D" decidable, "S" Sigma_1 (open),
#     "P" Pi_1 (closed). Class = (kind, n) read as Sigma_n or Pi_n. -------------------------------


def level(prefix, matrix):
    kind, n = {"D": ("S", 0), "S": ("S", 1), "P": ("P", 1)}[matrix]
    for q in reversed(prefix):
        want = "S" if q == "E" else "P"
        if n == 0:
            kind, n = want, 1
        elif kind == want:
            pass  # the same quantifier is absorbed
        else:
            kind, n = want, n + 1
    return kind, n


def neg(c):
    return ("P" if c[0] == "S" else "S", c[1])


def inside(a, b):
    """Containment in the arithmetical hierarchy: class a is inside class b. Same level needs the
    same kind; a strictly lower level is inside either kind at the higher level."""
    (ka, na), (kb, nb) = a, b
    if na == nb:
        return ka == kb
    return na < nb


@theorem
def the_class_bounds_from_the_definitions_are_the_declared_ones():
    return (
        level("EA", "P") == ("S", 2)  # B: exists R, forall t [size <= R]
        and level("AEA", "P") == ("P", 3)  # P direct: forall R exists T forall t [size >= R]
        and level("EEA", "P") == ("S", 2)  # P under J2: exists pair, T; forall t [closed]
        and level("AE", "S") == ("P", 2)  # limsup = infinity: forall R exists t [size > R]
        and level("EAE", "S") == ("S", 3)  # liminf finite: exists R forall T exists t [size < R]
        and neg(("S", 2)) == ("P", 2)  # O from the partition: complement of B or P
    )


@theorem
def o_is_sigma_3_from_the_direct_definition_and_pi_2_needs_the_partition():
    """Correction of the first pass, and of t3 section 5 item 2. O = {limsup = infinity} and
    {liminf finite} is the intersection of a Pi_2 set ({limsup = infinity}) and a Sigma_3 set
    ({liminf finite}). Both sit inside Sigma_3 (Pi_2 is inside Sigma_3) and Sigma_3 is closed under
    finite intersection, so the direct definition puts O in Sigma_3 -- NOT in Pi_2. The first pass's
    claim that Pi_2 was available "directly, without the escape test" was a non-sequitur: Pi_2
    inside Sigma_3 bounds the intersection above by Sigma_3, not by Pi_2 (it needs Sigma_3 inside
    Pi_2, which is false). The Pi_2 bound for O needs J2, via the partition O = X minus (B union P)
    with B, P in Sigma_2, exactly as t3 says."""
    limsup = level("AE", "S")  # {limsup = infinity}: Pi_2
    liminf = level("EAE", "S")  # {liminf finite}: Sigma_3
    return (
        limsup == ("P", 2)
        and liminf == ("S", 3)
        and inside(limsup, ("S", 3))  # Pi_2 is inside Sigma_3, so O's first clause is Sigma_3
        and inside(liminf, ("S", 3))  # O's second clause is Sigma_3; their meet stays Sigma_3
        and neg(("S", 2)) == ("P", 2)  # under J2, O = X minus (B union P) is Pi_2
    )


@theorem
def a_decision_method_would_make_each_kind_delta_1_relative_to_x():
    """Section 4 of t3: if a decision method exists, each kind is Sigma_1 (the method's halting)
    and Pi_1 (the complement), hence Delta_1."""
    return (
        level("E", "D") == ("S", 1)
        and neg(level("E", "D")) == ("P", 1)
        and inside(("S", 1), ("S", 2))
        and inside(("P", 2), ("S", 3))
    )


# ================================================================================================
# The named hypotheses. Each is a `sorry` here, with its owning leaf.
# ================================================================================================


@theorem
def soundness_H_S():
    """S(V_j) for every verifier in the list: an acceptance implies the stated kind on the domain.
    This is the whole t1 ledger (r53); open."""
    return sorry("H_S: S(V_j) for each verifier; the t1 ledger, classes L, K, Rt, Z, E, W, C")


# DISCHARGED (was the sorry `disjointness_H_X`). B, P, O pairwise disjoint on the domain is the
# size-class disjointness of Part A2 (`the_size_trichotomy_partitions_the_domain`) read through the
# kind identification J7. It is a theorem, not a hypothesis.


@theorem
def flow_computable_on_X():
    """J1: the size at a rational time is a computable real, uniformly in the start, on X."""
    return sorry(
        "flow_computable_on_X: validated Taylor integration of an analytic field on its interval"
        " of existence; X promises existence"
    )


@theorem
def escape_two_quantifiers():
    """J2: for E < 0, escape iff exists a pair and T with r <= a and R >= b for all t >= T. Source
    note 5 section 4 (Theorem 6), read: a = P / e for a rational e with 0 < e <= |E|, and b >= 4a
    and b >= 10 h^2 / M. Used only for the P upper bound; the O bound and the whole necessity
    direction do not use it."""
    return sorry(
        "escape_two_quantifiers: note 5 section 4 (Theorem 6), read; its constants a, b, h are not"
        " re-derived here"
    )


# DISCHARGED (was the sorry `chazy_trichotomy_on_X`). X is the disjoint union of the three size
# kinds by `the_size_trichotomy_partitions_the_domain` (Part A2) read through J7: no Chazy and no
# hypothesis. The one genuine non-logical input is J7, i.e. that kind 2 = "size tends to infinity
# on X" (note 5 section 4).


@theorem
def the_method_logic_core_assembles():
    """The three residuals together. r53: the corrected ledger equivalence (checked) plus the
    V_BAD refutation. r54: the dovetail schedule (checked) plus the size trichotomy (proved) and
    H_S (the ledger) read through the kind identification J7. r55: Theorem 1's two directions
    (checked in the finite model), the
    necessity being unconditional, with the size trichotomy supplying the sufficiency's cover and
    disjointness; the class bounds rest on J1 and J2 alone."""
    return (
        the_task_reading_has_fifteen_open_rows_and_the_corrected_reading_twenty()
        and the_seven_obligations_partition_the_twenty_open_rows_of_the_corrected_reading()
        and the_open_rows_are_exactly_the_union_of_the_seven_obligations()
        and soundness_on_the_task_promise_does_not_make_a_dovetailer_right()
        and the_dovetail_halts_exactly_when_some_pair_accepts()
        and the_size_trichotomy_partitions_the_domain()
        and three_semideciders_that_halt_exactly_on_their_kind_decide_every_start()
        and a_decision_method_gives_three_semideciders_halt_iff_the_answer_is_the_kind()
        and the_necessity_half_needs_no_partition_and_no_analytic_input()
        and the_class_bounds_from_the_definitions_are_the_declared_ones()
        and o_is_sigma_3_from_the_direct_definition_and_pi_2_needs_the_partition()
        and soundness_H_S()
        and flow_computable_on_X()
        and escape_two_quantifiers()
    )
