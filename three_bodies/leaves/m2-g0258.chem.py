"""Micro-obligation g0258, serving consumer T2-M08 (child T2).

Exact hypotheses: V_1 accepts "1" at t = 4; V_2 accepts "" at t = 3; the acceptance
table is {(1, "1"): 4, (2, ""): 3}.
Exact conclusion: the cost index is c = min(max(1, 1, 4), max(2, 0, 3)) = min(4, 3)
= 3, and the dovetail D returns (3, 2, "").
Single step: evaluate the two cost indices, take the min, and follow the stage order up
to 3.

This is row T2-M08 of m1-extract-t2.md, the finite non-blocking row: a total verifier
with an operation bound is found at the cost index c. The dovetail is the one of the
parent program b4-t-termination-finite-validation-dovetail.chem.py: for s = 1, 2, ...;
for j = 1 .. min(n, s); for each witness w with |w| <= s in shortlex; run V_j for s
steps and return (s, j, w) on an accept.

The model here is exactly the two verifiers and the two witnesses named in the
obligation: n = 2, witnesses "" and "1". The acceptance table is the complete
acceptance data, so a pair absent from it does not accept. A second theorem set
repeats the check on the parent program's wider finite shape (three verifiers,
witnesses "", "0", "1"), where the extra verifier and the extra witness accept
nothing, as a cross-check that they do not change the answer.

Joins made by reading: none.  Every line below is an exact finite evaluation on the
given table, or exact integer arithmetic.  There is no sorry, no cited source, no
A06 integral, no A15 trigonometry, no wave-integral composition and no float.
"""

from chemlean import *

# The exact acceptance table of micro-obligation g0258.  A missing key does not accept.
ACCEPTANCE = {(1, "1"): 4, (2, ""): 3}

# The two verifiers named in the obligation, and the two witnesses named there, in
# shortlex order.  Length is the code length |w|.
N_VERIFIERS = 2
WITNESSES = ["", "1"]
LIMIT = 8  # larger than any stage that can occur below


def stage_of(j, w, t):
    """The cost index max(j, |w|, t) of an accepting pair (j, w) accepted at step t."""
    return max(j, len(w), t)


def scan_pairs(s, n=N_VERIFIERS, witnesses=WITNESSES):
    """The (j, w) pairs scanned at stage s, in scan order: j ascending, then w shortlex."""
    return [
        (j, w)
        for j in range(1, min(n, s) + 1)
        for w in sorted((v for v in witnesses if len(v) <= s), key=lambda v: (len(v), v))
    ]


def dovetail(acc, n=N_VERIFIERS, witnesses=WITNESSES):
    """First accepted pair in stage order, with its stage; None if no stage finds one."""
    for s in range(1, LIMIT + 1):
        for j, w in scan_pairs(s, n, witnesses):
            t = acc.get((j, w))
            if t is not None and t <= s:
                return (s, j, w)
    return None


@theorem
def the_first_acceptance_has_cost_index_four():
    """V_1 accepts "1" after 4 steps; |"1"| = 1; the cost index max(1, 1, 4) is 4."""
    t = ACCEPTANCE[(1, "1")]
    return len("1") == 1 and t == 4 and stage_of(1, "1", t) == 4 and max(1, 1, 4) == 4


@theorem
def the_second_acceptance_has_cost_index_three():
    """V_2 accepts "" after 3 steps; |""| = 0; the cost index max(2, 0, 3) is 3."""
    t = ACCEPTANCE[(2, "")]
    return len("") == 0 and t == 3 and stage_of(2, "", t) == 3 and max(2, 0, 3) == 3


@theorem
def the_cost_index_is_the_minimum_of_the_two():
    """c = min(max(1, 1, 4), max(2, 0, 3)) = min(4, 3) = 3, the least cost over the table."""
    c = min(stage_of(1, "1", 4), stage_of(2, "", 3))
    table_minimum = min(stage_of(j, w, t) for (j, w), t in ACCEPTANCE.items())
    return c == 3 and c == min(max(1, 1, 4), max(2, 0, 3)) == table_minimum


