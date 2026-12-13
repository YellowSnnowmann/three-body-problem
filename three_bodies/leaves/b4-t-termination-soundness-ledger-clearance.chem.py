"""Soundness S+(V) of the three composite verifiers, the trip induction, and the seven
clearance classes (leaf b4-t-termination-soundness-ledger-clearance of LEAF_B.md), version 2.

T-node integration. The composites are V_STAY = (A, S1, S2, R, M0, M1, M2), V_PARTING =
(P1, P2, P3), V_SWINGING = (O1, O2, O3). The claim is S+(V) for each: for every exact x with
E < 0, V(x, w) = accept(k) implies (x has kind k) and (NOHIT(x, d) for all t >= 0). S+ = S on
the promise X conjoined with the clearance C.

This **v2 supersedes the first pass** and does not repeat its reduction. The first pass cut S+
into the component soundnesses and the seven classes and reported all seven "open". This pass
keeps that bookkeeping but changes the seven from "seven symmetric opens" to a **precise
obstruction**, by the class owners' v2 results:

* the twelve classes of the ledger are **four certificate families**, not seven independent
  opens: an all-time invariant set (C, Z), no per-trip route (K, Rt), an equality condition
  (E, L), and a recurrence through a rational point (W);
* for each family the intended dovetail certificate language is **proved insufficient** by an
  exact finite model below: no finite read, no event search, no interval test, no finite
  prefix, and no per-trip rate decides it;
* so the residue of S+ is not a set of open computations but a named obstruction to the whole
  language, and the only in-repo route is the H invariant (an analytic circle), which is open.

The program checks the bookkeeping, the induction arithmetic, the Euler counterexample, and the
five finite obstruction models. It proves no three-body dynamical fact. The hand proof, the
sharpened class statuses, every source (with read status) and every join are in the `.md`.

Joins by reading, not checked by this program (they are in the `.md`):

* NOHIT(x, d) means r_ij(t) >= d for all t >= 0 (`the_end_state.chem.py` line 11; read).
* The 40 ledger rows and their statuses are the reading of `t1-hypothesis-ledger.md` section 5;
  here only the 20 OPEN rows are repeated, with their class and composite. A row/class/composite
  assignment is a claim about the repo, not a theorem.
* The abstract trip induction is Theorem A of `t1-invariant-set-induction.md`, a hand proof; the
  program shows only its arithmetic (T_n >= n tau0, and the Zeno sum).
* The Euler start behind V_BAD and the fall bound are the `t1-hypothesis-ledger` exact facts; the
  homothetic motion is by hand (`fact_a_motion_exists`, quoted, not re-read).
* Each obstruction model is a discrete shadow, joined to the flow by hand (J-MODEL).
* No float run is used. Every number in an exact-fraction claim is an exact fraction.
"""

from chemlean import *

# ==============================================================================================
# 1. The three composites, their rows, the seven classes of the ledger (read from t1).
# ==============================================================================================
# The 20 OPEN rows of the total reading (t1-hypothesis-ledger.md section 5), with the composite
# that runs the row and the clearance class it belongs to (t1 section 6).
OPEN_ROWS = [
    ("S1.TRUE_ORBIT", "V_STAY", "C"),
    ("S2.FLOOR_TAIL", "V_STAY", "C"),
    ("S2.NEXT_LAUNCH", "V_STAY", "L"),
    ("R.FLOOR_UNIFORM", "V_STAY", "C"),
    ("R.TRIP", "V_STAY", "Rt"),
    ("R.SPACE_EQUAL_MASS", "V_STAY", "Rt"),
    ("M0.RADIUS_ALL_TIME", "V_STAY", "Z"),
    ("M0.FLOOR_TAIL", "V_STAY", "C"),
    ("M1.MARGIN_COMMON", "V_STAY", "K"),
    ("M1.TRIP", "V_STAY", "K"),
    ("M1.REENTRY_LAUNCH", "V_STAY", "L"),
    ("M2.FINITE_CHANGES", "V_STAY", "K"),
    ("P1.LAUNCH", "V_PARTING", "L"),
    ("P2.EQUALITY", "V_PARTING", "E"),
    ("P2.EXACT_STATE", "V_PARTING", "E"),
    ("P3.FLOOR_TAIL", "V_PARTING", "C"),
    ("O1.ITINERARY", "V_SWINGING", "W"),
    ("O1.RETURNS", "V_SWINGING", "W"),
    ("O2.PEAKS_UNBOUNDED", "V_SWINGING", "W"),
    ("O3.TRANSITIONS", "V_SWINGING", "W"),
]

