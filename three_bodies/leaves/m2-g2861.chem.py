"""Micro-obligation g2861 for consumer M1O-A10 under child m1o-outside-band-lyapunov.

Canonical micro-obligation g2861, ledger row M1O-A10 of
m1-extract-m1o-outside-band-lyapunov.md (Group A, Theorem A), whose exact text is also in
shard-1.json at gid g2861. See m2-g2861.md.

Exact hypotheses, as the row states them:

    count K of bounded trips;  eta_n >= e > 0 for n <= K;  e > 0;  m > 0;
    sum_{n<=K} eta_n <= m/2.

Exact conclusion:

    K <= floor(m/(2e)).

Single step, as the row states it: if K >= floor(m/(2e)) + 1, A9 gives sum > m/2, a
contradiction.

WHAT THIS FILE PROVES

  * `the_running_total_is_at_least_count_times_the_floor`: the finite-sum bound.  A running
    total that starts at 0 and gains a term eta >= e at each trip is at least count * e
    after any number of trips.  This is chemlean's own induction, `repeats`, over any number
    of terms.  It is the step from "each eta_n >= e" to "sum_{n<=K} eta_n >= K e".
  * `the_sum_exceeds_the_budget_above_the_floor`: A9's step.  From sum >= K e, e > 0,
    m/(2e) < floor(m/(2e)) + 1 and K >= floor(m/(2e)) + 1, the sum is > m/2.
  * `the_count_is_at_most_the_exact_ratio`: the order core.  From sum >= K e, sum <= m/2 and
    e > 0, the count is at most m/(2e).
  * `the_count_is_below_the_successor_of_the_floor`: from sum >= K e, sum <= m/2, e > 0 and
    the two defining brackets of the floor, the count is below floor(m/(2e)) + 1.
  * `the_single_step_as_a_contradiction`: the same in the ledger's form.  It takes the case
    K >= floor(m/(2e)) + 1; that path forces sum > m/2, which contradicts the given
    sum <= m/2, and the other path is K < floor(m/(2e)) + 1.  Every case is on one path.
  * `three_terms_meeting_the_floor_bound_the_count`: an explicit three-term instance with the
    row's per-term hypotheses (not the aggregate), showing sum >= 3e and 3 <= m/(2e).
  * `an_exact_instance_meets_every_antecedent_and_the_conclusion`: an exact rational case
    meeting every antecedent and the conclusion, so the antecedents are not vacuous.

WHAT THIS FILE CANNOT CHECK, AND WHY IT IS A CANDIDATE

  Two things in the obligation cannot be written in chemlean at all.

  1. The floor.  The language has no integer type and no floor function: every `unknown` is a
     real number and `given(...)` accepts only polynomial comparisons of reals (the same
     limit recorded in m2-g0648 and m2-g1626).  So `floor(m/(2e))` is not a term.  The
     program names the floor `floor_bound` and carries the two brackets that define it,
     `floor_bound <= m/(2e)` and `m/(2e) < floor_bound + 1`, as hypotheses.  Everything after
     those brackets is checked.  The one step the brackets cannot supply, `count < floor_bound
     + 1` implies `count <= floor_bound`, needs the count to be a whole number; that is true
     of a count of trips, but the language cannot say it.  So the exact conclusion
     `K <= floor(m/(2e))` is a reading of the checked `count < floor_bound + 1`, not a
     checked claim.
  2. The finite sum.  chemlean has no indexed family or sum symbol.  The induction
     `the_running_total_is_at_least_count_times_the_floor` checks, for every number of trips,
     that the running total is at least count * e when each term is at least e.  Passing from
     that universal induction to the particular total `sum_{n<=K} eta_n` of the row is an
     instantiation at the actual history.  The language does not let a `repeats` result be
     chained into a `show` (chemlean refuses it and asks for another `repeats`), so the
     program states the aggregate `sum >= K e` as an antecedent of the order core and the
     induction stands beside it as the checked proof that the antecedent holds.  That join is
     bookkeeping, not mathematics, but it is not machine-checked here.

There is no `sorry`, no cited source, no A06, no A15, no wave-integral composition, no float,
and no desired conclusion among the givens: `count <= m/(2e)`, `count < floor_bound + 1` and
the A9 inequality are all derived.  No case is dropped and no bound is weakened.  The two
readings above are the honest residue, and they are why this leaf does not self-declare strict
closure.
"""

