"""Leaf m2-g1494: from h > 1, Rq > 0 and Rb = h Rq, the band Rq < Rb is strict.

Micro-obligation g1494 for the consumer S2X-06 under the child
"s2-transversal-exit-section" (parent S2).  Exact hypotheses: reals h > 1, Rq > 0 and Rb
with Rb = h Rq.  Exact conclusion: Rq < Rb and Rb - Rq = (h - 1) Rq > 0.  Single step:
multiply h > 1 by Rq > 0; h - 1 > 0.

The ledger text (shard-1.json, gid g1494) names Rq and Rb and the equality Rb = h Rq with
h > 1, Rq > 0.  This leaf is only the micro-implication that the step supplies; the
ledger's other content is not used and no other leaf is imported.

The conclusion is a conjunction of two parts, and the second part is itself a chain:

    Rq < Rb                                  (the strict inequality)
    Rb - Rq == (h - 1) Rq   and   (h - 1) Rq > 0

The program shows each part and then their conjunction, so nothing is left implicit.

Joins made by reading (no program checks them): the reading of "Rb - Rq = (h - 1) Rq > 0"
as the equality `Rb - Rq == (h - 1) Rq` together with the strict inequality
`(h - 1) Rq > 0`.  That is the meaning of a chain of a comparison with an equality, not a
geometric or analytic claim about the section.  There is no other join.  Each step is
exact rational order arithmetic over the three real unknowns h, Rq, Rb from the stated
antecedents.  No source is quoted, no float is used, no definite integral (A06), no
trigonometry (A15), and no other leaf is composed in.  No `sorry`.
"""

from chemlean import *


@theorem
def h_minus_one_is_positive():
    """Under h > 1:  h - 1 > 0.  The first half of the single step.

    Subtracting the same 1 from both sides of the strict inequality keeps it strict, so
    h - 1 > 0 for every real h above 1.
    """
    h = unknown("h")
    with given(h > 1):
        return show(h - 1 > 0)


@theorem
def a_product_of_two_positives_is_positive():
    """For all reals a, b: a > 0 and b > 0 give a * b > 0.

    A product of two positive reals is positive: the two signs agree and neither factor is
    zero.  Stated for every pair of reals, so it covers the product (h - 1) * Rq.
    """
    a = unknown("a")
    b = unknown("b")
    with given(a > 0, b > 0):
        return show(a * b > 0)


@theorem
def h_minus_one_times_Rq_is_positive():
    """Under h > 1 and Rq > 0:  (h - 1) * Rq > 0.

    By the first fact h - 1 > 0; with Rq > 0 the product of the two positive reals is
    positive.  This is the second half of the single step written out.
    """
    h = unknown("h")
    Rq = unknown("Rq")
    with given(h > 1, Rq > 0):
        return show((h - 1) * Rq > 0)


@theorem
def Rq_is_strictly_below_Rb():
    """Under h > 1, Rq > 0 and Rb = h Rq:  Rq < Rb.

    Multiply the strict inequality h > 1 by the positive Rq:  h Rq > Rq.  The defining
    equality Rb = h Rq puts Rb in for h Rq, giving Rq < Rb.  This is the single step.
    """
    h = unknown("h")
    Rq = unknown("Rq")
    Rb = unknown("Rb")
    with given(h > 1, Rq > 0, Rb == h * Rq, example=[h == 2, Rq == 1, Rb == 2]):
        return show(Rq < Rb)


@theorem
def Rb_minus_Rq_is_h_minus_one_times_Rq():
    """Under Rb = h Rq:  Rb - Rq == (h - 1) Rq.

    Substitute h Rq for Rb, then h Rq - Rq = (h - 1) Rq by factoring Rq.  This is the
    equality part of the conclusion.
    """
    h = unknown("h")
    Rq = unknown("Rq")
    Rb = unknown("Rb")
    with given(Rb == h * Rq, example=[h == 2, Rq == 1, Rb == 2]):
        return show(Rb - Rq == (h - 1) * Rq)


@theorem
def Rb_minus_Rq_is_positive():
    """Under h > 1, Rq > 0 and Rb = h Rq:  Rb - Rq > 0.

    Rb - Rq equals (h - 1) Rq, which is positive because h - 1 > 0 and Rq > 0.  This is
    the strict inequality part of the conclusion, with the equality already unfolded.
    """
    h = unknown("h")
    Rq = unknown("Rq")
    Rb = unknown("Rb")
    with given(h > 1, Rq > 0, Rb == h * Rq, example=[h == 2, Rq == 1, Rb == 2]):
        return show(Rb - Rq > 0)


@theorem
def g1494():
    """The micro-obligation: h > 1, Rq > 0 and Rb = h Rq give Rq < Rb and
    Rb - Rq = (h - 1) Rq > 0.

    The conclusion is the conjunction of its parts, run over every real triple
    (h, Rq, Rb) under exactly the three stated antecedents.  Each part is the single step:
    multiplying h > 1 by Rq > 0 gives Rq < h Rq, and h - 1 > 0 makes (h - 1) Rq > 0, with
    Rb = h Rq put in for h Rq.  No case is split off and none is dropped.
    """
    h = unknown("h")
    Rq = unknown("Rq")
    Rb = unknown("Rb")
    with given(h > 1, Rq > 0, Rb == h * Rq, example=[h == 2, Rq == 1, Rb == 2]):
        return show(Rq < Rb) and show(Rb - Rq == (h - 1) * Rq) and show(Rb - Rq > 0)
