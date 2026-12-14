"""Micro-obligation g3801 for consumer T1-09 (child T1, see m2-g3801.md).

Canonical micro-obligation g3801, serving child T1 (its ledger row T1-09).  Exact hypotheses,
exactly those of the micro-implication:

    GOOD[B] = {B0}
    A_conf  = {B0, H1}       Q_conf  = {B0}
    A_floor = {B0, H1, P0, O0}   Q_floor = {B0, P0, O0}

Exact conclusion:

    (Q_conf cap Q_floor) subset GOOD[B]
    and A_conf cap A_floor = {B0, H1} not subset GOOD[B], with H1 in that intersection.

Single step: compute Q_conf cap Q_floor = {B0} and A_conf cap A_floor = {B0, H1}; H1 notin
GOOD[B].

Read the conclusion as the row it serves.  Row T1-09 of m1-extract-t1.md is the finite fact
that the assembly alpha ((cap_i Q_i) subset GOOD[k]) holds on this two-component data while the
composite's accepted set A_conf cap A_floor leaves GOOD[B]: the conclusion-asserting confinement
component accepts H1, outside its own claimed property Q_conf, and the floor component accepts
H1 too, so the assembly accepts H1, outside GOOD[B].  That reading of the row is the consumer's;
this file checks only the finite set relations.

What this program checks, exactly, under those five given sets:
  * `the_named_sets_have_the_given_memberships`: the five sets have exactly the memberships
    listed above, one state at a time.
  * `the_membership_table_over_the_six_states_is_the_one_stated`: the full truth table over
    the six-state universe, so every case is written down.
  * `q_conf_and_q_floor_meet_at_the_promise_start_alone`: the first intersection is {B0}.
  * `a_conf_and_a_floor_meet_at_the_promise_start_and_the_hit`: the second intersection is
    exactly {B0, H1}.
  * `the_hit_is_not_a_promise_start`: H1 is not in GOOD[B], and (A_conf cap A_floor) minus
    GOOD[B] is exactly (H1,).
  * `the_hit_is_in_the_second_intersection`: H1 is a member of A_conf cap A_floor.
  * `the_q_conf_q_floor_intersection_lies_in_the_promise`: the first conclusion.
  * `the_a_conf_a_floor_intersection_is_not_inside_the_promise`: the second conclusion, with its
    witness H1.
  * `g3801`: the full micro-implication, and nothing else.

How the finite sets are carried.  chemlean has no set type, so the five sets are exact ground
frozensets over six named states; every membership, intersection, subset and non-subset is
computed by the program over that finite universe.  There is no unknown and therefore no
`given`: the antecedents are the five set definitions, and the states O0, E0 and Z0 are carried
into the table rather than left implicit.  Every theorem evaluates to an exact boolean; no
float, no approximation, and no case is left to a `sorry`.

Joins made by reading (no program checks them): none.  Every relation the conclusion asserts is
computed on the ground sets inside a theorem.  The naming of the six states, and the physical
reading of A_conf, Q_conf, A_floor, Q_floor, GOOD[B] as the consumer's components and
properties, are the consumer's; no mathematical step here rests on them.

What this program does NOT claim:
  * It does not prove S+ or sigma for any composite, nor any dynamical statement about H1; the
    existence of a real start with these accept sets is the consumer's.
  * It does not prove any other row of T1, nor close T1 or B.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.
"""

from chemlean import *

# The six-state universe of the consumer's finite model.  The states E0 and Z0 lie in no named
# set below; O0 lies in the two floor sets.  All are carried so the truth table covers the whole
# six-state model, not only the states the sets mention.
STATES = ("B0", "P0", "O0", "H1", "E0", "Z0")

# Exactly the antecedents of the micro-implication: the five given sets.
GOOD_B = frozenset({"B0"})
A_conf = frozenset({"B0", "H1"})
Q_conf = frozenset({"B0"})
A_floor = frozenset({"B0", "H1", "P0", "O0"})
Q_floor = frozenset({"B0", "P0", "O0"})

