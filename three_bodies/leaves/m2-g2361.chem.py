"""Leaf m2-g2361: the dropped tail is at most the sum of the coefficient sizes times x^k.

Micro-obligation g2361, for consumer H72-17 (child H72, "Transport both finite energy
expansions back to launch", under parent H7).  Ledger entry: undefined; the exact
hypotheses and conclusion are the ones the task states and row H72-17 of
m1-extract-h72.md records.

Exact hypotheses:

  0 < x <= 1,
  fixed real a_k,...,a_l,
  tail(x) = sum_{j=k}^{l} a_j x^j.

Exact conclusion:

  |tail(x)| <= (sum_{j=k}^{l} |a_j|) * x^k.

Single step, the one in row H72-17:

  triangle inequality, then H72-16 (x^j <= x^k for k <= j) on each term.

Encoding.  Chemlean has no summation binder over a symbolic range, so the schema for
arbitrary k,l is written here at the two concrete fixed truncation orders the H72
extraction uses, (k,l) = (3,5) and (5,7).  At each order the coefficients a_k,...,a_l
are free real unknowns, quantified for every value, and the tail equation and the bound
are exactly the micro-implication at that order.  The general-symbolic-l schema is
D-SCHEMA-4 of m1-extract-h72.md, outside the prover's fragment; it is not claimed here.

Joins made by reading (no program here checks them): none inside either concrete
instance.  The passage from the two instances to the arbitrary-(k,l) schema is not
proved and is recorded as the gap D-SCHEMA-4, not as a join.  No `sorry`, no cited
source, no float, no A06 integral, no A15 trigonometry, no wave-integral composition.

Two helper theorems per instance carry the single step: one splits |a_k x^k + ...| into
the sum of the monomial sizes by the triangle inequality, the other bounds each monomial
by |a_j| x^k using H72-16 and |a_j| >= 0.  The micro-implication theorem combines them.
"""

from chemlean import *

# ---------------------------------------------------------------- (k, l) = (3, 5)
x = unknown("x")
a3 = unknown("a3")
a4 = unknown("a4")
a5 = unknown("a5")
tail_3_5 = unknown("tail_3_5")


@theorem
def abs_tail_3_5_by_monomials():
    """|tail_3_5| <= |a3 x^3| + |a4 x^4| + |a5 x^5| from the tail equation.

    The triangle inequality, split into two uses so each is checked: first
    |a3 x^3 + a4 x^4| <= |a3 x^3| + |a4 x^4|, then
    |(a3 x^3 + a4 x^4) + a5 x^5| <= |a3 x^3 + a4 x^4| + |a5 x^5|.  Substituting the
    tail equation puts tail_3_5 in place of the three-term sum.
    """
    with given(tail_3_5 == a3 * x**3 + a4 * x**4 + a5 * x**5):
        return show(
            abs(tail_3_5) <= abs(a3 * x**3) + abs(a4 * x**4) + abs(a5 * x**5),
            using=[
                abs(a3 * x**3 + a4 * x**4) <= abs(a3 * x**3) + abs(a4 * x**4),
                abs((a3 * x**3 + a4 * x**4) + a5 * x**5)
                <= abs(a3 * x**3 + a4 * x**4) + abs(a5 * x**5),
            ],
        )


@theorem
def monomials_below_power_3_5():
    """|a3 x^3| + |a4 x^4| + |a5 x^5| <= (|a3| + |a4| + |a5|) x^3.

    H72-16 gives x^4 <= x^3 and x^5 <= x^3 from 0 < x <= 1.  Each |a_j x^j| is
    |a_j| x^j because x^j >= 0, and multiplying x^j <= x^3 by |a_j| >= 0 gives
    |a_j| x^j <= |a_j| x^3.  Adding the three termwise bounds gives the sum bound.
    """
    with given(x > 0, x <= 1):
        return show(
            abs(a3 * x**3) + abs(a4 * x**4) + abs(a5 * x**5)
            <= (abs(a3) + abs(a4) + abs(a5)) * x**3,
            using=[
                abs(a3 * x**3) == abs(a3) * x**3,
                abs(a4 * x**4) == abs(a4) * x**4,
                abs(a5 * x**5) == abs(a5) * x**5,
                x**4 <= x**3,
                x**5 <= x**3,
            ],
        )


