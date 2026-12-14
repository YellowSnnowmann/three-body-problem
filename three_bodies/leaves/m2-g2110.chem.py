"""Micro-obligation g2110 for consumer T1-00 (child T1, see m2-g2110.md).

Canonical micro-obligation g2110, serving child T1 (its ledger row T1-00).  Exact hypotheses,
exactly those of the micro-implication:

    U       = {B0, P0, O0, H1, E0, Z0}
    GOOD[B] = {B0}
    GOOD[P] = {P0}
    GOOD[O] = {O0}
    X       = GOOD[B] cup GOOD[P] cup GOOD[O]
    HITS    = {H1}

Exact conclusion:

    GOOD[B], GOOD[P], GOOD[O] are pairwise disjoint and union X;
    X cap HITS = emptyset;
    H1, E0, Z0 notin X.

Single step: a finite membership check on the six named states.

How the finite sets are carried.  chemlean has no set type, so the six-state universe and the
named sets are exact ground frozensets; every membership, intersection, union, subset and
non-membership is computed by the program over that finite universe.  There is no unknown and
therefore no `given`: the antecedents are the six set definitions above, and the states E0 and
Z0 are written into the table rather than assumed absent.  Every theorem evaluates to an exact
boolean; no float, no approximation, and no case is left to a `sorry`.

The desired conclusion is not an antecedent.  `X` is written, as the notation defines it, as the
union of the three good sets; the pairwise disjointness of those sets, the emptiness of
`X cap HITS`, and the non-memberships of H1, E0, Z0 are all computed below and are not assumed.
The independent ground set `PROMISE` = {B0, P0, O0} checks that the union is exactly the three
promise starts and carries no fourth state.

Joins made by reading (no program checks them): none.  Every relation the conclusion asserts is
computed on the ground sets inside a theorem.  The naming of the six states, and the reading of
B0, P0, O0 as the kind-B, kind-P and kind-O promise starts, is the consumer's; no mathematical
step here rests on it.

What this program does NOT claim:
  * It does not prove S+ for any composite, nor the Chazy partition of the full promise set; it
    checks only the finite kind bookkeeping T1-00.
  * It does not prove any other row of T1, and it does not close T1 or B.
  * No `sorry`, no hand join, no cited source, no definite integral (A06), no trigonometry
    (A15), no wave-integral composition, and no float.
"""

from chemlean import *

# The six-state universe of the consumer's finite model.  E0 and Z0 lie outside every named set;
# they are carried so the truth table below covers all six states, not only the three in the
# promise.
STATES = ("B0", "P0", "O0", "H1", "E0", "Z0")

# Exactly the antecedents of the micro-implication: U and the named sets.  X is written as the
# notation defines it, the union of the three good sets.
GOOD_B = frozenset({"B0"})
GOOD_P = frozenset({"P0"})
GOOD_O = frozenset({"O0"})
X = GOOD_B | GOOD_P | GOOD_O
HITS = frozenset({"H1"})

# The independent ground set of promise starts: the three kinds and no other state.  It is not
# used to define X; it is a separate literal that the union check compares against.
PROMISE = frozenset({"B0", "P0", "O0"})

# The five named sets, in the order the truth table prints them.
ALL_NAMED = (
    ("GOOD[B]", GOOD_B),
    ("GOOD[P]", GOOD_P),
    ("GOOD[O]", GOOD_O),
    ("X", X),
    ("HITS", HITS),
)

# The memberships stated by the micro-implication, written independently of the frozensets above
# so `the_named_sets_have_the_given_memberships` is a check and not a restatement.
EXPECTED_MEMBERS = {
    "GOOD[B]": ("B0",),
    "GOOD[P]": ("P0",),
    "GOOD[O]": ("O0",),
    "X": ("B0", "P0", "O0"),
    "HITS": ("H1",),
}


def _members_of(states):
    """The named states of the universe that lie in a set, in universe order."""
    return tuple(s for s in STATES if s in states)


def _intersection(first, second):
    """The intersection, enumerated over the universe so every state is visited."""
    return frozenset(s for s in STATES if s in first and s in second)


def _union(first, second):
    """The union, enumerated over the universe so every state is visited."""
    return frozenset(s for s in STATES if s in first or s in second)


def _is_subset(first, second):
    """Whether every member of `first` is in `second`, checked pointwise on the universe."""
    return all(s in second for s in STATES if s in first)


def _outside(first, second):
    """The members of `first` that are not in `second`, enumerated over the universe."""
    return tuple(s for s in STATES if s in first and s not in second)


def _shape_is_the_six_state_universe():
    """U has six distinct states; every named set is a subset of U; E0, Z0 lie in none of them."""
    return (
        len(STATES) == len(set(STATES)) == 6
        and all(s in STATES for _, entry in ALL_NAMED for s in entry)
        and all("E0" not in entry and "Z0" not in entry for _, entry in ALL_NAMED)
    )


# --- The given sets, one membership at a time ------------------------------------------------


@theorem
def the_named_sets_have_the_given_memberships():
    """GOOD[B]={B0}; GOOD[P]={P0}; GOOD[O]={O0}; X={B0,P0,O0}; HITS={H1}.

    Each set is read out over the six-state universe and compared with the membership list the
    micro-implication states.  This is the antecedent, checked; it is not a conclusion.
    """
    return (
        all(_members_of(entry) == EXPECTED_MEMBERS[name] for name, entry in ALL_NAMED)
        and _shape_is_the_six_state_universe()
    )


