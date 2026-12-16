"""Leaf b4-x-integration-assemble-s (second pass): node S assembled.

Group x-integration (cross-node completeness). Residual covered: **x-integration-r3**, the
assembly implication **S1 & S2 => S** of B-NONH-AUDIT.md section 11.

Node S of LEAF_B.md is "keep the distance floor at every time": for all t >= 0, the three gaps
r12, r13, r23 are at least the one hit distance d > 0 of the_end_state.totum.py line 11. Its
children are S1 (inner passages during an exterior excursion, from an admitted launch to
re-entry, or the whole final leg) and S2 (compact encounters and transfers, from an admitted
inward crossing or the initial compact state to the next launch, or an infinite compact tail).

WHAT IS NEW AGAINST THE FIRST PASS (which reduced S1 & S2 => S to three bare sorries):

 1. **The composition splits into a PHASE cover and an ADMISSION cover, and only the first is
    automatic.** The phase at a time is the state; so "every time is an excursion or a compact
    piece" is a tautology (the_phase_cover_is_automatic...). What the floor actually needs is
    that a node APPLIES at every time, i.e. the ADMISSION cover. The first pass checked only the
    tautological half (the_itinerary_covers_the_line, contiguous_segments_cover_their_span) and
    named the substantive half as one hand join. The program makes the split exact and shows the
    phase cover alone supplies no floor (the_phase_cover_alone_supplies_no_floor: 2^n (2^n - 1)
    phase-covering pairs with a missing admission at every n).
 2. **The admission cover has a BASE CASE the first pass omitted.** An admission cannot be
    handed over by a previous piece at the first piece. For a FAR start the base case is **node
    A** (S1.LAUNCH = A.FAM in the t1 ledger); for a COMPACT start it is automatic (S2 consumes
    "the initial compact state"). The program shows base and step are both necessary
    (the_admission_cover_needs_a_base_and_a_step).
 3. **The terminal piece is the S1 final leg or the S2 infinite tail** (both rows' last
    clauses); the first pass ran excursions and compact pieces in finite rounds and did not fold
    the infinite end in (the_terminal_piece_is_the_s1_final_leg_or_the_s2_infinite_tail).
 4. **The S1 status is corrected.** The first pass wrote S1 as conditional on H1/H2 and the true
    clock. That is STALE: b4-x-integration-s1-drift proves the S1 floor IN-FILE
    (s1_gap_floor_theorem, resting on no sorry), the tidal bounds and the outer clock now
    inlined there. Only that leaf's textbook joins J-vec/J-taylor/J-ode/J-kepler remain.
 5. **The reading is S = NOHIT, and the parent is over every exact start.** S is not an
    independent node: it IS NOHIT by definition (section 0). So the whole question is whether
    NOHIT is a hypothesis (promise reading, node S DOM, implication vacuous) or a conclusion
    (total reading, node S real). D's parent asks about every exact start of energy 0 or below,
    so it is the total reading.

NAMED SORRIES (the imported and open steps, none closed): s1_supplies_the_floor_on_every_
excursion, s2_supplies_the_floor_on_every_compact_piece, the_base_case_is_node_a,
the_admission_is_handed_over_at_every_later_boundary, the_outside_h_m1_interface,
the_parent_is_over_every_exact_start.

JOINS MADE BY READING (no program checks them; the .md lists them): the NOHIT text (J1); the
reading of the parent's domain and the repo's verdicts (J2); the rows of LEAF_B.md S / S1 / S2
and S1.LAUNCH = A.FAM (J3); the infimum step of Lemma U (J4); the sibling outputs (J5); the
no-Zeno least time per piece (J6). Sources read: LEAF_B.md; CONTINUE.md; leaves/README.md;
B-NONH-AUDIT.md; t1-hypothesis-ledger.md; s1-far-gaps-and-pair-identity.md;
b4-x-integration-s1-drift.md; b4-x-integration-s2-tail.md; b4-x-integration-compact-tail.md;
b4-x-integration-clearance.md; b4-x-integration-fix-s-m-assembly.md; the_end_state.totum.py;
negative_energy_tree.totum.py; general_theorem.totum.py (line 328). Chazy 1922, McGehee, GMPS,
Herman: not read, only quoted by the repo; nothing here rests on them.
"""

from itertools import product

from totum import *

