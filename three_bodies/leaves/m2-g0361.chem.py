"""Leaf m2-g0361: a bracket that straddles the escape threshold is an e-approximation.

Micro-obligation g0361, consumer row P2-01 under parent

    P2 -- Certify equality at the escape threshold
    (leaf b4-p-parabolic-b2-computable-separation-equivalence).

The obligation is the arithmetic core of the computable cut (Lemma A there).  With rationals
p, q and a real vs the hypotheses

    p < vs,    vs < q,    q - p <= e

say vs lies strictly inside the bracket [p, q] and the bracket is at most e wide.  The
conclusion is

    abs(vs - p) <= e    and    abs(vs - (p + q) / 2) <= e    and    q - p > 0.

Single step, exactly as the ledger states it:

    vs - p lies in (0, q - p), so abs(vs - p) <= q - p <= e;
    the midpoint error abs((p + q)/2 - vs) = abs((q - vs) - (vs - p)) / 2
        <= (q - p) / 2 <= e;
    p < vs < q gives q - p > 0.

Joins made by reading (no program checks them): none.  Every claim below is exact rational
algebra on the unknowns, checked by chemlean's own prover with the three antecedents as the
only givens.  No source is read or quoted, no float is used, no other leaf is imported, and
there is no `sorry`.  The desired conclusion is not among the givens: the givens are only the
three inequalities above.
"""

from chemlean import *

# The four unknowns.  Units do not enter: the obligation is an inequality between reals, so
# the unknowns are dimensionless.  Nothing is assumed about them beyond the stated givens.
p = unknown("p")
vs = unknown("vs")
q = unknown("q")
e = unknown("e")


# ---------------------------------------------------------------------------------------------
# The single step, in the shape the ledger writes it.
# ---------------------------------------------------------------------------------------------


@theorem
def the_two_offsets_from_the_threshold_are_positive():
    """p < vs < q gives vs - p > 0 and q - vs > 0.

    This is the first half of "vs - p lies in (0, q - p)": the lower offset is positive and
    the upper offset is positive, so the bracket width q - p = (q - vs) + (vs - p) is positive.
    """
    with given(p < vs, vs < q, q - p <= e):
        return show(vs - p > 0) and show(q - vs > 0)


@theorem
def the_bracket_width_is_positive():
    """p < vs and vs < q give q - p > 0: the bracket has positive width."""
    with given(p < vs, vs < q, q - p <= e):
        return show(q - p > 0)


@theorem
def the_midpoint_offset_identity():
    """(p + q) / 2 - vs = ((q - vs) - (vs - p)) / 2.

    The midpoint error is the difference of the two offsets from vs, halved.  This is the
    identity the ledger's second line uses; it is pure algebra and needs no order.
    """
    with given(p < vs, vs < q, q - p <= e):
        return show((p + q) / 2 - vs == ((q - vs) - (vs - p)) / 2)


# ---------------------------------------------------------------------------------------------
# The sharper form: the two errors are bounded by the offsets and half the width.
# ---------------------------------------------------------------------------------------------


@theorem
def the_lower_offset_error_is_at_most_the_bracket_width():
    """abs(vs - p) <= q - p: the error of the left endpoint is at most the bracket width."""
    with given(p < vs, vs < q, q - p <= e):
        return show(abs(vs - p) <= q - p)


@theorem
def the_midpoint_error_is_at_most_half_the_bracket_width():
    """abs(vs - (p + q) / 2) <= (q - p) / 2: the midpoint error is at most half the width."""
    with given(p < vs, vs < q, q - p <= e):
        return show(abs(vs - (p + q) / 2) <= (q - p) / 2)


# ---------------------------------------------------------------------------------------------
# The three conclusions, each with exactly the obligation's three antecedents.
# ---------------------------------------------------------------------------------------------


@theorem
def the_left_endpoint_is_an_e_approximation():
    """p < vs < q and q - p <= e give abs(vs - p) <= e."""
    with given(p < vs, vs < q, q - p <= e):
        return show(abs(vs - p) <= e)


@theorem
def the_midpoint_is_an_e_approximation():
    """p < vs < q and q - p <= e give abs(vs - (p + q) / 2) <= e."""
    with given(p < vs, vs < q, q - p <= e):
        return show(abs(vs - (p + q) / 2) <= e)


@theorem
def the_bracket_has_positive_width():
    """p < vs < q and q - p <= e give q - p > 0."""
    with given(p < vs, vs < q, q - p <= e):
        return show(q - p > 0)


@theorem
def the_three_conclusions_together():
    """The full micro-implication, one statement.

    p < vs, vs < q, q - p <= e imply
        abs(vs - p) <= e  and  abs(vs - (p + q) / 2) <= e  and  q - p > 0.
    """
    with given(p < vs, vs < q, q - p <= e):
        return show(abs(vs - p) <= e) and show(abs(vs - (p + q) / 2) <= e) and show(q - p > 0)
