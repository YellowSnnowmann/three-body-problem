"""Micro-obligation g3614, serving consumer M1O-A9 (child m1o-outside-band-lyapunov).

Canonical micro-obligation g3614 of the micro-ledger in
`three_bodies/leaves/m1-extract-m1o-outside-band-lyapunov.md` (row "M1O-A9").

Exact hypotheses, as the ledger row states them:

    K bounded trips, each eta_n >= e > 0, e > 0, m > 0,
    N0 = floor(m/(2e)) + 1, K >= N0.

Exact conclusion:

    sum_{n=1}^{K} eta_n > m/2.

Single step, as the ledger row states it: apply A7 with `N = K` then A8.

WHAT THIS FILE PROVES
  * `the_number_times_e_is_half_the_mass`: from `x = m/(2e)` and `e > 0`,
    `x e = m/2`.  This is the substitution half of the floor budget.
  * `the_floor_lies_below_the_next_integer`: from `x < f + 1` and
    `N0 = f + 1`, `x < N0`.  Here `f` is the ledger's `floor(x)`; its defining
    upper clause is `x < f + 1`.
  * `the_order_survives_multiplying_by_e`: from `x < N0` and `e > 0`,
    `x e < N0 e`.
  * `the_floor_clause_gives_the_strict_budget`: from the three above,
    `N0 e > m/2`.  This is A5's conclusion, derived here rather than cited.
  * `the_partial_sum_keeps_the_strict_margin`: the finite sum is a `repeats`
    induction.  `S` starts at 0 and gains `eta` per step; `k` counts the steps.
    The kept claim `S + (N0 - k)*e > m/2` holds at `k = 0` because
    `N0 e > m/2`, and one step keeps it because `eta >= e`.  Hence after any
    number of steps, and in particular after `K`, the partial sum is above
    `m/2 + (k - N0) e`.
  * `the_last_step_gives_the_conclusion`: from
    `S + (N0 - K)*e > m/2`, `K >= N0` and `e > 0`, `S > m/2`.  This is the
    strict final comparison (A8's content).
  * `g3614`: the full implication under exactly the ledger antecedents.
  * `an_exact_instance_meets_the_hypotheses_and_conclusion`: one exact rational
    instance, so the antecedents are consistent and the implication is not
    vacuous.

HOW THE FINITE SUM IS CARRIED.  Chemlean has no expression for
`sum_{n=1}^{K}` with `K` an unknown whole number.  The sum is carried the way
the language carries a finite count, by `repeats`: `S_K` is the running sum
that starts at 0 and gains one term `eta_n` per step, and `K` is the number of
steps.  The conclusion is the state after `K` steps.  This is the same encoding
the child's A7/A9 rows use, and the same one `m2-g0056` and `m2-g0746` use for
partial sums.

HOW THE FLOOR IS CARRIED.  Chemlean has no integer type and no floor function.
`floor(x)` is a symbol `f = unknown("floor(m/(2e))")`, and
`N0 = floor(x) + 1` is the equation `N0 == f + 1`.  The one property of the
floor that the budget uses is its defining upper clause `x < floor(x) + 1`,
carried as the given `x < f + 1`.  The program proves the implication for an
arbitrary real `f` with `x < f + 1`, which is stronger than the floor case: it
does not use that `f` is an integer, nor the lower clause `f <= x`.  The
derivation of `x < f + 1` from `N0 = floor(x) + 1` is a definitional reading,
not a checked step, and the leaf therefore does not claim strict closure.

WHAT THIS FILE DOES NOT CLAIM.  It does not prove that `N0` or `K` is an
integer, that `f` is the floor of `x`, the consumer M1O-A9 as a whole, the
child `m1o-outside-band-lyapunov`, or any ancestor.  It closes no node.  There
is no `sorry`, no cited source, no A06 integral, no A15 trigonometry, no
wave-integral composition, no float, and no desired conclusion among the
givens.  No case is weakened or dropped: the implication is stated for every
real tuple meeting the antecedents.

Joins made by reading: three, all named.

  * The interpretation of `eta_n`, `e`, `m`, `N0` and `K` as the ledger's
    per-trip floor, floor budget, count and trip count is the ledger's reading,
    not checked; the algebra holds for any reals.
  * The floor's defining clause `x < f + 1` is read as the definition of
    `floor`, not proved.
  * The identification of `K` with the number of `repeats` steps is the
    definition of the finite sum `sum_{n=1}^{K}`.  Accordingly `g3614` reads
    the induction's kept margin at the final count (`k == K`) and hands it to
    `the_last_step_gives_the_conclusion`; `show` cannot take a `repeats` result
    directly, so that instance is supplied as a `given` of the final `show`.
    This is the ledger's step "apply A7 with `N = K` then A8", made explicit.
"""

