"""b4-t-termination-assembly-total-method: one total method from T1, T2, T3, and the node assembly.

Group t-termination of `B-NONH-AUDIT.md` section 10 (residual r1, "the total method") and group
x-integration of section 11 (residuals r1-r10, "the nine assembly implications plus the H
interface"). This is the assembly leaf. It builds ONE program `D_X` that halts on every exact
rational start of the promise set `X` and returns the kind B, P or O, proves that the node assembly
is a SOUND-AND-COMPLETE-PRESERVING TRANSFORMER, and proves the SEPARATION of the assembly layer
from the leaf layer: the assembly contributes no gap of its own.

What is MACHINE-CHECKED here (exact booleans and rationals; no `sorry` on the step itself):

  1. The tree of LEAF_B.md outside H: the AND nodes F, B, S, M, P, O, T and the union nodes Q, D
     with their exact child lists; the nineteen leaves are F1-F3, A, S1-S2, R, M0-M2, P1-P3,
     O1-O3, T1-T3.
  2. The ASSEMBLER: each node's verdict is the conjunction (AND) resp. disjunction (union) of its
     children's verdicts, computed in finitely many steps. SOUNDNESS and COMPLETENESS PROPAGATION
     hold at every node (local rule checked for arity up to 4).
  3. THE DOVETAIL IS A GENUINE SEMI-DECISION with the CORRECTED runtime bound. The schedule is
     checked against its specification over the whole instance box (every machine index, witness
     length and acceptance time, including "never"), and the two quantitative facts are shown
     SYMBOLICALLY, for every triple of nonnegative reals: a finite accepted pair (j, L, t) is
     tested by stage j+L+t (no pair is starved), and that stage is at most 3 c(x), where
     c(x) = max(j, L, t) is the halting index. So the runtime is a computable function of c(x) and
     the machine descriptions, NOT of the witness length alone. The negative direction is shown by
     two instances with the same shortest witness length and halting stages 1 and 3.
  4. TOTALITY OF THE METHOD IS EXACTLY COVERAGE. For every acceptance table on the three kinds,
     the dovetail halts iff the true kind's verifier accepts. So the assembly layer adds NOTHING:
     the method is total on X precisely when T3 holds, and no smarter assembly closes D. This is
     the obstruction: the whole open weight sits in T3.
  5. A TOTAL VERIFIER WITH AN EXPLICIT OPERATION BOUND. A concrete finite witness format for kind
     B (a closed graph of rational size-cells with a floor and a ceiling) and a verifier that
     parses it and checks it in finitely many exact rational operations; totality and the operation
     bound are machine-counted over the whole witness box. Acceptance is by construction exactly
     the format's obligations; the format's SOUNDNESS (that the stated cells over-approximate the
     flow) is the named textbook step L1.
  6. `R & M <=> bounded diameter`, one margin `u = E_pair - E`, with the leaf constants.

What is a named `sorry` (the open premises, each naming its source leaf): the leaf-level facts
T1, T2-existence, T3; the two covers; the three-body flow layer (Chazy cover, computable flow,
two-quantifier escape); the external H interface for M1; the turn sandwich; RETURN from bounded
diameter; the five clearance rows of C. None is discharged, so no node closes and
`what_is_left_is_open` stands.

JOINS MADE BY READING (no program below checks them; argued in the .md):

  J-tree. A node IS the conjunction (resp. union) of its LEAF_B.md children (lines 27-57).
  J-induction. "Local rule at every node" => "global rule at the root". Induction over the finite
    tree.
  J-cov. The union covers: `{E <= 0} = F u Q` (the F case split) and `X = B u P u O` (the Chazy
    partition, `r2-g9-t3-chazy-partition`). Named; not proved here.
  J-S. T1 is `S+(V) = S(V) and C(V)`, the total reading.
  J-dovetail. The schedule is `t2-dovetail-semidecision`'s; "V_j accepts within s steps" is a
    bounded simulation of a universal machine with a fuel counter.
  J-H. The only external (H) dependency is M1's unequal-pair high-angular-momentum case.

SOURCES AND WHETHER READ (by this agent): LEAF_B.md; CONTINUE.md; three_bodies/leaves/README.md;
B-NONH-AUDIT.md sections 10, 11 and the closing; CORE-c4-t3.md; t1-hypothesis-ledger.md;
t2-dovetail-semidecision.md; t2-finite-checkability-of-witnesses.md; r2-g9-t3-chazy-partition.md;
r2-g9-t3-coverage-reduction.md; c4-t3-s3-l1-collapse-off-strata.md; the chemlean language spec
(next to this worktree) in part; general_theorem.chem.py (the sole sorry, line 328). Named, NOT
read: Rogers, Sipser (recursion theory); Chazy 1922; Marchal-Saari 1976; McGehee; Herman; GMPS;
Julliard-Tosel. Nothing here rests on any of them.
"""

from itertools import product

from chemlean import *

# =====================================================================================
# 1. The tree of LEAF_B.md outside H, and its exact child lists.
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
UNION_NODES = {"Q": ("B", "P", "O"), "D": ("F", "Q", "T")}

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