ALL_NAMED = (
    ("GOOD[B]", GOOD_B),
    ("A_conf", A_conf),
    ("Q_conf", Q_conf),
    ("A_floor", A_floor),
    ("Q_floor", Q_floor),
)

# The memberships stated by the micro-implication, written independently of the frozensets above
# so `the_named_sets_have_the_given_memberships` is a check and not a restatement.  They are
# compared as sets, so the check does not depend on the universe order.
EXPECTED_MEMBERS = {
    "GOOD[B]": frozenset({"B0"}),
    "A_conf": frozenset({"B0", "H1"}),
    "Q_conf": frozenset({"B0"}),
    "A_floor": frozenset({"B0", "H1", "P0", "O0"}),
    "Q_floor": frozenset({"B0", "P0", "O0"}),
}


def _members_of(states):
    """The named states of the universe that lie in a set, in universe order."""
    return tuple(s for s in STATES if s in states)


def _intersection(first, second):
    """The intersection, enumerated over the universe so every state is visited."""
    return frozenset(s for s in STATES if s in first and s in second)


def _is_subset(first, second):
    """Whether every member of `first` is in `second`, checked pointwise on the universe."""
    return all(s in second for s in STATES if s in first)


def _outside(first, second):
    """The members of `first` that are not in `second`, enumerated over the universe."""
    return tuple(s for s in STATES if s in first and s not in second)


def _shape_is_the_six_state_universe():
    """Every element of every named set is one of the six states, and E0, Z0 are in none."""
    return all(s in STATES for _, entry in ALL_NAMED for s in entry) and all(
        "E0" not in entry and "Z0" not in entry for _, entry in ALL_NAMED
    )


# --- The given sets, one membership at a time ------------------------------------------------


@theorem
def the_named_sets_have_the_given_memberships():
    """GOOD[B] = {B0}; A_conf = {B0,H1}, Q_conf = {B0}; A_floor = {B0,H1,P0,O0},
    Q_floor = {B0,P0,O0}.

    Each set is read out over the six-state universe and compared with the membership list the
    micro-implication states.  This is the antecedent, checked; it is not a conclusion.
    """
    return (
        all(frozenset(_members_of(entry)) == EXPECTED_MEMBERS[name] for name, entry in ALL_NAMED)
        and _shape_is_the_six_state_universe()
    )


@theorem
def the_membership_table_over_the_six_states_is_the_one_stated():
    """The full truth table over the six states: every state, in every one of the five sets.

    This writes down every case.  B0 is in all five sets; P0 and O0 are in A_floor and Q_floor
    only; H1 is in A_conf and A_floor only; E0 and Z0 are in none.
    """
    table = tuple(
        (
            s,
            s in GOOD_B,
            s in A_conf,
            s in Q_conf,
            s in A_floor,
            s in Q_floor,
        )
        for s in STATES
    )
    return table == (
        ("B0", True, True, True, True, True),
        ("P0", False, False, False, True, True),
        ("O0", False, False, False, True, True),
        ("H1", False, True, False, True, False),
        ("E0", False, False, False, False, False),
        ("Z0", False, False, False, False, False),
    )


# --- The two intersections the single step computes ------------------------------------------


@theorem
def q_conf_and_q_floor_meet_at_the_promise_start_alone():
    """Q_conf cap Q_floor = {B0}.

    Q_conf is {B0} and Q_floor is {B0,P0,O0}; their only common state is B0.
    """
    return _intersection(Q_conf, Q_floor) == frozenset({"B0"})


@theorem
def a_conf_and_a_floor_meet_at_the_promise_start_and_the_hit():
    """A_conf cap A_floor = {B0,H1}.

    A_conf is {B0,H1} and A_floor is {B0,H1,P0,O0}; their common states are B0 and H1.  This is
    the equality in the second conclusion, computed, not assumed.
    """
    return _intersection(A_conf, A_floor) == frozenset({"B0", "H1"})


# --- The memberships the single step uses ----------------------------------------------------


