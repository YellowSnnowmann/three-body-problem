"""Leaf r3-k8-topology-essential-jordan-separates-cylinder: the scalar steps.

Joins by reading, not checked here (listed in the .md file): the Jordan curve
theorem on S^2 (Hatcher, Algebraic Topology, Prop 2B.1, read), the connectedness
of the complement of an arc (Hatcher Prop 2B.1(a), read), and the three facts on
the winding number of a plane loop (not read). The topology is `sorry`, proved
in words in the .md. Checked here: only the arithmetic of the degree.
"""

from chemlean import *


@theorem
def the_degree_of_the_lambda_coordinate_is_the_winding_number_about_zero():
    """log z = j + 2 pi i lambda~ along the loop, so the change of arg z is 2 pi times the change of lambda~: (l1 - l0) is the degree d, and the winding number is (2 pi d) / (2 pi) = d."""
    d = unknown("d")
    return show((2 * d) / 2 == d)


@theorem
def a_degree_of_plus_or_minus_one_is_not_zero():
    """The only use of the degree: d*d = 1 gives d*d > 0, so d is not 0 (a zero degree would give d*d = 0)."""
    d = unknown("d")
    with given(d * d == 1):
        return show(d * d > 0)


@theorem
def winding_number_facts():
    """On C \\ gamma the winding number is locally constant, is 0 for |w| > max|gamma|, and is the lifted change of arg / 2 pi."""
    return sorry("elementary complex analysis (winding number); not read. Used in .md steps 3 and 4")


@theorem
def jordan_curve_theorem_on_the_sphere():
    """An embedded circle in S^2 has exactly two complementary components."""
    return sorry("Hatcher Prop 2B.1(b) with n = 2, k = 1, read; .md step 2")


@theorem
def complement_of_an_arc_in_the_sphere_is_connected():
    """For an embedded closed arc E in S^2, S^2 minus E is connected."""
    return sorry("Hatcher Prop 2B.1(a), k = 1, i = 0, read; .md step 7 (frontier)")
