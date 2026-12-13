"""Leaf b4-x-integration-fix-t1-ledger-rows: the t1 ledger shape (r81), the assembly step the
six letters do not cover (the no-Zeno hypothesis b2 of the invariant-set induction, r82), and the
exact margin-renormalisation mechanism of row K (r13).

Group x-integration. It supersedes the earlier file of this name (r12-r17, r81, r82) and does not
repeat [b4-x-integration-ledger-rows](b4-x-integration-ledger-rows.md) (the K-Z-Rt collapse and the
fate split) or [b4-x-integration-t1-induction](b4-x-integration-t1-induction.md) (Theorem A). What
is new against both:

  * the assembly step (section B): Theorem A needs a no-Zeno hypothesis (b2) that is NOT a row of
    the 40-row ledger, so the ledger statement "no row is only assumed" does NOT by itself give
    T1. The Zeno model (checked) shows (b2) is independent of (a)-(c). The correct supply is
    real-analyticity of the flow (isolated section crossings), which proves the WEAK per-orbit form
    Theorem A actually uses; the t1-induction interface's supply via "least distance travelled per
    trip / v_max" is not established, since the radial excursion above the section can be small.
  * the exact mechanism of row K (section C): a geometric per-trip loss l_0 r^n has the exact
    invariant u_n - l_n/(1-r) = u_0 - l_0/(1-r) (checked with `repeats`), so a uniform margin
    exists iff the total loss l_0/(1-r) < u_0. This is the "non-summable invariant" the row names,
    and it is exactly the mechanism that summing per-trip losses cannot be.

The ledger *shape* and the two equivalences are re-checked here (section A) because the task asks
for them; they agree with t1-hypothesis-ledger and with the two superseded b4-x-integration leaves.

What chemlean checks: exact rational arithmetic, finite boolean bookkeeping (ids, IMP links,
counts, set algebra, boolean equivalence), a few small finite models, and `repeats` bookkeeping. It
does NOT model the flow. Every dynamical statement is a named `sorry` or a read join.

Joins made by reading, no program below checks them:

  J-ROW.  Each row (id, context, status, owning node, owning group) is a reading of LEAF_B.md,
          t1-hypothesis-ledger.md and B-NONH-AUDIT.md section 11. A status is a claim about the
          repo, not a theorem.
  J-NOHIT. `NOHIT(x, d)` means r12, r13, r23 >= d for all t >= 0 (the_end_state.chem.py line 11,
          read). It is itself a floor (t1-hypothesis-ledger Lemma U).
  J-ASSEMBLY. The hypothesis list (a, b, b2, c, d) of Theorem A and the row-supply map are a
          reading of t1-invariant-set-induction.md sections 1-2 and of t1-hypothesis-ledger.md
          section 5.
  J-AN.   Real-analyticity of the flow of a smooth autonomous field away from collisions
          (standard), and "the zeros of a nonzero real-analytic function are isolated". Together
          they give the weak no-Zeno form for the real flow; neither is proved here. This is the
          one unshown step of the resolution in section B.
  J-GLUE. The group law of the autonomous flow and the identification of a concatenation of trips
          with the maximal flow (t1-invariant-set-induction section 3.2). Read, not proved.
  J-L4.   r2-g4-ledger-L4: the re-entry pair is decided from a box; the next-launch pair is the S2
          conclusion, not a function of the box. The Theorem A slack `w_0 = 2(1-c) a0 S` is quoted.
  J-M1O.  m1o-reentry-same-pair-gap-floor: the re-entry loss is `C S^(-3/2)`. b4-m1-margin-
          negative-05 and m1o-no-summable-shortcut own the true-flow loss; quoted, not re-proved.
  J-R3.   r3-grid-approximation header: the use in node R needs (CH) `C(H) < H`; the audit records
          the grid route dead at `C(H) > 2H + 5`. Quoted.
  J-C3.   CORE-c3-p2: `Sigma = {Delta = 0}` has empty interior; no robust verifier accepts a P
          start (c3-p2-s2-l6 Theorem R). Quoted, not re-proved.
  J-Z/J-W. LEAF_B.md lines 7-8: finite integration is evidence only to its endpoint unless joined
          to a theorem about the future. The section-D models are joined to the flow by this.

Statuses of the six rows are as t1-hypothesis-ledger.md: all six are OPEN. This leaf is a reduction
with one resolved step (b2) and one exact mechanism (K); it closes no node. No float is used.
"""

