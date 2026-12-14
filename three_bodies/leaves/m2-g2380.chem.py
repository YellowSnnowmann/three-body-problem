"""Micro-obligation g2380 for consumer T1-04 (child T1, see m2-g2380.md).

Canonical micro-obligation g2380, serving child T1 (its ledger row T1-04).  Exact hypotheses,
exactly those of the micro-implication:

    GOOD[B] = {B0}
    A_1     = {B0, H1}      Q_1 = {B0}
    A_2     = {B0, H1, P0}  Q_2 = {B0, P0}

Exact conclusion:

    (Q_1 cap Q_2) subset GOOD[B]
    and A_1 not subset Q_1
    and (A_1 cap A_2) not subset GOOD[B]

Single step: compute Q_1 cap Q_2 = {B0}; H1 is in A_1 minus Q_1; H1 is in (A_1 cap A_2) minus
GOOD[B].

Read the conclusion as the row it serves.  Row T1-04 of m1-extract-t1.md is the finite fact
that the assembly condition alpha ((cap_i Q_i) subset GOOD[k]) holds on this two-component
data while format soundness sigma (A_i subset Q_i) fails: A_1 accepts H1, outside its claimed
property Q_1, and A_2 accepts H1 and P0, so the assembly A_1 cap A_2 accepts H1, outside
GOOD[B].  Thus alpha alone does not give S+, and sigma is a genuine separate obligation.  That
reading of the row is the consumer's; this file checks only the finite set relations.

What this program checks, exactly, under those five given sets:
  * `the_named_sets_have_the_given_memberships`: the five sets have exactly the memberships
    listed above, one state at a time.
  * `the_membership_table_over_the_six_states_is_the_one_stated`: the full truth table over
    the six-state universe, so every case is written down.
  * `q1_and_q2_meet_at_the_promise_start_alone`: the first intersection is {B0}.
  * `a1_and_a2_meet_at_the_promise_start_and_the_hit`: the second intersection is {B0, H1}.
  * `the_hit_is_not_in_the_claimed_property_of_the_first_component`,
    `the_hit_is_not_a_promise_start`: H1 is in A_1 minus Q_1 and in (A_1 cap A_2) minus GOOD[B].
  * `the_q1_q2_intersection_lies_in_the_promise`: the first conclusion.
  * `the_first_accept_set_is_not_inside_its_claimed_property`,
    `the_assembly_is_not_inside_the_promise`: the second and third conclusions, each with its
    witness H1.
  * `g2380`: the three conclusions together, and nothing else.

How the finite sets are carried.  chemlean has no set type, so the five sets are exact ground
frozensets over six named states; every membership, intersection, subset and non-subset is
computed by the program over that finite universe.  There is no unknown and therefore no
`given`: the antecedents are the five set definitions, and the states O0, E0 and Z0 are
written into the table rather than assumed absent.  Every theorem evaluates to an exact
boolean; no float, no approximation, and no case is left to a `sorry`.

Joins made by reading (no program checks them): none.  Every relation the conclusion asserts
is computed on the ground sets inside a theorem.  The naming of the six states, and the
physical reading of A_1, A_2, Q_1, Q_2, GOOD[B] as the consumer's components and properties,
are the consumer's; no mathematical step here rests on them.

What this program does NOT claim:
  * It does not prove S+ or sigma for any composite, nor any dynamical statement about H1; the
    existence of a real start with these accept sets is the consumer's.
  * It does not prove any other row of T1, nor close T1 or B.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.
"""

from chemlean import *

# The six-state universe of the consumer's finite model.  The states O0, E0 and Z0 are outside
# every named set; they are carried so the truth table below covers all six states, not only
# the three the sets mention.
STATES = ("B0", "P0", "O0", "H1", "E0", "Z0")

# Exactly the antecedents of the micro-implication: the five given sets.
GOOD_B = frozenset({"B0"})
A_1 = frozenset({"B0", "H1"})
Q_1 = frozenset({"B0"})
A_2 = frozenset({"B0", "H1", "P0"})
Q_2 = frozenset({"B0", "P0"})

ALL_NAMED = (
    ("GOOD[B]", GOOD_B),
    ("A_1", A_1),
    ("Q_1", Q_1),
    ("A_2", A_2),
    ("Q_2", Q_2),
)

