"""Leaf m2-g3677: at `s = -1` the fifth-pole quadratic takes the value `4*(A^2 + J^2)`.

Canonical micro-obligation g3677, consumer H773-16 of the child
`h773-fifth-pole-determinant-independence` (row H773-16 of
`three_bodies/leaves/m1-extract-h773-fifth-pole-determinant-independence.md`).
Ledger: undefined in this worktree; the claim is transcribed from the shard task exactly.

Exact hypotheses:

    s = -1.

Exact conclusion:

    A^2*(1-s)^2 - 4*J^2*s = 4*(A^2 + J^2).

Single step: substitute `s = -1` into the left side.  Then `(1-s)^2 = (1-(-1))^2 = 2^2 = 4`
and `-4*J^2*s = -4*J^2*(-1) = 4*J^2`, so the left side is `4*A^2 + 4*J^2 = 4*(A^2 + J^2)`.

HOW THE CLAIM IS CHECKED.  The final theorem carries exactly the one antecedent `s == -1`
and nothing else.  Inside `given` it shows three claims in turn:

  * `one_minus_s_squared_at_minus_one`: `(1 - s)**2 == 4` under `s == -1`, the first
    substitution.
  * `minus_four_j_squared_s_at_minus_one`: `-4*J**2*s == 4*J**2` under `s == -1`, the second
    substitution.
  * `four_a_squared_plus_four_j_squared`: `4*A**2 + 4*J**2 == 4*(A**2 + J**2)`, the
    distributive rewrite of the sum.

The returned conclusion joins them: the left side rewrites to `4*A**2 + 4*J**2`, which is
`4*(A^2 + J^2)`.

No case split is needed: the implication has no disjunction in its hypothesis, and the theorem
is stated for all real `A`, `J`, `s`, so every real triple with `s = -1` is covered.  The
desired conclusion is not placed among the givens: the only `given` fact is `s == -1`.

Joins made by reading (no program checks them): none.  Every step is exact polynomial
arithmetic over the reals.  No source is cited or read for the proof, no float is used, there
is no definite integral (A06), no trigonometry (A15), no wave-integral composition, no other
leaf is composed in, and there is no `sorry`.
"""

from chemlean import *

A = unknown("A")
J = unknown("J")
s = unknown("s")


@theorem
def one_minus_s_squared_at_minus_one():
    """s = -1  ==>  (1 - s)**2 == 4.

    Substituting s = -1 gives 1 - (-1) = 2 and 2**2 = 4.
    """
    with given(s == -1):
        return show((1 - s) ** 2 == 4)


@theorem
def minus_four_j_squared_s_at_minus_one():
    """s = -1  ==>  -4*J**2*s == 4*J**2.

    Substituting s = -1 gives -4*J**2*(-1) = 4*J**2.
    """
    with given(s == -1):
        return show(-4 * J**2 * s == 4 * J**2)


@theorem
def four_a_squared_plus_four_j_squared():
    """4*A**2 + 4*J**2 == 4*(A**2 + J**2) for every real A and J.

    The common factor 4 distributes over the sum.
    """
    return show(4 * A**2 + 4 * J**2 == 4 * (A**2 + J**2))


@theorem
def g3677():
    """s = -1  ==>  A^2*(1-s)^2 - 4*J^2*s == 4*(A^2 + J^2).

    Substituting s = -1 makes (1-s)^2 = 4 and -4*J^2*s = 4*J^2, so the left side becomes
    4*A^2 + 4*J^2 = 4*(A^2 + J^2).  This is the exact conclusion of g3677, for all real A
    and J, under the single stated antecedent.
    """
    with given(s == -1):
        return show(
            A**2 * (1 - s) ** 2 - 4 * J**2 * s == 4 * (A**2 + J**2),
            using=[
                one_minus_s_squared_at_minus_one,
                minus_four_j_squared_s_at_minus_one,
                four_a_squared_plus_four_j_squared,
            ],
        )
