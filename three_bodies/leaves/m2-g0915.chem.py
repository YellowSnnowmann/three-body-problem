"""Micro-obligation g0915 for consumer H71-E09 (`H71 under H7`).

Canonical micro-obligation g0915, serving child H71 under parent H7 in LEAF_B.md, ledger row
H71-E09.  Exact hypotheses: W = 1 - e, 0 <= W, W <= C*h, C > 0, h >= 0, e >= 0.  Exact
conclusion: 1 - C*h <= e <= 1.  Single step: e = 1 - W; W >= 0 gives e <= 1; W <= C h gives
e >= 1 - C h.

Read the conclusion as the row it serves.  Row H71-E09 of m1-extract-h71.md is the algebraic
face of the angle-reached branch (B) of H71.  At psi = pi the losing factor is
W = 1 + e cos psi = 1 - e (note 185 section 7: "There W = 1 - e > 0"), with e = |A| the
eccentricity, so e >= 0.  The same section bounds W above by a constant times h_* at psi = pi.
Row H71-E09 turns W = 1 - e and 0 <= W <= C h into a two-sided bound on e: 1 - C h <= e <= 1,
the statement that W small at psi = pi puts e near one.  This file checks only that scalar
implication.  It does not prove that psi = pi is reached, that W <= C h_* holds there, or any
dynamical fact of H71.

What this program checks, exactly, under the stated assumptions:
  * `the_solution_for_e`: under W == 1 - e, e == 1 - W.  This is the step's substitution.
  * `nonnegative_W_gives_e_at_most_one`: under 0 <= W and e == 1 - W, e <= 1.  This is the
    step's middle inequality: W >= 0 caps e at one.
  * `W_below_Ch_gives_the_lower_bound`: under W <= C*h and e == 1 - W, 1 - C*h <= e.  This is
    the step's lower inequality: W <= C h floors e by 1 - C h.
  * `g0915`: under exactly the six hypotheses of the micro-obligation, the exact conclusion
    1 - C*h <= e <= 1, shown as its two halves.

The arithmetic is chemlean's exact linear-order rule, not a float.  Every quantity is a real
unknown.  What this program does NOT claim:
  * It does not prove that the angle reaches psi = pi, that W = 1 - e at psi = pi, that W is
    bounded by C h_* there, or the coordinate comparison that turns this into a radius.  All
    of those are joins of note 185 section 7 and of H71 (ledger entries D-H71-06, D-H71-07 and
    D-H71-04); none is used here.
  * It does not prove any power, scale or integral bound of H71 (rows E05-E07, E10-E13).
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.

Joins by reading: none beyond the statement of the micro-obligation.  The antecedents are
exactly W = 1 - e, 0 <= W, W <= C*h, C > 0, h >= 0, e >= 0; nothing else is assumed.  That
C > 0, h >= 0 and e >= 0 hold is not consumed by the two inequalities (any e = 1 - W with
0 <= W <= C h gives them), but they are carried unchanged so the hypothesis set is exactly
the micro-implication's.
"""

from chemlean import *


@theorem
def the_solution_for_e():
    """Under W == 1 - e:  e == 1 - W.

    Add e to both sides of W = 1 - e and subtract W: e = 1 - W.  This is the substitution
    e = 1 - W of the step, before either bound is taken.
    """
    W, e = unknown("W"), unknown("e")
    with given(1 - e == W):
        return show(e == 1 - W)


@theorem
def nonnegative_W_gives_e_at_most_one():
    """Under 0 <= W and e == 1 - W:  e <= 1.

    Put e = 1 - W in the inequality 0 <= W: 0 <= 1 - e, which is e <= 1.  This is the step's
    middle inequality, the consequence of W >= 0.
    """
    W, e = unknown("W"), unknown("e")
    with given(W >= 0, e == 1 - W):
        return show(e <= 1)


@theorem
def W_below_Ch_gives_the_lower_bound():
    """Under W <= C*h and e == 1 - W:  1 - C*h <= e.

    Put e = 1 - W in W <= C h: 1 - e <= C h, which is 1 - C h <= e.  This is the step's lower
    inequality, the consequence of W <= C h.
    """
    W, e, C, h = unknown("W"), unknown("e"), unknown("C"), unknown("h")
    with given(C * h >= W, e == 1 - W):
        return show(1 - C * h <= e)


@theorem
def g0915():
    """Under W == 1 - e, 0 <= W, W <= C*h, C > 0, h >= 0, e >= 0:  1 - C*h <= e <= 1.

    The conclusion is the pair of bounds.  From e = 1 - W and W >= 0, e <= 1.  From e = 1 - W
    and W <= C h, 1 - C h <= e.  Together they are 1 - C h <= e <= 1, the exact conclusion of
    g0915 (ledger row H71-E09).  The hypotheses e >= 0, C > 0 and h >= 0 are carried but not
    needed for either bound.
    """
    W, e, C, h = unknown("W"), unknown("e"), unknown("C"), unknown("h")
    with given(1 - e == W, W >= 0, C * h >= W, C > 0, h >= 0, e >= 0):
        return show(1 - C * h <= e) and show(e <= 1)
