"""Micro-obligation g0799 for consumer H74-A03 (`m1-extract-h74.md`, row H74-A03).

Canonical micro-obligation g0799, serving the child H74 ("Deduce the all-time alternatives under
NOHIT", note 186 section 5) under parent H7 through ledger row H74-A03 of
three_bodies/leaves/m1-extract-h74.md.  Exact hypotheses: t > 2 h_*; t <= C_1 xi;
xi = 1/(p^2 R); p > 0; R > 0; C_1 > 0; h_* > 0.  Exact conclusion: R < C_1/(2 p^2 h_*).
Single step: 2 h_* < C_1 xi = C_1/(p^2 R); multiply by p^2 R/(2 h_*) > 0.

Row H74-A03 of m1-extract-h74.md is "the positive sign", the step that turns the note-185 bound
t <= C_1 xi into a bound R < C_1/(2 p^2 h_*) on the physical radius.  The row is pure order and
quotient algebra: from t > 2 h_* and t <= C_1 xi comes 2 h_* < C_1 xi, and with xi = 1/(p^2 R),
p > 0, R > 0, C_1 > 0, h_* > 0, multiplying by the positive p^2 R/(2 h_*) gives the conclusion.
This file checks only that arithmetic.

What this program checks, exactly, under the stated assumptions:
  * `g0799`: t > 2 h_*, t <= C_1 xi, xi = 1/(p^2 R), p > 0, R > 0, C_1 > 0, h_* > 0 imply
    R < C_1/(2 p^2 h_*).
  * `g0799_by_the_named_step`: the same implication, exhibiting in addition the named step
    2 h_* < C_1 xi and the multiplied form 2 h_* p^2 R < C_1 before the division.  It is a
    cross-check on the encoding, not a different or weaker claim.

The arithmetic is chemlean's exact rule for real formulas, not a float.  Every quantity is a real
unknown; the claim is order algebra between positive reals, so no unit enters.  The nested
`given` blocks are only how the checker is told that p^2 R and the quotients are nonzero before
they are parsed (p > 0 and R > 0 say so); they add no assumption.  The `example` passed to
`given` is a concrete point meeting every hypothesis, needed because the nonlinear system has no
case that the checker finds unaided; it is a consistency witness, not an antecedent, and
--evidence does not list it.

What this program does NOT claim:
  * It does not prove the note-185 upper bound t <= C_1 xi, the definition of xi_ph, or any
    dynamical fact of H74.  It proves only the arithmetic of row H74-A03.
  * No `sorry`, no hand join, no cited source, no definite integral (A06), no trigonometry
    (A15), no wave-integral composition, and no float.

Joins by reading: none beyond the statement of the micro-obligation.  The antecedents are exactly
t > 2 h_*, t <= C_1 xi, xi = 1/(p^2 R), p > 0, R > 0, C_1 > 0, h_* > 0; --evidence lists those
and no others.
"""

from chemlean import *


@theorem
def g0799():
    """Under t > 2 h_*, t <= C_1 xi, xi = 1/(p^2 R), p > 0, R > 0, C_1 > 0, h_* > 0:
    R < C_1/(2 p^2 h_*).

    From t > 2 h_* and t <= C_1 xi comes 2 h_* < C_1 xi.  Substituting xi = 1/(p^2 R) makes that
    2 h_* < C_1/(p^2 R); multiplying by p^2 R > 0 (p > 0, R > 0) gives 2 h_* p^2 R < C_1, and
    dividing by 2 p^2 h_* > 0 (h_* > 0) gives R < C_1/(2 p^2 h_*).  This is the exact conclusion
    of row H74-A03.
    """
    t = unknown("t")
    h = unknown("h_ times")
    C = unknown("C_1")
    xi = unknown("xi")
    p = unknown("p")
    R = unknown("R")
    # Concrete point meeting every hypothesis: consistency witness for `given`, not an
    # antecedent (t = 3, h_* = 1, C_1 = 4, xi = 1, p = 1, R = 1).
    ex = [t == 3, h == 1, C == 4, xi == 1, p == 1, R == 1]
    with given(t > 2 * h, p > 0, R > 0, C > 0, h > 0, example=ex):  # noqa: SIM117
        with given(xi == 1 / (p**2 * R), example=ex):
            with given(t <= C * xi, example=ex):
                return show(R < C / (2 * p**2 * h))  # noqa: SIM300 (unknown on the left)


@theorem
def g0799_by_the_named_step():
    """The same implication through the named step and its factor.

    First show 2 h_* < C_1 xi (from t > 2 h_* and t <= C_1 xi), then the multiplied form
    2 h_* p^2 R < C_1 (using xi = 1/(p^2 R) and multiplying by p^2 R > 0), then divide by
    2 p^2 h_* > 0 to get R < C_1/(2 p^2 h_*).  The conclusion is the same as in `g0799`; the
    extra shown forms expose the step the row names.
    """
    t = unknown("t")
    h = unknown("h_ times")
    C = unknown("C_1")
    xi = unknown("xi")
    p = unknown("p")
    R = unknown("R")
    ex = [t == 3, h == 1, C == 4, xi == 1, p == 1, R == 1]
    with given(t > 2 * h, p > 0, R > 0, C > 0, h > 0, example=ex):  # noqa: SIM117
        with given(xi == 1 / (p**2 * R), example=ex):
            with given(t <= C * xi, example=ex):
                return (
                    show(2 * h < C * xi)
                    and show(2 * h * p**2 * R < C)
                    and show(R < C / (2 * p**2 * h))  # noqa: SIM300 (unknown on the left)
                )