@theorem
def the_membership_table_over_the_six_states_is_the_one_stated():
    """The full truth table over the six states: every state, in each of the five named sets.

    This writes down every case.  B0, P0 and O0 each lie in their own good set and in X, and in
    no other good set; H1 lies in HITS only; E0 and Z0 lie in none of the five sets.
    """
    table = tuple(
        (
            s,
            s in GOOD_B,
            s in GOOD_P,
            s in GOOD_O,
            s in X,
            s in HITS,
        )
        for s in STATES
    )
    return table == (
        ("B0", True, False, False, True, False),
        ("P0", False, True, False, True, False),
        ("O0", False, False, True, True, False),
        ("H1", False, False, False, False, True),
        ("E0", False, False, False, False, False),
        ("Z0", False, False, False, False, False),
    )


# --- Pairwise disjointness of the three promise sets ----------------------------------------


@theorem
def the_promise_sets_are_pairwise_disjoint():
    """GOOD[B], GOOD[P], GOOD[O] are pairwise disjoint.

    Each set is a single distinct state, so each of the three pairwise intersections is empty;
    every intersection is enumerated over the universe, so no pair is skipped.
    """
    return (
        _intersection(GOOD_B, GOOD_P) == frozenset()
        and _intersection(GOOD_B, GOOD_O) == frozenset()
        and _intersection(GOOD_P, GOOD_O) == frozenset()
    )


@theorem
def the_promise_sets_union_is_x():
    """GOOD[B] cup GOOD[P] cup GOOD[O] = X, and X is exactly the three promise starts.

    The union is computed over the universe; it equals X as the notation defines it, and it also
    equals the independent ground set {B0, P0, O0}, so it carries no fourth state.
    """
    return (
        _union(_union(GOOD_B, GOOD_P), GOOD_O) == X
        and X == PROMISE
        and _members_of(X) == ("B0", "P0", "O0")
    )


# --- The promise set meets no hit, escape or positive-energy state ---------------------------


@theorem
def the_promise_set_meets_no_hit():
    """X cap HITS = emptyset.

    HITS is {H1} and X is {B0, P0, O0}; the intersection, enumerated over the universe, is empty.
    """
    return _intersection(X, HITS) == frozenset() and not _is_subset(HITS, X)


@theorem
def the_hit_is_outside_the_promise():
    """H1 is not in X.  This is the witness that a confined-but-hitting start is not a promise."""
    return "H1" not in X and _outside(HITS, X) == ("H1",)


@theorem
def the_escape_and_positive_energy_states_are_outside_the_promise():
    """E0 and Z0 are not in X.

    E0 is the positive-speed escape and Z0 the energy >= 0 start; neither lies in any good set,
    and both are read out over the universe as the only states of U outside X besides H1.
    """
    rest = frozenset({"E0", "Z0"})
    return (
        "E0" not in X
        and "Z0" not in X
        and _outside(rest, X) == ("E0", "Z0")
        and _outside(STATES, X) == ("H1", "E0", "Z0")
    )


# --- The micro-implication in full -----------------------------------------------------------


@theorem
def g2110():
    """The micro-implication g2110 in full.

    Antecedents: exactly the six named sets above.  Conclusion: GOOD[B], GOOD[P], GOOD[O] are
    pairwise disjoint and union X; X cap HITS = emptyset; and H1, E0, Z0 are not in X.  Each
    conjunct is computed over the six-state universe; none of them is among the givens.
    """
    union_of_goods = _union(_union(GOOD_B, GOOD_P), GOOD_O)
    return (
        _intersection(GOOD_B, GOOD_P) == frozenset()
        and _intersection(GOOD_B, GOOD_O) == frozenset()
        and _intersection(GOOD_P, GOOD_O) == frozenset()
        and union_of_goods == X
        and _intersection(X, HITS) == frozenset()
        and "H1" not in X
        and "E0" not in X
        and "Z0" not in X
    )


# Prints:
#
#     state  GOOD[B]  GOOD[P]  GOOD[O]      X   HITS
#     B0        True    False    False   True  False
#     P0       False     True    False   True  False
#     O0       False    False     True   True  False
#     H1       False    False    False  False   True
#     E0       False    False    False  False  False
#     Z0       False    False    False  False  False
#
#     GOOD[B] | GOOD[P] | GOOD[O] = ['B0', 'P0', 'O0']
#     X & HITS = []
#     U \ X = ['H1', 'E0', 'Z0']
@main
def print_the_truth_table():
    print("state  GOOD[B]  GOOD[P]  GOOD[O]      X   HITS")
    for s in STATES:
        print(
            f"{s:<5}  {s in GOOD_B!s:>7}  {s in GOOD_P!s:>7}  "
            f"{s in GOOD_O!s:>7}  {s in X!s:>5}  {s in HITS!s:>5}"
        )
    print()
    print(
        "GOOD[B] | GOOD[P] | GOOD[O] =",
        list(_members_of(_union(_union(GOOD_B, GOOD_P), GOOD_O))),
    )
    print("X & HITS =", list(_members_of(_intersection(X, HITS))))
    print("U \\ X =", list(_outside(frozenset(STATES), X)))