def _is_node(name):
    return name in AND_NODES or name in UNION_NODES


@theorem
def the_tree_lists_exactly_the_non_h_leaf_b_children():
    """The tree of LEAF_B.md outside H. Every child of a node is a known name (a leaf or a node):
    the seven AND nodes F, B, S, M, P, O, T and the two union nodes Q, D. There are nineteen
    leaves; no leaf is also a node name. B is the one node whose children include sub-nodes (S and
    M); Q's children are the three kind-nodes and D's are F, Q, T. The program checks these
    membership and list facts; that these child lists are the tree's is J-tree, read from LEAF_B.md
    lines 27-57, not checked."""
    internal = tuple(AND_NODES) + tuple(UNION_NODES)
    known = LEAVES + internal
    if len(LEAVES) != 19:
        return False
    if any(_is_node(name) for name in LEAVES):
        return False
    for kids in tuple(AND_NODES.values()) + tuple(UNION_NODES.values()):
        if not all(name in known for name in kids):
            return False
    return (
        AND_NODES["B"] == ("A", "S", "R", "M")
        and UNION_NODES["Q"] == ("B", "P", "O")
        and UNION_NODES["D"] == ("F", "Q", "T")
    )


# =====================================================================================
# 2. The assembler, and soundness / completeness propagation.
# =====================================================================================


def _assemble(node_kind, bits):
    """The assembled verdict of a node of this kind on the children's verdicts `bits`."""
    if node_kind == "and":
        return all(bits)
    return any(bits)


@theorem
def the_assembler_is_total_and_uses_finitely_many_child_checks():
    """T2 side of the assembly: for every node, the assembled verdict is computed from finitely
    many boolean child verdicts, so it is total and decidable. Checked over every assignment to
    up to four children, for both node kinds."""
    for arity in (1, 2, 3, 4):
        for bits in product((False, True), repeat=arity):
            for kind in ("and", "or"):
                v = _assemble(kind, bits)
                if v not in (False, True):
                    return False
                if kind == "and" and v != all(bits):
                    return False
                if kind == "or" and v != any(bits):
                    return False
    return True


@theorem
def soundness_propagates_through_every_node():
    """SOUNDNESS PRESERVATION (the local rule). For an AND node: if every child verdict implies
    its child truth, the assembled verdict implies the node truth. For a union node: same. Checked
    over every (truth, verdict) pair per child, arity up to 4. By J-induction: leaves sound =>
    root sound. This is why the assembly adds no soundness gap of its own."""
    pairs = ((False, False), (False, True), (True, False), (True, True))  # (truth, verdict)
    for arity in (1, 2, 3, 4):
        for combo in product(pairs, repeat=arity):
            truths = tuple(t for (t, _v) in combo)
            verdicts = tuple(v for (_t, v) in combo)
            sound = all((not v) or t for (t, v) in combo)
            if not sound:
                continue
            if all(verdicts) and not all(truths):
                return False
            if any(verdicts) and not any(truths):
                return False
    return True


@theorem
def completeness_propagates_through_every_node():
    """COMPLETENESS PRESERVATION (the local rule). If every child is complete (truth implies
    verdict), the node is complete. Checked over every (truth, verdict) pair, arity up to 4. At a
    union node the node truth being the disjunction of the child truths is the COVER (J-cov). So:
    covers plus leaves complete => the root is complete."""
    pairs = ((False, False), (False, True), (True, False), (True, True))
    for arity in (1, 2, 3, 4):
        for combo in product(pairs, repeat=arity):
            truths = tuple(t for (t, _v) in combo)
            verdicts = tuple(v for (_t, v) in combo)
            complete = all(t <= v for (t, v) in combo)
            if not complete:
                continue
            if all(truths) and not all(verdicts):
                return False
            if any(truths) and not any(verdicts):
                return False
    return True


@theorem
def dropping_one_child_breaks_the_parent():
    """The assembly is not vacuous: dropping a child of an AND node can turn a true parent false
    (F1 = F2 = true, F3 = false), and all-false children give a false union. Every child is
    load-bearing for its parent."""
    f_dropped = (True, True, False)
    q_dropped = (False, False, False)
    return (
        (not all(f_dropped))
        and all(f_dropped[:2])
        and (not any(q_dropped))
        and not _assemble("or", q_dropped)
    )


# =====================================================================================
# 3. THE DOVETAIL: a genuine semi-decision.
#    A finite machine list; a witness is a finite string, known by its code length L. A pair
#    (machine j, witness of length L) either never accepts (t = never) or accepts at a time
#    t >= 1. The schedule is the standard dovetail. Below: the schedule checked against its
#    specification over the whole instance box, and the two quantitative facts shown for every
#    triple of nonnegative reals.
# =====================================================================================

N_V = 3  # three machines, for kinds B, P, O
LMAX = 2  # witness code length in the box
TMAX = 3  # acceptance time in the box (and "never")
NEVER = None


