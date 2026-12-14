"""Leaf m2-g0138: micro-obligation g0138 (T2-M13): a returned pair carries the unique kind.

Source obligation: micro-obligation g0138, consumed by child T2 with consumer id T2-M13.  The
ledger row is T2-M13 in three_bodies/leaves/m1-extract-t2.md; the route it records is the
theorem `a_start_of_unique_kind_has_one_answer_over_all_accepting_verifiers` in
three_bodies/leaves/b4-t-termination-finite-validation-dovetail.chem.py.  That file was read
for the route name and the claim, and is not used as a dependency.

Exact hypotheses:
  (1) x has a unique kind k(x) (T2-M12: exactly one of B, P, O holds at x);
  (2) H_S(x): every accepting pair on x carries the label k(x);
  (3) D returns the pair (j, w) (T2-M05).
Exact conclusion:
  label(j, w) = k(x); every sound list returns label k(x), so the output is a function of x
  and independent of scan order.
Single step: the returned pair is accepting (T2-M06); apply H_S(x) at that pair.

Model.  A verifier list is an acceptance table acc[(j, w)] = t (V_j accepts witness w after
exactly t steps) together with a label labels[j] in {B, P, O}.  The dovetail D returns the first
accepting pair in the order of its halting stage max(j, |w|, t), ties broken by the scan order.
This is the finite model of the ledger's route: 3 verifiers, 2 witnesses, 6 keys, 4**6 schedules,
27 labelings.  H_S is carried at full strength over every accepting key of the table; the
conclusion is about the one key D returns.  The finite model is enumerated exactly below.

Joins made by reading, which no program here checks:

- The size-uniform step.  T2-M13 is a schema: for every start x, every sound list and every
  returned pair, the conclusion is the instance at the returned key of the universal H_S.  The
  program checks the implication exactly over the stated finite model and every one of its
  schedules, labelings, kinds and scan orders (3 verifiers, 2 witnesses).  That the same
  instantiation carries to lists of any size is the single logical step of the obligation, not a
  computed fact; it is named here and not smuggled into a `given`.
- T2-M06 (`the returned pair is accepting`) is used as the stated one-step antecedent and is
  also re-checked in the model by `the_returned_pair_is_accepting`.  No other obligation is used.
- T2-M12 (`unique kind`) enters only by fixing one k in {B, P, O}; the program does not re-prove
  the partition and takes the unique kind as the antecedent (1).

Sources: none outside the two ledger files above.  No paper was read, no A06/A15 step, no
wave-integral composition, no float.  Nothing rests on a source.
"""

from itertools import permutations, product

from chemlean import *

ANSWERS = ("B", "P", "O")  # the three kinds; k(x) is one of them by T2-M12
NVER = 3  # verifiers in the finite model
WITS = ("", "0")  # witnesses, shortlex; |""| = 0, |"0"| = 1
KEYS = tuple((j, w) for j in range(1, NVER + 1) for w in WITS)
TIMES = (None, 1, 2, 3)  # None means V_j(x, w) does not accept
LABELINGS = tuple(product(ANSWERS, repeat=NVER))
ORDERS = tuple(permutations(KEYS))  # every total scan order on the six keys


def stage_of(j, w, t):
    """The stage at which pair (j, w) can first be returned: max(j, |w|, t)."""
    return max(j, len(w), t)


def all_tables():
    """Every acceptance table on the six keys: each key gets a time in TIMES."""
    for row in product(TIMES, repeat=len(KEYS)):
        yield {(j, w): t for (j, w), t in zip(KEYS, row, strict=True) if t is not None}


def dovetail(acc, order=KEYS):
    """D: the first accepting pair in scan order among those of least halting stage.

    None when the table is empty, i.e. when no pair accepts and T2-M05 gives no return.
    """
    if not acc:
        return None
    least = min(stage_of(j, w, t) for (j, w), t in acc.items())
    for key in order:
        if key in acc and stage_of(key[0], key[1], acc[key]) == least:
            return key
    return None


def is_sound(acc, labels, k):
    """H_S at a list: every accepting pair carries the label k."""
    return all(labels[j - 1] == k for (j, w) in acc)


@theorem
def the_returned_pair_is_accepting():
    """T2-M06 in the model: every pair D returns is an accepting pair of its table.

    Over all 4**6 schedules.  This is the first half of the single step, re-checked rather
    than assumed.
    """
    for acc in all_tables():
        out = dovetail(acc)
        if out is not None and out not in acc:
            return False
    return True


@theorem
def the_returned_pair_is_accepting_in_every_scan_order():
    """T2-M06 survives every scan order: D still returns a member of the accepting table."""
    for acc in all_tables():
        for order in ORDERS:
            out = dovetail(acc, order)
            if out is not None and out not in acc:
                return False
    return True


@theorem
def every_accepting_pair_carries_the_kind_under_soundness():
    """H_S at full strength: if a list is sound for k, every accepting pair carries k.

    The conclusion of g0138 is the instance of this universal at the pair D returns.  When a
    table has two or more accepting pairs the antecedent is strictly stronger than that
    instance, so the conclusion is not hidden in the given.
    """
    for k in ANSWERS:
        for labels in LABELINGS:
            for acc in all_tables():
                if not is_sound(acc, labels, k):
                    continue
                for j, _w in acc:
                    if labels[j - 1] != k:
                        return False
    return True


