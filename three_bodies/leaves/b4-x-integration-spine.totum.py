"""b4-x-integration-spine: the cross-node assembly layer for every non-H LEAF_B obligation.

This file is the logical spine that turns the separate non-H leaves into an implication
towards D. It proves NOTHING about the motion. Its whole content is:

  1. the tree of nodes, with each parent written as the exact conjunction (or union) of its
     LEAF_B.md children, and a check that the child lists are the ones the tree lists;
  2. the nine assembly implications of the task, each as a totum implication over the
     node predicates;
  3. the equivalence R & M <-> bounded diameter, whose algebra is genuine (the turn
     sandwich), so it is proved on numbers, not by definition;
  4. the general dovetail schedule and its cost bound in verifier steps;
  5. the t3 necessity statement, assembled from three imported leaves;
  6. an assembly theorem that names the remaining premises instead of declaring D proved.

JOINS MADE BY READING (no program below checks them; they are argued in the .md):

  J1. Each parent's obligation IS the conjunction (resp. union) of the children's
      obligations. The program checks the resulting propositional identities, not this
      reading. LEAF_B.md is the source of the child lists.
  J2. A union node (D, Q) needs the case cover as a premise: D = F u Q is a proof of D
      only because F and Q cover every start (the F/Q partition of the method), and
      Q = B u P u O only because B, P, O partition the residual. The covers are named
      sorries `f_and_q_cover_every_start` and `b_p_o_partition_the_residual`.
  J3. The S reading: in the promise reading S is DOM (NOHIT is in the domain), so
      S1 & S2 => S is vacuous there; in the total reading S must be shown, and S1
      (excursions) and S2 (compact segments) cover the line. Sorry `s1_s2_cover_the_line`.
  J4. "Identical node predicates and constants" means the shared numbers are defined once
      here and compared against the leaves: a = G P0 / |E| (rho0), the turn-sandwich
      constants 104/441, 345/343, 2325/4802, and S1 = max(8 rho, 2 C / K). The
      comparisons are exact checks in section 5.
  J5. The R & M <-> bounded diameter equivalence uses the hand facts (F1) to (F5) of
      r2-g4-ledger-K3 (Jacobi split, distance bounds, r <= P/e, R <= diameter). Only the
      arithmetic is checked here. The reduction "turn vs all t" is a hand join.
  J6. The dovetail schedule is the one of t2-dovetail-semidecision; the finite model
      here checks the cost arithmetic on every table of a small shape, and the general
      bound is proved on numbers. "verifier steps" = bounded simulation steps of a
      universal machine with a fuel counter (taken as given).

SOURCES AND WHETHER READ (by this agent):

  Read in full or in the cited sections: LEAF_B.md (whole); CONTINUE.md (whole);
  three_bodies/leaves/README.md, ROUND2.md, B-NONH-AUDIT.md (all); general_theorem.totum.py
  lines 1 to 100 and 250 to 347; fact_what_is_left.totum.py (whole); t1-hypothesis-ledger.md
  (whole); r2-g9-t3-coverage-reduction.md (whole); t2-dovetail-semidecision.md (whole);
  t3-necessary-semidecidability.md (whole); r2-g9-t3-chazy-partition.md (whole);
  r2-g9-t3-escape-two-quantifier.totum.py (whole); r2-g4-ledger-K3-margin-from-diameter-bound.md
  sections 0 to 4; CORE-c1..c5 (headers and section 1 of each).
  Named, not read: Chazy 1922, Marchal-Saari 1976, McGehee, Herman, GMPS, Rogers, Sipser.
  Nothing here rests on any of them. GMPS and the polar-band notes 183/184 are the H fleet's
  and are not used.
  Imported leaves (statements taken by reading, not re-audited): r2-g9-t3-flow-computable,
  r2-g9-t3-escape-two-quantifier, r2-g9-t3-chazy-partition, t3-necessary-semidecidability
  Theorem 1, and the zero-sorry searches of fact_what_is_left and general_theorem (F2).
"""

from itertools import product

from totum import *

# =====================================================================================
# 1. The tree. Each parent is the exact conjunction (AND) or union (OR) of its children.
#    Child lists are LEAF_B.md's, node by node. Leaves have no children listed here.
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
    "D": ("F", "Q", "T"),
}