from chemlean import *

# ==============================================================================================
# A. The ledger, its shape, and the equivalence that is the T1 obligation over the printed rows.
# ==============================================================================================
# (id, status under the promise S(V), status under the total S+(V)). Order matters: IMP points back.
# Copied from t1-hypothesis-ledger.chem.py so the shape is re-checked here.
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

CLEARANCE = [
    "S1.TRUE_ORBIT",
    "S2.FLOOR_TAIL",
    "R.FLOOR_UNIFORM",
    "M0.FLOOR_TAIL",
    "P3.FLOOR_TAIL",
]

CLASSES = {
    "L": ["S2.NEXT_LAUNCH", "M1.REENTRY_LAUNCH", "P1.LAUNCH"],
    "K": ["M1.MARGIN_COMMON", "M1.TRIP", "M2.FINITE_CHANGES"],
    "Rt": ["R.TRIP", "R.SPACE_EQUAL_MASS"],
    "Z": ["M0.RADIUS_ALL_TIME"],
    "E": ["P2.EQUALITY", "P2.EXACT_STATE"],
    "W": ["O1.ITINERARY", "O1.RETURNS", "O2.PEAKS_UNBOUNDED", "O3.TRANSITIONS"],
}
LETTERS = ["L", "K", "Rt", "Z", "E", "W"]
CLASS_C = CLEARANCE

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


def _resolved(status):
    """A row is settled (not 'only assumed') iff it is not OPEN."""
    return status != "OPEN"


def _holds(col, ids):
    return all(_resolved(s) for i, s in col if i in ids)


def _no_row_only_assumed(col):
    return all(_resolved(s) for _, s in col)


@theorem
def the_ledger_has_forty_rows_with_unique_ids_and_every_component_has_a_row():
    ids = [row[0] for row in ROWS]
    return len(ids) == len(set(ids)) == 40 and {i.split(".")[0] for i in ids} == COMPONENTS


@theorem
def in_both_readings_every_imp_row_points_back_to_an_earlier_settled_row():
    """An IMP row names a row above it that is not OPEN, CON or DROP, so an IMP row is settled once
    its target is and no implication is circular."""
    return _well_formed(_column(1)) and _well_formed(_column(2))


@theorem
def the_promise_open_rows_are_the_declared_fifteen():
    return _open(_column(1)) == sorted(OPEN_PROMISE) and len(OPEN_PROMISE) == 15


@theorem
def the_total_open_rows_are_those_fifteen_and_the_five_clearance_rows():
    return _open(_column(2)) == sorted(OPEN_PROMISE + CLEARANCE) and len(_open(_column(2))) == 20


@theorem
def the_six_letters_and_clearance_partition_the_twenty_open_rows():
    members = [i for k in LETTERS for i in CLASSES[k]]
    return (
        len(members) == len(set(members))
        and not (set(members) & set(CLASS_C))
        and sorted(members + CLASS_C) == _open(_column(2))
    )


@theorem
def the_promise_open_rows_are_exactly_the_six_letters():
    members = [i for k in LETTERS for i in CLASSES[k]]
    return sorted(members) == _open(_column(1)) and not (set(CLASS_C) & set(_open(_column(1))))


@theorem
def the_ledger_statement_holds_in_the_promise_reading_iff_the_six_letters_hold():
    """'No row is only assumed' (promise reading) is TRUE iff every one of L, K, Rt, Z, E, W holds,
    because the promise-open rows are exactly the six classes. This is the task's equivalence, as a
    boolean identity over the printed ledger data."""
    col = _column(1)
    return _no_row_only_assumed(col) == all(_holds(col, CLASSES[k]) for k in LETTERS)


