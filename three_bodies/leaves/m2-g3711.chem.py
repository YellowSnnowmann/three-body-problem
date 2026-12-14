"""Leaf m2-g3711: `m1 m2 / g <= m1 m2 / d0` when `g >= d0 > 0`.

Canonical micro-obligation g3711, consumer S2CT-10 under child
`s2-compact-tail-omega-limit` (under parent S2, the infinite compact tail and its
omega-limit set).  Ledger: OMITTED-LEDGER; the exact text is carried below from the task
at gid g3711.

Exact hypotheses: `g > 0`, `d0 > 0`, `g >= d0`, `m1 > 0`, `m2 > 0`.
Exact conclusion: `m1 m2 / g <= m1 m2 / d0`.
Single step: `g >= d0 > 0` gives `1/g <= 1/d0`; multiply by `m1 m2 > 0`
(one potential term).

The obligation is the one per-pair quotient bound of a single potential term: the pair
potential `m1 m2 / gap` is largest, over the allowed gaps, at the smallest gap `d0`.  Every
step below is exact rational algebra on the four real unknowns.  `g >= d0 > 0` also gives
`g > 0`, so both quotients are defined and the division is legitimate.

Joins made by reading (no program checks them): none.  There is no case split that any
program leaves open, no flow, no cited source, no integral (A06), no trigonometry (A15)
and no wave-integral composition.  No float is used: the four numbers are symbolic.

The antecedents below are exactly those of the micro-implication: `g > 0`, `d0 > 0`,
`g >= d0`, `m1 > 0` and `m2 > 0`.  Nothing is added, widened or dropped.
"""

from chemlean import *

g = unknown("g")
d0 = unknown("d0")
m1 = unknown("m1")
m2 = unknown("m2")


@theorem
def the_reciprocal_turns_the_bound_around():
    """If `g >= d0` and `d0 > 0` then `1/g <= 1/d0`.

    The first half of the single step.  Because `g >= d0 > 0`, both gaps are positive,
    so taking reciprocals reverses the order without changing strictness.  The mass
    facts are carried among the antecedents exactly as the micro-implication states
    them, although this half does not need them.
    """
    with given(
        g > 0,
        d0 > 0,
        g >= d0,
        m1 > 0,
        m2 > 0,
    ):
        return show(1 / g <= 1 / d0)


@theorem
def the_pair_product_is_positive():
    """If `m1 > 0` and `m2 > 0` then `m1 m2 > 0`.

    The multiplier in the second half of the single step.  A product of two positive
    numbers is positive.  The gap facts are carried among the antecedents exactly as the
    micro-implication states them, although this half does not need them.
    """
    with given(
        g > 0,
        d0 > 0,
        g >= d0,
        m1 > 0,
        m2 > 0,
    ):
        return show(m1 * m2 > 0)


@theorem
def g3711_the_pair_quotient_is_largest_at_the_smallest_gap():
    """`m1 m2 / g <= m1 m2 / d0` for `g >= d0 > 0` and `m1, m2 > 0`.

    `g >= d0 > 0` gives `1/g <= 1/d0`; multiplying by the positive `m1 m2` keeps the
    order and gives the claim.  This is the exact conclusion of g3711.  The theorem
    proves the claim directly, from nothing but the five antecedents.
    """
    with given(
        g > 0,
        d0 > 0,
        g >= d0,
        m1 > 0,
        m2 > 0,
    ):
        return show(m1 * m2 / g <= m1 * m2 / d0)
