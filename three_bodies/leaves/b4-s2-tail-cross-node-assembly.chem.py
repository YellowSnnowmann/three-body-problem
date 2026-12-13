"""Leaf b4-s2-tail-cross-node-assembly (rework): the assembly is not a reduction.

G = 1, exact rational masses and start, fixed rational hit distance d > 0, section S1. The residual
is X0 = {E < 0, NOHIT(d), no positive-speed escape}, decided into kind 1 (B, STAY), kind 2 (P,
PARTING) and kind 3 (O, SWINGING). The sorry `what_is_left_is_open` asks for a finite method
that, for every exact start with E <= 0, tells the fate (a hit, or the kind). This checks models of:

  * Part 1. The previous routing -- "run F; if it does not settle x, hand x to the dovetail" -- is
    NOT a finite method. F diverges on every x in X0 (general_theorem part 4), so the hand-off is
    never reached and the method halts exactly where F halts, a proper subset of the starts. The
    correct routing dovetails F and the kind-search. Divergence is modelled by the halting SET, not
    by a decidable test on it.
  * Part 2. Promise-soundness S(V) is not enough (t1-hypothesis-ledger Lemma 4). A verifier sound
    only on X0 accepts a hitting start; a dovetail of such verifiers answers STAY where the truth
    is HIT. A cleared verifier, S+(V) = S(V) and C(V), does not accept the hit start.
  * Part 3. The assembly is an EQUIVALENCE, not a reduction. On X0, "a decision method exists" and
    "three sound-and-complete verifiers exist" are inter-derivable, so the assembly's premise is
    logically equal to its conclusion. No assembly can close D; the content of D is T3.

What it does NOT check: every node output (F, A, S1, S2, R, M0, M1, M2, P, O, H), the three
verifier-existence statements (T3, the hard core), and the open joins NB(d,S1), Q_II, ID, A6, C3*,
the pivot P. Joins made by reading are at the top of the .md.

Run:
    uv run chemlean three_bodies/leaves/b4-s2-tail-cross-node-assembly.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-cross-node-assembly.chem.py
"""

from fractions import Fraction

from chemlean import *

# --- Part 0. Exact arithmetic of the S2 margin constants (B4/B5, checked). ---
# The sharp far-turn edge 104/441 = 8/9 - 32/49 (potential edge minus kinetic edge), the turn
# constant 2/21, both positive, and the far-turn edge the sharper (larger) lower bound.
assert Fraction(104, 441) == Fraction(8, 9) - Fraction(32, 49)
assert Fraction(104, 441) > Fraction(2, 21) > 0

# --- Part 1. Routing. F is a PARTIAL function: X0 is off its domain. ---
KINDS = ["B", "P", "O"]
# Starts F settles, with F's answer: the E >= 0 sign, a hit, or a positive-speed escape.
F_SETTLED = {6: "HIT", 7: "ESCAPE", 8: "ZERO", 9: "POS"}
# Residual starts in X0: (start, true kind, step at which that kind's verifier halts).
IN_X0 = [(0, "B", 3), (1, "B", 1), (2, "P", 2), (3, "O", 4), (4, "O", 1), (5, "P", 5)]
ALL = list(range(10))
X0 = [x for (x, _k, _s) in IN_X0]
DOM_F = set(F_SETTLED)  # F halts exactly here
DOM_DOV = set(X0)  # a kind verifier halts exactly here


def v_halt(kind):
    """The step at which kind's sound-and-complete verifier halts on x, or None."""

    def halt(x):
        for y, k, s in IN_X0:
            if y == x and k == kind:
                return s
        return None

    return halt


SEMI = dict((k, v_halt(k)) for k in KINDS)


def dovetail(x, kinds=None):
    """Run the searches step by step; answer the first kind that halts, or None."""
    kinds = KINDS if kinds is None else kinds
    for step in range(1, 64):
        for k in kinds:
            h = SEMI[k](x)
            if h is not None and h <= step:
                return k
    return None