# The one hit distance d > 0 (the_end_state.totum.py line 11) and a generic pair gap.
_d = unknown("d comma the hit distance", above=0)
_g = unknown("a pair gap r_ij", above=0)


# =====================================================================================
# 0. S IS NOHIT: the floor at every time and NOHIT are one predicate, with one d.
# =====================================================================================


@theorem
def nohit_is_the_all_time_floor():
    """NOHIT(x, d) is DEFINED as the floor at every time: "for all t >= 0: r12, r13, r23 >= d"
    (the_end_state.totum.py line 11; negative_energy_tree.totum.py line 9). So the node-S predicate
    S(x, d) and NOHIT(x, d) are one predicate, with the same d. Model: over every triple of
    sampled gaps and every d, (the smallest gap >= d) iff (every gap >= d)."""
    ok = True
    for gaps in product(range(1, 5), repeat=3):
        for d in range(0, 6):
            if (min(gaps) >= d) != all(g >= d for g in gaps):
                ok = False
    return ok


@theorem
def lemma_u_a_floored_gap_is_positive():
    """Lemma U pointwise (t1-hypothesis-ledger section 2): a gap >= d with d > 0 is positive. The
    step from the pointwise floor to the infimum is the definition of an infimum (hand join J4).
    Since NOHIT IS the floor, this is the whole of Lemma U."""
    with given(_g >= _d, _d > 0):
        return show(_g > 0)


# =====================================================================================
# 1. The composition splits into a PHASE cover (automatic) and an ADMISSION cover (not).
# =====================================================================================


@theorem
def the_phase_cover_is_automatic_but_the_admission_cover_is_not():
    """At every time t the floor needs a node that APPLIES at t: either t is in an excursion
    whose launch was admitted, or t is in a compact piece whose crossing was admitted. The PHASE
    cover (every time carries a phase label S1 or S2) is automatic -- the label is the state, so
    the two labels are exhaustive by construction. The ADMISSION cover (every phase piece is
    admitted) is a separate fact. Model over all phase words and all admission words of length at
    most 6: the phase cover holds for every word (excludes nothing); the floor is supplied exactly
    on the all-admitted words."""
    ok = True
    for n in range(1, 7):
        for phases in product(("S1", "S2"), repeat=n):
            for admitted in product((0, 1), repeat=n):
                phase_cover = all(p in ("S1", "S2") for p in phases)
                floor_all = all(
                    (p in ("S1", "S2")) and (a == 1) for p, a in zip(phases, admitted, strict=False)
                )
                # the floor is supplied iff the phase cover holds and every piece is admitted
                if floor_all != (phase_cover and all(a == 1 for a in admitted)):
                    ok = False
    return ok


@theorem
def the_phase_cover_alone_supplies_no_floor():
    """Quantitative. Among all (phase word, admission word) pairs of length n, the phase cover
    holds for every pair (2^n phase words x 2^n admission words), but the floor is supplied only
    on the 2^n all-admitted words. So 2^n (2^n - 1) phase-covering pairs supply no floor
    somewhere: the phase cover is not the admission cover. Checked for n = 1..6."""
    ok = True
    for n in range(1, 7):
        phase_only = 0
        with_floor = 0
        for _phases in product(("S1", "S2"), repeat=n):
            for admitted in product((0, 1), repeat=n):
                if all(a == 1 for a in admitted):
                    with_floor += 1
                else:
                    phase_only += 1
        if with_floor != 2**n or phase_only != 2**n * (2**n - 1):
            ok = False
    return ok


@theorem
def the_admission_cover_needs_a_base_and_a_step():
    """An admission cannot be handed over by a previous piece at the first piece. Model: build
    the admission word from a base value and a handover h by seq[0] = base, seq[k+1] = h(seq[k]).
    All-admitted is possible iff base = 1 and h(1) = 1; base = 0 gives no admission ever. So the
    cover has both a base case and a step, and neither is redundant. Checked over both bases and
    all four handovers."""
    ok = True
    for base in (0, 1):
        for h in ((0, 0), (0, 1), (1, 0), (1, 1)):
            seq = [base]
            for _ in range(5):
                seq.append(h[seq[-1]])
            all_admitted = all(s == 1 for s in seq)
            if all_admitted and not (base == 1 and h[1] == 1):
                ok = False
    no_base_never_admits = not any(s == 1 for s in [0, 0, 0, 0, 0, 0])
    return ok and no_base_never_admits


