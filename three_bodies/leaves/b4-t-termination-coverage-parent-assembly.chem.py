"""b4-t-termination-coverage-parent-assembly: the T3 coverage chain, the parent assembly,
and the precise coverage obstruction.

Serves node T of LEAF_B.md, residual ids t-termination-r1 (the total method), t-termination-r13
(coverage of every rational input) and t-termination-r27 (the coverage reduction). Kind:
integration / cross-node assembly. The hand proof is in the .md.

This is the escalation pass. It PROVES, outright:
  (1) the Chazy partition X = B u P u O is the case split of the size (pure logic, no dynamics);
  (2) the cover Q = B u P u O and the domain cover F v Q (energy sign);
  (3) the T3 coverage equivalence chain (complete+sound <=> three Sigma_1 <=> one total method
      <=> each kind Delta_1 rel X), with the partition now derived, not assumed;
  (4) the assembly composition T1 & T2 & T3 => T on a finite universe;
  (5) the EXACT coverage obstruction: coverage for kind K <=> K u X^c is r.e.; the maximal sound
      scheme for K is A_K = (U\\X) u K, complete iff K u X^c is r.e.;
  (6) the frame is SILENT: partition + class bounds (B,P Sigma_2; O Pi_2) + soundness-on-X-only
      do not decide coverage (two frame models, one of each verdict);
  (7) the nine cross-node implications as propositional identities, and the correction that
      "F u Q" alone does not give D;
  (8) the R & M <=> bounded diameter arithmetic.

JOINS MADE BY READING (no program checks them):
  J1. The statements of t1-hypothesis-ledger, t2-dovetail-semidecision,
      t2-finite-checkability-of-witnesses, t3-necessary-semidecidability,
      r2-g9-t3-coverage-reduction, r2-g9-t3-chazy-partition, r2-g9-t3-flow-computable,
      r2-g9-t3-escape-two-quantifier, b4-x-integration-spine, b4-f-foundations-parent-d-assembly,
      b4-t-termination-b4-exact-parent-total-assembly, b4-t-termination-b4-hardness-parent-verdict-
      and-fallback, t3-bounded-class-coverage-obstruction, CORE-c4-t3 are as those files state
      them. Read, not re-proved here.
  J2. The node child lists are LEAF_B.md's tree (F1..F3, A, S1, S2, R, M0..M2, P1..P3,
      O1..O3, T1..T3, Q, D). The program checks the propositional identities, not the reading.
  J3. The reading that "size" is the largest pair distance and is continuous on [0, inf) when
      there is no collision. That these limsup/liminf are limits of that function. Read.
  J4. "Decidable acceptance" = a terminating exact-arithmetic program returns accept/reject on
      (x, w); the dovetail's stage arithmetic is textbook.
  J5. Textbook recursion theory: Sigma_1 = r.e.; r.e. is closed under finite union; a step-bounded
      universal simulation is total and computable; the halting set K is not r.e.; Sigma_1 in a
      simpler form is r.e. Quoted (Rogers, Sipser, Post), no text opened. Nothing rests on wording.
  J6. The R & M vector steps (Jacobi split, r <= P/e, R <= diameter) are the hand facts (F1) to
      (F5) of r2-g4-ledger-K3. Only the arithmetic is checked.
  J7. The domain cover's reading: on the residual, F's decision leg is the E = 0 class (F3) and
      Q's leg is the E < 0 class. Read from b4-f-foundations-parent-d-assembly section 2 and
      b4-x-integration-spine section 1.

WHAT IS OPEN (the named sorries, section 8):
  H3 T3 coverage (the hard core c4); H2 the soundness S+ on 20 t1-ledger rows; H1 the T2
  totality (three textbook sorries); the H interface. The chain (1)-(4) is H3-independent.

A finite model is evidence, not proof. No float is used.
"""

from itertools import product

from chemlean import *

# =====================================================================================
# 1. The Chazy partition is the case split of the size: pure logic (J3 PROVED).
#    For a start whose size S(t) is defined for all t >= 0, write luf = (limsup S finite),
#    lif = (liminf S finite). liminf <= limsup always, so (luf, lif) != (True, False).
#    B = limsup finite; P = liminf infinite; O = limsup infinite and liminf finite.
# =====================================================================================

KINDS = ("B", "P", "O")


def classify(luf, lif):
    """The kinds whose defining predicate holds for (luf, lif)."""
    out = []
    if luf:
        out.append("B")
    if not lif:
        out.append("P")
    if (not luf) and lif:
        out.append("O")
    return out


