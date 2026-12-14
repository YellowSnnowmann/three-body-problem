"""Micro-obligation g3911 for consumer Q-M07 (the O1 return-to-section size bound).

Canonical micro-obligation g3911, serving consumer Q-M07 of the Q split (a child of parent D
in LEAF_B.md, listed in m1-extract-q.md as the row "a_return_to_the_section_bounds_the_size").
Exact hypotheses: S <= R_k + a; R_k == S1; a > 0.
Exact conclusion: S <= S1 + a.
Single step: substitute R_k == S1 into S <= R_k + a.

Read the conclusion as the row it serves.  At a return of the far body to the section
R_k = S1, the size S is at most S1 + a.  The row is the pointwise order step that later feeds
liminf S <= S1 + a; this file proves only that scalar step and makes no limit claim.

What this program checks, exactly, under the stated assumptions:
  * `g3911`: under S <= R_k + a, R_k == S1 and a > 0,  S <= S1 + a.
    The equality R_k == S1 replaces R_k in the inequality with S1.
  * `the_substitution_of_R_k_is_the_single_step`: with only R_k == S1 assumed,
    R_k + a == S1 + a.  This records that the step is exactly the substitution of S1 for
    R_k inside the right-hand side R_k + a.

What this program does NOT claim:
  * It does not prove that a return to the section happens, nor that liminf S <= S1 + a.
    Those are the limit joins of Q and are dropped, not hidden here.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.  Every quantity is a real unknown.

Joins by reading: none beyond the statement of the micro-obligation.
"""

from chemlean import *

# The exact antecedents as domains: nothing is assumed about the signs of S, R_k or S1, and
# `a > 0` is carried because it is one of the three antecedents of the micro-implication.
# It is not needed by the substitution; carrying it keeps the antecedents exact.
a = unknown("a", above=0)


@theorem
def the_substitution_of_R_k_is_the_single_step():
    """With only R_k == S1 assumed: R_k + a == S1 + a.

    This is the algebra of the step: substituting S1 for R_k turns the right-hand side
    R_k + a into S1 + a.
    """
    R_k = unknown("R_k")
    S1 = unknown("S1")
    with given(R_k == S1):
        return show(R_k + a == S1 + a)


@theorem
def g3911():
    """S <= R_k + a, R_k == S1, a > 0  ==>  S <= S1 + a.

    Substitute R_k == S1 into the right-hand side of S <= R_k + a.  This is the exact
    conclusion of g3911, the pointwise order step of the Q row Q-M07.
    """
    S = unknown("S")
    R_k = unknown("R_k")
    S1 = unknown("S1")
    with given(S <= R_k + a, R_k == S1, a > 0):  # noqa: SIM300 (unknown on the left)
        return show(S <= S1 + a)  # noqa: SIM300 (chemlean needs the unknown on the left)
