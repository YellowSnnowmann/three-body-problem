"""Leaf m2-g3484: a positive per-trip floor over infinitely many trips exhausts any budget.

Canonical micro-obligation g3484, serving consumer `M1O-A11` under the child
`m1o-outside-band-lyapunov` (itself under parent `M1` of `LEAF_B.md`).  The ledger is
OMITTED-LEDGER; the exact text is in `shard-1.json` at gid g3484, and the same row is
M1O-A11 of `m1-extract-m1o-outside-band-lyapunov.md`, Group A.

Exact hypotheses, and no others:
    infinitely many bounded trips;   each eta_n >= e > 0;   e > 0;   any m > 0.
Exact conclusion:
    some N has  sum_{n<=N} eta_n > m/2.
Single step (the ledger's words):
    take N = floor(m/(2e)) + 1 bounded trips and apply A9.

How the claim is carried.  There are two checked halves and one reading bridge.

  1. The finite-sum lower bound (the A7 core), by `repeats`, which is chemlean's checked
     proof by induction.  Running the partial sum S over trips, one step adds the next term
     eta and one to the count k; the kept invariant is S - e*k >= 0.  The start k = 0,
     S = 0 is the empty sum, and a step keeps the invariant because eta >= e.  So the sum of
     the first k trips is at least k*e for every count k.  The `each` there is exactly the
     micro-obligation's per-trip hypothesis eta_n >= e, not the conclusion.

  2. The Archimedean extraction (`for_each_n`), which is chemlean's checked rule for "a
     number that passes every bound".  Model the number of trips by a count that passes every
     bound; this is how "infinitely many trips" is carried, as an existence of arbitrarily
     many (a finite) trips.  Suppose in addition that every partial sum is at most m/2.  Then
     the lower bound e*count <= S and the supposition S <= m/2 give e*count <= m/2 for count
     as large as we like, while count passes m/e.  That forces e <= 0, contradicting e > 0.
     So some count has S > m/2.  The theorem states the refutation in the fixed scalars:
     under e > 0 and m > 0 it proves e <= 0 from the assumed row, which is exactly "the
     universal negation 'every partial sum <= m/2' is impossible".

  3. The floor arithmetic that the ledger's single step names, in its upper clause: with
     x = m/(2e), N0 = floor(x) + 1 and the floor's upper clause x < floor(x) + 1, N0*e > m/2.
     chemlean has no floor primitive and no integer type, so `floor(x)` is a symbol and the
     one clause the step uses is carried as a given.  This is the ledger's explicit witness
     for the "some N"; the existence itself is supplied by (2) through the Archimedean rule,
     which needs only that some count works.

Joins made by reading (no program checks them):
  - The count of trips passing every bound is the reading of "infinitely many bounded
    trips": the hypothesis gives at least k trips for every k.  The Archimedean rule
    `for_each_n` takes the row as given for each k; it does not itself prove the row exists.
  - The partial sum S of (1) is the same S that (2) bounds; the two theorems are separate
    checked statements joined only by that reading, since `for_each_n` cannot consume another
    theorem.  This is why the leaf is candidate evidence and not a strict closure.
  - The floor's defining upper clause x < floor(x) + 1 is read as the definition of floor,
    not derived.
No `sorry`, no cited source, no A06 integral, no A15 trigonometry, no wave-integral
composition, no float and no desired conclusion among the givens.  Every number is exact.
"""

from chemlean import *

# The per-trip floor e > 0, the budget m > 0, and the two numbers of the finite-sum
# induction: the running partial sum S, the count k of trips so far, and the next term eta.
e = unknown("e")
m = unknown("m")
S = unknown("S")
k = unknown("k")
eta = unknown("eta")


@theorem
def the_first_k_trips_sum_to_at_least_k_times_e():
    """For every count k, the partial sum of k trips, each at least e, is at least k*e.

    `repeats` is proof by induction over the number of trips.  One step adds the next term
    eta to the partial sum S and one to the count k, with eta >= e.  The kept invariant
    S - e*k >= 0 holds at the start (the empty sum: S = 0, k = 0) and is kept by a step:
    (S + eta) - e*(k + 1) = (S - e*k) + (eta - e) >= 0.  So it holds after any number of
    trips.  The only hypothesis used at a step is the micro-obligation's per-trip bound
    eta >= e; the conclusion is not among the givens.
    """
    with given(e > 0):
        return repeats(
            [(S, S + eta), (k, k + 1)],
            start=[(S, 0), (k, 0)],
            keeps=[S - e * k >= 0],
            new=[eta],
            each=[eta >= e],
            example=[e == 1, eta == 1, S == 0, k == 0],
        )


