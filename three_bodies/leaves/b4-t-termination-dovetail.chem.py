"""Leaf b4-t-termination-dovetail: the dovetail is a semi-decision, its corrected runtime bound,
and the disjointness of the three kinds (H_X).

Serves node T2 of LEAF_B.md (the dovetail, residual r10) and the t-termination residual r28 (flow
runtime / the sensitivity of the bound to the machine descriptions). Kind: computability reduction.
It supersedes, for the schedule half, t2-dovetail-semidecision.md and the T_d row of
b4-t-termination-b4-exact-sound-dovetail-and-classification.md.

What the program CHECKS (no sorry, finite exact models only):

  C1  the schedule, for EVERY monotone acceptance predicate, not for one table: stage s finds
      (j, w) iff j <= s, |w| <= s and acc(j, w, s); D halts iff some pair is ever accepted, and the
      halt stage is min over accepted pairs of max(j, |w|, t(j, w)). The stage lemma is checked by
      comparing the scan's early return with an independent membership condition.
  C2  H_S => correctness, with the true kind coming from the partition of C6, not assumed: over
      every finite model (a start at each branch, verifier answers, an accepted-pair set meeting
      H_S), the dovetail's answer is the true kind and every accepted pair carries it.
  C3  without disjointness the dovetail's answer depends on the scan order; soundness alone does
      not fix it.
  C4  the refutation: for a fixed verifier that accepts the empty witness after t steps and nothing
      else, the halt stage is t while the shortest accepted witness has length 0 in every case. So
      no function of the witness length alone bounds the runtime.
  C5  the corrected count: the pair-tests before the halt stage c are at most
      sum_{s<=c} min(n, s) E(s) <= c min(n, c) E(c), a function of the stage and the shape alone.
  C6  H_X, PROVED: the three kinds are exhaustive and pairwise disjoint, two ways and their
      coincidence. (6a) the branch predicates (bounded / not-bounded-and-far / not-bounded-and-
      returning) are exactly one on each of the four branch combinations; (6b) the limsup/liminf
      classes (B: limsup finite; O: limsup infinite and liminf finite; P: liminf infinite) are
      exactly one on each feasible combination of (limsup, liminf) with liminf <= limsup; (6c) the
      two descriptions are the same function of the pair (bounded, never_back) = (limsup finite,
      liminf infinite). So each start has at most one kind.
  C7  the T3 obstruction as an equivalence over a finite domain: the dovetail is total on the domain
      iff every point has an accepted pair (coverage).

Named sorrys (each owned elsewhere; H_S is the hypothesis of the lemma):

  H_S_soundness_of_every_verifier              t1-hypothesis-ledger S+(V_j)  (T1)
  the_step_bounded_test_is_a_universal_simulation   the machine model: a total simulator with a
                                               fuel counter (a modelling assumption, J1)
  verifier_totality_and_flow_runtime_r28       b4-exact-validation-substrate E8 / Theorem 6 (r28)

H_X is NOT a sorry here: C6 shows it. What remains of it is one join made by reading, J7 in the
markdown (the repo's prose kinds are these formal predicates), a reading of
`r2-g9-t3-chazy-partition` (Lemma (a), proved) and `fact_what_is_left.chem.py`
(`the_split_is_by_plain_logic`, no sorry).

Joins made by reading (no program checks them): see the markdown of the same name. No float is
used; every number is exact.
"""

from itertools import product

from chemlean import *

KINDS = ("B", "P", "O")
WITNESSES = ("", "0", "1")  # a two-letter alphabet, length <= 1, in shortlex order
STAGES = (1, 2, 3)
N = 2  # number of verifiers
KEYS = [(j, w) for j in range(1, N + 1) for w in WITNESSES]
THRESHOLDS = (1, 2, 3, None)  # an acceptance threshold, None for "never accepts"


def accepts(thr, j, w, s):
    """acc(j, w, s): V_j accepts (x, w) within s steps. thr[(j, w)] = t means after t steps; a
    monotone predicate is exactly a threshold, since acc(j, w, s) iff t(j, w) <= s."""
    t = thr.get((j, w))
    return t is not None and t <= s


def stage_finds(thr, s):
    """Does the scan at stage s return an acceptance? (the dovetail's early return)."""
    for j in range(1, min(N, s) + 1):
        for w in [x for x in WITNESSES if len(x) <= s]:
            if accepts(thr, j, w, s):
                return True
    return False


