"""Leaf m2-g1596: B_min <= B_k <= B_max for the three three-body mass combinations.

Micro-obligation g1596, consumed by leaf R (R-E17, child R of parent B
"Safe and bounded", under E < 0 and NOHIT(d)) and by leaf H (H-E28).

With positive masses and

    B_k = m_k (m_i + m_j),  {i, j, k} = {1, 2, 3},

the three numbers are B_1 = m1 (m2 + m3), B_2 = m2 (m1 + m3) and
B_3 = m3 (m1 + m2).  If B_min and B_max are their three-element minimum and
maximum, then B_min <= B_k <= B_max for each k in {1, 2, 3}.

The single step is: write the three values out, compare them pairwise, and read
the definition of the minimum and maximum of a three-element set.  This is exact
finite enumeration: the program checks every ordering of the three values.

Joins made by reading (no program checks them): none.  Every step is exact
rational algebra on the unknowns below, and the min/max case split is chemlean's
own.  No source is used, no float is used, and no other leaf is composed.
"""

from chemlean import *

# The three antecedents exactly: m1, m2, m3 > 0.  `above=0` is chemlean's way
# of saying "a number above 0"; nothing else is assumed.
m1 = unknown("m1", above=0)
m2 = unknown("m2", above=0)
m3 = unknown("m3", above=0)

# The three mass combinations, written out.  These are the "three rationals" of
# the obligation: each is a product of a positive mass with a sum of two positive
# masses.
B1 = m1 * (m2 + m3)
B2 = m2 * (m1 + m3)
B3 = m3 * (m1 + m2)


# For each k the two inequalities of B_min <= B_k <= B_max, with B_min and B_max
# written as the three-element minimum and maximum.  Chemlean splits the several
# orderings of B1, B2, B3 and checks each one, which is the finite enumeration.
@theorem
def first_combination_lies_between_the_minimum_and_maximum():
    """B_min <= B_1 and B_1 <= B_max, where B_min = min(B1, B2, B3), B_max = max(B1, B2, B3)."""
    return show(min(B1, B2, B3) <= B1) and show(max(B1, B2, B3) >= B1)


@theorem
def second_combination_lies_between_the_minimum_and_maximum():
    """B_min <= B_2 and B_2 <= B_max."""
    return show(min(B1, B2, B3) <= B2) and show(max(B1, B2, B3) >= B2)


@theorem
def third_combination_lies_between_the_minimum_and_maximum():
    """B_min <= B_3 and B_3 <= B_max."""
    return show(min(B1, B2, B3) <= B3) and show(max(B1, B2, B3) >= B3)


# The same three claims written as the literal implication, with the three
# positive hypotheses in a `given` rather than in the domains.  This is a
# cross-check on the encoding, not a different claim.
m1_ = unknown("m1_")
m2_ = unknown("m2_")
m3_ = unknown("m3_")


@theorem
def first_combination_lies_between_the_minimum_and_maximum_under_the_stated_hypotheses():
    """The first claim as an implication: m1, m2, m3 > 0 imply B_min <= B_1 <= B_max."""
    with given(m1_ > 0, m2_ > 0, m3_ > 0):
        b1 = m1_ * (m2_ + m3_)
        b2 = m2_ * (m1_ + m3_)
        b3 = m3_ * (m1_ + m2_)
        return show(min(b1, b2, b3) <= b1) and show(b1 <= max(b1, b2, b3))


@theorem
def second_combination_lies_between_the_minimum_and_maximum_under_the_stated_hypotheses():
    """The second claim as an implication: m1, m2, m3 > 0 imply B_min <= B_2 <= B_max."""
    with given(m1_ > 0, m2_ > 0, m3_ > 0):
        b1 = m1_ * (m2_ + m3_)
        b2 = m2_ * (m1_ + m3_)
        b3 = m3_ * (m1_ + m2_)
        return show(min(b1, b2, b3) <= b2) and show(b2 <= max(b1, b2, b3))


@theorem
def third_combination_lies_between_the_minimum_and_maximum_under_the_stated_hypotheses():
    """The third claim as an implication: m1, m2, m3 > 0 imply B_min <= B_3 <= B_max."""
    with given(m1_ > 0, m2_ > 0, m3_ > 0):
        b1 = m1_ * (m2_ + m3_)
        b2 = m2_ * (m1_ + m3_)
        b3 = m3_ * (m1_ + m2_)
        return show(min(b1, b2, b3) <= b3) and show(b3 <= max(b1, b2, b3))