PROMISE_OPEN = [
    "S2.NEXT_LAUNCH", "R.TRIP", "R.SPACE_EQUAL_MASS", "M0.RADIUS_ALL_TIME",
    "M1.MARGIN_COMMON", "M1.TRIP", "M1.REENTRY_LAUNCH", "M2.FINITE_CHANGES", "P1.LAUNCH",
    "P2.EQUALITY", "P2.EXACT_STATE", "O1.ITINERARY", "O1.RETURNS", "O2.PEAKS_UNBOUNDED",
    "O3.TRANSITIONS",
]  # fmt: skip
CLEARANCE_ROWS = [
    "S1.TRUE_ORBIT", "S2.FLOOR_TAIL", "R.FLOOR_UNIFORM", "M0.FLOOR_TAIL", "P3.FLOOR_TAIL",
]  # fmt: skip

CLASSES = ["L", "K", "Rt", "Z", "E", "W", "C"]
COMPOSITES = {
    "V_STAY": ["A", "S1", "S2", "R", "M0", "M1", "M2"],
    "V_PARTING": ["P1", "P2", "P3"],
    "V_SWINGING": ["O1", "O2", "O3"],
}


def _classes_of(composite):
    return sorted({c for (_i, comp, c) in OPEN_ROWS if comp == composite})


def _rows_of(klass):
    return sorted(i for (i, _comp, c) in OPEN_ROWS if c == klass)


@theorem
def the_twenty_open_rows_are_distinct_and_each_has_one_class_and_one_composite():
    ids = [i for (i, _c, _k) in OPEN_ROWS]
    return (
        len(ids) == 20
        and len(set(ids)) == 20
        and all(c in CLASSES for (_i, _comp, c) in OPEN_ROWS)
        and all(comp in COMPOSITES for (_i, comp, _k) in OPEN_ROWS)
    )


@theorem
def the_five_clearance_rows_are_exactly_the_promise_rows_that_are_not_open():
    """The promise reading opens 15 rows; the total reading opens 20; the 5 extra rows are C."""
    return (
        sorted(set(PROMISE_OPEN)) == sorted(i for (i, _c, k) in OPEN_ROWS if k != "C")
        and sorted(CLEARANCE_ROWS) == _rows_of("C")
        and len(PROMISE_OPEN) == 15
    )


@theorem
def each_composite_needs_its_own_copy_of_the_shared_classes():
    """STAY runs L, K, Rt, Z, C; PARTING runs L, E, C; SWINGING runs W. L and C are shared."""
    return (
        _classes_of("V_STAY") == ["C", "K", "L", "Rt", "Z"]
        and _classes_of("V_PARTING") == ["C", "E", "L"]
        and _classes_of("V_SWINGING") == ["W"]
    )


@theorem
def soundness_on_every_exact_start_is_soundness_on_the_promise_and_clearance():
    """S+(V) = S(V) and C(V). Set identity at the row level: the total-reading OPEN rows are the
    promise rows plus the clearance rows, disjointly. The implication is by hand (md, section 1)."""
    total = sorted(i for (i, _c, _k) in OPEN_ROWS)
    promise = sorted(PROMISE_OPEN)
    clearance = sorted(CLEARANCE_ROWS)
    return total == sorted(promise + clearance) and set(promise) & set(clearance) == set()


# ==============================================================================================
# 2. The sharpened residue: Z and the tail floor are the two halves of one row NB(d, S1).
# ----------------------------------------------------------------------------------------------
# The first pass counted the STAY tail obligations as three separate classes (Z plus the two C
# rows M0.FLOOR_TAIL, S2.FLOOR_TAIL). They are not independent: the S2(b) engine's totality is the
# single row NB(d, S1) = "gmin >= d AND R <= S1 for all t >= t0" (b4-s2-tail-b4-finite, section 5,
# read). Its two halves are exactly the radius row (class Z) and the tail-floor rows (class C).
# So the STAY tail is one named row with two halves, not three obligations.
# ==============================================================================================
NB_HALVES = {
    "radius half (class Z)": ["M0.RADIUS_ALL_TIME"],
    "floor half (class C)": ["M0.FLOOR_TAIL", "S2.FLOOR_TAIL"],
}


