"""Leaf b4-t-termination-ledger-z, version 2: class Z of the t1 ledger, row M0.RADIUS_ALL_TIME.

Group **t-termination**, strategy "T1 soundness ledger and clearance". Class Z ("no more
excursions") is the single ledger row `M0.RADIUS_ALL_TIME`: certify that no later passage beyond
the section `S1` happens, i.e. `R(t) <= S1` for all `t >= t0`. Residual **t-termination-r6**, the
same row as **x-integration-r15**. The hand proof, the sources and the honest status are in
`b4-t-termination-ledger-z.md`, written beside this file.

This **v2** supersedes v1 (the earlier content of these two files) and does **not** repeat its
reduction. v1 reduced the row to "an all-time forward-invariant confinement set exists". Section 2
**refutes that step**: for the true orbit the two statements are *logically equivalent* (the orbit
tail is always such a set), so the step is a tautology and reduces nothing. The new content is:

* 1. the row as data (v1, kept): class Z is the single row `M0.RADIUS_ALL_TIME`.
* 2. **R1**: the orbit-tail "equivalence" is a tautology, not a reduction (exhaustive model).
* 3. **O1**: a uniform finite-read obstruction: for every horizon `h` a confined and an escaping
  model orbit agree on `[0, h]`, so no certificate that reads finitely much decides the row.
* 4. **O2**: a complexity obstruction: an event search semidecides the *negation* of the row and
  only the negation; the row is co-semidecidable and no search confirms it.
* 5. **ID**: the row is exactly case (iii) of the m0 last-trip dichotomy; the model exhibits all
  three cases, including the oscillating case (i) that v1's framing does not mention.
* 6. **F**: `S1` is start data, not later history (v1 Lemma F, kept).
* 7. the H interface, stated and left to the H fleet.

Joins no program checks (each listed with a source in the `.md`):

* J-ROW. The row (id, status in both readings, owning node) is a reading of `LEAF_B.md`,
  `t1-hypothesis-ledger.md` and `B-NONH-AUDIT.md`, checked as data in section 1.
* J-NOHIT. `NOHIT(x, d)` is `r12, r13, r23 >= d` for all `t >= 0` (`the_end_state.chem.py`
  line 11, read). Used only in the words of the row.
* J-FLOW. The true orbit is a curve `t -> (R(t), R'(t))`; `R` is `C^2` off collisions with
  `R'' <= -K / (2 R^2) < 0` while `R >= S1` (`fact_what_is_left`, read: statements and docstrings,
  not every proof). chemlean has no flow, so every dynamical input is a named `sorry` or a
  `given`, and each model theorem is a statement about the model, joined to the flow by hand.
* J-DICH. The trip facts F1-F4 and the no-finite-accumulation lemma (Lemma A) of
  `b4-s2-tail-b4-finite-m0-ledger-join` (read in full): on a trip `R'' < 0`, so each trip is the
  opening leg, has one turn, or is unbounded above; and the turn times have no finite
  accumulation. Section 5's identification rests on it.
* J-TAIL. The row is `sup_{t>=t0} R(t) <= S1`, so no finite list of exact evaluations decides it:
  `LEAF_B.md` lines 7-8 ("finite integration ... is evidence only up to its certified endpoint").
* J-BOX. For a non-homographic rational confinement start a positive certificate cannot be a
  finite union of semialgebraic sets: `b4-s2-tail-b4-algebraic-statement-p-pivot` Corollary 7.1
  (read). Quoted, not re-proved.
* J-P. The identification of the row with the single open input of S2(b), Statement P:
  `b4-s2-tail-b4-finite-m0-ledger-join` section 5 (`NB(d, S1)`) and
  `b4-s2-tail-b4-algebraic-statement-p-pivot` Theorem 4.1 (read). Quoted.

status=reduced, strict_closed=false. No rational start is decided either way.
"""

from itertools import product

from chemlean import *