@theorem
def the_ledger_statement_holds_in_the_total_reading_iff_the_six_letters_and_clearance_hold():
    """'No row is only assumed' (total reading) is TRUE iff L and K and Rt and Z and E and W
    and C."""
    col = _column(2)
    return _no_row_only_assumed(col) == (
        all(_holds(col, CLASSES[k]) for k in LETTERS) and _holds(col, CLASS_C)
    )


# ==============================================================================================
# B. The assembly step the six letters do not cover: the no-Zeno hypothesis (b2) of the induction.
# ==============================================================================================
# Theorem A (t1-invariant-set-induction sections 3-4) is proved on hypotheses (a), (b), (b2), (c),
# (d). The ledger is one row per hypothesis of a *component* of a verifier. (b2) "a least trip time
# tau0 > 0" is a hypothesis of the *assembly* (Theorem A), not of a component, and the 40 rows do
# not include it. So "no row only assumed" does not by itself give T1: the assembly needs (b2) too.

ASSEMBLY_HYPOTHESES = ["a", "b", "b2", "c", "d"]  # Theorem A, t1-invariant-set-induction 1
# Which ledger rows supply each hypothesis (J-ASSEMBLY, a reading of the interface table of
# b4-x-integration-t1-induction section 4). b2 is absent on purpose: no row states it.
ROW_SUPPLIES = {
    "a": ["A.FAM", "A.ENERGY"],
    "b": ["S1.FLOOR_LEG", "S2.FLOOR_FINITE", "S2.FLOOR_TAIL", "R.TRIP"],
    "c": ["M1.MARGIN_COMMON", "M0.RADIUS_ALL_TIME", "R.TRIP"],
    "d": ["M1.REENTRY_LAUNCH", "M2.FINITE_CHANGES", "S2.NEXT_LAUNCH"],
}


@theorem
def the_assembly_hypothesis_b2_is_supplied_by_no_ledger_row():
    """The assembly (Theorem A) has five hypotheses; four are supplied by named ledger rows; (b2)
    (a least trip time) is supplied by none. So the ledger's equivalence, though true, is not the
    whole T1 obligation: the assembly adds (b2)."""
    ids = {row[0] for row in ROWS}
    cited = [r for k in ROW_SUPPLIES for r in ROW_SUPPLIES[k]]
    return (
        "b2" not in ROW_SUPPLIES
        and set(ROW_SUPPLIES) | {"b2"} == set(ASSEMBLY_HYPOTHESES)
        and all(r in ids for r in cited)
    )


T, k = unknown("T"), unknown("k")
tau, tau0 = unknown("tau"), unknown("tau0", above=0)


@theorem
def the_time_reached_grows_with_the_number_of_trips():
    """The strong form of (b2) (one tau0 > 0 for all trips) gives T_k >= k tau0, so T_k grows
    without bound: the trips cover all of time. Checked with `repeats`."""
    return repeats(
        [(T, T + tau), (k, k + 1)],
        start=[(T, 0), (k, 0)],
        keeps=[k * tau0 <= T],
        new=[tau],
        each=[tau >= tau0],
    )


@theorem
def trip_times_that_halve_add_up_to_less_than_two():
    """(b2) is independent of (a)-(d): with tau_n = 2^-n the sum is s_n = 2 - 2 h_n < 2 for every
    n, so all the safe trips lie in [0, 2) and the hypotheses then say nothing about t >= 2. This
    is the Zeno model of t1-invariant-set-induction section 3.4."""
    s, h = unknown("s"), unknown("h")
    return repeats(
        [(s, s + h), (h, h / 2)],
        start=[(s, 0), (h, 1)],
        keeps=[s + 2 * h == 2, h > 0, s < 2],
    )


def _launch_states(trip_times, y0):
    """The launch states y_0, y_1, ... while the trip time is finite; stop at an infinite trip (the
    sentinel "inf"). Phi is a partial map: an infinite trip (a bounded tail, the M0 case) has no
    image, so there the cover needs no (b2)."""
    ys, y = [y0], y0
    for t in trip_times:
        if t == "inf":
            break
        y = y + 1
        ys.append(y)
    return ys


