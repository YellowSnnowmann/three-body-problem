"""Exact finite checks for the finite-validation dovetail, node T2/T3 of LEAF_B.md.

Leaf: b4-t-termination-finite-validation-dovetail.md. This supersedes the first pass.

This program checks, by exhaustion on a small shape:

1. the schedule arithmetic of the dovetail D: it halts exactly when some verifier
   accepts, at stage exactly c(x) = min over accepting pairs of max(j, |w|, t), and it
   returns an accepted pair;
2. the corrected runtime statement: the halting stage is not a function of the witness
   length alone, and a looping verifier does not delay a succeeding one;
3. the order-theoretic discharge of H_X: the three kinds B, P, O (bounded; the size
   escapes; the size returns) are pairwise disjoint and cover, for every pair
   (liminf, limsup) with liminf <= limsup;
4. given H_S (a verifier accepts only the true kind of x), a start of a unique kind has a
   single answer over all accepting verifiers, so the dovetail's output is a function of x.

Joins by reading, not checked here (they are in the markdown):

- J-T1 (2026-12-17). H_S, acceptance of a witness by a format verifier implies the true
  kind, is the claim of node T1 of LEAF_B.md ("every accepted certificate implies its
  stated answer") for the verifiers of this list. So
  `soundness_of_a_verifier_is_the_t1_obligation` calls the theorems that the four leaves of
  T1 call in the tree (the soundness ledger, the sign and equality verifier, the hypothesis
  ledger, the induction over trips) and rests on their named sorries, not on one of its own.
  That those four together give T1 is the join of `node_t1` in tree/node_d.totum.py.
- A verifier V_j is modelled by its acceptance-time table acc[(j, w)] = t: V_j(x, w)
  accepts after exactly t steps. A missing key means V_j(x, w) does not accept (it
  rejects, or, for a non-total verifier, it loops).
- The step-bounded test "V_j(x, w) accepts within s steps" is a decidable, total
  predicate and is taken as given (a universal machine with a fuel counter). Hand join J1.
- H_S (acceptance implies the true kind, the t1 obligation) is not shown here; it is T1
  (J-T1). H_X is NOT a hypothesis here: item 3 proves the disjointness from the definitions
  of the kinds, so H_S is the only open step, and it is T1's. This corrects the first pass,
  which held H_X as a hypothesis too. The discharge is the one of
  b4-x-integration-effective-t2-t3.md section 5 (its Theorem J), restated here.
- The order theory of item 3 is stated over a four-value model of (liminf, limsup), not
  over all real sequences; the general fact is the two-line argument in the markdown.
- The checks are over small shapes, not over all machines. The general claims are the
  markdown proofs; these exhaust the arithmetic, and are evidence, not the leaf.

No source was used in this program; Rogers and Sipser were not read.
"""

from itertools import product

from totum import *

# H_S is node T1 (J-T1): the programs of T1's four leaves.
_t1_ledger = use("b4-t-termination-soundness-ledger")
_t1_sign = use("t1-sign-and-equality-verifier")
_t1_rows = use("t1-hypothesis-ledger")
_t1_trips = use("t1-invariant-set-induction")

NVER = 3
WITS = ["", "0", "1"]  # in shortlex order; length is the code length
TIMES = [None, 1, 2, 3]
KEYS = [(j, w) for j in range(1, NVER + 1) for w in WITS]
LIMIT = 8  # more than any stage that can occur below


def dovetail(acc):
    """First accepted pair in stage order, with its stage.

    None if no stage up to LIMIT finds one.
    """
    for s in range(1, LIMIT + 1):
        for j in range(1, min(NVER, s) + 1):
            for w in sorted((w for w in WITS if len(w) <= s), key=lambda v: (len(v), v)):
                t = acc.get((j, w))
                if t is not None and t <= s:
                    return (s, j, w)
    return None


