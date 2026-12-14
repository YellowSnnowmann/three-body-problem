"""Micro-obligation g0820 for consumers A (AM-40) and a7 (A7E-12).

Exact hypotheses: p in Q[x_1, ..., x_n]; exact rational x in Q^n.
Exact conclusion: p(x) in Q and its sign is decided by exact rational arithmetic.
Single step: substitute rationals; Q is closed under + and *, and ordered.

How the claim is encoded.  Every rational is written as a ratio a / b of integer
data with b > 0.  A polynomial is a finite sum of terms, and each term is a
finite product of such factors (its coefficient and its coordinate occurrences).
So p(x) is the value reached by a finite program that multiplies a running
product by the next factor and, at the end of each term, adds the product to a
running sum.  The program below proves the closure for *every* finite program of
that form: `repeats` is an induction over the number of steps, not a check of
finitely many lengths.  Hence every n, every degree and every number of terms is
covered, including the zero polynomial and the constant polynomial.

What this program checks, for every finite length and every number of factors:
  * `a_finite_product_of_rationals_is_rational`: a running product of rational
    factors stays a ratio of integer expressions, with a positive denominator.
  * `each_exact_step_keeps_a_ratio_of_integers`: a machine whose step either
    multiplies a running product by a rational factor or adds the product to a
    running sum keeps that sum a ratio of integer expressions, with a positive
    denominator, for any interleaving and any length.
  * `the_sign_is_decided_by_the_exact_numerator`: when A = NA / DA with DA > 0,
    the sign of A is the sign of NA, decided by the three exact cases.
  * `the_sign_of_the_difference_from_a_rational_is_decided`: the same for A - c
    with rational c, which is the comparison used by consumer a7 (A7E-12).

The recurrence uses only + and * with integer coefficients on a, b and the
selector s; no division and no float occurs.  Thus NA and DA are integer
expressions, DA is positive, and comparing NA with 0 is exact integer
arithmetic.  `DA > 0` says the denominator is positive, so it does not reverse
an order.

Joins made by reading: none.  The passage from a polynomial expression to its
multiply/add evaluation program is the definition of evaluating a polynomial (a
finite sum of finite products), not a separate mathematical fact.  Sources used:
none.  No float.  No `sorry`.  No A06 integral, no A15 trigonometry, no other
leaf and no wave-integral composition.
"""

from chemlean import *


@theorem
def a_finite_product_of_rationals_is_rational():
    """A product of any finite number of rationals is a ratio of integer expressions.

    The factor at a step is f = a / b with b > 0, as every rational is.  The
    running product T starts at 1 and changes to T * f; its numerator NT starts
    at 1 and changes to NT * a, and its denominator DT starts at 1 and changes
    to DT * b.  The invariant T * DT == NT and DT > 0 is kept, so T = NT / DT
    with NT, DT built from integer data by + and *.  The induction covers any
    number of factors.
    """
    T, NT, DT, f, a, b = (unknown(x) for x in ("T", "NT", "DT", "f", "a", "b"))
    return repeats(
        [(T, T * f), (NT, NT * a), (DT, DT * b)],
        start=[(T, 1), (NT, 1), (DT, 1)],
        keeps=[T * DT == NT, DT > 0],
        new=[f, a, b],
        each=[f * b == a, b > 0],
    )


@theorem
def each_exact_step_keeps_a_ratio_of_integers():
    """Any finite interleaving of + and * on rationals keeps the value a ratio.

    The state is a sum A and a current product T, with A * DA == NA,
    T * DT == NT, DA > 0, DT > 0.  A step has a selector s with s * (1 - s) == 0:
    s = 1 multiplies the current product T by a rational factor f = a / b with
    b > 0; s = 0 adds the current product T to the sum A and resets T to 1.  With
    q = s + (1 - s) * DT, the step is

        A'  = A + (1 - s) T
        NA' = NA q + NT DA (1 - s)
        DA' = DA q
        T'  = s T f + (1 - s)
        NT' = s NT a + (1 - s)
        DT' = s DT b + (1 - s)

    Each formula uses only + and * on integer data (a, b, s and the previous
    integer expressions), so NA and DA are integer expressions, and DA' > 0 is
    kept.  The induction is over any number of steps, so it covers every
    polynomial term list of every length.
    """
    A, T, NA, DA, NT, DT, s, f, a, b = (
        unknown(x) for x in ("A", "T", "NA", "DA", "NT", "DT", "s", "f", "a", "b")
    )
    q = s + (1 - s) * DT
    return repeats(
        [
            (A, A + (1 - s) * T),
            (NA, NA * q + NT * DA * (1 - s)),
            (DA, DA * q),
            (T, s * T * f + (1 - s)),
            (NT, s * NT * a + (1 - s)),
            (DT, s * DT * b + (1 - s)),
        ],
        start=[(A, 0), (NA, 0), (DA, 1), (T, 1), (NT, 1), (DT, 1)],
        keeps=[A * DA == NA, DA > 0, T * DT == NT, DT > 0],
        new=[s, f, a, b],
        each=[f * b == a, b > 0, s * (1 - s) == 0],
    )


@theorem
def the_sign_is_decided_by_the_exact_numerator():
    """When A = NA / DA with DA > 0, the sign of A is the sign of NA.

    DA > 0 makes the denominator positive, so multiplying by it does not change
    an order.  The sign of the exact numerator NA is decided by the three cases
    NA > 0, NA == 0, NA < 0; each gives the matching sign of A.
    """
    A, NA, DA = (unknown(x) for x in ("A", "NA", "DA"))
    with given(A * DA == NA, DA > 0):
        if NA > 0:
            return show(A > 0)
        if NA == 0:
            return show(A == 0)
        return show(A < 0)


@theorem
def the_sign_of_the_difference_from_a_rational_is_decided():
    """When A has a ratio representation and c is rational, A - c does too.

    With A * DA == NA, DA > 0, c * cd == cn and cd > 0, put
    N = NA * cd - cn * DA and D = DA * cd.  Then (A - c) * D == N and D > 0, so
    the sign of A - c is the sign of the exact integer expression N.  This is
    the comparison "I(x0) - c" of consumer a7 (row A7E-12); consumer A (row
    AM-40) uses the same statement with c = 0.
    """
    A, NA, DA, c, cn, cd = (unknown(x) for x in ("A", "NA", "DA", "c", "cn", "cd"))
    N = NA * cd - cn * DA
    with given(A * DA == NA, DA > 0, c * cd == cn, cd > 0):
        if N > 0:
            return show(A - c > 0)
        if N == 0:
            return show(A - c == 0)
        return show(A - c < 0)
