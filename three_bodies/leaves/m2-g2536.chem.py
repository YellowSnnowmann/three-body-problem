"""Leaf m2-g2536: micro-obligation g2536 (T-M11): a returned pair carries the unique kind.

Canonical micro-obligation g2536, consumer {"child": "T", "id": "T-M11"}.  The ledger is
OMITTED-LEDGER: its exact text is in shard-1.json at gid g2536, and the row is T-M11 in
three_bodies/leaves/m1-extract-t.md, read in full.  The route that row records is
`a_start_of_unique_kind_has_one_answer_over_all_accepting_verifiers` in
three_bodies/leaves/b4-t-termination-finite-validation-dovetail.chem.py.  That file was read
for the route name and the claim, and is not used as a dependency.

Exact hypotheses:
  (1) x has the unique kind k(x) (T-M06: exactly one of B, P, O holds at x);
  (2) H_S(x): every accepting pair on x carries the label k(x);
  (3) D returns a pair (j, w) (T-M10).
Exact conclusion:
  label(j, w) = k(x).
Single step:
  the returned pair is accepting by T-M09; apply H_S(x) at that pair.

How the claim is carried.  The whole content of T-M11 is one finite logical step: the
universal H_S instantiated at the returned pair, then modus ponens against the acceptance of
that pair.  The program proves it twice.

  * The symbolic kernel.  The returned pair is described by two exact reals: its label
    `label`, and the one kind `kind = k(x)`.  The acceptance of the returned pair is an
    indicator `acc`, fixed to 1 by T-M09.  H_S at the returned pair says: if this pair is
    accepting then its label is the kind, and with `acc` an indicator that is the exact
    equation `acc * (label - kind)**2 == 0` (zero when `acc = 1` exactly for `label = kind`,
    and unconstrained when `acc = 0`).  From `acc = 1` and that equation, exact algebra gives
    `label = kind`.  This kernel mentions no table size, no list length and no enumeration, so
    it is uniform in every finite table.

  * A full-strength cross-check.  To show H_S is not narrowed to "the returned pair only", a
    finite model carries H_S at full strength over *every* accepting pair of an acceptance
    table (3 verifiers, 2 witnesses, 6 keys, 4**6 schedules, 27 labelings, 3 kinds).  The
    conclusion is re-derived there over every table, including tables whose accepting set
    strictly contains the returned pair, so the antecedent is strictly stronger than the
    returned-pair instance; the conclusion still holds.

The only step the kernel does not compute is the unfolding of "every accepting pair" to its
instance at the returned pair.  That unfolding is the meaning of the word "every" and is the
single step the obligation names, "apply H_S(x)"; it is not a further mathematical claim and
nothing else rests on it.  The desired conclusion is never a given: the givens are the
acceptance indicator and the squared-gap equation, and `label = kind` is derived from them.

Joins made by reading, which no program here checks: none of mathematical content beyond that
definitional unfolding.  No sorry, no cited source, no A06 (integral/FTC), no A15
(trigonometry), no wave-integral composition, no float, and no composition with another leaf.
T-M06 (the partition that makes k(x) a function) and T-M09/T-M10 (the dovetail returns an
accepting pair) enter only as the stated antecedents and are not re-proved.
"""

from itertools import product

from chemlean import *

# --------------------------------------------------------------------------------------------
# Part 1.  The propositional kernel: modus ponens, over all four truth rows.
# --------------------------------------------------------------------------------------------

# (P, Q) = (returned pair accepting, returned pair carries the kind).
ATOM_ROWS = ((False, False), (False, True), (True, False), (True, True))


def materially_implies(antecedent, consequent):
    """Material implication P => Q on booleans."""
    return (not antecedent) or consequent


@theorem
def the_single_step_is_modus_ponens_over_every_truth_row():
    """P => Q and P entail Q, over all four assignments to the two atoms.

    The four rows are every case of the propositional content.  No row makes both premises
    true and the conclusion false.
    """
    for accepting, on_kind in ATOM_ROWS:
        if materially_implies(accepting, on_kind) and accepting and not on_kind:
            return False
    return True


