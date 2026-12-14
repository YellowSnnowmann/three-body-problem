"""Micro-obligation g3228 for consumer R7-E02 (child of parent R).

Canonical micro-obligation g3228.  Exact hypotheses: three bodies; planar motion; each body has
2 velocity coordinates.  Exact conclusion: velocity coordinate count = 3*2 = 6.  Single step:
multiply 3 by 2.

Planar motion is the reason a velocity vector has exactly two components: one in each of the
two coordinate directions of the plane.  That is the hypothesis "each body has 2 velocity
coordinates"; it is a reading of what planar motion means, not an extra equation, and no
separate condition is added for it.  The three bodies are counted once each, so the total
number of velocity coordinates is the number of bodies times the number per body.

What this program checks, exactly, under the stated hypotheses:
  * `the_three_bodies_contribute_two_each`: the three per-body counts are 2, 2 and 2, and
    their sum is 6.  This enumerates every body, one body per summand.
  * `the_product_counts_three_bodies_with_two_each`: with bodies = 3 and per-body = 2, the
    product bodies * per_body is 6.  This is the single multiplication step.
  * `an_exact_instance_satisfies_the_hypotheses_and_conclusion`: the concrete pair 3, 2 meets
    the hypotheses and gives 3*2 = 6, so the claim is not vacuous.

What this program does NOT claim:
  * It does not prove anything about the motion beyond this counting fact.  It is the one
    arithmetic count the consumer R7-E02 takes from the micro-implication.
  * No `sorry`, no hand join, no cited source, no A06 or A15 route, no wave-integral
    composition, no float, and no hidden desired conclusion in the givens.  The antecedents
    are exactly "three bodies" and "two velocity coordinates per body" (with planar motion
    read as giving those two components).  No case is weakened or dropped.

Joins made by reading (no program checks them): none in the sense of a join between proved
claims.  Two definitional readings of the state description are used: planar motion gives a
velocity vector two components, which is the stated per-body count of 2; and the velocity
coordinates belonging to different bodies are distinct, one pair being listed per body.  Each
is a reading of what the hypothesis says, not an equation imposed on any number.
"""

from fractions import Fraction as Q

from chemlean import *

bodies = unknown("bodies", above=0)
per_body = unknown("per_body", above=0)


# --- Every body contributes two velocity coordinates --------------------------------------------


@theorem
def the_three_bodies_contribute_two_each():
    """The three bodies have 2, 2 and 2 velocity coordinates, and 2 + 2 + 2 = 6.

    This enumerates every body: one summand per body, one body per summand.  No body is
    omitted and none is counted twice.
    """
    v1, v2, v3 = (unknown(n, above=0) for n in ("v1", "v2", "v3"))
    with given(v1 == 2, v2 == 2, v3 == 2):
        return show(v1 + v2 + v3 == 6)


# --- The micro-implication -----------------------------------------------------------------------


@theorem
def the_product_counts_three_bodies_with_two_each():
    """bodies = 3 and per_body = 2  ==>  bodies * per_body = 6.

    The single step: multiply the three bodies by the two velocity coordinates each.
    """
    with given(bodies == 3, per_body == 2):
        velocity_coordinates = bodies * per_body
        return show(velocity_coordinates == 6)


# --- Non-vacuity: an exact instance of the hypotheses and conclusion -----------------------------

BODIES0, PER_BODY0 = Q(3), Q(2)


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """Three bodies with two velocity coordinates each: 3 * 2 = 6, exactly."""
    return BODIES0 == 3 and PER_BODY0 == 2 and BODIES0 * PER_BODY0 == 6


# Prints:
#
#     g3228 checked
#
@main
def show_it():
    print("g3228 checked")
