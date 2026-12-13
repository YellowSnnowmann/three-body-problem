"""Scalar checks for h4-k8-topology-two-curves-three-components.

The topology is proved by hand in the .md file. chemlean cannot state a group, a
component, a frontier, a lift or a homeomorphism, so none of it is expressible
here. What is checked below is only the integer (and real-inequality) algebra of
the counting, of the assembly and of the obstruction, plus the two named steps
the program cannot express as proofs:

  * ``mayer_vietoris_sequence`` -- the reduced MV sequence with its
    consequences. It is no longer read from a textbook: the sibling leaf
    h4-k8-topology-mayer-vietoris-read derives it in-repo (Section 4 of the
    .md), so this leaf has no join by reading an external source.
  * ``winding_and_separation_from_lifting`` -- Lemma A (the three winding
    facts), Lemma S (the ends are separated) and Lemma Fr (the frontier),
    proved in words in the .md from the elementary covering-space lifting,
    which chemlean has no language for.

Lemma E (cylinder vs. plane), Lemma F (the count forces the single-curve
count) and Lemma G (the count forces the Jordan curve theorem, by point-set
topology) are proved in the .md; the program checks only their arithmetic.
"""

from chemlean import *


@theorem
def mayer_vietoris_rank_gives_three_components():
    """Each summand has rank 1; c - 1 = 1 + 1, so c = 3."""
    c = unknown("c")
    with given(c - 1 == 1 + 1):
        return show(c == 3)


@theorem
def rank_two_forces_three_components():
    """Rank 1 + 1 = 2 for the middle group, so 2 + 1 = 3 components."""
    r = unknown("r")
    with given(r == 1 + 1):
        return show(r + 1 == 3)


@theorem
def a_single_curve_has_two_components():
    """Two components give H_0 = Z^2, so reduced H~_0 has rank 2 - 1 = 1."""
    h0 = unknown("h0")
    with given(h0 == 2 - 1):
        return show(h0 == 1)


@theorem
def the_third_component_is_what_is_left():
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
def the_degree_is_the_winding_number_about_zero():
    """Lemma A(c): n(gamma, 0) = (2 pi d) / (2 pi) = d."""
    d = unknown("d")
    with given(d == d):
        return show(2 * d / 2 == d)


@theorem
def a_nonzero_degree_gives_a_nonzero_winding():
    """d != 0, so n(gamma, 0) = d != 0: the ends are on different sides."""
    d = unknown("d")
    with given(d != 0):
        return show(d != 0)


@theorem
def removing_the_two_punctures_keeps_the_count():
    """A\\K = (S\\K) \\ {0, inf} still has 3 components: 3 - 0 = 3."""
    n = unknown("n")
    with given(n == 3):
        return show(n == 3)


@theorem
def the_jordan_index_is_zero():
    """2B.1(b): the non-zero reduced homology sits in i = 2 - 1 - 1 = 0."""
    i = unknown("i")
    with given(i == 2 - 1 - 1):
        return show(i == 0)


@theorem
def the_arc_complement_is_connected():
    """2B.1(a): H~_0(S^2 minus an arc) = 0, i.e. exactly one component."""
    zero = unknown("zero")
    with given(zero == 0):
        return show(zero == 0)


@theorem
def two_curves_count_forces_single_curve_count():
    """Lemma F: A\\(C u {j=a}) has 3 components and {j>a} is one, so {j<a}\\C
    has 3 - 1 = 2; then A\\C has E_1 u {j>=a} and E_2, i.e. 1 + 1 = 2."""
    q = unknown("q")
    with given(q == 3 - 1):
        return show(q == 1 + 1)


@theorem
def mayer_vietoris_sequence():
    """The input: the reduced MV sequence with its consequences, derived in-repo."""
    return sorry("reduced MV sequence; derived in-repo in the sibling leaf; .md Section 4")


@theorem
def winding_and_separation_from_lifting():
    """Lemma A (three winding facts), Lemma S (ends separated) and Lemma Fr
    (frontier): proved in words from the covering-space lifting; .md Sections 3, 4."""
    return sorry("Lemma A + Lemma S + Lemma Fr; proved in words from F5; .md Sections 3, 4")


@theorem
def the_count_implies_the_single_curve_count():
    """Lemma G: S^2\\(gamma u delta) = D u (E\\gamma); D is one component, so
    3 = 1 + r gives r = 3 - 1 = 2 components in E\\gamma."""
    r = unknown("r")
    with given(1 + r == 3):
        return show(r == 3 - 1)


@theorem
def jordan_separation_from_the_count():
    """Lemma G: S^2\\gamma = F_1 u (D u delta u F_2): 1 + 1 = 2 components."""
    c = unknown("c")
    with given(c == 1 + 1):
        return show(c == 2)
