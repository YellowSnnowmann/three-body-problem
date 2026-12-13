"""Leaf h4-k8-topology-read-jordan-winding-essential-separation: scalar steps.

Joins by reading (listed in the .md file, all proved or read there): the three
winding-number facts (proved in the .md from the covering-space lifting theorems,
Hatcher 1.30/1.34); the Jordan curve theorem on S^2 (Hatcher Prop 2B.1(b),
proof read); and the connectedness of the complement of an arc in S^2
(Hatcher Prop 2B.1(a), proof read). chemlean cannot state continuity,
connectedness, degree or homology, so the topology is `sorry` here and lives in
the words of the .md. Checked here: only the arithmetic of the degree and of the
two end halflines.
"""

from chemlean import *


@theorem
def the_argument_change_normalises_to_the_degree():
    """The lifted lambda changes by d over a turn, so n(gamma,0) = (2pi d)/(2pi) = d."""
    d = unknown("d")
    return show((2 * d) / 2 == d)


@theorem
def a_degree_of_plus_or_minus_one_is_not_zero():
    """d*d = 1 gives d*d > 0, so d is not 0. The lemma uses only d != 0 (weaker than d = +-1)."""
    d = unknown("d")
    with given(d * d == 1):
        return show(d * d > 0)


@theorem
def a_zero_degree_would_vanish_in_the_winding_number():
    """If d = 0 then 2*d = 0, so n(gamma,0) would be 0, contradicting n(gamma,0) != 0."""
    d = unknown("d")
    with given(d == 0):
        return show(2 * d == 0)


@theorem
def the_two_end_halflines_are_disjoint():
    """With J0 <= J1, j > J1 and j < J0 place the two ends on opposite sides of C."""
    j_hi, j_lo, J1, J0 = unknown("j_hi"), unknown("j_lo"), unknown("J1"), unknown("J0")
    with given(j_hi > J1, J0 <= J1, j_lo < J0):
        return show(j_lo < j_hi)


@theorem
def winding_number_facts():
    """n(gamma,w) is locally constant, is 0 far out, and is the lifted change of argument."""
    return sorry(
        "elementary covering/lifting argument for the winding number; proved in "
        "the .md (Lemma A), not expressible in chemlean; used in steps 3 and 4"
    )


@theorem
def jordan_curve_theorem_on_the_sphere():
    """An embedded circle in S^2 has exactly two complementary components."""
    return sorry(
        "Hatcher Prop 2B.1(b), n = 2, k = 1; proof read for this leaf, not "
        "reproduced; restated in the .md (Lemma B/C1); used in step 2"
    )


@theorem
def complement_of_an_arc_in_the_sphere_is_connected():
    """For an embedded closed arc E in S^2, S^2 \\ E is connected."""
    return sorry(
        "Hatcher Prop 2B.1(a), k = 1, i = 0; proof read for this leaf, not "
        "reproduced; restated in the .md (Lemma B/C2); used in step 7b"
    )
