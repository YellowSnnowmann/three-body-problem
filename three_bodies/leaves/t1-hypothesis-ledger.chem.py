"""Hypothesis ledger of node T1 of LEAF_B.md, read two ways, with the exact checks behind it.

Joins by reading, not checked by this program (they are in t1-hypothesis-ledger.md):
- Each row (component, hypothesis, status) is my reading of LEAF_B.md and of the headers and
  statements of the sibling leaves. A status is a claim about the repo, not a theorem. Sibling
  leaves were read in part and not re-audited.
- NOHIT(x, d) means: for all t >= 0, r12, r13, r23 >= d. This is the text of the_end_state.chem.py
  (line 11) and negative_energy_tree.chem.py (line 9), read. Lemma U below rests on it.
- The motion of the Euler start below is homothetic until the first hit: the solution exists and
  is unique while the gaps stay >= d > 0 (fact_a_motion_exists, quoted, not re-read). Joined by hand.
- V_BAD is sound only because every start it accepts hits. For the Euler start that is shown here
  (by hand plus the exact bounds below). For every collinear start it is
  for_ever_cases.on_a_line_with_energy_below_zero_they_collide, whose docstring was read; its
  proof was not re-audited.
- No float run is made. Every number below is an exact fraction.

Statuses: CHK  a check inside V on this exact x, known in the repo
          LEAF a sibling leaf claims the check; not re-audited
          IMP:<id> implied by an earlier row that is not OPEN or CON
          DOM  holds on the domain of the soundness statement, by definition or by Lemma U
          CON  the hypothesis of a proof by contradiction (not a check)
          DROP no soundness proof under this reading uses it
          OPEN no check is known; V cannot be written without one
"""

from chemlean import *

# --- 1. The ledger, under two readings. -------------------------------------------------------
# PROMISE: the task's S(V). x is promised to be in D0 = {E<0, NOHIT, no positive-speed escape}.
# TOTAL:   S+(V), what D needs. x is any exact start with E<0. NOHIT and no escape are to be shown.
# (id, status under PROMISE, status under TOTAL). Order matters: IMP points back only.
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

# The rows that are open only because NOHIT is a conclusion under TOTAL: the clearance rows.
CLEARANCE = ["S1.TRUE_ORBIT", "S2.FLOOR_TAIL", "R.FLOOR_UNIFORM", "M0.FLOOR_TAIL", "P3.FLOOR_TAIL"]

