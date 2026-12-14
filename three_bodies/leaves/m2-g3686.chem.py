"""Micro-obligation g3686 for consumer T1-06 (child T1, see m2-g3686.md).

Canonical micro-obligation g3686, serving child T1 (its ledger row T1-06).  The exact
hypotheses, and nothing else:

    A        = U
    H1 in U
    H1 notin GOOD[k]   for each k in {B, P, O}

The exact conclusion:

    EX(V_k) holds for every k in {B, P, O}
    S+(V_k) fails for every k in {B, P, O}

with the T1 notation of `m1-extract-t1.md` ("Notation"), carried here as definitions, not as
assumptions:

    EX(A, k) = GOOD[k] subset A      completeness: every kind-k start is accepted
    S+(A, k) = A subset GOOD[k]      soundness: every accepted start has kind k

Single step: GOOD[k] subset U; U not subset GOOD[k] because H1 in U minus GOOD[k].

Read the conclusion as the row it serves.  A is the accept-everything verifier: it accepts all
six named states.  Every good start of each kind is one of the six, so EX holds for every kind.
But U holds H1, which is of no kind, so U is not inside any GOOD[k] and S+ fails for every kind.
The single witness H1 lies in U and outside every GOOD[k].  This is the finite set computation of
row T1-06; the physical reading that some real verifier accepts every start is the consumer's and
is not claimed here.

What this program checks, exactly:
  * `the_six_named_states_and_the_good_sets_are_the_t1_model`: U is the six named starts and
    GOOD[B], GOOD[P], GOOD[O] are the three singleton kind sets, inside U and pairwise distinct.
  * `the_antecedents_are_exactly_as_stated`: A = U, H1 in U, and H1 not in GOOD[k] for each kind.
    This checks the hypotheses; it asserts no conclusion.
  * `the_membership_table_over_the_six_states_is_the_one_stated`: the full truth table, every
    state in every one of U, GOOD[B], GOOD[P], GOOD[O] and A.
  * `every_good_set_lies_inside_the_universe`: GOOD[k] subset U for each kind, pointwise over the
    universe.  This is the first half of the single step, and it is read off the model.
  * `every_good_start_is_accepted`: EX(A, k) for each kind, enumerated over the universe.
  * `the_hit_is_in_the_universe_and_outside_every_good_set`: H1 in A and H1 not in GOOD[k].
  * `the_accept_set_leaves_each_good_set`: S+(A, k) fails for each kind, with the witness H1 and
    the exact difference A minus GOOD[k].
  * `g3686`: both conclusions for all three kinds together.

What this program does NOT claim:
  * It does not prove any dynamical fact, that H1 is a real start, or that any repo composite has
    the accept set U. It proves the row T1-06 finite set computation only.
  * No `sorry`, no hand join, no cited source, no A06 or A15 route, no wave-integral composition,
    no float, and no hidden desired conclusion in the givens. The antecedents are exactly A = U,
    H1 in U and H1 not in GOOD[k]; EX and the failure of S+ are computed from the model, not
    assumed.

Joins by reading: none beyond the T1 notation EX(A, k) = GOOD[k] subset A and
S+(A, k) = A subset GOOD[k], which is the meaning of the conclusion itself. The six named states
and the singleton kind sets are the consumer's model, carried as ground sets; no flow, witness
format, or physical identification is used.
"""

from chemlean import *

# The six-state universe of the consumer's finite model.  E0 and Z0 are outside every GOOD[k];
# they are carried so the truth table below covers all six states, not only the four the sets
# name.
STATES = ("B0", "P0", "O0", "H1", "E0", "Z0")
U = frozenset(STATES)
KINDS = ("B", "P", "O")
GOOD = {
    "B": frozenset({"B0"}),
    "P": frozenset({"P0"}),
    "O": frozenset({"O0"}),
}

# The accept-everything verifier of the obligation: its accept set is the whole universe.
A_ACCEPT_ALL = frozenset(STATES)

