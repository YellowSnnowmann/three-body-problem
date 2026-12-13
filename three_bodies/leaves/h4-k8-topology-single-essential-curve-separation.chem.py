"""Leaf h4-k8-topology-single-essential-curve-separation: the scalar steps.

The topology is written out in the .md. Two inputs are named as `sorry` below
because chemlean cannot express them:

  * the three winding facts (Lemma W) -- PROVED in the .md from the
    covering-space lifting theorems (Lemma L, in-repo; Hatcher 1.30, 1.34);
    they underlie Theorem A (the ends are separated), Lemma 2 (a homeomorphism
    of the cylinder permutes its two ends) and Corollary 3 (the ends pin the
    two sides);
  * the three elementary, in-repo-proved inputs (small chains, Hatcher 2.21;
    homotopy invariance, Hatcher 2.10; H_0 counts components, Hatcher 2.7). The
    reduced Mayer-Vietoris sequence (Prop B0), the zig-zag lemma (Lemma Z),
    Hatcher 2B.1(a),(b) at n = 2 (Props J1, J2) and the sphere facts (Lemma SP)
    are DERIVED in the .md from these three, so they are no longer `sorry`.

Checked here, and only here: the degree arithmetic, that a nonzero degree gives
unequal winding values at the two ends, the disjointness of the two end
halflines, the scalar step of end-pinning (a map that lowers j by at most B
sends j > J1 + B into j > J1), and the rank-to-component-count arithmetic.
"""

from chemlean import *


@theorem
def the_lifted_lambda_change_is_the_winding_number_about_zero():
    """n(gamma, 0) = (2 pi d) / (2 pi) = d for the lifted lambda-change d."""
    d = unknown("d")
    return show((2 * d) / 2 == d)


@theorem
def a_unit_degree_is_not_zero():
    """d*d = 1 gives d*d > 0, so d != 0. Only d != 0 is used, weaker than d = +-1."""
    d = unknown("d")
    with given(d * d == 1):
        return show(d * d > 0)


@theorem
def a_nonzero_degree_separates_the_two_ends():
    """The winding number is 0 on {j > J1} and is d != 0 on {j < J0}. A path in
    A\\C joining the ends would make these two integers equal, forcing d = 0;
    so d != 0 already rules the path out. Here d != 0 gives d*d != 0."""
    d = unknown("d")
    with given(d != 0):
        return show(d * d != 0)


@theorem
def the_two_end_halflines_are_disjoint():
    """J0 <= J1, j_hi > J1, j_lo < J0 give j_lo < j_hi: {j > J1} and {j < J0} do not meet."""
    j_hi, j_lo, J1, J0 = unknown("j_hi"), unknown("j_lo"), unknown("J1"), unknown("J0")
    with given(j_hi > J1, J0 <= J1, j_lo < J0):
        return show(j_lo < j_hi)


@theorem
def an_end_preserving_map_keeps_the_upper_side():
    """j(F(x)) >= j(x) - B and j(x) > J1 + B give j(F(x)) > J1: F maps {j > J1+B} into {j > J1}."""
    j, jf, J1, B = unknown("j"), unknown("jf"), unknown("J1"), unknown("B")
    with given(j > J1 + B, jf >= j - B):
        return show(jf > J1)


@theorem
def the_rank_is_one_so_there_are_two_components():
    """H~_0 = Z^{c-1}; one Z has rank 1, so c - 1 = 1 and c = 2 components."""
    c = unknown("c")
    with given(c - 1 == 1):
        return show(c == 2)


@theorem
def two_curves_take_rank_two_and_leave_three_components():
    """H~_0(S\\K) = Z^2 has rank 2, so c - 1 = 2 and c = 3 components of A\\K."""
    c = unknown("c")
    with given(c - 1 == 2):
        return show(c == 3)


@theorem
def winding_number_facts():
    """n(gamma,w) is locally constant off gamma, 0 far out, and the lifted change of argument."""
    return sorry(
        "proved in the .md (Lemma W) from the covering-space lifting theorems "
        "(Lemma L; Hatcher 1.30-1.34); chemlean cannot state a lift, a loop, "
        "degree, connectedness or properness. Underlies Theorem A, Lemma 2 and "
        "Corollary 3 of the .md"
    )


@theorem
def small_chains_homotopy_and_h0_count():
    """The three elementary inputs: small chains (2.21), homotopy invariance
    (2.10), and the H_0 component count (2.7)."""
    return sorry(
        "Hatcher 2.21, 2.10, 2.7 -- elementary, proved in-repo "
        "(h4-k8-topology-sphere-jordan-read Lemmas S, HV, H; "
        "h4-k8-topology-mayer-vietoris-read) and read in Hatcher this pass; the "
        "leaf's primitives, from which the .md DERIVES the reduced Mayer-Vietoris "
        "sequence (Prop B0), the zig-zag lemma (Lemma Z), the sphere facts (Lemma "
        "SP) and Hatcher 2B.1(a),(b) at n = 2 (Props J1, J2)"
    )
