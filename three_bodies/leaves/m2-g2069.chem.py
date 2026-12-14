"""Micro-obligation g2069: the `Omega` constant is 3 n/4.

Consumer H23-E04, child `h23-outer-eccentricity-drift` (a leaf under parent H2, "Compute the
motion over one revolution in the band").  The ledger entry `gid = g2069` in shard-1.json
reads:

    hypotheses: a0 = 3 g/(4 s); sigma = n s/(2 g)
    conclusion: 2 a0 sigma = 3 n/4
    step: Substitute: 2 * 3 g/(4 s) * n s/(2 g) = 3 n/4; g and s cancel. [show;
    substitution. Already machine-checked: omega constant]

So the micro-implication has exactly two antecedents, the equations a0 = 3 g/(4 s) and
sigma = n s/(2 g), and the conclusion is 2 a0 sigma = 3 n/4.  The single step substitutes
both equations into the product: 2 * 3 g/(4 s) * n s/(2 g) = (6 g n s)/(8 s g) = 3 n/4,
with g and s cancelling.

The letters `a0` and `sigma` are names of real quantities, not Python variables; they are
carried as unknowns here so that the premises are the literal equations of the
micro-implication rather than definitions.

A quotient is written only where its bottom is not zero.  The equation a0 = 3 g/(4 s)
presupposes `s != 0`, and sigma = n s/(2 g) presupposes `g != 0`; every quotient below needs
the same.  chemlean refuses a division by a name until its nonzero is given, so the program
passes `given(s != 0)` and `given(g != 0)` for those definedness conditions.  They are what
the stated premises already presuppose, not further mathematical hypotheses; `n` is
unrestricted, as in the ledger.

Joins made by reading (no program checks them): none.  Every step is exact rational algebra
on the unknowns below.  No source is used, no float is used, there is no definite integral
(A06), no trigonometry (A15), and no wave-integral composition.  No `sorry`.
"""

from chemlean import *

g = unknown("g")
s = unknown("s")
n = unknown("n")
a0 = unknown("a0")
sigma = unknown("sigma")


@theorem
def the_substituted_product_is_three_n_over_four():
    """The arithmetic of the step alone: 2 * (3 g/(4 s)) * (n s/(2 g)) = 3 n/4.

    This substitutes the two quotient expressions into the product and cancels g and s.
    It holds as an identity of rational functions, for every n, every g != 0 and every
    s != 0, and it is the only arithmetic used to pass from the premises to the conclusion.
    """
    with given(s != 0), given(g != 0):
        return show(2 * (3 * g / (4 * s)) * (n * s / (2 * g)) == 3 * n / 4)


@theorem
def the_product_substitutes_the_two_premises():
    """Substitute both premises into the product: a0 sigma = (3 g/(4 s)) (n s/(2 g)).

    From a0 = 3 g/(4 s) and sigma = n s/(2 g), the product a0 sigma equals the product of
    the two right-hand sides.  This is the substitution step, with g, s != 0 for the
    quotients' definedness, and it holds for every n.
    """
    with (
        given(s != 0),
        given(g != 0),
        given(a0 == 3 * g / (4 * s)),
        given(sigma == n * s / (2 * g)),
    ):
        return show(a0 * sigma == (3 * g / (4 * s)) * (n * s / (2 * g)))


@theorem
def the_omega_constant_is_three_n_over_four():
    """Micro-obligation g2069, exactly: if a0 = 3 g/(4 s) and sigma = n s/(2 g), then
    2 a0 sigma = 3 n/4.

    The two antecedents are the equations of the micro-implication, with the quotients'
    definedness conditions `s != 0` and `g != 0` that they presuppose.  Substitute both into
    the product: 2 a0 sigma = 2 * 3 g/(4 s) * n s/(2 g) = (6 g n s)/(8 s g) = 3 n/4, as g
    and s cancel.  `n` is unrestricted and the conclusion is not among the givens.
    """
    with (
        given(s != 0),
        given(g != 0),
        given(a0 == 3 * g / (4 * s)),
        given(sigma == n * s / (2 * g)),
    ):
        substituted = the_product_substitutes_the_two_premises.where([])
        arithmetic = the_substituted_product_is_three_n_over_four.where([])
        return show(2 * a0 * sigma == 3 * n / 4, using=[substituted, arithmetic])
