"""Micro-obligation g0904 for consumer H43H-15 (`h43-herman-hypotheses-and-separation`).

Canonical micro-obligation g0904, serving the child h43-herman-hypotheses-and-separation (a
leaf under H43 in LEAF_B.md), ledger row H43H-15.  Exact hypotheses: B >= 0; -B <= b <= B;
T > T1 + B.  Exact conclusion: T + b > T1.  Single step: b >= -B; T + b > T1 + B - B = T1.

Read the conclusion as the row it serves.  Row H43H-15 of
m1-extract-h43-herman-hypotheses-and-separation.md is separation (iii) of the child: the map
is g = id + b with the displacement b bounded in absolute value by B.  On the half cylinder
{T > T1 + B}, the image point has T-coordinate T + b, and H43H-15 says that image is still
above the threshold T1.  This file checks only that scalar inequality.  It does not prove
that g sends the component U_+ to itself, that g is a homeomorphism, or any dynamical fact of
the child; those are the hand analysis of the child (dropped D-10).

What this program checks, exactly, under the stated assumptions:
  * `the_B_cancels_in_the_right_side`: with no hypotheses, T1 + B - B == T1.  The step's
    right side loses its B once the displacement's lower bound b >= -B is added.
  * `g0904_before_cancelling`: under B >= 0, -B <= b <= B, T > T1 + B,
    T + b > T1 + B - B.  This is the step with the B on the right not yet cancelled.
  * `g0904`: under the same exact hypotheses, the conclusion T + b > T1.  The cancelled
    identity from the first theorem turns the right side T1 + B - B into T1.

The arithmetic is chemlean's exact linear-order rule, not a float.  Every quantity is a real
unknown.  What this program does NOT claim:
  * It does not prove that the image of the half cylinder {T > T1 + B} lies in {T > T1}, nor
    that f(U_+) = U_+.  That is the read-only join of the child; none is used here.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.

Joins by reading: none beyond the statement of the micro-obligation.  The antecedents are
exactly B >= 0, -B <= b <= B, T > T1 + B; nothing else is assumed.
"""

from chemlean import *


@theorem
def the_B_cancels_in_the_right_side():
    """With no hypotheses:  T1 + B - B == T1.

    The right side of the step, before cancellation, is T1 + B plus the displacement's lower
    bound -B.  The B cancels exactly.  This is exact arithmetic in the reals; no hypothesis
    is needed, and it is the identity the step's right side reduces by.
    """
    B, T1 = unknown("B"), unknown("T1")
    return show(T1 + B - B == T1)


@theorem
def g0904_before_cancelling():
    """Under B >= 0, -B <= b <= B, T > T1 + B:  T + b > T1 + B - B.

    Add b >= -B to T > T1 + B.  This is the step with the B on the right still present; it is
    the same inequality the final theorem states, kept before the cancellation of the first
    theorem, so each move is shown on its own.
    """
    T, b, B, T1 = unknown("T"), unknown("b"), unknown("B"), unknown("T1")
    with given(B >= 0, b >= -B, b <= B, T > T1 + B):
        return show(T + b > T1 + B - B)


@theorem
def g0904():
    """Under B >= 0, -B <= b <= B, T > T1 + B:  T + b > T1.

    Add b >= -B to T > T1 + B; the right side becomes (T1 + B) - B = T1, so T + b > T1.
    This is the exact conclusion of g0904, the scalar inequality of separation (iii) (ledger
    row H43H-15).
    """
    T, b, B, T1 = unknown("T"), unknown("b"), unknown("B"), unknown("T1")
    with given(B >= 0, b >= -B, b <= B, T > T1 + B):
        return show(T + b > T1)
