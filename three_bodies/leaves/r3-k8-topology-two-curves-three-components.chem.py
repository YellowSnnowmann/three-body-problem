"""Leaf r3-k8-topology-two-curves-three-components: the counting steps.

Joins by reading, not checked here (listed in the .md file): the Jordan curve
theorem on S^2 with both sides having the curve as frontier, and the 0/inf
separation by one essential curve (r3-k8-topology-essential-jordan-separates-
cylinder, steps 1 to 7); the reduced Mayer-Vietoris sequence; H_1(S^2) = 0;
H~_0 of an open subset of S^2 is free of rank (number of components) - 1.
The point-set steps are in words in the .md. Checked here: only the counting.
"""

from chemlean import *


@theorem
def mayer_vietoris_rank_gives_three_components():
    """0 -> H~_0(S\\K) -> H~_0(S\\g) + H~_0(S\\d) -> 0 is exact; each summand has rank 1 (two components each). So c - 1 = 1 + 1 and c = 3."""
    c = unknown("c")
    with given(c - 1 == 1 + 1):
        return show(c == 3)


@theorem
def alexander_duality_rank_gives_three_components():
    """Alternative route: rank H~_0(S^2 \\ K) = rank H^1(K) = 1 + 1 for two circles, so c - 1 = 2 and c = 3."""
    c = unknown("c")
    with given(c - 1 == 2):
        return show(c == 3)


@theorem
def the_third_component_is_what_is_left():
    """Components: 3 in all, Q and Q' found by hand, so exactly 3 - 2 = 1 remain, and that one is M."""
    k = unknown("k")
    with given(k == 3 - 2):
        return show(k == 1)


@theorem
def jordan_curve_with_frontier_and_end_separation():
    """For a Jordan curve of non-zero degree in A: S^2 minus it has two components, each with frontier the curve, and 0 and inf lie in different ones."""
    return sorry("single-curve leaf r3-k8-topology-essential-jordan-separates-cylinder, steps 1 to 7 (Hatcher 2B.1 quoted there, not read here)")


@theorem
def mayer_vietoris_and_h0_of_open_sets():
    """Reduced Mayer-Vietoris for open U, V of S^2 with U n V non-empty and U u V = S^2; H_1(S^2) = H~_0(S^2) = 0; H~_0 of an open set is free of rank (components - 1)."""
    return sorry("Hatcher ch. 2 (MV, p. 149-150), quoted, not read; .md step 3")
