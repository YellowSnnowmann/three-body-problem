"""Leaf m2-g2648: the midpoint of a strict bracket lies strictly inside it.

Micro-obligation g2648, consumer row P2-03 under parent

    P2 -- Certify equality at the escape threshold
    (leaf b4-p-parabolic-b2-computable-separation-equivalence).

With reals p, q and e the hypotheses are

    p < q,    q - p <= e,

and the conclusion is

    p < (p + q) / 2    and    (p + q) / 2 < q.

Single step, exactly as the ledger states it:

    the average of two distinct reals lies strictly between them.

Written out: the gap q - p is positive, and the midpoint has the same distance
(q - p) / 2 below q as it has above p,

    (p + q)/2 - p = (q - p)/2,    q - (p + q)/2 = (q - p)/2,

so each offset is half a positive number and is positive.

The antecedent q - p <= e is part of the micro-implication and is carried in
every theorem below, unchanged; the proof itself needs only p < q, so nothing
rests on e beyond its being stated.  It is not dropped, weakened or replaced.

Joins made by reading (no program checks them): none.  Every step is exact
rational algebra on the unknowns, checked by chemlean's own prover with the two
antecedents as the only givens.  No source is read or quoted, no float is used,
no other leaf is imported, there is no `sorry`, and the desired conclusion is
not among the givens.
"""

from chemlean import *

# Exactly the antecedents of the micro-implication: three real unknowns, with
# only the two order hypotheses assumed.  Units do not enter, because the
# obligation is an inequality between reals.
p = unknown("p")
q = unknown("q")
e = unknown("e")


# ---------------------------------------------------------------------------------------------
# The single step, in the pieces it is made of.
# ---------------------------------------------------------------------------------------------


@theorem
def the_gap_between_the_two_points_is_positive():
    """p < q gives q - p > 0: the two reals are distinct, so their gap is positive."""
    with given(p < q, q - p <= e):
        return show(q - p > 0)


@theorem
def half_the_gap_is_positive():
    """p < q gives (q - p) / 2 > 0: half of a positive gap is positive."""
    with given(p < q, q - p <= e):
        return show((q - p) / 2 > 0)


@theorem
def the_midpoint_is_the_same_distance_from_both_ends():
    """(p + q)/2 - p = (q - p)/2  and  q - (p + q)/2 = (q - p)/2.

    This is the arithmetic identity behind "the average": the midpoint splits
    the gap into two equal halves.  It is pure algebra and needs no order.
    """
    with given(p < q, q - p <= e):
        return show((p + q) / 2 - p == (q - p) / 2) and show(q - (p + q) / 2 == (q - p) / 2)


# ---------------------------------------------------------------------------------------------
# The two conclusions, each with exactly the obligation's two antecedents.
# ---------------------------------------------------------------------------------------------


@theorem
def the_midpoint_is_above_the_lower_end():
    """p < q and q - p <= e give p < (p + q) / 2.

    The offset from p to the midpoint is (q - p)/2, which is positive because
    q - p is positive.
    """
    with given(p < q, q - p <= e):
        return show(p < (p + q) / 2)


@theorem
def the_midpoint_is_below_the_upper_end():
    """p < q and q - p <= e give (p + q) / 2 < q.

    The offset from the midpoint to q is the same (q - p)/2, so it is positive
    for the same reason.
    """
    with given(p < q, q - p <= e):
        return show((p + q) / 2 < q)


@theorem
def the_bracket_midpoint_is_strictly_inside():
    """The full micro-implication, one statement.

    p < q and q - p <= e imply  p < (p + q)/2  and  (p + q)/2 < q.

    The name is the one the P2 ledger gives this obligation (row P2-03); the
    child program states the same implication under the same name, and nothing
    is imported from it.
    """
    with given(p < q, q - p <= e):
        return show(p < (p + q) / 2) and show((p + q) / 2 < q)
