"""Leaf m2-g1593: a tidal cost is at most its budget, from the reciprocal bound.

Micro-obligation g1593, consumer R-E04 ("Exclude a last outward leg with no return",
child of parent B, "Safe and bounded"), under E < 0 and NOHIT(d).

With R > r >= 0, d_i >= R - r, d_j >= R - r, m_i, m_j, m_k > 0,
B_k = m_k (m_i + m_j), and pot = m_k (m_i / d_i + m_j / d_j), show

    pot <= B_k / (R - r).

Joins made by reading (no program checks them): none.  Every step is exact rational
algebra on the unknowns below: the two reciprocal bounds, the two positive multipliers,
and one addition.  No source is used, no float is used.
"""

from chemlean import *

# The antecedents of the micro-implication, and nothing else.
R = unknown("R")
r = unknown("r")
d_i = unknown("d_i")
d_j = unknown("d_j")
m_i = unknown("m_i")
m_j = unknown("m_j")
m_k = unknown("m_k")


@theorem
def the_tidal_cost_is_at_most_the_budget():
    """pot = m_k (m_i / d_i + m_j / d_j) <= B_k / (R - r), with B_k = m_k (m_i + m_j).

    Under R > r >= 0 and d_i, d_j >= R - r the denominators are positive, so
    1 / d_i <= 1 / (R - r) and 1 / d_j <= 1 / (R - r).  Multiplying by m_k m_i > 0
    and m_k m_j > 0 and adding gives pot <= m_k (m_i + m_j) / (R - r) = B_k / (R - r).
    """
    with given(
        R > r,  # noqa: SIM300 (the obligation states R > r)
        r >= 0,
        d_i >= R - r,
        d_j >= R - r,
        m_i > 0,
        m_j > 0,
        m_k > 0,
    ):
        B_k = m_k * (m_i + m_j)
        pot = m_k * (m_i / d_i + m_j / d_j)
        return show(
            pot <= B_k / (R - r),
            using=[
                1 / d_i <= 1 / (R - r),
                1 / d_j <= 1 / (R - r),
            ],
        )
