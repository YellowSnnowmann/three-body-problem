"""Leaf m2-g3948: a finite sum above `N0 e` is above `m/2`.

Micro-obligation g3948, consumer M1O-A8 under child `m1o-outside-band-lyapunov`
(see m2-g3948.md).  Ledger entry: the g3948 row of the proof ledger names
consumer M1O-A8 and its extract
`three_bodies/leaves/m1-extract-m1o-outside-band-lyapunov.md`, whose row
M1O-A8 is the same implication.

The exact claim, and nothing else:

    hypotheses:  sum_{n=1}^{N} eta_n >= N0 e,  N0 e > m/2;
    conclusion:  sum_{n=1}^{N} eta_n > m/2.

The single step is transitivity: a `>=` followed by a strict `>` is strict.
In order arithmetic the two antecedents are the nonnegative quantities

    (sum eta_n - N0 e) >= 0,   (N0 e - m/2) > 0,

and their sum is `sum eta_n - m/2 > 0`, which is the conclusion.

Joins made by reading: none.  The finite sum is a single real; its value is not
inspected term by term, because the implication uses only its order relation to
the other two quantities.  No source is used, no float is used, and nothing is
composed with another leaf.
"""

from chemlean import *

# The three symbols of the micro-obligation.  `sum_{n=1}^{N} eta_n` is a finite
# sum of real terms and so is one real; `N0 e` is the product named in the row;
# `m` is the budget.  No sign, bound or integer condition is placed on any of
# them, because the micro-implication states none.
_sum_eta = unknown("sum_ n equals 1 ^ N eta_n")
_N0e = unknown("N0 e")
_m = unknown("m")


@theorem
def g3948_the_finite_sum_exceeds_m_over_two():
    """sum eta_n >= N0 e and N0 e > m/2 give sum eta_n > m/2.

    This is transitivity of `>=` through a strict `>`.  The first antecedent puts
    the sum at or above `N0 e`; the second puts `N0 e` strictly above `m/2`;
    together the sum is strictly above `m/2`.  The antecedents are exactly the
    two of M1O-A8, and the conclusion is its exact conclusion.
    """
    with given(_sum_eta >= _N0e, _N0e > _m / 2):
        return show(_sum_eta > _m / 2)


@theorem
def an_exact_instance_meets_the_hypotheses_and_the_conclusion():
    """An exact instance: sum eta_n = 3, N0 e = 2, m = 2.

    Then 3 >= 2 and 2 > 1 = m/2, and 3 > 1 = m/2.  The antecedent set is not
    empty, and the implication is not vacuous.
    """
    return show(3 >= 2) and show(2 > 2 / 2) and show(3 > 2 / 2)