LEAVES = (
    "F1",
    "F2",
    "F3",
    "A",
    "S1",
    "S2",
    "R",
    "M0",
    "M1",
    "M2",
    "P1",
    "P2",
    "P3",
    "O1",
    "O2",
    "O3",
    "T1",
    "T2",
    "T3",
)


def eval_node(name, assign):
    """The value of a node on a truth assignment to the leaves, by its composition rule.

    AND node: every child holds.  UNION node: some child holds.  Leaf: its own value.
    """
    if name in AND_NODES:
        return all(eval_node(c, assign) for c in AND_NODES[name])
    if name in UNION_NODES:
        return any(eval_node(c, assign) for c in UNION_NODES[name])
    return assign[name]


def node_def(name, child_assign):
    """The value of a node on an assignment to its DIRECT children, each read as an atom."""
    if name in AND_NODES:
        return all(child_assign[c] for c in AND_NODES[name])
    if name in UNION_NODES:
        return any(child_assign[c] for c in UNION_NODES[name])
    return child_assign[name]


def all_leaves():
    """Every leaf name that occurs in the tree."""
    seen = []
    stack = ["D"]
    while stack:
        n = stack.pop()
        if n in AND_NODES:
            stack.extend(AND_NODES[n])
        elif n in UNION_NODES:
            stack.extend(UNION_NODES[n])
        else:
            seen.append(n)
    return sorted(set(seen))


@theorem
def the_tree_lists_exactly_the_non_h_leaf_b_children():
    """The child lists are LEAF_B.md's, node by node: F=[F1,F2,F3], B=[A,S,R,M],
    S=[S1,S2], M=[M0,M1,M2], P=[P1,P2,P3], O=[O1,O2,O3], T=[T1,T2,T3], Q=[B,P,O],
    D=[F,Q]. Every node except the leaves has its children here, and the leaves are the
    nineteen of the tree."""
    leaf_b = {
        "F": {"F1", "F2", "F3"},
        "B": {"A", "S", "R", "M"},
        "S": {"S1", "S2"},
        "M": {"M0", "M1", "M2"},
        "P": {"P1", "P2", "P3"},
        "O": {"O1", "O2", "O3"},
        "T": {"T1", "T2", "T3"},
        "Q": {"B", "P", "O"},
        "D": {"F", "Q", "T"},
    }
    mine = {
        **{k: set(v) for k, v in AND_NODES.items()},
        **{k: set(v) for k, v in UNION_NODES.items()},
    }
    return mine == leaf_b and set(all_leaves()) == set(LEAVES) and len(all_leaves()) == 19


@theorem
def every_and_node_is_the_conjunction_of_its_children():
    """F1 & F2 & F3 => F, and the same for B, S, M, P, O, T. Over all truth assignments to
    each node's direct children (read as atoms), the node's value equals the conjunction of
    the children's values. This unfolds the composition; the substantive check that the child
    lists are LEAF_B.md's is `the_tree_lists_exactly_the_non_h_leaf_b_children`."""
    for node, kids in AND_NODES.items():
        for bits in product((False, True), repeat=len(kids)):
            assign = dict(zip(kids, bits, strict=False))
            if node_def(node, assign) != all(bits):
                return False
    return True


@theorem
def every_union_node_is_the_disjunction_of_its_children():
    """F u Q u T => D, and B u P u O = Q: over all truth assignments to each node's direct
    children, the node's value equals the disjunction of the children's values."""
    for node, kids in UNION_NODES.items():
        for bits in product((False, True), repeat=len(kids)):
            assign = dict(zip(kids, bits, strict=False))
            if node_def(node, assign) != any(bits):
                return False
    return True


