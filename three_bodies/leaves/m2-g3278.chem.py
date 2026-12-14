"""Micro-obligation g3278, serving consumer H16-01 of child h16-action-coordinate-identity.

Canonical micro-obligation g3278, taken from the mechanical micro-ledger
`three_bodies/leaves/m1-extract-h16-action-coordinate-identity.md`, row H16-01.

Exact hypothesis:
    x >= 0.
Exact conclusion:
    (1+x)^2 * (1-2x) <= 1.
Single step:
    expand (1+x)^2 (1-2x) = 1 - 3 x^2 - 2 x^3; x^2 >= 0 and x^3 >= 0 make the excess at most
    zero.

Read as the row it serves.  The claim is one side of the two-sided expansion of
(1+x)^-2 that the child h16 uses: x >= 0 gives (1+x)^2 (1-2x) <= 1, hence
(1+x)^-2 >= 1 - 2x.  This file proves only that scalar inequality; it makes no claim that x is
small, that the action coordinate exists, or that any dynamical estimate of h16 holds.

What this program checks, exactly, under the stated assumption:
  * `the_action_expansion_is_one_less_three_x_squared_and_two_x_cubed`: the polynomial
    identity (1+x)^2 (1-2x) = 1 - 3 x^2 - 2 x^3, for every real x and with no hypothesis.
  * `a_nonnegative_square_is_nonnegative` and `a_nonnegative_cube_is_nonnegative`: x >= 0 gives
    each of the two added terms is at least zero.
  * `g3278`: under the single hypothesis x >= 0 it shows (1+x)^2 (1-2x) <= 1, using the
    expansion above.  These are exactly the hypothesis and the conclusion of the row.
  * `an_exact_instance_satisfies_the_hypothesis_and_conclusion`: one exact rational instance
    meeting the hypothesis and the conclusion.

What this program does NOT claim:
  * It does not prove the action coordinate identity, an error bound, or any dynamical fact of
    child h16.  It is the one scalar implication the consumer H16-01 takes from the ledger.
  * No `sorry`, no hand join, no cited source, no A06 or A15 route, no wave-integral
    composition, no float, and no hidden desired conclusion in the givens.  The antecedent is
    exactly `x >= 0`, and no case is weakened or dropped.

Joins by reading: none beyond the statement of the micro-obligation.  The algebra holds for
every real value of x.
"""

from fractions import Fraction as Q

from chemlean import *

_x = unknown("x")


# --- The expansion the single step uses, with no hypothesis -------------------------------------


@theorem
def the_action_expansion_is_one_less_three_x_squared_and_two_x_cubed():
    """(1+x)^2 (1-2x) = 1 - 3 x^2 - 2 x^3, an identity for every real x.

    Multiply out the left side and collect: (1 + 2x + x^2)(1 - 2x) = 1 - 2x + 2x - 4x^2 +
    x^2 - 2x^3 = 1 - 3x^2 - 2x^3.  No sign of x is used, so this stands on nothing.
    """
    return show((1 + _x) ** 2 * (1 - 2 * _x) == 1 - 3 * _x**2 - 2 * _x**3)


# --- The two nonnegativity facts the single step uses -------------------------------------------


@theorem
def a_nonnegative_square_is_nonnegative():
    """x >= 0 gives x^2 >= 0."""
    with given(_x >= 0):
        return show(_x**2 >= 0)


@theorem
def a_nonnegative_cube_is_nonnegative():
    """x >= 0 gives x^3 >= 0."""
    with given(_x >= 0):
        return show(_x**3 >= 0)


# --- The micro-implication ----------------------------------------------------------------------


@theorem
def g3278():
    """x >= 0  ==>  (1+x)^2 (1-2x) <= 1.

    By the expansion the left side is 1 - 3x^2 - 2x^3.  Since x^2 >= 0 and x^3 >= 0, the
    excess 1 - (1 - 3x^2 - 2x^3) = 3x^2 + 2x^3 is at least zero, so the left side is at most 1.
    This is exactly the single hypothesis and the single conclusion of row H16-01.
    """
    with given(_x >= 0):
        return show(
            (1 + _x) ** 2 * (1 - 2 * _x) <= 1,
            using=[the_action_expansion_is_one_less_three_x_squared_and_two_x_cubed],
        )


# --- Non-vacuity: an exact rational instance of the hypothesis and the conclusion ---------------

X0 = Q(1, 3)


@theorem
def an_exact_instance_satisfies_the_hypothesis_and_conclusion():
    """x = 1/3: x >= 0, and (1+x)^2 (1-2x) = (16/9)(1/3) = 16/27 <= 1."""
    return X0 >= 0 and (1 + X0) ** 2 * (1 - 2 * X0) <= 1


@main
def show_it():
    print("g3278 checked")