from fractions import Fraction as Q

from chemlean import *

# The exact symbols of the micro-obligation.  `f` is the ledger's `floor(m/(2e))`,
# and `x` is the ledger's `m/(2e)`.  `S` is the running partial sum, `k` the
# running number of trips, and `eta` the next term, a new number at each step.
e = unknown("e")
m = unknown("m")
f = unknown("floor m over 2e")
N0 = unknown("N0")
K = unknown("K")
x = unknown("x")
S = unknown("S")
k = unknown("k")
eta = unknown("eta")


# --- The floor budget: N0 e > m/2, the strict form of the A5 row ---------------------------


@theorem
def the_number_times_e_is_half_the_mass():
    """x = m/(2e) and e > 0 give x*e = m/2.

    Multiply the equation by `e`; `e > 0` makes `e` a legal divisor.  This is
    the ledger's `x e = m/2`.
    """
    with given(e > 0), given(x == m / (2 * e)):
        return show(x * e == m / 2)


@theorem
def the_floor_lies_below_the_next_integer():
    """x < f + 1 and N0 = f + 1 give x < N0.

    `f` is `floor(x)`; `x < floor(x) + 1` is the floor's defining upper clause,
    and `N0 = floor(x) + 1` is the hypothesis.  Substituting the equation into
    the inequality gives `x < N0`.  Nothing else about `f` is used.
    """
    with given(x < f + 1, N0 == f + 1):  # noqa: SIM300 (the row states N0 = floor(x) + 1)
        return show(x < N0)


@theorem
def the_order_survives_multiplying_by_e():
    """x < N0 and e > 0 give x*e < N0*e.

    Multiplying a strict order by the positive `e` keeps it strict.  This is the
    ledger's "multiply by `e > 0`".
    """
    with given(x < N0, e > 0):
        return show(x * e < N0 * e)


@theorem
def the_floor_clause_gives_the_strict_budget():
    """x = m/(2e), N0 = floor(x) + 1 and e > 0 give N0*e > m/2.

    The chain is `m/2 = x e < N0 e`: the first equality is the substitution,
    the strict inequality is the floor's upper clause multiplied by `e > 0`.
    This is the A5 conclusion, derived here so that no separate leaf is used.
    """
    with given(e > 0), given(x == m / (2 * e), N0 == f + 1, x < f + 1):  # noqa: SIM300
        half = show(x * e == m / 2, using=[the_number_times_e_is_half_the_mass()])
        below = show(x < N0, using=[the_floor_lies_below_the_next_integer()])
        strict = show(x * e < N0 * e, using=[the_order_survives_multiplying_by_e()])
        return half and below and strict and show(N0 * e > m / 2)


# --- The finite sum: the strict margin is kept for any number of trips ----------------------


@theorem
def the_partial_sum_keeps_the_strict_margin():
    """Each eta >= e > 0, N0*e > m/2, and e > 0 imply: after any number of steps,
    the running sum `S` satisfies `S + (N0 - k)*e > m/2`.

    The state is `S` (the partial sum, starting at 0) and `k` (the step count,
    starting at 0).  One step adds `eta` to `S` and 1 to `k`.  The kept claim
    holds at the start because `S = 0`, `k = 0` leave `N0 e > m/2`.  One step
    keeps it because

        (S + eta) + (N0 - (k+1)) e
          = (S + (N0 - k) e) + (eta - e)  >  m/2 + 0,

    using `eta >= e`.  This is A7's induction with the strict margin built in.
    """
    with (
        given(e > 0, m > 0),
        given(
            x == m / (2 * e),
            N0 == f + 1,  # noqa: SIM300 (the row states N0 = floor(x) + 1)
            x < f + 1,
            example=[e == 1, m == 2, x == 1, f == 1, N0 == 2],
        ),
    ):
        budget = the_floor_clause_gives_the_strict_budget()
        induction = repeats(
            [(S, S + eta), (k, k + 1)],
            start=[(S, 0), (k, 0)],
            keeps=[S + (N0 - k) * e > m / 2],
            new=[eta],
            each=[eta >= e],
            example=[e == 1, m == 2, x == 1, f == 1, N0 == 2, S == 0, k == 0, eta == 1],
        )
        return budget and induction


