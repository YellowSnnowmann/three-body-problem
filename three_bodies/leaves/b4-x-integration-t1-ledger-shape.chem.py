"""Leaf b4-x-integration-t1-ledger-shape, second pass: the SHAPE of the T1 hypothesis ledger
(residual r81), the equivalence refuted as vacuous, the corrected equivalence (it is the partition),
the soundness half with its named interface, and the V_BAD refutation of the promise reading S(V).

Group x-integration. This file replaces the first pass's program of the same name; nothing in the
repo is edited.

WHAT THE FIRST PASS CLAIMED, AND WHAT IS WRONG WITH IT (the point of this file):

  The first pass called the two boolean identities
  "no row only assumed <=> L and K and Rt and Z and E and W (& C)" THE LOAD-BEARING REDUCTION, and
  concluded "T1 reduces to the seven obligations and to nothing else". Both are wrong:

  1. As computed, the identity is VACUOUS. The class lists (CLASSES) are exactly the OPEN rows, so
     on the ledger's actual statuses every class has an OPEN row: all(_holds(col, CLASSES[k])) is
     False, and there is an OPEN row: _no_row_only_assumed(col) is False. The "identity" is the
     constant False == False (theorem the_previous_equivalence_both_sides_are_false_on_the_data).
     It carries NO content beyond the partition.

  2. The identity is the PARTITION, and nothing more: for an ARBITRARY assignment of open/settled to
     the rows, "the ledger has no open row" equals "no obligation row is open AND every base row is
     settled" precisely because the obligation rows (the six classes and C) together with the base
     rows partition the 40 rows. That is a propositional fact about a partition (a conjunction over
     a partition is the conjunction of its parts); the program checks it for a family of
     assignments, and it follows for all of them from the partition (theorem
     the_obligation_rows_partition_the_ledger_so_the_equivalence_is_exactly_it).

  3. So T1 does NOT reduce "to the seven obligations and nothing else". The soundness half needs the
     seven obligations AND the audit interface: that the ledger is a correct and complete list of
     the hypotheses of the three verifiers' soundness proofs. That interface is a READING of the
     repo (the assembly layer the audit B-NONH-AUDIT names as the largest unowned obligation); it is
     not a finite computation over 40 rows and not a mathematical gap chemlean could close. The
     first pass hid it inside one `sorry` called J-SOUND. Here it is named outright (join J-AUDIT),
     and the `sorry` is gone because it named no step.

WHAT IS SHOWN EXACTLY (finite computation over the data, no float, no sorry): the shape and the
partition; the corrected equivalence (the partition identity, for a family of assignments); the IMP
settled-closure and the truth propagation (the bookkeeping half of Lemma 2); the exact arithmetic of
the Euler start and of V_BAD. WHAT IS BY HAND: Lemma 2' (given J-AUDIT, the seven obligations give
T1). WHAT IS A READING (joins): J-ROW, J-NOHIT, J-AUDIT, J4, J5, J-E0.

Joins made by reading, no program below checks them:

  J-ROW.   Each row (id, promise status, total status) is a reading of LEAF_B.md, of
           t1-hypothesis-ledger.md and of the sibling leaves' headers. A status is a claim about the
           repo, not a theorem. The program checks the shape (ids, IMP links, counts, the partition,
           the corrected equivalence), never a status. Which rows state one obligation (CLASSES) is
           also a reading.
  J-NOHIT. NOHIT(x, d) means r12, r13, r23 >= d for all t >= 0 (the_end_state.chem.py line 11). D0
           of the task is {E < 0, NOHIT, no positive-speed escape}. By t1-hypothesis-ledger Lemma U
           NOHIT is itself a floor, so under the promise every floor row is DOM and the five floor
           rows of the total reading are the clearance obligation C.
  J-AUDIT. The interface the soundness half needs and does not show: the forty rows are a CORRECT
           and COMPLETE list of the hypotheses of the three composite verifiers' soundness proofs,
           with the stated statuses (a CHK row is a check on this exact x, a DOM row holds on the
           domain, a CON row sits inside a valid proof by contradiction, a LEAF row is a sibling
           leaf's claim, an IMP row follows from an earlier settled row). This is exactly the
           x-integration assembly obligation (B-NONH-AUDIT r1-r10). It is a reading of
           general_theorem.chem.py, not a finite step. The first pass's `sorry` J-SOUND was this
           reading plus the partition below; the partition is proved here, so nothing is left to
           mark as a `sorry`.
  J4.      The Euler start hits before t = 2. Its algebraic facts (a valid start, E = -5/2, central
           with pull 5/4, V_BAD accepts, t = 0 gaps above d) are checked below. That such a start
           hits is read from the repo's own shape theorem: the at-rest Euler line (equal masses at
           -1, 0, 1, mass ratio 1 = Euler's ratio, no spin) is a shape start with e < 0 and h = 0,
           so tree_shapes_that_stay.with_no_spin_they_all_meet gives that all three meet at once,
           and the smallest gap falls below d. (The first pass derived this by a hand homothetic
           reduction and fall-time integral; that hand derivation is not needed and is not used.)
  J5.      Every collinear start with E < 0 collides:
           for_ever_cases.on_a_line_with_energy_below_zero_they_collide. Its docstring was read, its
           proof was not. Only the repo's collinear V_BAD needs it; the point-verifier V_BAD^pt does
           not.
  J-E0.    Energy exactly 0 gives a size that grows without bound, hence not STAY
           (fact_what_is_left). Quoted, not re-read. Only the E = 0 refinement of V_BAD needs it.

No float run is used. Every number below is an exact fraction.
"""