def stage_condition(thr, s):
    """Is there a tested pair that accepts within s steps? (an independent membership condition)."""
    return any(
        j <= min(N, s) and len(w) <= s and accepts(thr, j, w, s)
        for j in range(1, N + 1)
        for w in WITNESSES
    )


def dovetail(thr, stages=STAGES):
    """D: for s in stages; for j = 1..min(N, s); for |w| <= s in shortlex; run V_j for s steps,
    return the first acceptance. Returns (stage, j, w) or None."""
    for s in stages:
        for j in range(1, min(N, s) + 1):
            for w in [x for x in WITNESSES if len(x) <= s]:
                if accepts(thr, j, w, s):
                    return (s, j, w)
    return None


def dovetail_order(thr, order, stages=STAGES):
    """The same with the verifier index run in a given order (to read off order dependence)."""
    for s in stages:
        for j in order:
            if j > s:
                continue
            for w in [x for x in WITNESSES if len(x) <= s]:
                if accepts(thr, j, w, s):
                    return (s, j, w)
    return None


def kind_of(bounded, never_back):
    """The three kinds of the classification, as the branches of its own case split (C6).

    kind 1 (B): the size is bounded. kind 2 (P): not bounded, and from some time on above the
    explicit size (the far body goes out for ever). kind 3 (O): not bounded, and back below the size
    each time.
    """
    if bounded:
        return "B"
    if never_back:
        return "P"
    return "O"


def class_of(sup_finite, inf_finite):
    """The three classes of r2-g9-t3-chazy-partition, as cases of (limsup size, liminf size) (C6).

    B: limsup finite. O: limsup infinite and liminf finite. P: liminf infinite. The pair
    (limsup finite, liminf infinite) is impossible, since liminf <= limsup.
    """
    if sup_finite and not inf_finite:
        return None  # liminf = infinity but limsup finite: forbidden by liminf <= limsup
    if sup_finite:
        return "B"
    if inf_finite:
        return "O"
    return "P"


# ---- C1: the schedule, for every monotone acceptance predicate ----------------------------


@theorem
def the_schedule_finds_exactly_the_eventually_accepted_pairs():
    """For all 4**6 threshold assignments (i.e. every monotone acceptance predicate on the shape
    N=2, |w|<=1, stages 1..3): the scan at stage s finds a pair iff some tested pair accepts within
    s steps; D halts iff some pair is ever accepted; the halt stage is min over accepted pairs of
    max(j, |w|, t(j, w)); and the returned pair is accepted."""
    for row in product(THRESHOLDS, repeat=len(KEYS)):
        thr = dict(zip(KEYS, row, strict=True))
        for s in STAGES:
            if stage_finds(thr, s) != stage_condition(thr, s):
                return False
        out = dovetail(thr)
        accepted = [(j, w) for (j, w) in KEYS if thr[(j, w)] is not None]
        if (out is None) != (len(accepted) == 0):
            return False
        if out is None:
            continue
        if (out[1], out[2]) not in accepted:
            return False
        if out[0] != min(max(j, len(w), thr[(j, w)]) for (j, w) in accepted):
            return False
    return True


# ---- C2: correctness given H_S, with the kind from the partition of C6 --------------------


@theorem
def accepted_pairs_inherit_the_sound_answer_given_H_S():
    """Every finite model at a point: the point is at one branch (bounded, never_back) with true
    kind kind_of; verifiers have answers ans; an accepted-pair set that meets H_S (an accepted pair
    carries the true kind). Then the dovetail's answer is the true kind, and every accepted pair on
    the point carries it. Exhaustive over 4 branches * 3**2 answers * 2**6 accepted sets."""
    for bounded in (False, True):
        for never_back in (False, True):
            truekind = kind_of(bounded, never_back)
            for ans in product(KINDS, repeat=N):
                for bits in product((0, 1), repeat=len(KEYS)):
                    acc = {k for k, b in zip(KEYS, bits, strict=True) if b}
                    if not all(ans[j - 1] == truekind for (j, w) in acc):
                        continue  # H_S
                    if len({ans[j - 1] for (j, w) in acc}) > 1:
                        return False
                    thr = dict.fromkeys(acc, 1)  # each accepted pair accepts at step 1
                    out = dovetail(thr)
                    if out is not None and ans[out[1] - 1] != truekind:
                        return False
    return True


# ---- C3: H_X is needed (order dependence) -------------------------------------------------