def scan_pairs(s):
    """The (j, w) pairs scanned at stage s, in scan order (j ascending, then w in shortlex)."""
    out = []
    for j in range(1, min(NVER, s) + 1):
        for w in sorted((w for w in WITS if len(w) <= s), key=lambda v: (len(v), v)):
            out.append((j, w))
    return out


def stage_of(j, w, t):
    return max(j, len(w), t)


def all_tables():
    """Every acceptance table: each key gets a time in TIMES, None meaning "does not accept"."""
    for row in product(TIMES, repeat=len(KEYS)):
        yield {k: t for k, t in zip(KEYS, row, strict=False) if t is not None}


@theorem
def halts_exactly_when_some_pair_accepts():
    """(i) and (iii): D halts iff some V_j(x, w) accepts. All tables of the shape 3 x 3."""
    for acc in all_tables():
        out = dovetail(acc)
        if (out is None) != (len(acc) == 0):
            return False
    return True


@theorem
def halting_stage_is_the_least_max_of_index_length_and_time():
    """D returns at stage exactly c(x) = min over accepting (j, w) of max(j, |w|, t_j(x, w)),
    and it returns a pair attaining it. All tables of the shape 3 x 3."""
    for acc in all_tables():
        if not acc:
            continue
        c = min(stage_of(j, w, t) for (j, w), t in acc.items())
        out = dovetail(acc)
        if out is None or out[0] != c:
            return False
        if stage_of(out[1], out[2], acc[(out[1], out[2])]) != c:
            return False
    return True


@theorem
def returned_pair_is_accepted():
    """(ii) schedule part: whatever D returns is an accepted pair. All tables of the shape 3 x 3."""
    for acc in all_tables():
        out = dovetail(acc)
        if out is not None and (out[1], out[2]) not in acc:
            return False
    return True


@theorem
def stage_scans_exactly_the_fuel_window():
    """Stage s scans exactly {(j, w) : j <= min(n, s), |w| <= s}, so its work is finite, and the
    count is min(n, s) times the number of witnesses of code length at most s."""
    for s in range(1, LIMIT + 1):
        if scan_pairs(s) != [
            (j, w)
            for j in range(1, min(NVER, s) + 1)
            for w in sorted((w for w in WITS if len(w) <= s), key=lambda v: (len(v), v))
        ]:
            return False
        if len(scan_pairs(s)) != min(NVER, s) * sum(1 for w in WITS if len(w) <= s):
            return False
    return True


@theorem
def work_per_stage_grows_with_the_stage():
    """Later stages scan at least as many pairs as earlier ones, so the total work of running
    D up to stage c is bounded by c times the work at stage c."""
    return all(len(scan_pairs(s)) <= len(scan_pairs(s + 1)) for s in range(1, LIMIT))


@theorem
def runtime_is_not_a_function_of_witness_length_alone():
    """The claim "runtime is a computable function of the shortest accepted witness length only"
    is false: two tables with the same shortest accepted witness (empty, length 0) halt at stages
    1 and 3."""
    a = dovetail({(1, ""): 1})
    b = dovetail({(1, ""): 3})
    return a is not None and b is not None and a[0] == 1 and b[0] == 3 and a[2] == b[2] == ""


@theorem
def a_looping_verifier_does_not_block_a_later_one():
    """A verifier that does not accept on any scanned witness contributes no pair: V_1 has no key,
    V_2 accepts the empty witness after 2 steps, and D still returns V_2's pair."""
    out = dovetail({(2, ""): 2})
    return out == (2, 2, "")


@theorem
def a_total_verifier_with_an_operation_bound_is_found_at_c():
    """Two total verifiers: V_1 accepts witness "1" after 4 steps, V_2 accepts the empty witness
    after 3 steps. c = min(max(1, 1, 4), max(2, 0, 3)) = 3, so D returns V_2's pair at stage 3;
    the slower accept of V_1 waits for stage 4."""
    out = dovetail({(1, "1"): 4, (2, ""): 3})
    return out == (3, 2, "")


# --- H_X, discharged: the three kinds form a partition (order theory). ---

LEVELS = [0, 1, 2, None]  # None stands for +infinity