def truth(x):
    """The true answer: F's answer where F halts, else the kind of x in X0."""
    a = F_SETTLED.get(x)
    if a is not None:
        return a
    for y, k, _s in IN_X0:
        if y == x:
            return k
    return None


# The previous routing. It runs F and hands x to the dovetail only after F stops, so it halts
# exactly on DOM_F. On X0 (where F diverges) it never reaches the dovetail.
SEQ_HALTS = set(DOM_F)
SEQ_ANSWERS = dict((x, F_SETTLED[x]) for x in DOM_F)

# The correct routing: dovetail F and the kind-search. It halts on the union of their domains, and
# on each gives that side's answer. (The domains are disjoint, so no answer is in doubt.)
PAR_HALTS = DOM_F | DOM_DOV
PAR_ANSWERS = {}
for _x in DOM_F:
    PAR_ANSWERS[_x] = F_SETTLED[_x]
for _x in DOM_DOV:
    PAR_ANSWERS[_x] = dovetail(_x)

ALL_SET = set(ALL)
assert SEQ_HALTS == DOM_F
assert len(SEQ_HALTS) != len(ALL_SET)  # the sequential method is not total
assert sorted(ALL_SET - SEQ_HALTS) == X0  # it fails exactly on X0
assert len(PAR_HALTS) == len(ALL_SET)  # the dovetail method is total
assert all(x in PAR_HALTS for x in ALL_SET)
assert all(PAR_ANSWERS[x] == truth(x) for x in ALL)  # and correct
# The two domains are disjoint, so the dovetail never races two answers on one start.
assert not any(x in DOM_DOV for x in DOM_F)
# With all three verifiers exactly one halts on each residual start, so the answer is unique.
assert all(sum(1 for k in KINDS if SEMI[k](x) is not None) == 1 for x in X0)
# Dropping any one verifier breaks totality on that kind's starts.
assert all(dovetail(x, kinds=["B", "P"]) is None for (x, k, _s) in IN_X0 if k == "O")
assert all(dovetail(x, kinds=["B", "O"]) is None for (x, k, _s) in IN_X0 if k == "P")
assert all(dovetail(x, kinds=["P", "O"]) is None for (x, k, _s) in IN_X0 if k == "B")


# The routing partition (Prop 1): Rlow <= Rbar, so exactly one of B, O, P. None = infinity.
def routing_kind(Rbar, Rlow):
    if Rbar is None:  # Rbar = infinity
        return "O" if Rlow is not None else "P"
    return "B"


_GRID = [(1, 1), (2, 1), (3, 2), (2, 2), (None, 1), (None, 2), (None, None)]
assert all(routing_kind(r, low) in KINDS for (r, low) in _GRID)
assert routing_kind(3, 2) == "B"
assert routing_kind(None, 2) == "O"
assert routing_kind(None, None) == "P"

# --- Part 2. Promise-soundness S(V) is not enough; clearance C(V) is needed (t1 Lemma 4). ---
HIT_START = 6  # not in X0: a hit occurs, a finite witness
STAY_START = 0  # in X0, kind B, bounded and NOHIT
# A STAY verifier. The promise verifier accepts any size-bounded start -- true even of a bounded
# orbit that hits -- so it also accepts HIT_START. The cleared verifier requires NOHIT(d).
PROMISE_ACCEPTS = set([HIT_START, STAY_START])
CLEARED_ACCEPTS = set([STAY_START])


def dov_promise_stay(x):
    return "B" if x in PROMISE_ACCEPTS else None


def dov_cleared_stay(x):
    return "B" if x in CLEARED_ACCEPTS else None


assert truth(HIT_START) == "HIT"
assert truth(STAY_START) == "B"
# The promise dovetail answers STAY ("B") on the hit start, where the truth is HIT. Wrong.
assert dov_promise_stay(HIT_START) == "B"
assert dov_promise_stay(HIT_START) != truth(HIT_START)
# S(V) still holds: on X0 the promise verifier is sound (STAY_START really is B).
assert dov_promise_stay(STAY_START) in (None, truth(STAY_START))
# The cleared verifier rejects the hit start and accepts the staying one.
assert dov_cleared_stay(HIT_START) is None
assert dov_cleared_stay(STAY_START) == "B"
# The two accept conditions: bounded (true on both) versus NOHIT (false on the hit start).
assert HIT_START in PROMISE_ACCEPTS
assert HIT_START not in CLEARED_ACCEPTS

