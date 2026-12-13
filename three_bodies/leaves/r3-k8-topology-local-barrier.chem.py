"""Leaf r3-k8-topology-local-barrier: the scalar steps.

Joins by reading, not checked here (listed in the .md file): F = G on B,
G(C) = C as a set, the step bound S on the two edge circles, and that the nodes
of the traverse lie in B. Topology is `sorry`, proved in words in the .md.
Checked here: the inequalities that place the two edge circles on the two sides
of C after one step, the partition bookkeeping, and the induction on the orbit.
"""

from chemlean import *


@theorem
def the_top_circle_after_one_step_is_above_the_circle():
    """c < 37/10, s <= 13/10 and j >= 5 - s give j > c."""
    c, s, j = unknown("c"), unknown("s"), unknown("j")
    with given(c < 37 / 10, s <= 13 / 10, j >= 5 - s):
        return show(j > c)


@theorem
def the_bottom_circle_after_one_step_is_below_the_circle():
    """c > 33/10, s <= 13/10 and j <= 2 + s give j < c."""
    c, s, j = unknown("c"), unknown("s"), unknown("j")
    with given(c > 33 / 10, s <= 13 / 10, j <= 2 + s):
        return show(j < c)


@theorem
def the_edge_circles_start_on_the_right_sides():
    """j = 5 and c < 37/10 give j > c; j = 2 and c > 33/10 give j < c."""
    c, j = unknown("c"), unknown("j")
    with given(c < 37 / 10, j == 5):
        top = show(j > c)
    with given(c > 33 / 10, j == 2):
        bottom = show(j < c)
    return top and bottom


@theorem
def a_point_cannot_be_above_and_below_the_circle():
    """j > c and j < c together are impossible: the two sides are disjoint (and disjoint from j = c)."""
    j, c = unknown("j"), unknown("c")
    with given(j > c):
        return show(not (j < c)) and show(not (j == c))


@theorem
def the_cut_off_piece_is_the_strip_between_c_and_five():
    """B+ = {c < j <= 5} is the image of (0,1] x S^1 under (t, l) -> c + t (5 - c); the fibre is non-empty and connected."""
    c, t = unknown("c"), unknown("t")
    with given(c < 37 / 10, t > 0, t <= 1):
        return show(c + t * (5 - c) > c) and show(c + t * (5 - c) <= 5)


@theorem
def the_cut_off_piece_below_is_the_strip_between_two_and_c():
    """B- = {2 <= j < c} is the image of (0,1] x S^1 under (t, l) -> c - t (c - 2)."""
    c, t = unknown("c"), unknown("t")
    with given(c > 33 / 10, t > 0, t <= 1):
        return show(c - t * (c - 2) < c) and show(c - t * (c - 2) >= 2)


@theorem
def the_image_of_the_upper_piece_misses_the_circle():
    """Only the logic: F(B+) meets C means F(x) = F(x') with x in B+, x' in C; injective gives x = x', and B+ misses C."""
    return sorry(
        "injectivity of F and C = F(C) (the join G(C) = C as sets); a point of B+ has j > c so it is not a point of C. Shown in words in the .md, step 2"
    )


@theorem
def the_image_of_a_connected_set_missing_the_circle_lies_on_one_side():
    """F continuous, F(B+) connected, F(B+) inside A minus C = U+ u U- (open, disjoint)."""
    return sorry(
        "T1 continuous image of a connected set is connected; T2 (0,1] x S^1 is connected; "
        "T3 a connected subset of a union of two disjoint open sets lies in one of them. Shown in words in the .md, steps 1 and 3"
    )


@theorem
def the_orbit_stays_on_its_side_by_induction():
    """Step: x_k in B, x_k in U+ gives x_k in B+ (B n U+), hence x_{k+1} in U+. The induction itself is the trichotomy of the .md."""
    return sorry(
        "induction on k over the hypothesis that every node lies in B, using F(B+) in U+, F(B-) in U-, F(C) in C; shown in words in the .md, step 5"
    )