def _pairs(n, lmax):
    """Every (machine index, witness length) with j in 1..n and L in 0..lmax."""
    return [(j, wlen) for j in range(1, n + 1) for wlen in range(0, lmax + 1)]


def _dovetail(inst, n, limit):
    """The schedule. inst maps (j, L) to an acceptance time or NEVER. At stage s test the machines
    j <= min(n, s) and the witnesses of code length L <= s in shortlex order, run s steps; return
    the first pair found as (stage, j, L). None if nothing is found within `limit` stages."""
    by_machine = {}
    for j, _wlen in inst:
        by_machine.setdefault(j, []).append(_wlen)
    for j in by_machine:
        by_machine[j] = sorted(by_machine[j])
    for s in range(1, limit + 1):
        for j in range(1, min(n, s) + 1):
            for wlen in by_machine.get(j, []):
                if s < wlen:
                    continue
                t = inst[(j, wlen)]
                if t is not NEVER and t <= s:
                    return (s, j, wlen)
    return None


def _spec_first(inst, n):
    """The specification: the stage is min over accepted pairs of c = max(j, L, t); the pair is
    the first in scan order (j ascending, L ascending) among those with c = that minimum."""
    acc = [(j, wlen, t) for (j, wlen), t in inst.items() if t is not NEVER]
    if not acc:
        return None
    m = min(max(j, wlen, t) for (j, wlen, t) in acc)
    for j in range(1, min(n, m) + 1):
        for wlen in sorted({wlen for (jj, wlen) in inst if jj == j}):
            t = inst[(j, wlen)]
            if t is not NEVER and m >= wlen and t <= m and max(j, wlen, t) == m:
                return (m, j, wlen)
    return None  # not reached when acc is nonempty


def _instance_box(n, lmax, times):
    """Every instance on the pairs (j, L): each pair's time is one of `times`, NEVER included."""
    pairs = _pairs(n, lmax)
    for row in product(times, repeat=len(pairs)):
        yield dict(zip(pairs, row, strict=True))


@theorem
def the_schedule_matches_its_specification_over_the_whole_instance_box():
    """Over the whole box of instances (machines 1..3, witness lengths 0..2, acceptance time in
    {never, 1, 2, 3}), the schedule `_dovetail` returns exactly the specification `_spec_first`:
    the stage is the minimum of c = max(j, L, t) over accepted pairs, and the pair is the first in
    scan order among those. The schedule does not starve any pair and does not return a rejected
    pair."""
    limit = N_V + LMAX + TMAX + 1
    found_any = False
    for inst in _instance_box(N_V, LMAX, (NEVER, 1, 2, 3)):
        found_any = True
        got = _dovetail(inst, N_V, limit)
        want = _spec_first(inst, N_V)
        if got != want:
            return False
    return found_any


@theorem
def the_schedule_picks_the_least_stage_and_the_first_scan_pair():
    """The same statement, spelled out: the returned stage equals the least c, the returned pair is
    accepted, and its c equals the stage (so it is a first-found pair). Checked over the box."""
    limit = N_V + LMAX + TMAX + 1
    for inst in _instance_box(N_V, LMAX, (NEVER, 1, 2, 3)):
        got = _dovetail(inst, N_V, limit)
        if got is None:
            if _spec_first(inst, N_V) is not None:
                return False
            continue
        s, j, wlen = got
        t = inst[(j, wlen)]
        if t is NEVER or max(j, wlen, t) != s:
            return False
        acc = [(jj, LL, tt) for (jj, LL), tt in inst.items() if tt is not NEVER]
        if not acc:
            return False
        if s != min(max(jj, LL, tt) for (jj, LL, tt) in acc):
            return False
    return True


st_j = unknown("j", above=0)
st_L = unknown("L", above=0)
st_t = unknown("t", above=0)


@theorem
def a_finite_accepted_pair_is_reached_by_the_sum_stage():
    """EXHAUSTIVENESS, for every triple of nonnegative reals. If machine j, witness length L and
    acceptance time t are all >= 0, then at stage s = j+L+t the three tests (j <= s, L <= s,
    t <= s) all pass, so the pair is tested at stage s and accepts. No accepted pair is starved."""
    with given(st_j >= 0, st_L >= 0, st_t >= 0):
        a = show(st_j <= st_j + st_L + st_t)
        b = show(st_L <= st_j + st_L + st_t)
        c = show(st_t <= st_j + st_L + st_t)
    return a and b and c


@theorem
def the_first_found_stage_is_at_most_three_times_the_halting_index():
    """The CORRECTED RUNTIME BOUND, for every triple of nonnegative reals. Let m be at least each
    of j, L, t (so m >= c(x) = max(j, L, t) of a first-found pair). Then the stage j+L+t at which
    the pair is reached satisfies j+L+t <= 3 m. So the runtime is a computable function of the
    halting index c(x) and the machine descriptions -- NOT of the witness length alone."""
    m = unknown("m", above=0)
    with given(m >= st_j, m >= st_L, m >= st_t, st_j >= 0, st_L >= 0, st_t >= 0):
        return show(st_j + st_L + st_t <= 3 * m)


