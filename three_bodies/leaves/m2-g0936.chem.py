"""Micro-obligation g0936 for consumer T1-13 (child T1, see m2-g0936.md).

Canonical micro-obligation g0936, serving child T1 (its ledger row T1-13).  Exact hypotheses,
exactly those of the micro-implication:

    GOOD[B]  = {B0}
    Q_floor  = {B0, P0, O0}
    A_val    = {B0, P0, O0}
    A_osc    = {B0, P0, O0, H1}
    A_conf   = {B0, H1}

Exact conclusion:

    (A_conf cap A_val) subset GOOD[B]
    and A_osc not subset Q_floor
    and (A_conf cap A_osc) not subset GOOD[B]

Single step: compute the intersections {B0} and {B0, H1}; H1 is not in Q_floor and H1 is not
in GOOD[B].

Read the conclusion as the row it serves.  Row T1-13 of m1-extract-t1.md is the conditional
finite failure of S+ for an accept set {B0, P0, O0, H1} larger than the true floor property
{B0, P0, O0}: an osculating-ellipse floor certificate accepts the confined-but-hitting state
H1, so A_osc is not inside the claimed property Q_floor, and the assembly of the conf and osc
components accepts H1, outside GOOD[B].  The validated floor A_val has the true property, so
its meeting with A_conf is the sound single promise start B0.  That physical reading of S1 is
the consumer's; this file checks only the finite set relations.

What this program checks, exactly, under those five given sets:
  * `the_named_sets_have_the_given_memberships`: the five sets have exactly the memberships
    listed above, one state at a time.
  * `the_membership_table_over_the_six_states_is_the_one_stated`: the full truth table over
    the six-state universe, so every case is written down.
  * `the_conf_and_validated_sets_meet_at_the_promise_start_alone`: the first intersection is
    {B0}.
  * `the_conf_and_osculating_sets_meet_at_the_promise_start_and_the_hit`: the second
    intersection is {B0, H1}.
  * `the_hit_is_not_in_the_floor_property`, `the_hit_is_not_a_promise_start`: H1 not in
    Q_floor and H1 not in GOOD[B].
  * `the_conf_and_validated_intersection_lies_in_the_promise`: the first conclusion.
  * `the_osculating_accept_set_is_not_inside_the_floor_property`,
    `the_conf_and_osculating_intersection_is_not_inside_the_promise`: the second and third
    conclusions, each with its witness H1.
  * `g0936`: the three conclusions together, and nothing else.

How the finite sets are carried.  chemlean has no set type, so the five sets are exact ground
frozensets over six named states; every membership, intersection, subset and non-subset is
computed by the program over that finite universe.  There is no unknown and therefore no
`given`: the antecedents are the five set definitions, and the four states P0, O0, E0, Z0 are
written into the table rather than assumed absent.  Every theorem evaluates to an exact
boolean; no float, no approximation, and no case is left to a `sorry`.

Joins made by reading (no program checks them): none.  Every relation the conclusion asserts
is computed on the ground sets inside a theorem.  The naming of the six states, and the
physical reading of A_conf, A_val, A_osc, Q_floor as the consumer's components, are the
consumer's; no mathematical step here rests on them.

What this program does NOT claim:
  * It does not prove S+ for any composite, nor any dynamical statement about H1; the
    existence of a real confined-but-hitting start is the consumer's dropped row.
  * It does not prove any other row of T1, nor close T1 or B.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.
"""

from chemlean import *

# The six-state universe of the consumer's finite model.  The two states E0 and Z0 are outside
# every named set; they are carried so the truth table below covers all six states, not only
# the four the sets mention.
STATES = ("B0", "P0", "O0", "H1", "E0", "Z0")

# Exactly the antecedents of the micro-implication: the five given sets.
GOOD_B = frozenset({"B0"})
Q_FLOOR = frozenset({"B0", "P0", "O0"})
A_VAL = frozenset({"B0", "P0", "O0"})
A_OSC = frozenset({"B0", "P0", "O0", "H1"})
A_CONF = frozenset({"B0", "H1"})

ALL_NAMED = (
    ("GOOD[B]", GOOD_B),
    ("Q_floor", Q_FLOOR),
    ("A_val", A_VAL),
    ("A_osc", A_OSC),
    ("A_conf", A_CONF),
)