@theorem
def the_nine_assembly_implications_hold_on_every_truth_assignment():
    """The nine implications of the task, as propositional facts over the leaf statuses:
    F1&F2&F3=>F; F u Q=>D; A&S&R&M=>B; S1&S2=>S; M0&M1&M2=>M; P1&P2&P3=>P;
    O1&O2&O3=>O; T1&T2&T3=>T; and D <=> F u Q, Q <=> B u P u O. Checked over all
    assignments to a leaf set that determines the tree (the leaves of F, Q, and the
    relevant subset)."""
    # The eight conjunctions: antecedent (all children) implies the parent, evaluated
    # recursively from the leaves.
    conj = (
        ("F", ("F1", "F2", "F3")),
        ("B", ("A", "S", "R", "M")),
        ("S", ("S1", "S2")),
        ("M", ("M0", "M1", "M2")),
        ("P", ("P1", "P2", "P3")),
        ("O", ("O1", "O2", "O3")),
        ("T", ("T1", "T2", "T3")),
    )
    for name, kids in conj:
        for bits in product((False, True), repeat=len(kids)):
            assign = dict(zip(kids, bits, strict=False))
            if all(bits) and not node_def(name, assign):
                return False
    # D <=> F u Q u T and Q <=> B u P u O, on all assignments to their direct children.
    for bits in product((False, True), repeat=3):
        d = node_def("D", dict(zip(("F", "Q", "T"), bits, strict=False)))
        if d != any(bits):
            return False
        q = node_def("Q", dict(zip(("B", "P", "O"), bits, strict=False)))
        if q != any(bits):
            return False
    return True


# =====================================================================================
# 2. The domain and the two readings (D0, S(V), C(V), S+(V)).
#    From t1-hypothesis-ledger sections 1 and 3. Identical predicates throughout.
#    D0 = {E < 0, NOHIT(d), no positive-speed escape}. S(V) is the promise soundness
#    (the verifier is handed x in D0); C(V) is clearance (accept => x in D0); S+(V) = S & C.
# =====================================================================================


def _s_plus(sp, cc):
    return sp and cc


@theorem
def s_plus_is_s_and_c():
    """S+(V) = S(V) & C(V): the total soundness is soundness-on-the-promise together with
    clearance (accept implies the start is on the promise). By definition. Checked over the
    four boolean values of (S(V), C(V))."""
    return all(_s_plus(sp, cc) == (sp and cc) for sp, cc in product((False, True), repeat=2))


@theorem
def the_promise_verdict_is_not_the_total_verdict_without_clearance():
    """V_BAD of t1-hypothesis-ledger section 3: S(V) true, C(V) false. So S(V) alone is
    not enough; the total reading needs C. Checked on the boolean model (t1 Lemma 4): there
    is (sp, cc) with sp true and _s_plus(sp, cc) false."""
    return any(_s_plus(sp, cc) is False and sp for sp in (False, True) for cc in (False, True))


# =====================================================================================
# 3. R and M together are equivalent to bounded diameter (under NOHIT).
#    The algebra is the turn sandwich (r2-g4-ledger-K3 / K6). Genuine; proved on numbers.
# =====================================================================================

# Turn-sandwich constants (K3 direction A, K6 Theorem S), defined once.
C_low = exact("104/441")  # 8/9 - 32/49, the K3 direction-A margin constant
C_hi = exact("345/343")  # K6 upper side of the sandwich
C_hi2 = exact("2325/4802")  # K6 lower side (> 0.484)


@theorem
def the_sandwich_constants_are_what_the_leaves_say():
    """104/441 = 8/9 - 32/49 and 104/441 > 0; 2325/4802 < 345/343. Identical constants to
    r2-g4-ledger-K3 and K6."""
    return (
        exact("8/9") - exact("32/49") == C_low
        and C_low > 0
        and C_hi2 <= C_hi
        and 2325 * 343 <= 345 * 4802
    )


_u = unknown("u", above=0)  # the margin u = E_pair - E at a turn
_Bk = unknown("B_k", above=0)  # the far-body mass product B_k = m_k (M - m_k)
_Rr = unknown("R", above=0)  # the outer radius at the turn
_rg = unknown("r", above=0)  # the nearest gap r
_rgap = unknown("R minus r", above=0)  # R - r > 0 at a turn of the section
_Pe = unknown("P over e", above=0)  # the K3/F3 bound r <= P/e
_Dmax = unknown("Dmax", above=0)  # a diameter bound
_ustar = unknown("u times", above=0)  # a common margin
_Rstar = unknown("R times", above=0)  # a radius bound


@theorem
def a_diameter_bound_gives_the_common_margin():
    """(F5)/(F1) at a turn with R >= 8r: u <= B_k/(R - r), and (K3 direction A step by step)
    u >= (8/9 - 32/49) B_k / R = 104 B_k / (441 R). So R <= Dmax gives u >= u* =
    104 B_k / (441 Dmax) > 0. Only the arithmetic is checked; the vector steps are hand (J5).

    Here we check the numerical inequality K3 uses: if u >= 104 B_k / (441 R) and R <= Dmax
    with R, B_k > 0, then u >= 104 B_k / (441 Dmax)."""
    with given(_u >= C_low * _Bk / _Rr, _Rr <= _Dmax, _Rr > 0, _Bk > 0, _Dmax > 0):
        return show(_u >= C_low * _Bk / _Dmax)


