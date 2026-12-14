"""Leaf m2-g1976: the pairwise mass product sum P is positive.

Micro-obligation g1976 for consumers B-05 (child "B (Safe and bounded)" under parent Q),
S2X-06 (s2-exit-margin-lipschitz), CB-01 (m0-confinement-bound under parent M0) and
M0-P1 (child M0).  Exact hypotheses: m_1, m_2, m_3 > 0 and
P = m_1 m_2 + m_1 m_3 + m_2 m_3.  Exact conclusion: P > 0.  Single step: sum of three
positive products.

The ledger text (shard-1.json, gid g1976) introduces P as one of the scalar constants of
node B, the pairwise mass-product sum P = m_1 m_2 + m_1 m_3 + m_2 m_3 with positive
masses m_1, m_2, m_3.  This leaf is the micro-implication that P is then strictly positive;
the ledger's other content is not used and no other leaf is imported.

Joins made by reading (no program checks them): none.  Each step is exact rational order
arithmetic over the three positive mass unknowns and the one unknown P, from the stated
antecedents.  No source is quoted, no float is used, no definite integral (A06), no
trigonometry (A15), and no other leaf is composed in.
"""

from chemlean import *


@theorem
def a_product_of_two_positives_is_positive():
    """For all reals a, b: a > 0 and b > 0 give a * b > 0.

    A product of two positive reals is positive: the two signs agree and neither factor is
    zero.  Stated for every pair of reals, so it covers each of the three products in P.
    """
    a = unknown("a")
    b = unknown("b")
    with given(a > 0, b > 0):
        return show(a * b > 0)


@theorem
def the_three_products_are_positive():
    """With m_1, m_2, m_3 > 0, each of m_1 m_2, m_1 m_3, m_2 m_3 is positive.

    Each product is a product of two positive masses, so the preceding fact applies to all
    three pairwise products at once.  This names exactly the three summands of P.
    """
    m_1 = unknown("m_1")
    m_2 = unknown("m_2")
    m_3 = unknown("m_3")
    with given(m_1 > 0, m_2 > 0, m_3 > 0):
        return show(m_1 * m_2 > 0) and show(m_1 * m_3 > 0) and show(m_2 * m_3 > 0)


@theorem
def a_sum_of_three_positives_is_positive():
    """For all reals a, b, c: a > 0, b > 0, c > 0 give a + b + c > 0.

    The sum of three positive reals is positive.  Stated for every triple, so it does not
    depend on how the three products arose.
    """
    a = unknown("a")
    b = unknown("b")
    c = unknown("c")
    with given(a > 0, b > 0, c > 0):
        return show(a + b + c > 0)


@theorem
def P_is_the_sum_of_the_three_products():
    """With P = m_1 m_2 + m_1 m_3 + m_2 m_3, P is the sum of those three products.

    The definitional equality, recorded so the final step can name P's three summands
    without unfolding anything unstated.
    """
    m_1 = unknown("m_1")
    m_2 = unknown("m_2")
    m_3 = unknown("m_3")
    P = unknown("P")
    with given(m_1 * m_2 + m_1 * m_3 + m_2 * m_3 == P):
        return show(m_1 * m_2 + m_1 * m_3 + m_2 * m_3 == P)


@theorem
def the_pairwise_product_sum_is_positive():
    """With m_1, m_2, m_3 > 0, m_1 m_2 + m_1 m_3 + m_2 m_3 > 0.

    The single step written out, with no separate name for the sum: three positive products
    add to a positive number.  This is the same fact as `P_is_positive` with the defining
    equality unfolded, checked on its own so the step does not rest on that equality.
    """
    m_1 = unknown("m_1")
    m_2 = unknown("m_2")
    m_3 = unknown("m_3")
    with given(m_1 > 0, m_2 > 0, m_3 > 0):
        return show(m_1 * m_2 + m_1 * m_3 + m_2 * m_3 > 0)


@theorem
def P_is_positive():
    """The micro-obligation: m_1, m_2, m_3 > 0 and P = m_1 m_2 + m_1 m_3 + m_2 m_3 give P > 0.

    The single step, run over every real mass triple and the real P under exactly the two
    stated antecedents.  Each of the three summands is a product of two positive masses, so
    each is positive; a sum of three positive reals is positive; and substituting P for that
    sum gives P > 0.  No case is split off and none is dropped.
    """
    m_1 = unknown("m_1")
    m_2 = unknown("m_2")
    m_3 = unknown("m_3")
    P = unknown("P")
    with given(
        m_1 > 0,
        m_2 > 0,
        m_3 > 0,
        m_1 * m_2 + m_1 * m_3 + m_2 * m_3 == P,
        example=[m_1 == 1, m_2 == 1, m_3 == 1, P == 3],
    ):
        return show(P > 0)