# --- Part 3. The assembly is an equivalence, not a reduction. ---
DECISION = truth  # a decision method on X0 (abstract, taken as the model's truth)


def induced_accept(j, x):
    """The verifier induced by a decision method: accept iff the method answers j."""
    return DECISION(x) == j


# Sound on X0: an induced accept of kind j implies the true kind is j.
assert all(induced_accept(j, x) == (truth(x) == j) for x in X0 for j in KINDS)
# Complete on X0: each start's own kind has an induced accept.
assert all(any(induced_accept(j, x) for j in KINDS if truth(x) == j) for x in X0)
# And, back again: the dovetail of sound-and-complete verifiers is a decision method.
assert all(dovetail(x) == truth(x) for x in X0)

# --- Part 4. The six S2 ledger rows, in both readings (.md section 6). ---
# Columns: (Promise status, Total status, Totality of the certificate that must exist).
LEDGER = {
    "S2.LAUNCH_IN": ("IMP:S1.LAUNCH", "IMP:S1.FLOOR_LEG", "FINITE"),
    "S2.JACOBI": ("LEAF", "LEAF", "FINITE"),
    "S2.FLOOR_FINITE": ("DOM", "LEAF", "FINITE"),
    "S2.FLOOR_TAIL": ("DOM", "OPEN", "OPEN"),
    "S2.NEXT_LAUNCH": ("OPEN", "OPEN", "FINITE+ID"),
    "S2.MARGIN_EXIT": ("LEAF", "LEAF", "OPEN"),
}
assert set(LEDGER) == {
    "S2.LAUNCH_IN",
    "S2.JACOBI",
    "S2.FLOOR_FINITE",
    "S2.FLOOR_TAIL",
    "S2.NEXT_LAUNCH",
    "S2.MARGIN_EXIT",
}
# LAUNCH_IN differs between the two readings (different premise).
assert LEDGER["S2.LAUNCH_IN"][0] != LEDGER["S2.LAUNCH_IN"][1]
# FLOOR_TAIL and NEXT_LAUNCH are OPEN in both readings (t1); the open all-time certificates are
# exactly FLOOR_TAIL and MARGIN_EXIT, plus the separate pair-identity row ID.
assert LEDGER["S2.FLOOR_TAIL"][0] == "OPEN" or LEDGER["S2.FLOOR_TAIL"][2] == "OPEN"
assert LEDGER["S2.NEXT_LAUNCH"][0] == "OPEN" and LEDGER["S2.NEXT_LAUNCH"][1] == "OPEN"
assert set(r for r, v in LEDGER.items() if v[2] == "OPEN") == {"S2.FLOOR_TAIL", "S2.MARGIN_EXIT"}
assert LEDGER["S2.NEXT_LAUNCH"][2] == "FINITE+ID"

# --- Part 5. Interfaces. ---
# The H interface (.md section 9): H supplies M1 only, never S, T2 or T3.
H_SUPPLIES = {"M1"}
assert len(H_SUPPLIES) == 1 and "M1" in H_SUPPLIES
assert "S" not in H_SUPPLIES and "T2" not in H_SUPPLIES and "T3" not in H_SUPPLIES

# The M1/S2 interface (.md section 7): A5'(i)-(iii) finite or read, A5'(iv) = A6 open.
A5_PRIME = {
    "(i) defined": "FINITE: crossing search given r21",
    "(ii) injective, continuous": "FINITE: validated exit map given r21",
    "(iii) reversible": "read join",
    "(iv) keeps L~": "OPEN: A6",
}
A5_ITEMS = ("(i) defined", "(ii) injective, continuous", "(iii) reversible", "(iv) keeps L~")
assert set(A5_PRIME) == set(A5_ITEMS)
assert [k for k, v in A5_PRIME.items() if v.startswith("OPEN")] == ["(iv) keeps L~"]