from chemlean import *

# ================================================================================================
# 1. The ledger, as data. (id, status under the promise S(V), status under the total S+(V)).
# Order matters: an IMP row points only backwards. Copied from t1-hypothesis-ledger.chem.py.
# ================================================================================================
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

# The rows that are open only because NOHIT is a conclusion under S+: the clearance obligation C.
CLEARANCE = ["S1.TRUE_ORBIT", "S2.FLOOR_TAIL", "R.FLOOR_UNIFORM", "M0.FLOOR_TAIL", "P3.FLOOR_TAIL"]

# The open rows that state one obligation in different words (J-ROW; md section 4). The seventh,
# C, is CLEARANCE itself.
CLASSES = {
    "L": ["S2.NEXT_LAUNCH", "M1.REENTRY_LAUNCH", "P1.LAUNCH"],
    "K": ["M1.MARGIN_COMMON", "M1.TRIP", "M2.FINITE_CHANGES"],
    "Rt": ["R.TRIP", "R.SPACE_EQUAL_MASS"],
    "Z": ["M0.RADIUS_ALL_TIME"],
    "E": ["P2.EQUALITY", "P2.EXACT_STATE"],
    "W": ["O1.ITINERARY", "O1.RETURNS", "O2.PEAKS_UNBOUNDED", "O3.TRANSITIONS"],
}
LETTERS = ["L", "K", "Rt", "Z", "E", "W"]

COMPONENTS = {"A", "S1", "S2", "R", "M0", "M1", "M2", "P1", "P2", "P3", "O1", "O2", "O3"}
STATUS = {"CHK", "LEAF", "DOM", "CON", "DROP", "OPEN"}

ROW_IDS = [row[0] for row in ROWS]

# The rows that carry an obligation (the six classes and C) and the rows that are settled by their
# status alone (the base rows). Their union is all forty rows: the partition. (Section 4.)
OBLIGATION_ROWS = [m for k in LETTERS for m in CLASSES[k]] + list(CLEARANCE)
BASE_ROWS = [i for i in ROW_IDS if i not in set(OBLIGATION_ROWS)]


def _column(k):
    return [(row[0], row[k]) for row in ROWS]


def _well_formed(col):
    """Every IMP row names an EARLIER row that is not OPEN, CON or DROP: no circular implication
    and none that leans on an open row, a contradiction or a dropped one."""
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


def _settled(status):
    """A row is settled ("not only assumed") iff its status is not OPEN."""
    return status != "OPEN"


def _holds(col, ids):
    return all(_settled(s) for i, s in col if i in ids)


def _no_row_only_assumed(col):
    return all(_settled(s) for _, s in col)


def _closure(col):
    """The rows reachable as settled: the non-IMP, non-OPEN rows, plus IMP rows whose target is
    already reachable. An induction over the row order; the bookkeeping of Lemma 2."""
    out = set()
    for i, s in col:
        if s.startswith("IMP:"):
            if s[4:] in out:
                out.add(i)
        elif s != "OPEN":
            out.add(i)
    return out


