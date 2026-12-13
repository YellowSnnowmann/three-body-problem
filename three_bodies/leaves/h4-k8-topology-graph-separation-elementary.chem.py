"""Scalar order checks for leaf
h4-k8-topology-graph-separation-elementary (k8 topology, round 4).

The markdown proves, from the definitions of a topological space, continuity,
connectedness, the order completeness of R and the quotient description of
S^1 = R/Z, that for a continuous c : S^1 -> R the graph C = {T = c(lambda)}
separates the cylinder Z = S^1 x R into exactly the two components
U+ = {T > c(lambda)} and U- = {T < c(lambda)}, that the high half-cylinder
{T > max c} lies in U+ while the low half-cylinder {T < min c} lies in U-, and
(the sign-crossing form) that a connected piece touching both sides must touch
the graph C.

chemlean cannot state continuity, connectedness, openness or a homeomorphism,
so the topology is words in the markdown, not a program claim.  What is checked
here is the real-order algebra the proof uses:

  * the two inverse identities of Psi (the homeomorphism step, section 6 (1));
  * the trichotomy sending the three pieces C, U+, U- to the three levels
    0, (0, inf), (-inf, 0) (section 6 (2));
  * the two end inequalities {T > max c} in U+, {T < min c} in U- (section
    6 (7));
  * the two "half-line above/below the graph is convex" steps of the
    over-the-top path joining two points of one side (section 6 (5));
  * the segment-convexity used by that path: a level on the segment between two
    levels above the graph is again above it, and likewise below it;
  * the subadditivity |a + b| <= |a| + |b| of the absolute value, which is the
    arithmetic inside the eps-delta step of the continuity toolkit (Lemma A(4));
  * the split of an eps-tolerance into two halves.

No sorries.

Joins made by reading, checked by no program here: none.  The one unproved
input of the markdown is order completeness of R and the ordered-field
structure of R it sits in (its F0 and F1), the defining property of the real
line, not a paper.
"""

from chemlean import *


@theorem
def the_shift_by_c_is_inverted_by_the_shift_back():
    """Psi(j) = j - c and Phi(s) = s + c compose to the identity, both ways."""
    j, c = unknown("j"), unknown("c")
    return show((j - c) + c == j) and show((j + c) - c == j)


@theorem
def psi_sends_the_sides_to_the_half_lines():
    """j > c iff j - c > 0, j < c iff j - c < 0, j = c iff j - c = 0."""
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
    """j > M and M >= c give j > c: {j > M} lies in U+ and misses C."""
    j, m, c = unknown("j"), unknown("M"), unknown("c")
    with given(j > m, m >= c):
        return show(j > c)


@theorem
def a_level_below_the_minimum_of_c_lies_in_the_lower_side():
    """j < m and m <= c give j < c: {j < m} lies in U-."""
    j, m, c = unknown("j"), unknown("m"), unknown("c")
    with given(j < m, m <= c):
        return show(j < c)


@theorem
def a_raised_level_above_the_graph_stays_above():
    """j > c and jp >= j give jp > c: the upward leg stays in U+ (over the top)."""
    j, jp, c = unknown("j"), unknown("jp"), unknown("c")
    with given(j > c, jp >= j):
        return show(jp > c)


@theorem
def a_lowered_level_below_the_graph_stays_below():
    """j < c and jm <= j give jm < c: the downward leg stays in U-."""
    j, jm, c = unknown("j"), unknown("jm"), unknown("c")
    with given(j < c, jm <= j):
        return show(jm < c)


@theorem
def a_segment_between_two_levels_above_the_graph_stays_above():
    """0 <= t <= 1, T >= c and H >= T give (1 - t) T + t H >= c.

    This is the convexity of the half-line {j > c}: every point of the segment
    joining (T) to a higher level (H) is above c.  It covers the first and the
    third leg of the over-the-top path in section 6 (5)."""
    t = unknown("t", above=0)
    T, H, c = unknown("T"), unknown("H"), unknown("c")
    with given(t <= 1, c <= T, H >= T):
        return show((1 - t) * T + t * H >= c)


@theorem
def a_segment_between_two_levels_below_the_graph_stays_below():
    """0 <= t <= 1, T <= c and H <= T give (1 - t) T + t H <= c.

    The mirror of the previous theorem, for the lowered path joining two points
    of U- (section 6 (5), the U- case)."""
    t = unknown("t", above=0)
    T, H, c = unknown("T"), unknown("H"), unknown("c")
    with given(t <= 1, c >= T, H <= T):
        return show((1 - t) * T + t * H <= c)


@theorem
def the_size_of_a_sum_is_at_most_the_sum_of_the_sizes():
    """|a + b| <= |a| + |b|: the arithmetic inside the eps-delta step of Lemma A(4)."""
    a, b = unknown("a"), unknown("b")
    if a >= 0:
        if b >= 0:
            return show(abs(a + b) == abs(a) + abs(b))
        return show(abs(a + b) <= abs(a) + abs(b))
    if b >= 0:
        return show(abs(a + b) <= abs(a) + abs(b))
    return show(abs(a + b) <= abs(a) + abs(b))


@theorem
def halves_below_the_tolerance_add_below_it():
    """d1 < e/2 and d2 < e/2 with e > 0 give d1 + d2 < e (Lemma A(4))."""
    e, d1, d2 = unknown("e", above=0), unknown("d1", above=0), unknown("d2", above=0)
    with given(d1 < e / 2, d2 < e / 2):
        return show(d1 + d2 < e)