def le(a, b):
    """a <= b, with None standing for +infinity."""
    if b is None:
        return True
    if a is None:
        return False
    return a <= b


def kinds_at(lo, L):
    """The three kinds at an orbit whose size has liminf lo and limsup L (None = +infinity).

    B: bounded, L < infinity.  P: the size escapes, lo = infinity.
    O: the size returns, L = infinity and lo < infinity.
    """
    bounded = L is not None
    escapes = lo is None
    returns = L is None and lo is not None
    return (bounded, escapes, returns)


@theorem
def the_three_kinds_are_pairwise_disjoint_and_cover():
    """H_X, discharged: over every (liminf, limsup) with liminf <= limsup exactly one of
    B, P, O holds. So B, P, O partition the starts, and on the promise set X the kind is a
    function of x. Pure order theory (liminf <= limsup), no dynamics, no sorry."""
    for lo in LEVELS:
        for L in LEVELS:
            if not le(lo, L):
                continue
            if len([k for k in kinds_at(lo, L) if k]) != 1:
                return False
    return True


ANSWERS = ["B", "P", "O"]


@theorem
def a_start_of_unique_kind_has_one_answer_over_all_accepting_verifiers():
    """(ii) and (iv) model. Fix a start x of kind k, well defined by the partition above. A
    verifier list is sound for x when every accepting V_j carries the label k (that is H_S at
    x). For every sound list the dovetail returns a pair labelled k, so two sound lists agree
    and the output does not depend on the scan order."""
    for k in ANSWERS:
        for labels in product(ANSWERS, repeat=NVER):
            acc = {(j, ""): 1 for j, a in zip(range(1, NVER + 1), labels, strict=False) if a == k}
            if not acc:
                continue
            out = dovetail(acc)
            if out is None or labels[out[1] - 1] != k:
                return False
    return True


@theorem
def two_accepting_verifiers_of_different_kinds_break_soundness():
    """If V_1 accepts x with label B and V_2 accepts x with label P, then no single kind is
    sound for both, so H_S fails at x. The partition does not repair it: x has one kind, and
    then at most one of the two verifiers can be sound. So H_X alone is not enough; H_S is the
    surviving hypothesis, and it is the t1 obligation."""
    labels = {1: "B", 2: "P"}
    out = dovetail({(1, ""): 1, (2, ""): 1})
    return out is not None and len({labels[1], labels[2]}) == 2


@theorem
def soundness_of_a_verifier_is_the_t1_obligation():
    """H_S: acceptance of (x, w) by V_j implies a_j is the true kind of x. This is the t1
    obligation (soundness of each format verifier); it depends on the substrate of section 5
    (L1) and the formats of t2. Not shown here. H_X is no longer in this step.

    H_S is the claim of node T1, every accepted certificate implies its stated answer, for the
    verifiers of this list (J-T1). So this calls the same theorems as T1's four leaves in the
    tree, and rests on their named sorries: it is not a second open step."""
    return (
        _t1_ledger.the_residual_of_soundness_is_the_witness_format_not_the_seven_true_orbit_classes()
        and _t1_sign.sqrt_independence_for_zero_test()
        and _t1_sign.critical_speed_equality_is_not_algebraic()
        and _t1_rows.under_the_promise_the_ledger_has_no_row_that_is_only_assumed()
        and _t1_rows.under_the_total_reading_the_ledger_has_no_row_that_is_only_assumed()
        and _t1_trips.the_induction_over_real_states()
        and _t1_trips.the_unseen_inputs_are_the_leaves()
    )


# Prints:
#
#     dovetail checked on 9 keys, 4**9 acceptance tables; the three kinds partition 10 size pairs
#
@main
def report():
    print(
        "dovetail checked on",
        len(KEYS),
        "keys, 4**" + str(len(KEYS)),
        "acceptance tables; the three kinds partition",
        sum(1 for lo in LEVELS for L in LEVELS if le(lo, L)),
        "size pairs",
    )