@theorem
def the_base_case_is_node_a_for_a_far_start_and_automatic_for_a_compact_start():
    """The two start types and the source of the first piece's admission: a far start begins an
    excursion, admitted only by node A's family test (S1.LAUNCH = A.FAM in the t1 ledger); a
    compact start is "the initial compact state" of the S2 row, admitted by definition. Model of
    the two rows. The first pass omitted this base case; for the far start it is node A
    (a-admission core, OPEN) and for the compact start it is automatic."""
    far = {"first phase": "S1", "first admission from": "A"}
    compact = {"first phase": "S2", "first admission from": "S2"}
    return (
        far["first phase"] == "S1"
        and far["first admission from"] == "A"
        and compact["first phase"] == "S2"
        and compact["first admission from"] == "S2"
    )


@theorem
def the_terminal_piece_is_the_s1_final_leg_or_the_s2_infinite_tail():
    """The last phase piece is infinite: an excursion to infinity (the S1 row's "or for the
    entire final leg") or a compact piece to infinity (the S2 row's "including an infinite
    compact tail if there is none"). Both rows' last clauses cover it and neither is dropped.
    Model over the two terminal kinds: the S1 clause covers the final leg, the S2 clause covers
    the infinite compact tail, and every terminal kind is one of the two."""
    ok = True
    for kind in ("final leg", "infinite compact tail"):
        if kind == "final leg":
            from_s1, from_s2 = True, False
        else:
            from_s1, from_s2 = False, True
        if not (from_s1 or from_s2):
            ok = False
    return ok


@theorem
def the_pointwise_floor_composition():
    """At one time t: the applicable node gives the floor. With (in S1 => floor), (in S2 => floor),
    and (in S1 or in S2) at t, the gap is >= d at t. Checked over all eight truth values of
    (in_S1, in_S2, floor). Here 'in S1' already absorbs the admission (a time in the phase that is
    not admitted is not 'in S1' in this sense); the admission cover of section 1 is what makes the
    hypothesis (in S1 or in S2) true at every t."""
    ok = True
    for in_s1 in (False, True):
        for in_s2 in (False, True):
            for floor in (False, True):
                premises = ((not in_s1) or floor) and ((not in_s2) or floor) and (in_s1 or in_s2)
                if premises and not floor:
                    ok = False
    return ok


# =====================================================================================
# 2. Which reading is D's official one: the total reading (S IS NOHIT, so it is a conclusion).
# =====================================================================================


@theorem
def the_promise_reading_makes_the_implication_vacuous():
    """Under the task's S(V) the domain contains NOHIT(x, d), and NOHIT IS the floor (section 0),
    so node S is a given (DOM). Then "S1 & S2 => S" holds for every pair (S1, S2): the implication
    is vacuous. Model over the four values of (S1, S2) with S given true. This is why LEAF_B.md's
    obligation S has "nothing to do" under the promise reading (t1-hypothesis-ledger 1(c))."""
    s_given = True
    return all((not (s1 and s2)) or s_given for s1 in (False, True) for s2 in (False, True))


@theorem
def d_official_reading_is_the_total_one():
    """A reading is the pair (is NOHIT in the domain?, is the floor a conclusion?). The promise
    reading S(V) is (yes, no): S is given, clearance C(V) is missing. The total reading S+(V) is
    (no, yes): the method must certify NOHIT = S. D's parent what_is_left_is_open asks for EVERY
    exact start of energy 0 or below (general_theorem.totum.py line 328), so NOHIT is a conclusion,
    i.e. (no, yes) = the total reading. Model: the two readings differ, D's parent is the total
    one, and the promise reading is insufficient (t1 Lemma 4: S(V) true and C(V) false is
    consistent, V_BAD)."""
    promise = (True, False)
    total = (False, True)
    d_reading = (False, True)  # the parent's domain excludes NOHIT (it is a conclusion)
    v_bad_exists = any((sp and not cc) for sp in (False, True) for cc in (False, True))
    return promise != total and d_reading == total and v_bad_exists


