"""Micro-obligation g0743, serving M2-23 (child M2) and M2FR-03 (m2-frozen-reduces-to-M1).

Exact hypotheses: dW > A; A = m_j m_k; 2Wd <= m_i m_j; m_j > 0.
Exact conclusion: m_i > 2 m_k.

This is the gate mass classification of the M2 ledger, row M2-23 of m1-extract-m2.md, and the
same scalar classification recorded as M2FR-03 in m1-extract-m2-frozen-reduces-to-m1.md. With A
named and set to m_j m_k, the strict gate inequality dW > A is the lower bound and 2Wd <= m_i m_j
is the Case II upper bound. The single step is the chain 2 m_j m_k < 2Wd <= m_i m_j, followed by
division by m_j > 0.

Joins made by reading: none. The whole claim is order arithmetic on real numbers under the four
stated hypotheses. There is no flow, no pair geometry, no cited source, no integral (A06), no
trigonometry (A15) and no wave-integral composition. No float run is used; no `sorry` is used.
"""

from chemlean import *


@theorem
def g0743_the_inner_mass_exceeds_twice_the_far_mass():
    """With dW > A, A = m_j m_k, 2Wd <= m_i m_j and m_j > 0: 2 m_j m_k < 2Wd and m_i > 2 m_k.

    A = m_j m_k turns dW > A into dW > m_j m_k, so 2Wd > 2 m_j m_k. The Case II bound
    2Wd <= m_i m_j then gives the strict chain 2 m_j m_k < 2Wd <= m_i m_j, hence
    2 m_j m_k < m_i m_j. Dividing by m_j > 0 leaves 2 m_k < m_i, which is m_i > 2 m_k.
    """
    d = unknown("d")
    W = unknown("W")
    A = unknown("A")
    m_i = unknown("m_i")
    m_j = unknown("m_j")
    m_k = unknown("m_k")
    with given(d * W > A, m_j * m_k == A, 2 * W * d <= m_i * m_j, m_j > 0):
        return (
            show(2 * m_j * m_k < 2 * W * d)
            and show(2 * m_j * m_k < m_i * m_j)
            and show(m_i > 2 * m_k)
        )
