"""Micro-obligation g0798 for consumer H72-19 (`m1-extract-h72.md`, row H72-19).

Canonical micro-obligation g0798, serving the child H72 through ledger row H72-19 of
three_bodies/leaves/m1-extract-h72.md.  Exact hypotheses: mu > 0; T >= mu; 1/2 <= c <= 2;
T' = c*T.  Exact conclusion: T' >= mu/2.  Single step: multiply T >= mu by c >= 1/2, and use
T' = c*T.

Row H72-19 of m1-extract-h72.md is "scale factor near one preserves a lower bound": a scale factor
c within [1/2, 2] cannot push a quantity T that is already at least mu below mu/2.  The row is pure
order algebra over the reals.  Writing T = mu + A with A >= 0 and c = 1/2 + B with B >= 0 gives
c T - mu/2 = mu B + A/2 + A B >= 0, and T' = c T carries that to T'.  This file checks only that
arithmetic.

What this program checks, exactly, under the stated assumptions:
  * `g0798`: mu > 0, T >= mu, 1/2 <= c <= 2, T' = c*T imply T' >= mu/2.
  * `g0798_by_the_named_step`: the same implication, exhibiting in addition the intermediate
    c*T >= mu/2 before the substitution T' = c*T.  It is a cross-check on the encoding, not a
    different or weaker claim.

The arithmetic is chemlean's exact rule for real formulas, not a float.  Every quantity is a real
unknown; the claim is order algebra between reals, so no unit enters.  The hypotheses are exactly
the four of the micro-implication and nothing else; the equality hypothesis is what carries the
conclusion from c*T to T'.

What this program does NOT claim:
  * It does not prove the invariance of T or w under the scaling (D-SCALE), the normalization of
    the clock (D-CLOCK-NORMALIZATION), or any dynamical fact of H72.  It proves only the scalar
    order arithmetic of row H72-19.
  * No `sorry`, no hand join, no cited source, no definite integral (A06), no trigonometry (A15),
    no wave-integral composition, and no float.

Joins by reading: none beyond the statement of the micro-obligation.  The antecedents are exactly
mu > 0, T >= mu, 1/2 <= c <= 2, T' = c*T; --evidence lists those and no others.
"""

from chemlean import *


@theorem
def g0798():
    """Under mu > 0, T >= mu, 1/2 <= c <= 2, T' = c*T:  T' >= mu/2.

    Write T = mu + A with A >= 0 and c = 1/2 + B with B >= 0.  Then
    c T - mu/2 = mu B + A/2 + A B >= 0, so c T >= mu/2.  With T' = c T this is T' >= mu/2.
    This is the exact conclusion of row H72-19.
    """
    mu = unknown("mu")
    T = unknown("T")
    c = unknown("c")
    Tp = unknown("T prime")
    with given(mu > 0, mu <= T, c >= 1 / 2, c <= 2):  # noqa: SIM117
        with given(Tp == c * T):
            return show(Tp >= mu / 2)


@theorem
def g0798_by_the_named_step():
    """The same implication through the named step.

    First show c*T >= mu/2 (multiply T >= mu by c >= 1/2 inside the order algebra), then use
    T' = c*T to get T' >= mu/2.  The conclusion is the same as in `g0798`; the extra shown form
    exposes the step the row names.
    """
    mu = unknown("mu")
    T = unknown("T")
    c = unknown("c")
    Tp = unknown("T prime")
    with given(mu > 0, mu <= T, c >= 1 / 2, c <= 2):  # noqa: SIM117
        with given(Tp == c * T):
            return show(c * T >= mu / 2) and show(Tp >= mu / 2)
