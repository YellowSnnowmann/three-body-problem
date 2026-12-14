"""Micro-obligation g3070 for consumer T-M04 (child `T` under parent `D`).

Canonical micro-obligation g3070, serving consumer T-M04 of the child `T` under parent `D`.  The
ledger text was carried by the task as `OMITTED-LEDGER`: the exact row is in `shard-1.json` at
`gid g3070` (list index 177).  It reads:

    hypotheses: U = {B0,H1,P0}; A_1 = {B0,H1}, Q_1 = {B0}; A_2 = {B0,H1,P0}, Q_2 = {B0,P0};
                GOOD[B] = {B0}.
    conclusion: (Q_1 & Q_2) = {B0} subset GOOD[B] and (A_1 & A_2) = {B0,H1} subset GOOD[B] is
                false; so alpha holds and S+ fails.
    step:       Evaluate the two intersections and compare each with {B0}.

This is the finite set-algebraic row T-M04 of the T1 soundness case.  A composite verifier has
two components; component i accepts the set A_i and claims the property Q_i, both subsets of the
finite universe U.  alpha is (Q_1 & Q_2) subset GOOD[B], and S+ is (A_1 & A_2) subset GOOD[B]
where GOOD[B] is the set of starts of true kind B.  The row exhibits a composite whose claimed
properties already pin the kind (alpha holds) while the accept sets do not (S+ fails): acceptance
is strictly wider than the claimed property, so the missing hypothesis is sigma, not alpha.

What this program checks, exactly, on the given finite data:
  * the two intersections evaluate to {B0} and {B0,H1} respectively;
  * (Q_1 & Q_2) = {B0} = GOOD[B], so alpha holds;
  * (A_1 & A_2) = {B0,H1} is not a subset of {B0}, witnessed by H1, so S+ fails;
  * the conjunction "alpha holds and S+ fails", the exact conclusion;
  * every one of the three states of U is accounted for elementwise.

What this program does NOT claim:
  * It does not close T-M04's consumer, the child `T`, or its parent `D`.  It is candidate
    evidence for one finite row, not a strict closure.  No node is closed.
  * It does not model any dynamics.  U, A_i, Q_i and GOOD[B] are the finite data of the row; how
    the verifier's acceptance and claimed property are obtained from exact starts is outside this
    leaf and is not used.
  * There is no `sorry`, no hand join, no cited source, no composition with another leaf, no
    definite integral (A06), no trigonometry (A15), no wave-integral composition and no float.
  * No hidden desired conclusion in the givens: the hypotheses are only the six set definitions
    of the row.  "alpha holds and S+ fails" is computed from them, not assumed.

Joins made by reading (no program checks them): the identification of alpha with
(Q_1 & Q_2) subset GOOD[B] and of S+ with (A_1 & A_2) subset GOOD[B] is the row's own reading of
the T1 decomposition, taken from the ledger.  The set computation below depends on none of that
reading beyond the two formulas it evaluates.

All objects are exact: finite sets of three named states, compared by exact enumeration.  No
number is a float, and no symbol is an unknown, so there is nothing to approximate.
"""

from chemlean import *

# ================================================================================================
# 0. The finite data of the row, exactly as listed in its hypotheses.
# ================================================================================================

U = frozenset({"B0", "H1", "P0"})

A_1 = frozenset({"B0", "H1"})
Q_1 = frozenset({"B0"})

A_2 = frozenset({"B0", "H1", "P0"})
Q_2 = frozenset({"B0", "P0"})

GOOD_B = frozenset({"B0"})


# ================================================================================================
# 1. The hypotheses are the stated finite data, with no further assumption.
# ================================================================================================


