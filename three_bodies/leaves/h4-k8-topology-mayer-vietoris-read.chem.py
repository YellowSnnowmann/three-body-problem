"""Scalar checks for h4-k8-topology-mayer-vietoris-read.

The topology is proved in the .md file: the small-chains lemma (Hatcher
Proposition 2.21, reproduced in full), the reduced Mayer-Vietoris sequence
derived from it, the sphere facts H~_1(S^2) = 0 and H~_0(S^2) = 0, the
single-curve separation H~_0(S^2 \\ gamma) = Z (Proposition J, a two-arc
Mayer-Vietoris argument), and the count that S^2 minus two disjoint embedded
circles has exactly three components. chemlean cannot state a group, a
component, a functor, continuity or compactness, so none of that is
expressible here and there is no program `sorry` for it (as in the sibling
leaves h4-k8-topology-sphere-jordan-read and h4-k8-topology-elementary-graph-
separation).

What is checked below is only the scalar/real arithmetic the proof uses: the
index n - k - 1 of the nonzero reduced homology, the arc case k = 1 reducing
to the point case k - 1 = 0, the collapse of the Mayer-Vietoris tail to
0 -> H~_0(S^2 \\ K) -> Z + Z -> 0, the component counts c - 1 = 1 => c = 2
(single curve) and c - 1 = 2 => c = 3 (two curves), the third component
3 - 2 = 1, the punctured plane giving rank 2 - 1 = 1, the barycentric-
subdivision diameter ratio d/(d+1) < 1 (and its square), the cone-formula
cancellation, and the positivity/monotonicity of the bisection lengths.
There are no sorries.
"""

from chemlean import *


@theorem
def the_jordan_curve_case_has_index_zero():
    """n = 2, k = 1: the nonzero reduced homology of the complement sits in degree n - k - 1 = 0."""
    n, k = unknown("n"), unknown("k")
    with given(n == 2, k == 1):
        return show(n - k - 1 == 0)


@theorem
def the_arc_case_reduces_to_the_point_case():
    """Proposition A at k = 1 rests on its k - 1 = 0 base case."""
    k = unknown("k")
    with given(k == 1):
        return show(k - 1 == 0)


@theorem
def vanishing_sphere_terms_make_the_map_an_isomorphism():
    """H~_1(S^2) = 0 and H~_0(S^2) = 0 collapse the tail to 0 -> H~_0(S^2\\K) -> Z + Z -> 0."""
    a, b = unknown("a"), unknown("b")
    with given(a == b, b == 1 + 1):
        return show(a == 2)


@theorem
def each_single_curve_complement_has_rank_one():
    """Two path components give H_0 = Z^2, so the reduced H~_0 has rank 2 - 1 = 1."""
    c = unknown("c")
    with given(c == 2):
        return show(c - 1 == 1)


@theorem
def the_two_summands_add_to_rank_two():
    """H~_0(S^2 \\ gamma) + H~_0(S^2 \\ delta) = Z + Z has rank 1 + 1 = 2."""
    s = unknown("s")
    with given(s == 1 + 1):
        return show(s == 2)


@theorem
def rank_two_forces_three_components():
    """For a non-empty locally path-connected X, rank H~_0(X) = (number of components) - 1."""
    c = unknown("c")
    with given(c - 1 == 2):
        return show(c == 3)


@theorem
def the_third_component_is_what_remains():
    """Two components are found by hand among the three; the third is 3 - 2 = 1."""
    return show(3 - 2 == 1)


@theorem
def the_punctured_plane_leaves_one_loop():
    """R^2 - {0} cut by the two slit planes has H~_0 of the two half-planes = Z, rank 2 - 1 = 1."""
    r = unknown("r")
    with given(r == 2 - 1):
        return show(r == 1)


@theorem
def the_subdivision_ratio_is_below_one():
    """d/(d+1) < 1 for every d >= 0: the barycentric-subdivision diameter ratio."""
    d = unknown("d")
    with given(d >= 0):
        return show(d / (d + 1) < 1)


@theorem
def the_subdivision_ratio_powers_shrink():
    """(d/(d+1))^2 < 1, so iterating the subdivision shrinks the diameter."""
    d = unknown("d")
    with given(d >= 0):
        return show((d / (d + 1)) ** 2 < 1)


@theorem
def the_cone_formula_cancels():
    """The cone-formula pattern partial o cone + cone o partial = id: x - (x - 0) = 0."""
    x = unknown("x")
    return show(x - 0 == x) and show(x - (x - 0) == 0)


@theorem
def the_bisection_lengths_are_positive_and_decreasing():
    """The nesting lengths 2^-(m-1) are positive and strictly decreasing."""
    return show(1 / 2 > 0) and show(1 / 4 > 0) and show(1 / 8 < 1 / 4)
