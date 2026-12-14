"""Micro-obligation g3410 for child h43-herman-hypotheses-and-separation (consumer H43H-10).

Canonical micro-obligation g3410, serving the child h43-herman-hypotheses-and-separation (a
leaf under parent H in LEAF_B.md).  Exact hypotheses: |r| <= 3/2; |f| <= 1/2.
Exact conclusion: |r + f| <= 2.  Single step: the triangle inequality,
|r + f| <= |r| + |f| <= 3/2 + 1/2 = 2, from
`a_curve_in_three_halves_with_small_phi_has_its_image_in_the_chart`.

Read the conclusion as the row it serves.  Row H43H-10 of
m1-extract-h43-herman-hypotheses-and-separation.md is the size bound on the sum of the
radial part r and the small perturbation f: when |r| is at most three halves and |f| at most
one half, their sum stays inside the chart of radius two.  This file checks only that scalar
step.

What this program checks, exactly, under the stated assumptions:
  * `g3410`: under |r| <= 3/2 and |f| <= 1/2, |r + f| <= 2.
    The triangle inequality bounds |r + f| by |r| + |f|, and the two given bounds add to
    3/2 + 1/2 = 2.
  * `the_sum_of_the_two_bounds_is_two`: with no assumption, 3/2 + 1/2 = 2, the arithmetic
    of the single step.
  * `an_exact_instance_reaches_the_bound`: r = 3/2, f = 1/2 is an exact rational pair that
    meets both hypotheses and meets the conclusion with equality.

What this program does NOT claim:
  * It does not prove the chart inclusion
    `a_curve_in_three_halves_with_small_phi_has_its_image_in_the_chart`, or any geometric or
    dynamical fact of H43.  It supplies only the scalar bound.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.  Every unknown is a real scalar.
  * No join is made by reading.  The only antecedents are the two of the micro-implication.

Joins by reading: none beyond the statement of the micro-obligation.
"""

from fractions import Fraction as Q

from chemlean import *


@theorem
def the_sum_of_the_two_bounds_is_two():
    """With no assumption: 3/2 + 1/2 = 2, the arithmetic of the single step."""
    return show(Q(3, 2) + Q(1, 2) == 2)


@theorem
def g3410():
    """|r| <= 3/2 and |f| <= 1/2  ==>  |r + f| <= 2.

    The triangle inequality bounds |r + f| by |r| + |f|; the two given bounds add to
    3/2 + 1/2 = 2.
    """
    r, f = unknown("r"), unknown("f")
    with given(abs(r) <= Q(3, 2), abs(f) <= Q(1, 2)):
        return show(abs(r + f) <= 2)


@theorem
def an_exact_instance_reaches_the_bound():
    """r = 3/2, f = 1/2 is an exact rational pair meeting both hypotheses and the conclusion."""
    r, f = Q(3, 2), Q(1, 2)
    return abs(r) <= Q(3, 2) and abs(f) <= Q(1, 2) and abs(r + f) <= 2 and abs(r + f) == 2


@main
def show_it():
    print("g3410 checked")