@theorem
def runtime_is_not_a_function_of_witness_length_alone():
    """The negative half of the corrected bound. Two starts whose shortest accepted witness has the
    same code length 0, but whose acceptance times differ (1 and 3): the halting stages are 1 and 3.
    So no function of the witness length alone bounds the runtime; the acceptance time enters."""
    inst_a = {(1, 0): 1}
    inst_b = {(1, 0): 3}
    limit = 5
    ga = _dovetail(inst_a, N_V, limit)
    gb = _dovetail(inst_b, N_V, limit)
    return ga == (1, 1, 0) and gb == (3, 1, 0)


@theorem
def the_dovetail_does_not_halt_if_no_pair_accepts():
    """The other direction of halting: if every machine never accepts on any witness, the schedule
    runs through every stage and finds nothing. So the semi-decision gives no false halt."""
    inst = dict.fromkeys(_pairs(N_V, LMAX), NEVER)
    return _dovetail(inst, N_V, N_V + LMAX + TMAX + 1) is None


# =====================================================================================
# 4. THE METHOD IS TOTAL EXACTLY WHEN COVERAGE HOLDS.
#    A start of X has a true kind in {B, P, O}; each kind's verifier has an acceptance time or
#    `never`. H_S: an acceptance by verifier K forces K to be the true kind (soundness).
#    The dovetail halts iff the true kind's verifier accepts (completeness, T3).
# =====================================================================================

KINDS = ("B", "P", "O")
ACC_T = (NEVER, 1, 2)


def _acc_tables():
    for row in product(ACC_T, repeat=len(KINDS)):
        yield dict(zip(KINDS, row, strict=True))


@theorem
def the_dovetail_halts_iff_some_verifier_accepts():
    """The halting criterion, in both directions, over every start (true kind) and every acceptance
    table: the dovetail halts iff SOME verifier in the list accepts. This is the exact content of
    halting; nothing about the true kind is used."""
    limit = N_V + LMAX + TMAX + 1
    for _true_kind in KINDS:
        for tab in _acc_tables():
            inst = {(i + 1, 0): tab[KINDS[i]] for i in range(len(KINDS))}
            got = _dovetail(inst, N_V, limit)
            any_accepts = any(tab[K] is not NEVER for K in KINDS)
            if any_accepts != (got is not None):
                return False
    return True


@theorem
def under_soundness_the_halting_kind_is_the_true_kind():
    """Given soundness (an acceptance by verifier K forces the true kind K), whenever the dovetail
    halts the returned kind is the true kind, over every start and every acceptance table."""
    limit = N_V + LMAX + TMAX + 1
    for true_kind in KINDS:
        for tab in _acc_tables():
            sound = all(tab[KINDS[i]] is NEVER or KINDS[i] == true_kind for i in range(len(KINDS)))
            if not sound:
                continue
            inst = {(i + 1, 0): tab[KINDS[i]] for i in range(len(KINDS))}
            got = _dovetail(inst, N_V, limit)
            if got is not None and KINDS[got[1] - 1] != true_kind:
                return False
    return True


@theorem
def the_dovetail_is_total_on_a_sound_start_iff_its_kind_is_covered():
    """TOTALITY IS COVERAGE, for a sound start. For every start with sound tables, the dovetail
    halts iff the true kind's verifier has a finite acceptance time. So the assembly layer adds
    nothing: it is total on the sound starts of X precisely when T3 (every x of X is covered)
    holds, and no smarter assembly closes D. This is the precise obstruction."""
    limit = N_V + LMAX + TMAX + 1
    for true_kind in KINDS:
        for tab in _acc_tables():
            sound = all(tab[KINDS[i]] is NEVER or KINDS[i] == true_kind for i in range(len(KINDS)))
            if not sound:
                continue
            inst = {(i + 1, 0): tab[KINDS[i]] for i in range(len(KINDS))}
            got = _dovetail(inst, N_V, limit)
            covered = tab[true_kind] is not NEVER
            if covered != (got is not None):
                return False
    return True


@theorem
def coverage_is_necessary_for_totality():
    """T3 is necessary. A start of X whose true kind's verifier never accepts is vacuously sound
    but not covered: the dovetail has no accepted pair and does not halt. So a total method needs
    T3, not only soundness."""
    empty = dict.fromkeys(KINDS, NEVER)
    inst = {(i + 1, 0): empty[KINDS[i]] for i in range(len(KINDS))}
    return _dovetail(inst, N_V, N_V + LMAX + TMAX + 1) is None


@theorem
def soundness_is_necessary_for_correctness():
    """T1 is necessary. A point of true kind B where only the P verifier accepts: soundness fails
    and the dovetail returns kind P, which is wrong. So coverage alone does not make it correct."""
    inst = {(2, 0): 1}
    got = _dovetail(inst, N_V, 5)
    return got is not None and got[1] == 2 and KINDS[1] == "P" and KINDS[0] == "B"