@theorem
def both_premises_are_needed():
    """Neither P => Q alone nor P alone entails Q; both together do.

    P = false, Q = false is a model of P => Q with Q false, so the implication alone is not
    enough.  P = true, Q = false is a model of P with Q false, so acceptance alone is not
    enough.  This is the two-premise table of the single step.
    """
    return (
        materially_implies(False, False)
        and not materially_implies(True, False)
        and materially_implies(True, True)
    )


@theorem
def the_modus_ponens_case_is_inhabited():
    """P = true, Q = true satisfies both premises and the conclusion: the step is not vacuous."""
    return materially_implies(True, True) and True and True


# --------------------------------------------------------------------------------------------
# Part 2.  The symbolic kernel: exact algebra on the returned pair, size-uniform.
# --------------------------------------------------------------------------------------------

# `acc` is the acceptance indicator of the returned pair (1 by T-M09), `label` is label(j, w),
# `kind` is the unique k(x).  Each is an arbitrary real: the kernel holds for every value.
acc = unknown("acc")
label = unknown("label")
kind = unknown("kind")


@theorem
def the_returned_pair_carries_the_kind():
    """T-M11, symbolic kernel: accepting plus H_S at the pair gives label = kind.

    For every real acc, label, kind: if acc = 1 and acc * (label - kind)**2 = 0, then
    label = kind.  The second given is H_S at the returned pair when acc is the indicator:
    accepting forces the squared gap to zero.  The conclusion is derived, not assumed.
    """
    with given(acc == 1, acc * (label - kind) ** 2 == 0):
        return show(label == kind)


@theorem
def an_accepting_off_kind_pair_cannot_be_sound():
    """The antecedent is load-bearing: accepting and off-kind makes the H_S equation false.

    With acc = 1 and label != kind the product is strictly positive, not zero.  So no
    assignment of the model satisfies the hypotheses and denies the conclusion.
    """
    with given(acc == 1, label != kind):
        return show(acc * (label - kind) ** 2 > 0)


@theorem
def the_encoding_is_exact_when_accepting():
    """With acc = 1 the H_S equation holds exactly in the on-kind case.

    Half one: acc = 1 and label = kind give the product zero.  Half two (the theorem above):
    acc = 1 and label != kind give the product above zero.  Together they pin the equation to
    the implication "accepting then on-kind" and nothing weaker.
    """
    with given(acc == 1, label == kind):
        return show(acc * (label - kind) ** 2 == 0)


# --------------------------------------------------------------------------------------------
# Part 3.  Full-strength cross-check: H_S over every accepting pair of an acceptance table.
# --------------------------------------------------------------------------------------------

KINDS = (0, 1, 2)  # the three kinds B, P, O, written as distinct exact integers
NVER = 3  # verifiers in the finite model
WITS = ("", "0")  # witnesses; |""| = 0 and |"0"| = 1
KEYS = tuple((j, w) for j in range(1, NVER + 1) for w in WITS)
TIMES = (None, 1, 2, 3)  # None means V_j does not accept this witness
LABELS = (0, 1, 2)  # each verifier claims one of the three kinds
LABELINGS = tuple(product(LABELS, repeat=NVER))


def stage(key, t):
    """The stage at which pair `key` can be returned: max(j, |w|, t)."""
    j, w = key
    return max(j, len(w), t)


def accepting_tables():
    """Every acceptance table on the six keys: each key gets a time in TIMES."""
    for row in product(TIMES, repeat=len(KEYS)):
        yield {key: t for key, t in zip(KEYS, row, strict=True) if t is not None}


def dovetail(table):
    """D: the accepting pair of least halting stage; None when no pair accepts."""
    if not table:
        return None
    least = min(stage(key, t) for key, t in table.items())
    for key in KEYS:
        if key in table and stage(key, table[key]) == least:
            return key
    return None


def is_sound(table, labels, kind):
    """H_S at full strength: every accepting pair of the table carries the one kind."""
    return all(labels[j - 1] == kind for (j, _w) in table)


@theorem
def the_returned_pair_is_accepting_in_every_table():
    """T-M09 in the model: any pair D returns belongs to the accepting table.

    Checked over all 4**6 = 4096 acceptance tables.  This re-checks the first half of the
    single step rather than assuming it.
    """
    for table in accepting_tables():
        out = dovetail(table)
        if out is not None and out not in table:
            return False
    return True


