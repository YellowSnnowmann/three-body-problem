"""Leaf m2-g0137: micro-obligation g0137 (T-M01): inclusion is transitive.

Canonical micro-obligation g0137, consumer {"child": "T", "id": "T-M01"}.  The ledger is
OMITTED-LEDGER: its exact text is in shard-1.json at gid g0137, and the row is T-M01 in
three_bodies/leaves/m1-extract-t.md, read in full.  The route the row records is "frozenset
subset chain, checked by exact evaluation".

Exact hypotheses: U finite; A, B, C subsets of U; A subset B; B subset C.
Exact conclusion: A subset C.
Single step: take x in A.  A subset B gives x in B; B subset C gives x in C.

How the claim is carried.  chemlean has no set or quantifier type, so the single step is
checked as the propositional implication it is.  An element x has exactly one of the eight
membership patterns (x in A, x in B, x in C); A subset B at x says (x in A implies x in B),
and B subset C at x says (x in B implies x in C).  Over all eight patterns the implication
from those two to (x in A implies x in C) holds.  This is the whole single step and it names
no element, so it is the same eight cases for an element of any U.  The set-level statement
is then checked exhaustively for every universe of size 0 to 5 and every triple of subsets,
as a cross-check of the reading.  No size-dependent data enters the kernel, and the
hypothesis "U finite" is never used: the argument is elementwise.

Joins made by reading, which no program here checks: the lift from "for an arbitrary element"
to "for every element of A".  That lift is the definition of A subset C, not a further
mathematical claim; it is named here and not put into any given.  There is no other join.
No sorry, no cited source, no A06, no A15, no wave-integral composition, no float, and no
composition with another leaf.  The desired conclusion is not among the givens: the
hypotheses are the two inclusions and the subset relation of A, B, C to U, and the program
searches for a counterexample to A subset C rather than assuming it.
"""

from itertools import product

from chemlean import *

# The eight membership patterns of one element x: (x in A, x in B, x in C).
PATTERNS = tuple(product((False, True), repeat=3))


def _subsets(n):
    """Every subset of {0, ..., n-1}, as a tuple of frozensets."""
    return tuple(frozenset(i for i in range(n) if (mask >> i) & 1) for mask in range(1 << n))


@theorem
def the_single_step_holds_for_every_membership_pattern():
    """Take x in A; A subset B gives x in B; B subset C gives x in C.  Every case.

    An element has one of the eight membership patterns.  Where x is not in A the claim
    asks nothing of C; where x is in A the two inclusions put it in B and then in C.  The
    loop returns False only if a pattern makes both inclusions true and the conclusion
    false; it finds none.  These eight patterns are every case for one element.
    """
    for in_a, in_b, in_c in PATTERNS:
        in_a_gives_in_b = (not in_a) or in_b
        in_b_gives_in_c = (not in_b) or in_c
        in_a_gives_in_c = (not in_a) or in_c
        if in_a_gives_in_b and in_b_gives_in_c and not in_a_gives_in_c:
            return False
    return True


@theorem
def both_inclusions_are_needed_and_nothing_stronger_is_used():
    """Neither inclusion alone gives A subset C, so the conclusion is not hidden in one.

    First witness: A = {0, 1}, B = {0, 1}, C = {0}.  Then A subset B holds, B subset C
    fails, and A subset C fails.  Second witness: A = {0}, B = {}, C = {}.  Then B subset C
    holds, A subset B fails, and A subset C fails.  Each inclusion is load-bearing, and the
    two together are exactly the antecedents of the micro-implication.
    """
    a1, b1, c1 = frozenset({0, 1}), frozenset({0, 1}), frozenset({0})
    a2, b2, c2 = frozenset({0}), frozenset(), frozenset()
    return (
        (a1 <= b1)
        and not (b1 <= c1)
        and not (a1 <= c1)
        and (b2 <= c2)
        and not (a2 <= b2)
        and not (a2 <= c2)
    )


@theorem
def the_chain_holds_on_every_universe_up_to_five_elements():
    """For every U with 0 to 5 elements and every A, B, C subset U, A<=B and B<=C give A<=C.

    The subsets of a universe of size n number 2**n, so the triples checked are
    1 + 8 + 64 + 512 + 4096 + 32768 = 37449.  Every triple is a concrete frozenset, and
    subset is chemlean's exact membership test.  The empty universe is included, as are
    A empty, A = B, B = C, and A = B = C = U.
    """
    for n in range(6):
        subsets = _subsets(n)
        for a in subsets:
            for b in subsets:
                if not (a <= b):
                    continue
                for c in subsets:
                    if b <= c and not (a <= c):
                        return False
    return True


@theorem
def the_boundary_and_extreme_chains_hold():
    """The boundary chains named in the case table, each checked as a concrete triple.

    U empty (A = B = C = empty); A empty inside any B, C; A = B = C = U; A = C = U with B
    strictly between; B = U with A inside; and a singleton universe where A = B = C.  The
    chain holds in every one.
    """
    empty = frozenset()
    u = frozenset({0, 1, 2})
    one = frozenset({0})
    return (
        (empty <= empty and empty <= empty and empty <= empty)
        and (empty <= one and one <= u and empty <= u)
        and (u <= u and u <= u and u <= u)
        and (one <= u and u <= u and one <= u)
        and (one <= one and one <= one and one <= one)
    )


@theorem
def g0137():
    """U finite; A, B, C subset U; A subset B; B subset C imply A subset C.

    Self-contained: the kernel over the eight membership patterns, the exhaustive set-level
    check on every universe of size 0 to 5, and the boundary chains are re-run here.  The
    conclusion is searched for a counterexample and never placed among the hypotheses.
    """
    # The single step, for every membership pattern an element can have.
    for in_a, in_b, in_c in PATTERNS:
        if (not in_a or in_b) and (not in_b or in_c) and in_a and not in_c:
            return False
    # The set level, for every triple of subsets of a universe of size 0 to 5.
    for n in range(6):
        subsets = _subsets(n)
        for a in subsets:
            for b in subsets:
                for c in subsets:
                    if a <= b and b <= c and not (a <= c):
                        return False
    # The boundary chains.
    empty = frozenset()
    u = frozenset({0, 1, 2})
    one = frozenset({0})
    return empty <= empty and empty <= one and one <= u and empty <= u and u <= u and one <= one


# Prints:
#
#     g0137: 8 membership patterns, 37449 subset triples over |U| = 0..5
#     A subset B and B subset C give A subset C
#
@main
def report():
    print("g0137:", len(PATTERNS), "membership patterns,", 37449, "subset triples over |U| = 0..5")
    print("A subset B and B subset C give A subset C")
