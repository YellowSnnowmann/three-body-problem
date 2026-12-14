"""Leaf m2-g0648: the floor budget `(N0 - 1) e <= m/2`, micro-obligation M1O-A4.

Canonical micro-obligation g0648, consumer M1O-A4 of the child
`m1o-outside-band-lyapunov` (Theorem A of that child: the absolute per-trip floor
`e = C/B^p > 0` and the Archimedean budget over exact rationals), of LEAF_B.md.
Row M1O-A4 of m1-extract-m1o-outside-band-lyapunov.md.

Exact hypotheses, as the ledger row states them:

    x = m/(2e),  N0 = floor(x) + 1,  e > 0.

Exact conclusion:

    (N0 - 1) e <= m/2.

Single step, as the ledger row states it: `floor(x) <= x`, multiply by `e > 0`, and
`x e = m/2`.

WHAT THIS FILE PROVES
  * `the_scaled_order_step`: from `N0 - 1 <= x` and `e > 0`, multiplying by the
    positive `e` keeps the order: `(N0 - 1)*e <= x*e`.  This is the multiplication
    half of the single step.
  * `the_substitution_step`: from `x = m/(2e)` and `e > 0`, the product `x*e` is
    `m/2`.  This is the substitution half of the single step.
  * `g0648_floor_budget`: from `e > 0`, `x = m/(2e)` and `N0 - 1 <= x`, the exact
    conclusion `(N0 - 1)*e <= m/2`.  It takes the two halves above in `using`; the
    prover shows that each half's given follows from this theorem's hypotheses, then
    uses each half's conclusion, so the chain is checked.
  * `an_exact_instance_meets_the_hypotheses_and_conclusion`: the exact rational
    instance `e = 1, m = 10, x = 5, N0 = 6` meets every antecedent taken by the
    program and the conclusion, so that antecedent set is not empty.

THE FLOOR STEP IS NOT MACHINE-CHECKED, AND THIS IS WHY THE LEAF IS A CANDIDATE
  The ledger's hypothesis is `N0 = floor(x) + 1`, and its step uses `floor(x) <= x`.
  chemlean's proof language has no integer type and no floor function: every
  `unknown` is a real number, and `given(...)` accepts only polynomial comparisons
  of reals (see `m2-g1626`, which records the same limit for `gcd` and remainder).
  So `floor(x)` cannot be written in a program, and `N0 = floor(x) + 1` cannot be
  given.  The program therefore takes the lower bracket `N0 - 1 <= x`, which is
  exactly `floor(x) <= x` rearranged once `N0 = floor(x) + 1`, as its hypothesis on
  `N0`.  That bracket is the only part of the floor definition the single step uses;
  the upper bracket `x < N0` is unused.  Proving from the lower bracket alone proves
  a statement that is stronger than the obligation (it holds for more `N0`), so the
  conclusion is not weakened.  But the derivation of the bracket from the floor
  definition is a reading step, not a checked one.  Hence: no `sorry`, no cited
  source, no A06 (FTC2), no A15 (symbolic trigonometry), no composition with another
  leaf, no float, and no desired conclusion written as a hypothesis -- yet the leaf
  does not claim strict closure, because the floor fact itself is uncheckable here.

Joins made by reading: the floor lower bracket, `N0 = floor(x) + 1` giving
`N0 - 1 <= x`, is the only one.  The language cannot express it (no integer type, no
floor), so the program takes the bracket as a hypothesis; deriving it from the floor
definition is a reading step.  No other claim is left unchecked.  `x`, `m`, `e` and
`N0` are arbitrary reals carrying only the stated hypotheses; the only positivity
used is `e > 0`, which lets the order survive multiplication and makes `e` a legal
divisor.  Reading `e` as the child's per-trip floor `C/B^p` and `m` as its budget is a
physical identification, not a join between proved claims, and nothing here rests on
it.
"""

from fractions import Fraction as Q

from chemlean import *

# The four real numbers of the micro-obligation.  `e > 0` is the only positivity.
x = unknown("x")
m = unknown("m")
e = unknown("e", above=0)
N0 = unknown("N0")


@theorem
def the_scaled_order_step():
    """N0 - 1 <= x and e > 0  ==>  (N0 - 1)*e <= x*e.

    Multiply the order `N0 - 1 <= x` by the positive `e`.  This is the multiplication
    half of the single step.
    """
    with given(N0 - 1 <= x):  # noqa: SIM300 (as stated)
        return show((N0 - 1) * e <= x * e)


@theorem
def the_substitution_step():
    """x = m/(2e) and e > 0  ==>  x*e = m/2.

    Substitute `x = m/(2e)` into `x*e`; `e > 0` makes `e` a legal divisor, so the
    product is `m/2`.  This is the substitution half of the single step.
    """
    with given(x == m / (2 * e)):
        return show(x * e == m / 2)


@theorem
def g0648_floor_budget():
    """e > 0; x = m/(2e); N0 - 1 <= x  ==>  (N0 - 1)*e <= m/2.

    The exact conclusion of g0648, M1O-A4.  The order step gives
    `(N0 - 1)*e <= x*e`; the substitution step gives `x*e = m/2`; together they give
    the conclusion.  The two halves are taken as theorems in `using`: the prover shows
    each one's given from the hypotheses here before taking its conclusion, so the
    chain is checked and not assumed.
    """
    with given(x == m / (2 * e), N0 - 1 <= x):  # noqa: SIM300 (as stated)
        return show(
            (N0 - 1) * e <= m / 2,
            using=[the_scaled_order_step, the_substitution_step],
        )


# --- Non-vacuity: an exact instance of the hypotheses and the conclusion -----------------------
#
# e = 1, m = 10, x = 5, N0 = 6.  Then x = m/(2e) = 10/2 = 5, N0 - 1 = 5 <= x = 5,
# and (N0 - 1)*e = 5 <= m/2 = 5.  Every antecedent the program takes is met and the
# conclusion holds, so the implication is not vacuous.

E, M, X, N_0 = Q(1), Q(10), Q(5), Q(6)


@theorem
def an_exact_instance_meets_the_hypotheses_and_conclusion():
    """The exact instance e = 1, m = 10, x = 5, N0 = 6 meets every antecedent taken."""
    return E > 0 and X == M / (2 * E) and N_0 - 1 <= X and (N_0 - 1) * E <= M / 2
