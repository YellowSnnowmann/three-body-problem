"""Leaf m2-g0855: the lower bound `|q'| >= q0/2`, R3G-13 of r3-grid-approximation.

Canonical micro-obligation g0855, consumer R3G-13 of child `r3-grid-approximation`
(under parent R, LEAF_B.md).

Exact hypotheses (all of them, and nothing else):

    |q'| >= |q| - sqrt(2) delta;
    |q| >= q0 > 0;
    sqrt(2) delta <= q0/2.

Exact conclusion:

    |q'| >= q0/2.

Single step (as in the ledger): substitute `|q| >= q0` and `sqrt(2) delta <= q0/2`, then
`q0 - q0/2 = q0/2`.

WHAT THIS FILE PROVES
  * `the_arithmetic_core`: under `a >= q0` and `sqrt(2) delta <= q0/2`, the lower bound
    `a - sqrt(2) delta >= q0/2`.  This is the substitution and the `q0 - q0/2 = q0/2`
    arithmetic in one order step.
  * `the_transitive_step`: under `b >= a - sqrt(2) delta` and `a - sqrt(2) delta >= q0/2`,
    the conclusion `b >= q0/2`.
  * `g0855`: the micro-obligation itself, with exactly the three listed hypotheses (the chain
    `|q| >= q0 > 0` entered as the two facts `a >= q0` and `q0 > 0`), giving `b >= q0/2`.
  * `an_exact_instance_meets_the_hypotheses_and_conclusion`: an exact rational instance that
    meets every antecedent and the conclusion, so the antecedent set is not empty.

HOW `|q|`, `|q'|` AND `sqrt(2)` ARE ENTERED
  `|q|` and `|q'|` enter only through their values, as two real numbers `a` and `b`.  The
  implication is proved for arbitrary reals `a`, `b`; that is stronger than the norm case, so
  it covers `a = |q|` and `b = |q'|` without adding an antecedent.  No negativity of `a` or `b`
  is assumed or needed.

  `sqrt(2)` is a fixed positive constant.  The single step uses only that the very same term
  `sqrt(2) * delta` occurs in the first and third hypotheses; it never uses the value of
  `sqrt(2)` (not its square, not its size, not its sign).  The term `sqrt(2) * delta` is
  therefore entered through one symbolic constant `root2` multiplying `delta`.  Since the
  argument holds for every real `root2`, it holds in particular for `root2 = sqrt(2)`.  This is
  a generalisation, not an extra hypothesis: nothing is assumed about `root2`, and the claim is
  strictly stronger than the instance that names it `sqrt(2)`.

WHAT THIS PROGRAM DOES NOT CLAIM
  * It does not close consumer R3G-13's physical use or child `r3-grid-approximation`.  R3G-13
    is the pure order fragment; the reverse-triangle input that produces the hypothesis
    `|q'| >= |q| - sqrt(2) delta` is dropped in D7 of the child note and is not touched here.
  * No `sorry`, no hand join, no cited source, no A06 (FTC2), no A15 (symbolic trigonometry),
    no wave-integral composition, and no float.  No desired conclusion is written as a
    hypothesis, and no case is weakened or dropped.

Joins made by reading: none.  The whole claim is order arithmetic over the reals from the three
stated hypotheses.  The identification of a norm with a real number is the definition of the
norm, not a join between checked claims.
"""

from fractions import Fraction as Q

from chemlean import *

# The real values behind the two norms.  `a` stands for `|q|`, `b` for `|q'|`.  They are kept as
# unrestricted reals; the implication is proved for every real `a`, `b`, which covers the norms.
a = unknown("a")  # |q|
b = unknown("b")  # |q'|
q0 = unknown("q0")
delta = unknown("delta")

# `root2` is the symbolic constant standing for `sqrt(2)`.  Only the value of the product
# `root2 * delta` is used, and the same expression is used in both hypotheses.  Nothing about
# `root2` is assumed, so the result holds for every real `root2`, in particular for `sqrt(2)`.
root2 = unknown("root2")  # sqrt(2)


@theorem
def the_arithmetic_core():
    """a >= q0 and root2 * delta <= q0/2  ==>  a - root2 * delta >= q0/2.

    Substitute the two hypotheses into `a - root2 * delta` and use `q0 - q0/2 = q0/2`.
    """
    with given(a >= q0, root2 * delta <= q0 / 2):
        return show(a - root2 * delta >= q0 / 2)


@theorem
def the_transitive_step():
    """b >= a - root2 * delta and a - root2 * delta >= q0/2  ==>  b >= q0/2.

    The chain `b >= a - root2 * delta >= q0/2`.
    """
    lower = a - root2 * delta
    with given(b >= lower, lower >= q0 / 2):
        return show(b >= q0 / 2)


@theorem
def g0855():
    """|q'| >= |q| - sqrt(2) delta, |q| >= q0 > 0, sqrt(2) delta <= q0/2  ==>  |q'| >= q0/2.

    The exact conclusion of g0855, the order step of consumer R3G-13.  The two order
    substitutions give `a - sqrt(2) delta >= q0/2`, and the first hypothesis carries this to
    `b`.
    """
    with given(
        b >= a - root2 * delta,
        a >= q0,
        q0 > 0,
        root2 * delta <= q0 / 2,
    ):
        return show(
            b >= q0 / 2,
            using=[a - root2 * delta >= q0 / 2],
        )


# --- Non-vacuity: an exact instance of the hypotheses and the conclusion -----------------------
#
# root2 = 2, delta = 1, q0 = 4, a = 4, b = 2.  Then
#   b = 2 >= a - root2*delta = 4 - 2 = 2,
#   a = 4 >= q0 = 4,  q0 = 4 > 0,  root2*delta = 2 <= q0/2 = 2,
# and the conclusion b = 2 >= q0/2 = 2 holds.  Every antecedent is met and the conclusion is
# true, so the implication is not vacuous.

R2, D, Q0, A, B = Q(2), Q(1), Q(4), Q(4), Q(2)


@theorem
def an_exact_instance_meets_the_hypotheses_and_conclusion():
    """The exact instance root2 = 2, delta = 1, q0 = 4, a = 4, b = 2 meets every antecedent."""
    return B >= A - R2 * D and A >= Q0 and Q0 > 0 and R2 * D <= Q0 / 2 and B >= Q0 / 2
