"""Micro-obligation g3557 for consumer H773-01 of `h773-fifth-pole-determinant-independence`.

The exact claim, transcribed from the shard task:

    H: x = n^2 - l^2;  y = 2 n l;  (n l)^2 > 0;  (n^2 - l^2)^2 > 0.
    C: x^2 > 0  and  y^2 > 0.
    Step: x^2 = (n^2 - l^2)^2 > 0;  y^2 = 4 (n l)^2 > 0 since 4 > 0.

The ledger entry for this obligation is undefined in this worktree; the claim above is the
implication stated in the task, and nothing is added to it.

This is elementary exact order arithmetic.  The first conjunct is the given
`(n^2 - l^2)^2 > 0` read through the defining equality `x = n^2 - l^2`.  The second needs a
little work: `y = 2 n l` gives `y^2 = (2 n l)^2 = 4 (n l)^2`, and `4 > 0` times the given
`(n l)^2 > 0` is positive.

Joins made by reading (no program checks them): none.  Every step is exact polynomial and
order arithmetic over the four real unknowns `x`, `y`, `n` and `l`.  There is no flow, no
normal form, no remainder estimate, no cited source, no integral (A06), no trigonometry
(A15) and no wave-integral or other composition.  No float is used: the unknowns are exact
reals and every coefficient is a whole number.  The antecedents of the implication are
exactly the four `given` facts of the main theorem; the desired conclusion is not among them.
"""

from chemlean import *

# One unknown for each symbol of the obligation.  `unknown(name)` is an exact real.  The
# Python name `ell` carries the symbol `l`, which is the letter in the obligation; it is not
# a separate hypothesis.
x = unknown("x")
y = unknown("y")
n = unknown("n")
ell = unknown("l")


@theorem
def x_squared_is_positive():
    """x^2 > 0 from x = n^2 - l^2 and (n^2 - l^2)^2 > 0.

    Substituting the defining equality into x^2 gives exactly the given square, which is
    positive.  This is the first conjunct of the conclusion.
    """
    with given(x == n**2 - ell**2), given((n**2 - ell**2) ** 2 > 0):
        return show(x**2 > 0)


@theorem
def four_times_nl_squared_is_positive():
    """4 (n l)^2 > 0 from (n l)^2 > 0 and 4 > 0.

    A positive number times the positive square (n l)^2 is positive; 4 is positive.  This is
    the positivity that the square of y reduces to.
    """
    with given((n * ell) ** 2 > 0):
        return show(4 * (n * ell) ** 2 > 0)


@theorem
def y_squared_is_positive():
    """y^2 > 0 from y = 2 n l and (n l)^2 > 0.

    Squaring the defining equality gives y^2 = (2 n l)^2 = 4 (n l)^2, which is positive by
    `four_times_nl_squared_is_positive`.  This is the second conjunct of the conclusion.
    """
    with given(y == 2 * n * ell), given((n * ell) ** 2 > 0):
        return show(y**2 > 0, using=[four_times_nl_squared_is_positive])


@theorem
def g3557():
    """The micro-obligation under its exact antecedents: x^2 > 0 and y^2 > 0.

    The hypotheses are exactly the four of the micro-implication: the two defining equalities
    for x and y, and the two positive squares.  The first conjunct comes from the given
    square through `x = n^2 - l^2`; the second from `y = 2 n l` together with `(n l)^2 > 0`.
    """
    with (
        given(x == n**2 - ell**2),
        given(y == 2 * n * ell),
        given((n * ell) ** 2 > 0),
        given((n**2 - ell**2) ** 2 > 0),
    ):
        return show(x**2 > 0, using=[x_squared_is_positive]) and show(
            y**2 > 0, using=[y_squared_is_positive]
        )