# The memberships stated by the micro-implication, written independently of the frozensets
# above so `the_named_sets_have_the_given_memberships` is a check and not a restatement.  They
# are compared as sets, so the check does not depend on the universe order.
EXPECTED_MEMBERS = {
    "GOOD[B]": frozenset({"B0"}),
    "A_1": frozenset({"B0", "H1"}),
    "Q_1": frozenset({"B0"}),
    "A_2": frozenset({"B0", "H1", "P0"}),
    "Q_2": frozenset({"B0", "P0"}),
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
    """Every element of every named set is one of the six states, and O0, E0, Z0 are in none."""
    return all(s in STATES for _, entry in ALL_NAMED for s in entry) and all(
        "O0" not in entry and "E0" not in entry and "Z0" not in entry for _, entry in ALL_NAMED
    )


# --- The given sets, one membership at a time ------------------------------------------------


@theorem
def the_named_sets_have_the_given_memberships():
    """GOOD[B] = {B0}; A_1 = {B0,H1}, Q_1 = {B0}; A_2 = {B0,H1,P0}, Q_2 = {B0,P0}.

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

    This writes down every case.  B0 is in all five sets; P0 is in A_2 and Q_2 only; H1 is in
    A_1 and A_2 only; O0, E0 and Z0 are in none.
    """
    table = tuple(
        (
            s,
            s in GOOD_B,
            s in A_1,
            s in Q_1,
            s in A_2,
            s in Q_2,
        )
        for s in STATES
    )
    return table == (
        ("B0", True, True, True, True, True),
        ("P0", False, False, False, True, True),
        ("O0", False, False, False, False, False),
        ("H1", False, True, False, True, False),
        ("E0", False, False, False, False, False),
        ("Z0", False, False, False, False, False),
    )


# --- The two intersections the single step computes -----------------------------------------


@theorem
def q1_and_q2_meet_at_the_promise_start_alone():
    """Q_1 cap Q_2 = {B0}.

    Q_1 is {B0} and Q_2 is {B0,P0}; their only common state is B0.
    """
    return _intersection(Q_1, Q_2) == frozenset({"B0"})


@theorem
def a1_and_a2_meet_at_the_promise_start_and_the_hit():
    """A_1 cap A_2 = {B0,H1}.

    A_1 is {B0,H1} and A_2 is {B0,H1,P0}; their common states are B0 and H1.
    """
    return _intersection(A_1, A_2) == frozenset({"B0", "H1"})


# --- The two memberships the single step uses -----------------------------------------------


@theorem
def the_hit_is_not_in_the_claimed_property_of_the_first_component():
    """H1 is in A_1 minus Q_1 = {B0}.  This is the witness that A_1 leaves Q_1."""
    return "H1" not in Q_1 and _outside(A_1, Q_1) == ("H1",)


@theorem
def the_hit_is_not_a_promise_start():
    """H1 is in (A_1 cap A_2) minus GOOD[B] = {B0}.  This is the witness that the assembly
    leaves the promise."""
    meeting = _intersection(A_1, A_2)
    return "H1" not in GOOD_B and _outside(meeting, GOOD_B) == ("H1",)


# --- The three conclusions, each enumerated over the whole universe -------------------------


@theorem
def the_q1_q2_intersection_lies_in_the_promise():
    """(Q_1 cap Q_2) subset GOOD[B]: the intersection {B0} has no member outside {B0}."""
    meeting = _intersection(Q_1, Q_2)
    return _is_subset(meeting, GOOD_B) and _outside(meeting, GOOD_B) == ()


@theorem
def the_first_accept_set_is_not_inside_its_claimed_property():
    """A_1 not subset Q_1, with the single witness H1 and no other member outside."""
    return (not _is_subset(A_1, Q_1)) and _outside(A_1, Q_1) == ("H1",)


@theorem
def the_assembly_is_not_inside_the_promise():
    """(A_1 cap A_2) not subset GOOD[B], with the single witness H1."""
    meeting = _intersection(A_1, A_2)
    return (not _is_subset(meeting, GOOD_B)) and _outside(meeting, GOOD_B) == ("H1",)


# --- The micro-implication in full -----------------------------------------------------------


@theorem
def g2380():
    """The micro-implication g2380 in full.

    Antecedents: exactly the five given sets above.  Conclusion:
    (Q_1 cap Q_2) subset GOOD[B] and A_1 not subset Q_1 and
    (A_1 cap A_2) not subset GOOD[B].  No desired conclusion is among the givens: the
    intersections are computed from the five sets, and the subset and non-subset facts are
    enumerated over the universe.
    """
    meeting_q = _intersection(Q_1, Q_2)
    meeting_a = _intersection(A_1, A_2)
    return (
        _is_subset(meeting_q, GOOD_B)
        and not _is_subset(A_1, Q_1)
        and not _is_subset(meeting_a, GOOD_B)
    )


# Prints:
#
#     state  GOOD[B]  A_1  Q_1  A_2  Q_2
#     B0        True  True True True True
#     P0       False False False True True
#     O0       False False False False False
#     H1       False  True False True False
#     E0       False False False False False
#     Z0       False False False False False
#
#     Q_1 cap Q_2 = ['B0']
#     A_1 cap A_2 = ['B0', 'H1']
#     A_1 \ Q_1          = ['H1']
#     (A_1 cap A_2) \ GOOD[B] = ['H1']
@main
def print_the_truth_table():
    print("state  GOOD[B]  A_1  Q_1  A_2  Q_2")
    for s in STATES:
        print(
            f"{s:<5}  {s in GOOD_B!s:>7}  {s in A_1!s:>4}  {s in Q_1!s:>4}  "
            f"{s in A_2!s:>4}  {s in Q_2!s:>4}"
        )
    print()
    print("Q_1 cap Q_2 =", list(_members_of(_intersection(Q_1, Q_2))))
    print("A_1 cap A_2 =", list(_members_of(_intersection(A_1, A_2))))
    print("A_1 \\ Q_1          =", list(_outside(A_1, Q_1)))
    print(
        "(A_1 cap A_2) \\ GOOD[B] =",
        list(_outside(_intersection(A_1, A_2), GOOD_B)),
    )
