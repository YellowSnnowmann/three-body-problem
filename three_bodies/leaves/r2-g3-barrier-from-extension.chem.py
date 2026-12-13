"""Leaf r2-g3-barrier-from-extension: the scalar steps.

Joins by reading, not checked here (listed in the .md file): the step bound S
on the two boundary circles, the graph circle C and G~(C) = C, G~ a continuous
bijection of the cylinder. Topology is `sorry`, proved in words in the .md.
Checked here: only the inequalities that place the two test circles on the
two sides of C.
"""

from chemlean import *


@theorem
def the_top_circle_after_one_step_is_above_the_circle():
    """c < 3.7, 0 <= s < 1/8 and j >= 5 - s give j > c."""
    c, s, j = unknown("c"), unknown("s"), unknown("j")
    with given(c < 37 / 10, s >= 0, s < 1 / 8, j >= 5 - s):
        return show(j > c)


@theorem
def the_bottom_circle_after_one_step_is_below_the_circle():
    """c > 3.3, 0 <= s < 1/8 and j <= 2 + s give j < c."""
    c, s, j = unknown("c"), unknown("s"), unknown("j")
    with given(c > 33 / 10, s >= 0, s < 1 / 8, j <= 2 + s):
        return show(j < c)


@theorem
def the_step_bound_needed_is_just_below_thirteen_tenths():
    """The tests need s < min(5 - c, c - 2). On 3.3 < c < 3.7 this is implied by s <= 6/5 (the sharp bound is s < 13/10)."""
    c, s = unknown("c"), unknown("s")
    with given(c > 33 / 10, c < 37 / 10, s >= 0, s <= 6 / 5):
        return show(5 - s > c) and show(2 + s < c)


@theorem
def the_two_inclusions_are_equalities_given_surjectivity():
    """Only the bookkeeping: the three images sit in the three pieces, so a point of U+ is hit by U+."""
    return sorry("set bookkeeping on a partition A = U+ u C u U-; proved in words in the .md, section 3 step 4")


@theorem
def the_image_of_a_connected_set_missing_the_circle_lies_on_one_side():
    """G~ continuous, G~(U+) connected, G~(U+) inside A minus C = U+ u U- (open disjoint)."""
    return sorry("connectedness of a continuous image and of the two sides of a graph circle; proved in words in the .md, section 3 steps 2 and 3")
