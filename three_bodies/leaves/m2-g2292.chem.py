"""Leaf m2-g2292: a budgeted sum of differences stays under the budget.

Micro-obligation g2292, consumer M1O-B4 under child `m1o-outside-band-lyapunov`.
Ledger entry: OMITTED-LEDGER; the exact text is at gid g2292 of `shard-1.json`
and is identical to row M1O-B4 of
`m1-extract-m1o-outside-band-lyapunov.md`.

Exact hypotheses:
    d_n = a_n - a_{n+1}   for n = 0, ..., N - 1;
    sum_{n=0}^{N-1} abs(d_n) <= m/2;
    m >= 0.
Exact conclusion:
    a_0 - a_N <= m/2.
Single step:
    B1 (telescoping, a_0 - a_N = sum d_n), then each term d_n <= abs(d_n),
    then sum the bound to m/2.

How the sum of any length is carried.  chemlean has no expression for
`sum_{n=0}^{N-1}` when the length N is an unknown whole number.  The rule for a
finite sum of any length is `repeats`, proof by induction.  The running state is

    a   ->  a - d          the current term; d = a - a' is d_n = a_n - a_{n+1},
    S   ->  S + d          the signed partial sum, B1 carried as S == a_0 - a,
    T   ->  T + abs(d)     the partial sum of the sizes,
    R   ->  R - abs(d)     the remaining budget, starting at m/2.

The total hypothesis `sum abs(d_n) <= m/2` is carried as the budget the steps
consume: R starts at m/2 and each step spends abs(d).  The per-step condition
`abs(d) <= R` then says the term fits in what is left.  For a finite sequence
with R_0 = m/2 and R' = R - abs(d), the condition at every step is equivalent
to R_N >= 0, that is `sum_{n<N} abs(d_n) = m/2 - R_N <= m/2`: because R only
falls, R_N >= 0 forces every earlier R_k >= 0, and R_{k+1} = R_k - abs(d_k) >= 0
is exactly abs(d_k) <= R_k.  So this is the sum bound in the language's own
form for a sum of any length, not an extra assumption and not a strengthening.
The direction from the per-step condition to the sum bound is checked here; the
direction needed for coverage, from the sum bound to the per-step condition,
uses the comparison of each R_k with R_N and is not checked (see the joins below).

The induction keeps four claims and the conclusion:

    S == a_0 - a            B1, the telescoping identity,
    S <= T                  each term at most its size, summed,
    T == m/2 - R            the budget spent equals the sizes summed,
    R >= 0                  the budget never runs out,
    a_0 - a <= m/2          the obligation, at every step.

Each is proved at the start and proved kept by every step, so each holds after
any number of steps N, including N = 0.  In particular a_0 - a_N <= m/2.

Joins made by reading (no program checks them): one, the transfer from the total
bound to the per-step budget.  The obligation assumes `sum_{n=0}^{N-1} abs(d_n)
<= m/2`, a fact about the whole sequence of length N.  `repeats` can only assume
a condition that holds at every step, so the program carries the bound as the
budget R and assumes at each step that the term fits in what is left.  The other
direction is checked: the induction keeps `T == m/2 - R` and `R >= 0`, so after
any number of steps the sizes spent sum to at most m/2.  The direction needed for
coverage, from the total bound to `abs(d_k) <= R_k`, compares each R_k with the
final R_N through the fact that R only falls, and `repeats` has no word for the
state at another step; that comparison is the one step no program checks, and
this leaf does not claim strict closure.  Everything else is exact real order
arithmetic on the unknowns; the only multiplications are by the real d and by the
sign carried in abs.  The `where` substitution below is the program's own way of
reusing a theorem about an arbitrary real at this step's d.  No source is used,
no float is used, no other leaf is composed in, and there is no A06 (definite
integral), A15 (trigonometry) or wave-integral composition.  No `sorry`, and no
desired conclusion is placed among the givens.
"""

from fractions import Fraction

from chemlean import *

# The termwise bound `d <= abs(d)` holds for every real d, with no hypothesis.
D = unknown("d")