@theorem
def g3070_the_antecedents_are_the_stated_finite_data():
    """U, A_i, Q_i and GOOD[B] are exactly the six sets of the row, all inside U.

    This records the antecedents and nothing else: it checks that the universe has the three
    named states and that each of the five subsets is the one the row lists.  The desired
    conclusion is not among these checks.
    """
    return (
        frozenset({"B0", "H1", "P0"}) == U
        and len(U) == 3
        and frozenset({"B0", "H1"}) == A_1
        and frozenset({"B0"}) == Q_1
        and frozenset({"B0", "H1", "P0"}) == A_2
        and frozenset({"B0", "P0"}) == Q_2
        and frozenset({"B0"}) == GOOD_B
        and A_1 <= U
        and Q_1 <= U
        and A_2 <= U
        and Q_2 <= U
        and GOOD_B <= U
    )


# ================================================================================================
# 2. The single step: evaluate the two intersections.
# ================================================================================================


@theorem
def g3070_the_claimed_properties_intersect_to_the_kind():
    """(Q_1 & Q_2) = {B0} = GOOD[B].

    Only B0 is claimed by both components.  H1 is claimed by neither property and P0 only by the
    second, so the intersection is the singleton {B0}, which is exactly the good set of kind B.
    """
    return frozenset({"B0"}) == (Q_1 & Q_2) and (Q_1 & Q_2) == GOOD_B


@theorem
def g3070_the_accept_sets_intersect_to_B0_and_H1():
    """(A_1 & A_2) = {B0,H1}.

    Both components accept B0 and H1; only the second accepts P0, so the intersection is
    {B0,H1}.  H1 is accepted although its kind is not B, which is where S+ will fail.
    """
    return frozenset({"B0", "H1"}) == (A_1 & A_2)


# ================================================================================================
# 3. Compare each intersection with {B0}.
# ================================================================================================


@theorem
def g3070_alpha_holds_for_this_composite():
    """(Q_1 & Q_2) <= GOOD[B]: the two claimed properties jointly pin the kind.

    The intersection is {B0} (the previous theorem), and {B0} is contained in {B0} = GOOD[B].
    """
    return (Q_1 & Q_2) <= GOOD_B


@theorem
def g3070_s_plus_fails_for_this_composite():
    """not ((A_1 & A_2) <= GOOD[B]): the accepted intersection leaves the kind.

    The intersection contains H1, and H1 is not in GOOD[B] = {B0}.  So the inclusion is false,
    with H1 the explicit witness.  No exhaustive search is needed: one witness refutes a subset
    statement.
    """
    accepted = A_1 & A_2
    return "H1" in accepted and "H1" not in GOOD_B and not (accepted <= GOOD_B)


@theorem
def g3070_alpha_holds_and_s_plus_fails():
    """The exact conclusion: alpha holds and S+ fails.

    alpha is (Q_1 & Q_2) <= GOOD[B] and S+ is (A_1 & A_2) <= GOOD[B].  The first is true and the
    second is false on the row's data.  This is the micro-implication the row states, proved
    directly from its own six set definitions.
    """
    return ((Q_1 & Q_2) <= GOOD_B) and not ((A_1 & A_2) <= GOOD_B)


# ================================================================================================
# 4. Every case: all three states of U, checked one by one.
# ================================================================================================


@theorem
def g3070_every_state_of_the_universe_is_accounted_for():
    """For each x in U, x is in (Q_1 & Q_2) iff x = B0, and in (A_1 & A_2) iff x is B0 or H1.

    U has exactly three states, so this covers every case of the two intersections.  It checks the
    same two evaluations elementwise: the property intersection is exactly {B0} and the accept
    intersection is exactly {B0,H1}.  Nothing is left to a side condition.
    """
    facts = tuple(
        (x in (Q_1 & Q_2)) == (x == "B0") and (x in (A_1 & A_2)) == (x in frozenset({"B0", "H1"}))
        for x in U
    )
    return len(facts) == 3 and all(facts)


@main
def g3070_checked():
    print(
        "g3070 checked: Q_1 & Q_2 =",
        sorted(Q_1 & Q_2),
        "; A_1 & A_2 =",
        sorted(A_1 & A_2),
        "; alpha holds, S+ fails",
    )
