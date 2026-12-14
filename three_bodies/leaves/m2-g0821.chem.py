"""Micro-obligation g0821 for consumers O (row O1-01) and O1 (row O1-09).

Canonical micro-obligation g0821, serving child O ("Exact rational start", child of parent B,
"Safe and bounded") through ledger row O1-01 of three_bodies/leaves/m1-extract-o.md, and child
O1 ("Rational start and the pointwise peak bounds") through ledger row O1-09 of
three_bodies/leaves/m1-extract-o1.md.  Exact hypotheses: beta > 0; beta * M >= 3/4.  Exact
conclusion: M >= 3/(4 * beta).  Single step: multiply the order inequality by 1/beta > 0.

Row O1-01 of m1-extract-o.md is "peak lower bound": beta * M >= 3/4 with beta > 0 gives
M >= 3/(4 beta), the lower half of the peak window 3/(4 beta) <= M.  The row is pure order
algebra checked by `show`, exactly the same `show` that appears inside
`the_peak_is_at_least_three_quarters_over_the_binding`
(three_bodies/leaves/b4-o-oscillatory-real-peak-assembly.chem.py, from `4 b M >= 3` to
`M >= 3/(4 b)`).  This file checks only that arithmetic.  It does not prove that beta and M are
the binding and the peak, that beta * M >= 3/4 holds at any turn, or any dynamical fact of
children O and O1; those are the consumers' reading and are not assumed here.

What this program checks, exactly, under the stated assumptions:
  * `g0821`: beta > 0 and beta * M >= 3/4 imply M >= 3/(4 beta).
  * `g0821_by_the_named_step`: the same implication, proving in addition the multiplied form
    4 * beta * M >= 3 (multiply by 4 > 0) before dividing by 4 * beta > 0, which is the named
    step "multiply the order inequality by 1/beta > 0" written with an integer numerator.

The arithmetic is chemlean's exact rule for real formulas, not a float.  Every quantity is a
real unknown; the claim is order algebra between reals with beta > 0, so no unit enters.  What
this program does NOT claim:
  * It does not prove beta * M >= 3/4 (row O2-04's route), nor that beta and M are a binding and
    a peak, nor any conclusion about the peak window's upper half M <= 1/beta, nor any dynamical
    fact of children O or O1.  It proves only the arithmetic of row O1-01 / row O1-09.
  * No `sorry`, no hand join, no cited source, no definite integral (A06), no trigonometry
    (A15), no wave-integral composition, and no float.

Joins by reading: none beyond the statement of the micro-obligation.  The antecedents are
exactly beta > 0 and beta * M >= 3/4; --evidence lists those two and no others.
"""

from chemlean import *


@theorem
def g0821():
    """Under beta > 0 and beta * M >= 3/4: M >= 3/(4 * beta).

    Divide the hypothesis beta * M >= 3/4 by beta > 0.  The factor 1/beta is positive because
    beta > 0, so the order is kept and the result is M >= (3/4)/beta = 3/(4 beta), the exact
    conclusion of rows O1-01 and O1-09.  This is the same `show` as the last step of
    `the_peak_is_at_least_three_quarters_over_the_binding`.
    """
    beta = unknown("beta")
    M = unknown("M")
    # Outer given: beta > 0 tells the checker that beta is not zero when the quotient
    # 3/(4*beta) is parsed.  It is a hypothesis of the micro-implication, not an extra one.
    with given(beta > 0):  # noqa: SIM117 (the inner given carries the quotient hypothesis)
        with given(beta * M >= 3 / 4):
            return show(M >= 3 / (4 * beta))  # noqa: SIM300 (exact ledger orientation)


@theorem
def g0821_by_the_named_step():
    """The same implication, through the multiplied form the named step produces.

    First show 4 * beta * M >= 3 (multiply beta * M >= 3/4 by 4 > 0), then divide both sides by
    4 * beta > 0 to get M >= 3/(4 beta).  The conclusion is the same as in `g0821`; the extra
    shown form exposes the integer-cleared step the ledger names.
    """
    beta = unknown("beta")
    M = unknown("M")
    with given(beta > 0):  # noqa: SIM117 (the inner given carries the quotient hypothesis)
        with given(beta * M >= 3 / 4):
            return show(4 * beta * M >= 3) and show(M >= 3 / (4 * beta))  # noqa: SIM300 (exact ledger orientation)
