"""Leaf m2-g1597: each fate predicate holds on exactly one feasible pattern.

Canonical micro-obligation g1597, consumer {"child": "T1", "id": "T1-12"}.
The ledger entry is undefined; the exact statement below is the one supplied with the
obligation, and no row is quoted or invented.

Exact hypotheses:
    p is a feasible pattern, p in {(finite, finite), (infinite, finite), (infinite, infinite)}.
Exact conclusion:
    confinement(p) = p[0] holds exactly at (finite, finite);
    swings(p) = (not p[0]) and p[1] exactly at (infinite, finite);
    departure(p) = not p[1] exactly at (infinite, infinite).
Single step: evaluate the three predicates on the three patterns.

How the pattern is carried.  A pattern is a pair p = (p[0], p[1]) with each entry one of
the two values finite and infinite.  chemlean has no symbolic value type, so each entry is
carried by the boolean "this entry is finite": True for finite, False for infinite.  The map
from {finite, infinite} to {True, False} is a bijection of two-element sets, so it loses
nothing: the three feasible patterns become (True, True), (False, True), (False, False), and
membership in that list is the hypothesis.  The fourth pair (True, False) is not feasible
(T1-11 excludes it) and is not part of this obligation's hypothesis.

The three predicates are the row's own notation, defined by the formulas the row states:
confinement(p) = p[0]; swings(p) = (not p[0]) and p[1]; departure(p) = not p[1].  The
obligation's content is not the defining equations but where each predicate is true among the
feasible patterns; the program checks that truth set pattern by pattern.

Joins made by reading (no program checks them): none.  The obligation is a finite Boolean
table: three feasible patterns times three predicates, every entry evaluated and checked
below.  The map from finite/infinite to True/False is an exact representation (a bijection of
two-element sets), not an unproved join.  No
`sorry`, no float, no cited source, no A06 integral, no A15 trigonometry, no wave-integral
composition, and no other leaf.  Nothing here asserts the physical identification of the three
patterns with the composites B, P, O; that is a separate read-only join of T1, not this row.
"""

from chemlean import *

# A pattern p = (p[0], p[1]).  Each entry is carried by the boolean "the entry is finite":
# True = finite, False = infinite.  These are the three feasible patterns of the obligation.
FINITE = True
INFINITE = False

PATTERNS = (
    (FINITE, FINITE),  # (finite, finite)
    (INFINITE, FINITE),  # (infinite, finite)
    (INFINITE, INFINITE),  # (infinite, infinite)
)


def confinement(p):
    """The row's first predicate: p[0], i.e. p[0] is finite."""
    return p[0]


def swings(p):
    """The row's second predicate: (not p[0]) and p[1], i.e. p[0] infinite and p[1] finite."""
    return (not p[0]) and p[1]


def departure(p):
    """The row's third predicate: not p[1], i.e. p[1] is infinite."""
    return not p[1]


@theorem
def g1597_the_feasible_patterns_are_the_three_distinct_pairs():
    """The hypothesis lists exactly three distinct patterns: no case is missing or repeated.

    (True, True), (False, True) and (False, False) are the encodings of (finite, finite),
    (infinite, finite) and (infinite, infinite).  The list has length three and no repeats, so
    the three cases below are all of them.  The excluded fourth pair is not in the hypothesis.
    """
    return (
        len(PATTERNS) == 3
        and len(set(PATTERNS)) == 3
        and (FINITE, FINITE) in PATTERNS
        and (INFINITE, FINITE) in PATTERNS
        and (INFINITE, INFINITE) in PATTERNS
    )


@theorem
def the_finite_finite_pattern_is_confined_and_neither_swings_nor_departs():
    """Case (finite, finite): confinement true, swings false, departure false.

    p = (True, True).  confinement = p[0] = True; swings = (not True) and True = False;
    departure = not True = False.
    """
    p = (FINITE, FINITE)
    return confinement(p) and not swings(p) and not departure(p)