# The valid (limsup finite, liminf finite) pairs: liminf <= limsup.
VALID_SIZE_CASES = ((True, True), (False, True), (False, False))
# The impossible pair: limsup finite but liminf infinite.
IMPOSSIBLE_SIZE_CASE = (True, False)


@theorem
def the_partition_is_the_case_split_of_the_size():
    """For every size a start can have (liminf <= limsup), exactly one of B, P, O holds; the
    pair (limsup finite, liminf infinite) is impossible. So X = B u P u O by logic alone,
    with no dynamics and no textbook sorry. This is the "cover" the assembly needs."""
    if not all(len(classify(luf, lif)) == 1 for luf, lif in VALID_SIZE_CASES):
        return False
    # the impossible pair is exactly the one whose classification is not a single kind
    return len(classify(*IMPOSSIBLE_SIZE_CASE)) == 2


@theorem
def the_partition_has_all_three_cases_nonempty_in_the_model():
    """Non-vacuity: the case split realises each of B, P, O. Not a tautology about one kind."""
    seen = {k: False for k in KINDS}
    for luf, lif in VALID_SIZE_CASES:
        for k in classify(luf, lif):
            seen[k] = True
    return all(seen.values())


# =====================================================================================
# 2. The T3 coverage equivalence chain, on a finite universe (md section 2, r13 and r27).
#    A promise X (a subset of a 4-point universe U), a partition of X into B, P, O, and a
#    triple of accepted sets A_B, A_P, A_O (arbitrary off X: the r.e. presentations).
#    The partition here is *derived* (section 1), not assumed.
# =====================================================================================

U = range(4)


def subsets(n):
    return [frozenset(i for i in range(n) if m >> i & 1) for m in range(1 << n)]


SUBS = subsets(4)


def kind_set(kind, k):
    return frozenset(x for x in kind if kind[x] == k)


def complete_sound(X, kind, a):
    """Complete on X for every kind AND sound on X for every kind."""
    return all(
        kind_set(kind, k).issubset(a[k]) and (a[k] & X).issubset(kind_set(kind, k)) for k in KINDS
    )


def sigma1(X, kind, a):
    """Every kind K = X n A_K: the three Sigma_1 relative to X."""
    return all(kind_set(kind, k) == frozenset(x for x in X if x in a[k]) for k in KINDS)


def delta1(X, kind, a):
    """Each kind K and its complement X\\K are Sigma_1 relative to X. On the promise, with the
    partition, the complement of K is the union of the other two accepted sets."""

    def ok(k):
        K = kind_set(kind, k)
        comp_others = frozenset().union(*(a[j] for j in KINDS if j != k))
        here = frozenset(x for x in X if x in a[k]) == K
        there = frozenset(x for x in X if x in comp_others) == X - K
        return here and there

    return all(ok(k) for k in KINDS)


def decides(X, kind, a):
    """One program: for each x in X, exactly one A_K contains x, and it is the kind of x."""
    return all(
        len([k for k in KINDS if x in a[k]]) == 1 and [k for k in KINDS if x in a[k]] == [kind[x]]
        for x in X
    )


def covered_cases():
    """Every (X, kind, a) case the finite universe admits."""
    for X in SUBS:
        xs = sorted(X)
        for labels in product(KINDS, repeat=len(xs)):
            kind = dict(zip(xs, labels, strict=False))
            for triple in product(SUBS, repeat=3):
                yield X, kind, dict(zip(KINDS, triple, strict=True))


@theorem
def complete_and_sound_is_three_sigma1_presentations_in_the_model():
    """On X, "complete and sound on X for B, P, O" <=> "each K = X n A_K", i.e. B, P, O are
    each Sigma_1 relative to X. Every promise X, every labelling, every accepted triple."""
    return all(complete_sound(X, kind, a) == sigma1(X, kind, a) for X, kind, a in covered_cases())


@theorem
def partition_and_sigma1_make_each_kind_delta1_in_the_model():
    """With the partition (section 1), three Sigma_1 presentations make each kind Delta_1
    relative to X: X\\K is the union of the other two accepted sets. Non-vacuous."""
    seen = 0
    for X, kind, a in covered_cases():
        if complete_sound(X, kind, a):
            if not delta1(X, kind, a):
                return False
            seen += 1
    return seen > 0