@theorem
def each_difference_is_at_most_its_size():
    """For every real d: d <= abs(d).

    One half of the single step.  `abs(d)` is the non-negative square root of
    d**2, so it is at least d and at least -d; here only d <= abs(d) is needed.
    The claim holds for both signs of d and for d = 0, so there is no case to
    split off or drop.
    """
    return show(abs(D) >= D)


@theorem
def the_telescoping_sum_is_the_outer_difference():
    """sum_{n=0}^{N-1} (a_n - a_{n+1}) = a_0 - a_N for every N and every real sequence.

    B1 of the single step, checked on its own.  The state is the running total S
    and the current term a_n.  Each step adds a_n - a_{n+1} to S and moves to
    a_{n+1}, a fresh real.  The kept invariant S == a_0 - a_n holds at the start
    (S = 0, a = a_0, the empty N = 0 sum) and after every step, since
    (S + a_n - a_{n+1}) + a_{n+1} = S + a_n = a_0.  `repeats` covers every N at
    once; the inner terms cancel and only the outer difference remains.
    """
    total = unknown("S_total")
    term = unknown("a_n")
    following = unknown("a_next")
    first = unknown("a_0")
    return repeats(
        [(total, total + term - following), (term, following)],
        start=[(total, 0), (term, first)],
        keeps=[total == first - term],
        new=[following],
    )


# The obligation's fixed data and running state.  a_0 and m are fixed; a, S, T
# and R change at each step; d_n is the step's difference.
a0 = unknown("a_0")
m = unknown("m")
a = unknown("a")
S = unknown("S")
T = unknown("T")
R = unknown("R")
d = unknown("d_n")


@theorem
def g2292_a_budgeted_sum_of_differences_stays_under_the_budget():
    """The exact micro-obligation: the stated hypotheses give a_0 - a_N <= m/2.

    With d_n = a_n - a_{n+1}, a budget R that starts at m/2 and spends abs(d_n)
    at each step, and each step's term fitting in what is left (`abs(d) <= R`),
    the induction keeps

        S == a_0 - a,   S <= T,   T == m/2 - R,   R >= 0,   a_0 - a <= m/2.

    At the start a = a_0, S = T = 0 and R = m/2, so all five are true (the last
    is 0 <= m/2, which is m >= 0).  One step adds d to a with a -> a - d, adds d
    to S, abs(d) to T and subtracts abs(d) from R; the invariant S == a_0 - a is
    kept by telescoping, S <= T grows by d <= abs(d), T == m/2 - R is unchanged
    on both sides, R stays above zero because abs(d) <= R, and the obligation
    is kept because (a_0 - a) + d <= (m/2 - R) + abs(d) <= m/2.  Hence after
    every N, in particular at N, a_0 - a_N <= m/2.  No case is dropped: the
    start is N = 0 and the step is N -> N + 1.
    """
    with given(m >= 0):
        return repeats(
            [(a, a - d), (S, S + d), (T, T + abs(d)), (R, R - abs(d))],
            start=[(a, a0), (S, 0), (T, 0), (R, m / 2)],
            keeps=[a0 - a == S, S <= T, m / 2 - R == T, R >= 0, a0 - a <= m / 2],
            new=[d],
            each=[abs(d) <= R],
            using=[each_difference_is_at_most_its_size.where([(D, d)])],
        )


@theorem
def a_concrete_budgeted_run_stays_under_the_budget():
    """A check at one length, not the proof: five exact rationals.

    The values are exact fractions, so this is exact arithmetic and not a float
    run.  It confirms the conclusion and the budget at one finite sequence, but
    it sees one length and one sequence only; the `repeats` theorem above is
    what covers every N and every real sequence.
    """
    values = [Fraction(1, 2), Fraction(5, 4), Fraction(1, 4), Fraction(3, 4)]
    diffs = [values[n] - values[n + 1] for n in range(len(values) - 1)]
    m_value = Fraction(5)
    spent = abs(diffs[0]) + abs(diffs[1]) + abs(diffs[2])
    return (
        spent <= m_value / 2
        and values[0] - values[-1] <= m_value / 2
        and values[0] - values[-1] == diffs[0] + diffs[1] + diffs[2]
    )
