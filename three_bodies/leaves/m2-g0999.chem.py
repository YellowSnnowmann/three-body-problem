"""Micro-obligation g0999 for child m2-frozen-reduces-to-M1 (consumer M2FR-08).

Canonical micro-obligation g0999, serving the child m2-frozen-reduces-to-M1 (a leaf under
parent M2 in LEAF_B.md).  Exact hypotheses: X > 0, w > 0, s >= 0.  Exact conclusion:
d/ds[ -1/(w (X + w s)) ] = 1/(X + w s)^2.  Single step: differentiate the rational function
and cancel one factor (X + w s).

Read the conclusion as the row it serves.  Row M2FR-08 of
m1-extract-m2-frozen-reduces-to-M1.md is the second conjunct of the tide antiderivative: the
function -1/(w (X + w s)) is an antiderivative of (X + w s)^-2, so the tide integral over
[0, oo) is 1/(w X).  This file checks only that scalar differentiation step.  It does not
prove the tide bound, the integral over [0, oo), or motion; those are the hand analysis of
the child (M2FR-D08, M2FR-D09).

What this program checks, exactly, under the stated assumptions:
  * `the_inner_factor_changes_at_w`: under X > 0, w > 0, s >= 0,  d/ds(X + w s) = w.
    X and w have no rate, so they are fixed and only s varies; the inner factor changes at w.
  * `the_reciprocal_derivative_before_cancelling`: the derivative of -1/(w D), with
    D = X + w s, is (dD/ds) / (w D^2).  This is the rational function differentiated, with
    the rate w of the inner factor left to cancel against the outer 1/w.
  * `g0999`: under the same assumptions,  d/ds[ -1/(w (X + w s)) ] = 1/(X + w s)^2.
    The rate w of the inner factor cancels one factor (X + w s), leaving (X + w s)^-2.

The differentiation is chemlean's exact symbolic `change`, not a float.  Every quantity is a
real unknown.  What this program does NOT claim:
  * It does not prove the definite integral over [0, oo), nor that this antiderivative is the
    tide bound.  Those are the read-only joins M2FR-D08 and M2FR-D09 of the child; none is
    used here.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.

Joins by reading: none beyond the statement of the micro-obligation.  The only antecedents
are X > 0, w > 0, s >= 0; they make w and X + w s nonzero, so every division is defined.
"""

from chemlean import *


@theorem
def the_inner_factor_changes_at_w():
    """Under X > 0, w > 0, s >= 0:  d/ds(X + w s) = w.

    X and w carry no rate, so they are taken as fixed; only s changes, at rate 1.  The inner
    factor thus changes at the constant rate w.  This is the first use of the antecedents:
    they are what the micro-implication states, no more.
    """
    X, w, s = (unknown(name) for name in ("X", "w", "s"))
    with given(X > 0, w > 0, s >= 0):
        return show(change(X + w * s, [(s, 1)]) == w)


@theorem
def the_reciprocal_derivative_before_cancelling():
    """Under X > 0, w > 0, s >= 0:  d/ds[ -1/(w D) ] = (dD/ds) / (w D^2), D = X + w s.

    This is the rational function differentiated, with the inner rate dD/ds = w not yet
    cancelled.  It records the step before the cancellation of one factor (X + w s).
    """
    X, w, s = (unknown(name) for name in ("X", "w", "s"))
    with given(X > 0, w > 0, s >= 0):
        D = X + w * s
        return show(change(-1 / (w * D), [(s, 1)]) == change(D, [(s, 1)]) / (w * D**2))


@theorem
def g0999():
    """Under X > 0, w > 0, s >= 0:  d/ds[ -1/(w (X + w s)) ] = 1/(X + w s)^2.

    Differentiate the rational function: d/ds of -1/(w D) is (dD/ds) / (w D^2).  The inner
    factor changes at dD/ds = w, which cancels the outer 1/w, leaving D^-2 = (X + w s)^-2.
    This is the exact conclusion of g0999, the second conjunct of the tide antiderivative
    (ledger row M2FR-08).
    """
    X, w, s = (unknown(name) for name in ("X", "w", "s"))
    with given(X > 0, w > 0, s >= 0):
        return show(change(-1 / (w * (X + w * s)), [(s, 1)]) == 1 / (X + w * s) ** 2)