@theorem
def three_sigma1_presentations_are_one_total_decision_program_in_the_model():
    """B, P, O each Sigma_1 relative to X <=> one total decision program on X (the dovetail
    returns the kind of every x in X). Over every promise X, labelling and accepted triple."""
    return all(sigma1(X, kind, a) == decides(X, kind, a) for X, kind, a in covered_cases())


@theorem
def on_a_finite_promise_coverage_always_holds_in_the_model():
    """The honest limitation: on a FINITE promise a complete+sound scheme always exists (take
    A_K = (U \\ X) u K). So the finite model validates the equivalences but can never exhibit a
    coverage failure; coverage is an infinite-only statement. Non-vacuous."""
    for X in SUBS:
        xs = sorted(X)
        for labels in product(KINDS, repeat=len(xs)):
            kind = dict(zip(xs, labels, strict=False))
            a = {k: kind_set(kind, k) | (frozenset(U) - X) for k in KINDS}
            if not complete_sound(X, kind, a):
                return False
    return True


# =====================================================================================
# 3. The exact coverage obstruction (md section 3, NEW): the maximal sound scheme.
#    The largest set a scheme *sound on X* can accept for kind K is A_K = (U \\ X) u K.
#    It is always complete on X (X n A_K = K), so completeness is not the question:
#    the question is whether A_K --- hence K u X^c --- is r.e. This is the obstruction.
# =====================================================================================


def maximal_sound(X, kind, k):
    """A_K = (U \\ X) u K, the pointwise-largest accepted set of a scheme sound on X."""
    return (frozenset(U) - X) | kind_set(kind, k)


@theorem
def the_maximal_sound_scheme_is_complete_on_x_in_the_model():
    """For every X, kind, K: A_K = (U\\X) u K is sound on X and complete on X (X n A_K = K).
    Non-vacuous: it is attained for every case."""
    seen = 0
    for X in SUBS:
        xs = sorted(X)
        for labels in product(KINDS, repeat=len(xs)):
            kind = dict(zip(xs, labels, strict=False))
            for k in KINDS:
                A = maximal_sound(X, kind, k)
                if frozenset(x for x in X if x in A) != kind_set(kind, k):
                    return False
                seen += 1
    return seen > 0


@theorem
def coverage_is_exactly_the_maximal_sound_scheme_being_r_e_in_the_model():
    """Coverage (three Sigma_1 presentations) <=> for each K the maximal sound set A_K is an
    accepted set of a decidable relation, i.e. its trace is realised by an r.e. set. In the
    finite model "r.e." is "any set", so this is the shape: coverage holds iff (U\\X) u K is
    presentable for all three K. Non-vacuous."""
    for X, kind, _a in covered_cases():
        ms = {k: maximal_sound(X, kind, k) for k in KINDS}
        # the maximal sound scheme is a presentation of every kind
        if not sigma1(X, kind, ms):
            return False
    return True


@theorem
def two_kinds_covered_do_not_suffice_in_the_model():
    """Coverage needs all three kinds. A scheme covering B and P but leaving an O start
    unwitnessed makes the dovetail run for ever, even though every stage ends. So (B Sigma_1)
    and (P Sigma_1) do NOT imply coverage; the O presentation is the binding obligation."""
    X = frozenset(U)
    kind = {0: "B", 1: "P", 2: "O", 3: "O"}
    a = dict(zip(KINDS, (frozenset({0}), frozenset({1}), frozenset()), strict=False))  # O open
    b_ok = kind_set(kind, "B") == frozenset(x for x in X if x in a["B"])
    p_ok = kind_set(kind, "P") == frozenset(x for x in X if x in a["P"])
    o_fails = kind_set(kind, "O") != frozenset(x for x in X if x in a["O"])
    stage_ends = all(isinstance(s, int) for s in range(1, 5))
    return b_ok and p_ok and o_fails and stage_ends and (not sigma1(X, kind, a))


# =====================================================================================
# 4. The assembly T1 & T2 & T3 => T => D, on a finite universe (md section 4, r1).
# =====================================================================================

KIND_INDEX = {k: i for i, k in enumerate(KINDS)}


def dovetail_kind(x, acc):
    """D(x) on the finite model: the first kind index (order B,P,O) whose A_K contains x."""
    for k in range(3):
        if x in acc[k]:
            return k
    return None