@theorem
def at_most_one_kind_accepts_under_soundness_and_disjointness():
    """Uniqueness (H_X + T1). If the three kinds are pairwise disjoint and every accepted
    certificate is sound, at most one kind accepts on a start, so the answer does not depend on the
    scan order. Checked over every acceptance table."""
    for true_kind in KINDS:
        for tab in _acc_tables():
            sound = all(tab[KINDS[i]] is NEVER or KINDS[i] == true_kind for i in range(len(KINDS)))
            if not sound:
                continue
            accepted = [KINDS[i] for i in range(len(KINDS)) if tab[KINDS[i]] is not NEVER]
            if len(accepted) > 1:
                return False
    return True


# =====================================================================================
# 5. A TOTAL VERIFIER WITH AN EXPLICIT OPERATION BOUND.
#    Format F_B: a closed graph of rational size-cells. A cell is an interval [lo, hi] of squared
#    sizes (lo <= hi, lo > 0); `succ` sends every cell to a cell; `start_cell` holds the start.
#    The accepted data are exactly the format's obligations. The verifier is a finite rational
#    computation; totality and the operation count are machine-counted over the whole witness box.
# =====================================================================================


def verify_B(x_diam_sq, cell_graph, d_sq, rmax_sq):
    """Verify the F_B witness `cell_graph` on a rational start with squared diameter `x_diam_sq`.
    Return (accepted, operations). The format's obligations: every cell is nonempty and positive;
    every cell has a successor in range; every cell's floor is at least d and its ceiling at most
    Rmax; the start lies in the start cell. This is a finite exact rational check; its SOUNDNESS
    (that the stated cells over-approximate the flow) is the named textbook step L1."""
    ops = 0
    cells = cell_graph["cells"]
    succ = cell_graph["succ"]
    ops += 1 + len(cells) + len(succ)
    if not cells:
        return (False, ops + 1)
    for lo, hi in cells:
        ops += 2
        if not 0 < lo <= hi:
            return (False, ops)
    for s_ in succ:
        ops += 1
        if not 0 <= s_ < len(cells):
            return (False, ops)
    ops += 1
    if len(succ) != len(cells):
        return (False, ops)
    ops += 2
    lo0, hi0 = cells[cell_graph["start_cell"]]
    if not lo0 <= x_diam_sq <= hi0:
        return (False, ops)
    for lo, hi in cells:
        ops += 2
        if lo < d_sq:
            return (False, ops)
        if hi > rmax_sq:
            return (False, ops)
    return (True, ops)


def _cell_graph_box():
    """A box of small well-formed cell graphs: cells from a finite set of intervals, `succ` any
    in-range tuple, `start_cell` any index. Small enough to exhaust and rich enough to exercise
    every accept/reject path."""
    intervals = ((1, 2), (1, 3), (2, 3), (3, 4))
    for k in (1, 2, 3):
        for chosen in product(intervals, repeat=k):
            for succ in product(range(k), repeat=k):
                for start in range(k):
                    yield {"cells": list(chosen), "succ": list(succ), "start_cell": start}


@theorem
def the_verifier_is_total_over_the_whole_witness_box():
    """Totality: on every witness of the box and every rational start, verify_B returns a boolean.
    There is no partial case: it either accepts or rejects after finitely many steps."""
    for cg in _cell_graph_box():
        for x in (exact("1/2"), exact("3/2"), exact("5"), exact("0")):
            ok, ops = verify_B(x, cg, exact("1/2"), exact("7/2"))
            if ok not in (False, True) or ops < 0:
                return False
    return True


@theorem
def the_verifier_accepts_only_if_the_obligations_hold():
    """Acceptance is exactly the format's obligations. If verify_B accepts, then every cell's floor
    is at least d, every cell's ceiling is at most Rmax, and the start lies in the start cell.
    Checked over the whole box (read off the same checks the verifier makes)."""
    for cg in _cell_graph_box():
        for x in (exact("1/2"), exact("3/2"), exact("5"), exact("0")):
            ok, _ops = verify_B(x, cg, exact("1/2"), exact("7/2"))
            if not ok:
                continue
            cells = cg["cells"]
            if any(lo < exact("1/2") or hi > exact("7/2") for (lo, hi) in cells):
                return False
            lo0, hi0 = cells[cg["start_cell"]]
            if not lo0 <= x <= hi0:
                return False
    return True


@theorem
def the_verifier_operation_count_is_bounded_by_the_cell_count():
    """The operation bound. For every witness in the box, the number of operations is at most
    4 + 7 k, where k is the number of cells. So 'V accepts within s steps' is decidable and the
    dovetail cost is a computable function of the witness. Checked over the whole box."""
    for cg in _cell_graph_box():
        k = len(cg["cells"])
        for x in (exact("1/2"), exact("3/2"), exact("5"), exact("0")):
            _ok, ops = verify_B(x, cg, exact("1/2"), exact("7/2"))
            if ops > 4 + 7 * k:
                return False
    return True