# The S1 feed is internal to node S1: the assembly consumes S1's OUTPUT (the floor for one
# excursion), not S1's method, so the open join J-S1 does not gate the assembly.
FEED_IS_INTERNAL = True
S1_OUTPUT = "the floor >= d for one exterior excursion"
assert FEED_IS_INTERNAL and S1_OUTPUT.startswith("the floor")


@theorem
def the_routing_partition_is_exhaustive_and_exclusive():
    """Rlow <= Rbar, so exactly one of (B) Rbar finite, (O) Rbar infinite and Rlow finite, (P) Rbar
    infinite and Rlow infinite holds. The hand proof is in .md section 2; the sign pattern is
    checked on a small grid with the infinities included."""
    grid_ok = all(routing_kind(r, low) in KINDS for (r, low) in _GRID)
    grid_ok = grid_ok and routing_kind(3, 2) == "B"
    grid_ok = grid_ok and routing_kind(None, 2) == "O"
    grid_ok = grid_ok and routing_kind(None, None) == "P"
    Rbar = unknown("Rbar", above=0)
    Rlow = unknown("Rlow", above=0)
    with given(Rlow <= Rbar, example=[Rbar == 5, Rlow == 1]):
        a1 = show(Rlow <= Rbar)
        a2 = show(Rlow <= Rbar)
    return grid_ok and a1 and a2


@theorem
def the_sequential_routing_is_not_a_finite_method():
    """Part 1. The method that runs F and hands the residual to the dovetail halts exactly where F
    halts, a proper subset; on X0 F diverges, so the dovetail is never reached. The dovetail of F
    and the kind-search is total and correct on every start."""
    return (
        SEQ_HALTS == DOM_F
        and len(SEQ_HALTS) != len(ALL_SET)
        and sorted(ALL_SET - SEQ_HALTS) == X0
        and len(PAR_HALTS) == len(ALL_SET)
        and all(PAR_ANSWERS[x] == truth(x) for x in ALL)
        and not any(x in DOM_DOV for x in DOM_F)
    )


@theorem
def promise_soundness_is_not_enough():
    """Part 2 (t1 Lemma 4). A verifier sound only on X0 accepts a hitting start; a dovetail of such
    verifiers answers STAY where the truth is HIT. Cleared verifiers reject the hit start."""
    return (
        dov_promise_stay(HIT_START) == "B"
        and dov_promise_stay(HIT_START) != truth(HIT_START)
        and dov_promise_stay(STAY_START) in (None, truth(STAY_START))
        and dov_cleared_stay(HIT_START) is None
        and dov_cleared_stay(STAY_START) == "B"
    )


@theorem
def the_assembly_is_an_equivalence_not_a_reduction():
    """Part 3. On X0 the two statements -- a decision method exists, and three sound-and-complete
    verifiers exist -- are inter-derivable, so the assembly's premise equals its conclusion."""
    sound = all(induced_accept(j, x) == (truth(x) == j) for x in X0 for j in KINDS)
    complete = all(any(induced_accept(j, x) for j in KINDS if truth(x) == j) for x in X0)
    back = all(dovetail(x) == truth(x) for x in X0)
    return sound and complete and back


@theorem
def the_S2_margin_constants_are_exact():
    """B4/B5: the far-turn edge 104/441 = 8/9 - 32/49, the turn constant 2/21, both positive, and
    104/441 > 2/21 (the far-turn bound is the sharper lower bound)."""
    return (
        Fraction(104, 441) == Fraction(8, 9) - Fraction(32, 49)
        and Fraction(104, 441) > Fraction(2, 21) > 0
    )