from fractions import Fraction

from chemlean import *

# The numbers of the micro-obligation.  `eps > 0` is the only positivity; `budget > 0` is given.
total = unknown("S")  # the running total sum_{n<=K} eta_n
count = unknown("K")  # the count of bounded trips
eps = unknown("e", above=0)
budget = unknown("m")
floor_bound = unknown("n0")  # stands for floor(m/(2e)); its defining brackets are hypotheses
term = unknown("eta")  # the next trip's term, in the induction


# --- The finite-sum bound: each term at least e, so the total is at least count * e ----------


@theorem
def the_running_total_is_at_least_count_times_the_floor():
    """Each new term is at least eps > 0, so after any number of trips total >= count * eps.

    The induction of `repeats`.  The state is the pair (total, count); the start is (0, 0);
    one trip adds the new term to the total and 1 to the count; and the claim
    `total >= count * eps` is kept by one trip because `total >= count * eps` and
    `term >= eps` give `total + term >= (count + 1) * eps`.  `each=[term >= eps]` is the
    row's per-term hypothesis and is assumed at every trip; it is not what the theorem sets
    out to show.  This holds after any number of trips, so for every finite count K.
    """
    with given(eps > 0):
        return repeats(
            [(total, total + term), (count, count + 1)],
            start=[(total, 0), (count, 0)],
            keeps=[total >= count * eps],
            new=[term],
            each=[term >= eps],
        )


# --- A9's step: above the floor successor the sum passes the budget --------------------------


@theorem
def the_sum_exceeds_the_budget_above_the_floor():
    """total >= count eps, eps > 0, m/(2eps) < n0 + 1, count >= n0 + 1  ==>  total > m/2.

    A9's step.  `count >= floor_bound + 1` and `eps > 0` give
    `count eps >= (floor_bound + 1) eps`; `m/(2eps) < floor_bound + 1` and `eps > 0` give
    `m/2 < (floor_bound + 1) eps`.  With `total >= count eps`, transitivity gives
    `total > m/2`.  The strictness is the ledger's: the sum is strictly above the budget.
    """
    with given(
        total >= count * eps,
        eps > 0,
        budget > 0,
        budget / (2 * eps) < floor_bound + 1,
        count >= floor_bound + 1,
        example=[count == 6, total == 7, eps == 1, budget == 10, floor_bound == 5],
    ):
        return show(total > budget / 2)


# --- The order core: the count is at most the exact ratio -----------------------------------


@theorem
def the_count_is_at_most_the_exact_ratio():
    """total >= count eps, total <= m/2, eps > 0  ==>  count <= m/(2eps).

    The order core.  `count eps <= total <= m/2`, so `count eps <= m/2`; dividing by the
    positive `2 eps` gives `count <= m/(2eps)`.  This is the real-valued form of the count
    bound, before the floor.
    """
    with given(
        total >= count * eps,
        total <= budget / 2,
        eps > 0,
        budget > 0,
        example=[count == 3, total == 4, eps == 1, budget == 10],
    ):
        return show(count <= budget / (2 * eps))


@theorem
def the_count_is_below_the_successor_of_the_floor():
    """total >= count eps, total <= m/2, eps > 0, n0 <= m/(2eps) < n0 + 1  ==>  count < n0 + 1.

    The floor-successor form.  `count eps <= total <= m/2` and `m/2 < (n0 + 1) eps` give
    `count eps < (n0 + 1) eps`; dividing by the positive `eps` gives `count < n0 + 1`.  Both
    defining brackets of the floor are used: the lower one keeps the case `n0` far below the
    ratio out of the model, and the upper one supplies the strict bound.
    """
    with given(
        total >= count * eps,
        total <= budget / 2,
        eps > 0,
        budget > 0,
        floor_bound <= budget / (2 * eps),
        budget / (2 * eps) < floor_bound + 1,
        example=[count == 3, total == 4, eps == 1, budget == 11, floor_bound == 5],
    ):
        return show(count < floor_bound + 1)


