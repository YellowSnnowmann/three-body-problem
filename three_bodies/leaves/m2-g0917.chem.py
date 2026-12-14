"""Micro-obligation g0917 for consumer H72-06 (`H72 under H7`).

Canonical micro-obligation g0917, serving child H72 under parent H7 in LEAF_B.md, ledger row
H72-06.  Exact hypotheses: R > 0, c > 0, S > 0, R >= c*S, l = 7.  Exact conclusion:
R^(-(l+1)/2) <= (1/c^2) * x^4 * R^(-2).  Single step: write R^(-4) = R^(-2) * R^(-2); bound
R^(-2) <= (c*S)^(-2) = x^4/c^2; multiply by R^(-2) > 0.

Read the conclusion as the row it serves.  Row H72-06 of m1-extract-h72.md splits the truncation
derivative bound R^(-(l+1)/2) into the integral budget's R^(-2) and the factor x^(l-3) at l = 7,
so that with the integral budget x it becomes O(x^(l-2)).  The H7 setup in that file defines
S as the launch radius and x = S^(-1/2) before the row.  This file checks only the scalar
implication of the row.  It does not prove the derivative bound, the time integration, the
existence of either series, or any transport or dynamical fact of H72.

What `x` is.  The conclusion of row H72-06 is written in the setup's `x = S^(-1/2)`, the same
positive inverse square root that H72-01 names (`x > 0`, `x^2 = 1/S`).  This program therefore
binds `x = sqrt(1 / S)` at `S > 0` and proves `x^4 = S^(-2)` from it.  That binding is the
meaning of the symbol `x` in the stated conclusion, not an extra hypothesis: the five
hypotheses above are carried unchanged, and `x` is not among them.

What the exponent is.  Chemlean forms the power of an unknown only for a whole-number exponent.
At the stated `l = 7` the exponent is the exact whole number `-(l+1)/2 = -4`, checked in
`the_stated_exponent_is_four`, so the power R^(-(l+1)/2) is R^(-4).  Since l = 7 is one fixed
value, this is the exact conclusion, not a weakened or dropped case.

What this program checks, exactly, under the stated assumptions:
  * `the_stated_exponent_is_four`: under l == 7, (l + 1)/2 == 4 and -(l + 1)/2 == -4.  This is
    the exponent arithmetic that turns R^(-(l+1)/2) into R^(-4).
  * `x_fourth_is_the_inverse_square_of_S`: under S > 0 and x = sqrt(1/S), x^4 == S^(-2).  This
    is the change of variable: the setup's x = S^(-1/2) has fourth power S^(-2).
  * `reciprocal_bound`: under R > 0, c > 0, S > 0, R >= c*S, R^(-2) <= (c*S)^(-2).  This is the
    step's bound, taking positive reciprocals of R >= c*S > 0.
  * `the_fourth_power_splits`: under R > 0, R^(-4) == R^(-2) * R^(-2).  This is the step's
    exponent split.
  * `budget_after_splitting`: under R > 0, c > 0, S > 0, R >= c*S,
    R^(-4) <= (c*S)^(-2) * R^(-2).  This is the split and the bound multiplied by R^(-2) > 0.
  * `x_over_c_squared`: under S > 0, c > 0, x = sqrt(1/S), x^4 / c^2 == (c*S)^(-2).  This reads
    the bound's factor as x^4/c^2.
  * `g0917`: under exactly the five hypotheses of the micro-obligation, the exact conclusion
    R^(-4) <= (1/c^2) * x^4 * R^(-2), with x = sqrt(1/S).

The arithmetic is chemlean's exact order and power rule over the reals, not a float.  Every
quantity is a real unknown.  What this program does NOT claim:
  * It does not prove the truncation derivative bound D-SERIES-DERIV, the interval bound
    R >= const S (D-H71-BOUNDS), the time integration of the pointwise bound (D-INTEGRATION,
    A06), the existence of either averaging series, or the transport to launch of H72.
  * It does not prove H72-07 or H72-08 (the multiplication by the integral budget's x), the
    l = 5 instance H72-05, or the further rows H72-09 to H72-21.  Only row H72-06 is checked.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.

Joins by reading: the only reading beyond the five antecedents is that the statement's `x` is
the H7 setup's `x = S^(-1/2)`.  The program defines `x = sqrt(1 / S)` and checks `x^4 = S^(-2)`
from it, so that reading is program-checked, not a hand join.  That R, c, S come from the H7
launch, or that the bound is a derivative estimate of a series, is not used: the inequality
holds for real unknowns, and those readings belong to H72, not to this claim.

The given hypotheses are consistent, for instance R = 2, c = 1, S = 1, l = 7; that one witness
is named in `g0917` only because the prover did not find a case by itself.  It exhibits that the
antecedents have a model; it does not restrict the conclusion to that case.
"""

