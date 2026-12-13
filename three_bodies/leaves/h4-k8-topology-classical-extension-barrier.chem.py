"""Scalar checks for h4-k8-topology-classical-extension-barrier.

The topology (the radial-collar extension, graph separation, the barrier and
the side preservation) is proved by hand in the .md file. chemlean cannot
state continuity, connectedness, open maps or homeomorphism, so those steps
are words there and are not program `sorry`: they are either proved from the
definitions (the barrier, in h4-k8-topology-elementary-graph-separation) or
are the quoted classical theorems the lemma takes as inputs (Jordan,
Schoenflies, invariance of domain), which are hypotheses of the lemma, not
facts this program tries to prove.

What is checked here is only the real-number algebra the argument uses: that
the invariant circle lies in the band; that the extension agrees with the band
map on it; the two side-selection tests (the h5 edge test with the step bound
S, and the end-preservation test at a high level that needs no S); the sharp
condition s < 13/10 for the edge test; the graph-location constants once
|j - 7/2| <= 3/20; the h5 shadow endpoint margins; and the inversion that
swaps the two ends. There are no sorries.
"""

from chemlean import *


@theorem
def the_invariant_circle_lies_in_the_band():
    """33/10 < c < 37/10 places the circle inside B = [2,5] x S^1."""
    c = unknown("c")
    with given(c > 33 / 10, c < 37 / 10):
        return show(c > 2) and show(c < 5)


@theorem
def the_extension_agrees_with_the_band_map_on_the_circle():
    """F~ = F on B, and C in B: a point with 33/10 < j < 37/10 is in B."""
    c = unknown("c")
    with given(c > 33 / 10, c < 37 / 10):
        return show(c >= 2) and show(c <= 5)


@theorem
def the_edge_test_with_the_step_bound_s_places_both_edge_circles():
    """With |j(Fx) - j(x)| <= s: j = 5 maps above c and j = 2 maps below c,
    for every c in (33/10, 37/10), as soon as s < 13/10."""
    s, c = unknown("s"), unknown("c")
    with given(s < 13 / 10, c < 37 / 10):
        top = show(5 - s > c)
    with given(s < 13 / 10, c > 33 / 10):
        bottom = show(2 + s < c)
    return top and bottom


@theorem
def the_sharp_edge_condition_is_thirteen_tenths():
    """The edge test is sharp: 5 - 13/10 = 37/10 and 2 + 13/10 = 33/10."""
    return show(5 - 13 / 10 == 37 / 10) and show(2 + 13 / 10 == 33 / 10)


@theorem
def a_high_level_test_needs_no_step_bound():
    """End preservation selects the side with no s: j > 37/10 > c gives j > c."""
    j, c = unknown("j"), unknown("c")
    with given(j > 37 / 10, c < 37 / 10):
        return show(j > c)


@theorem
def the_graph_location_constants_are_inside_the_strip():
    """|j - 7/2| <= 3/20 gives 3.3 < j < 3.7: 67/20 > 33/10 and 73/20 < 37/10."""
    return show(7 / 2 - 3 / 20 > 33 / 10) and show(7 / 2 + 3 / 20 < 37 / 10)


@theorem
def the_shadow_endpoints_are_on_opposite_sides():
    """g_0 has j >= 39/10 > 37/10 (in U+); g_n has j <= 31/10 < 33/10 (in U-)."""
    return show(4 - 1 / 10 > 37 / 10) and show(3 + 1 / 10 < 33 / 10)


@theorem
def the_shadow_error_is_below_the_side_margin():
    """A base error delta < 1/10 leaves g_0 above 3.7 and g_n below 3.3."""
    d = unknown("d", above=0)
    with given(d < 1 / 10):
        return show(4 - d > 37 / 10) and show(3 + d < 33 / 10)


@theorem
def inversion_swaps_the_two_ends():
    """w -> 1/w sends j -> -j: a point with j < -5 has -j > 5, so the ends swap."""
    j = unknown("j")
    with given(j < -5):
        return show(-j > 5)