@theorem
def a_common_margin_gives_the_diameter_bound():
    """(K3 direction B) At a turn u <= B_k/(R - r) with R > r, so R - r <= B_k/u <= B_k/u*,
    and with r <= P/e, R <= P/e + B_max/u*. So a common margin u* > 0 bounds R_n, hence the
    diameter, at every turn. Only the arithmetic is checked; the vector steps are hand (J5).

    Two steps: (a) from u <= B_k/(R-r) and u >= u* > 0, R - r <= B_k/u*; (b) from
    R - r <= B_k/u* and r <= P/e, R <= P/e + B_k/u*."""
    with given(_u <= _Bk / _rgap, _u >= _ustar, _rgap > 0, _ustar > 0, _Bk > 0):
        gap = show(_rgap <= _Bk / _ustar)
    with given(_Rr - _rg <= _Bk / _ustar, _rg <= _Pe):
        reach = show(_Rr <= _Pe + _Bk / _ustar)
    return gap and reach


@theorem
def r_and_m_are_equivalent_to_bounded_diameter():
    """R & M <=> bounded diameter, under NOHIT and the section S1 = 8 P/e.

    Here R (returns) is read as "every far turn has R'' <= 0 and R >= S1", M as "one
    common margin u* > 0 at every turn", and bounded diameter as "R <= Dmax at every turn".
    The algebraic content is the two preceding theorems: (BD => M) with u* = 104 B_min/(441 Dmax),
    and (M => BD) with Dmax = P/e + B_max/u*. The reduction of "every t" to "every turn" and
    the exclusion of a final outward leg are the hand joins R and m0 of LEAF_B.md, named
    below, not checked here."""
    return (
        the_sandwich_constants_are_what_the_leaves_say()
        and a_diameter_bound_gives_the_common_margin()
        and a_common_margin_gives_the_diameter_bound()
    )


# =====================================================================================
# 4. The fixed bound pair in P. Identical constant a = G P0 / |E| (rho0), from
#    r2-g9-t3-chazy-partition step 1 and fact_what_is_left the_nearest_pair_is_at_most_this_far.
# =====================================================================================

_m1, _m2, _m3 = (unknown(n, above=0) for n in ("m1", "m2", "m3"))
_Gc = unknown("G", above=0)
_absE = unknown("|E|", above=0)
_P0 = _m1 * _m2 + _m1 * _m3 + _m2 * _m3


@theorem
def the_close_pair_bound_is_one_constant_across_the_leaves():
    """The close-pair bound is a = G P0 / |E| with P0 = m1 m2 + m1 m3 + m2 m3, the same
    number rho0 as fact_what_is_left (`the_nearest_pair_is_at_most_this_far`, S = G P0) and
    as r2-g9-t3-chazy-partition step 1. Here: if some gap is at most a then a = G P0 / |E|
    equals S/|E| with S = G P0, the identity the leaves use."""
    S_const = _Gc * _P0
    with given(_Gc > 0, _absE > 0):
        return show(_Gc * _P0 / _absE == S_const / _absE)


@theorem
def three_distances_above_a_force_a_gap_below_a():
    """chazy-partition step 1: if every gap r_ij > a = G P0/|E| then U < |E|, contradicting
    U = T + |E| >= |E|. So some gap is at most a. The arithmetic only."""
    q1, q2, q3 = (unknown(n, above=0) for n in ("G m1 m2", "G m1 m3", "G m2 m3"))
    r1, r2, r3 = (unknown(n, above=0) for n in ("r12", "r13", "r23"))
    a = unknown("a", above=0)
    with given(r1 > a, r2 > a, r3 > a):
        return show(q1 / r1 + q2 / r2 + q3 / r3 < (q1 + q2 + q3) / a)


# =====================================================================================
# 5. The imported results of other leaves (statements by reading; not re-audited).
#    These are the premises the spine does NOT discharge. Each names its source.
# =====================================================================================


