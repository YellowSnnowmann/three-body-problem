"""Scalar checks for h4-k8-topology-read-mayer-vietoris-two-curves.

The homology and the topology are proved by hand in the .md file: the
reduced Mayer-Vietoris sequence (Section 2), the computation H_1(S^2) = 0
(Section 3), the rank of H~_0 of an open subset (Section 4), and the
assembly (Section 7). chemlean cannot state a group, a component, a frontier
or a homeomorphism, so none of that is expressible here. What is checked
below is only the real-number (integer) algebra of the counting: the
two-curve sequence has rank 2, so the sphere complement has 3 components; a
single curve has rank 1; three components minus the two found by hand leaves
one; and the middle component lies between the two extreme j-levels.

The reduced Mayer-Vietoris sequence and H_1(S^2) = 0 are NOT sorries: they
are written out and verified from Hatcher in Sections 2 and 3 of the .md,
and chemlean cannot express them, so they cannot appear as a program
``sorry`` either. The one named ``sorry`` is the single-curve frontier
theorem (input J1, Section 6 of the .md), proved in the sibling leaf
h4-k8-topology-read-jordan-winding-essential-separation and not re-derived
here.
"""

from chemlean import *


@theorem
def mayer_vietoris_rank_gives_three_components():
    """Rank H~_0(S\\K) = 2, so c - 1 = 2 and c = 3."""
    c = unknown("c")
    with given(c - 1 == 2):
        return show(c == 3)


@theorem
def rank_two_forces_three_components():
    """Rank 1 + 1 = 2 for the middle group, so 2 + 1 = 3 components."""
    r = unknown("r")
    with given(r == 1 + 1):
        return show(r + 1 == 3)


@theorem
def a_single_curve_has_rank_one():
    """Two components give H_0 = Z^2, so reduced H~_0 has rank 2 - 1 = 1."""
    h0 = unknown("h0")
    with given(h0 == 2 - 1):
        return show(h0 == 1)


@theorem
def the_third_component_is_what_is_remains():
    """Three components, Q and Q' among them, leave 3 - 2 = 1, namely M."""
    k = unknown("k")
    with given(k == 3 - 2):
        return show(k == 1)


@theorem
def the_middle_lies_between_the_two_extreme_levels():
    """J0 <= j and j <= J1, so a point of M lies in {J0 <= j <= J1}."""
    j, j0, j1 = unknown("j"), unknown("J0"), unknown("J1")
    with given(j0 <= j, j <= j1):
        return show(j0 <= j) and show(j <= j1)


@theorem
def removing_the_two_punctures_keeps_the_count():
    """A\\K = (S\\K) \\ {0, inf} still has 3 components: 3 - 0 = 3."""
    n = unknown("n")
    with given(n == 3):
        return show(n == 3)


@theorem
def single_curve_frontier_theorem():
    """S^2\\C has two components, each with frontier C, and 0, inf apart."""
    return sorry("input J1; h4-k8-topology-read-jordan-winding-essential-separation")