@theorem
def without_disjointness_the_answer_depends_on_the_order():
    """One point, two verifiers of different answers both accepting. Scanning j = 1 then 2 returns
    verifier 1's answer; scanning 2 then 1 returns verifier 2's answer. So soundness alone (H_S)
    does not fix the output; the disjointness of the kinds (C6) is what does."""
    thr = {(1, ""): 2, (2, ""): 2}
    up = dovetail_order(thr, [1, 2])
    down = dovetail_order(thr, [2, 1])
    return up is not None and down is not None and up[1] == 1 and down[1] == 2


# ---- C4: the refutation of a witness-length-only runtime ----------------------------------


@theorem
def runtime_is_not_a_function_of_the_shortest_witness_length():
    """For every t in 1..6: one verifier accepts the empty witness after t steps and no other. The
    shortest accepted witness has length 0 in every case, yet the halt stage is t. So the halt stage
    (hence the runtime) is not a function of |w| alone."""
    stages = []
    for t in range(1, 7):
        thr = {(1, ""): t}
        out = dovetail_order(thr, [1], stages=tuple(range(1, 9)))
        if out is None or out[0] != t or out[2] != "":
            return False
        if min(len(w) for (j, w) in thr) != 0:
            return False
        stages.append(out[0])
    return len(set(stages)) == len(stages)


# ---- C5: the corrected count --------------------------------------------------------------


def count_witnesses(s):
    return len([w for w in WITNESSES if len(w) <= s])


def tests_full(c):
    """Every test the stages 1..c would run if each stage ran to its end."""
    return sum(min(N, s) * count_witnesses(s) for s in range(1, c + 1))


def count_tests(thr):
    """Tests actually run up to and including the one that returns."""
    seen = 0
    for s in STAGES:
        for j in range(1, min(N, s) + 1):
            for w in [x for x in WITNESSES if len(x) <= s]:
                seen += 1
                if accepts(thr, j, w, s):
                    return seen, (s, j, w)
    return seen, None


@theorem
def work_before_the_halting_stage_is_a_function_of_the_stage():
    """For every table: the tests run are at most those of the full stages 1..c, and for every c the
    full count is at most c * min(N, c) * E(c) with E(c) the number of witnesses of length <= c. So
    the scheduler's work is bounded by a function of the halt stage c(x) and the shape alone, not of
    which table."""
    for row in product(THRESHOLDS, repeat=len(KEYS)):
        thr = dict(zip(KEYS, row, strict=True))
        seen, out = count_tests(thr)
        if out is None:
            continue
        if seen > tests_full(out[0]):
            return False
        if seen > out[0] * min(N, out[0]) * count_witnesses(out[0]):
            return False
    return all(tests_full(c) <= c * min(N, c) * count_witnesses(c) for c in STAGES)


# ---- C6: H_X, proved: the three kinds are a partition of the domain ------------------------


@theorem
def the_three_kinds_partition_the_domain():
    """6a. On each of the four branch combinations (bounded, never_back), exactly one kind holds:
    the branch predicates are exhaustive and pairwise disjoint."""
    for bounded in (False, True):
        for never_back in (False, True):
            members = []
            if bounded:
                members.append("B")
            if (not bounded) and never_back:
                members.append("P")
            if (not bounded) and (not never_back):
                members.append("O")
            if len(members) != 1 or members[0] != kind_of(bounded, never_back):
                return False
    return True


@theorem
def the_limsup_liminf_kinds_partition_the_size_function():
    """6b. On each feasible combination of (limsup finite, liminf finite) with liminf <= limsup,
    exactly one of the limsup/liminf classes holds. This re-derives Lemma (a) of
    r2-g9-t3-chazy-partition (its program `the_cover_is_the_case_split`)."""
    for sup_finite in (False, True):
        for inf_finite in (False, True):
            if sup_finite and not inf_finite:
                continue  # liminf <= limsup forbids liminf infinite with limsup finite
            members = []
            if sup_finite:
                members.append("B")
            if (not sup_finite) and inf_finite:
                members.append("O")
            if (not sup_finite) and (not inf_finite):
                members.append("P")
            if len(members) != 1 or members[0] != class_of(sup_finite, inf_finite):
                return False
    return True