@theorem
def the_table_has_exactly_the_two_given_acceptances():
    """The table is {(1, "1"): 4, (2, ""): 3}: two keys, those keys, those times."""
    return (
        ACCEPTANCE == {(1, "1"): 4, (2, ""): 3}
        and len(ACCEPTANCE) == 2
        and sorted(ACCEPTANCE) == [(1, "1"), (2, "")]
        and ACCEPTANCE[(1, "1")] == 4
        and ACCEPTANCE[(2, "")] == 3
    )


@theorem
def no_stage_before_three_returns_a_pair():
    """Stages 1 and 2 scan V_1 and V_2 only, and neither table entry accepts within them."""
    for s in (1, 2):
        for j, w in scan_pairs(s):
            t = ACCEPTANCE.get((j, w))
            if t is not None and t <= s:
                return False
    return True


@theorem
def stage_three_scans_the_second_verifier_empty_witness_and_returns_it():
    """At stage 3, V_1's "1" needs 4 > 3 steps; V_2's "" needs 3 <= 3 and comes first.

    The scan order of stage 3 is (1, ""), (1, "1"), (2, ""), (2, "1").  The only
    accepted pair is (2, ""), so it is the first accepted pair of the stage.
    """
    order = scan_pairs(3)
    accepted = [
        (j, w) for (j, w) in order if ACCEPTANCE.get((j, w)) is not None and ACCEPTANCE[(j, w)] <= 3
    ]
    return order == [(1, ""), (1, "1"), (2, ""), (2, "1")] and accepted == [(2, "")]


@theorem
def d_returns_the_second_verifier_empty_witness_at_stage_three():
    """The dovetail returns (3, 2, ""): stage 3, verifier 2, empty witness."""
    return dovetail(ACCEPTANCE) == (3, 2, "")


@theorem
def the_halting_stage_equals_the_cost_index():
    """D returns at stage c = 3, and the returned pair attains c."""
    out = dovetail(ACCEPTANCE)
    c = min(stage_of(j, w, t) for (j, w), t in ACCEPTANCE.items())
    return (
        out is not None
        and out == (3, 2, "")
        and out[0] == c == 3
        and stage_of(out[1], out[2], ACCEPTANCE[(out[1], out[2])]) == c
    )


# Cross-check on the parent program's wider finite shape: three verifiers and
# witnesses "", "0", "1".  The extra verifier 3 and the extra witness "0" are absent
# from the table, so they accept nothing, and the answer is unchanged.
WIDE_VERIFIERS = 3
WIDE_WITNESSES = ["", "0", "1"]


@theorem
def the_extra_verifier_and_witness_accept_nothing():
    """V_3 accepts no witness and neither V_1 nor V_2 accepts "0" in this table."""
    return (
        all(ACCEPTANCE.get((3, w)) is None for w in WIDE_WITNESSES)
        and ACCEPTANCE.get((1, "0")) is None
        and ACCEPTANCE.get((2, "0")) is None
    )


@theorem
def the_wider_shape_still_returns_the_second_verifier_empty_witness():
    """On the parent program's shape (3 verifiers, "", "0", "1") D also returns (3, 2, "")."""
    return dovetail(ACCEPTANCE, n=WIDE_VERIFIERS, witnesses=WIDE_WITNESSES) == (3, 2, "")


# Prints:
#
#     cost indices 4 and 3; c = 3; D returns (3, 2, '')
#
@main
def show_the_evaluation():
    """Print the two cost indices, their minimum, and the dovetail's answer."""
    costs = [stage_of(j, w, t) for (j, w), t in sorted(ACCEPTANCE.items())]
    c = min(costs)
    print(f"cost indices {costs[0]} and {costs[1]}; c = {c}; D returns {dovetail(ACCEPTANCE)}")