@theorem
def every_sound_table_returns_a_pair_of_the_kind():
    """The obligation in the finite model, over every table, labeling and kind.

    If H_S holds at full strength (every accepting pair carries `kind`) and D returns a pair,
    the returned pair carries `kind`.  The antecedent is strictly stronger than the returned
    pair's instance whenever the table has more than one accepting pair, and those tables are
    among the 3 x 27 x 4096 cases.
    """
    for k in KINDS:
        for labels in LABELINGS:
            for table in accepting_tables():
                if not is_sound(table, labels, k):
                    continue
                out = dovetail(table)
                if out is None:
                    continue
                if labels[out[0] - 1] != k:
                    return False
    return True


@theorem
def a_full_strength_antecedent_is_still_met():
    """A sound table with two accepting pairs exists, and D returns a pair of the kind.

    Both accepting pairs carry kind 0; the returned pair is (1, "") and its label is 0.  So
    the full-strength H_S case is inhabited and the conclusion is not vacuous.
    """
    labels = (0, 0, 0)
    table = {(1, ""): 1, (2, "0"): 1}
    out = dovetail(table)
    return (
        is_sound(table, labels, 0)
        and out == (1, "")
        and labels[out[0] - 1] == 0
        and len(table) == 2
    )


@theorem
def one_off_kind_accepting_pair_breaks_soundness():
    """A single off-kind accepting pair defeats H_S, so full strength is not decorative.

    Table {(1, ""): 1, (2, ""): 1}, labels (0, 1, 2), kind 0: verifier 2 accepts and claims
    kind 1, so the table is not sound for kind 0.  D returns (1, ""), whose label is 0, but
    H_S is false at this table.  The antecedent therefore ranges over more than the returned
    pair.
    """
    labels = (0, 1, 2)
    table = {(1, ""): 1, (2, ""): 1}
    out = dovetail(table)
    return (
        not is_sound(table, labels, 0)
        and out == (1, "")
        and labels[out[0] - 1] == 0
        and labels[2 - 1] == 1
    )


# --------------------------------------------------------------------------------------------
# Part 4.  The micro-obligation, self-contained.
# --------------------------------------------------------------------------------------------


@theorem
def g2536():
    """The micro-obligation as stated, self-contained.

    Hypothesis (1): the unique kind is a single value `kind` (fixing one k in {B, P, O}); the
    program does not re-prove the T-M06 partition, it takes the unique kind as antecedent.
    Hypothesis (2): H_S at full strength, carried in the finite model over every accepting pair
    and symbolically at the returned pair.
    Hypothesis (3): D returns a pair, so acc = 1 and the pair is accepting (T-M09).

    Conclusion: label(j, w) = k(x).  Both the size-uniform symbolic kernel and the exhaustive
    full-strength model are re-run here; neither conclusion is among the givens.
    """
    # The propositional kernel over every truth row.
    for accepting, on_kind in ATOM_ROWS:
        if materially_implies(accepting, on_kind) and accepting and not on_kind:
            return False
    # The full-strength model over every table, labeling and kind.
    for k in KINDS:
        for labels in LABELINGS:
            for table in accepting_tables():
                if not is_sound(table, labels, k):
                    continue
                out = dovetail(table)
                if out is None:
                    continue
                if labels[out[0] - 1] != k:
                    return False
    # The symbolic kernel at the returned pair: acceptance plus H_S gives label = kind.
    with given(acc == 1, acc * (label - kind) ** 2 == 0):
        return show(label == kind)


# Prints:
#
#     g2536: 4 truth rows, 3 kinds, 27 labelings, 4**6 = 4096 tables
#     the returned pair carries the unique kind k(x)
#
@main
def report():
    print(
        "g2536:",
        len(ATOM_ROWS),
        "truth rows,",
        len(KINDS),
        "kinds,",
        len(LABELINGS),
        "labelings,",
        "4**" + str(len(KEYS)),
        "=",
        4 ** len(KEYS),
        "tables",
    )
    print("the returned pair carries the unique kind k(x)")