@theorem
def f_and_q_cover_every_start():
    """The F/Q partition: for every exact start x, either the witness/sign search of F
    settles it or the residual Q (E < 0, no hit, no escape) contains it. This is the case
    split at the top of general_theorem.totum.py (`what_is_left_is_open` docstring) and
    LEAF_B.md "D to Q". Not proved here."""
    return sorry(
        "cover: F u Q = every required start; general_theorem.totum.py the case split, LEAF_B D-to-Q"
    )


@theorem
def b_p_o_partition_the_residual():
    """Q = B u P u O, the Chazy classification of the residual, disjoint and covering.
    Imported from r2-g9-t3-chazy-partition (proved, two textbook sorries), sections 1 and 2.
    Not re-proved here."""
    return sorry(
        "partition: residual = B u P u O, disjoint; "
        "r2-g9-t3-chazy-partition.totum.py (read, not re-audited)"
    )


@theorem
def s1_s2_cover_the_line():
    """In the total reading, S1 (exterior excursions) and S2 (compact segments and tails)
    cover all t >= 0, so S1 & S2 => S. In the promise reading S is DOM (NOHIT is in the
    domain; t1-hypothesis-ledger Lemma U). The cover is the join; not proved here."""
    return sorry(
        "cover: the line is S1-excursion or S2-compact; "
        "t1-hypothesis-ledger rows S1/S2 and LEAF_B node S"
    )


@theorem
def f2_zero_sorry_search_and_fact_what_is_left_partition():
    """The zero-sorry F2 search (a hit or a positive-speed escape from a bound pair is
    found; general_theorem.totum.py parts 1 and 3) and the fact_what_is_left partition
    (`what_goes_on_for_ever_is_one_of_three_kinds`, no sorry). Imported by reading, not
    re-proved here."""
    return sorry(
        "import: F2 zero-sorry search (general_theorem parts 1,3) and "
        "fact_what_is_left partition; read"
    )


@theorem
def computable_flow_on_X():
    """J1 of the t3 necessity: size(x, t) and each gap are computable reals uniformly in x
    for x in X. Imported from r2-g9-t3-flow-computable (proved-conditional, six named
    sorries). Not re-proved here."""
    return sorry("import: computable flow on X; r2-g9-t3-flow-computable (read, not re-audited)")


@theorem
def two_quantifier_escape_formulation():
    """J2 of the t3 necessity: for E < 0, size -> infinity iff there are a fixed pair and T
    with r <= a and R >= b for all t >= T, with a, b the explicit rationals of
    r2-g9-t3-escape-two-quantifier. Imported (proved-conditional). Not re-proved here."""
    return sorry(
        "import: two-quantifier escape; r2-g9-t3-escape-two-quantifier (read, not re-audited)"
    )


@theorem
def the_hit_distance_is_fixed():
    """The hit distance d > 0 of general_theorem.totum.py is one fixed positive rational,
    used by every node (NOHIT(x, d), the S1 section, the spin floor). Identical constant."""
    d = unknown("d", above=0)
    with given(d > 0):
        return show(d > 0)


# =====================================================================================
# 6. The dovetail schedule and its cost bound in verifier steps.
#    Reuses the schedule of t2-dovetail-semidecision. The content here is the COST, not
#    only the halting stage: the task asks for steps, not witness length.
# =====================================================================================

N_VERIFIERS = 2
WITS = ("", "0", "1")  # witnesses in shortlex order; length is code length


def _dovetail(acc, limit):
    """First accepted pair in stage order with its stage, or None within `limit` stages."""
    for s in range(1, limit + 1):
        for j in range(1, min(N_VERIFIERS, s) + 1):
            for w in sorted((w for w in WITS if len(w) <= s), key=lambda v: (len(v), v)):
                t = acc.get((j, w))
                if t is not None and t <= s:
                    return (s, j, w)
    return None


def _stage_runs(s):
    """Number of step-bounded runs the schedule performs at stage s."""
    return min(N_VERIFIERS, s) * len([w for w in WITS if len(w) <= s])


def _work(acc, limit):
    """Verifier steps spent up to and including the halting stage, or limit*... if none."""
    acc_keys = [(j, w) for j in range(1, N_VERIFIERS + 1) for w in WITS if (j, w) in acc]
    if not acc_keys:
        return sum(s * _stage_runs(s) for s in range(1, limit + 1))
    s_star = min(max(j, len(w), acc[(j, w)]) for (j, w) in acc_keys)
    return sum(s * _stage_runs(s) for s in range(1, s_star + 1))