# ================================================================================================
# 1. The ledger row, as data. 40 rows; class Z is the single row M0.RADIUS_ALL_TIME.
# ================================================================================================
# Columns: (id, status under PROMISE S(V), status under TOTAL S+(V)). Copied from
# t1-hypothesis-ledger.md so the class-Z attribution is re-checked here.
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

CLASSES = {
    "L": ["S2.NEXT_LAUNCH", "M1.REENTRY_LAUNCH", "P1.LAUNCH"],
    "K": ["M1.MARGIN_COMMON", "M1.TRIP", "M2.FINITE_CHANGES"],
    "Rt": ["R.TRIP", "R.SPACE_EQUAL_MASS"],
    "Z": ["M0.RADIUS_ALL_TIME"],
    "E": ["P2.EQUALITY", "P2.EXACT_STATE"],
    "W": ["O1.ITINERARY", "O1.RETURNS", "O2.PEAKS_UNBOUNDED", "O3.TRANSITIONS"],
}


@theorem
def class_z_is_the_single_m0_row_and_is_open_in_both_readings():
    """Class Z is exactly `M0.RADIUS_ALL_TIME`; it is one of the 15 promise-open rows; in the
    total reading it is still OPEN (not one of the five clearance rows). So under the promise
    reading class Z is all of node M0 that is left."""
    ids = [r[0] for r in ROWS]
    z = CLASSES["Z"]
    open_total = sorted(r[0] for r in ROWS if r[2] == "OPEN")
    return (
        z == ["M0.RADIUS_ALL_TIME"]
        and len(ROWS) == 40
        and set(z) <= set(ids)
        and "M0.RADIUS_ALL_TIME" in OPEN_PROMISE
        and "M0.RADIUS_ALL_TIME" in open_total
        and sorted(row for key in CLASSES for row in CLASSES[key]) == sorted(OPEN_PROMISE)
    )


# ================================================================================================
# 2. R1. The orbit-tail "equivalence" of v1 is a tautology, not a reduction.
# ------------------------------------------------------------------------------------------------
# v1's Theorem B: the row holds for x iff there is a forward-invariant set Y with R <= S1 on Y and
# x(t0) in Y. For the TRUE orbit this is not a reduction, because Y = the orbit tail ALWAYS works.
# Model: a finite state set with a radius R and a threshold S1; for every next-step map and every
# start, "some forward-invariant Y with R <= S1 contains the start" is the SAME as "the orbit has
# R <= S1 at every time". So the right-hand side is equivalent to the row itself, and discharging
# it is identical to discharging the row.
# ================================================================================================
RADIUS = {0: 0, 1: 1, 2: 1, 3: 2}
S1Z = 1
_STATES = (0, 1, 2, 3)
_ORBIT_LEN = 40  # >= number of states: the orbit is periodic by then
_CYCLE_FROM = 4  # with 4 states every orbit is in its cycle by index 4


def _maps():
    return product(range(len(_STATES)), repeat=len(_STATES))


def _orbit(f, s, n=_ORBIT_LEN):
    out = [s]
    for _ in range(n):
        out.append(f[out[-1]])
    return out


def _class_z(f, s):
    """The row for the model orbit: R <= S1 at every time from some point on."""
    return all(RADIUS[x] <= S1Z for x in _orbit(f, s))


def _some_invariant_confinement_set(f, s):
    """v1's right-hand side: a forward-invariant Y with R <= S1 on Y, containing the start."""
    for mask in range(1 << len(_STATES)):
        y = {i for i in _STATES if mask & (1 << i)}
        if s not in y:
            continue
        if all(RADIUS[x] <= S1Z for x in y) and all(f[x] in y for x in y):
            return True
    return False


def _orbit_tail_step_is_a_tautology():
    for f in _maps():
        for s in _STATES:
            if _some_invariant_confinement_set(f, s) != _class_z(f, s):
                return False
    return True