@theorem
def the_last_step_gives_the_conclusion():
    """S + (N0 - K)*e > m/2, K >= N0 and e > 0 give S > m/2.

    Add `(K - N0) e >= 0` to the strict inequality:
    `S > m/2 + (K - N0) e >= m/2`.  This is A8's strict final comparison.
    """
    with given(S + (N0 - K) * e > m / 2, K >= N0, e > 0):
        return show(S > m / 2)  # noqa: SIM300 (the conclusion is S > m/2)


# --- The micro-implication ------------------------------------------------------------------


@theorem
def g3614():
    """K bounded trips, each eta_n >= e > 0, e > 0, m > 0,
    N0 = floor(m/(2e)) + 1, K >= N0  ==>  sum_{n=1}^{K} eta_n > m/2.

    Exactly the ledger antecedents.  `the_floor_clause_gives_the_strict_budget`
    supplies `N0 e > m/2`.  The `repeats` induction supplies, after `K` steps,
    `S + (N0 - K) e > m/2` with `S = sum_{n=1}^{K} eta_n`.  Reading the kept
    margin at the final count (`k == K`) and applying
    `the_last_step_gives_the_conclusion` with `K >= N0` then gives `S > m/2`.
    The final `show` states that last step; its `given` is the induction's kept
    claim at `k == K`, which is the ledger's "apply A7 with `N = K`".
    """
    with (
        given(e > 0, m > 0),
        given(
            x == m / (2 * e),
            N0 == f + 1,  # noqa: SIM300 (the row states N0 = floor(x) + 1)
            x < f + 1,
            K >= N0,
            example=[e == 1, m == 2, x == 1, f == 1, N0 == 2, K == 3],
        ),
    ):
        budget = the_floor_clause_gives_the_strict_budget()
        induction = repeats(
            [(S, S + eta), (k, k + 1)],
            start=[(S, 0), (k, 0)],
            keeps=[S + (N0 - k) * e > m / 2],
            new=[eta],
            each=[eta >= e],
            example=[e == 1, m == 2, x == 1, f == 1, N0 == 2, K == 3, S == 0, k == 0, eta == 1],
        )
        with given(
            S + (N0 - k) * e > m / 2,
            k == K,
            example=[e == 1, m == 2, x == 1, f == 1, N0 == 2, K == 2, S == 2, k == 2],
        ):
            conclusion = show(
                S > m / 2,  # noqa: SIM300 (the conclusion is S > m/2)
                using=[the_last_step_gives_the_conclusion.where([(K, k)])],
            )
        return budget and induction and conclusion


# --- Non-vacuity: an exact rational instance of the hypotheses and the conclusion -----------

E, M, X, F, N_0, KK, SS = Q(1), Q(2), Q(1), Q(1), Q(2), Q(3), Q(3)


@theorem
def an_exact_instance_meets_the_hypotheses_and_conclusion():
    """The exact instance e = 1, m = 2, x = 1, floor(x) = 1, N0 = 2, K = 3, S = 3.

    Every antecedent holds: `x = m/(2e) = 1`, `N0 = floor(x) + 1 = 2`, `x < 2`,
    `K = 3 >= 2`, and each of the three terms is 1 >= e.  The conclusion holds:
    `S = 3 > 1 = m/2`.  This is evidence that the antecedent set is consistent,
    not a second proof of the implication.
    """
    return (
        E > 0
        and M > 0
        and X == M / (2 * E)
        and N_0 == F + 1
        and X < F + 1
        and KK >= N_0
        and SS + (N_0 - KK) * E > M / 2
        and SS > M / 2
    )