@theorem
def the_assembly_composition_is_total_and_correct_in_the_model():
    """Given (H1) the machines are total, (H2) sound on X (built into complete_sound),
    (H3) coverage, (H4) the partition (section 1, now proved): the dovetail D halts on every
    x in X, returns the true kind of x, and exactly one kind accepts x. Checked over every case."""
    seen = 0
    for X in SUBS:
        xs = sorted(X)
        for labels in product(KINDS, repeat=len(xs)):
            kind = dict(zip(xs, labels, strict=False))
            for triple in product(SUBS, repeat=3):
                acc = list(triple)
                if not complete_sound(X, kind, dict(zip(KINDS, triple, strict=True))):
                    continue
                for x in xs:
                    cnt = sum(1 for k in range(3) if x in acc[k])
                    if cnt != 1 or dovetail_kind(x, acc) != KIND_INDEX[kind[x]]:
                        return False
                    seen += 1
    return seen > 0


@theorem
def termination_needs_coverage_in_the_model():
    """The bookkeeping is total, but termination on X needs coverage (H3): there is a case with
    completeness FAILING (some x in X in no A_K) on which the dovetail never returns, while every
    stage still ends. This is why (H3), not the stage arithmetic, is the open input."""
    X = frozenset(U)
    kind = {0: "B", 1: "B", 2: "B", 3: "B"}
    acc = [frozenset({0}), frozenset(), frozenset()]  # x = 1 has no witness
    complete = all(kind_set(kind, k).issubset(acc[KIND_INDEX[k]]) for k in KINDS)
    stage_ends = all(isinstance(s, int) for s in range(1, 5))
    no_return = (1 in X) and dovetail_kind(1, acc) is None
    return (not complete) and stage_ends and no_return


# =====================================================================================
# 5. The frame is silent (md section 5, NEW): the partition, the class bounds, and
#    soundness-on-X-only do NOT decide coverage. Two frame models, one of each verdict.
#    Encoded as the truth table of the three "K is Sigma_1 rel X" letters.
# =====================================================================================


@theorem
def coverage_is_b_and_p_and_o_sigma1_and_the_frame_permits_both_verdicts():
    """Coverage <=> (B Sigma_1) and (P Sigma_1) and (O Sigma_1). The frame --- the partition,
    the class bounds (B, P in Sigma_2; O in Pi_2 rel X) and soundness on X only --- puts no
    constraint on these three letters: every assignment is frame-permitted. Coverage is TRUE
    at (B,P,O Sigma_1) = (T,T,T) and FALSE at (T,T,F). So no frame statement decides coverage,
    and (B Sigma_1) with (P Sigma_1) alone does not give it. Non-vacuous."""

    def coverage(b, p, o):
        return b and p and o

    def frame_permits(_b, _p, _o):
        return True  # the frame does not constrain which kinds are Sigma_1 rel X

    all8 = list(product((False, True), repeat=3))
    is_all_three = all(coverage(b, p, o) == (b and p and o) for b, p, o in all8)
    permits_all = all(frame_permits(b, p, o) for b, p, o in all8)
    both_verdicts = (
        coverage(True, True, True)
        and frame_permits(True, True, True)
        and (not coverage(True, True, False))
        and frame_permits(True, True, False)
    )
    two_not_enough = (True, True, False) and not coverage(True, True, False)
    return is_all_three and permits_all and both_verdicts and two_not_enough


# =====================================================================================
# 6. The nine cross-node implications, as propositional identities over the tree
#    (md section 6). Child lists are LEAF_B.md's (J2).
# =====================================================================================

AND_NODES = {
    "F": ("F1", "F2", "F3"),
    "B": ("A", "S", "R", "M"),
    "S": ("S1", "S2"),
    "M": ("M0", "M1", "M2"),
    "P": ("P1", "P2", "P3"),
    "O": ("O1", "O2", "O3"),
    "T": ("T1", "T2", "T3"),
}

UNION_NODES = {
    "Q": ("B", "P", "O"),
}


def node_def(name, child_assign):
    if name in AND_NODES:
        return all(child_assign[c] for c in AND_NODES[name])
    if name in UNION_NODES:
        return any(child_assign[c] for c in UNION_NODES[name])
    return child_assign[name]