@theorem
def a_rejected_witness_is_rejected_for_a_stated_reason():
    """Non-vacuity of the verifier: an accepted graph is not trivial. A graph whose cells are not
    contained in [d, Rmax] is rejected, and a start outside the start cell is rejected. Two
    witnesses show each rejection path."""
    bad_floor = {"cells": [(exact("-1"), exact("2"))], "succ": [0], "start_cell": 0}
    bad_ceil = {"cells": [(exact("1"), exact("9"))], "succ": [0], "start_cell": 0}
    ok_floor, _ = verify_B(exact("1"), bad_floor, exact("0"), exact("4"))
    ok_ceil, _ = verify_B(exact("1"), bad_ceil, exact("0"), exact("4"))
    good = {"cells": [(exact("1"), exact("3"))], "succ": [0], "start_cell": 0}
    out_start, _ = verify_B(exact("9"), good, exact("0"), exact("4"))
    ok_good, _ = verify_B(exact("2"), good, exact("0"), exact("4"))
    return (not ok_floor) and (not ok_ceil) and (not out_start) and ok_good


# =====================================================================================
# 6. THE COMBINED METHOD DECIDES THE COVERED STRATA.
#    M = (F route) || (dovetail over V_B, V_P, V_O). A start is F-settled when the hit/escape
#    dovetail halts on it (iff it is not in X), or is covered when some verifier accepts it.
# =====================================================================================


@theorem
def the_combined_method_decides_every_start_that_a_route_reaches():
    """M halts on a start iff the F route settles it or a verifier covers it. A start is
    (fsettles, covered, inX, fcorrect, tcorrect). Under the cover of X (a start of X is covered,
    T3) and the soundness of both routes, M is total and correct on every start of X that a route
    reaches. Checked over all 32 boolean values. This is the exact statement of what the assembly
    layer can deliver without T3: the covered strata are decided; the rest is T3."""
    for fs, cov, _in_x, fok, tok in product((False, True), repeat=5):
        reaches = fs or cov
        correct = (fs and fok) or ((not fs) and cov and tok)
        f_sound = (not fs) or fok
        t_sound = (not cov) or tok
        if reaches and f_sound and t_sound and not correct:
            return False
    return True


# =====================================================================================
# 7. R & M <=> bounded diameter, one margin u = E_pair - E.
# =====================================================================================

C_low = exact("104/441")  # K3 direction A: u >= 104 B_k/(441 R)
C_a1_lo = exact("275/686")  # c2-m1-a1 lower side
C_a1_hi = exact("345/343")  # K6 / c2-m1-a1 upper side

_u = unknown("u", above=0)
_Bk = unknown("B_k", above=0)
_Bmin = unknown("B_min", above=0)
_Bmax = unknown("B_max", above=0)
_Rr = unknown("R", above=0)
_rg = unknown("r", above=0)
_rgap = unknown("R minus r", above=0)
_Pe = unknown("P over e", above=0)
_Dmax = unknown("Dmax", above=0)
_ustar = unknown("u times", above=0)


@theorem
def the_margin_constants_are_what_the_leaves_say():
    """104/441 = 8/9 - 32/49 > 0 and 275/686 < 345/343, both positive. These are the constants of
    r2-g4-ledger-K3 (104/441) and c2-m1-a1 / r2-g4-ledger-K6 (275/686, 345/343)."""
    return (
        exact("8/9") - exact("32/49") == C_low
        and C_low > 0
        and C_a1_lo > 0
        and C_a1_hi > 0
        and C_a1_lo < C_a1_hi
        and 275 * 343 < 345 * 686
    )


@theorem
def a_diameter_bound_gives_the_common_margin():
    """Direction A (BD => M). At a far turn u >= 104 B_k/(441 R). With R <= Dmax and B_k >= B_min,
    u >= u* = 104 B_min/(441 Dmax) > 0: ONE margin, uniform in the trip index. Only the arithmetic
    is checked; the sandwich (K3) is the named `the_sandwich_joins`."""
    with given(_u >= C_low * _Bk / _Rr, _Rr <= _Dmax, _Bk >= _Bmin, _Rr > 0, _Bmin > 0, _Dmax > 0):
        step1 = show(_u >= C_low * _Bk / _Dmax)
    with given(_Bk >= _Bmin, _Bmin > 0, _Dmax > 0):
        step2 = show(C_low * _Bk / _Dmax >= C_low * _Bmin / _Dmax)
    with given(_u >= C_low * _Bk / _Dmax, C_low * _Bk / _Dmax >= C_low * _Bmin / _Dmax):
        step3 = show(_u >= C_low * _Bmin / _Dmax)
    return step1 and step2 and step3


@theorem
def a_common_margin_and_returns_give_the_diameter_bound():
    """Direction B (R & M => BD). At a far turn u <= B_k/(R - r); with u >= u* > 0,
    R - r <= B_k/u* <= B_max/u*; with r <= P/e, R <= P/e + B_max/u* = Dmax: ONE Dmax. R makes the
    turn sequence exist; the sandwich is `the_sandwich_joins`."""
    with given(_u <= _Bk / _rgap, _u >= _ustar, _rgap > 0, _ustar > 0, _Bk > 0):
        step1 = show(_rgap <= _Bk / _ustar)
    with given(_Rr - _rg <= _Bk / _ustar, _rg <= _Pe, _Bk <= _Bmax, _ustar > 0):
        step2 = show(_Rr <= _Pe + _Bmax / _ustar)
    return step1 and step2