@theorem
def g2361_3_5():
    """Micro-obligation g2361 at (k,l) = (3,5): |tail_3_5| <= (|a3|+|a4|+|a5|) x^3.

    Antecedents exactly those of the micro-implication at this order: 0 < x <= 1 and
    tail_3_5 = a3 x^3 + a4 x^4 + a5 x^5.  The two helper theorems give the triangle
    split and the termwise power bound; together they are the single step.
    """
    with given(
        x > 0,
        x <= 1,
        tail_3_5 == a3 * x**3 + a4 * x**4 + a5 * x**5,
    ):
        return show(
            abs(tail_3_5) <= (abs(a3) + abs(a4) + abs(a5)) * x**3,
            using=[
                abs_tail_3_5_by_monomials.where([]),
                monomials_below_power_3_5.where([]),
            ],
        )


# ---------------------------------------------------------------- (k, l) = (5, 7)
b5 = unknown("b5")
b6 = unknown("b6")
b7 = unknown("b7")
tail_5_7 = unknown("tail_5_7")


@theorem
def abs_tail_5_7_by_monomials():
    """|tail_5_7| <= |b5 x^5| + |b6 x^6| + |b7 x^7| from the tail equation.

    The same two uses of the triangle inequality as at (3,5), now for the three terms
    of the (5,7) tail, and the tail equation substituted for the sum.
    """
    with given(tail_5_7 == b5 * x**5 + b6 * x**6 + b7 * x**7):
        return show(
            abs(tail_5_7) <= abs(b5 * x**5) + abs(b6 * x**6) + abs(b7 * x**7),
            using=[
                abs(b5 * x**5 + b6 * x**6) <= abs(b5 * x**5) + abs(b6 * x**6),
                abs((b5 * x**5 + b6 * x**6) + b7 * x**7)
                <= abs(b5 * x**5 + b6 * x**6) + abs(b7 * x**7),
            ],
        )


@theorem
def monomials_below_power_5_7():
    """|b5 x^5| + |b6 x^6| + |b7 x^7| <= (|b5| + |b6| + |b7|) x^5.

    H72-16 gives x^6 <= x^5 and x^7 <= x^5 from 0 < x <= 1; each monomial is
    |b_j| x^j because x^j >= 0; multiplying by |b_j| >= 0 and adding gives the bound.
    """
    with given(x > 0, x <= 1):
        return show(
            abs(b5 * x**5) + abs(b6 * x**6) + abs(b7 * x**7)
            <= (abs(b5) + abs(b6) + abs(b7)) * x**5,
            using=[
                abs(b5 * x**5) == abs(b5) * x**5,
                abs(b6 * x**6) == abs(b6) * x**6,
                abs(b7 * x**7) == abs(b7) * x**7,
                x**6 <= x**5,
                x**7 <= x**5,
            ],
        )


@theorem
def g2361_5_7():
    """Micro-obligation g2361 at (k,l) = (5,7): |tail_5_7| <= (|b5|+|b6|+|b7|) x^5.

    Antecedents exactly those of the micro-implication at this order: 0 < x <= 1 and
    tail_5_7 = b5 x^5 + b6 x^6 + b7 x^7.  The helpers supply the triangle split and the
    termwise power bound, the single step.
    """
    with given(
        x > 0,
        x <= 1,
        tail_5_7 == b5 * x**5 + b6 * x**6 + b7 * x**7,
    ):
        return show(
            abs(tail_5_7) <= (abs(b5) + abs(b6) + abs(b7)) * x**5,
            using=[
                abs_tail_5_7_by_monomials.where([]),
                monomials_below_power_5_7.where([]),
            ],
        )