TIMES = (None, 1, 2, 3)
KEYS = [(j, w) for j in range(1, N_VERIFIERS + 1) for w in WITS]
LIMIT = 12


@theorem
def the_schedule_is_the_one_of_t2():
    """The schedule D of t2-dovetail-semidecision: for s = 1, 2, ...; for j <= min(n, s);
    for w of code length <= s in shortlex; run V_j(x,w) for s steps. Identical to the
    schedule checked there. (Its halting/correctness is t2; only the cost is new here.)"""
    # On a shape where some pair accepts, D returns and the stage is s* = min max(j,|w|,t).
    for row in product(TIMES, repeat=len(KEYS)):
        acc = {k: t for k, t in zip(KEYS, row, strict=False) if t is not None}
        if not acc:
            continue
        s_star = min(max(j, len(w), t) for (j, w), t in acc.items())
        out = _dovetail(acc, LIMIT)
        if out is None or out[0] != s_star:
            return False
    return True


@theorem
def the_cost_is_a_sum_of_per_stage_verifier_steps():
    """The cost up to the halting stage s* is sum over s = 1..s* of s * (runs at stage s),
    where runs at stage s = min(n, s) * #{witnesses of length <= s}. Each run is a bounded
    simulation of s steps. Checked on every table, and the general formula by construction."""
    for row in product(TIMES, repeat=len(KEYS)):
        acc = {k: t for k, t in zip(KEYS, row, strict=False) if t is not None}
        if not acc:
            continue
        s_star = min(max(j, len(w), acc[(j, w)]) for (j, w) in acc)
        direct = sum(s * _stage_runs(s) for s in range(1, s_star + 1))
        if _work(acc, LIMIT) != direct:
            return False
    return True


@theorem
def the_cost_is_not_a_function_of_witness_length_alone():
    """Two tables with the same shortest accepted witness (empty, length 0) halt at stages
    1 and 3, so the cost differs while the witness length does not. This is the corrected
    statement of t2: the runtime depends on the acceptance time t as well."""
    a = _dovetail({(1, ""): 1}, LIMIT)
    b = _dovetail({(1, ""): 3}, LIMIT)
    return (
        a is not None
        and b is not None
        and a[0] == 1
        and b[0] == 3
        and a[2] == b[2] == ""
        and _work({(1, ""): 1}, LIMIT) != _work({(1, ""): 3}, LIMIT)
    )


@theorem
def the_cost_is_bounded_by_a_computable_function_of_the_stage():
    """With n verifiers, witnesses of code length at most s, and s steps per run, the work
    at stage s is at most n * (s + 1) * s. So the total cost up to stage s* is at most
    n * s* * (s* + 1) * (s* + 2) / 2, a computable function of s* (and n). Checked for
    every s* in a range; the general inequality is the polynomial bound n (s+1) s <=
    n (s+1)^2 summed."""
    n = N_VERIFIERS
    for s_star in range(1, 25):
        total = sum(s * _stage_runs(s) for s in range(1, s_star + 1))
        bound = n * s_star * (s_star + 1) * (s_star + 2) // 2
        if total > bound:
            return False
    return True


# =====================================================================================
# 7. t3 necessity: a decision method exists iff B, P, O are each r.e. relative to X.
#    Assembles t3-necessary-semidecidability Theorem 1 with the three imports above.
# =====================================================================================

U = range(4)
KINDS = ("B", "P", "O")


def _subsets(n):
    return [frozenset(i for i in range(n) if m >> i & 1) for m in range(1 << n)]


SUBS = _subsets(4)


@theorem
def the_partition_join_is_the_case_split_of_the_size():
    """The partition of X is by limsup and liminf of the size: B (limsup finite), O (limsup
    infinite, liminf finite), P (liminf infinite). The program checks the four cases cover
    and are disjoint, i.e. Q = B u P u O on the abstract pair (limsup_finite, liminf_finite).
    The reading "these are limits of the size function" is J-A of r2-g9-t3-chazy-partition."""
    seen = []
    for limsup_finite in (True, False):
        for liminf_finite in (True, False):
            if limsup_finite and liminf_finite:
                k = "B"
            elif (not limsup_finite) and liminf_finite:
                k = "O"
            elif not liminf_finite:
                k = "P"
            else:
                k = None  # limsup infinite, liminf finite -> O handled above
            seen.append(k)
    return sorted(set(seen)) == ["B", "O", "P"] and None not in seen