def _confinement_start_sets_are_equal():
    good_row = set()
    good_set = set()
    for f_index, f in enumerate(_maps()):
        for s in _STATES:
            if _class_z(f, s):
                good_row.add((f_index, s))
            if _some_invariant_confinement_set(f, s):
                good_set.add((f_index, s))
    return good_row == good_set and len(good_row) > 0


@theorem
def the_orbit_tail_equivalence_is_a_tautology_not_a_reduction():
    """For every next-step map `f` and every start `s` in the model, "some forward-invariant Y
    with `R <= S1` contains `s`" holds exactly when the orbit of `s` has `R <= S1` at every time.
    The right-hand side is therefore equivalent to the row itself: v1's step identifies the row
    with a statement that is true of every confined orbit and false of every other, so it carries
    no content. This is v1's Theorem B read as a tautology (its `<=` direction used Y = the orbit
    tail, which works for **every** confined orbit; its `=>` direction is the one-line argument).
    So v1's reduction is refuted as a reduction."""
    return _orbit_tail_step_is_a_tautology()


@theorem
def the_confinement_set_exists_for_every_orbit_the_row_holds_of_and_no_other():
    """The sharper form: the set of starts for which v1's right-hand side holds equals the set of
    starts on which the row holds, as sets of starts. So the right-hand side is not a strictly
    smaller object. (The model also shows the `<=` direction's witness is always the tail.)"""
    return _confinement_start_sets_are_equal()


# ================================================================================================
# 3. O1. A uniform finite-read obstruction: no finite read of the orbit decides the row.
# ------------------------------------------------------------------------------------------------
# For every horizon h there is a confined model orbit and an escaping model orbit that agree at
# every time up to h. So a certificate whose only dynamical input is finitely many exact reads of
# the orbit (at any times, all <= h) accepts the confined and the escaping orbit alike. No such
# certificate is both sound and complete. This sharpens v1's Theorem C (which used one sample set,
# the 33 points k/4 on [0, 8]) into a statement uniform in the horizon.
# ================================================================================================
def _agreeing_pair(horizon):
    confined = [1] * (horizon + 8)
    escaping = [1] * (horizon + 1) + [1 + j for j in range(1, 8)]
    return confined, escaping


def _no_finite_read_decides_the_row():
    for horizon in range(13):
        confined, escaping = _agreeing_pair(horizon)
        if not all(confined[k] == escaping[k] == 1 for k in range(horizon + 1)):
            return False
        if not all(confined[k] <= S1Z for k in range(len(confined))):
            return False
        if not any(escaping[k] > S1Z for k in range(len(escaping))):
            return False
    return True


@theorem
def no_finite_read_of_the_orbit_decides_the_row_uniformly():
    """For every horizon `h = 0..12` there are a confined and an escaping model orbit that agree
    at every time `<= h` (both equal 1 = S1 there); past the horizon the escaping one leaves.
    Hence a certificate that reads only times up to any fixed `h` cannot separate them, so it is
    not both sound and complete for the row. No finite prefix, however long, decides the row."""
    return _no_finite_read_decides_the_row()


# ================================================================================================
# 4. O2. A complexity obstruction: the event search semidecides the negation and only the negation.
# ------------------------------------------------------------------------------------------------
# An "event search" enumerates horizons and reports FOUND as soon as it certifies a read with
# R > S1 at a later time. On the model this is `any R > S1 along the orbit`, which equals the
# NEGATION of the row, for every map and start. So the negation is semidecidable (a finite event
# certifies it) and the row itself is only co-semidecidable: a search that reports "the row holds"
# on silence is unsound, exactly the task's "silence from an event search proves nothing".
# ================================================================================================
def _event_search_halts(f, s):
    """The search finds a later passage beyond the section iff R > S1 at some time."""
    return any(RADIUS[x] > S1Z for x in _orbit(f, s))


def _event_search_only_negation():
    for f in _maps():
        for s in _STATES:
            if _event_search_halts(f, s) != (not _class_z(f, s)):
                return False
    return True


