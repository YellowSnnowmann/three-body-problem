"""Exact finite check of the dovetail schedule, node T2 of LEAF_B.md.

Joins by reading, not checked by this program (they are in t2-dovetail-semidecision.md):
- A verifier is modelled by its acceptance time table: acc[(j, w)] = t means V_j(x, w) accepts after
  exactly t steps; a missing key means V_j(x, w) rejects or loops. This is the step-bounded
  simulation of a machine, taken as given (a universal machine with fuel).
- Soundness (t1) and the disjointness of the three answers are not modelled here. They are taken
  from b4-t-termination-finite-validation-dovetail (its J-kind and the reading of its four-value
  model are joined there): H_S is its open step `soundness_of_a_verifier_is_the_t1_obligation`,
  the same hypothesis; H_X is its theorem `the_three_kinds_are_pairwise_disjoint_and_cover`.
  So this leaf now rests on that leaf's J-kind and four-value model too (joins of this leaf).
  The old H_S here was only for the no-hit, E < 0 domain; the shared step has no domain
  limit, so this leaf now rests on the stronger form.
- The check is over all tables of a small shape, not over all machines. The general claim
  is the markdown proof; here only the schedule arithmetic is exhausted.
No source was used; Rogers and Sipser were not read.
"""

from itertools import product

from totum import *

_fvd = use("b4-t-termination-finite-validation-dovetail")

N = 2  # verifiers
WITS = ["", "0", "1"]  # witnesses in shortlex order; length is the code length
TIMES = [None, 1, 2, 3]
KEYS = [(j, w) for j in range(1, N + 1) for w in WITS]
LIMIT = 8  # more than any stage that can occur below


def dovetail(acc):
    """First accepted pair in stage order, with its stage; None if no stage up to LIMIT finds one."""
    for s in range(1, LIMIT + 1):
        for j in range(1, min(N, s) + 1):
            for w in sorted((w for w in WITS if len(w) <= s), key=lambda v: (len(v), v)):
                t = acc.get((j, w))
                if t is not None and t <= s:
                    return (s, j, w)
    return None


def stage_of(j, w, t):
    return max(j, len(w), t)


@theorem
def halts_exactly_when_some_pair_accepts():
    """(i) and (iii): all 4**6 tables."""
    for row in product(TIMES, repeat=len(KEYS)):
        acc = {k: t for k, t in zip(KEYS, row) if t is not None}
        out = dovetail(acc)
        if (out is None) != (len(acc) == 0):
            return False
    return True


@theorem
def halting_stage_is_the_least_max_of_index_length_and_time():
    """The stage at which D returns is min over accepting pairs of max(j, |w|, t), and the pair is
    the first at that stage in the scan order. All 4**6 tables."""
    for row in product(TIMES, repeat=len(KEYS)):
        acc = {k: t for k, t in zip(KEYS, row) if t is not None}
        if not acc:
            continue
        s_star = min(stage_of(j, w, t) for (j, w), t in acc.items())
        out = dovetail(acc)
        if out is None or out[0] != s_star:
            return False
        if stage_of(out[1], out[2], acc[(out[1], out[2])]) != s_star:
            return False
    return True


@theorem
def returned_pair_is_accepted():
    """(ii) schedule part: whatever D returns is an accepted pair. All 4**6 tables."""
    for row in product(TIMES, repeat=len(KEYS)):
        acc = {k: t for k, t in zip(KEYS, row) if t is not None}
        out = dovetail(acc)
        if out is not None and (out[1], out[2]) not in acc:
            return False
    return True


@theorem
def runtime_is_not_a_function_of_witness_length_alone():
    """Two tables with the same shortest accepted witness (empty, length 0) halt at stages 1 and 3."""
    a = dovetail({(1, ""): 1})
    b = dovetail({(1, ""): 3})
    return a is not None and b is not None and a[0] == 1 and b[0] == 3 and a[2] == b[2] == ""


@theorem
def a_looping_verifier_does_not_block_a_later_one():
    """V_1 loops on every witness (no key); V_2 accepts the empty witness after 2 steps."""
    out = dovetail({(2, ""): 2})
    return out == (2, 2, "")


@theorem
def sound_verifiers_with_disjoint_answers_agree():
    """(iv) schedule part, weak: when only one verifier accepts on x, D returns a pair of that
    verifier. This is close to trivial. It does not check H_X or H_S, which are the content of (iv)."""
    for row in product(TIMES, repeat=len(WITS)):
        for j in (1, 2):
            acc = {(j, w): t for w, t in zip(WITS, row) if t is not None}
            out = dovetail(acc)
            if out is not None and out[1] != j:
                return False
    return True


@theorem
def soundness_of_a_verifier_and_exclusivity_of_the_answers():
    """H_S and H_X, the hypotheses of (ii) and (iv). H_S, the t1 soundness of each V_j, is not
    shown: it is the one open step of b4-t-termination-finite-validation-dovetail, word for word
    the same hypothesis. H_X, that the three answers B, P, O are disjoint on the no-hit, E < 0
    domain, is shown there from the definitions of the kinds (bounded size; size tending to
    infinity; size unbounded but low again and again), by order theory on (liminf, limsup)."""
    return (
        _fvd.soundness_of_a_verifier_is_the_t1_obligation()
        and _fvd.the_three_kinds_are_pairwise_disjoint_and_cover()
    )
