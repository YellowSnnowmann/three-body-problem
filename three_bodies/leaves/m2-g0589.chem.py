"""Leaf m2-g0589: at `s = -1` the fifth-pole quadratic value is positive.

Canonical micro-obligation g0589, consumer H773-17 of the child
`h773-fifth-pole-determinant-independence` (see
`three_bodies/leaves/m1-extract-h773-fifth-pole-determinant-independence.md`, row H773-17).
Ledger: undefined in this worktree; the claim is transcribed from the shard task exactly.

Exact hypotheses:

    s = -1,   A^2 + J^2 > 0.

Exact conclusion:

    A^2*(1-s)^2 - 4*J^2*s > 0.

Single step: row H773-16 writes the left side as `4*(A^2 + J^2)`; `4 > 0` and the sum is
above 0, so the product is above 0.

HOW THE CLAIM IS CHECKED.  The theorem below carries exactly the two antecedents above and
nothing else.  Inside `given` it shows three claims in turn:

  * `the_value_is_four_times_the_sum`: `A^2*(1-s)^2 - 4*J^2*s == 4*(A^2 + J^2)` under
    `s = -1` — the exact rewrite of H773-16, re-derived here rather than imported.
  * `four_times_a_positive_sum_is_positive`: `4*(A^2 + J^2) > 0` under `A^2 + J^2 > 0`,
    because `4 > 0` and a positive sum times a positive constant is positive.
  * the returned conclusion: `A^2*(1-s)^2 - 4*J^2*s > 0`, i.e. the first two together with
    the substitution.

No case split is needed: the implication has no disjunction in its hypotheses, and the theorem
is stated for all real `A`, `J`, `s`, so every real triple satisfying the two antecedents is
covered.  The desired conclusion is not placed among the givens: the only `given` facts are
`s == -1` and `A^2 + J^2 > 0`.

Joins made by reading (no program checks them): none.  Every step is exact polynomial
arithmetic and order reasoning over the reals.  No source is cited or read for the proof, no
float is used, there is no definite integral (A06), no trigonometry (A15), no wave-integral
composition, no other leaf is composed in, and there is no `sorry`.
"""

from chemlean import *

A = unknown("A")
J = unknown("J")
s = unknown("s")


@theorem
def g0589_the_value_at_s_minus_one_is_positive():
    """s = -1 and A^2 + J^2 > 0 imply A^2*(1-s)^2 - 4*J^2*s > 0.

    Substituting s = -1 into the left side gives (1-s)^2 = 4 and -4*J^2*s = 4*J^2, so
         A^2*(1-s)^2 - 4*J^2*s = 4*A^2 + 4*J^2 = 4*(A^2 + J^2).
    Since 4 > 0 and A^2 + J^2 > 0, the product 4*(A^2 + J^2) is above zero, hence so is the
    left side.  No case is dropped: the theorem quantifies over all reals, and the two
    hypotheses are exactly the stated antecedents.
    """
    with given(s == -1, A**2 + J**2 > 0):
        # H773-16: the value rewrites to 4*(A^2 + J^2) once s = -1 is substituted.
        show(A**2 * (1 - s) ** 2 - 4 * J**2 * s == 4 * (A**2 + J**2))
        # 4 > 0 times the strictly positive sum is strictly positive.
        show(4 * (A**2 + J**2) > 0)
        # The conclusion, from the two facts above.
        return show(A**2 * (1 - s) ** 2 - 4 * J**2 * s > 0)
