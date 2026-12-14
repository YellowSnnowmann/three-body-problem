"""Micro-obligation g0545 for child m2-frozen-reduces-to-M1 (consumer M2FR-01).

Canonical micro-obligation g0545, serving the child m2-frozen-reduces-to-M1 (a leaf under
parent M2 in LEAF_B.md).  Exact hypotheses: W > 0, A > 0, c < 1, G0 = A/(W(1-c)), d > G0.
Exact conclusion: d W (1-c) > A.  Single step: W(1-c) > 0 follows from W > 0 and 1-c > 0;
multiply both sides of d > G0 by W(1-c) and put G0 W(1-c) = A.

Read the conclusion as the row it serves.  Row M2FR-01 of
m1-extract-m2-frozen-reduces-to-M1.md is the one linking step the child's program does not
state: it turns the gate inequality d > G0, with G0 the threshold A/(W(1-c)), into the
denominator-free hypothesis d W (1-c) > A that its theorems
`the_gate_gives_a_floor_on_W_times_d` and
`an_open_frozen_case_needs_the_inner_mass_above_twice_the_far_mass` consume.  This file checks
only that scalar step.

What this program checks, exactly, under the stated assumptions:
  * `the_divisor_is_positive`: W > 0 and c < 1 give W(1-c) > 0.  This is the sign that
    licenses multiplying an inequality by W(1-c).
  * `g0545`: under W > 0, A > 0, c < 1, G0 = A/(W(1-c)) and d > G0, d W (1-c) > A.
    Multiply d > G0 by W(1-c) > 0 and replace G0 W(1-c) by A.
  * `an_exact_instance_satisfies_the_hypotheses_and_conclusion`: one exact rational instance,
    W = 2, A = 1, c = 1/2, G0 = 1, d = 3/2, meets every antecedent and the conclusion.

What this program does NOT claim:
  * It does not prove the child's mass classification or any geometric or dynamical fact.  It
    only supplies the scalar gate step.  The Case I diameter bound that the classification
    would feed is still the note 107 sorry, and is not used here.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.  Every unknown is a real scalar.
  * No join is made by reading.  The only antecedents are the five of the micro-implication.

Joins by reading: none beyond the statement of the micro-obligation.
"""

from fractions import Fraction as Q

from chemlean import *

# --- The sign that licenses the multiplication -------------------------------------------------


@theorem
def the_divisor_is_positive():
    """W > 0 and c < 1 give W(1-c) > 0, the sign of the multiplier in the single step."""
    W, c = unknown("W"), unknown("c")
    with given(W > 0, c < 1):
        return show(W * (1 - c) > 0)


# --- The micro-implication ---------------------------------------------------------------------


@theorem
def g0545():
    """W > 0, A > 0, c < 1, G0 = A/(W(1-c)), d > G0  ==>  d W (1-c) > A.

    Multiply both sides of d > G0 by W(1-c) > 0 and put G0 W(1-c) = A.
    """
    A, W, d, c, G0 = (unknown(name) for name in ("A", "W", "d", "c", "G0"))
    # W(1-c) is written only where its positivity is in scope, so the antecedents are split
    # across two `given` contexts and none is added.  The five together are exactly the
    # hypotheses of the micro-implication.
    with given(W > 0, A > 0, c < 1), given(A / (W * (1 - c)) == G0, d > G0):
        return show(d * W * (1 - c) > A)


# --- Non-vacuity: an exact rational instance of the hypotheses and conclusion -------------------

W0, A0, C0 = Q(2), Q(1), Q(1, 2)
G00 = A0 / (W0 * (1 - C0))  # 1
D0 = Q(3, 2)  # 3/2 > G00


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """W = 2, A = 1, c = 1/2, G0 = 1, d = 3/2: the hypotheses hold and d W (1-c) = 3/2 > 1 = A."""
    return (
        W0 > 0
        and A0 > 0
        and C0 < 1
        and G00 == A0 / (W0 * (1 - C0))
        and D0 > G00
        and D0 * W0 * (1 - C0) > A0
    )


@main
def show_it():
    print("g0545 checked")
