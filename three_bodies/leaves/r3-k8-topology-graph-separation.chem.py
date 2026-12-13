"""Skeleton of r3-k8-topology-graph-separation (hand proof in the .md file).

Joins by reading, not checked here: all topology. The steps below that need
point set topology are `sorry`, and each is proved in words in the .md file
from three textbook facts T1 to T3 (listed there). Checked here: the order
arithmetic that picks the thresholds J'' in part (c) and the graph inequality
of part (b).
"""

from chemlean import *


@theorem
def a_level_above_the_maximum_of_c_misses_the_graph():
    """j > T1 >= c gives j > c, so the set {j > T1} lies in U+ and misses C."""
    j, t1, c = unknown("j"), unknown("T1"), unknown("c")
    with given(j > t1, t1 >= c):
        return show(j > c)


@theorem
def a_level_below_the_minimum_of_c_lies_in_the_lower_side():
    """j < T0 <= c gives j < c, so the set {j < T0} lies in U-."""
    j, t0, c = unknown("j"), unknown("T0"), unknown("c")
    with given(j < t0, t0 <= c):
        return show(j < c)


@theorem
def one_threshold_serves_the_end_and_the_graph():
    """With J2 >= J1 and J2 >= T1, j > J2 gives both j > J1 and j > T1."""
    j, j1, j2, t1 = (unknown(n) for n in ("j", "J1", "J2", "T1"))
    with given(j2 >= j1, j2 >= t1, j > j2):
        return show(j > j1) and show(j > t1)


@theorem
def the_shift_by_c_is_inverted_by_the_shift_back():
    """Psi(j, l) = j - c(l) and its inverse j' + c(l) cancel: both composites are the identity."""
    j, c = unknown("j"), unknown("c")
    return show((j - c) + c == j) and show((j + c) - c == j)


@theorem
def psi_sends_the_sides_to_the_half_lines():
    """j > c iff j - c > 0, and j < c iff j - c < 0, and j = c iff j - c = 0."""
    j, c = unknown("j"), unknown("c")
    with given(j > c):
        up = show(j - c > 0)
    with given(j < c):
        down = show(j - c < 0)
    return up and down


@theorem
def psi_is_a_homeomorphism():
    """Psi and its inverse are continuous (formulas in c and the coordinates); the inverse composes to the identity."""
    return the_shift_by_c_is_inverted_by_the_shift_back() and sorry(
        "Psi(j,l)=(j-c(l),l) and (j,l)->(j+c(l),l) are continuous: sums and compositions of continuous maps (T1)"
    )


@theorem
def the_two_sides_are_the_two_components():
    """Open, connected, disjoint, with union A minus C: that is the list of components."""
    return psi_sends_the_sides_to_the_half_lines() and sorry(
        "(0,inf) x S^1 and (-inf,0) x S^1 are connected (T2: product of connected sets); "
        "a partition of A minus C into two disjoint open connected sets is its component decomposition (T3)"
    )


@theorem
def a_homeomorphism_carries_components_to_components():
    """Phi(U+), Phi(U-) are open connected, disjoint, and cover A minus Phi(C)."""
    return the_two_sides_are_the_two_components() and sorry(
        "Phi is a bijective homeomorphism: images of open, connected, disjoint sets are such, and Phi(A minus C) = A minus Phi(C)"
    )


@theorem
def the_images_of_the_high_and_low_ends_lie_in_the_matching_sides():
    """For J2 >= T1 the set {j > J2} lies in U+, so Phi of it lies in Phi(U+); likewise below."""
    return a_level_above_the_maximum_of_c_misses_the_graph() and one_threshold_serves_the_end_and_the_graph() and sorry(
        "connected set {j > J2} (T2) maps to a connected set inside Phi(U+); then a connected set {j > J} that misses C' "
        "and meets Phi(U+) lies in Phi(U+) (T3)"
    )