@theorem
def the_confinement_row_and_the_tail_floor_are_the_two_halves_of_one_row():
    """The STAY tail obligations Z (M0.RADIUS_ALL_TIME) and the tail-floor rows M0.FLOOR_TAIL,
    S2.FLOOR_TAIL are the two halves of the single row NB(d, S1). So the first pass's three
    separate STAY-tail classes are one row, and class Z plus the tail half of class C is one
    obligation (b4-s2-tail-b4-finite, section 5; quoted, read)."""
    ids = {i for (i, _c, _k) in OPEN_ROWS}
    radius = set(NB_HALVES["radius half (class Z)"])
    floor = set(NB_HALVES["floor half (class C)"])
    return (
        radius == set(_rows_of("Z"))
        and floor <= set(_rows_of("C"))
        and radius | floor <= ids
        and radius & floor == set()
        and len(NB_HALVES) == 2
    )


# ==============================================================================================
# 3. The abstract trip induction (Theorem A of t1-invariant-set-induction): arithmetic only.
# ==============================================================================================
T, n = unknown("T"), unknown("n")
tau, tau0 = unknown("tau"), unknown("tau0", above=0)


@theorem
def with_a_least_trip_time_the_trips_cover_all_of_time():
    """T_n >= n tau0, so T_n -> infinity: (b2) excludes a Zeno orbit whose trips fit in a finite
    time. (b2) is delivered by S or R (a least trip time)."""
    return repeats(
        [(T, T + tau), (n, n + 1)],
        start=[(T, 0), (n, 0)],
        keeps=[n * tau0 <= T],
        new=[tau],
        each=[tau >= tau0],  # (b2)
    )


s, h = unknown("s"), unknown("h")


@theorem
def trip_times_that_halve_add_up_to_less_than_two():
    """tau_n = 2^-n gives s_n = 2 - 2 h_n < 2 for every n. This is why (b2) is needed: without it
    the floor on each trip says nothing after the finite sum of the trip times."""
    return repeats(
        [(s, s + h), (h, h / 2)],
        start=[(s, 0), (h, 1)],
        keeps=[s + 2 * h == 2, h > 0, s < 2],
    )


# ==============================================================================================
# 4. Clearance C is not droppable: the Euler start behind V_BAD.
# ==============================================================================================
LAMBDA = 5 / 4
D_HIT = 1 / 1000
rho = unknown("rho", "", above=0)


@theorem
def the_euler_fall_reaches_the_hit_distance_before_time_two():
    """rho'^2 = 2 LAMBDA (1/rho - 1) >= 2 LAMBDA (1 - rho) for 0 < rho <= 1, so the time to fall
    from 1 to a radius r is at most 2/sqrt(2 LAMBDA). Its square 4/(2 LAMBDA) = 8/5 < 4. The
    inequality is the fall bound; the arithmetic is checked here."""
    with given(rho <= 1):
        fall = show(1 / rho - 1 >= 1 - rho)
    return fall and 4 / (2 * LAMBDA) == 8 / 5 and 8 / 5 < 4 and D_HIT < 1


# ==============================================================================================
# 5. The seven classes are four certificate families, and the intended language cannot decide
#    any of them. Each family has an exact finite obstruction model below.
# ==============================================================================================
# Which certificate family each class needs. This is the integration reading of the v2 class
# leaves (ledger-c -k -l -rt -z -e -w); a class is one line, and no class repeats.
CERT_FAMILIES = {
    "no finite read decides an all-time invariant": ["C", "Z"],
    "no per-trip route gives a uniform constant": ["K", "Rt"],
    "an equality condition no interval test decides": ["E", "L"],
    "a recurrence through a rational point (Pi_2)": ["W"],
}


@theorem
def the_seven_classes_fall_into_four_certificate_families():
    """The seven classes are four certificate families, each class in exactly one family. So the
    first pass's seven symmetric obligations are four obstruction types: an all-time invariant,
    a per-trip route, an equality, and a recurrence through a rational point."""
    covered = sorted({c for cs in CERT_FAMILIES.values() for c in cs})
    once = all(sum(c in cs for cs in CERT_FAMILIES.values()) == 1 for c in CLASSES)
    return covered == sorted(CLASSES) and once and len(CERT_FAMILIES) == 4


