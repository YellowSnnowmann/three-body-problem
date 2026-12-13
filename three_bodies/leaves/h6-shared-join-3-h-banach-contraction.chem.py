"""Scalar and induction checks for the shared join h6-shared-join-3-h-banach-contraction.

The join is the Banach contraction principle: a map T of a nonempty complete metric space with
d(Tx,Ty) <= q d(x,y) for a fixed 0 <= q < 1 has exactly one fixed point, and the iterates
x_{n+1} = T x_n are Cauchy with d(x_{n+1},x_n) <= q^n d(x_1,x_0).  The proof, the geometric
tail, the limit and uniqueness are the hand argument in the .md beside this file.

This program checks only:
  * the exact consumer ratio tau_0 (2M/rho) = 1/2 and tau_0 M = rho/4;
  * the metric step gap <= tau_0 (2M/rho) d => gap <= (1/2) d;
  * the induction d' = q d, g' = q g, d_0 = g_0, d <= g, which gives d_n <= q^n d_0;
  * the telescoping geometric sum and a finite tail below the infinite tail;
  * the uniqueness algebra (1-q) d = 0 with q < 1 and d >= 0;
  * the q = 1 counterexample to uniqueness;
  * the half-rate constants q^n/(1-q) = 2^{1-n}.

It proves no completeness, limit or fixed-point existence statement: those are the hand proof.
No float run is made.  There is no named sorry.
"""

from fractions import Fraction

from chemlean import *


@theorem
def the_picard_ratio_is_exactly_one_half():
    """With tau_0 = rho/(4M) and the Cauchy bound 2M/rho, the product is 1/2 exactly,
    and tau_0 M = rho/4 is the tube bound.  This is the consumer's Lemma 3.1 ratio."""
    rho = unknown("rho")
    M = unknown("M")
    with given(rho > 0, M > 0):
        tau0 = rho / (4 * M)
        return (
            show(tau0 * (2 * M / rho) == Fraction(1, 2))
            and show(tau0 * M == rho / 4)
            and show(tau0 > 0)
        )


@theorem
def the_picard_operator_is_a_half_contraction():
    """If the gap of two maps is at most tau_0 (2M/rho) times their distance, then it is
    at most (1/2) times it.  This is the metric step of the consumer's Lemma 3.1."""
    rho = unknown("rho")
    M = unknown("M")
    d = unknown("d")
    gap = unknown("gap")
    with given(rho > 0, M > 0, d >= 0):
        tau0 = rho / (4 * M)
        cauchy = 2 * M / rho
        with given(gap <= tau0 * cauchy * d):
            return show(gap <= Fraction(1, 2) * d)


@theorem
def half_gaps_stay_under_the_geometric_bound():
    """The step d -> d/2 and g -> g/2 keeps d <= g.  With d_0 = g_0 = d_1 this gives
    d_n <= d_1/2^n for every number of steps: the iterate gap is geometric."""
    d, g = unknown("d"), unknown("g")
    d1 = unknown("d1")
    q = Fraction(1, 2)
    return repeats(
        [(d, q * d), (g, q * g)],
        start=[(d, d1), (g, d1)],
        keeps=[d <= g],
    )


@theorem
def general_gaps_stay_under_the_geometric_bound():
    """The same induction for any q >= 0.  The Banach theorem needs 0 <= q < 1; the
    induction itself needs only q >= 0."""
    d, g, q = unknown("d"), unknown("g"), unknown("q")
    d1 = unknown("d1")
    with given(q >= 0):
        return repeats(
            [(d, q * d), (g, q * g)],
            start=[(d, d1), (g, d1)],
            keeps=[d <= g],
        )


@theorem
def the_geometric_sum_telescopes():
    """(1-q)(1+q+q^2+q^3+q^4) = 1-q^5, the finite identity behind
    sum_{k=n}^{m-1} q^k = q^n(1-q^{m-n})/(1-q)."""
    q = unknown("q")
    return show((1 - q) * (1 + q + q**2 + q**3 + q**4) == 1 - q**5)


@theorem
def a_finite_tail_is_below_the_infinite_tail():
    """For 0 < q < 1, q^3(1+q+q^2+q^3) <= q^3/(1-q).  Dropping the negative term
    q^m of the finite sum is a bound, not an equality."""
    q = unknown("q")
    with given(q > 0, q < 1):
        finite = q**3 * (1 + q + q**2 + q**3)
        return show(finite <= q**3 / (1 - q))


@theorem
def a_contraction_has_at_most_one_fixed_point():
    """If d = q d with q < 1 and d >= 0, then d = 0: two fixed points of a
    q-contraction are the same point."""
    q = unknown("q")
    d = unknown("d")
    with given(q < 1, d >= 0), given(d == q * d):
        return show(d == 0)


@theorem
def at_q_one_uniqueness_can_fail():
    """With q = 1 and d = 1, d = q d and d != 0.  The hypothesis q < 1 is not
    decoration: the identity map is a 1-Lipschitz map with every point fixed."""
    q = Fraction(1, 1)
    d = Fraction(1, 1)
    return show(d == q * d) and show(d != 0)


@theorem
def the_half_rate_constants_are_powers_of_two():
    """For q = 1/2, q^n/(1-q) = 2^{1-n}: 2, 1, 1/2, ..., 1/16 at n = 0,1,2,5.
    This is the constant in d(x_n,x*) <= 2^{1-n} d(x_1,x_0)."""
    q = Fraction(1, 2)
    n0 = q**0 / (1 - q)
    n1 = q**1 / (1 - q)
    n2 = q**2 / (1 - q)
    n5 = q**5 / (1 - q)
    return (
        show(n0 == 2)
        and show(n1 == 1)
        and show(n2 == Fraction(1, 2))
        and show(n5 == Fraction(1, 16))
    )
