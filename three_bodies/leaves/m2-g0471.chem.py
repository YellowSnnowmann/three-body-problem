"""Micro-obligation g0471 for consumer H773-18 of child
`h773-fifth-pole-determinant-independence` (leaf
`three_bodies/leaves/h773-fifth-pole-determinant-independence.md`).

Exact hypotheses (both, and nothing else):

    s = -1;
    C^2 + D^2 > 0.

Exact conclusion:

    C^2*(1 - s)^2 - 4*D^2*s > 0.

Single step (as supplied): H773-15 to H773-17 of the child's micro-ledger, with `A, J` renamed
`C, D`.

WHAT THIS FILE PROVES
  * `value_at_minus_one`: under `s = -1`, the expression equals `4*(C^2 + D^2)`.  This is the
    renamed H773-16 value step: substituting `s = -1` into `C^2*(1-s)^2 - 4*D^2*s` gives
    `C^2*2^2 + 4*D^2 = 4*C^2 + 4*D^2`.
  * `four_times_the_positive_sum_is_positive`: from `C^2 + D^2 > 0`, `4*(C^2 + D^2) > 0`.
    This is the renamed H773-17 positivity step; `4 > 0` and the sum is strictly positive.
  * `g0471`: the micro-obligation itself, under exactly the two antecedents above, giving
    `C^2*(1-s)^2 - 4*D^2*s > 0`.  It substitutes, then uses positivity.
  * `an_exact_instance_meets_the_hypotheses_and_conclusion`: an exact real instance that meets
    both antecedents and the conclusion, so the antecedent set is not empty.

WHY H773-15 IS NOT REPLAYED WITH A `w`
  H773-15 is the difference-of-squares identity
  `Gw*Gmw = A^2*(1-s)^2 - 4*J^2*s` with `s = w^2`.  That identity produces the left-hand
  expression of this obligation.  Here the expression is already given, and the only antecedent
  about `s` is `s = -1`, not `s = w^2`.  Introducing a fresh `w` with `s = w^2` would add an
  antecedent the micro-implication does not have, so it is not done.  The single step reduces
  to the substituted value (H773-16) and its positivity (H773-17), renamed `A, J` to `C, D`.

ON THE SCALARS
  `s`, `C`, `D` are free real unknowns.  The child's micro-ledger row H773-18 is one of its
  real-scalar rows (m1-extract-h773-fifth-pole-determinant-independence.md: "H773-01 and
  H773-14 to H773-19 are over real scalars"), so no complex number is needed.  Nothing is
  assumed of `C` or `D` beyond `C^2 + D^2 > 0`; in particular neither sign is assumed and
  neither `C` nor `D` is required to be nonzero on its own.  `s = -1` is the only fact about
  `s`.

WHAT THIS PROGRAM DOES NOT CLAIM
  * It does not close consumer H773-18's use, the child
    `h773-fifth-pole-determinant-independence`, or anything above it.  It proves only the
    scalar positivity step `C^2*(1-s)^2 - 4*D^2*s > 0` at `s = -1`.
  * No `sorry`, no hand join, no cited source, no A06 (FTC2), no A15 (symbolic trigonometry),
    no wave-integral composition and no float.  No desired conclusion is written as a
    hypothesis, and no case is weakened or dropped.

Joins made by reading: none.  Every step is exact real algebra and order arithmetic checked by
chemlean.
"""

from chemlean import *

s = unknown("s")
C = unknown("C")
D = unknown("D")


@theorem
def value_at_minus_one():
    """s = -1  ==>  C^2*(1 - s)^2 - 4*D^2*s = 4*(C^2 + D^2).

    Substituting `s = -1` gives `(1 - s)^2 = 4` and `-4*D^2*s = 4*D^2`, so the expression is
    `4*C^2 + 4*D^2`.  This is H773-16 with `A, J` renamed `C, D`.
    """
    with given(s == -1):
        return show(C**2 * (1 - s) ** 2 - 4 * D**2 * s == 4 * (C**2 + D**2))


@theorem
def four_times_the_positive_sum_is_positive():
    """C^2 + D^2 > 0  ==>  4*(C^2 + D^2) > 0.

    `4 > 0` and the sum is strictly positive, so the product is strictly positive.  This is
    H773-17 with `A, J` renamed `C, D`.
    """
    with given(C**2 + D**2 > 0):
        return show(4 * (C**2 + D**2) > 0)


@theorem
def g0471():
    """s = -1, C^2 + D^2 > 0  ==>  C^2*(1 - s)^2 - 4*D^2*s > 0.

    The exact conclusion of g0471.  The expression equals `4*(C^2 + D^2)` at `s = -1`
    (`value_at_minus_one`), and that is positive (`four_times_the_positive_sum_is_positive`).
    Both antecedents are used as stated.
    """
    with given(s == -1, C**2 + D**2 > 0):
        return show(
            C**2 * (1 - s) ** 2 - 4 * D**2 * s > 0,
            using=[value_at_minus_one(), four_times_the_positive_sum_is_positive()],
        )


# --- Non-vacuity: an exact instance of the hypotheses and the conclusion -----------------------
#
# s = -1, C = 1, D = 0.  Then s = -1 holds, C^2 + D^2 = 1 > 0, and
# C^2*(1 - s)^2 - 4*D^2*s = 1*4 - 0 = 4 > 0.  Both antecedents and the conclusion are met, so
# the implication is not vacuous.
S0, C0, D0 = -1, 1, 0


@theorem
def an_exact_instance_meets_the_hypotheses_and_conclusion():
    """The exact real instance s = -1, C = 1, D = 0."""
    return S0 == -1 and C0**2 + D0**2 > 0 and C0**2 * (1 - S0) ** 2 - 4 * D0**2 * S0 > 0
