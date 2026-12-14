"""Leaf m2-g2414: a finite geometric sum lies strictly between 0 and eps.

Canonical micro-obligation g2414, consumer R7-E13 of the child
`r7-soft-exclusion-impossible` (a child of parent R in LEAF_B.md).  Ledger entry: undefined.

Exact hypotheses: eps is a rational with eps > 0; N is an integer with N >= 1;
S_N = sum_{n=1}^N eps * 2^(-n); and S_N = eps * (1 - 2^(-N)).

Exact conclusion: 0 < S_N < eps.

Single step: multiply the R7-E11/R7-E12 identity by eps > 0, using 0 < 2^(-N) < 1, hence
0 < 1 - 2^(-N) < 1.

How the integer N and the power 2^(-N) are written here.  Chemlean has no symbol for
2^(-N) with N an unknown whole number: an unknown's power must be a literal whole number
(`Unknown.__pow__`), and `exp`/`log` of an unknown are not in the language.  So the whole
number N is carried the way the language carries a finite count, by `repeats`, which is
proof by induction.  Start after the first term, N = 1:

    p_1 = 2^-1 = 1/2,        S_1 = eps * 2^-1 = eps/2.

One step adds the next term and halves p, so after N - 1 steps:

    p_N = 2^-N,              S_N = S_(N-1) + eps * 2^-N.

This recurrence is exactly the definition of the partial sum S_N = sum_{n=1}^N eps*2^-n.
`repeats` shows the invariant for the state after any number of steps, hence for every
integer N >= 1.  The power bound 0 < 2^-N < 1 is proved as part of the invariant (the pair
p > 0, p < 1 at every state), not assumed anywhere.  The closed form
S_N = eps * (1 - 2^-N) is likewise proved as the invariant S = eps*(1 - p), so it is not a
hidden given: the induction starts at the true N = 1 values and preserves it.

Joins made by reading (no program checks them): none.  The recurrence is the definition of
the finite sum, not a fact imported from another leaf.  No source is used, no other leaf is
composed in, no float is used, and there is no A06 integral, no A15 trigonometry, and no
wave-integral composition.  No `sorry`.
"""

from chemlean import *


@theorem
def g2414():
    """eps > 0, integer N >= 1, S_N = sum eps 2^-n = eps (1 - 2^-N)  ==>  0 < S_N < eps.

    `p` is 2^-N and `S` is S_N.  The induction starts at N = 1 with p = 1/2 and
    S = eps/2, and one step sends (p, S) to (p/2, S + eps*p/2): the next power and the
    next term of the sum.  The invariant is

        p > 0, p < 1, S = eps*(1 - p),

    which is the power bound 0 < 2^-N < 1 together with the R7-E11/R7-E12 closed form,
    and the conclusion

        S > 0, S < eps,

    which follows by multiplying S = eps*(1 - p) by eps > 0 and using 0 < 1 - p < 1.
    `repeats` checks the start and that one step keeps all five claims, so they hold after
    every number of steps, that is, for every integer N >= 1.  Nothing is assumed beyond
    eps > 0; every case of N >= 1 is covered.
    """
    eps = unknown("eps")
    p = unknown("p")
    S = unknown("S")
    with given(eps > 0):
        return repeats(
            [(p, p / 2), (S, S + eps * p / 2)],
            start=[(p, 1 / 2), (S, eps / 2)],
            keeps=[
                p > 0,
                p < 1,
                S == eps * (1 - p),  # noqa: SIM300 (chemlean reads the unknown on the left)
                S > 0,
                S < eps,  # noqa: SIM300
            ],
        )


@theorem
def the_single_step_with_the_power_between_zero_and_one():
    """The named step, with the power written as one number t = 2^-N.

    With eps > 0, 0 < t < 1, and S = eps*(1 - t), the multiplication gives 0 < S < eps.
    This is the arithmetic of the single step.  It is a supporting lemma, not the
    obligation: t stands for 2^-N, and the two bounds on t are what `g2414` supplies and
    machine-checks for every integer N >= 1.  Its assumptions are deliberately wider, so
    they are not the antecedents of g2414 and are not used as such.
    """
    eps = unknown("eps")
    t = unknown("t")
    S = unknown("S")
    with given(eps > 0, t > 0, t < 1, S == eps * (1 - t)):  # noqa: SIM300
        return show(S > 0) and show(S < eps)  # noqa: SIM300


@theorem
def at_the_first_term_the_sum_is_half_of_eps():
    """Non-vacuity at N = 1: S_1 = eps*2^-1 = eps/2, and 0 < eps/2 < eps.

    This is the start state of the induction, checked without `repeats`.
    """
    eps = unknown("eps")
    with given(eps > 0):
        return show(eps / 2 == eps * (1 - 1 / 2)) and show(eps / 2 > 0) and show(eps / 2 < eps)