# --- 5a. Family "all-time invariant": no finite read decides the clearance (C, Z). -------------
D_FLOOR = 1


def _finite_read_pair(horizon):
    """Two gap sequences that agree on [0, horizon]; the first is always >= D_FLOOR (NOHIT), the
    second dips below D_FLOOR just past the horizon (a hit)."""
    holds = [1] * (horizon + 8)
    hits = [1] * (horizon + 1) + [1, 1 / 2] + [1 / 2] * 6
    return holds, hits


def _no_finite_read_decides_clearance():
    for horizon in range(13):
        holds, hits = _finite_read_pair(horizon)
        if not all(holds[k] == hits[k] == 1 for k in range(horizon + 1)):
            return False
        if not all(g >= D_FLOOR for g in holds):
            return False
        if not any(g < D_FLOOR for g in hits):
            return False
    return True


@theorem
def no_finite_read_of_the_orbit_decides_clearance_uniformly():
    """For every horizon h = 0..12 there are a NOHIT model orbit and a hitting model orbit that
    agree at every time <= h. So a certificate whose only dynamical input is finitely many exact
    reads of the orbit (at any times up to a fixed h) accepts a NOHIT and a hitting orbit alike:
    no finite read is both sound and complete for the clearance rows C (S1.TRUE_ORBIT,
    S2.FLOOR_TAIL, R.FLOOR_UNIFORM, M0.FLOOR_TAIL, P3.FLOOR_TAIL) or for class Z. NOHIT is an
    all-time Pi_1 obligation and a finite prefix cannot decide it."""
    return _no_finite_read_decides_clearance()


def _event_search(gap_sequence):
    """The event search halts as soon as it reads a gap below D_FLOOR (a certified hit)."""
    return any(g < D_FLOOR for g in gap_sequence)


def _event_search_only_negation():
    for horizon in range(13):
        holds, hits = _finite_read_pair(horizon)
        if _event_search(holds) != (not all(g >= D_FLOOR for g in holds)):
            return False
        if _event_search(hits) != (not all(g >= D_FLOOR for g in hits)):
            return False
    return True


@theorem
def the_event_search_semidecides_the_negation_and_only_the_negation():
    """The event search halts exactly on the orbits that fail the clearance. So the NEGATION of
    a clearance row is semidecidable (a single hit is a finite witness) and the row itself is
    confirmed by no search: any method that answers "the row holds" on silence is unsound. This
    is the precise form of LEAF_B.md's "silence from an event search does not prove this case"."""
    return _event_search_only_negation()


# --- 5b. Family "equality": the critical-speed equality set has empty interior (E, L). --------
CRIT = 3


def _equality_set_has_empty_interior():
    """For every rational radius r > 0 there is a speed at distance exactly r from CRIT that is
    not CRIT itself. So every interval (or box) that contains CRIT also contains a non-equal
    speed: no interval test isolates the equality set, and no sound interval method can certify
    P2.EQUALITY / P2.EXACT_STATE (class E), or the L boundary E3 = 0 and the E-pair tie
    (class L), which are the same equality obstruction."""
    for r in (1 / 2, 1 / 4, 1 / 8, 1 / 16, 1 / 32, 1 / 64, 1 / 128):
        nearby = CRIT + r
        if not (abs(nearby - CRIT) == r and nearby != CRIT):
            return False
    return True


@theorem
def the_critical_speed_equality_set_has_empty_interior_so_no_interval_test_decides_it():
    """The set of speeds equal to the critical value CRIT is a single point. Every rational
    neighbourhood of CRIT contains a strictly greater speed, so an interval or box enclosure that
    accepts the equality also accepts a strict start (unsound) or must reject both (incomplete).
    Class E (P2.EQUALITY, P2.EXACT_STATE) and the class-L boundary are this one obstruction."""
    return _equality_set_has_empty_interior()


# --- 5c. Family "recurrence through a rational point": finite prefixes fail (W). ---------------
def _no_finite_prefix_decides_the_oscillatory_set():
    """Two return-indicator sequences agree on every time <= horizon: the first returns at every
    time (kind O), the second returns up to the horizon and then stops (not kind O). So no finite
    prefix decides membership in the oscillatory set: "x0 in Osc" is Pi_2 and a certificate must
    be an all-time invariant, not a finite list of trips (b4-t-termination-ledger-w, sections 4
    and 6)."""
    for horizon in range(13):
        forever = [1] * (horizon + 1) + [1] * 8
        stop = [1] * (horizon + 1) + [0] * 8
        if not all(forever[k] == stop[k] == 1 for k in range(horizon + 1)):
            return False
        if not all(v == 1 for v in forever):
            return False
        if not any(v == 0 for v in stop):
            return False
    return True