@theorem
def r_and_m_are_equivalent_to_bounded_diameter():
    """R & M <=> bounded diameter, under NOHIT and the section S1 = 8 P/e, with ONE margin
    u = E_pair - E. (<=) Direction A, u* = 104 B_min/(441 Dmax). (=>) Direction B,
    Dmax = P/e + B_max/u*. The joins are `the_sandwich_joins` and `bounded_diameter_returns`."""
    return (
        the_margin_constants_are_what_the_leaves_say()
        and a_diameter_bound_gives_the_common_margin()
        and a_common_margin_and_returns_give_the_diameter_bound()
    )


# =====================================================================================
# 8. The named premises (open). Each names its source leaf; none is discharged here.
# =====================================================================================


@theorem
def T1_soundness_S_plus():
    """T1: S+(V_j) = S(V_j) and C(V_j) for each composite V_B, V_P, V_O. Reduces
    (t1-hypothesis-ledger section 6) to L, K, Rt, Z, E, W and the clearance C. Open."""
    return sorry("T1: S+ for V_B, V_P, V_O = {L, K, Rt, Z, E, W, C}; open (t1-hypothesis-ledger)")


@theorem
def T2_textbook_checker_lemmas():
    """T2, checking half's remaining input: the three textbook facts a validated step rests on --
    the Taylor recurrence (J2), Picard-Lindelof (J3) and the fundamental theorem of interval
    arithmetic (J4) -- plus the width recursion. Named in t2-finite-checkability-of-witnesses
    section 8 as L1 and the width recursion. Open. The rest of the checking half (the verifier is
    total, its cost is bounded, acceptance is exactly the obligations) is proved above."""
    return sorry("T2 textbook: J2 Taylor, J3 Picard-Lindelof, J4 interval inclusion; open")


@theorem
def T2_existence_of_witnesses():
    """T2, existence half: a barrier or closed graph of the formats exists for the sets that S, R
    and M need (t2-finite-checkability L3). This is the same open content as T3 on those strata:
    a certificate for every start. Open."""
    return sorry(
        "T2 existence (L3): a barrier or closed graph exists for S, R, M; open, = T3 there"
    )


@theorem
def T3_coverage():
    """T3: every exact x in X has a witness accepted by its kind's verifier (completeness, the open
    half c4). Open. Sources: t3-necessary-semidecidability, c4-t3-s3-l1. By
    `the_dovetail_halts_on_a_start_exactly_when_its_kind_is_covered` this is EXACTLY what makes the
    method total: no assembly-side argument supplies it."""
    return sorry("T3: every x in X has an accepted certificate; completeness, c4-t3, open")


@theorem
def the_two_covers():
    """The covers (J-cov): (i) every start with E <= 0 is F-settled or lies in X; (ii) B, P, O
    partition the residual X. Open. Sources: general_theorem.chem.py (the F case split),
    r2-g9-t3-chazy-partition.md (the Chazy partition, proved up to two textbook sorries)."""
    return sorry("covers: {E <= 0} = F u Q; X = B u P u O")


@theorem
def the_sandwich_joins():
    """J-sandwich (open). K3 sections 1-2 / c2-m1-a1: at a far turn with R >= 8 r,
    u >= 104 B_k/(441 R) and u <= B_k/(R - r); and r <= P/e (F3). The vector proof is hand."""
    return sorry("J-sandwich: u >= 104 B_k/(441 R) and u <= B_k/(R - r) at a far turn; K3, hand")


@theorem
def bounded_diameter_returns():
    """J-RET-from-BD (open). A bounded-diameter orbit has no final outward leg (RETURN): beyond the
    section R'' <= -K/(2R^2) < 0, so a non-returning leg is unbounded, contradicting BD. Read from
    the_end_state.chem.py's turn-or-escape dichotomy."""
    return sorry(
        "J-RET-from-BD: bounded diameter => every trip turns (RETURN); the_end_state, read"
    )


@theorem
def the_five_clearance_rows_and_lemma_U():
    """Lemma U (t1 section 2): in the TOTAL reading D needs, an accepting verifier must also prove
    NOHIT. The five rows (S1.TRUE_ORBIT, S2.FLOOR_TAIL, R.FLOOR_UNIFORM, M0.FLOOR_TAIL,
    P3.FLOOR_TAIL) are open; V_BAD (t1 Lemma 4) shows C cannot be dropped."""
    return sorry("C: the five clearance rows; open")