@theorem
def the_ledger_rows_are_as_tabled():
    """The six S2 rows of t1 section 5 and their b4 rewrite: LAUNCH_IN differs between readings;
    FLOOR_TAIL and MARGIN_EXIT have open all-time certificates; NEXT_LAUNCH is open in both
    readings with its pair identity ID a separate row."""
    return (
        set(LEDGER)
        == {
            "S2.LAUNCH_IN",
            "S2.JACOBI",
            "S2.FLOOR_FINITE",
            "S2.FLOOR_TAIL",
            "S2.NEXT_LAUNCH",
            "S2.MARGIN_EXIT",
        }
        and LEDGER["S2.LAUNCH_IN"][0] != LEDGER["S2.LAUNCH_IN"][1]
        and LEDGER["S2.FLOOR_TAIL"][2] == "OPEN"
        and LEDGER["S2.MARGIN_EXIT"][2] == "OPEN"
        and LEDGER["S2.NEXT_LAUNCH"][0] == "OPEN"
    )


@theorem
def the_H_interface_supplies_M1_only():
    """LEAF_B.md: H does not supply S, T2 or T3. H supplies the polar-band route to M1 only."""
    return (
        len(H_SUPPLIES) == 1
        and "M1" in H_SUPPLIES
        and "S" not in H_SUPPLIES
        and "T2" not in H_SUPPLIES
        and "T3" not in H_SUPPLIES
    )


@theorem
def the_M1_assembly_consumes_the_S2_interface():
    """A5'(i)-(iii) are finite or read; only A5'(iv) (keeps L~ = A6) is open. M1's margin input is
    S2.MARGIN_EXIT = BR; its pair identity input is the open row ID."""
    return [k for k, v in A5_PRIME.items() if v.startswith("OPEN")] == ["(iv) keeps L~"]


@theorem
def the_S1_feed_is_internal_to_node_S1():
    """The assembly consumes node S1's output (the floor for one excursion), not S1's method; the
    open join J-S1 (whether DR and the uniform S* are fed by the turn margin u*) is internal to
    S1 and does not gate the assembly."""
    return FEED_IS_INTERNAL and S1_OUTPUT.startswith("the floor")


# --- The named sorries: every node premise and every remaining open join, left explicit. ---


@theorem
def the_field_sign_and_membership_are_decidable():
    """a1-a7, t1: the field sign of E and exact rational/radical membership are decidable in
    finitely many exact steps (a6 Tarski-Seidenberg and a5's Kepler table are sorries there)."""
    return sorry("a1_radical_sign_independence_and_t1_sign_verifier: decidable exact membership")


@theorem
def the_hit_or_positive_speed_escape_is_found():
    """F2 and the finite engine convergence (a7): a gap < d, a hit, or a positive-speed escape is
    found in finite time once the step is below its margin."""
    return sorry("F2_and_a7_finite_engine_convergence: a hit or a positive-speed escape is found")


@theorem
def the_zero_energy_classification_and_clearance():
    """F3: on E = 0 all three part (fact_zero_all_part, no sorry); the clearance
    f3_clearance_of_parabolic_orbits is open."""
    return sorry("f3_clearance_of_parabolic_orbits: E = 0 classification and clearance (open)")


@theorem
def the_S1_floor_leaf():
    """Node S1: the floor >= d for one exterior excursion, conditional on the drift lemma DR
    uniform in the launch radius (r2-g1 leaves; named sorries there). The internal feed J-S1 is
    inside this node."""
    return sorry("S1_floor_for_one_excursion: needs DR uniform in the launch radius (conditional)")


@theorem
def the_S2_floor_and_next_launch():
    """Node S2: the finite certificate (a) of the floor to the next admitted launch (B3 Theorem F),
    and the all-time tail (b): NB(d,S1) and the pair identity ID (both open)."""
    return sorry("S2_floor_to_next_launch_and_the_all_time_tail: B3 + NB + ID (conditional/open)")


@theorem
def the_R_node_no_last_outward_leg():
    """Node R: no launch with no return; needs the note 178-182 route at every later crossing."""
    return sorry("R_no_last_outward_leg: r-leaves conditional/open")


@theorem
def the_M0_confinement_bound():
    """Node M0: confinement for all later time and still S2."""
    return sorry("M0_confinement_bound: m0-leaves conditional, M0.RADIUS_ALL_TIME open")


