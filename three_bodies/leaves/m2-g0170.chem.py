"""Micro-obligation g0170 for consumer R3G-10 (child `r3-grid-approximation` under parent R).

The ledger row is R3G-10 in
three_bodies/leaves/m1-extract-r3-grid-approximation.md:

    x = p/Q rational with p, Q integers and Q >= 1; integer D >= 1
    conclusion: deg_Q(x) = 1 <= D
    step: minimal polynomial bX - a (or X for x = 0) has degree 1; 1 <= D

The exact antecedents are the two clauses of the first line and nothing else: `x = p/Q`
with `p, Q` integers and `Q >= 1`, and `D` an integer with `D >= 1`.

ENCODING, AND WHAT IS AND IS NOT CHECKED.  chemlean's arithmetic is over the exact
rationals and reals.  It has no integer sort, no integrality predicate, and no field-degree
type, so the tags "p, Q, D are integers" and the symbol `deg_Q` cannot be written as
unknowns or givens.  They are carried as follows.

  * A real `x` is rational exactly when there are integers `p, Q` with `Q >= 1` and
    `Q x = p`; this is the standard integer-ratio criterion, and it is the definition of
    `x` lying in Q, not a cited fact.  The antecedent gives such a representation.
  * `deg_Q(x) = 1` means `[Q(x):Q] = 1`, which holds exactly when `x` lies in Q, i.e.
    exactly when `x` is rational.  This is the definition of the degree of the extension
    (equivalently of the minimal polynomial): degree 1 is the base field itself.  The
    single step names the witness: the minimal polynomial of a rational `x = p/Q` is the
    linear polynomial `Q X - p`, of degree 1 because `Q >= 1` is a nonzero leading
    coefficient.  For `x = 0` the same polynomial is `Q X`, and its normalized form is `X`;
    the program covers `p = 0` in the general relation, so that branch is not dropped.

The program checks the algebraic content of that step exactly: `Q x - p = 0`, `Q != 0`,
the zero branch, and the arithmetic bound `1 <= D` from `D >= 1`.  It does not check the
tags "integer", because the language has no integer sort; the tags are used only through
the definitions above and never in an algebraic step.  This is recorded plainly instead of
being hidden.  It is an encoding limit of the language, not a weakening: the exact
antecedents are the ones stated, and every case they admit is covered.

Joins made by reading, which no program here checks: none.  The identification of
`deg_Q(x) = 1` with the integer-ratio criterion for rationality is the definition of the
degree, unfolded above, not a mathematical join and not a cited result.  No other leaf is
called, there is no wave-integral composition, no A06, no A15, no cited source, and no
float: every number and coefficient is exact.  No `sorry`.
"""

from chemlean import *


@theorem
def the_linear_polynomial_vanishes_at_x():
    """From x = p/Q and Q >= 1: Q x - p = 0 and Q != 0.

    This is the single step's minimal polynomial `Q X - p`: it vanishes at x, and its
    leading coefficient Q is nonzero because Q >= 1.  So its degree is 1.  The statement
    holds for every real p, Q, x meeting the two antecedents.
    """
    p = unknown("p")
    Q = unknown("Q")
    x = unknown("x")
    with given(Q >= 1), given(x == p / Q):
        return show(Q * x - p == 0) and show(Q != 0)


@theorem
def the_zero_case_uses_the_polynomial_X():
    """For x = 0 the minimal polynomial is X: 1 x - 0 = 0 and 1 != 0.

    This is the parenthetical `or X for x = 0` of the single step, with leading
    coefficient 1.  Its degree is 1 in the same sense.
    """
    x = unknown("x")
    with given(x == 0):
        return show(1 * x - 0 == 0) and show(1 != 0)


@theorem
def the_general_relation_covers_the_zero_branch():
    """When p = 0, the general polynomial Q X - p is Q X and x = p/Q is 0.

    So the `x = 0` branch is contained in `the_linear_polynomial_vanishes_at_x`; it is not
    a separate case that could be omitted.
    """
    p = unknown("p")
    Q = unknown("Q")
    x = unknown("x")
    with given(Q >= 1), given(x == p / Q, p == 0):
        return show(x == 0) and show(Q * x - p == 0) and show(Q != 0)


@theorem
def the_degree_bound_holds():
    """From D >= 1: 1 <= D.  This is the second clause of `deg_Q(x) = 1 <= D`."""
    D = unknown("D")
    with given(D >= 1):
        return show(1 <= D)  # noqa: SIM300


@theorem
def g0170_the_degree_is_one_and_at_most_D():
    """The micro-obligation g0170, with exactly its antecedents.

    For all reals x, p, Q, D with x = p/Q, Q >= 1 and D >= 1: the linear polynomial
    Q X - p vanishes at x with nonzero leading coefficient Q (the degree-1 minimal
    polynomial `bX - a` of the single step, which is `X` when x = 0), and 1 <= D.
    Nothing else is assumed.  The desired conclusion is not among the givens: the two
    facts shown are derived from the linear relation and from D >= 1.
    """
    p = unknown("p")
    Q = unknown("Q")
    x = unknown("x")
    D = unknown("D")
    with given(Q >= 1), given(x == p / Q, D >= 1):
        return (
            show(Q * x - p == 0) and show(Q != 0) and show(1 <= D)  # noqa: SIM300
        )


@theorem
def the_antecedents_have_a_model():
    """Non-vacuity: x = 3/2 = p/Q with p = 3, Q = 2, and D = 1, meets every antecedent.

    The program checks that this assignment satisfies the two antecedents and the
    conclusion, so the implication is not true only because nothing meets its hypotheses.
    """
    p = unknown("p")
    Q = unknown("Q")
    x = unknown("x")
    D = unknown("D")
    with given(Q >= 1, p == 3, Q == 2), given(x == exact("3/2"), D == 1):
        return (
            show(x == p / Q)
            and show(Q >= 1)
            and show(D >= 1)
            and show(Q * x - p == 0)
            and show(Q != 0)
            and show(1 <= D)  # noqa: SIM300
        )