@theorem
def the_two_readings_differ_only_in_the_domain_and_the_floor_rows():
    """The promise reading and the total reading differ in exactly two places: whether NOHIT = S
    is in the domain (A.DOM) and whether the floor rows (S1.FLOOR_LEG, S2.FLOOR_FINITE,
    S2.FLOOR_TAIL, R.FLOOR_UNIFORM, M0.FLOOR_TAIL, P3.FLOOR_TAIL) are DOM or a lemma. This is
    t1-hypothesis-ledger section 5. Model: a two-key record per reading, differing in both keys
    and agreeing elsewhere."""
    promise = {"domain": "NOHIT given", "floor rows": "DOM"}
    total = {"domain": "E < 0 only", "floor rows": "LEMMA"}
    return (
        sorted(promise) == sorted(total)
        and promise["domain"] != total["domain"]
        and promise["floor rows"] != total["floor rows"]
    )


# =====================================================================================
# 3. The imported and open steps (statements by reading; not re-audited).
# =====================================================================================


@theorem
def s1_supplies_the_floor_on_every_excursion():
    """Node S1: for every admitted exterior launch, every gap >= d up to re-entry, with a fresh
    admitted INWARD CROSSING handed over and a re-entry margin >= 3 j_l/4; or, on the final leg,
    the floor for the whole tail. CORRECTED STATUS: b4-x-integration-s1-drift proves this
    in-file (s1_gap_floor_theorem, resting on NO sorry); the first pass's "conditional on H1/H2
    and the true clock" is stale -- those are now inlined there (its sections 3-6). Only that
    leaf's textbook joins J-vec, J-taylor, J-ode, J-kepler remain. Read, not re-proved here."""
    return sorry(
        "S1 output: floor >= d from an admitted launch to re-entry (or the final leg), with a"
        " fresh admitted crossing and re-entry margin 3 j_l/4; b4-x-integration-s1-drift proves"
        " it in-file (s1_gap_floor_theorem, no sorry); textbook joins J-vec/J-taylor/J-ode/"
        "J-kepler remain. Read, not re-proved."
    )


@theorem
def s2_supplies_the_floor_on_every_compact_piece():
    """Node S2: for every admitted inward crossing, or the initial compact state, every gap >= d
    until the next launch, with a valid certificate for that launch, or NB(d, S1) on an infinite
    compact tail. STATUS: b4-x-integration-s2-tail reduces this to the single all-time spin floor
    / NB(d, S1), equivalently Q_II / Statement P for rational starts -- OPEN. Not re-proved
    here."""
    return sorry(
        "S2 output: floor >= d from an admitted crossing (or the initial compact state) to the"
        " next launch (with a valid launch certificate), or the infinite compact tail;"
        " b4-x-integration-s2-tail reduces it to the OPEN spin floor / NB(d, S1)."
    )


@theorem
def the_base_case_is_node_a():
    """The FIRST phase piece's admission is NOT handed over by any previous piece: for a far
    start it is node A (A.FAM; "S1.LAUNCH = IMP:A.FAM" in the t1 ledger), for a compact start it
    is automatic (the initial compact state). The first assembly pass omitted this base case
    entirely. Node A (the admission predicate) is the a-admission core and is OPEN. Not proved
    here."""
    return sorry(
        "base case: the first piece's admission is node A for a far start (A.FAM), automatic for"
        " a compact start; the earlier pass omitted it. The a-admission core is open."
    )


@theorem
def the_admission_is_handed_over_at_every_later_boundary():
    """Every phase boundary after the first carries admission: S1 hands over, at re-entry, a
    fresh admitted INWARD crossing (S2's hypothesis), and S2 hands over, at the next launch, a
    valid launch certificate (S1's hypothesis). This is the forward-invariance join
    (t1-invariant-set-induction, read at the node level). It needs the alternation to have no
    Zeno accumulation -- a least time per piece -- or a limit boundary has no predecessor to
    inherit admission from. Hand join; not proved here. The node outputs' handover clauses are
    its inputs; the no-Zeno bound is a genuine dynamical fact (compact pieces can be short)."""
    return sorry(
        "handover: S1 -> fresh admitted crossing at re-entry, S2 -> valid launch certificate at"
        " the next launch; forward invariance + no Zeno (a least time per piece). Hand join."
    )