# --- The ledger's single step, as a case split on the count ----------------------------------


@theorem
def the_single_step_as_a_contradiction():
    """total <= m/2, total >= count eps, eps > 0, n0 <= m/(2eps) < n0 + 1  ==>  count < n0 + 1.

    The single step in the ledger's form.  Take the two cases of `count < floor_bound + 1`.
    On the path `count < floor_bound + 1` the conclusion is given.  On the path
    `count >= floor_bound + 1`, A9's step gives `total > budget / 2`, which contradicts the
    given `total <= budget / 2`; the conclusion follows on that path too.  The two paths are
    every case, and both return the same claim.
    """
    with given(
        total <= budget / 2,
        total >= count * eps,
        eps > 0,
        budget > 0,
        floor_bound <= budget / (2 * eps),
        budget / (2 * eps) < floor_bound + 1,
        example=[count == 3, total == 4, eps == 1, budget == 11, floor_bound == 5],
    ):
        if count < floor_bound + 1:
            return show(count < floor_bound + 1)
        show(
            total > budget / 2,
            using=[
                total >= count * eps,
                eps > 0,
                budget / (2 * eps) < floor_bound + 1,
                count >= floor_bound + 1,
            ],
        )
        return show(count < floor_bound + 1)


# --- A three-term instance with the row's per-term hypotheses -------------------------------


@theorem
def three_terms_meeting_the_floor_bound_the_count():
    """t1, t2, t3 >= eps > 0 and t1 + t2 + t3 <= m/2  ==>  3 <= m/(2eps).

    An explicit instance of the row's per-term hypotheses, not of the aggregate: each of the
    three terms is at least eps, so the sum is at least 3 eps; with the sum at most m/2, that
    is 3 eps <= m/2, i.e. 3 <= m/(2eps).  It shows the finite-sum step on a concrete count
    and that the non-strict budget conclusion is reached at equality.
    """
    t1 = unknown("t1")
    t2 = unknown("t2")
    t3 = unknown("t3")
    with given(
        t1 >= eps,
        t2 >= eps,
        t3 >= eps,
        eps > 0,
        budget > 0,
        t1 + t2 + t3 <= budget / 2,
        example=[eps == 1, budget == 10, t1 == 2, t2 == 2, t3 == 1],
    ):
        return show(budget / (2 * eps) >= 3)


# --- Non-vacuity: an exact instance meeting every antecedent and the conclusion --------------


@theorem
def an_exact_instance_meets_every_antecedent_and_the_conclusion():
    """eps = 1, m = 11, count = 3, total = 4 and the floor n0 = 5 meet every antecedent taken.

    Here m/(2eps) = 11/2 = 5.5, so n0 = 5 has 5 <= 5.5 < 6; total = 4 satisfies
    3 = count eps <= total <= m/2 = 5.5; and the conclusion is 3 <= 5 = n0 (and 3 <= 5.5).
    The case is non-integral in the ratio, so the floor strictly drops the fraction, and the
    count bound holds at a strict margin.  The numbers are exact; this checks one instance,
    not the proof.
    """
    eps0, budget0, count0, total0, floor0 = (
        Fraction(1),
        Fraction(11),
        Fraction(3),
        Fraction(4),
        Fraction(5),
    )
    return (
        show(floor0 <= budget0 / (2 * eps0))
        and show(budget0 / (2 * eps0) < floor0 + 1)
        and show(total0 >= count0 * eps0)
        and show(total0 <= budget0 / 2)
        and show(count0 <= budget0 / (2 * eps0))
        and show(count0 <= floor0)
    )


# Prints:
#
#     g2861 checked
#
@main
def show_it():
    print("g2861 checked")
