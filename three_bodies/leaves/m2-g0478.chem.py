"""Micro-obligation g0478 for T1-08 (see m2-g0478.md).

Consumer: T1 ("every accepted certificate implies its stated answer"), row T1-08 of
`m1-extract-t1.md`.  Ledger entry: undefined; the exact statement is the one supplied for
this leaf, and it is row T1-08 of that extraction.

Exact hypotheses:
    GOOD[B] = {B0};
    A_conf = Q_conf = {B0, H1};
    A_floor = Q_floor = {B0, P0, O0};
    A_support = U,  Q_support = {B0};
    with U the six-state universe {B0, P0, O0, H1, E0, Z0} (Notation of `m1-extract-t1.md`).
Exact conclusion:
    not (A_support subset Q_support)
    and cap_i A_i = {B0} subset GOOD[B].
Single step:
    compute {B0,H1} cap {B0,P0,O0} cap U = {B0};  U not subset {B0}.

Joins made by reading: one, and it is antecedent data only.  The universe
`U = {B0, P0, O0, H1, E0, Z0}` is read from the Notation of `m1-extract-t1.md` (read); it is
the value the hypothesis `A_support = U` names, not a mathematical step.  Every other claim is a
finite membership, intersection, subset or enumeration check over the six named states, run by
chemlean itself.  There is no flow, no real analysis, no cited paper, no float, no definite
integral (A06), no trigonometry (A15), no wave-integral composition, and no other leaf.  No
`sorry`.
"""

from chemlean import *

# The six-state universe U and the sets named in the antecedent.  U is the universe of the
# certificate state model (Notation of `m1-extract-t1.md`, which was read):
# U = {B0, P0, O0, H1, E0, Z0}.
STATES = ("B0", "P0", "O0", "H1", "E0", "Z0")
U = frozenset(STATES)

GOOD_B = frozenset({"B0"})

A_conf = frozenset({"B0", "H1"})
Q_conf = frozenset({"B0", "H1"})
A_floor = frozenset({"B0", "P0", "O0"})
Q_floor = frozenset({"B0", "P0", "O0"})
A_support = U
Q_support = frozenset({"B0"})


def _accept(*sets):
    """The accepted set of a composite: the intersection of its components' accept sets."""
    out = None
    for s in sets:
        out = s if out is None else (out & s)
    return frozenset() if out is None else out


def _subsets(items):
    """Every subset of a finite tuple, as a tuple of frozensets (bit-mask enumeration)."""
    items = tuple(items)
    return tuple(
        frozenset(items[i] for i in range(len(items)) if (mask >> i) & 1)
        for mask in range(2 ** len(items))
    )


@theorem
def the_antecedent_data_is_the_stated_data():
    """The data is exactly the antecedent list and nothing more.

    `GOOD[B]={B0}`, `A_conf=Q_conf={B0,H1}`, `A_floor=Q_floor={B0,P0,O0}`, `A_support=U`,
    `Q_support={B0}`, with `U` the six-state universe.  No conclusion is among these equalities.
    """
    return (
        frozenset({"B0"}) == GOOD_B
        and A_conf == Q_conf == frozenset({"B0", "H1"})
        and A_floor == Q_floor == frozenset({"B0", "P0", "O0"})
        and A_support == U
        and Q_support == frozenset({"B0"})
        and frozenset({"B0", "P0", "O0", "H1", "E0", "Z0"}) == U
    )


@theorem
def the_conf_and_floor_accept_sets_meet_in_B0():
    """`A_conf cap A_floor = {B0}`: the confinement and floor components share only `B0`."""
    return _accept(A_conf, A_floor) == frozenset({"B0"})


@theorem
def every_universe_containing_B0_keeps_the_intersection_at_B0():
    """For every subset `u` of the six states with `B0` in `u`, `A_conf cap A_floor cap u = {B0}`.

    Exhaustive over all 64 subsets.  This is the whole finite content of the first half of the
    single step; no case is dropped.  Non-vacuity: `U` itself contains `B0`.
    """
    seen = 0
    for u in _subsets(STATES):
        if "B0" in u:
            seen += 1
            if _accept(A_conf, A_floor, u) != frozenset({"B0"}):
                return False
    return seen > 0


@theorem
def every_universe_with_a_non_B0_state_is_not_below_B0():
    """For every subset `u` of the six states with an element outside `{B0}`, `not (u subset {B0})`.

    Exhaustive over all 64 subsets.  This is the second half of the single step for any universe
    that has more than the one state `B0`; it is what makes `A_support = U` fail `subset Q_support`.
    """
    target = frozenset({"B0"})
    witnesses = 0
    for u in _subsets(STATES):
        if u - target:
            witnesses += 1
            if u <= target:
                return False
    return witnesses > 0


@theorem
def H1_is_the_witness_that_support_is_not_below_its_claim():
    """`H1` lies in `U` and outside `Q_support = {B0}`, so `A_support = U` is not a subset of it."""
    return ("H1" in U) and ("H1" not in Q_support) and (len(U - Q_support) > 0)


@theorem
def the_accept_intersection_is_exactly_B0():
    """`A_conf cap A_floor cap A_support = {B0}`: the single step's computation."""
    return _accept(A_conf, A_floor, A_support) == frozenset({"B0"})


@theorem
def g0478():
    """The micro-implication: under exactly the antecedent data,

    `not (A_support subset Q_support)` and `cap_i A_i = {B0} subset GOOD[B]`.

    The accepted set of the three-component composite is `A_conf cap A_floor cap A_support`.
    The first conjunct uses the `H1` witness; the second computes the intersection and reads
    `GOOD[B] = {B0}`.  Neither conjunct is assumed among the antecedents.
    """
    accepted = _accept(A_conf, A_floor, A_support)
    return (
        (not (A_support <= Q_support))
        and (accepted == frozenset({"B0"}))
        and (accepted == GOOD_B)
        and (accepted <= GOOD_B)
    )