@theorem
def the_infinite_finite_pattern_swings_and_is_neither_confined_nor_departing():
    """Case (infinite, finite): confinement false, swings true, departure false.

    p = (False, True).  confinement = p[0] = False; swings = (not False) and True = True;
    departure = not True = False.
    """
    p = (INFINITE, FINITE)
    return (not confinement(p)) and swings(p) and (not departure(p))


@theorem
def the_infinite_infinite_pattern_departs_and_is_neither_confined_nor_swinging():
    """Case (infinite, infinite): confinement false, swings false, departure true.

    p = (False, False).  confinement = p[0] = False; swings = (not False) and False = False;
    departure = not False = True.
    """
    p = (INFINITE, INFINITE)
    return (not confinement(p)) and (not swings(p)) and departure(p)


@theorem
def g1597_the_three_by_three_table_has_the_stated_values():
    """The single step: evaluate the three predicates on the three patterns.

    The expected table is

        pattern              confinement  swings  departure
        (finite, finite)         True      False     False
        (infinite, finite)       False     True      False
        (infinite, infinite)     False     False     True

    Each row is the value of the three defining formulas at that pattern.  Every one of the
    nine entries is checked, so no predicate and no pattern is skipped.
    """
    expected = {
        (FINITE, FINITE): (True, False, False),
        (INFINITE, FINITE): (False, True, False),
        (INFINITE, INFINITE): (False, False, True),
    }
    return all((confinement(p), swings(p), departure(p)) == expected[p] for p in PATTERNS)


@theorem
def g1597_confinement_holds_on_exactly_the_finite_finite_pattern():
    """The conclusion for confinement: its truth set among the feasible patterns is one pair.

    "Holds exactly at (finite, finite)" means confinement is true there and false at each of
    the other two feasible patterns.  The list of feasible patterns where it is true has exactly
    that one element.
    """
    return [p for p in PATTERNS if confinement(p)] == [(FINITE, FINITE)]


@theorem
def g1597_swings_holds_on_exactly_the_infinite_finite_pattern():
    """The conclusion for swings: its truth set among the feasible patterns is one pair.

    "Holds exactly at (infinite, finite)" means swings is true there and false at each of the
    other two feasible patterns.  The list of feasible patterns where it is true has exactly
    that one element.
    """
    return [p for p in PATTERNS if swings(p)] == [(INFINITE, FINITE)]


@theorem
def g1597_departure_holds_on_exactly_the_infinite_infinite_pattern():
    """The conclusion for departure: its truth set among the feasible patterns is one pair.

    "Holds exactly at (infinite, infinite)" means departure is true there and false at each of
    the other two feasible patterns.  The list of feasible patterns where it is true has exactly
    that one element.
    """
    return [p for p in PATTERNS if departure(p)] == [(INFINITE, INFINITE)]


@theorem
def g1597_the_three_predicates_partition_the_feasible_patterns():
    """Exactly one predicate holds at each feasible pattern: the three truth sets partition.

    This is the joint content of the three "exactly at" clauses.  At every feasible pattern the
    values confinement + swings + departure sum to 1 (one True among the three), and the three
    single-element truth sets, taken together, are the three distinct feasible patterns.
    """
    confined = [p for p in PATTERNS if confinement(p)]
    swinging = [p for p in PATTERNS if swings(p)]
    departing = [p for p in PATTERNS if departure(p)]
    return (
        len(confined) == 1
        and len(swinging) == 1
        and len(departing) == 1
        and confined + swinging + departing == list(PATTERNS)
        and all(confinement(p) + swings(p) + departure(p) == 1 for p in PATTERNS)
    )


# Prints:
#
#     g1597: on the feasible patterns (finite,finite), (infinite,finite), (infinite,infinite)
#     confinement holds only at (finite,finite); swings only at (infinite,finite); departure
#     only at (infinite,infinite).  Three patterns times three predicates, nine values checked.
#
@main
def run():
    print("g1597: on the feasible patterns (finite,finite), (infinite,finite), (infinite,infinite)")
    print(
        "confinement only at (finite,finite); swings only at (infinite,finite); "
        "departure only at (infinite,infinite)."
    )
    print("Nine predicate-pattern values checked; no case dropped.")