# Open rows that state one obligation in different words (join by reading, md section 6).
CLASSES = {
    "L  next launch admitted": ["S2.NEXT_LAUNCH", "M1.REENTRY_LAUNCH", "P1.LAUNCH"],
    "K  one margin for every trip": ["M1.MARGIN_COMMON", "M1.TRIP", "M2.FINITE_CHANGES"],
    "Rt notes 132/178/182 at every crossing": ["R.TRIP", "R.SPACE_EQUAL_MASS"],
    "Z  confinement with no more excursions": ["M0.RADIUS_ALL_TIME"],
    "E  exact equality at the critical speed": ["P2.EQUALITY", "P2.EXACT_STATE"],
    "W  an exact infinite itinerary": ["O1.ITINERARY", "O1.RETURNS", "O2.PEAKS_UNBOUNDED", "O3.TRANSITIONS"],
    "C  clearance for all future (TOTAL only)": CLEARANCE,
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
def ids_are_unique_and_every_component_has_a_row():
    ids = [row[0] for row in ROWS]
    return len(ids) == len(set(ids)) == 40 and {i.split(".")[0] for i in ids} == COMPONENTS


@theorem
def under_both_readings_no_implication_leans_on_an_open_contradiction_or_dropped_row():
    return _well_formed(_column(1)) and _well_formed(_column(2))


@theorem
def under_the_promise_the_open_rows_are_the_declared_fifteen():
    return _open(_column(1)) == sorted(OPEN_PROMISE) and len(OPEN_PROMISE) == 15


@theorem
def under_the_total_reading_the_open_rows_are_those_and_the_five_clearance_rows():
    total = _open(_column(2))
    return total == sorted(OPEN_PROMISE + CLEARANCE) and len(total) == 20


@theorem
def the_two_readings_differ_only_in_floor_rows_and_the_domain_row():
    differ = [row[0] for row in ROWS if row[1] != row[2]]
    floors = {"A.DOM", "S1.FLOOR_LEG", "S2.FLOOR_FINITE", "S2.LAUNCH_IN"} | set(CLEARANCE)
    return set(differ) == floors


@theorem
def under_the_promise_s1_and_p3_own_no_open_row():
    own = {i.split(".")[0] for i, s in _column(1) if s == "OPEN"}
    return COMPONENTS - own == {"A", "S1", "P3"}


@theorem
def the_classes_partition_the_open_rows_of_the_total_reading():
    members = [i for rows in CLASSES.values() for i in rows]
    return len(members) == len(set(members)) and sorted(members) == _open(_column(2))


# --- 2. Lemma U: NOHIT is itself a floor. ------------------------------------------------------
# NOHIT(x, d) says r_ij(t) >= d for every t >= 0 (the_end_state, line 11). So the infimum of the
# gaps over t >= 0 is at least d > 0. The step from "each gap" to "the infimum" is the definition
# of an infimum; what the prover can check is the step for one gap at one arbitrary time.
gap, hit = unknown("r_ij(t)", "m"), unknown("d", "m", above=0)


@theorem
def a_gap_that_is_not_a_hit_is_at_least_the_hit_distance_and_above_zero():
    with given(gap >= hit):
        return show(gap >= hit) and show(gap > 0)


# --- 3. The domain gap: S(V) for every V does not make the dovetailed method right. -----------
# V_BAD(x, w) accepts STAY when E(x) < 0 and every place and velocity lies on one line through the
# centre. It reads x only. Every start it accepts hits (for_ever_cases, read), so no accepted x is
# in D0 and S(V_BAD) holds with nothing to show. A method that dovetails it answers STAY for a
# start that hits.


def _sub(a, b):
    return tuple(p - q for p, q in zip(a, b))


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _dot(a, b):
    return sum(p * q for p, q in zip(a, b))


def twice_the_kinetic_energy(masses, places, speeds, G):
    """2 T, a fraction. The potential needs square roots of the squared gaps in general (the sign
    tower of a4 decides E < 0 then); for the start below every gap is a whole number."""
    return sum(m * _dot(v, v) for m, v in zip(masses, speeds))


def v_bad(masses, places, speeds, G, d, witness=None):
    """Accept STAY iff every place and every velocity is on the line through places[0], places[1].
    An exact check on x. It ignores the witness. E < 0 is checked by the caller (A.ENERGY)."""
    axis = _sub(places[1], places[0])
    if axis == (0, 0, 0):
        return None
    on_line = all(_cross(_sub(p, places[0]), axis) == (0, 0, 0) for p in places)
    along = all(_cross(v, axis) == (0, 0, 0) for v in speeds)
    return "STAY" if on_line and along else None


# The Euler start: equal masses 1 on a line, at rest, G = 1, hit distance 1/1000.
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
def the_euler_start_is_a_valid_start_apart_and_at_rest_with_its_centre_fixed():
    gaps = [_dot(_sub(X[i], X[j]), _sub(X[i], X[j])) for i, j in ((0, 1), (0, 2), (1, 2))]
    centre = tuple(sum(M[i] * X[i][k] for i in range(3)) for k in range(3))
    return gaps == [1, 4, 1] and all(g > D * D for g in gaps) and centre == (0, 0, 0)


@theorem
def the_euler_start_has_negative_energy():
    kinetic = twice_the_kinetic_energy(M, X, V, G) / 2
    potential = -G * (M[0] * M[1] / 1 + M[0] * M[2] / 2 + M[1] * M[2] / 1)
    return kinetic == 0 and kinetic + potential == -5 / 2 and kinetic + potential < 0


@theorem
def the_euler_start_is_a_central_configuration_with_pull_five_quarters():
    """Each acceleration is -LAMBDA times the place, so x_i(t) = rho(t) x_i(0) with
    rho'' = -LAMBDA / rho^2, rho(0) = 1, rho'(0) = 0 (by hand, from uniqueness)."""
    return all(_pull(i) == tuple(-LAMBDA * c for c in X[i]) for i in range(3))


rho = unknown("rho", "", above=0)  # rho(t), the scale factor; a plain number


@theorem
def the_fall_is_at_least_as_fast_as_a_bound_that_gives_a_finite_time():
    """rho'^2 = 2 LAMBDA (1/rho - 1) >= 2 LAMBDA (1 - rho) for 0 < rho <= 1. So the time to fall
    from 1 to d is at most the integral of 1 / sqrt(2 LAMBDA (1 - rho)) over [0, 1], which is
    2 / sqrt(2 LAMBDA). Its square is 4 / (2 LAMBDA) = 8/5 < 4, so the hit is before t = 2.
    The integral step is by hand; the inequality and the arithmetic are checked."""
    with given(rho <= 1):
        pointwise = show(1 / rho - 1 >= 1 - rho)
    return pointwise and 4 / (2 * LAMBDA) == 8 / 5 and 8 / 5 < 4


@theorem
def v_bad_accepts_the_euler_start_and_its_smallest_gap_falls_through_d():
    """The smallest gap is rho(t) * 1 and rho reaches 0, so it passes d = 1/1000 before t = 2.
    So the Euler start hits, is outside D0, and V_BAD says STAY. Nothing about V_BAD's soundness
    under S(V) is violated: S(V) speaks only of starts in D0."""
    return v_bad(M, X, V, G, D) == "STAY" and min(1, 2) * D < 1


@theorem
def soundness_on_the_promise_does_not_give_a_right_answer_on_every_start():
    """Lemma 4. S(V_BAD) holds (every start V_BAD accepts is collinear with E < 0, so it hits,
    so it is not in D0). Yet a dovetailer that runs V_BAD with the empty witness before its hit
    search reaches t = 2 answers STAY for the Euler start, whose true fate is a hit."""
    return (
        v_bad_accepts_the_euler_start_and_its_smallest_gap_falls_through_d()
        and the_euler_start_has_negative_energy()
        and the_euler_start_is_a_central_configuration_with_pull_five_quarters()
        and the_fall_is_at_least_as_fast_as_a_bound_that_gives_a_finite_time()
    )


# --- 4. The statement itself, in both readings. -------------------------------------------------


@theorem
def under_the_promise_the_ledger_has_no_row_that_is_only_assumed():
    """The task's statement, with the task's S(V). Not shown: 15 rows are OPEN."""
    return sorry(
        "open: a check inside V on this exact x, or a lemma that moves it to IMP or DOM, for each of"
        " the 15 OPEN_PROMISE rows; they fall into the six classes L, K, Rt, Z, E, W of CLASSES"
    )


@theorem
def under_the_total_reading_the_ledger_has_no_row_that_is_only_assumed():
    """What D needs (Lemma 4). Not shown: the 15 rows above and the 5 CLEARANCE rows."""
    return sorry(
        "open: the 15 OPEN_PROMISE rows and the five CLEARANCE rows, that is a proof inside each"
        " accepting V that NOHIT(x, d) holds for all t >= 0 (class C)"
    )