from chemlean import *


@theorem
def the_stated_exponent_is_four():
    """Under l == 7:  (l + 1) / 2 == 4 and -(l + 1) / 2 == -4.

    The exponent of the conclusion is -(l+1)/2.  At the stated l = 7 it is the exact whole
    number -4, because (7 + 1)/2 = 4.  This is the exponent arithmetic of the step: the power
    R^(-(l+1)/2) is formed at l = 7 as R^(-4).
    """
    ell = unknown("l")
    with given(ell == 7):
        return show((ell + 1) / 2 == 4) and show(-(ell + 1) / 2 == -4)


@theorem
def x_fourth_is_the_inverse_square_of_S():
    """Under S > 0 and x = sqrt(1/S):  x^4 == S^(-2).

    The setup's x is the positive inverse square root of S, x = S^(-1/2).  Its fourth power is
    (S^(-1/2))^4 = S^(-2).  This is the change of variable of the step: it writes the factor
    x^4 as S^(-2) = 1/S^2.
    """
    S = unknown("S")
    with given(S > 0):
        x = sqrt(1 / S)
        return show(x**4 == S**-2)


@theorem
def reciprocal_bound():
    """Under R > 0, c > 0, S > 0, R >= c*S:  R^(-2) <= (c*S)^(-2).

    c > 0 and S > 0 give c*S > 0.  With R >= c*S > 0, taking reciprocals reverses the order:
    1/R <= 1/(c*S).  Squaring the positive quantities keeps the order, so R^(-2) <= (c*S)^(-2).
    This is the bound of the step.
    """
    R, c, S = unknown("R"), unknown("c"), unknown("S")
    with given(R > 0, c > 0, S > 0, R >= c * S):  # noqa: SIM300
        return show(R**-2 <= (c * S) ** -2)  # noqa: SIM300


@theorem
def the_fourth_power_splits():
    """Under R > 0:  R^(-4) == R^(-2) * R^(-2).

    Exponents add: R^(-2) * R^(-2) = R^(-2 + -2) = R^(-4).  R > 0 makes R nonzero, so the
    negative powers are defined.  This is the step's write R^(-4) = R^(-2) * R^(-2).
    """
    R = unknown("R")
    with given(R > 0):
        return show(R**-4 == R**-2 * R**-2)


@theorem
def budget_after_splitting():
    """Under R > 0, c > 0, S > 0, R >= c*S:  R^(-4) <= (c*S)^(-2) * R^(-2).

    Split R^(-4) = R^(-2) * R^(-2), use R^(-2) <= (c*S)^(-2), and multiply by R^(-2) > 0.
    This is the step before the factor (c*S)^(-2) is read as x^4/c^2.
    """
    R, c, S = unknown("R"), unknown("c"), unknown("S")
    with given(R > 0, c > 0, S > 0, R >= c * S):  # noqa: SIM300
        return show(R**-4 <= (c * S) ** -2 * R**-2)  # noqa: SIM300


@theorem
def x_over_c_squared():
    """Under S > 0, c > 0 and x = sqrt(1/S):  x^4 / c^2 == (c*S)^(-2).

    By the change of variable x^4 = S^(-2).  Then x^4/c^2 = S^(-2)/c^2 = 1/(c^2 S^2) =
    (c*S)^(-2), since c > 0 and S > 0 make both sides defined.  This is the step's equality
    (c*S)^(-2) = x^4/c^2.
    """
    S, c = unknown("S"), unknown("c")
    with given(S > 0, c > 0):
        x = sqrt(1 / S)
        return show(x**4 / c**2 == (c * S) ** -2)


@theorem
def g0917():
    """Under R > 0, c > 0, S > 0, R >= c*S, l == 7, with x = sqrt(1/S):
    R^(-(l+1)/2) <= (1/c^2) * x^4 * R^(-2), that is R^(-4) <= (1/c^2) x^4 R^(-2).

    The power R^(-(l+1)/2) is R^(-4) at l = 7.  Split it as R^(-2) * R^(-2), bound the first
    factor by R^(-2) <= (c*S)^(-2), and read (c*S)^(-2) as x^4/c^2 by x = S^(-1/2).  The
    result is R^(-4) <= (1/c^2) x^4 R^(-2), the exact conclusion of g0917 (ledger row H72-06).
    """
    R, c, S, ell = (unknown(s) for s in ("R", "c", "S", "l"))
    with given(
        R > 0,
        c > 0,
        S > 0,
        R >= c * S,  # noqa: SIM300
        ell == 7,
        example=[R == 2, c == 1, S == 1, ell == 7],
    ):
        x = sqrt(1 / S)
        return show(R**-4 <= (1 / c**2) * x**4 * R**-2)  # noqa: SIM300
