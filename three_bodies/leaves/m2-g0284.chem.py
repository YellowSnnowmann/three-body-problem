"""Leaf m2-g0284: `m_a m_b / r_ab <= m_a m_b / g` when `r_ab >= g > 0`.

Canonical micro-obligation g0284, consumer CB-04 under child `m0-confinement-bound`
(under parent M0). Ledger: shard-1.json at gid g0284.

Exact hypotheses: `m_a, m_b > 0` and `r_ab >= g > 0`.
Exact conclusion: `m_a m_b / r_ab <= m_a m_b / g`.
Single step: `r_ab >= g > 0` gives `1/r_ab <= 1/g`; multiply by `m_a m_b > 0`.

The obligation is the one per-pair quotient bound: the pair potential `m_a m_b / r_ab`
is largest, over the allowed gaps, at the smallest gap `g`.  Every step below is exact
rational algebra on the four real unknowns.  `r_ab >= g > 0` also gives `r_ab > 0`, so
both quotients are defined and the division is legitimate.

Joins made by reading (no program checks them): none.  There is no case split that any
program leaves open, no flow, no cited source, no integral (A06), no trigonometry (A15)
and no wave-integral composition.  No float is used: the four numbers are symbolic.

The antecedents below are exactly those of the micro-implication: `m_a > 0`, `m_b > 0`,
`r_ab >= g` and `g > 0`.  Nothing is added, widened or dropped.
"""

from chemlean import *

m_a = unknown("m_a", "kg")
m_b = unknown("m_b", "kg")
r_ab = unknown("r_ab", "m")
g = unknown("g", "m")


@theorem
def the_reciprocal_turns_the_bound_around():
    """If `r_ab >= g > 0` then `1/r_ab <= 1/g`.

    The first half of the single step.  Because `r_ab >= g > 0`, both gaps are
    positive, so taking reciprocals reverses the order without changing strictness.
    The masses are carried among the antecedents exactly as the micro-implication
    states them, although this half does not need them.
    """
    with given(
        m_a > quantity("0 kg"),
        m_b > quantity("0 kg"),
        r_ab >= g,
        g > quantity("0 m"),
    ):
        return show(1 / r_ab <= 1 / g)


@theorem
def the_pair_product_is_positive():
    """If `m_a > 0` and `m_b > 0` then `m_a m_b > 0`.

    The multiplier in the second half of the single step.  A product of two positive
    numbers is positive.  The gap facts are carried among the antecedents exactly as
    the micro-implication states them, although this half does not need them.
    """
    with given(
        m_a > quantity("0 kg"),
        m_b > quantity("0 kg"),
        r_ab >= g,
        g > quantity("0 m"),
    ):
        return show(m_a * m_b > quantity("0 kg^2"))


@theorem
def g0284_the_pair_quotient_is_largest_at_the_smallest_gap():
    """`m_a m_b / r_ab <= m_a m_b / g` for `m_a, m_b > 0` and `r_ab >= g > 0`.

    `r_ab >= g > 0` gives `1/r_ab <= 1/g`; multiplying by the positive `m_a m_b`
    keeps the order and gives the claim.  This is the exact conclusion of g0284.
    The theorem proves the claim directly, from nothing but the four antecedents.
    """
    with given(
        m_a > quantity("0 kg"),
        m_b > quantity("0 kg"),
        r_ab >= g,
        g > quantity("0 m"),
    ):
        return show(m_a * m_b / r_ab <= m_a * m_b / g)
