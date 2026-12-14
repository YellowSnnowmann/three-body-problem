"""Micro-obligation g1465 for consumer T1-07 (child T1; see m2-g1465.md).

The exact hypotheses, and nothing else:

    U        = {B0, P0, O0, H1, E0, Z0}
    GOOD[B]  = {B0},   GOOD[P] = {P0},   GOOD[O] = {O0}
    kinds    = {B, P, O}

The exact conclusion: the set

    { (S+(A, k), EX(A, k)) : A subset U, k in {B, P, O} }

equals {(True, True), (True, False), (False, True), (False, False)}.

The two predicates are the T1 notation of m1-extract-t1.md ("Notation"), and are carried here as
their definitions, not as assumptions:

    S+(A, k) = A subset GOOD[k]      soundness: every accepted start has kind k
    EX(A, k) = GOOD[k] subset A      completeness: every kind-k start is accepted

The single step is exactly the one the obligation names.  Exhibit four accept sets:

    A = GOOD[k]    gives S+ = True,  EX = True    (GOOD[k] subset GOOD[k])
    A = empty      gives S+ = True,  EX = False   (empty is a subset; GOOD[k] is not)
    A = U          gives S+ = False, EX = True    (U holds other kinds; GOOD[k] subset U)
    A = {P0}, k=B  gives S+ = False, EX = False   (P0 is not kind B; B0 is not in {P0})

A pair of booleans has only the four values, so these witnesses make the pair set exactly the
four.  The program checks the four witnesses, the four-value upper bound, and the exhaustive
equality over all 2^6 subsets of U and all three kinds.

Joins made by reading: none.  The program is a finite membership computation on the six named
states.  No `sorry`, no hand join, no float, no cited source, no A06, no A15, no wave-integral
composition, no composition dependency on another leaf, and no hidden desired conclusion is
placed among the definitions.
"""

from chemlean import *

STATES = ("B0", "P0", "O0", "H1", "E0", "Z0")
U = frozenset(STATES)
KINDS = ("B", "P", "O")
GOOD = {
    "B": frozenset({"B0"}),
    "P": frozenset({"P0"}),
    "O": frozenset({"O0"}),
}


def accept_sets():
    """Every subset of U, one per six-bit mask.  There are 2^6 = 64 of them."""
    return tuple(
        frozenset(STATES[i] for i in range(len(STATES)) if (mask >> i) & 1)
        for mask in range(2 ** len(STATES))
    )


def sound(a, k):
    """S+(A, k): every accepted start is of kind k."""
    return a <= GOOD[k]


def complete(a, k):
    """EX(A, k): every kind-k start is accepted."""
    return GOOD[k] <= a


def pair(a, k):
    """The pair (S+(A, k), EX(A, k))."""
    return (sound(a, k), complete(a, k))


FOUR_PAIRS = {
    (True, True),
    (True, False),
    (False, True),
    (False, False),
}


@theorem
def the_six_named_states_and_the_good_sets_are_exactly_as_given():
    """The hypotheses in full: U is the six named starts, and GOOD[B], GOOD[P], GOOD[O] are the
    three singleton kind sets, contained in U and pairwise distinct."""
    return (
        len(STATES) == 6
        and len(set(STATES)) == 6
        and frozenset({"B0", "P0", "O0", "H1", "E0", "Z0"}) == U
        and GOOD["B"] == frozenset({"B0"})
        and GOOD["P"] == frozenset({"P0"})
        and GOOD["O"] == frozenset({"O0"})
        and all(GOOD[k] <= U for k in KINDS)
        and all(GOOD[k] != frozenset() for k in KINDS)
        and GOOD["B"] != GOOD["P"]
        and GOOD["P"] != GOOD["O"]
        and GOOD["O"] != GOOD["B"]
    )


@theorem
def there_are_exactly_sixty_four_accept_sets():
    """A subset U has 2^6 = 64 subsets; the program lists all of them, distinct and inside U."""
    subsets = accept_sets()
    return len(subsets) == 64 and len(set(subsets)) == 64 and all(a <= U for a in subsets)


# --- The four witnesses of the single step ------------------------------------------------------


@theorem
def a_good_set_is_sound_and_complete():
    """A = GOOD[k] gives (True, True) for every kind k."""
    return all(pair(GOOD[k], k) == (True, True) for k in KINDS)


@theorem
def the_empty_accept_set_is_sound_and_incomplete():
    """A = empty gives (True, False) for every kind k: sound vacuously, and incomplete because
    every GOOD[k] is nonempty."""
    empty = frozenset()
    return all(pair(empty, k) == (True, False) for k in KINDS)


@theorem
def the_whole_universe_is_unsound_and_complete():
    """A = U gives (False, True) for every kind k: complete because GOOD[k] is inside U, and
    unsound because U contains starts of the other kinds (and H1, E0, Z0)."""
    return all(pair(U, k) == (False, True) for k in KINDS)


@theorem
def a_start_of_another_kind_is_unsound_and_incomplete():
    """A = {P0} with k = B gives (False, False): P0 is not a kind-B start, and B0 is not in
    {P0}."""
    return pair(frozenset({"P0"}), "B") == (False, False)


@theorem
def the_four_witnesses_realize_the_four_pairs():
    """The single step, assembled: the four named accept sets realize four distinct pairs, one
    for each value a pair of booleans can take."""
    realized = (
        pair(GOOD["B"], "B"),
        pair(frozenset(), "B"),
        pair(U, "B"),
        pair(frozenset({"P0"}), "B"),
    )
    return (
        len(set(realized)) == 4
        and set(realized) == FOUR_PAIRS
        and realized[0] == (True, True)
        and realized[1] == (True, False)
        and realized[2] == (False, True)
        and realized[3] == (False, False)
    )


@theorem
def every_pair_of_booleans_is_one_of_the_four():
    """The upper bound: a pair of booleans has only the four values, so no other pair can occur."""
    return {(s, e) for s in (False, True) for e in (False, True)} == FOUR_PAIRS


# --- The obligation -----------------------------------------------------------------------------


@theorem
def g1465_the_pair_set_over_every_accept_set_and_kind_is_all_four():
    """Main claim: over all 64 accept sets A subset U and all three kinds k, the set of pairs
    (S+(A, k), EX(A, k)) is exactly the four pairs.  There are 192 evaluations; the witnesses
    supply all four pairs and the four-value upper bound leaves room for no others."""
    pairs = {pair(a, k) for k in KINDS for a in accept_sets()}
    evaluations = sum(1 for k in KINDS for a in accept_sets())
    return evaluations == 192 and pairs == FOUR_PAIRS and len(pairs) == 4


@theorem
def no_accept_set_and_kind_gives_a_pair_outside_the_four():
    """The contradiction form: no accept set and kind has a pair outside FOUR_PAIRS."""
    return all(pair(a, k) in FOUR_PAIRS for k in KINDS for a in accept_sets())
