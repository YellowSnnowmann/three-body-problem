"""Micro-obligation g2641 for consumer H72-13 of `H72` under parent H7.

Canonical micro-obligation g2641, consumer H72-13 (child H72, row H72-13), a
child of parent H7.  Ledger: undefined in this worktree; the claim is
transcribed from the shard task exactly.

Exact hypotheses: 0 < x <= 1, l = 5, k = 3, n = 6.
Exact conclusion: x^(2n) = x^12 <= x^(l-2) = x^3 = x^k.
Single step: on 0 < x <= 1 a larger exponent gives a smaller power; 12 >= 3.

The parameters l, k, n are fixed whole numbers, so their values 5, 3, 6 are
written as Python constants below and substituted into the exponents.  They are
definitions, not assumptions.  The one genuine antecedent is 0 < x <= 1, carried
as the two comparisons x > 0 and x <= 1; these are exactly the antecedents of
the micro-implication, and nothing else is assumed.  The conclusion is not among
the givens.

Joins made by reading (no program checks them): none.  Every step is exact
algebra and order arithmetic over the single real unknown x.  There is no flow,
no join, no cited source, no A06 integral, no A15 trigonometry, no wave
composition and no composition dependency on another leaf.  No float is used:
the unknown is symbolic and every exponent is a whole number.
"""

from chemlean import *

x = unknown("x")

# The fixed parameters of the micro-obligation.  l = 5, k = 3, n = 6.
L = 5
K = 3
N = 6


@theorem
def the_exponent_identity():
    """x**12 = x**3 * x**9, by the exponent laws."""
    return show(x ** (2 * N) == x ** (L - 2) * x ** ((2 * N) - (L - 2)))


@theorem
def ninth_power_of_x_is_at_most_one():
    """From 0 < x <= 1: x**9 <= 1, since raising a number in (0, 1] keeps it there."""
    with given(x > 0, x <= 1):
        return show(x ** ((2 * N) - (L - 2)) <= 1)


@theorem
def cube_of_x_is_positive():
    """From x > 0: x**3 > 0, a positive number raised to a whole power."""
    with given(x > 0):
        return show(x ** (L - 2) > 0)


@theorem
def twelfth_power_is_at_most_the_cube():
    """From 0 < x <= 1: x**12 <= x**3.

    Since x**12 = x**3 * x**9, x**9 <= 1 and x**3 > 0, the factor x**9 does not
    increase x**3.  This is the single step: the larger exponent 12 gives the
    smaller power.
    """
    with given(x > 0, x <= 1):
        return show(
            x ** (2 * N) <= x ** (L - 2),
            using=[
                x ** (2 * N) == x ** (L - 2) * x ** ((2 * N) - (L - 2)),
                x ** ((2 * N) - (L - 2)) <= 1,
                x ** (L - 2) > 0,
            ],
        )


@theorem
def the_middle_exponent_equals_k():
    """x^(l-2) = x^k, because l - 2 = 3 = k."""
    return show(x ** (L - 2) == x**K)


@theorem
def g2641():
    """The micro-obligation g2641, with exactly its antecedent 0 < x <= 1.

    With l = 5, k = 3, n = 6: x^(2n) = x^12 <= x^(l-2) = x^3 = x^k.  The
    power x^12 is x^3 times x^9, the factor x^9 is at most 1 and x^3 is
    positive, so x^12 <= x^3; the two exponents l - 2 and k both equal 3.
    """
    with given(x > 0, x <= 1):
        return show(
            x ** (2 * N) <= x ** (L - 2),
            using=[
                x ** (2 * N) == x ** (L - 2) * x ** ((2 * N) - (L - 2)),
                x ** ((2 * N) - (L - 2)) <= 1,
                x ** (L - 2) > 0,
            ],
        ) and show(x ** (L - 2) == x**K)


@theorem
def the_antecedents_have_a_model():
    """Non-vacuity: x = 1/2 meets 0 < x <= 1 and the conclusion.

    The program checks the antecedent and the conclusion at the exact rational
    x = 1/2, so g2641 is not true only because nothing meets its hypotheses.
    """
    with given(x == 1 / 2):
        return (
            show(x > 0)
            and show(x <= 1)
            and show(x ** (2 * N) <= x ** (L - 2))
            and show(x ** (L - 2) == x**K)
        )