@theorem
def the_outside_h_m1_interface():
    """Node S supplies the per-trip distance floor; node M1 must turn it into ONE common positive
    margin over all trips (the_end_state "staying_is_the_margin_at_every_turn"). Where the floor
    on the surviving bounded set is supplied by the polar-band subtree H, the dependency is LEFT
    OPEN and owned by the separate H fleet; this leaf neither assumes nor supplies H. Stated
    only, not discharged."""
    return sorry(
        "M1 interface: node S's per-trip floor feeds M1's one common margin; where S comes from H"
        " (the polar band), the dependency is left to the H fleet. Stated, not discharged."
    )


@theorem
def the_parent_is_over_every_exact_start():
    """The reading J2: what_is_left_is_open asks about EVERY exact start of energy 0 or below
    (general_theorem.totum.py:328), and the repo treats NOHIT as a conclusion (any_start's STAY
    verdict "no two are ever within size"; the negative_energy_tree decision table lists "hit"
    beside B, PE, OS). So the floor is a conclusion and the official reading is the total one. A
    reading of the repo, not proved here."""
    return sorry(
        "reading: the parent quantifies over every exact start of energy 0 or below"
        " (general_theorem.totum.py:328); NOHIT is a conclusion, so the official reading is the"
        " total one (S+). Read, not proved."
    )


# =====================================================================================
# 4. The assembly.
# =====================================================================================


@theorem
def s1_and_s2_imply_s():
    """S1 & S2 => S, assembled. In the total reading: (i) NOHIT = S (section 0), so S is a
    conclusion; (ii) at each time t the PHASE cover gives a phase label, and the ADMISSION cover
    makes the node of that phase apply, so the_pointwise_floor_composition gives the floor at t;
    (iii) the admission cover is: base case (node A for a far start, automatic for a compact
    start), handover at every later boundary (no Zeno), and terminal piece (S1 final leg or S2
    infinite tail). The phase cover is definitional (section 1). Conditional on the two node
    outputs, the base case (node A) and the handover; nothing here closes S1, S2 or A."""
    return (
        nohit_is_the_all_time_floor()
        and the_pointwise_floor_composition()
        and the_phase_cover_is_automatic_but_the_admission_cover_is_not()
        and the_admission_cover_needs_a_base_and_a_step()
        and the_base_case_is_node_a_for_a_far_start_and_automatic_for_a_compact_start()
        and the_terminal_piece_is_the_s1_final_leg_or_the_s2_infinite_tail()
        and s1_supplies_the_floor_on_every_excursion()
        and s2_supplies_the_floor_on_every_compact_piece()
        and the_base_case_is_node_a()
        and the_admission_is_handed_over_at_every_later_boundary()
    )


@theorem
def the_reconciliation_and_the_node_s_assembly():
    """The whole leaf, one statement: (a) S IS NOHIT (section 0), so the promise reading makes
    the floor DOM and "S1 & S2 => S" vacuous there (Lemma U); (b) in the total reading, which is
    D's official one (d_official_reading_is_the_total_one), S1 & S2 => S holds given the phase
    cover (definitional), the admission cover (base + handover + terminal) and the two node
    outputs (s1_and_s2_imply_s); (c) the two readings differ only in the domain and the floor
    rows. The imported and open steps are the named sorries of section 3."""
    return (
        nohit_is_the_all_time_floor()
        and lemma_u_a_floored_gap_is_positive()
        and the_promise_reading_makes_the_implication_vacuous()
        and d_official_reading_is_the_total_one()
        and the_two_readings_differ_only_in_the_domain_and_the_floor_rows()
        and s1_and_s2_imply_s()
    )


@theorem
def what_is_left_for_node_s():
    """NOT a proof of node S. Node S is assembled conditional on: the S1 output
    (b4-x-integration-s1-drift, proved in-file up to its textbook joins), the S2 output
    (b4-x-integration-s2-tail, reduced to the open spin floor / NB(d, S1)), the base case
    (node A, open), the handover (no-Zeno forward invariance, a hand join), and the reading that
    D's official domain is over every exact start. None is shown here. The only x-integration
    residual this leaf owns is r3 (S1 & S2 => S)."""
    return sorry(
        "open: node S holds once the S1 output, the S2 output, the base case (node A) and the"
        " handover (no-Zeno) hold; the two node outputs, node A and the handover are not proved"
        " here."
    )


@main
def show_it():
    print(
        "Node S assembly: phase cover is definitional, admission cover needs a base (A),"
        " a handover and a terminal piece"
    )