@theorem
def the_two_descriptions_are_the_same_kinds():
    """6c. The branch description and the limsup/liminf description are the same function of the
    start, once (bounded, never_back) = (limsup finite, liminf infinite). The combination
    (bounded, never_back) = (true, true) is infeasible, since never_back (the size stays above the
    explicit size from some time on) already makes the size unbounded. So the two partitions
    coincide, and each start has at most one kind."""
    for bounded in (False, True):
        for never_back in (False, True):
            if bounded and never_back:
                continue  # infeasible: an unbounded size is not bounded
            if kind_of(bounded, never_back) != class_of(bounded, not never_back):
                return False
    return True


@theorem
def the_three_kinds_are_pairwise_disjoint_on_the_domain():
    """C6 in one place (this is H_X, proved): because the branch predicates are a partition (6a),
    they are the limsup/liminf classes (6b, 6c), and a partition gives at most one member, every
    start in the domain has at most one true kind."""
    return (
        the_three_kinds_partition_the_domain()
        and the_limsup_liminf_kinds_partition_the_size_function()
        and the_two_descriptions_are_the_same_kinds()
    )


# ---- C7: the T3 obstruction as an equivalence ---------------------------------------------


@theorem
def totality_on_a_finite_domain_needs_a_witness_at_every_point():
    """C1 gives, at a point, that D halts iff the point has an accepted pair. Lift it over a finite
    domain. For every domain of up to four points and every vector of point-coverages, D is total on
    the domain (halts at every point) iff every point is covered. A point with a witness is the
    predicate that accepts the empty witness at step 1; a point without, the empty predicate. This
    is the T3 obstruction (coverage) at finite size."""
    for size in range(5):
        for covered in product((False, True), repeat=size):
            dones = []
            for has in covered:
                thr = {(1, ""): 1} if has else {}
                dones.append(dovetail(thr) is not None)
            if all(dones) != all(covered):
                return False
    return True


# ---- named sorrys: the hypothesis and the external inputs ---------------------------------


@theorem
def H_S_soundness_of_every_verifier():
    """H_S: for every verifier V_j and every start x in the domain (no hit, E < 0, no positive-speed
    escape), acceptance of (x, w) by V_j implies that answer(j) is the true kind of x. This is
    S+(V_j) of t1-hypothesis-ledger (soundness on the promise, plus clearance). It is a hypothesis
    of the lemma, not shown here."""
    return sorry("H_S: t1 soundness S+(V_j) for every verifier; t1-hypothesis-ledger")


@theorem
def the_step_bounded_test_is_a_universal_simulation():
    """J1. In the machine model, "V_j(x, w) accepts within s steps" is a total, decidable predicate
    of (j, x, w, s): a universal machine with a fuel counter. This is a modelling assumption (the
    model is chosen so that such a total simulator exists), not a mathematical step. The program
    models it by a threshold, i.e. an arbitrary monotone acceptance predicate, and C1 checks the
    schedule for every one of them."""
    return sorry("J1: total fuel-bounded universal simulation (the machine model)")


@theorem
def verifier_totality_and_flow_runtime_r28():
    """r28: each V_j is total, with an explicit operation bound in (m, N, B, n)
    (b4-exact-validation-substrate E8 / Theorem 6). This supplies the per-step overhead term of F
    and removes the fuel counter. Not re-proved here."""
    return sorry("r28: total verifier with a flow-runtime bound; b4-exact-validation-substrate")


# ---- assembly -----------------------------------------------------------------------------


@theorem
def dovetail_is_a_semidecision():
    """The dovetail is a semi-decision for "a certificate exists": it is correct whenever it halts,
    and it halts iff some pair accepts. The halt stage is c(x) = min max(j, |w|, t_j(x, w)); the
    runtime is F(c(x), the machine descriptions), not a function of the witness length alone. The
    three kinds are a partition of the domain (H_X proved, C6). Conditional on H_S (correctness),
    the model (J1) and r28."""
    return (
        the_schedule_finds_exactly_the_eventually_accepted_pairs()
        and accepted_pairs_inherit_the_sound_answer_given_H_S()
        and without_disjointness_the_answer_depends_on_the_order()
        and runtime_is_not_a_function_of_the_shortest_witness_length()
        and work_before_the_halting_stage_is_a_function_of_the_stage()
        and the_three_kinds_are_pairwise_disjoint_on_the_domain()
        and totality_on_a_finite_domain_needs_a_witness_at_every_point()
        and H_S_soundness_of_every_verifier()
        and the_step_bounded_test_is_a_universal_simulation()
        and verifier_totality_and_flow_runtime_r28()
    )