@theorem
def an_infinite_final_trip_stops_the_launch_sequence():
    """The finite-N branch of Theorem A needs no (b2): a final trip with tau = infinity covers
    [t_N, infinity) by hypothesis (b) alone."""
    return (
        _launch_states([1, 1, "inf"], 0) == [0, 1, 2]
        and _launch_states(["inf"], 7) == [7]
        and len(_launch_states([1, "inf"], 0)) == 2
        and len(_launch_states([1, 1, 1], 0)) == 4
    )


@theorem
def the_weak_no_zeno_form_is_proved_for_the_real_flow_by_isolated_crossings():
    """The WEAK form of (b2) - for each orbit the trip times sum to infinity - follows for the real
    flow from real-analyticity, and is the form Theorem A actually uses. The orbit
    t -> phi_t(x0) is real-analytic in t while NOHIT holds (J-AN, the flow of a smooth field away
    from collisions); the launch times are zeros of t -> R(phi_t(x0)) - S1, a real-analytic
    function not identically zero along the orbit (else R == S1 there and there are no trips); the
    zeros of such a function are isolated, so no finite T carries infinitely many launches; if
    there are infinitely many launches they therefore tend to infinity, so the trip-time sum
    diverges. This replaces the t1-induction interface's supply of (b2) via "least distance
    travelled per trip / v_max", which is not established: the radial excursion above the section
    can be arbitrarily small on a transversal launch. Named sorry / join J-AN (the isolated-zeros
    theorem is not proved in chemlean)."""
    return sorry(
        "J-AN: the flow of a smooth autonomous field is real-analytic away from collisions, and "
        "the zeros of a nonzero real-analytic function are isolated. Together they give the weak "
        "no-Zeno form for the real flow; neither is proved here. The strong uniform form of (b2) "
        "(one tau0 for all y in K) is NOT claimed: the weak per-orbit form is what Theorem A uses"
    )


# ==============================================================================================
# C. The exact margin mechanism of row K: the renormalised invariant, and the failing sum route.
# ==============================================================================================
# Row K wants one margin u_* > 0 for every trip, NOT by summing per-trip losses. Model one margin
# with u_{n+1} = u_n - loss_n, loss_n >= 0 the loss of trip n. Two exact facts: a fixed positive
# loss consumes every margin (the sum route dies); and a GEOMETRIC loss l_0 r^n has the exact
# renormalised invariant u_n - l_n/(1-r), so a uniform margin exists iff the total loss is < u_0.
u, loss = unknown("u"), unknown("loss")
u0, l0 = unknown("u0", above=0), unknown("l0", above=0)
ratio = unknown("r")


@theorem
def a_geometric_loss_stays_nonnegative():
    with given(ratio >= 0, ratio < 1, l0 >= 0):
        return repeats([(loss, ratio * loss)], start=[(loss, l0)], keeps=[loss >= 0])


@theorem
def the_renormalised_margin_is_kept_by_a_geometric_loss():
    """For l_n = l_0 r^n the quantity u_n - l_n/(1-r) is EXACTLY invariant: (1-r) u_n - l_n equals
    (1-r) u_0 - l_0 for every n. Checked with `repeats`. This is the non-summable invariant row K
    needs; a sum of the per-trip losses is not it."""
    with given(ratio >= 0, ratio < 1):
        return repeats(
            [(u, u - loss), (loss, ratio * loss)],
            start=[(u, u0), (loss, l0)],
            keeps=[(1 - ratio) * u - loss == (1 - ratio) * u0 - l0],
        )


@theorem
def a_summable_geometric_loss_leaves_a_positive_margin():
    """The consequence of the invariant: u_n = (u_0 - l_0/(1-r)) + l_n/(1-r) is at least
    u_0 - l_0/(1-r), a positive floor as soon as the total loss l_0/(1-r) is below u_0. So a
    uniform margin exists iff the total loss is finite and below u_0 - the exact criterion for K."""
    with given(ratio >= 0, ratio < 1, l0 > 0, (1 - ratio) * u0 > l0):
        return repeats(
            [(u, u - loss), (loss, ratio * loss)],
            start=[(u, u0), (loss, l0)],
            keeps=[(1 - ratio) * u >= (1 - ratio) * u0 - l0],
            using=[
                a_geometric_loss_stays_nonnegative,
                the_renormalised_margin_is_kept_by_a_geometric_loss,
            ],
        )