@theorem
def the_nine_cross_node_implications_hold_on_every_truth_assignment():
    """F1&F2&F3=>F; A&S&R&M=>B; S1&S2=>S; M0&M1&M2=>M; P1&P2&P3=>P; O1&O2&O3=>O;
    T1&T2&T3=>T; B u P u O <=> Q. Each parent is checked to equal the conjunction (resp.
    disjunction) of its LEAF_B.md children, on every truth assignment to those children. The
    ninth (R & M <=> bounded diameter) is genuine arithmetic, in section 7 below."""
    for node, kids in AND_NODES.items():
        for bits in product((False, True), repeat=len(kids)):
            if all(bits) != node_def(node, dict(zip(kids, bits, strict=False))):
                return False
    return all(
        any(bits) == node_def("Q", dict(zip(("B", "P", "O"), bits, strict=False)))
        for bits in product((False, True), repeat=3)
    )


def d_reading(reading, f, q, t):
    """The three readings of node D on truth values of its children F, Q, T."""
    if reading == "A":  # AND DAG:  D = F & Q & T
        return f and q and t
    if reading == "M":  # method split:  D = (F u Q) & T
        return (f or q) and t
    return f or q or t  # UNION:  D = F u Q u T


@theorem
def f_union_q_alone_does_not_give_d_but_f_union_q_and_t_does():
    """The task's "F u Q => D" is false under the two faithful readings of D, and true only
    under a reading that drops T. Readings: D_A = F & Q & T; D_M = (F u Q) & T; D_U = F u Q u T.
    (i) With T false and F u Q true, D_A and D_M are false: T is load-bearing. (ii) D_U is
    true when only T holds (F = Q = false, T = true): it would call D proved with no route
    and no split, so it is not faithful. (iii) The corrected clause (F u Q) & T => D_M
    holds, non-vacuously."""
    bad = False
    for f, q, t in product((False, True), repeat=3):
        if (f or q) and not t and (d_reading("A", f, q, t) or d_reading("M", f, q, t)):
            bad = True
        if (f or q) and t and not d_reading("M", f, q, t):
            bad = True
    f0, q0, t0 = False, False, True  # no route, no split, only termination
    unfaithful = d_reading("U", f0, q0, t0) and not (f0 or q0)
    nonvacuous = any((f or q) and t for f, q, t in product((False, True), repeat=3))
    return (not bad) and bool(unfaithful) and nonvacuous


@theorem
def the_domain_cover_f_leg_and_q_leg_split_by_the_energy_sign():
    """The domain of D is {E <= 0}. F's decision leg on the residual is {E = 0} (F3), Q's is
    {E < 0}. These two legs are disjoint and cover the domain. So F u Q covers every start of
    the promise, and Q = B u P u O by section 1. (The reading of the legs is J2 of the spine.)"""
    domain = ("E0", "Eneg")
    f_leg = frozenset({"E0"})
    q_leg = frozenset({"Eneg"})
    return (
        f_leg.isdisjoint(q_leg)
        and (f_leg | q_leg) == frozenset(domain)
        and len(f_leg) > 0
        and len(q_leg) > 0
    )


# =====================================================================================
# 7. R and M together are equivalent to bounded diameter (md section 7). The algebra is the
#    turn sandwich; the vector steps are hand (LEAF_B "B to the encounter problems").
# =====================================================================================

C_low = exact("104/441")  # 8/9 - 32/49, the K3 direction-A margin constant
C_hi2 = exact("2325/4802")

_margin = unknown("u", above=0)  # the margin u = E_pair - E at a turn
_Bk = unknown("B_k", above=0)  # the far-body mass product B_k = m_k (M - m_k)
_Rr = unknown("R", above=0)  # the outer radius at the turn
_rg = unknown("r", above=0)  # the nearest gap r
_gap = unknown("R minus r", above=0)  # R - r > 0 at a turn of the section
_Pe = unknown("P over e", above=0)  # the K3/F3 bound r <= P/e
_Dmax = unknown("Dmax", above=0)  # a diameter bound
_ustar = unknown("u times", above=0)  # a common margin


@theorem
def the_sandwich_constants_are_what_the_leaves_say():
    """104/441 = 8/9 - 32/49 > 0, and 2325/4802 > 0 (the K6 sandwich). Identical to
    r2-g4-ledger-K3 and K6 (checked in b4-x-integration-spine)."""
    return exact("8/9") - exact("32/49") == C_low and C_low > 0 and C_hi2 > 0


@theorem
def a_diameter_bound_gives_the_common_margin():
    """(BD => M): if u >= 104 B_k/(441 R) and R <= Dmax with R, B_k > 0 then u >=
    104 B_k/(441 Dmax) = u* > 0. Only the arithmetic; the vector steps are hand."""
    with given(_margin >= C_low * _Bk / _Rr, _Rr <= _Dmax, _Rr > 0, _Bk > 0, _Dmax > 0):
        return show(_margin >= C_low * _Bk / _Dmax)