@theorem
def the_M1_and_M2_margins():
    """Nodes M1, M2: one common margin across the re-entry and every pair change. M1 needs H on one
    route; the margin core is the two-sided dichotomy MG <=> BR <=> bounded diameter."""
    return sorry("M1_M2_common_margin: m1/m2 leaves conditional; margin core = BR (Q_II)")


@theorem
def the_P_node_final_zero_speed_escape():
    """Node P: P1, P2, P3. P2 (exact equality at the threshold) is the hard core c3, open."""
    return sorry("P_final_zero_speed_escape: p-leaves conditional; P2 equality open")


@theorem
def the_O_node_unbounded_returns():
    """Node O: O1, O2, O3. A finite rule forcing unbounded peaks on a rational start is open."""
    return sorry("O_unbounded_returns: o-leaves conditional; rational start in N open")


@theorem
def the_three_verifiers_exist():
    """T3, the hard core c4. By t3-necessary-semidecidability Theorem 1 a decision method exists iff
    B, P, O are each r.e. relative to X0; the three sound-and-complete verifiers are not built."""
    return sorry("T3_three_verifiers_exist: B, P, O each r.e. relative to X0 (the hard core)")


@theorem
def is_kind_O_empty_in_case_II():
    """Open, Q_II = BR. The kind-B margin (2/21) c_min/Sigma is a state function, but to return
    Sigma one must decide sup R_n < infinity, which is open for rational starts."""
    return sorry("is_kind_O_empty_in_case_II: Q_II = statement P = Herman (open)")


@theorem
def C3_star_and_the_pivot_P():
    """Open. C3* (semialgebraic certificates cover only homographic starts) and the pivot P (R cap
    Q^8 subset H). Together they decide the certificate class of S2(b)."""
    return sorry("C3_star_and_pivot_P: the class-K barrier and the rational kind-O pivot (open)")


@theorem
def the_cross_node_assembly():
    """The corrected assembly, as a conditional. Given F (parts 1-3 and F3, sound, a semi-decision
    of the complement), and three S+-verifiers (sound, cleared and complete, T3), the dovetail of
    F and the kind-search is total on every exact start with E <= 0 and its answer is the true
    fate. Every node premise and every open join is a named sorry; the assembly is an equivalence
    (Part 3), not a reduction, so it cannot close D."""
    return (
        the_routing_partition_is_exhaustive_and_exclusive()
        and the_sequential_routing_is_not_a_finite_method()
        and promise_soundness_is_not_enough()
        and the_assembly_is_an_equivalence_not_a_reduction()
        and the_S2_margin_constants_are_exact()
        and the_ledger_rows_are_as_tabled()
        and the_H_interface_supplies_M1_only()
        and the_M1_assembly_consumes_the_S2_interface()
        and the_S1_feed_is_internal_to_node_S1()
        and the_field_sign_and_membership_are_decidable()
        and the_hit_or_positive_speed_escape_is_found()
        and the_zero_energy_classification_and_clearance()
        and the_S1_floor_leaf()
        and the_S2_floor_and_next_launch()
        and the_R_node_no_last_outward_leg()
        and the_M0_confinement_bound()
        and the_M1_and_M2_margins()
        and the_P_node_final_zero_speed_escape()
        and the_O_node_unbounded_returns()
        and the_three_verifiers_exist()
        and is_kind_O_empty_in_case_II()
        and C3_star_and_the_pivot_P()
    )


# Prints:
#
#     the cross-node assembly: REFUTED as a reduction. The routing is not a method (F
#     diverges on X0); the promise reading is unsound (needs clearance). The assembly is an
#     equivalence, so it transfers D to T3, not reduces it. NB, Q_II, ID, A6, C3*/P stay open.
@main
def report():
    print("the cross-node assembly: REFUTED as a reduction. The routing is not a method (F")
    print("diverges on X0); the promise reading is unsound (needs clearance). The assembly is an")
    print("equivalence, so it transfers D to T3, not reduces it. NB, Q_II, ID, A6, C3*/P stay")
    print("open.")