# The floor's value and the count the ledger names.  f is floor(x), and N0 = f + 1.
x = unknown("x")
N0 = unknown("N0")
f = unknown("floor(x)")


@theorem
def the_count_floor_m_over_two_e_plus_one_passes_the_budget():
    """x = m/(2e), N0 = floor(x) + 1, e > 0 and floor(x) < x + 1 give N0*e > m/2.

    This is the arithmetic of the ledger's explicit N = floor(m/(2e)) + 1, in the one
    clause the step uses: x < floor(x) + 1 = N0.  Multiply by e > 0 to get x*e < N0*e, and
    x*e = (m/(2e))*e = m/2.  chemlean has no floor primitive, so floor(x) is a symbol and
    the upper clause x < floor(x) + 1 is carried as a given; it is the definition of the
    floor, not a derived step here.
    """
    with given(e > 0), given(x == m / (2 * e), f + 1 == N0, x < f + 1):
        return show(N0 * e > m / 2)


@theorem
def a_count_that_passes_the_budget_makes_the_sum_pass_it():
    """If S >= e*count and e*count > m/2 then S > m/2.

    This is the A8/A9 assembly the single step names: once a count K with K*e > m/2 and a
    partial sum S >= K*e is in hand, S > m/2 by transitivity of >= through a strict >.
    """
    with given(e * k <= S, e * k > m / 2):
        return show(m / 2 < S)


# The count of trips and the partial sum over that count, for the Archimedean extraction.
count = unknown("count", above=0)
Sigma = unknown("Sigma")


@theorem
def g3484_no_budget_bounds_every_partial_sum():
    """g3484, as the checked impossibility of 'every partial sum is at most m/2'.

    Exact hypotheses of the micro-implication: e > 0 and any m > 0.  The row supplies, for
    each count, a partial sum Sigma at least e*count (the induction of
    `the_first_k_trips_sum_to_at_least_k_times_e`), and the count passes every bound
    (infinitely many trips).  Suppose, for contradiction, that every partial sum is at most
    m/2.  Then e*count <= Sigma <= m/2, while for large count e*count >= m > m/2.  That is
    impossible, so e <= 0: the assumption fails.  Hence some count has Sigma > m/2, which is
    the obligation's conclusion "some N has sum_{n<=N} eta_n > m/2".

    chemlean has no existential quantifier, so the obligation is stated in its contrapositive
    form: `for_each_n` proves the fixed scalar `e <= 0` from the assumed row together with the
    Archimedean fact that the count passes every bound.  With the given e > 0 this refutes the
    universal negation, which is the checked content of "some N".  The row facts in `each` are
    the partial-sum lower bound (proved above) and the assumed negation; the desired
    conclusion itself is not assumed.
    """
    with given(e > 0, m > 0):
        return for_each_n(
            count,
            e <= 0,
            each=[Sigma - e * count >= 0, m / 2 - Sigma >= 0],
            large=[e * count - m >= 0],
            varying=[Sigma],
            example=[e == 1, m == 2, count == 1, Sigma == 1],
        )


# An exact integer instance meeting all the row's hypotheses and staying under the budget on
# this small count: e = 1, m = 2, count = 1, Sigma = 1.  This is a witness that the
# antecedent set is consistent, not a hypothesis of any rule.
E0, M0, COUNT0, SIGMA0 = 1, 2, 1, 1


@theorem
def g3484_an_exact_instance_meets_the_hypotheses():
    """e = 1, m = 2, count = 1, Sigma = 1 meets e > 0, m > 0, Sigma >= e*count and the
    budget bound Sigma <= m/2, so the row of `each` is possible and the step is not vacuous."""
    return E0 > 0 and M0 > 0 and SIGMA0 - E0 * COUNT0 >= 0 and M0 / 2 - SIGMA0 >= 0


@main
def run():
    print("m2-g3484: e > 0, infinitely many trips each eta_n >= e  ==>  some N has sum > m/2")
    print("candidate evidence: induction + Archimedean refutation; existential/floor read")
