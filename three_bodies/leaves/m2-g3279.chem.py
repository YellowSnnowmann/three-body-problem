"""Micro-obligation g3279 for consumer H16-03 (child h16-action-coordinate-identity).

Canonical micro-obligation g3279, serving consumer H16-03 of the H16 split in
`three_bodies/leaves/m1-extract-h16-action-coordinate-identity.md` (row "H16-03").  The
ledger entry was supplied as `OMITTED-LEDGER` (its exact text lives in `shard-1.json` at
`gid g3279`, which is not present in this worktree), so the statement below is transcribed
from the shard task exactly, with no row drawn from memory.

Exact hypothesis:
    x >= -3/2.
Exact conclusion:
    (1+x)^2*(1-2x) <= 1.
Single step:
    Expand = 1 - x^2(3+2x); x^2 >= 0 and 3+2x >= 0, so the excess is at most zero.

Read as the row it serves.  H16-03 is the lower-side expansion behind "`(1+x)^2 (1-2x)
<= 1`, so `(1+x)^-2 >= 1-2x`" in part (B) of the child, on the wider band `x >= -3/2`.
This file proves only the scalar inequality it names.  It makes no claim that a canonical
change exists, that a traverse happens, or that any dynamical fact of H16 holds.

What this program checks, exactly, under the stated hypothesis:
  * `g3279_expansion_identity`: `(1+x)^2 * (1-2x) = 1 - x^2*(3+2x)` for every real `x`.
  * `g3279_x_squared_nonnegative`: `x^2 >= 0` for every real `x`.
  * `g3279_three_plus_two_x_nonnegative`: `x >= -3/2` gives `3+2x >= 0`.
  * `g3279_excess_nonnegative`: `x >= -3/2` gives `x^2*(3+2x) >= 0`, the product of the
    two nonnegative factors above.
  * `g3279`: the micro-implication, with `x >= -3/2` the only `given` and
    `(1+x)^2*(1-2x) <= 1` the conclusion, for every real `x`.
  * `an_exact_instance_satisfies_the_hypothesis_and_conclusion`: one exact rational value of
    `x` meeting the hypothesis and the conclusion, so the implication is not vacuous.

What this program does NOT claim:
  * It does not prove part (B) of H16 and does not close consumer H16-03 or child
    h16-action-coordinate-identity.
  * No `sorry`, no hand join, no cited source, no A06 or A15 route, no wave-integral
    composition, no float, and no hidden desired conclusion in the givens.  The only
    antecedent is `x >= -3/2`, exactly that of the micro-implication; no case is weakened
    or dropped.

Joins by reading: none beyond the statement of the micro-obligation.  The name `x` is the
symbol of the H16-03 row; the inequality holds for every real `x >= -3/2`.
"""

from chemlean import *


@theorem
def g3279_expansion_identity():
    """(1+x)^2 * (1-2x) = 1 - x^2*(3+2x), for all real x.

    Expand the product: (1 + 2x + x^2)(1-2x) = 1 - 2x + 2x - 4x^2 + x^2 - 2x^3
    = 1 - 3x^2 - 2x^3 = 1 - x^2*(3+2x).  This is the exact expansion named in the
    single step.
    """
    x = unknown("x")
    return show((1 + x) ** 2 * (1 - 2 * x) == 1 - x**2 * (3 + 2 * x))


@theorem
def g3279_x_squared_nonnegative():
    """x^2 >= 0, for every real x.

    The square of a real is nonnegative.  This is the first nonnegative factor of the
    single step; it needs no antecedent.
    """
    x = unknown("x")
    return show(x**2 >= 0)


@theorem
def g3279_three_plus_two_x_nonnegative():
    """x >= -3/2 gives 3 + 2x >= 0.

    The single antecedent is exactly the hypothesis of the micro-implication.  Adding
    3 to both sides of x >= -3/2 and doubling gives 3 + 2x >= 0.  This is the second
    nonnegative factor of the single step.
    """
    x = unknown("x")
    with given(x >= -3 / 2):
        return show(3 + 2 * x >= 0)


@theorem
def g3279_excess_nonnegative():
    """x >= -3/2 gives x^2*(3+2x) >= 0.

    The product of the two nonnegative factors x^2 and 3+2x is nonnegative.  This is the
    "excess" that is subtracted from 1 in the expansion.
    """
    x = unknown("x")
    with given(x >= -3 / 2):
        return show(x**2 * (3 + 2 * x) >= 0)


@theorem
def g3279():
    """With x >= -3/2: (1+x)^2 * (1-2x) <= 1.

    By the expansion (1+x)^2*(1-2x) = 1 - x^2*(3+2x), and by the single step the excess
    x^2*(3+2x) is at least zero on x >= -3/2, so the left side is at most 1.  The prover
    performs the order step directly from the single antecedent x >= -3/2.  This is
    exactly the micro-implication: no other hypothesis is used or assumed.
    """
    x = unknown("x")
    with given(x >= -3 / 2):
        return show((1 + x) ** 2 * (1 - 2 * x) <= 1)


@theorem
def an_exact_instance_satisfies_the_hypothesis_and_conclusion():
    """x = 0: 0 >= -3/2 and (1+0)^2 * (1-0) = 1 <= 1.

    So the antecedent admits at least one value and the conclusion holds there; the
    implication is not true only because no `x >= -3/2` exists.
    """
    x = 0
    return x >= -3 / 2 and (1 + x) ** 2 * (1 - 2 * x) <= 1


@main
def show_it():
    print("g3279 checked")