@theorem
def no_finite_prefix_decides_membership_in_the_oscillatory_set():
    """For every horizon h there are a kind-O and a not-kind-O model orbit that agree on [0, h].
    So class W's four rows cannot be decided by a finite prefix; the rule must be an all-time
    invariant over a real set, which the published Cantor sets do not supply (class-W v2)."""
    return _no_finite_prefix_decides_the_oscillatory_set()


# --- 5d. Family "per-trip route": no exponent forces a uniform margin (K, and Rt no-drift). ----
def _no_per_trip_exponent_forces_a_uniform_margin():
    """For each exponent q = 2..5 the per-trip recurrence u -> u - u**q (K = 1) is strictly
    decreasing and stays positive for six steps from u = 1/4. The recurrence is therefore
    consistent with the margin falling to 0 (each step adds a loss of order u**q and the only
    stable point of the continuous map is 0), so no `|d_n| <= K u_n^q` bound, for any q, forces a
    positive common margin. This is the finite shadow of K2 (b4-t-termination-ledger-k); the
    limit argument (a strictly decreasing positive sequence with u -> u - u^q has infimum 0) is
    by hand."""
    for q in range(2, 6):
        u = 1 / 4
        for _ in range(6):
            nxt = u - u**q
            if nxt <= 0 or nxt >= u:
                return False
            u = nxt
    return True


@theorem
def no_per_trip_exponent_forces_a_uniform_margin():
    """Any per-trip loss u_n - u_{n+1} <= K u_n^q, for every q >= 2, is consistent with a margin
    whose infimum is 0: the recurrence stays positive and decreasing. So the per-trip summation
    route cannot close class K; a common margin u0 > 0 needs a genuine all-time invariant
    (class-K v2, K1-K5). No claim is weakened."""
    return _no_per_trip_exponent_forces_a_uniform_margin()


# --- 5e. Class Rt's unconditional reading is false: the circular gate (cited, modelled). -------
K_A = 1


def _circular_gate_falls_below_every_eta():
    """With a circular limiting binary, A_inf = 0 and the gate |A(R)|/m = K_a u^3 with u = R^{-1/2}.
    At u = 1/100 the gate is 1/10^6 < 1/1000 = eta; smaller u gives a smaller gate. So for every
    eta > 0 the note gate fails at large R: the unconditional class-Rt reading does not follow and
    is false in the circular case (b4-t-termination-ledger-rt, Theorem 6)."""
    return all(
        K_A * u**3 < eta
        for (u, eta) in ((1 / 100, 1 / 1000), (1 / 1000, 1 / 1000), (1 / 10**6, 1 / 1000))
    )


@theorem
def the_unconditional_class_rt_reading_is_false_at_the_circular_limit():
    """Class Rt read unconditionally ("the notes' hypotheses hold at every crossing") is false
    in the circular case: the eccentricity gate |A(R)|/m = K_a u^3 falls below every eta > 0.
    The usable statement is conditional on e_inf > 0 (interface H-EINF). So Rt is neither open
    nor closed: its literal reading is refuted, and its conditional form is proved-conditional
    (b4-t-termination-ledger-rt, Theorems 1-11)."""
    return _circular_gate_falls_below_every_eta()


# ==============================================================================================
# 6. What S+ for each composite reduces to, and the honest status. Four named open steps.
# ==============================================================================================
@theorem
def s_plus_of_the_stay_composite():
    """V_STAY = (A, S1, S2, R, M0, M1, M2). Not shown: each component's soundness on X, and the
    closure of L, K, Rt, Z and C on STAY. Sharpened: the tail classes Z and the C tail rows are
    the two halves of one row NB(d, S1) (section 2); K has no per-trip route (5d); C, Z have no
    finite read (5a, 5b); Rt's unconditional reading is false (5e). The trip induction (Theorem A
    of t1-invariant-set-induction) turns an accepted invariant-set certificate into NOHIT and a
    uniform size bound for all t >= 0 once (a), (b), (b2), (c), (d) hold."""
    return sorry(
        "open: soundness of A, S1, S2, R, M0, M1, M2 on X, and the closure of L, K, Rt, Z, C on "
        "STAY. Sharpened: Z and the C tail rows are the two halves of NB(d, S1); no finite read "
        "decides C or Z (5a, 5b); no per-trip route gives the margin (5d); Rt's unconditional "
        "reading is false and its conditional form needs e_inf > 0 (5e, H-EINF); the H-dependent "
        "diameter bound D(u) is the named interface"
    )