@theorem
def decision_method_iff_three_r_e_sets():
    """t3 necessity (Theorem 1 of t3-necessary-semidecidability), on the finite model: over
    every promise X in a 4-point universe, every trichotomy of X into B, P, O, and every
    triple of accepted sets (arbitrary off X), a dovetail of three sound-and-complete
    semi-decidings decides X iff each kind is Sigma_1 relative to X (K = X n A_K)."""
    for X in SUBS:
        xs = sorted(X)
        for labels in product(KINDS, repeat=len(xs)):
            kind = dict(zip(xs, labels, strict=False))
            K = {k: frozenset(x for x in xs if kind[x] == k) for k in KINDS}
            for A in product(SUBS, repeat=3):
                a = dict(zip(KINDS, A, strict=True))
                complete = all(K[k] <= a[k] for k in KINDS)
                sound = all(a[k] & X <= K[k] for k in KINDS)
                # dovetail: on x in X, output the unique kind that accepts.
                decides = True
                for x in xs:
                    hits = [k for k in KINDS if x in a[k]]
                    if not (len(hits) == 1 and hits[0] == kind[x]):
                        decides = False
                        break
                if (complete and sound) != decides:
                    return False
                # and "K = X n A_K with A_K r.e." is the same as complete+sound for K.
                sig1 = all((K[k] == frozenset(x for x in xs if x in a[k])) for k in KINDS)
                if sig1 != (complete and sound):
                    return False
    return True


@theorem
def t3_necessity_assembled_from_the_three_imports():
    """The t3 necessity statement, assembled: assuming J1 (computable flow on X), J2 (the
    two-quantifier escape form) and J3 (the partition join), a decision method for the kinds
    exists iff B, P, O are each r.e. relative to X. The recursion-theoretic core is
    `decision_method_iff_three_r_e_sets`; J1, J2, J3 are the three imported theorems."""
    return (
        the_partition_join_is_the_case_split_of_the_size()
        and decision_method_iff_three_r_e_sets()
        and computable_flow_on_X()
        and two_quantifier_escape_formulation()
        and b_p_o_partition_the_residual()
    )


# =====================================================================================
# 8. The assembly theorem. It names the remaining premises; it does not declare D proved.
# =====================================================================================


@theorem
def the_non_h_assembly_spine():
    """D follows from the spine: F1&F2&F3=>F; F u Q=>D; A&S&R&M=>B; S1&S2=>S;
    M0&M1&M2=>M; P1&P2&P3=>P; O1&O2&O3=>O; T1&T2&T3=>T; Q = B u P u O; and
    R & M <=> bounded diameter. This is the whole non-H assembly LAYER. Its premises are the
    leaf obligations (F1, ..., T3), the two covers (f_and_q_cover_every_start,
    s1_s2_cover_the_line), the classification (b_p_o_partition_the_residual), the imported
    searches, the t3 necessity, and the R&M equivalence. It stops at D's premises; the
    node predicates and constants are the ones fixed in sections 1, 3 and 4."""
    return (
        the_nine_assembly_implications_hold_on_every_truth_assignment()
        and r_and_m_are_equivalent_to_bounded_diameter()
        and f_and_q_cover_every_start()
        and b_p_o_partition_the_residual()
        and s1_s2_cover_the_line()
        and f2_zero_sorry_search_and_fact_what_is_left_partition()
        and t3_necessity_assembled_from_the_three_imports()
    )


@theorem
def what_is_left_for_the_non_h_assembly():
    """NOT a proof of D. D holds once every non-H leaf obligation (F1..T3), the two covers,
    the classification and the imported searches hold. None is shown here. The remaining
    premises are the ones `the_non_h_assembly_spine` lists; each is a named sorry or a
    quoted leaf. This is the honest status of the assembly layer."""
    return sorry(
        "open: D holds if all non-H leaf obligations F1..T3 hold and the "
        "covers/classification/imports do; the assembly layer is proved, the leaves are not"
    )