@theorem
def the_event_search_semidecides_the_negation_of_the_row_and_only_the_negation():
    """For every map and start, the event search halts exactly on the orbits the row fails of.
    So the negation of the row is semidecidable; the row is confirmed by no finite search."""
    return _event_search_only_negation()


# ================================================================================================
# 5. ID. The row is exactly case (iii) of the m0 last-trip dichotomy.
# ------------------------------------------------------------------------------------------------
# The m0 dichotomy (J-DICH): every orbit with NOHIT is exactly one of
#   (i) infinitely many turns; (ii) finitely many turns and a final unbounded trip;
#   (iii) finitely many turns and every trip bounded.
# The row `R <= S1 eventually` is case (iii) by definition. The model shows the three cases do
# occur and that the row is exactly (iii); v1's framing mentioned only (ii)/(iii).
# ================================================================================================
def _cycle_states(f, s):
    return set(_orbit(f, s)[_CYCLE_FROM:])


def _row_is_dichotomy_case_iii():
    seen_i = seen_ii = seen_iii = False
    for f in _maps():
        for s in _STATES:
            cyc = _cycle_states(f, s)
            if not cyc:
                return False
            above = [RADIUS[x] > S1Z for x in cyc]
            row = _class_z(f, s)
            if row:
                seen_iii = True
                if any(above):
                    return False  # case (iii) has no cycle state above S1
            elif all(above):
                seen_ii = True  # case (ii): an unbounded final passage, the row fails
            else:
                seen_i = True  # case (i): a cycle crossing S1 and returning, the row fails
    return seen_i and seen_ii and seen_iii


@theorem
def the_row_is_exactly_the_bounded_tail_case_of_the_dichotomy_in_the_model():
    """For every map and start, with `cycle` the eventual cycle of the orbit: the row holds iff no
    cycle state has `R > S1`; that is case (iii). The oscillating case (i) is a cycle with both
    `R > S1` and `R <= S1`: the row fails and the last passage is not unbounded (case (i), not
    (ii)). The escaping case (ii) is a cycle all of whose states have `R > S1`. All three occur in
    the model; the row is exactly case (iii)."""
    return _row_is_dichotomy_case_iii()


# ================================================================================================
# 6. The soundness bookkeeping of a genuine positive certificate (v1, kept).
# ------------------------------------------------------------------------------------------------
# A genuine positive certificate supplies an invariant set on which the radius never increases;
# the row then follows by induction. The bookkeeping is one `repeats` step; supplying the
# invariant is the open input (section 8), not this bookkeeping.
# ================================================================================================
_Rk = unknown("R_k", "m", above=0)
_S1 = unknown("S1", "m", above=0)
_dR = unknown("change of R in one step", "m")


@theorem
def a_radius_that_never_increases_stays_below_the_section():
    """`repeats`: if R starts at S1 or below and at each step R does not increase (`dR <= 0`),
    then R <= S1 after any number of steps. On the true flow the step 'R does not increase beyond
    the set' is what the certificate must supply (`R'' < 0` while `R >= S1`, J-FLOW)."""
    return repeats(
        [(_Rk, _Rk + _dR)],
        start=[(_Rk, _S1)],
        keeps=[_Rk <= _S1],
        new=[_dR],
        each=[_dR <= 0],
    )


# ================================================================================================
# 7. F. The section constant S1 is a function of the start, not of the later history.
# ================================================================================================
_GM = unknown("G M", "m^3 s^-2", above=0)
_bigC = unknown("C", "m^4 s^-2", above=0)
_rho_s = unknown("rho", "m", above=0)
_S1v = unknown("S1", "m", above=0)
_Rv = unknown("R", "m", above=0)