# The memberships the micro-implication states, written independently of the frozensets above so
# `the_antecedents_are_exactly_as_stated` is a check and not a restatement.
EXPECTED_GOOD = {"B": ("B0",), "P": ("P0",), "O": ("O0",)}


def _members_of(states):
    """The named members of a set, in universe order."""
    return tuple(s for s in STATES if s in states)


def _outside(first, second):
    """The members of `first` that are not in `second`, enumerated over the universe."""
    return tuple(s for s in STATES if s in first and s not in second)


def _is_subset(first, second):
    """Whether every member of `first` is in `second`, checked pointwise on the universe."""
    return all(s in second for s in STATES if s in first)


def _sound(a, k):
    """S+(A, k): every accepted start has kind k."""
    return _is_subset(a, GOOD[k])


def _complete(a, k):
    """EX(A, k): every kind-k start is accepted."""
    return _is_subset(GOOD[k], a)


# --- The model and the antecedents ------------------------------------------------------------


@theorem
def the_six_named_states_and_the_good_sets_are_the_t1_model():
    """U = {B0, P0, O0, H1, E0, Z0}; GOOD[B] = {B0}, GOOD[P] = {P0}, GOOD[O] = {O0}.

    The six states are distinct and the three good sets are singletons, inside U and pairwise
    distinct.  This is the T1 model; it is the setting of the row, not a conclusion of it.
    """
    return (
        len(STATES) == 6
        and len(set(STATES)) == 6
        and frozenset({"B0", "P0", "O0", "H1", "E0", "Z0"}) == U
        and all(_members_of(GOOD[k]) == EXPECTED_GOOD[k] for k in KINDS)
        and all(GOOD[k] <= U for k in KINDS)
        and GOOD["B"] != GOOD["P"]
        and GOOD["P"] != GOOD["O"]
        and GOOD["O"] != GOOD["B"]
    )


@theorem
def the_antecedents_are_exactly_as_stated():
    """A = U; H1 in U; H1 notin GOOD[k] for each k in {B, P, O}.

    These are the three antecedent families of the micro-implication, checked one at a time.
    No desired conclusion is among them: neither EX nor the failure of S+ is asserted here.
    """
    return A_ACCEPT_ALL == U and "H1" in U and all("H1" not in GOOD[k] for k in KINDS)


@theorem
def the_membership_table_over_the_six_states_is_the_one_stated():
    """The full truth table over the six states: every state, in every one of the named sets.

    B0, P0, O0 are the three promise starts, one per kind; H1 is in U and A but in no GOOD[k];
    E0 and Z0 are in U and A but in no GOOD[k].  Every case is written down.
    """
    table = tuple(
        (
            s,
            s in U,
            s in GOOD["B"],
            s in GOOD["P"],
            s in GOOD["O"],
            s in A_ACCEPT_ALL,
        )
        for s in STATES
    )
    return table == (
        ("B0", True, True, False, False, True),
        ("P0", True, False, True, False, True),
        ("O0", True, False, False, True, True),
        ("H1", True, False, False, False, True),
        ("E0", True, False, False, False, True),
        ("Z0", True, False, False, False, True),
    )


# --- The single step: GOOD[k] subset U, and H1 in U minus GOOD[k] ------------------------------


@theorem
def every_good_set_lies_inside_the_universe():
    """GOOD[k] subset U for every kind, pointwise over the six states.

    This is the first half of the single step.  Each GOOD[k] is a singleton of a named state and U
    is the six named states, so every member of GOOD[k] is in U.
    """
    return all(_is_subset(GOOD[k], U) for k in KINDS) and all(
        _outside(GOOD[k], U) == () for k in KINDS
    )


@theorem
def the_hit_is_in_the_universe_and_outside_every_good_set():
    """H1 in U and H1 notin GOOD[k] for every kind.

    H1 is the single witness of the step: it lies in the accept set A = U and outside every
    GOOD[k], so it witnesses U not subset GOOD[k] for each kind.
    """
    return (
        "H1" in U
        and "H1" in A_ACCEPT_ALL
        and all("H1" not in GOOD[k] for k in KINDS)
        and all("H1" in _outside(A_ACCEPT_ALL, GOOD[k]) for k in KINDS)
    )