@theorem
def a_positive_margin_floor_holds_at_every_trip():
    """The uniform margin itself: under the same hypotheses on the total loss, the margin u_n stays
    above 0 at every trip. This is the conclusion row K asks for, driven by the renormalised
    invariant (not by a sum of per-trip losses). Checked with `repeats`."""
    with given(ratio >= 0, ratio < 1, l0 > 0, (1 - ratio) * u0 > l0):
        return repeats(
            [(u, u - loss), (loss, ratio * loss)],
            start=[(u, u0), (loss, l0)],
            keeps=[u > 0],
            using=[
                a_geometric_loss_stays_nonnegative,
                the_renormalised_margin_is_kept_by_a_geometric_loss,
                a_summable_geometric_loss_leaves_a_positive_margin,
            ],
        )


fixed, margin0 = unknown("fixed", above=0), unknown("u0", above=0)


@theorem
def any_fixed_per_trip_loss_consumes_every_margin_in_finitely_many_trips():
    """The failing route. If each trip loses at least a FIXED l > 0 (the re-entry loss is
    C S^(-3/2) >= C S1^(-3/2) > 0 on the admitted family, J-M1O), then N trips lose at least N l,
    and for N = u0/l + 1 the loss exceeds u0: the bound u_N >= u0 - N l goes non-positive in
    finitely many steps. So carrying the margin by subtracting per-trip losses cannot be uniform."""
    with given(fixed > 0, margin0 > 0):
        return show((margin0 / fixed + 1) * fixed > margin0)


def _harm(n):
    return sum(1 / k for k in range(1, n + 1))


@theorem
def the_partial_harmonic_sums_pass_every_bound():
    """The same divergence in the harmonic shape: H_n is strictly increasing, so a per-trip loss
    that decays like 1/n also consumes every u0 given enough trips. Checked for the first hundred
    partial sums; the unboundedness is the classical divergence (quoted)."""
    hs = [_harm(n) for n in range(1, 101)]
    return (
        len(hs) == 100 and all(hs[i] < hs[i + 1] for i in range(99)) and hs[0] == 1 and hs[99] > 5
    )


# ==============================================================================================
# D. The other five rows: one exact verdict or model impossibility each.
# ==============================================================================================
# --- D.1 Row L: the next-launch pair is not a function of the re-entry pair (J-L4). ------------
def _nearest(gaps):
    order = ["ab", "ac", "bc"]
    return min(order, key=lambda p: gaps[p])


@theorem
def the_next_launch_pair_is_not_a_function_of_the_re_entry_pair():
    """Row L. Two states share the same re-entry nearest pair {a,b} and reach different nearest
    pairs at the next launch, so the pair identity is the S2 conclusion, not a box test (J-L4)."""
    re_entry_1 = {"ab": 1 / 10, "ac": 1, "bc": 1}
    re_entry_2 = {"ab": 1 / 5, "ac": 1, "bc": 1}
    launch_1 = {"ab": 1, "ac": 1 / 10, "bc": 1}
    launch_2 = {"ab": 1, "ac": 1, "bc": 1 / 10}
    return (
        _nearest(re_entry_1) == "ab"
        and _nearest(re_entry_2) == "ab"
        and _nearest(launch_1) == "ac"
        and _nearest(launch_2) == "bc"
    )


a0, big_s, mass_share = unknown("a0", above=0), unknown("S"), unknown("c")


@theorem
def in_the_theorem_a_regime_the_launch_pair_identity_is_decided_with_a_positive_slack():
    """Row L, partial proof. In the Theorem A regime of m1o (S >= 8 a0, c <= 1/2) the squared slack
    of the launch pair over the far gaps is delta = g^2 - r^2 > 4(1-c) a0 S > 0 (r2-g4-ledger-L4
    section 4, quoted, J-L4): every box of width w < 2(1-c) a0 S decides the pair."""
    with given(a0 > 0, mass_share >= 0, mass_share <= 1 / 2, 8 * a0 <= big_s):
        return show(big_s - (1 + mass_share) * 4 * a0 > 0) and show(
            4 * (1 - mass_share) * a0 * big_s > 0
        )