@theorem
def s_plus_of_the_parting_composite():
    """V_PARTING = (P1, P2, P3). Not shown: soundness of P1, P2, P3 on X, and the closure of L, E
    and C on PARTING. Sharpened: E is an equality condition no interval test decides (5b), and C
    here is P3.FLOOR_TAIL, the binary left by a zero-speed leaver, with the same no-finite-read
    obstruction (5a)."""
    return sorry(
        "open: soundness of P1, P2, P3 on X, and the closure of L, E, C on PARTING. Sharpened: E "
        "is the equality condition of 5b; C is P3.FLOOR_TAIL, the binary left by a zero-speed "
        "leaver, with the no-finite-read obstruction of 5a"
    )


@theorem
def s_plus_of_the_swinging_composite():
    """V_SWINGING = (O1, O2, O3). Not shown: soundness of O1, O2, O3 on X, and the closure of W.
    Sharpened: W needs a recurrence through a rational point that is Pi_2, so no finite prefix
    decides it (5c) and no measure or category argument reaches the rational point. The floor d of
    the itinerary is the clearance of SWINGING."""
    return sorry(
        "open: soundness of O1, O2, O3 on X, and the closure of W (the exact infinite itinerary). "
        "Sharpened: W is Pi_2, so no finite prefix decides it (5c); the published Cantor sets are "
        "not a semialgebraic rule through a rational start. The floor d of the itinerary is the "
        "clearance of SWINGING"
    )


@theorem
def the_seven_classes_are_obstructed_and_none_is_closed():
    """The conjunction of S+ for the three composites is discharged exactly when the seven classes
    L, K, Rt, Z, E, W, C are closed (t1-hypothesis-ledger section 6), with the composite
    partition of the twenty rows. This pass shows they are four certificate families and that the
    intended certificate language (finite reads, validated enclosures, event searches) decides
    none of them (sections 5a-5e): C, Z are all-time Pi_1 (5a) whose negation only is
    semidecidable (5b); E, L are equality conditions (5b); W is Pi_2 (5c); K has no per-trip route
    (5d); Rt's unconditional reading is false (5e). None is closed; the only in-repo route is the
    H analytic invariant, which is open."""
    return sorry(
        "open: the seven classes L, K, Rt, Z, E, W, C. Sharpened: they are four certificate "
        "families (all-time invariant: C, Z; per-trip route: K, Rt; equality: E, L; Pi_2 "
        "recurrence: W) and the intended certificate language decides none (5a-5e). L shared by "
        "STAY and PARTING; C shared by STAY and PARTING; K, Rt, Z on STAY; E on PARTING; W on "
        "SWINGING. Closing all seven and the component soundnesses is S+ for the three composites"
    )


# Prints:
#
#     20 OPEN rows; 5 are clearance (C), 15 are the promise rows
#     STAY: L, K, Rt, Z, C   PARTING: L, E, C   SWINGING: W
#     7 classes, 4 certificate families; no finite read / no event search / no interval / no
#     finite prefix / no per-trip rate decides them; no class closed
@main
def run():
    print("20 OPEN rows; 5 are clearance (C), 15 are the promise rows")
    print("STAY: L, K, Rt, Z, C   PARTING: L, E, C   SWINGING: W")
    print(
        "7 classes, 4 certificate families; finite-read:",
        _no_finite_read_decides_clearance(),
        "; event-search-neg-only:",
        _event_search_only_negation(),
        "; no-interval-equality:",
        _equality_set_has_empty_interior(),
    )
    print(
        "  no-finite-prefix-O:",
        _no_finite_prefix_decides_the_oscillatory_set(),
        "; no-per-trip-margin:",
        _no_per_trip_exponent_forces_a_uniform_margin(),
        "; rt-unconditional-false:",
        _circular_gate_falls_below_every_eta(),
    )
    print("  no class closed; the intended certificate language decides none of the seven")
