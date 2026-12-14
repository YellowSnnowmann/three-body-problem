"""Leaf m2-g1739: B is inside {x : x > c} if and only if min(B) > c.

Canonical micro-obligation g1739, consumer A7E-07 of `a7-section-propagation`
(a child of parent A).  Ledger: undefined in this worktree; the claim is
transcribed from the shard task exactly.

Exact hypotheses: B nonempty and bounded below with lo = min(B); c rational.
Exact conclusion: B is inside {x : x > c} if and only if lo > c.
Single step: min(B) = lo, so `every x in B has x > c` holds exactly when lo > c.

How the claim is carried.  chemlean has no set type, so, as in the house precedent
m2-g0952, membership of a point y in a set is carried by its indicator: 1 if y is
in the set, 0 otherwise.  The hypothesis `lo = min(B)` is expanded into its two
defining parts, and these are the only set-theoretic facts used:

  (M1) attainment:  lo is in B, so the indicator of `lo in B` is 1;
  (M2) lower bound: every element x of B has lo <= x.

`B is inside {x : x > c}` means `for every x, x in B implies x > c`.  Both
directions below are exact chemlean claims:

  (forward)  instantiate that universal at the attaining minimum lo (M1): from
             `lo in B implies lo > c` and `lo in B`, deduce `lo > c`.  Written for
             the indicator pair (inB, inH) this is the Boolean skeleton checked by
             `the_pointwise_inclusion_at_the_minimum_gives_the_minimum_above_c`.
  (backward) at an arbitrary element x of B, (M2) gives lo <= x; with lo > c,
             transitivity gives x > c.  Since x is arbitrary this is the universal
             `for every x in B, x > c`.  The arithmetic is checked by
             `an_element_at_or_above_the_minimum_is_above_c`.

The proof never uses that c is rational: every claim below holds for every real c,
and so in particular for every rational c.  That is a stronger domain, not a
weaker claim, and no case is dropped.

Joins made by reading (no program checks them): none beyond the definition of a
minimum (attainment and lower bound, M1 and M2) and universal elimination /
introduction for the set inclusion, which is the meaning of `inside`.  The one
arithmetic step, transitivity `lo <= x and lo > c implies x > c`, is checked.  No
float, no `sorry`, no cited source, no A06/A15/wave composition, and no other leaf.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# The single arithmetic step: the minimum is a lower bound.
# ---------------------------------------------------------------------------


@theorem
def an_element_at_or_above_the_minimum_is_above_c():
    """The single step as arithmetic: lo <= x and lo > c imply x > c.

    x is an arbitrary element of B; the lower-bound part of `lo = min(B)` is
    lo <= x.  With lo > c, transitivity gives x > c.  Nothing else is used.
    """
    x, lo, c = unknown("x"), unknown("lo"), unknown("c")
    with given(x >= lo, lo > c):
        return show(x > c)


@theorem
def every_element_has_a_positive_gap_above_c():
    """The same step written as a positive gap: x - c > 0.

    From lo <= x and lo > c, x - c = (x - lo) + (lo - c) >= 0 + positive, so the
    gap is above zero for every element x of B.
    """
    x, lo, c = unknown("x"), unknown("lo"), unknown("c")
    with given(x >= lo, lo > c):
        return show(x - c > 0)


# ---------------------------------------------------------------------------
# The forward direction: the set inclusion at the attaining minimum.
# ---------------------------------------------------------------------------


@theorem
def the_pointwise_inclusion_at_the_minimum_gives_the_minimum_above_c():
    """The forward direction, as a Boolean skeleton.

    Let inB be the indicator that the minimum lo lies in B (attainment, so
    inB = 1) and inH the indicator that lo > c.  The set inclusion
    `B inside {x : x > c}` instantiated at the point lo is the indicator
    inequality inB <= inH.  From inB = 1 and inH in {0, 1}, inH = 1, i.e. lo > c.
    """
    inB, inH = unknown("inB"), unknown("inH")
    with given(inB == 1, inB <= inH, inH * (1 - inH) == 0):
        return show(inH == 1)


# The four Boolean patterns of (inB, inH): the claimed value of min(B) in B, and
# the claimed value of lo > c.  This loop is evidence over the concrete patterns;
# the theorem above ranges over every real inB, inH in {0, 1}.
PATTERNS = ((False, False), (False, True), (True, False), (True, True))


def meets_the_forward_hypotheses(pattern):
    """At the minimum lo: inB = 1 (attainment) and inB <= inH (inclusion at lo)."""
    in_b, in_above = pattern
    return in_b and (not in_b or in_above)


@theorem
def the_only_surviving_pattern_has_the_minimum_above_c():
    """Over the 2^2 = 4 patterns: the only pattern with inB = 1 and inB <= inH is
    (True, True), and its inH is True.  No pattern is dropped."""
    survivors = [p for p in PATTERNS if meets_the_forward_hypotheses(p)]
    return survivors == [(True, True)] and all(in_above for _, in_above in survivors)


@theorem
def the_four_patterns_are_exactly_the_boolean_cases():
    """The four Boolean pairs are distinct, so they are every Boolean case of one point."""
    return len(set(PATTERNS)) == 4 and len(PATTERNS) == 2**2


# ---------------------------------------------------------------------------
# Controls: each antecedent of the forward step is load bearing.
# ---------------------------------------------------------------------------


@theorem
def dropping_attainment_admits_the_minimum_not_above_c():
    """Control: without attainment (inB = 1) the forward step fails.

    inB = 0 and inH = 0 are Boolean, and inB <= inH holds (0 <= 0), yet inH = 0.
    So the conclusion `lo > c` can fail once the minimum is allowed not to lie in B.
    """
    inB, inH = exact("0"), exact("0")
    return inB * (1 - inB) == 0 and inH * (1 - inH) == 0 and inB <= inH and inB != 1 and inH != 1


@theorem
def dropping_the_inclusion_admits_the_minimum_not_above_c():
    """Control: without the inclusion (inB <= inH) the forward step fails.

    inB = 1 and inH = 0 are Boolean and inB = 1 holds, but inB <= inH is false and
    inH = 0.  So the conclusion `lo > c` can fail once the set inclusion is dropped.
    """
    inB, inH = exact("1"), exact("0")
    return (
        inB * (1 - inB) == 0 and inH * (1 - inH) == 0 and inB == 1 and not (inB <= inH) and inH != 1
    )


# ---------------------------------------------------------------------------
# Finite instances: the equivalence on a concrete set.  This is evidence, not the
# proof; the theorems above range over every real minimum and every real c.
# ---------------------------------------------------------------------------


@theorem
def a_finite_set_agrees_when_the_threshold_is_below_the_minimum():
    """B = {1, 2, 3}, min 1, c = 1/2: every element > c, and lo > c.  They agree."""
    B = [exact("1"), exact("2"), exact("3")]
    lo, c = min(B), exact("1/2")
    inside = all(element > c for element in B)
    return inside and (lo > c) and inside == (lo > c)


@theorem
def a_finite_set_agrees_when_the_threshold_is_above_the_minimum():
    """B = {1, 2, 3}, min 1, c = 2: not every element > c, and lo > c is false."""
    B = [exact("1"), exact("2"), exact("3")]
    lo, c = min(B), exact("2")
    inside = all(element > c for element in B)
    return (not inside) and (not (lo > c)) and inside == (lo > c)


@theorem
def a_finite_set_agrees_when_the_threshold_is_the_minimum():
    """B = {1, 2, 3}, min 1, c = 1: the minimum itself is not > c, so neither side holds."""
    B = [exact("1"), exact("2"), exact("3")]
    lo, c = min(B), exact("1")
    inside = all(element > c for element in B)
    return (not inside) and (not (lo > c)) and inside == (lo > c)


# Prints:
#
#     g1739 checked
#
@main
def show_it():
    print("g1739 checked")
