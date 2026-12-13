"""Scalar checks for h4-k8-topology-elementary-graph-separation.

The topology (T1 to T3, and parts (a) to (d)) is proved by hand in the .md
file; chemlean cannot state connectedness or continuity, so it is words there
and not a program `sorry`. What is checked here is only the real-number
algebra the proof uses: the two inverse identities of Psi, the trichotomy that
puts the two sides into the two halflines, the two end inequalities, and the
one-threshold inequality of part (c). There are no sorries.
"""

from chemlean import *


@theorem
def the_shift_by_c_is_inverted_by_the_shift_back():
    """Psi(j) = j - c and its inverse j' + c compose to the identity, both ways."""
    j, c = unknown("j"), unknown("c")
    return show((j - c) + c == j) and show((j + c) - c == j)


@theorem
def psi_sends_the_sides_to_the_half_lines():
    """j > c iff j - c > 0 and j < c iff j - c < 0 and j = c iff j - c = 0."""
    j, c = unknown("j"), unknown("c")
    with given(j > c):
        up = show(j - c > 0)
    with given(j < c):
        down = show(j - c < 0)
    with given(j == c):
        zero = show(j - c == 0)
    return up and down and zero


@theorem
def a_level_above_the_maximum_of_c_misses_the_graph():
    """j > M >= c gives j > c: the high half-cylinder {j > M} lies in U+ and misses C."""
    j, m, c = unknown("j"), unknown("M"), unknown("c")
    with given(j > m, m >= c):
        return show(j > c)


@theorem
def a_level_below_the_minimum_of_c_lies_in_the_lower_side():
    """j < m <= c gives j < c: the low half-cylinder {j < m} lies in U-."""
    j, m, c = unknown("j"), unknown("m"), unknown("c")
    with given(j < m, m <= c):
        return show(j < c)


@theorem
def one_threshold_serves_the_end_and_the_graph():
    """With J2 >= J1 and J2 >= M, j > J2 gives both j > J1 and j > M."""
    j, j1, j2, m = (unknown(n) for n in ("j", "J1", "J2", "M"))
    with given(j2 >= j1, j2 >= m, j > j2):
        return show(j > j1) and show(j > m)
