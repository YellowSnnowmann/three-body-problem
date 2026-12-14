"""Micro-obligation g2797 for T1-10 (see m2-g2797.md).

Consumer: T1 ("every accepted certificate implies its stated answer"), row T1-10 of
`m1-extract-t1.md`.  Ledger entry: undefined; the exact statement is the one supplied for
this leaf, and it is row T1-10 of that extraction.

Exact hypotheses:
    Q_assert subset GOOD[k];
    Q_support subset U.
Exact conclusion:
    Q_assert cap Q_support subset GOOD[k].
Single step:
    x in Q_assert cap Q_support implies x in Q_assert subset GOOD[k].

Here `U` is the six-state universe `{B0, P0, O0, H1, E0, Z0}` and `GOOD[B] = {B0}`,
`GOOD[P] = {P0}`, `GOOD[O] = {O0}` (Notation of `m1-extract-t1.md`, which was read).

Joins made by reading: none.  Every claim below is a finite subset, membership or
enumeration check over the six named states, run by chemlean itself.  There is no flow, no
real analysis, no cited paper, no float, no definite integral (A06), no trigonometry (A15),
no wave-integral composition, and no other leaf.  No `sorry`.
"""

from chemlean import *

# The six-state universe U and the kind sets GOOD[k] (Notation of `m1-extract-t1.md`).
STATES = ("B0", "P0", "O0", "H1", "E0", "Z0")
U = frozenset(STATES)
KIND_OF = {"B0": "B", "P0": "P", "O0": "O"}


def _good(k):
    """The starts of `X` whose kind is `k`: the conclusion set `GOOD[k]` for answer `k`."""
    return frozenset(s for s in STATES if KIND_OF.get(s) == k)


GOOD = {"B": _good("B"), "P": _good("P"), "O": _good("O")}


def _subsets(items):
    """Every subset of a finite tuple, as a tuple of frozensets (bit-mask enumeration)."""
    items = tuple(items)
    return tuple(
        frozenset(items[i] for i in range(len(items)) if (mask >> i) & 1)
        for mask in range(2 ** len(items))
    )


@theorem
def the_antecedent_data_is_the_stated_data():
    """`U` is the six-state universe and the three `GOOD[k]` are its single promised states.

    The two antecedents of g2797 are `Q_assert subset GOOD[k]` and `Q_support subset U`.
    Neither antecedent mentions the meet `Q_assert cap Q_support`; the desired conclusion is
    not among the data.  Non-vacuity: `U` has six distinct states and every `GOOD[k]` is a
    nonempty subset of it.
    """
    return (
        len(STATES) == len(set(STATES)) == 6
        and frozenset({"B0", "P0", "O0", "H1", "E0", "Z0"}) == U
        and GOOD["B"] == frozenset({"B0"})
        and GOOD["P"] == frozenset({"P0"})
        and GOOD["O"] == frozenset({"O0"})
        and GOOD["B"] != frozenset()
        and GOOD["B"] <= U
        and GOOD["P"] <= U
        and GOOD["O"] <= U
    )


@theorem
def the_asserting_property_is_an_operand_of_the_meet():
    """`Q_assert cap Q_support subset Q_assert` for every pair of subsets of `U`.

    Exhaustive over all 64 x 64 pairs.  This is the set-theoretic engine of the single
    step: a meet lies below each of its operands, in particular below the asserting
    property `Q_assert`.  No hypotheses on the pair are needed; the pair ranges over all
    subsets of `U`, and some pairs have a nonempty meet, so the statement is not vacuous.
    """
    subs = _subsets(STATES)
    pairs = 0
    nonempty_meets = 0
    for q_assert in subs:
        for q_support in subs:
            pairs += 1
            meet = q_assert & q_support
            if meet:
                nonempty_meets += 1
            if not (meet <= q_assert):
                return False
    return pairs == len(subs) * len(subs) == 64 * 64 and nonempty_meets > 0


@theorem
def every_element_of_the_meet_is_an_element_of_good_b():
    """The single step, elementwise, for kind `B`.

    For every state `x` of `U`, every `Q_assert` and every `Q_support` with
    `Q_assert subset GOOD[B]` and `Q_support subset U`: if `x` is in the meet then `x` is in
    `Q_assert`, and `Q_assert subset GOOD[B]` then puts `x` in `GOOD[B]`.  Exhaustive over
    all states and all antecedent-satisfying pairs; at least one witness fires, so no case
    is dropped and the check is not vacuous.
    """
    subs = _subsets(STATES)
    fired = 0
    for q_assert in subs:
        if not (q_assert <= GOOD["B"]):
            continue
        for q_support in subs:
            if not (q_support <= U):
                continue
            for x in STATES:
                if x in (q_assert & q_support):
                    fired += 1
                    if not (x in q_assert and x in GOOD["B"]):
                        return False
    return fired > 0


@theorem
def every_asserting_property_below_the_kind_keeps_the_meet_below_the_kind():
    """`Q_assert subset GOOD[k]` and `Q_support subset U` imply
    `Q_assert cap Q_support subset GOOD[k]`.

    Exhaustive over all three kinds and all 64 x 64 pairs of subsets of the six-state
    universe, keeping every pair that satisfies exactly the two antecedent conditions.  No
    case is dropped, no antecedent beyond the two stated ones is assumed, and the number of
    antecedent-satisfying pairs with a nonempty meet is counted so the implication is not
    vacuous.
    """
    subs = _subsets(STATES)
    antecedents = 0
    nonempty_meets = 0
    for k in ("B", "P", "O"):
        for q_assert in subs:
            for q_support in subs:
                hypotheses = (q_assert <= GOOD[k]) and (q_support <= U)
                if not hypotheses:
                    continue
                antecedents += 1
                meet = q_assert & q_support
                if meet:
                    nonempty_meets += 1
                if not (meet <= GOOD[k]):
                    return False
    return antecedents > 0 and nonempty_meets > 0


@theorem
def g2797():
    """The micro-implication: under exactly the antecedent data,

    `Q_assert cap Q_support subset GOOD[k]` for every kind `k`.

    For each `k in {B, P, O}` and every pair `(Q_assert, Q_support)` of subsets of `U` that
    satisfies `Q_assert subset GOOD[k]` and `Q_support subset U`, the meet is below
    `GOOD[k]`.  The conclusion is not assumed among the antecedents; it is checked for all
    12288 pairs (3 kinds x 64 asserting sets x 64 support sets), of which the
    antecedent-satisfying ones are counted.
    """
    subs = _subsets(STATES)
    pairs_checked = 0
    antecedents = 0
    for k in ("B", "P", "O"):
        for q_assert in subs:
            for q_support in subs:
                pairs_checked += 1
                hypotheses = (q_assert <= GOOD[k]) and (q_support <= U)
                if hypotheses:
                    antecedents += 1
                    if not ((q_assert & q_support) <= GOOD[k]):
                        return False
    return pairs_checked == 3 * 64 * 64 == 12288 and antecedents > 0
