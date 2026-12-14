"""Micro-obligation g0812 for consumer R-E06 (`m1-extract-r.md`, row R-E06).

Canonical micro-obligation g0812, serving child R ("Exclude a last outward leg with no return",
child of parent B, "Safe and bounded", under E < 0 and NOHIT(d)) through ledger row R-E06 of
three_bodies/leaves/m1-extract-r.md.  Exact hypotheses: u > 0; u <= B_k/(R - r); R > r; B_k > 0.
Exact conclusion: R - r <= B_k/u.  Single step: multiply u <= B_k/(R - r) by (R - r)/u > 0.

Row R-E06 of m1-extract-r.md is "Margin to radius excess": from the upper sandwich
u <= B_k/(R - r) at a far turn, with u > 0 and R > r and B_k > 0, the radius excess R - r is at
most B_k/u.  The row is pure order/quotient algebra checked by `show`, exactly as the same
inequality is checked inside `a_common_margin_bounds_every_turn_radius`
(`a1 = show(_w <= _B / _u)` with given `_u <= _B / _w`).  This file checks only that arithmetic.
It does not prove that u is E_pair - E, that any turn satisfies the sandwich, or any dynamical
fact of child R; those are the child's reading and are not assumed here.

What this program checks, exactly, under the stated assumptions:
  * `g0812`: u > 0, u <= B_k/(R - r), R > r, B_k > 0 imply R - r <= B_k/u.
  * `g0812_by_the_named_step`: the same implication, proving in addition the multiplied form
    u * (R - r) <= B_k, which is the named step (multiply by R - r > 0), before dividing by
    u > 0.

The arithmetic is chemlean's exact rule for real formulas, not a float.  Every quantity is a
real unknown; the claim is homogeneous order algebra between positive reals, so no unit enters.
The nested `given` is only how the checker is told that R - r is not zero when the quotient
B_k/(R - r) is parsed (R > r is the hypothesis that says so); it is not a further assumption.
What this program does NOT claim:
  * It does not prove the upper sandwich u <= B_k/(R - r) (that is row R-E05), nor that a turn
    exists, nor any conclusion about RETURN or child R.  It proves only the arithmetic of R-E06.
  * No `sorry`, no hand join, no cited source, no definite integral (A06), no trigonometry
    (A15), no wave-integral composition, and no float.

Joins by reading: none beyond the statement of the micro-obligation.  The antecedents are
exactly u > 0, u <= B_k/(R - r), R > r, B_k > 0; --evidence lists those four and no others.
"""

from chemlean import *


@theorem
def g0812():
    """Under u > 0, u <= B_k/(R - r), R > r, B_k > 0: R - r <= B_k/u.

    Multiply the hypothesis u <= B_k/(R - r) by (R - r)/u > 0.  The factor is positive because
    R > r makes R - r > 0 and the hypothesis makes u > 0; B_k > 0 is used to keep the quotient
    B_k/(R - r) positive so there is no sign flip.  The result is the exact conclusion of row
    R-E06.  This is the same `show` as `a1 = show(_w <= _B / _u)` inside
    a_common_margin_bounds_every_turn_radius.
    """
    u = unknown("u")
    B = unknown("B_k")
    R = unknown("R")
    r = unknown("r")
    # Outer given: the three hypotheses that do not contain a quotient.  r < R tells the checker
    # that R - r is not zero when the next given parses B_k/(R - r).  The nesting is required so
    # the outer given is entered before the inner quotient is parsed; it adds no assumption.
    with given(r < R, u > 0, B > 0):  # noqa: SIM117 (the inner given divides by R - r)
        with given(u <= B / (R - r)):
            return show(R - r <= B / u)


@theorem
def g0812_by_the_named_step():
    """The same implication, through the named step and its factor.

    First show the multiplied form u * (R - r) <= B_k (multiplying u <= B_k/(R - r) by
    R - r > 0), then divide both sides by u > 0 to get R - r <= B_k/u.  The conclusion is the
    same as in `g0812`; the extra shown form exposes the step the ledger names.
    """
    u = unknown("u")
    B = unknown("B_k")
    R = unknown("R")
    r = unknown("r")
    with given(r < R, u > 0, B > 0):  # noqa: SIM117 (the inner given divides by R - r)
        with given(u <= B / (R - r)):
            return show(u * (R - r) <= B) and show(R - r <= B / u)