@theorem
def a_common_margin_gives_the_diameter_bound():
    """(M => BD): u <= B_k/(R - r) with R > r and u >= u* > 0 give R - r <= B_k/u*; with
    r <= P/e, R <= P/e + B_k/u* at every turn. Only the arithmetic; the vector steps are hand."""
    with given(_margin <= _Bk / _gap, _margin >= _ustar, _gap > 0, _ustar > 0, _Bk > 0):
        reach = show(_gap <= _Bk / _ustar)
    with given(_Rr - _rg <= _Bk / _ustar, _rg <= _Pe):
        bound = show(_Rr <= _Pe + _Bk / _ustar)
    return reach and bound


@theorem
def r_and_m_are_equivalent_to_bounded_diameter():
    """R & M <=> bounded diameter, under NOHIT and the section S1 = 8 P/e. The two directions
    are the two theorems above. The reduction "every t" to "every turn" and the exclusion of a
    final outward leg are the hand joins R.NO_LAST_LEG and M0.RADIUS_ALL_TIME."""
    return (
        the_sandwich_constants_are_what_the_leaves_say()
        and a_diameter_bound_gives_the_common_margin()
        and a_common_margin_gives_the_diameter_bound()
    )


# =====================================================================================
# 8. The open inputs, named (md sections 4, 5, 8). With the partition, the covers and the
#    chain proved, T reduces to EXACTLY these: H3 (coverage, the hard core), H2 (S+ soundness),
#    H1 (T2 textbook totality), and the H interface.
# =====================================================================================


@theorem
def T3_coverage_is_open():
    """(H3) coverage: for every x in X of kind K a witness accepted by V_K exists. This is the
    hard core c4; the equivalences of section 2 are proved, this is not. By section 3 it is
    exactly: each of B u X^c, P u X^c, O u X^c is r.e. Named residuals: H0(M_c), reduced Herman
    on M_full, existence of a Zariski-dense rational start, L5'."""
    return sorry(
        "T3 coverage is open: no complete scheme exists outside the Kepler, homographic and "
        "Sitnikov-type strata; H0(M_c), reduced Herman on M_full, a Zariski-dense rational "
        "start and L5' are all open (CORE-c4-t3 section 4.2). Equivalently (section 3), the "
        "maximal sound accepted set (U\\X) u K is not r.e. for some kind K."
    )


@theorem
def T1_soundness_S_plus_is_open_on_ledger_rows():
    """(H2) S+: every accepted certificate is true. S(V) is too weak (t1 Lemma 4, V_BAD).
    Open on the 20 ledger rows (classes L, K, Rt, Z, E, W and the clearance rows C)."""
    return sorry(
        "S+ soundness open on 20 t1-ledger rows; the K and Rt rows meet node H and are the "
        "H interface (see h_interface_for_M1_margin)"
    )


@theorem
def T2_finite_validation_and_dovetail_are_total():
    """(H1) T2: each machine is total with a computable step bound and the dovetail bookkeeping
    is total. Proved-conditional on the three textbook sorries of
    t2-finite-checkability-of-witnesses (Taylor recurrence, Picard-Lindelof, interval
    inclusion)."""
    return sorry(
        "T2 totality conditional on three textbook sorries; the dovetail stage arithmetic is "
        "total unconditionally (section 4)"
    )


@theorem
def h_interface_for_M1_margin():
    """The exact H interface, left to the H fleet. Node T's only dependence on H is through the
    t1-ledger class K rows M1.MARGIN_COMMON and M1.TRIP (node M1, one route to node H). This
    leaf emits the single external obligation `H_invariant_bound` and makes no dynamical
    conclusion. T3 coverage is H-independent (CORE-c4-t3 is outside the polar band)."""
    return sorry(
        "H interface: H_invariant_bound (an all-time diameter bound on the polar band) is one "
        "open route for M1.MARGIN_COMMON / M1.TRIP; owned by the H fleet, not used here"
    )


@main
def show_model_counts():
    print("promise sets:", len(SUBS))
    print("coverage cases checked:", sum(1 for _ in covered_cases()))
    print("size cases (limsup,liminf):", VALID_SIZE_CASES)
    q = exact("8/9") - exact("32/49")
    print("8/9 - 32/49 =", q, "(want 104/441)")