@theorem
def every_sound_list_returns_the_kind():
    """g0138, first clause: unique kind k, H_S, and D returns (j, w) imply label(j, w) = k.

    Over every acceptance table and every labeling.  A table with an accepting pair off k is
    not sound and is excluded by the antecedent; an empty table has no return and is excluded by
    the antecedent `D returns`.
    """
    for k in ANSWERS:
        for labels in LABELINGS:
            for acc in all_tables():
                if not is_sound(acc, labels, k):
                    continue
                out = dovetail(acc)
                if out is None:
                    continue
                if labels[out[0] - 1] != k:
                    return False
    return True


@theorem
def the_output_label_is_independent_of_scan_order():
    """g0138, second clause, scan order: for every sound list and every one of the 720 scan
    orders, the pair D returns still carries k.  So the answer does not depend on scan order.

    Enumerated over every nonempty accepting subset of the six keys with every labeling.
    """
    for k in ANSWERS:
        for labels in LABELINGS:
            for mask in range(1 << len(KEYS)):
                subset = [KEYS[i] for i in range(len(KEYS)) if (mask >> i) & 1]
                if not subset:
                    continue
                if not all(labels[j - 1] == k for (j, w) in subset):
                    continue
                acc = {(j, w): 1 for (j, w) in subset}
                for order in ORDERS:
                    out = dovetail(acc, order)
                    if out is None or labels[out[0] - 1] != k:
                        return False
    return True


@theorem
def sound_lists_with_one_kind_give_one_answer():
    """g0138, second clause, function of x: across every sound list for a kind k, every
    returned answer label is k.  Different lists may return different pairs and schedules;
    the answer label is always k, so it is a function of x through k(x)."""
    seen = {k: set() for k in ANSWERS}
    for k in ANSWERS:
        for labels in LABELINGS:
            for acc in all_tables():
                if not is_sound(acc, labels, k):
                    continue
                out = dovetail(acc)
                if out is not None:
                    seen[k].add(labels[out[0] - 1])
    return all(seen[k] <= {k} for k in ANSWERS)


@theorem
def two_different_sound_lists_return_the_same_label():
    """A concrete witness that the returned pair may differ while the answer does not.

    x has kind B.  List 1 accepts (1, "") at t = 1 and returns (1, "").  List 2 accepts
    (2, "0") at t = 1 and returns (2, "0").  The pairs differ; both labels are B.
    """
    labels = ("B", "B", "B")
    one = dovetail({(1, ""): 1})
    two = dovetail({(2, "0"): 1})
    return (
        one == (1, "")
        and two == (2, "0")
        and one != two
        and is_sound({(1, ""): 1}, labels, "B")
        and is_sound({(2, "0"): 1}, labels, "B")
        and labels[one[0] - 1] == "B"
        and labels[two[0] - 1] == "B"
    )


@theorem
def g0138():
    """The micro-obligation as stated, self-contained.

    Unique kind k (T2-M12); H_S(x): every accepting pair carries k; D returns (j, w) (T2-M05).
    Over every acceptance table, every labeling, every kind and every scan order of the finite
    model, the returned pair carries k; every sound list returns label k; the answer is a
    function of x and independent of scan order.
    """
    # First clause: returned pair carries k.
    for k in ANSWERS:
        for labels in LABELINGS:
            for acc in all_tables():
                if not is_sound(acc, labels, k):
                    continue
                out = dovetail(acc)
                if out is None:
                    continue
                if labels[out[0] - 1] != k:
                    return False
    # Second clause, scan order.
    for k in ANSWERS:
        for labels in LABELINGS:
            for mask in range(1 << len(KEYS)):
                subset = [KEYS[i] for i in range(len(KEYS)) if (mask >> i) & 1]
                if not subset:
                    continue
                if not all(labels[j - 1] == k for (j, w) in subset):
                    continue
                acc = {(j, w): 1 for (j, w) in subset}
                for order in ORDERS:
                    out = dovetail(acc, order)
                    if out is None or labels[out[0] - 1] != k:
                        return False
    # Second clause, function of x: every sound answer label is the one kind k.
    for k in ANSWERS:
        for labels in LABELINGS:
            for acc in all_tables():
                if not is_sound(acc, labels, k):
                    continue
                out = dovetail(acc)
                if out is not None and labels[out[0] - 1] != k:
                    return False
    return True


# Prints:
#
#     g0138: 3 verifiers, 2 witnesses, 4**6 schedules, 27 labelings, 720 scan orders
#     sound lists return the unique kind, whatever pair and order D uses
#
@main
def report():
    print(
        "g0138:",
        NVER,
        "verifiers,",
        len(WITS),
        "witnesses, 4**" + str(len(KEYS)),
        "schedules,",
        len(LABELINGS),
        "labelings,",
        len(ORDERS),
        "scan orders",
    )
    print("sound lists return the unique kind, whatever pair and order D uses")
