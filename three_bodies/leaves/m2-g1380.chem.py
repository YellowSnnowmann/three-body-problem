"""Micro-obligation g1380, serving consumer M1O-A5 (child m1o-outside-band-lyapunov).

Canonical micro-obligation g1380 of the micro-ledger in
`three_bodies/leaves/m1-extract-m1o-outside-band-lyapunov.md` (row "M1O-A5").  It is the
strict companion of M1O-A4: A4 bounds `(N0 - 1) e` by `m/2` from below, this row bounds
`N0 e` by `m/2` from above.

Exact hypotheses:
    x = m / (2 e);   N0 = floor(x) + 1;   e > 0.
Exact conclusion:
    N0 e > m / 2.
Single step (the ledger's words):
    x < floor(x) + 1 = N0, multiply by e > 0, and x e = m/2.

How the floor is carried.  chemlean has no `floor` primitive, so the term `floor(x)` is a
symbol `f = unknown("floor(x)")`, and `N0 = floor(x) + 1` is the equation `N0 == f + 1`.
The one property of the floor that the step uses is its defining upper clause
`x < floor(x) + 1`; it is carried as the given inequality `x < f + 1`.  The program proves
the implication for an *arbitrary* real `f` with `x < f + 1`, which is stronger than the
floor case: every value the floor takes satisfies `x < f + 1`, so the statement below covers
it, and the proof does not depend on `f` being integral or on the lower clause
`floor(x) <= x`, which is unused.  The status of this floor clause is discussed in the
markdown: it is the definition of the floor, not a derived step here.

The algebra is the step the ledger names:
  * `the_number_times_e_is_half_the_mass`: from `x = m/(2e)` and `e > 0`, `x e = m/2`.
  * `the_floor_lies_below_the_next_integer`: from `x < f + 1` and `N0 = f + 1`, `x < N0`.
  * `the_order_survives_multiplying_by_e`: from `x < N0` and `e > 0`, `x e < N0 e`.
  * `g1380`: the three together give `m/2 = x e < N0 e`, which is the conclusion.

What this program does NOT claim:
  * It does not prove that `N0` is an integer, that `f` is the floor of `x`, the lower
    floor clause `f <= x`, M1O-A4, the consumer M1O-A5 as a whole, the child
    m1o-outside-band-lyapunov, or any ancestor.  It closes no node.
  * No `sorry`, no hand join of a mathematical step, no cited source, no A06 integral, no
    A15 trigonometry, no wave-integral composition, no float, and no desired conclusion
    among the givens.  No case is weakened or dropped; the implication is stated for every
    real `x, m, e, N0, f` meeting the antecedents, including `m < 0`.

Joins made by reading: the interpretation of `x`, `m`, `e`, `N0` as the ledger's quantities
(the displacement scale, the mass budget, the per-trip floor, and the trip count) is the
ledger's reading and is not checked; the algebra holds for any reals.  The floor's defining
clause `x < floor(x) + 1` is read as the definition of `floor`, not proved.
"""

from fractions import Fraction as Q

from chemlean import *

# The exact symbols.  `f` is the ledger's `floor(x)`; `N0 = f + 1` is its `N0 = floor(x) + 1`.
x = unknown("x")
m = unknown("m")
e = unknown("e")
N0 = unknown("N0")
f = unknown("floor(x)")


# --- The one strict-order step: x < floor(x) + 1 = N0 --------------------------------------


@theorem
def the_floor_lies_below_the_next_integer():
    """x < f + 1 and N0 = f + 1 give x < N0.

    `f` is `floor(x)`; `x < floor(x) + 1` is the floor's defining upper clause, and
    `N0 = floor(x) + 1` is the hypothesis.  Substituting the equation into the inequality
    gives `x < N0`.  Nothing else about `f` is used.
    """
    with given(x < f + 1, N0 == f + 1):  # noqa: SIM300 (the row states N0 = floor(x) + 1)
        return show(x < f + 1) and show(x < N0)


# --- The multiplication: x e = m/2 and the order survives e > 0 -----------------------------


@theorem
def the_number_times_e_is_half_the_mass():
    """x = m/(2e) and e > 0 give x e = m/2.

    Multiply the equation by `e`: `x e = m/(2e) * e = m/2`, since `e > 0` is nonzero.
    This is the ledger's `x e = m/2`.
    """
    with given(e > 0), given(x == m / (2 * e)):
        return show(x * e == m / 2)


@theorem
def the_order_survives_multiplying_by_e():
    """x < N0 and e > 0 give x e < N0 e.

    Multiply the strict inequality by the positive `e`: strict order is preserved because
    `e > 0`, and `x e < N0 e` follows.  This is the ledger's "multiply by e > 0".
    """
    with given(x < N0, e > 0):
        return show(x * e < N0 * e)


# --- The micro-implication ------------------------------------------------------------------


@theorem
def g1380():
    """x = m/(2e), N0 = floor(x)+1, e > 0 imply N0 e > m/2.

    Exactly the three ledger antecedents, with `floor(x)` carried as the symbol `f` and its
    defining clause `x < f + 1`.  The proof joins the three steps above:

        m/2 = x e  <  N0 e,   so   N0 e > m/2.

    No antecedent beyond those is used, and the conclusion `N0 e > m/2` is not among the
    givens.
    """
    with given(e > 0), given(x == m / (2 * e), N0 == f + 1, x < f + 1):  # noqa: SIM300
        half = show(x * e == m / 2, using=[the_number_times_e_is_half_the_mass()])
        below = show(x < N0, using=[the_floor_lies_below_the_next_integer()])
        strict = show(x * e < N0 * e, using=[the_order_survives_multiplying_by_e()])
        return half and below and strict and show(N0 * e > m / 2)


# --- Non-vacuity: exact rational instances, one with m > 0 and one with m < 0 ---------------


@theorem
def exact_instances_satisfy_the_hypotheses_and_conclusion():
    """Two exact rational instances of every antecedent and the conclusion.

    Positive instance: e = 1, m = 1, x = 1/2, floor(x) = 0, N0 = 1, and
    N0 e = 1 > 1/2 = m/2.  Negative instance: e = 2, m = -2, x = -1/2, floor(x) = -1,
    N0 = 0, and N0 e = 0 > -1 = m/2.  Both check the antecedents and the conclusion, so the
    hypotheses are consistent and the conclusion is not vacuous in either sign of `m`.
    This is evidence, not the proof.
    """
    e1, m1, f1 = Q(1), Q(1), Q(0)
    x1, N01 = Q(1, 2), f1 + 1
    positive = (
        e1 > 0
        and x1 == m1 / (2 * e1)
        and N01 == f1 + 1  # noqa: SIM300 (the row states N0 = floor(x) + 1)
        and x1 < f1 + 1
        and N01 * e1 > m1 / 2
    )
    e2, m2, f2 = Q(2), Q(-2), Q(-1)
    x2, N02 = Q(-1, 2), f2 + 1
    negative = (
        e2 > 0
        and x2 == m2 / (2 * e2)
        and N02 == f2 + 1  # noqa: SIM300 (the row states N0 = floor(x) + 1)
        and x2 < f2 + 1
        and N02 * e2 > m2 / 2
    )
    return positive and negative


@main
def show_it():
    print("g1380 checked")