def _truths(col, base):
    """Whether each row's fact is true, given the base rows (directly discharged) as true and an
    IMP row inheriting the truth of the row it names."""
    out = {}
    for i, s in col:
        inherited = s.startswith("IMP:") and out.get(s[4:], False)
        out[i] = i in base or inherited
    return out


def _settled_where(open_ids):
    """A row's settled flag for an arbitrary correctness assignment: settled iff not opened."""
    return {i: (i not in set(open_ids)) for i, _s1, _s2 in ROWS}


def _ledger_identity(open_ids, ids):
    """'No row is only assumed' equals 'every obligation row is settled and every base row is
    settled', for the arbitrary openness assignment open_ids, measured over the row set ids. This is
    the corrected equivalence. It holds for every assignment because the obligation rows and the
    base rows partition the forty rows. It does NOT depend on the ledger's actual statuses."""
    settled = _settled_where(open_ids)
    lhs = all(settled[i] for i in ids)
    rhs = (
        all(all(settled[m] for m in CLASSES[k]) for k in LETTERS)
        and all(settled[m] for m in CLEARANCE)
        and all(settled[i] for i in BASE_ROWS)
    )
    return lhs == rhs


# ================================================================================================
# 2. The shape, exactly. These theorems compute over the data; nothing about the repo is claimed.
# ================================================================================================
@theorem
def the_ledger_has_forty_rows_with_unique_ids_and_every_component_has_a_row():
    ids = [row[0] for row in ROWS]
    return len(ids) == len(set(ids)) == 40 and {i.split(".")[0] for i in ids} == COMPONENTS


@theorem
def in_both_readings_every_imp_row_points_back_to_an_earlier_settled_row():
    return _well_formed(_column(1)) and _well_formed(_column(2))


@theorem
def the_promise_open_rows_are_the_declared_fifteen():
    return _open(_column(1)) == sorted(OPEN_PROMISE) and len(OPEN_PROMISE) == 15


@theorem
def the_total_open_rows_are_those_fifteen_and_the_five_clearance_rows():
    return _open(_column(2)) == sorted(OPEN_PROMISE + CLEARANCE) and len(_open(_column(2))) == 20


@theorem
def the_two_readings_differ_only_in_the_domain_row_and_the_floor_rows():
    """The two columns differ only in A.DOM, S1.FLOOR_LEG, S2.FLOOR_FINITE, S2.LAUNCH_IN and the
    five clearance rows. So the total reading is the promise reading once NOHIT is a conclusion; the
    difference is exactly the clearance obligation C (t1-hypothesis-ledger section 6)."""
    differ = {row[0] for row in ROWS if row[1] != row[2]}
    floors = {"A.DOM", "S1.FLOOR_LEG", "S2.FLOOR_FINITE", "S2.LAUNCH_IN"} | set(CLEARANCE)
    return differ == floors


@theorem
def the_six_letters_and_clearance_partition_the_twenty_open_rows():
    members = [i for k in LETTERS for i in CLASSES[k]]
    return (
        len(members) == len(set(members))
        and not (set(members) & set(CLEARANCE))
        and sorted(members + CLEARANCE) == _open(_column(2))
    )


@theorem
def the_promise_open_rows_are_exactly_the_six_letters():
    members = [i for k in LETTERS for i in CLASSES[k]]
    return sorted(members) == _open(_column(1)) and not (set(CLEARANCE) & set(_open(_column(1))))


# ================================================================================================
# 3. The first pass's "equivalence" is VACUOUS. This refutes the previous framing.
# ================================================================================================
@theorem
def the_previous_equivalence_both_sides_are_false_on_the_data():
    """The first pass's two 'load-bearing' identities compute the constant False == False. On the
    ledger's actual statuses: the class lists CLASSES are exactly the OPEN rows, so every class has
    an OPEN row, so all(_holds(col, CLASSES[k]) for k in LETTERS) is False; and there is an OPEN
    row, so _no_row_only_assumed(col) is False. The 'identity' therefore carries no content beyond
    the partition. This is a new result of the second pass; it refutes the previous leaf's claim
    that the identity is the load-bearing reduction."""
    promise, total = _column(1), _column(2)
    return (
        _no_row_only_assumed(promise) is False
        and all(_holds(promise, CLASSES[k]) for k in LETTERS) is False
        and _holds(total, CLEARANCE) is False
        and (_no_row_only_assumed(promise) == all(_holds(promise, CLASSES[k]) for k in LETTERS))
        and (
            _no_row_only_assumed(total)
            == (all(_holds(total, CLASSES[k]) for k in LETTERS) and _holds(total, CLEARANCE))
        )
    )