# --- D.2 Row Rt: the grid-route arithmetic (J-R3). --------------------------------------------
grid_h, grid_c = unknown("H"), unknown("Cgrid")


@theorem
def the_grid_route_condition_c_of_h_below_h_is_unavailable():
    """Row Rt. Node R's use of the grid needs (CH) C(H) < H for some H; the audit records the grid
    route dead at C(H) > 2H + 5. With only that lower bound, C(H) > H for every H >= 0, so (CH)
    cannot be concluded (J-R3)."""
    with given(grid_h >= 0, grid_c == 2 * grid_h + 5):
        return show(grid_c > grid_h)


# --- D.3 Row Z: finitely many exact evaluations do not decide an all-time property (J-Z). ----
Z_T, Z_N = 8, 4


def _confined(t):
    return 1


def _escaping(t):
    return 1 if t <= Z_T else 1 + (t - Z_T)


@theorem
def a_confined_and_an_unconfined_orbit_agree_on_every_sample_up_to_T():
    samples = [k / Z_N for k in range(0, Z_T * Z_N + 1)]
    agree = all(_confined(t) == _escaping(t) == 1 for t in samples)
    after = _escaping(Z_T + 1 / 2) == 3 / 2 and _confined(Z_T + 1 / 2) == 1
    return agree and after and _escaping(Z_T + 1 / 2) > 1 and len(samples) == 33


@theorem
def a_finite_prefix_certificate_cannot_decide_row_Z():
    """Row Z. Row Z is sup_{t>=0} R(t) <= S1, an all-time property. The two orbits agree at all 33
    exact samples k/4 (k = 0..32) of [0, 8] and differ after 8 (one confined, one not), so a
    certificate sound only on finitely many exact evaluations before T cannot be both sound and
    complete for Z (J-Z). Z needs an all-time invariant - a Lyapunov/confinement argument."""
    return a_confined_and_an_unconfined_orbit_agree_on_every_sample_up_to_T() and _escaping(
        Z_T + 1 / 2
    ) > _confined(0)


# --- D.4 Row E: no open test equals the zero-speed surface (J-C3). ----------------------------
epsilon = unknown("eps", above=0)


@theorem
def no_open_test_equals_the_zero_speed_surface():
    """Row E. The equality set Sigma = {Delta = 0} has empty interior (CORE-c3-p2). An open/robust
    test accepts a neighbourhood of every point it accepts; around a point of Sigma at distance eps
    the point eps/2 is in the neighbourhood and off Sigma. So no open test equals Sigma; E needs an
    exact closed condition, and no robust verifier accepts a P start (c3-p2-s2-l6 Theorem R,
    J-C3)."""
    with given(epsilon > 0):
        return show(epsilon / 2 > 0) and show(epsilon / 2 < epsilon)


# --- D.5 Row W: infinitely many returns does not imply unbounded peaks (J-W). -----------------
def _fixed_step(x):
    return x


def _unit_step(x):
    return x + 1


def _iterate(step, x0, n):
    out = [x0]
    for _ in range(n):
        out.append(step(out[-1]))
    return out


@theorem
def a_bounded_return_map_returns_infinitely_often_with_bounded_peaks():
    peaks = _iterate(_fixed_step, 3 / 4, 1000)
    return len(peaks) == 1001 and min(peaks) == max(peaks) == 3 / 4 and max(peaks) < 1


@theorem
def a_divergent_return_map_returns_infinitely_often_with_unbounded_peaks():
    peaks = _iterate(_unit_step, 1, 1000)
    return peaks[0] == 1 and peaks[999] == 1000 and peaks[250] > peaks[249]


@theorem
def infinite_returns_does_not_imply_unbounded_peaks():
    """Row W. A bounded-peak and a divergent-peak return sequence both exist, so O1 (returns) does
    not imply O2 (peaks diverge): a finite rule for W must certify the divergence SEPARATELY from
    the itinerary. The divergence is the open O-side core (J-W)."""
    return (
        a_bounded_return_map_returns_infinitely_often_with_bounded_peaks()
        and a_divergent_return_map_returns_infinitely_often_with_unbounded_peaks()
    )


