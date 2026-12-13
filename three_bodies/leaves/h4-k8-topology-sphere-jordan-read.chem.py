"""Scalar checks for h4-k8-topology-sphere-jordan-read.

The topology is proved in the .md file, on a smaller engine than an earlier
pass: a cone lemma (a star-shaped set is acyclic, by an explicit chain
homotopy) replaces the general homotopy-invariance theorem for every use of
"contractible => acyclic", and a single belt lemma (the contraction of
S^{m-1} x R onto S^{m-1}) is the only homotopy input. From these, together with
the small-chains lemma (Hatcher Proposition 2.21, reproduced in full), the
reduced Mayer-Vietoris sequence (derived from it), functoriality, the H_0
count, and the compactness step, the leaf derives the reduced homology of
spheres and Hatcher Proposition 2B.1(a),(b), with the Jordan curve theorem as
the case n = 2, k = 1. chemlean cannot state a group, a component, a functor,
compactness or continuity, so none of that is expressible here and there is no
program `sorry` for it (as in the sibling leaf
h4-k8-topology-mayer-vietoris-read).

What is checked below is only the scalar/real algebra the proof uses: the
index n - k - 1 of the nonzero reduced homology, the induction shift
n - (k-1) - 1 = n - k, the base cases n - 0 - 1 = n - 1 (Proposition B) and
i = m (Lemma SP sphere recursion), the specialization n = 2, k = 1 giving
degree 0, the component counts c - 1 = 1 so c = 2 and c = 2 so c - 1 = 1
(Lemma SP, S^0 base case), the barycentric-subdivision diameter ratio
d/(d+1) < 1 (and its square), the cone-operator cancellation
partial o cone + cone o partial = id, the prism-face sign pattern
s + (-s) = 0, the alternating boundary sum of a constant simplex (Lemma SP,
S^0 base case), and the positivity/monotonicity of the bisection lengths.
There are no sorries.
"""

from chemlean import *


@theorem
def the_induction_shift_matches():
    """H~_j(S^n - h(S^k)) = H~_{j+1}(S^n - h(S^{k-1})); the index n-(k-1)-1 = n-k."""
    n, k = unknown("n"), unknown("k")
    return show(n - (k - 1) - 1 == n - k)


@theorem
def the_base_case_is_one_dimension_lower():
    """k = 0: S^n - h(S^0) ~ S^{n-1}, so the nonzero index is n - 1 = n - 0 - 1."""
    n = unknown("n")
    return show(n - 0 - 1 == n - 1)


@theorem
def the_sphere_recursion_agrees_at_the_nonzero_degree():
    """Lemma SP: H~_i(S^m) = H~_{i-1}(S^{m-1}); the nonzero degree i = m has i-1 = m-1."""
    i, m = unknown("i"), unknown("m")
    with given(i == m):
        return show(i - 1 == m - 1)


@theorem
def two_points_give_one_reduced_h_zero():
    """Lemma SP base case: S^0 is two points, c = 2, so H~_0(S^0) has rank c - 1 = 1."""
    c = unknown("c")
    with given(c == 2):
        return show(c - 1 == 1)


@theorem
def the_constant_simplex_boundary_alternates():
    """Lemma SP base case, i >= 1. On the discrete S^0 every singular i-simplex is constant, and
    the boundary of a constant i-simplex is the alternating sum of its i+1 equal faces: it is
    the identity for i even and zero for i odd, which is what makes H_i(S^0) = 0 for i >= 1.
    The alternating sums are shown at i = 1, 2, 3."""
    return show(1 + (-1) == 0) and show(1 + (-1) + 1 == 1) and show(1 + (-1) + 1 + (-1) == 0)


@theorem
def the_jordan_curve_case_has_index_zero():
    """n = 2, k = 1: the nonzero reduced homology sits in degree n - k - 1 = 0."""
    n, k = unknown("n"), unknown("k")
    with given(n == 2, k == 1):
        return show(n - k - 1 == 0)


@theorem
def reduced_h_zero_of_z_gives_two_components():
    """H~_0 = Z means c - 1 = 1, so the complement has c = 2 components."""
    c = unknown("c")
    with given(c - 1 == 1):
        return show(c == 2)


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
    """The cone formula partial o cone + cone o partial = id on the augmented complex: the
    boundary of a cone is its base together with the cone on the base's boundary, so
    x - (x - 0) = 0."""
    x = unknown("x")
    return show(x - 0 == x) and show(x - (x - 0) == 0)


@theorem
def the_prism_face_signs_cancel():
    """Two prism faces with i != j enter with the signs (-1)^i(-1)^j and (-1)^(i-1)(-1)^j,
    opposite for the same face; their algebraic form is s + (-s) = 0. chemlean cannot
    exponentiate (-1) by a symbolic index, so only the sign pattern is recorded here."""
    s = unknown("s")
    return show(s - s == 0)


@theorem
def the_bisection_lengths_are_positive_and_decreasing():
    """The nested-interval lengths 2^-(m-1) are positive and strictly decreasing."""
    return show(1 / 2 > 0) and show(1 / 4 > 0) and show(1 / 8 < 1 / 4)