# --- The two conclusions, enumerated over the whole universe ----------------------------------


@theorem
def every_good_start_is_accepted():
    """EX(V_k) holds for every k: GOOD[k] subset A, enumerated over the six states.

    A is U and every GOOD[k] lies inside U, so each kind-k start has an accepted witness (the
    accept-everything verifier accepts it).
    """
    return all(_complete(A_ACCEPT_ALL, k) for k in KINDS) and all(
        _outside(GOOD[k], A_ACCEPT_ALL) == () for k in KINDS
    )


@theorem
def the_accept_set_leaves_each_good_set():
    """S+(V_k) fails for every k: A not subset GOOD[k], with the witness H1.

    The exact difference A minus GOOD[k] is listed for each kind; H1 is in every one of them, so
    the accept-everything verifier is unsound for every kind.
    """
    return (
        not _sound(A_ACCEPT_ALL, "B")
        and not _sound(A_ACCEPT_ALL, "P")
        and not _sound(A_ACCEPT_ALL, "O")
        and _outside(A_ACCEPT_ALL, GOOD["B"]) == ("P0", "O0", "H1", "E0", "Z0")
        and _outside(A_ACCEPT_ALL, GOOD["P"]) == ("B0", "O0", "H1", "E0", "Z0")
        and _outside(A_ACCEPT_ALL, GOOD["O"]) == ("B0", "P0", "H1", "E0", "Z0")
        and all("H1" in _outside(A_ACCEPT_ALL, GOOD[k]) for k in KINDS)
    )


# --- The obligation --------------------------------------------------------------------------


@theorem
def g3686():
    """The micro-implication g3686 in full.

    Antecedents: exactly A = U, H1 in U, and H1 notin GOOD[k] for each k in {B, P, O}.
    Conclusion: EX(V_k) holds and S+(V_k) fails, for every k in {B, P, O}.  EX is computed from
    GOOD[k] subset U; the failure of S+ from the witness H1 in U minus GOOD[k].  No conclusion is
    among the givens.
    """
    return (
        all(_complete(A_ACCEPT_ALL, k) for k in KINDS)
        and all(not _sound(A_ACCEPT_ALL, k) for k in KINDS)
        and all("H1" in _outside(A_ACCEPT_ALL, GOOD[k]) for k in KINDS)
    )


# Prints:
#
#     state  U      GOOD[B]  GOOD[P]  GOOD[O]  A
#     B0      True      True     False     False    True
#     P0      True     False      True     False    True
#     O0      True     False     False      True    True
#     H1      True     False     False     False    True
#     E0      True     False     False     False    True
#     Z0      True     False     False     False    True
#
#     A \ GOOD[B] = ['P0', 'O0', 'H1', 'E0', 'Z0']
#     A \ GOOD[P] = ['B0', 'O0', 'H1', 'E0', 'Z0']
#     A \ GOOD[O] = ['B0', 'P0', 'H1', 'E0', 'Z0']
#     EX holds for all kinds = True
#     S+ holds for all kinds = False
@main
def print_the_truth_table():
    print("state  U      GOOD[B]  GOOD[P]  GOOD[O]  A")
    for s in STATES:
        print(
            f"{s:<5}  {s in U!s:>5}  {s in GOOD['B']!s:>8}  {s in GOOD['P']!s:>8}  "
            f"{s in GOOD['O']!s:>8}  {s in A_ACCEPT_ALL!s:>6}"
        )
    print()
    for k in KINDS:
        print(f"A \\ GOOD[{k}] = {list(_outside(A_ACCEPT_ALL, GOOD[k]))}")
    print("EX holds for all kinds =", all(_complete(A_ACCEPT_ALL, k) for k in KINDS))
    print("S+ holds for all kinds =", all(_sound(A_ACCEPT_ALL, k) for k in KINDS))
