"""Micro-obligation g0449 for consumer H61-12 (child H61, note 185 section 2).

Exact hypotheses: K > 0, M > 0, c > 0, 0 < p <= 1.
Exact conclusion:
    K*M*(c*p^3 + (2+3*M)*c*p^6) <= K*M*c*(3+3*M)*p^3.
Single step: factor K*M*c*p^3; p^3 <= 1 gives (2+3*M)*p^3 <= (2+3*M);
total 1 + (2+3*M) = 3 + 3*M.

Joins made by reading, which no program here checks:

- None. Every claim below is a polynomial identity or a sign consequence checked by chemlean's own
  search from the stated hypotheses. The file is self-contained: it does not call A06, A15, any
  composition lemma, or any other leaf, and it reads no outside source. Nothing rests on a source.
- The file does not assume its conclusion. No inequality relating the two sides of the conclusion
  is an antecedent; the only givens are the four hypotheses K > 0, M > 0, c > 0, 0 < p <= 1.

No sorry. No hand join. No float. No case is dropped: K, M, c, p are unknowns and the claims hold
for every value meeting the hypotheses.
"""

from chemlean import *


@theorem
def the_model_meets_the_hypotheses():
    """Non-vacuity: K=1, M=1, c=1, p=1 meets every hypothesis, both sides equal 6."""
    K, M, c, p = unknown("K"), unknown("M"), unknown("c"), unknown("p")
    with given(K == 1, M == 1, c == 1, p == 1):
        return (
            show(K > 0)
            and show(M > 0)
            and show(c > 0)
            and show(p > 0)
            and show(p <= 1)
            and show(K * M * (c * p**3 + (2 + 3 * M) * c * p**6) == 6)
            and show(K * M * c * (3 + 3 * M) * p**3 == 6)
        )


@theorem
def p_cubed_is_at_most_one():
    """0 < p <= 1 gives p^3 <= 1."""
    K, M, c, p = unknown("K"), unknown("M"), unknown("c"), unknown("p")
    with given(K > 0, M > 0, c > 0, p > 0, p <= 1, example=[K == 1, M == 1, c == 1, p == 1]):
        return show(p**3 <= 1)


@theorem
def two_plus_three_M_is_positive():
    """M > 0 gives 2 + 3*M > 0."""
    K, M, c, p = unknown("K"), unknown("M"), unknown("c"), unknown("p")
    with given(K > 0, M > 0, c > 0, p > 0, p <= 1, example=[K == 1, M == 1, c == 1, p == 1]):
        return show(2 + 3 * M > 0)


@theorem
def the_p6_term_is_bounded_by_the_p3_term():
    """p^3 <= 1 and 2 + 3*M > 0 give (2+3*M)*p^6 <= (2+3*M)*p^3."""
    K, M, c, p = unknown("K"), unknown("M"), unknown("c"), unknown("p")
    with given(K > 0, M > 0, c > 0, p > 0, p <= 1, example=[K == 1, M == 1, c == 1, p == 1]):
        return show(
            (2 + 3 * M) * p**6 <= (2 + 3 * M) * p**3,
            using=[p**3 <= 1, 2 + 3 * M > 0],
        )


@theorem
def the_factored_bound_holds():
    """1 + (2+3*M)*p^3 <= 3 + 3*M, which is the factored form of the conclusion."""
    K, M, c, p = unknown("K"), unknown("M"), unknown("c"), unknown("p")
    with given(K > 0, M > 0, c > 0, p > 0, p <= 1, example=[K == 1, M == 1, c == 1, p == 1]):
        return show(
            1 + (2 + 3 * M) * p**3 <= 3 + 3 * M,
            using=[(2 + 3 * M) * p**6 <= (2 + 3 * M) * p**3],
        )


@theorem
def g0449_holds_in_every_case():
    """All the pieces of g0449 together, for every K, M, c, p meeting the hypotheses."""
    K, M, c, p = unknown("K"), unknown("M"), unknown("c"), unknown("p")
    with given(K > 0, M > 0, c > 0, p > 0, p <= 1, example=[K == 1, M == 1, c == 1, p == 1]):
        return (
            show(p**3 <= 1)
            and show((2 + 3 * M) * p**6 <= (2 + 3 * M) * p**3)
            and show(1 + (2 + 3 * M) * p**3 <= 3 + 3 * M)
            and show(
                K * M * (c * p**3 + (2 + 3 * M) * c * p**6) <= K * M * c * (3 + 3 * M) * p**3,
                using=[(2 + 3 * M) * p**6 <= (2 + 3 * M) * p**3],
            )
        )