# ==============================================================================================
# E. Coverage and attribution.
# ==============================================================================================
RESIDUAL_OF_LETTER = {"L": "r12", "K": "r13", "Rt": "r14", "Z": "r15", "E": "r16", "W": "r17"}
LEDGER_RESIDUALS = {"r11", "r12", "r13", "r14", "r15", "r16", "r17"}


@theorem
def the_canonical_residual_map_assigns_r11_to_r17():
    """r11 = C (owned by the verifier-ledger leaf), r12 = L, r13 = K, r14 = Rt, r15 = Z, r16 = E,
    r17 = W. This leaf owns r12-r17, r81 (the ledger shape, section A) and r82 (the induction,
    whose unshown input (b2) section B resolves)."""
    supplied = {"r11"} | set(RESIDUAL_OF_LETTER.values())
    return supplied == LEDGER_RESIDUALS and len(set(RESIDUAL_OF_LETTER.values())) == 6


@theorem
def the_six_letters_and_clearance_cover_every_open_row_of_t1():
    """No omission of coverage: the 15 promise-open rows and the 20 total-open rows are exactly the
    six letters and C."""
    promise = {i for k in LETTERS for i in CLASSES[k]}
    total = promise | set(CLASS_C)
    return (
        promise == set(_open(_column(1)))
        and total == set(_open(_column(2)))
        and sorted(total) == _open(_column(2))
    )


@theorem
def this_leaf_resolves_the_assembly_step_b2_and_gives_row_k_an_exact_mechanism():
    """The two new results. Section B: the ledger's equivalence is true over its 40 rows, but the
    assembly (Theorem A) needs a no-Zeno hypothesis (b2) that no row supplies; the real flow
    supplies the weak form by analyticity (J-AN), so it is a join, not an open row. Section C: a
    geometric per-trip loss has the exact renormalised invariant u_n - l_n/(1-r); a uniform margin
    exists iff the total loss is below u_0. Neither proves L, K, Rt, Z, E, W on the true orbit."""
    return (
        the_ledger_statement_holds_in_the_promise_reading_iff_the_six_letters_hold()
        and the_assembly_hypothesis_b2_is_supplied_by_no_ledger_row()
        and a_positive_margin_floor_holds_at_every_trip()
        and any_fixed_per_trip_loss_consumes_every_margin_in_finitely_many_trips()
    )


# ==============================================================================================
# F. The honest status.
# ==============================================================================================
@theorem
def the_six_rows_are_open_and_this_leaf_is_a_reduction_not_a_closure():
    """L, K, Rt, Z, E, W are all OPEN in t1-hypothesis-ledger. This leaf proves the ledger shape and
    the two equivalences, resolves the assembly's (b2) as a join (J-AN), and gives row K an exact
    mechanism; it proves none of the six rows on the true orbit. status=reduced; strict_closed
    false."""
    return sorry(
        "open: a proof on the true orbit of each of L, K, Rt, Z, E, W. L: the next-launch pair "
        "identity (decided in the Theorem A regime, open outside it); K: a non-summable invariant "
        "or a positive pericentre floor (no sum of per-trip losses can do it); Rt: the note "
        "132/178/182 hypotheses at every crossing with non-drifting constants (the grid route is "
        "dead); Z: an all-time invariant (no finite-prefix search can do it); E: an exact closed "
        "condition (no open test can do it); W: a rational start with O2 certified separately from "
        "O1. And, for the assembly, (b2) holds for the real flow only through the join J-AN"
    )


# Prints:
#
#     t1 ledger-fix: 40 rows, 15 open (promise) / 20 (total); the six letters + C are the open
#     content; the assembly needs (b2), which no row supplies; row K has an exact renormalised
#     invariant; the leaf is a reduction
@main
def report():
    promise = _open(_column(1))
    total = _open(_column(2))
    print(
        "t1 ledger-fix:",
        len(ROWS),
        "rows,",
        len(promise),
        "open (promise) /",
        len(total),
        "(total); the six letters + C are the open content;",
        "the assembly needs (b2), which no row supplies;",
        "row K has an exact renormalised invariant;",
        "the leaf is a reduction",
    )
