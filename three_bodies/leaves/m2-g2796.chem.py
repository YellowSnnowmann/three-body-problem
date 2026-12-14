"""Micro-obligation g2796 for consumer T1-05 (child T1, row T1-05 of m1-extract-t1.md).

The exact hypotheses, exactly those of the micro-implication:

    A = emptyset
    GOOD[k] != emptyset  for each k in {B, P, O}

The exact conclusion:

    S+(V_k) holds for every k in {B, P, O}
    EX(V_k) fails for every k in {B, P, O}

Single step: `emptyset subset GOOD[k]` is vacuous; `GOOD[k] not subset emptyset` since `GOOD[k]`
is nonempty.

The two predicates are the T1 notation of m1-extract-t1.md ("Notation"), carried here as their
definitions, not as assumptions:

    S+(A, k) = A subset GOOD[k]       soundness: every accepted start has kind k
    EX(A, k) = GOOD[k] subset A       completeness: every kind-k start is accepted

`GOOD[k]` is a set of certificate states, so it is a subset of the certificate state universe
`U = {B0, P0, O0, H1, E0, Z0}` (Notation of m1-extract-t1.md, read). That containment is the
typing of the notation, not an extra hypothesis. The main theorem ranges over every nonempty
subset of U for each of the three kinds, so it covers every possible nonempty `GOOD[k]` in the
model, for every k, at `A = emptyset`. The only hypotheses it uses are `A = emptyset` and
`GOOD[k] != emptyset`. The desired conclusions `A subset GOOD[k]` and `not (GOOD[k] subset A)`
are not among the givens anywhere.

JOINS MADE BY READING: one, and it is typing only. The universe `U` and the reading of `GOOD[k]`
as a set of states of that universe are taken from the Notation of `m1-extract-t1.md` (read); no
mathematical step rests on it, and the theorem is exhaustive over all nonempty subsets of U. No
`sorry`, no hand join, no cited paper, no float, no definite integral (A06), no trigonometry
(A15), no wave-integral composition, and no other leaf is used.
"""

from chemlean import *

# The six-state universe of the certificate state model (Notation of m1-extract-t1.md).
STATES = ("B0", "P0", "O0", "H1", "E0", "Z0")
U = frozenset(STATES)
KINDS = ("B", "P", "O")


def _subsets(items):
    """Every subset of a finite tuple, as a tuple of frozensets (bit-mask enumeration)."""
    items = tuple(items)
    return tuple(
        frozenset(items[i] for i in range(len(items)) if (mask >> i) & 1)
        for mask in range(2 ** len(items))
    )


def sound(accepted, good_set):
    """S+ for the kind whose good set is `good_set`: every accepted start has that kind.

    This is the definition `S+(A, k) = A subset GOOD[k]` with `good_set = GOOD[k]`.
    """
    return accepted <= good_set


def complete(accepted, good_set):
    """EX for the kind whose good set is `good_set`: every start of that kind is accepted.

    This is the definition `EX(A, k) = GOOD[k] subset A` with `good_set = GOOD[k]`.
    """
    return good_set <= accepted


@theorem
def the_universe_and_the_kinds_are_the_model_data():
    """The model data: `U = {B0,P0,O0,H1,E0,Z0}` and `kinds = {B,P,O}`.

    This is the Notation of m1-extract-t1.md, the typing of `GOOD[k]`, not a mathematical
    hypothesis. It asserts nothing about `A`, `GOOD[k]`, S+ or EX.
    """
    return (
        frozenset({"B0", "P0", "O0", "H1", "E0", "Z0"}) == U
        and len(STATES) == 6
        and len(set(STATES)) == 6
        and KINDS == ("B", "P", "O")
        and len(set(KINDS)) == 3
    )


@theorem
def the_stated_hypotheses_are_satisfiable_and_typed():
    """The hypothesis data, checked: `A = emptyset`, and each good set is a nonempty subset of U.

    The obligation states `A = emptyset` and `GOOD[k] != emptyset` for each of the three kinds.
    `A = emptyset` is checked directly. For the good sets, the check is that every subset of U
    that the main theorem will try is typed (`g subset U`) and that the nonempty ones exist: 63
    of the 64 subsets are nonempty. This confirms the hypothesis is satisfiable and not
    contradictory. Neither S+ nor EX is asserted here.
    """
    empty = frozenset()
    nonempty = tuple(g for g in _subsets(STATES) if g != empty)
    return (
        empty == frozenset()
        and len(empty) == 0
        and len(nonempty) == 63
        and all(g <= U and g != empty for g in nonempty)
    )


