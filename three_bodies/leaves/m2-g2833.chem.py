"""Micro-obligation g2833 for consumer S2X-10 (see m2-g2833.md).

Exact hypotheses: reals `T_out, T*` with `T_out <= T*`.
Exact conclusion: `T_out < T*` or `T_out = T*`, and the two are exclusive.
Single step: if not `T_out < T*` then `T_out >= T*`; with `T_out <= T*` this gives equality.

This is row S2X-10 of m1-extract-s2-transversal-exit-section.md (line 87), the eligible order
split of Part B of the child `s2-transversal-exit-section` under parent S2.  It is the whole
scalar content of the exit dichotomy: a real exit time `T_out` at most the end `T*` is either
strictly before it or equal to it, and those two cases do not overlap.  The physical reading of
`T_out` and `T*` (an infimum and an orbit end) is not used by any inequality and is dropped in
D08/D10 of the extraction; only the real order split is kept here.

Joins made by reading (no program checks them): none.  Every line below is exact order
arithmetic on two real unknowns under the one given `T_out <= T*`.  There is no `sorry`, no hand
join, no cited source, no float, no integral (A06), no trigonometry (A15) and no wave-integral
composition.  No desired conclusion sits in a `given`: the main theorem carries only the one
antecedent of the micro-implication.  Strict closure is not claimed.
"""

from chemlean import *

# The two reals of the obligation.  Neither has a domain restriction of its own; the only
# assumption anywhere is the single antecedent `T_out <= T*`, carried as the `given` below.
T_out = unknown("T_out")
T_star = unknown("T_star")


@theorem
def g2833_the_single_step_gives_equality():
    """If not `T_out < T*` then `T_out >= T*`; with `T_out <= T*` this gives `T_out = T*`.

    The antecedent `T_out >= T*` is the same statement as not `T_out < T*` (order trichotomy of
    the reals), so this is the micro-obligation's single step: the two sides
    `T_out >= T*` and `T_out <= T*` meet, forcing equality.
    """
    with given(T_out <= T_star, T_out >= T_star):
        return show(T_out == T_star)


@theorem
def g2833_the_order_split_is_exhaustive():
    """Under `T_out <= T*`, the alternatives `T_out < T*` and `T_out = T*` cover every case.

    Where `T_out < T*` holds, the left alternative holds; where it does not, `T_out >= T*`, and
    with the given `T_out <= T*` the two inequalities give `T_out == T*`, the right alternative.
    """
    with given(T_out <= T_star):
        return show(T_out < T_star or T_out == T_star)


@theorem
def g2833_the_two_alternatives_are_exclusive():
    """`T_out < T*` and `T_out = T*` cannot both hold, for any two reals.

    If both held, then by transitivity `T_out < T_out`, which is impossible for a real: a strict
    order is irreflexive.  No hypothesis is needed, so this theorem carries no `given`.
    """
    return show(not (T_out < T_star and T_out == T_star))


@theorem
def g2833():
    """The micro-obligation: `T_out <= T*` gives `T_out < T*` or `T_out = T*`, and the two are
    exclusive.

    The first conjunct is the exhaustive split; the second is the exclusivity.  These are exactly
    the two halves of the stated conclusion, under exactly the one stated antecedent.
    """
    with given(T_out <= T_star):
        return show(T_out < T_star or T_out == T_star) and show(
            not (T_out < T_star and T_out == T_star)
        )