@theorem
def the_obligation_rows_partition_the_ledger_so_the_equivalence_is_exactly_it():
    """The corrected statement. The obligation rows (the six classes and C) together with the base
    rows are disjoint and cover all forty rows. So for EVERY assignment of open/settled to the rows,
    'the ledger has no open row' equals 'every obligation row is settled and every base row is
    settled' (a conjunction over a partition is the conjunction of the parts). This is the whole
    content of the equivalence; it is the partition and nothing about the orbit."""
    ids = ROW_IDS
    classes = [m for k in LETTERS for m in CLASSES[k]]
    return (
        len(set(OBLIGATION_ROWS)) == len(OBLIGATION_ROWS) == 20
        and set(classes).isdisjoint(CLEARANCE)
        and set(OBLIGATION_ROWS) == set(classes) | set(CLEARANCE)
        and set(OBLIGATION_ROWS).isdisjoint(BASE_ROWS)
        and sorted(OBLIGATION_ROWS + BASE_ROWS) == sorted(ids)
        and len(BASE_ROWS) == 20
    )


@theorem
def the_corrected_equivalence_holds_for_a_family_of_assignments():
    """The corrected equivalence, checked away from the ledger's statuses. For a family of openness
    assignments -- nothing open; all obligation rows open; each single row open; each class open; C
    open; the promise and total data; a base row open with a class -- the two sides agree. At the
    all-settled assignment both sides are True, so the check is not vacuous; and the identity holds
    for all assignments by the partition theorem above."""
    ids = ROW_IDS
    families = [
        [],  # everything settled: both sides True
        list(OBLIGATION_ROWS),  # every obligation row open: both sides False
        list(OPEN_PROMISE),
        list(OPEN_PROMISE + CLEARANCE),
        list(CLEARANCE),
        [BASE_ROWS[0]],  # a base row open: both sides False
        [BASE_ROWS[0], CLASSES["L"][0]],
    ]
    families += [[r] for r in ROW_IDS]
    families += [list(CLASSES[k]) for k in LETTERS]
    return all(_ledger_identity(set(f), ids) for f in families)


# ================================================================================================
# 4. The soundness half (Lemma 2): the IMP closure and the truth propagation.
# ================================================================================================
@theorem
def the_imp_relation_adds_no_row_that_is_not_already_settled_in_either_reading():
    """Lemma 3, strengthened. The settled closure of the ledger (the non-IMP non-OPEN rows plus IMP
    rows whose target is settled) is exactly the set of non-OPEN rows: no IMP row reaches an OPEN,
    CON or DROP row, and no implication is circular. An induction over the row order."""
    return _closure(_column(1)) == {i for i, s in _column(1) if s != "OPEN"} and _closure(
        _column(2)
    ) == {i for i, s in _column(2) if s != "OPEN"}


@theorem
def the_truth_of_the_base_rows_propagates_to_every_imp_row():
    """Lemma 2, the bookkeeping half. Model each row by a boolean fact: a base row (non-IMP,
    non-OPEN) is discharged directly; an IMP row once the row it names is. If every base row is
    true then every settled row is true, and no OPEN row is: the IMP relation preserves truth and
    reaches no OPEN, CON or DROP row. This is what the ledger's closure gives; it is NOT the claim
    that each row's status really delivers its fact (that is join J-AUDIT)."""
    col = _column(2)
    base = {i for i, s in col if not s.startswith("IMP:") and s != "OPEN"}
    truths = _truths(col, base)
    return all(truths[i] for i, s in col if s != "OPEN") and not any(
        truths[i] for i, s in col if s == "OPEN"
    )


