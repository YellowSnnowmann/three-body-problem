"""Micro-obligation g0930 for consumer P2-05 (see m2-g0930.md).

The task: with phi > 0, abs(Delta - A) <= phi/3 and Delta = 0, show

    abs(A) <= phi/3    and    phi/3 < phi/2.

The single step is: Delta = 0 makes A - Delta = A, so abs(A) = abs(A - Delta) <= phi/3;
and phi/3 < phi/2 because phi > 0.

This is the scalar step of the certification at the escape threshold of the consumer leaf
`b4-p-parabolic-b2-computable-separation-equivalence` (node P2, consumer P2-05), where the
search value phi is positive and the distance of the approximate threshold from the true one
is bounded by phi/3, so the true threshold's size is at most phi/3 and phi/3 lies below phi/2.

Joins made by reading (no program checks them): none. The whole claim is order arithmetic over
the reals with the absolute value, which chemlean proves from its own rules. abs(t) is
chemlean's non-negative square root of t**2, not a source's function. There is no flow, no
normal form, no remainder estimate, no cited source, no hand join, no integral (A06), no
trigonometry (A15) and no wave composition. No float run is used; every step is exact.
"""

from chemlean import *

# Exactly the antecedents of the micro-implication: phi, Delta and A are real unknowns, with
# nothing assumed about them here. The antecedents appear only inside `given`.
phi, Delta, A = (unknown(name) for name in ("phi", "Delta", "A"))


@theorem
def zero_delta_makes_abs_A_the_size_of_the_difference():
    """Under Delta = 0: abs(A) == abs(Delta - A).

    With Delta = 0 the difference Delta - A is -A, and abs(-A) = abs(A) by the
    non-negativity of the square root of a square.
    """
    with given(Delta == 0):
        return show(abs(A) == abs(Delta - A))


@theorem
def the_difference_bound_gives_abs_A_at_most_phi_thirds():
    """Under abs(Delta - A) <= phi/3 and Delta = 0: abs(A) <= phi/3.

    Rewrite abs(A) as abs(Delta - A) by the theorem above; the hypothesis
    abs(Delta - A) <= phi/3 is then the conclusion.
    """
    with given(abs(Delta - A) <= phi / 3, Delta == 0):
        return show(abs(A) <= phi / 3)


@theorem
def a_positive_phi_puts_phi_thirds_below_phi_halves():
    """Under phi > 0: phi/3 < phi/2.

    Multiply both sides by 6/phi, which is positive: 2 < 3. This is exact arithmetic in
    the reals.
    """
    with given(phi > 0):
        return show(phi / 3 < phi / 2)


@theorem
def g0930():
    """The micro-obligation under its exact antecedents: abs(A) <= phi/3 and phi/3 < phi/2.

    The first conjunct is the difference bound rewritten at Delta = 0; the second is the
    positive-phi ordering. Both are shown above, and the antecedents are exactly the three
    of the micro-implication, with nothing added.
    """
    with given(phi > 0, abs(Delta - A) <= phi / 3, Delta == 0):
        return show(abs(A) <= phi / 3) and show(phi / 3 < phi / 2)
