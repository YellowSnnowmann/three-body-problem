"""Leaf m2-g0852: the dip-depth bound `m <= n + a^2/(3k)`, S2CT-07.

Canonical micro-obligation g0852, consumer S2CT-07 of the child
`s2-compact-tail-omega-limit` (under parent S2, the infinite compact tail and its
omega-limit set), of LEAF_B.md.  Row S2CT-07 of
m1-extract-s2-compact-tail-omega-limit.md.

Exact hypotheses (all of them, and nothing else):

    k > 0;
    (3*k/2)*m <= a^2/2 + (3*k/2)*n.

Exact conclusion:

    m <= n + a^2/(3*k).

Single step (as in the ledger row): subtract `(3*k/2)*n` and divide by `3*k/2`.
The child program already checks this exact implication as
`the_dip_depth_bound_from_the_decreasing_energy_like_sum`.

WHAT THIS FILE PROVES
  * `the_subtraction_step`: under the single inequality hypothesis, subtracting
    `(3*k/2)*n` from both sides gives `(3*k/2)*(m - n) <= a^2/2`.  This is the
    subtraction.
  * `the_division_step`: under `k > 0` and `(3*k/2)*(m - n) <= a^2/2`, dividing by
    the positive `3*k/2` gives `m - n <= a^2/(3*k)`.  This is the division; `k > 0`
    is what makes the divisor positive and the direction of the inequality survive.
  * `g0852`: the micro-obligation itself, under exactly the two listed hypotheses,
    giving `m <= n + a^2/(3*k)`.  It chains the two steps and moves `n` across.
  * `an_exact_instance_meets_the_hypotheses_and_conclusion`: an exact rational
    instance meeting every antecedent and the conclusion, so the antecedent set is
    not empty.

WHAT THIS PROGRAM DOES NOT CLAIM
  * It does not close the physical use of S2CT-07 in the child, nor the child
    `s2-compact-tail-omega-limit`.  S2CT-07 is its pure order-algebra fragment: the
    derivation that produces `m`, `n`, `a` and `k` (the descent of `u = I^(3/4)`,
    convexity and the Sundman-type estimate) is dropped in D04 of the child note
    and is not touched here.
  * No `sorry`, no hand join, no cited source, no A06 (FTC2), no A15 (symbolic
    trigonometry), no composition with another leaf/obligation, and no float.  No
    desired conclusion is written as a hypothesis, and no case is dropped or
    weakened.  The conclusion is exactly the stated one.

Joins made by reading: none between checked claims.  `k`, `m`, `n` and `a` are
arbitrary reals carrying only the two stated hypotheses; `a^2 >= 0` and `k > 0`
are used inside the real arithmetic.  Reading the child's `a` as an entry speed and
`m`, `n` as inverse roots is a physical identification, not a join between proved
claims, and nothing here rests on it.
"""

from fractions import Fraction as Q

from chemlean import *

# The four real numbers of the micro-obligation.  No sign is assumed for `m`, `n` or `a`;
# the only positivity is the stated `k > 0`.
k = unknown("k")
m = unknown("m")
n = unknown("n")
a = unknown("a")


@theorem
def the_subtraction_step():
    """(3*k/2)*m <= a^2/2 + (3*k/2)*n  ==>  (3*k/2)*(m - n) <= a^2/2.

    Subtract `(3*k/2)*n` from both sides and factor the left side.  This is the
    subtraction of the single step, before any division by `k`.
    """
    with given(3 * k / 2 * m <= a**2 / 2 + 3 * k / 2 * n):
        return show(3 * k / 2 * (m - n) <= a**2 / 2)


@theorem
def the_division_step():
    """k > 0 and (3*k/2)*(m - n) <= a^2/2  ==>  m - n <= a^2/(3*k).

    Divide the inequality by `3*k/2`, which is positive because `k > 0`.  This is
    the division of the single step.
    """
    with given(k > 0, 3 * k / 2 * (m - n) <= a**2 / 2):
        return show(m - n <= a**2 / (3 * k))


@theorem
def g0852():
    """k > 0; (3*k/2)*m <= a^2/2 + (3*k/2)*n  ==>  m <= n + a^2/(3*k).

    The exact conclusion of g0852, the order-algebra step S2CT-07.  The subtraction
    step gives `(3*k/2)*(m - n) <= a^2/2`; the division step, which uses `k > 0`,
    gives `m - n <= a^2/(3*k)`; moving `n` to the right gives the conclusion.
    """
    with given(k > 0, 3 * k / 2 * m <= a**2 / 2 + 3 * k / 2 * n):
        return show(m <= n + a**2 / (3 * k), using=[m - n <= a**2 / (3 * k)])


# --- Non-vacuity: an exact instance of the hypotheses and the conclusion -----------------------
#
# k = 1, m = 2, n = 1, a = 3.  Then
#   (3*k/2)*m = 3 <= a^2/2 + (3*k/2)*n = 9/2 + 3/2 = 6,
#   k = 1 > 0,
# and the conclusion m = 2 <= n + a^2/(3*k) = 1 + 3 = 4 holds.  Every antecedent is
# met and the conclusion is true, so the implication is not vacuous.

K, M, N, A = Q(1), Q(2), Q(1), Q(3)


@theorem
def an_exact_instance_meets_the_hypotheses_and_conclusion():
    """The exact instance k = 1, m = 2, n = 1, a = 3 meets every antecedent."""
    return K > 0 and 3 * K / 2 * M <= A**2 / 2 + 3 * K / 2 * N and M <= N + A**2 / (3 * K)