@theorem
def the_empty_accept_set_is_below_every_subset_of_the_universe():
    """First half of the single step, every case: `emptyset subset G` is vacuous.

    For every one of the 64 subsets G of U, S+ holds at `A = emptyset`: the empty set has no
    member that could lie outside G. This is checked for every G, so no good set is left out.
    """
    empty = frozenset()
    checked = 0
    for g in _subsets(STATES):
        checked += 1
        if not sound(empty, g):
            return False
    return checked == 64


@theorem
def every_nonempty_good_set_is_not_below_the_empty_accept_set():
    """Second half of the single step, every case: `G not subset emptyset` for nonempty G.

    For every one of the 63 nonempty subsets G of U, EX fails at `A = emptyset`: a nonempty G has
    a member, and that member is not in the empty set. The empty G is skipped because the
    hypothesis excludes it.
    """
    empty = frozenset()
    checked = 0
    for g in _subsets(STATES):
        if g == empty:
            continue
        checked += 1
        if complete(empty, g):
            return False
    return checked == 63


@theorem
def nonemptiness_is_what_makes_completeness_fail():
    """The nonemptiness hypothesis is used: at `GOOD[k] = emptyset`, EX would hold.

    `emptyset subset emptyset` is true, so `complete(empty, empty)` holds; every nonempty good
    set fails it. This is the excluded case `GOOD[k] = emptyset`, and it shows the hypothesis
    `GOOD[k] != emptyset` is exactly what rules out completeness. It is not part of the
    obligation and asserts nothing about the given data.
    """
    empty = frozenset()
    return complete(empty, empty) and all(
        not complete(empty, g) for g in _subsets(STATES) if g != empty
    )


@theorem
def g2796():
    """The micro-implication in full, over every case of the hypotheses.

    Hypotheses: `A = emptyset`, and `GOOD[k]` is a nonempty subset of U for each k in {B,P,O}.
    The theorem visits every triple of nonempty good sets (63 choices for each of the three
    kinds, 63**3 = 250047 triples). For each triple it checks both conclusions:
    `S+(V_k) = A subset GOOD[k]` holds for all three kinds, and
    `EX(V_k) = GOOD[k] subset A` fails for all three kinds. So for every k in {B,P,O} and every
    nonempty good set, soundness holds and completeness fails. No case is dropped.
    """
    empty = frozenset()
    nonempty = tuple(g for g in _subsets(STATES) if g != empty)
    triples = 0
    for good_b in nonempty:
        for good_p in nonempty:
            for good_o in nonempty:
                triples += 1
                good = {"B": good_b, "P": good_p, "O": good_o}
                if not all(sound(empty, good[k]) for k in KINDS):
                    return False
                if any(complete(empty, good[k]) for k in KINDS):
                    return False
    return triples == 63**3


# Prints:
#
#     empty accept set: A = {}
#     hypotheses typed: 63 nonempty good sets among 64 subsets of U
#     S+(A, G) holds for all 64 subsets G of U
#     EX(A, G) fails for all 63 nonempty subsets G of U
#     g2796 triples of nonempty good sets checked: 250047
@main
def print_the_counts():
    empty = frozenset()
    nonempty = tuple(g for g in _subsets(STATES) if g != empty)
    print("empty accept set: A =", set(empty))
    print(
        "hypotheses typed:",
        len(nonempty),
        "nonempty good sets among",
        len(_subsets(STATES)),
        "subsets of U",
    )
    print(
        "S+(A, G) holds for all",
        sum(1 for g in _subsets(STATES) if sound(empty, g)),
        "subsets G of U",
    )
    print(
        "EX(A, G) fails for all",
        sum(1 for g in nonempty if not complete(empty, g)),
        "nonempty subsets G of U",
    )
    print("g2796 triples of nonempty good sets checked:", len(nonempty) ** 3)
