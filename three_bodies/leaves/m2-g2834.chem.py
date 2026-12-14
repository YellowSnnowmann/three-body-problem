"""Micro-obligation g2834 for consumer S2C-04 (child s2-switch-certificate-carry, parent S2).

Canonical micro-obligation g2834.  Consumer S2C-04, row of
m1-extract-s2-switch-certificate-carry.md line 79, under the child
`s2-switch-certificate-carry` (parent S2 in LEAF_B.md).

Exact hypotheses:  t < 1,  p > 0.
Exact conclusion:  t * p < p.
Single step: multiply t < 1 by p > 0.

The ledger entry for this obligation was supplied as `OMITTED-LEDGER`: the exact text is said to
live in `shard-1.json` at gid g2834, which is not present in this worktree.  The claim below is
transcribed from the task and agrees with row S2C-04 of the extraction: hypotheses `t < 1`,
`p > 0`; conclusion `t*p < p`; one step, multiply `t < 1` by `p > 0`.  No other ledger record is
claimed.

Read as the row it serves.  Row S2C-04 is the middle comparison of the strict chain
`l = y*p < t*p < p` in Theorem A of the switch certificate: a gate ratio `t` below one shrinks
the gap `p` when multiplied into it.  This file checks only that scalar order step.  The gate
that supplies `t < 1` (D-GATE of the extraction), the switch rule (D-RULE) and the label sharing
(D-SHARE) are not used here and remain dropped.

What this program checks, exactly, under the stated assumptions:
  * `a_factor_below_one_shrinks_the_product`: under `t < 1` and `p > 0`,  `t * p < p`.
    This is the whole micro-obligation, with exactly the two stated antecedents.
  * `the_strict_order_is_multiplied_by_the_positive_p`: under the same two antecedents,
    `t * p < 1 * p`.  The multiplication rule with the multiplier written out, so that the
    step from `t < 1` to `t * p < p` is explicit.
  * `the_factor_below_one_is_forced`: conversely, `t * p < p` and `p > 0` give `t < 1`.
    Dividing by the positive `p` recovers the factor, so the hypothesis `t < 1` is exactly the
    boundary: the strict conclusion is equivalent to it under `p > 0`.
  * `an_instance_with_a_halved_factor`, `an_instance_with_a_negative_factor`,
    `an_instance_with_a_zero_factor`: `(1/2)*3 < 3`, `(-2)*3 < 3`, `0*3 < 3`.  These cover the
    two signs of a factor below one (strictly positive and at most zero) at exact rationals.
  * `at_the_endpoint_the_product_is_equal`: `1*3 == 3`.  At `t = 1` the product is not strictly
    smaller, so `t < 1` (not `t <= 1`) is the hypothesis the strict conclusion needs.

Joins made by reading (no program checks them): none.  Every line below is exact scalar order
arithmetic over the reals: one multiplication of an inequality by a positive number, and its
inverse division.  There is no `sorry`, no hand join, no cited source, no float, no integral
(A06), no trigonometry (A15), no wave-integral composition, and no other leaf's result is used.
The main theorem carries exactly the two antecedents `t < 1` and `p > 0`; no desired conclusion
sits in a `given`.
"""

from fractions import Fraction as Q

from chemlean import *

# The two quantities of the micro-obligation.  The factor t is below one; the multiplier p is
# positive.  No sign condition on t is assumed beyond t < 1, and none is needed.
t = unknown("t")
p = unknown("p")


@theorem
def a_factor_below_one_shrinks_the_product():
    """t < 1 and p > 0  ==>  t * p < p.

    Multiply both sides of `t < 1` by the positive number `p`, and write `1*p` as `p`.
    This is the whole micro-obligation S2C-04, under exactly its two antecedents.
    """
    with given(t < 1, p > 0):
        return show(t * p < p)


@theorem
def the_strict_order_is_multiplied_by_the_positive_p():
    """t < 1 and p > 0  ==>  t * p < 1 * p.

    The multiplication step with the multiplier written out: multiplying the strict order
    `t < 1` by the positive `p` preserves it.  Rewriting `1*p` as `p` gives the conclusion of
    the obligation.
    """
    with given(t < 1, p > 0):
        return show(t * p < 1 * p)


@theorem
def the_factor_below_one_is_forced():
    """t * p < p and p > 0  ==>  t < 1.

    The converse: divide `t * p < p` by the positive `p`.  So under `p > 0` the strict
    conclusion is equivalent to the hypothesis `t < 1`; the hypothesis is not stronger than
    needed, and the strict inequality cannot be had at `t = 1`.
    """
    with given(t * p < p, p > 0):
        return show(t < 1)


@theorem
def an_instance_with_a_halved_factor():
    """(1/2)*3 < 3: an exact instance with 0 < t < 1."""
    return show(Q(1, 2) * 3 < 3)


@theorem
def an_instance_with_a_negative_factor():
    """(-2)*3 < 3: an exact instance with t < 0, the other sign of a factor below one."""
    return show((-2) * 3 < 3)


@theorem
def an_instance_with_a_zero_factor():
    """0*3 < 3: an exact instance at the boundary t = 0 of the branch t <= 0."""
    return show(0 * 3 < 3)


@theorem
def at_the_endpoint_the_product_is_equal():
    """1*3 == 3: at t = 1 the product is not strict, so the hypothesis must be t < 1."""
    return show(1 * 3 == 3)


# Prints:
#
#     g2834: t < 1 and p > 0 give t*p < p
#
@main
def show_the_obligation():
    """Print the micro-obligation S2C-04."""
    print("g2834: t < 1 and p > 0 give t*p < p")