# The memberships stated by the micro-implication, written independently of the frozensets
# above so `the_named_sets_have_the_given_memberships` is a check and not a restatement.
EXPECTED_MEMBERS = {
    "GOOD[B]": ("B0",),
    "Q_floor": ("B0", "P0", "O0"),
    "A_val": ("B0", "P0", "O0"),
    "A_osc": ("B0", "P0", "O0", "H1"),
    "A_conf": ("B0", "H1"),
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
    """GOOD[B] = {B0}; Q_floor = A_val = {B0,P0,O0}; A_osc = {B0,P0,O0,H1}; A_conf = {B0,H1}.

    Each set is read out over the six-state universe and compared with the membership list the
    micro-implication states.  This is the antecedent, checked; it is not a conclusion.
    """
    return (
        all(_members_of(entry) == EXPECTED_MEMBERS[name] for name, entry in ALL_NAMED)
        and _shape_is_the_six_state_universe()
    )


@theorem
def the_membership_table_over_the_six_states_is_the_one_stated():
    """The full truth table over the six states: every state, in every one of the five sets.

    This writes down every case.  B0 is in all five sets; P0 and O0 are in Q_floor, A_val and
    A_osc but not GOOD[B]; H1 is in A_osc and A_conf only; E0 and Z0 are in none.
    """
    table = tuple(
        (
            s,
            s in GOOD_B,
            s in Q_FLOOR,
            s in A_VAL,
            s in A_OSC,
            s in A_CONF,
        )
        for s in STATES
    )
    return table == (
        ("B0", True, True, True, True, True),
        ("P0", False, True, True, True, False),
        ("O0", False, True, True, True, False),
        ("H1", False, False, False, True, True),
        ("E0", False, False, False, False, False),
        ("Z0", False, False, False, False, False),
    )


# --- The two intersections the single step computes -----------------------------------------


@theorem
def the_conf_and_validated_sets_meet_at_the_promise_start_alone():
    """A_conf cap A_val = {B0}.

    A_conf is {B0,H1} and A_val is {B0,P0,O0}; their only common state is B0.
    """
    return _intersection(A_CONF, A_VAL) == frozenset({"B0"})


@theorem
def the_conf_and_osculating_sets_meet_at_the_promise_start_and_the_hit():
    """A_conf cap A_osc = {B0,H1}.

    A_conf is {B0,H1} and A_osc is {B0,P0,O0,H1}; their common states are B0 and H1.
    """
    return _intersection(A_CONF, A_OSC) == frozenset({"B0", "H1"})


# --- The two memberships the single step uses -----------------------------------------------


@theorem
def the_hit_is_not_in_the_floor_property():
    """H1 is not in Q_floor = {B0,P0,O0}.  This is the witness that A_osc leaves Q_floor."""
    return "H1" not in Q_FLOOR and _outside(A_OSC, Q_FLOOR) == ("H1",)


@theorem
def the_hit_is_not_a_promise_start():
    """H1 is not in GOOD[B] = {B0}.  This is the witness that the assembled accept set leaves
    the promise."""
    return "H1" not in GOOD_B and _outside(A_CONF, GOOD_B) == ("H1",)


# --- The three conclusions, each enumerated over the whole universe -------------------------


@theorem
def the_conf_and_validated_intersection_lies_in_the_promise():
    """(A_conf cap A_val) subset GOOD[B]: the intersection {B0} has no member outside {B0}."""
    meeting = _intersection(A_CONF, A_VAL)
    return _is_subset(meeting, GOOD_B) and _outside(meeting, GOOD_B) == ()


@theorem
def the_osculating_accept_set_is_not_inside_the_floor_property():
    """A_osc not subset Q_floor, with the single witness H1 and no other member outside."""
    return (not _is_subset(A_OSC, Q_FLOOR)) and _outside(A_OSC, Q_FLOOR) == ("H1",)


@theorem
def the_conf_and_osculating_intersection_is_not_inside_the_promise():
    """(A_conf cap A_osc) not subset GOOD[B], with the single witness H1."""
    meeting = _intersection(A_CONF, A_OSC)
    return (not _is_subset(meeting, GOOD_B)) and _outside(meeting, GOOD_B) == ("H1",)


# --- The micro-implication in full -----------------------------------------------------------


@theorem
def g0936():
    """The micro-implication g0936 in full.

    Antecedents: exactly the five given sets above.  Conclusion:
    (A_conf cap A_val) subset GOOD[B] and A_osc not subset Q_floor and
    (A_conf cap A_osc) not subset GOOD[B].  No desired conclusion is among the givens: the
    intersections are computed from the five sets, and the subset and non-subset facts are
    enumerated over the universe.
    """
    meeting_val = _intersection(A_CONF, A_VAL)
    meeting_osc = _intersection(A_CONF, A_OSC)
    return (
        _is_subset(meeting_val, GOOD_B)
        and not _is_subset(A_OSC, Q_FLOOR)
        and not _is_subset(meeting_osc, GOOD_B)
    )


# Prints:
#
#     state  GOOD[B]  Q_floor  A_val  A_osc  A_conf
#     B0        True     True   True   True    True
#     P0       False     True   True   True   False
#     O0       False     True   True   True   False
#     H1       False    False  False   True    True
#     E0       False    False  False  False   False
#     Z0       False    False  False  False   False
#
#     A_conf cap A_val = ['B0']
#     A_conf cap A_osc = ['B0', 'H1']
#     A_osc \ Q_floor  = ['H1']
#     (A_conf cap A_osc) \ GOOD[B] = ['H1']
@main
def print_the_truth_table():
    print("state  GOOD[B]  Q_floor  A_val  A_osc  A_conf")
    for s in STATES:
        print(
            f"{s:<5}  {s in GOOD_B!s:>7}  {s in Q_FLOOR!s:>7}  "
            f"{s in A_VAL!s:>5}  {s in A_OSC!s:>5}  {s in A_CONF!s:>6}"
        )
    print()
    print("A_conf cap A_val =", list(_members_of(_intersection(A_CONF, A_VAL))))
    print("A_conf cap A_osc =", list(_members_of(_intersection(A_CONF, A_OSC))))
    print("A_osc \\ Q_floor  =", list(_outside(A_OSC, Q_FLOOR)))
    print(
        "(A_conf cap A_osc) \\ GOOD[B] =",
        list(_outside(_intersection(A_CONF, A_OSC), GOOD_B)),
    )