@theorem
def the_hit_is_not_a_promise_start():
    """H1 is not in GOOD[B] = {B0}, and (A_conf cap A_floor) minus GOOD[B] = (H1,).

    This is the witness that the second intersection leaves the promise, and it is the only
    member that does.
    """
    meeting = _intersection(A_conf, A_floor)
    return "H1" not in GOOD_B and _outside(meeting, GOOD_B) == ("H1",)


@theorem
def the_hit_is_in_the_second_intersection():
    """H1 is a member of A_conf cap A_floor, the intersection the conclusion names.

    A_conf contains H1 and A_floor contains H1, so the intersection does too; enumerated over
    the universe rather than read off the two frozensets directly.
    """
    meeting = _intersection(A_conf, A_floor)
    return "H1" in meeting and _members_of(meeting) == ("B0", "H1")


# --- The two conclusions, each enumerated over the whole universe -----------------------------


@theorem
def the_q_conf_q_floor_intersection_lies_in_the_promise():
    """(Q_conf cap Q_floor) subset GOOD[B]: the intersection {B0} has no member outside {B0}."""
    meeting = _intersection(Q_conf, Q_floor)
    return _is_subset(meeting, GOOD_B) and _outside(meeting, GOOD_B) == ()


@theorem
def the_a_conf_a_floor_intersection_is_not_inside_the_promise():
    """(A_conf cap A_floor) not subset GOOD[B], with the single witness H1.

    The intersection is exactly {B0,H1}; H1 is not in GOOD[B] = {B0}, so the intersection
    leaves the promise, and H1 is the only member that does.
    """
    meeting = _intersection(A_conf, A_floor)
    return (
        meeting == frozenset({"B0", "H1"})
        and "H1" in meeting
        and not _is_subset(meeting, GOOD_B)
        and _outside(meeting, GOOD_B) == ("H1",)
    )


# --- The micro-implication in full -----------------------------------------------------------


@theorem
def g3801():
    """The micro-implication g3801 in full.

    Antecedents: exactly the five given sets above.  Conclusion:
    (Q_conf cap Q_floor) subset GOOD[B] and A_conf cap A_floor = {B0,H1} not subset GOOD[B],
    with H1 in that intersection.  No desired conclusion is among the givens: the intersections
    and their memberships are computed from the five sets, and the subset and non-subset facts
    are enumerated over the universe.
    """
    meeting_q = _intersection(Q_conf, Q_floor)
    meeting_a = _intersection(A_conf, A_floor)
    return (
        _is_subset(meeting_q, GOOD_B)
        and meeting_a == frozenset({"B0", "H1"})
        and "H1" in meeting_a
        and not _is_subset(meeting_a, GOOD_B)
    )


# Prints:
#
#     state  GOOD[B]  A_conf  Q_conf  A_floor  Q_floor
#     B0        True    True    True     True     True
#     P0       False   False   False     True     True
#     O0       False   False   False     True     True
#     H1       False    True   False     True    False
#     E0       False   False   False    False    False
#     Z0       False   False   False    False    False
#
#     Q_conf cap Q_floor    = ['B0']
#     A_conf cap A_floor    = ['B0', 'H1']
#     (A_conf cap A_floor) \ GOOD[B] = ['H1']
#     H1 in A_conf cap A_floor = True
@main
def print_the_truth_table():
    print("state  GOOD[B]  A_conf  Q_conf  A_floor  Q_floor")
    for s in STATES:
        print(
            f"{s:<5}  {s in GOOD_B!s:>7}  {s in A_conf!s:>6}  {s in Q_conf!s:>6}  "
            f"{s in A_floor!s:>7}  {s in Q_floor!s:>7}"
        )
    print()
    print("Q_conf cap Q_floor    =", list(_members_of(_intersection(Q_conf, Q_floor))))
    print("A_conf cap A_floor    =", list(_members_of(_intersection(A_conf, A_floor))))
    print(
        "(A_conf cap A_floor) \\ GOOD[B] =",
        list(_outside(_intersection(A_conf, A_floor), GOOD_B)),
    )
    print("H1 in A_conf cap A_floor =", "H1" in _intersection(A_conf, A_floor))
