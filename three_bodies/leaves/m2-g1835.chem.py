"""Leaf m2-g1835: `2 n > l - 2` for `n > l >= 0`.

Canonical micro-obligation g1835, consumer H72-12 under child `H72`.
Ledger: undefined in this worktree; the claim is transcribed from the shard task exactly.

Exact hypotheses: integers n, l with n > l >= 0.
Exact conclusion: 2 n > l - 2.
Single step: n > l gives 2 n > 2 l; 2 l >= l - 2 because l >= -2.

How the obligation is read here.  chemlean has one scalar domain for `unknown`: the exact
numbers, and the proof search reasons over the reals.  It has no separate integer sort, so
the integrality of `n` and `l` cannot be written as a hypothesis.  The two order hypotheses
`n > l` and `l >= 0` are carried exactly.  The program proves the claim for every pair of
exact numbers meeting those two hypotheses.  That domain contains every integer pair meeting
them, so the integer obligation is a special case: this is a strengthening of the same claim,
not a weakening.  No integrality is used in the step, and none is needed.

The single step is carried out literally.  `n > l` doubles to `2 n > 2 l`; `l >= 0` gives
`l >= -2`, hence `2 l >= l - 2`; chaining the strict and non-strict orders gives
`2 n > l - 2`.  Every move is exact order arithmetic over the unknowns; no case split by hand
is needed and none is dropped.

Joins made by reading (no program checks them): none.  Every step is exact arithmetic of
orders and linear terms over the two real unknowns `n` and `l`.  There is no `sorry`, no hand
join, no cited source, no definite integral (A06), no trigonometry (A15), no wave-integral
composition, and no float: the unknowns are symbolic and every constant is a whole number.
The desired conclusion `2 n > l - 2` is not among the givens, and no fact from another leaf
is used.
"""

from chemlean import *

n = unknown("n")
ell = unknown("l")


@theorem
def doubling_keeps_the_strict_order():
    """n > l  ==>  2 n > 2 l.

    Multiplying a strict order by the positive whole number 2 keeps it strict.  This is the
    first half of the single step.
    """
    with given(n > ell):
        return show(2 * n > 2 * ell)


@theorem
def twice_l_is_at_least_l_minus_two():
    """l >= 0  ==>  2 l >= l - 2.

    Since l >= 0, also l >= -2; adding l to both sides gives 2 l >= l - 2.  This is the
    second half of the single step.
    """
    with given(ell >= 0):
        return show(2 * ell >= ell - 2)


@theorem
def g1835():
    """n > l and l >= 0  ==>  2 n > l - 2.

    The exact conclusion of g1835.  The first hypothesis doubles to 2 n > 2 l; the second
    gives 2 l >= l - 2; the strict order 2 n > 2 l together with 2 l >= l - 2 carries
    2 n > l - 2.  Both halves are shown on this same path and the chain closes the claim.
    """
    with given(n > ell, ell >= 0):
        return show(2 * n > 2 * ell) and show(2 * ell >= ell - 2) and show(2 * n > ell - 2)
