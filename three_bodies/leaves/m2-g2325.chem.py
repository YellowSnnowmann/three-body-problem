"""Micro-obligation g2325 for consumers H4-63 (child H4) and H43H-09
(child h43-herman-hypotheses-and-separation).

Exact hypotheses: -1 <= r <= 1 and -1 <= f <= 1.
Exact conclusion: -2 <= r + f <= 2.
Single step: add the two two-sided bounds.

The lower bounds add: -1 <= r and -1 <= f give -2 <= r + f.
The upper bounds add: r <= 1 and f <= 1 give r + f <= 2.
Together these are the two sides of the conclusion.

Joins made by reading: none.  Every step is exact order arithmetic over the
reals from the four stated hypotheses.  No sorry, no float, no cited source,
no definite integral (A06), no trigonometry (A15), and no wave-integral
composition.  No other leaf is called.  Nothing but the four antecedents is
assumed, and no case is dropped.
"""

from chemlean import *


@theorem
def the_lower_bounds_add():
    """-1 <= r and -1 <= f imply -2 <= r + f.

    Adding the same direction of a non-strict inequality: if r is at least -1
    and f is at least -1, their sum is at least -2.
    """
    r = unknown("r")
    f = unknown("f")
    with given(r >= -1, f >= -1):
        return show(r + f >= -2)


@theorem
def the_upper_bounds_add():
    """r <= 1 and f <= 1 imply r + f <= 2.

    Adding the same direction of a non-strict inequality: if r is at most 1
    and f is at most 1, their sum is at most 2.
    """
    r = unknown("r")
    f = unknown("f")
    with given(r <= 1, f <= 1):
        return show(r + f <= 2)


@theorem
def g2325():
    """Exact obligation: -1 <= r <= 1 and -1 <= f <= 1 imply -2 <= r + f <= 2.

    The single step is the addition of the two two-sided bounds.  Antecedents
    are exactly the four bounds of the micro-implication; the desired
    conclusion is not among them.
    """
    r = unknown("r")
    f = unknown("f")
    with given(r >= -1, r <= 1, f >= -1, f <= 1):
        return show(r + f >= -2) and show(r + f <= 2)


@theorem
def the_hypotheses_have_a_model():
    """Non-vacuity: r = 0 and f = 0 meet all four bounds and satisfy the conclusion."""
    return (0 >= -1) and (0 <= 1) and (0 >= -1) and (0 <= 1) and (-2 <= 0 + 0 <= 2)


# --- Controls: each of the four antecedents is load bearing --------------------------------


@theorem
def dropping_the_upper_bound_on_r_breaks_the_conclusion():
    """Control: r = 2, f = 1 meet the other three bounds but not r <= 1, and r + f = 3 > 2."""
    return (2 >= -1) and (1 >= -1) and (1 <= 1) and not (2 + 1 <= 2)


@theorem
def dropping_the_lower_bound_on_r_breaks_the_conclusion():
    """Control: r = -2, f = -1 meet the other three bounds but not r >= -1, and r + f = -3 < -2."""
    return (-2 <= 1) and (-1 >= -1) and (-1 <= 1) and not (-2 + -1 >= -2)


@theorem
def dropping_the_upper_bound_on_f_breaks_the_conclusion():
    """Control: r = 1, f = 2 meet the other three bounds but not f <= 1, and r + f = 3 > 2."""
    return (1 >= -1) and (1 <= 1) and (2 >= -1) and not (1 + 2 <= 2)


@theorem
def dropping_the_lower_bound_on_f_breaks_the_conclusion():
    """Control: r = -1, f = -2 meet the other three bounds but not f >= -1, and r + f = -3 < -2."""
    return (-1 >= -1) and (-1 <= 1) and (-2 <= 1) and not (-1 + -2 >= -2)


# Prints:
#
#     r = 1, f = -1, r + f = 0
#
@main
def show_a_representative_point():
    r, f = 1, -1
    print(f"r = {r}, f = {f}, r + f = {r + f}")