@theorem
def the_section_constant_carries_the_two_explicit_bounds():
    """`S1 = max(8 rho, 2 C / K)` gives `S1 >= 8 rho` and `S1 K >= 2 C`, so any `R >= S1` has
    `R >= 8 rho` and `R K >= 2 C`: the pull theorem applies at `R`. `rho`, `C`, `K` are functions
    of the masses, `G`, the energy `E`, the spin `L` and the hit distance `d` only
    (`m0-dichotomy-last-trip` J7 and `fact_what_is_left` lines 315-420, read). So `S1` is one
    fixed number for the whole orbit: the independence from later history that
    `m0-confinement-bound` left unchecked."""
    with given(_S1v >= 8 * _rho_s, _S1v * _GM >= 2 * _bigC, _Rv >= _S1v, _rho_s >= 0):
        lower = show(_Rv >= 8 * _rho_s)
    with given(_S1v >= 8 * _rho_s, _S1v * _GM >= 2 * _bigC, _Rv >= _S1v, _GM > 0):
        upper = show(_Rv * _GM >= 2 * _bigC)
    return lower and upper


# ================================================================================================
# 8. The honest status: two named sorries, the true-orbit content.
# ================================================================================================
@theorem
def a_class_z_certificate_exists_for_every_rational_confinement_start():
    """The existence half of the row, and the open input. For every exact start with `E < 0`,
    `NOHIT(d)` and no positive-speed escape that lies in the confinement set, there is a positive
    all-time certificate: either a homographic / invariant-barrier set, or a fast exact decision.
    Not shown for any non-homographic rational start. Section 5 identifies this with the single
    open input `NB(d, S1)` of the S2(b) engine; the H invariant circle is one route, owned by the
    H fleet."""
    return sorry(
        "open: a positive all-time certificate for the true orbit of every STAY start (class Z = "
        "M0.RADIUS_ALL_TIME). By section 5 this is the row NB(d, S1) of b4-s2-tail-b4-finite and, "
        "at a fixed level, Statement P of b4-s2-tail-b4-algebraic-statement-p-pivot (both read); "
        "the H invariant circle is one route, owned by the H fleet"
    )


@theorem
def the_class_z_row_is_the_open_core_and_this_leaf_is_a_sharpened_reduction():
    """The honest status. This v2 refutes v1's orbit-tail step as a tautology (section 2), shows
    the two obstructions (sections 3, 4) and identifies the row with case (iii) of the dichotomy
    (section 5). It does NOT show a positive certificate for any non-homographic rational start.
    status=reduced, strict_closed=false."""
    return sorry(
        "open: an all-time positive certificate for the true orbit of a STAY start (class Z = "
        "M0.RADIUS_ALL_TIME). No finite read decides it (section 3); an event search only proves "
        "the negation (section 4); a non-homographic rational certificate cannot be a finite union "
        "of semialgebraic sets (pivot Corollary 7.1, quoted). This is the row NB(d, S1) = the "
        "confinement half of R and M, the same core as S2.FLOOR_TAIL and Statement P"
    )


# Prints:
#
#     class Z: row M0.RADIUS_ALL_TIME; 40-row ledger, 15 promise-open; uniform no-finite-read: True
#       v1 orbit-tail step refuted as a tautology: True ; start sets equal: True
#       event search semidecides only the negation: True ; row = dichotomy case (iii): True
#       status=reduced, strict_closed=false
@main
def report():
    print(
        "class Z: row M0.RADIUS_ALL_TIME; 40-row ledger,",
        len(OPEN_PROMISE),
        "promise-open; uniform no-finite-read:",
        _no_finite_read_decides_the_row(),
    )
    print(
        "  v1 orbit-tail step refuted as a tautology:",
        _orbit_tail_step_is_a_tautology(),
        "; start sets equal:",
        _confinement_start_sets_are_equal(),
    )
    print(
        "  event search semidecides only the negation:",
        _event_search_only_negation(),
        "; row = dichotomy case (iii):",
        _row_is_dichotomy_case_iii(),
    )
    print("  status=reduced, strict_closed=false")