@theorem
def the_soundness_half_reduces_t1_to_the_seven_rows_and_the_audit_interface():
    """The corrected reduction. T1's soundness half, precisely:

      (1) the ledger statement IS the seven obligations L, K, Rt, Z, E, W, C -- exact, and it is
          the partition (sections 2-3), not a claim about the orbit;
      (2) the audit interface J-AUDIT -- the forty rows are a correct and complete list of the
          three verifiers' hypotheses. This is a reading of the repo (the assembly layer), not a
          finite step;
      and given (1) and (2), by hand (Lemma 2'), the seven obligations give T1.

    So the first pass's 'T1 reduces to the seven obligations and to nothing else' is FALSE: it
    reduces to the seven obligations AND the interface. The seven rows are the open reduction, left
    to their own lemmas. No `sorry` is needed here: the only thing the first pass's `sorry` named
    beyond the partition is J-AUDIT, which is a reading and is listed among the joins."""
    promise, total = _column(1), _column(2)
    return (
        the_obligation_rows_partition_the_ledger_so_the_equivalence_is_exactly_it()
        and the_corrected_equivalence_holds_for_a_family_of_assignments()
        and the_previous_equivalence_both_sides_are_false_on_the_data()
        and the_imp_relation_adds_no_row_that_is_not_already_settled_in_either_reading()
        and _no_row_only_assumed(total)
        == (all(_holds(total, CLASSES[k]) for k in LETTERS) and _holds(total, CLEARANCE))
        and promise != total
    )


# ================================================================================================
# 5. V_BAD: the promise reading S(V) is NOT enough for D, so S+(V) is required.
# ================================================================================================
# 5a. Lemma U (re-checked pointwise): a gap that is not a hit is at least d.
gap, hit = unknown("r_ij(t)", "m"), unknown("d", "m", above=0)


@theorem
def a_gap_that_is_not_a_hit_is_at_least_the_hit_distance_and_above_zero():
    with given(gap >= hit):
        return show(gap >= hit) and show(gap > 0)


# 5b. The Euler start: masses 1 on a line, at rest, G = 1, hit distance 1/1000.
def _sub(a, b):
    return tuple(p - q for p, q in zip(a, b, strict=True))


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _dot(a, b):
    return sum(p * q for p, q in zip(a, b, strict=True))


def v_bad(masses, places, speeds, G, d, witness=None):
    """The repo's V_BAD: accept STAY iff every place and every velocity lies on the line through
    places[0], places[1]. An exact rational check (cross products zero); it ignores the witness."""
    axis = _sub(places[1], places[0])
    if axis == (0, 0, 0):
        return None
    on_line = all(_cross(_sub(p, places[0]), axis) == (0, 0, 0) for p in places)
    along = all(_cross(v, axis) == (0, 0, 0) for v in speeds)
    return "STAY" if on_line and along else None


def v_bad_pt(masses, places, speeds, G, d, witness=None):
    """The point-verifier refinement: accept STAY iff x is exactly the Euler start x*. Same verdict,
    a smaller accepted set, so S(V_BAD^pt) needs only that x* hits (J4) and not J5."""
    return (
        "STAY"
        if (tuple(masses), tuple(places), tuple(speeds))
        == (
            (1, 1, 1),
            ((-1, 0, 0), (0, 0, 0), (1, 0, 0)),
            ((0, 0, 0), (0, 0, 0), (0, 0, 0)),
        )
        else None
    )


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
            r = {1: 1, 4: 2}[r2]
            for k in range(3):
                out[k] += G * M[j] * s[k] / (r * r2)
    return tuple(out)


@theorem
def the_euler_start_is_a_valid_start_apart_and_at_rest_with_its_centre_fixed():
    gaps = [_dot(_sub(X[i], X[j]), _sub(X[i], X[j])) for i, j in ((0, 1), (0, 2), (1, 2))]
    centre = tuple(sum(M[i] * X[i][k] for i in range(3)) for k in range(3))
    return gaps == [1, 4, 1] and all(g > D * D for g in gaps) and centre == (0, 0, 0)


@theorem
def the_euler_start_has_negative_energy():
    kinetic = sum(m * _dot(v, v) for m, v in zip(M, V, strict=True)) / 2
    potential = -G * (M[0] * M[1] / 1 + M[0] * M[2] / 2 + M[1] * M[2] / 1)
    return kinetic == 0 and kinetic + potential == -5 / 2 and kinetic + potential < 0