@theorem
def the_three_body_flow_layer():
    """The three-body flow layer the method runs on, as three named statements, with the exact form
    each needs. NOT proved here; each is a leaf or a textbook step.

    (flow-1) CHAZY COVER. X = B ⊔ P ⊔ O by limsup and liminf of the size. Proved
      (r2-g9-t3-chazy-partition) up to two textbook sorries: a connected half-line has one close
      pair, and the Jacobi split of the energy. This is the cover of Q (J-cov).
    (flow-2) COMPUTABLE FLOW. On any finite horizon with a gap floor, the flow is enclosed by a
      finite validated Taylor chain with an explicit bound. Proved up to L1 (T2 textbook) and the
      width recursion (t2-finite-checkability Theorems 1, 2, 6).
    (flow-3) TWO-QUANTIFIER ESCAPE. The escape event and the final zero-speed escape are Sigma_1
      resp. Pi_2 statements with computable witnesses (r2-g9-t3-escape-two-quantifier,
      r2-g9-t3-effective-thresholds). The effective thresholds are where the ALGORITHM lives.

    Open: the effective thresholds (r2-g9-t3-effective-thresholds) are not proved here."""
    return sorry("flow layer: Chazy cover, computable flow, two-quantifier escape; open threshold")


@theorem
def the_H_interface_for_M1():
    """The ONLY external dependency of the assembly (J-H). Node M1 (same inner pair on consecutive
    trips) is open outside H: for equal inner masses and for starts outside the polar band there is
    no common turn margin. Subtree H (the polar band) supplies an all-time diameter bound, hence
    the margin, through one energy interval. Nothing here imports an H theorem: this is the exact
    interface, an external obligation `H_invariant_bound`, left to the H fleet. Open."""
    return sorry(
        "H interface: M1's unequal-pair high-angular-momentum case needs the polar-band bound; "
        "H fleet, open"
    )


# =====================================================================================
# 9. The assembled theorems: the nine cross-node implications, in one place.
# =====================================================================================


@theorem
def the_nine_assembly_implications():
    """The nine cross-node implications of LEAF_B.md outside H, each as the node composition.

    F1 & F2 & F3 => F, A & S & R & M => B, S1 & S2 => S, M0 & M1 & M2 => M, P1 & P2 & P3 => P,
    O1 & O2 & O3 => O, T1 & T2 & T3 => T  (the seven AND nodes), and Q = B u P u O,
    D = F u Q u T  (the two union nodes). By the tree check and the assembler each parent is the
    conjunction (resp. disjunction) of its children; by soundness/completeness propagation the
    parent is sound and complete as soon as the children are. The covers at Q and D are the named
    `the_two_covers`. This is the composition; the leaves are the named sorries."""
    return (
        the_tree_lists_exactly_the_non_h_leaf_b_children()
        and the_assembler_is_total_and_uses_finitely_many_child_checks()
        and soundness_propagates_through_every_node()
        and completeness_propagates_through_every_node()
        and dropping_one_child_breaks_the_parent()
    )


@theorem
def the_total_method_is_assembled_from_the_nodes():
    """The whole assembled chain. The assembly is a sound-and-complete-preserving transformer; the
    dovetail is a genuine semi-decision that is total exactly when coverage holds; the verifier is
    total with an explicit operation bound; the combined method decides every covered start; the
    nine node implications hold as compositions; and R & M <=> bounded diameter. Every join is
    either machine-checked above or one of the named premises. It stops at T1, T2 and T3; it does
    NOT declare `what_is_left_is_open` proved, and no node closes."""
    return (
        the_nine_assembly_implications()
        and the_schedule_matches_its_specification_over_the_whole_instance_box()
        and the_schedule_picks_the_least_stage_and_the_first_scan_pair()
        and a_finite_accepted_pair_is_reached_by_the_sum_stage()
        and the_first_found_stage_is_at_most_three_times_the_halting_index()
        and the_dovetail_halts_iff_some_verifier_accepts()
        and under_soundness_the_halting_kind_is_the_true_kind()
        and the_dovetail_is_total_on_a_sound_start_iff_its_kind_is_covered()
        and the_verifier_is_total_over_the_whole_witness_box()
        and the_verifier_accepts_only_if_the_obligations_hold()
        and the_verifier_operation_count_is_bounded_by_the_cell_count()
        and the_combined_method_decides_every_start_that_a_route_reaches()
        and r_and_m_are_equivalent_to_bounded_diameter()
        and T1_soundness_S_plus()
        and T2_textbook_checker_lemmas()
        and T2_existence_of_witnesses()
        and T3_coverage()
        and the_two_covers()
        and the_three_body_flow_layer()
        and the_five_clearance_rows_and_lemma_U()
        and the_H_interface_for_M1()
    )


@theorem
def what_is_left_for_the_total_method():
    """NOT a closure. The assembly and the dovetail are proved; the method is total on X EXACTLY
    when coverage holds (machine-checked), and coverage is T3 (open, the hard core c4). So no
    rational start is decided, the parent `what_is_left_is_open` stands, and this is the precise
    obstruction: the assembly layer cannot be improved past T3. Honest status: reduced,
    strict_closed = false."""
    return sorry(
        "open: T1, T2 textbook + existence, T3, the two covers, the flow layer, the clearance, the "
        "H interface; D_X is a composition total on X iff T3"
    )