@theorem
def the_euler_start_is_a_central_configuration_with_pull_five_quarters():
    """Each acceleration is -LAMBDA times the place, so it is an Euler (central) configuration with
    mass ratio 1 and pull LAMBDA = 5/4. That such a start hits is the reading J4 (the repo's shape
    theorem with_no_spin_they_all_meet); the arithmetic here is exact."""
    return all(_pull(i) == tuple(-LAMBDA * c for c in X[i]) for i in range(3))


@theorem
def v_bad_accepts_the_euler_start_and_the_time_zero_gaps_are_all_at_least_d():
    """At stage 0 the dovetailer asks V_BAD with the empty witness: it accepts STAY. The hit search
    at stage 0 reaches only t = 0, where the gaps are 1, 2, 1 >= d, so it finds nothing. The true
    hit is at some 0 < t < 2 (J4), which that stage-0 search never reaches. By J5 no start V_BAD
    accepts is in D0, so S(V_BAD) holds; by J4 only, V_BAD^pt is likewise S-sound and likewise wrong
    on x*."""
    time_zero_gaps = [1, 2, 1]
    accepted = v_bad(M, X, V, G, D, ())
    accepted_pt = v_bad_pt(M, X, V, G, D, ())
    return (
        accepted == "STAY"
        and accepted_pt == "STAY"
        and all(g >= D for g in time_zero_gaps)
        and 0 < 2
        and min(D, 1) * D < 1
    )


@theorem
def on_the_promise_soundness_does_not_give_a_right_answer_on_every_start():
    """Lemma 4, assembled from the exact facts above. There is a verifier V with S(V) true and an
    exact start x with E < 0 that hits (join J4, the repo's shape theorem), such that a
    verifier-first dovetailer answers STAY on x. So "S(V_j) for every j" does not give a right
    decision procedure, and C(V_j) is needed as well: S+(V) is required. Conversely, with S+(V_j)
    for every j and sound hit and escape searches, every answer is true."""
    return (
        the_euler_start_is_a_valid_start_apart_and_at_rest_with_its_centre_fixed()
        and the_euler_start_has_negative_energy()
        and the_euler_start_is_a_central_configuration_with_pull_five_quarters()
        and v_bad_accepts_the_euler_start_and_the_time_zero_gaps_are_all_at_least_d()
    )


@theorem
def s_plus_is_required_and_the_seven_rows_are_left_to_their_own_lemmas():
    """The honest status of the second pass. Shown exactly: the ledger shape (section 2), the
    corrected equivalence as the partition (sections 3 and 4), the closure bookkeeping (section 4),
    and the exact part of V_BAD (section 5). Refuted: the first pass's 'equivalence is the
    load-bearing reduction' (it is the vacuous constant False == False) and its 'T1 reduces to the
    seven obligations and to nothing else' (it needs the audit interface too). Not shown: the seven
    obligations L, K, Rt, Z, E, W, C on the true orbit, and the audit interface J-AUDIT. So this
    leaf supplies r81 and is a REDUCTION, not a closure: status=reduced, strict_closed=false."""
    return (
        v_bad_accepts_the_euler_start_and_the_time_zero_gaps_are_all_at_least_d()
        and (len(_open(_column(1))) == 15)
        and (len(_open(_column(2))) == 20)
        and the_obligation_rows_partition_the_ledger_so_the_equivalence_is_exactly_it()
    )


# Prints:
#
#     t1 ledger shape (second pass): 40 rows, 15 open (promise) / 20 (total); obligation rows = 20,
#     base rows = 20; previous iff is the constant False = False: True; V_BAD accepts the Euler
#     start = STAY; status=reduced
@main
def report():
    promise, total = _column(1), _column(2)
    vacuous = (
        _no_row_only_assumed(promise) is False
        and all(_holds(promise, CLASSES[k]) for k in LETTERS) is False
    )
    print(
        f"t1 ledger shape (second pass): {len(ROWS)} rows, "
        f"{len(_open(promise))} open (promise) / {len(_open(total))} (total); "
        f"obligation rows = {len(OBLIGATION_ROWS)}, base rows = {len(BASE_ROWS)}; "
        f"previous iff is the constant False = False: {vacuous}; "
        f"V_BAD accepts the Euler start = {v_bad(M, X, V, G, D, ())}; status=reduced"
    )
