"""Leaf h4-k8-topology-essential-circle-separation-read: scalar steps.

The topology is not expressible in chemlean (no continuity, connectedness, degree,
homology or frontier), so it lives in the words of the .md and is `sorry` here.
Checked in this program: only the scalar arithmetic of the degree, of the two
end halflines, and of the component count.

Joins by reading, listed in the .md and at the top of this program:
- NONE. The Jordan facts this leaf uses (an embedded circle in S^2 has exactly two
  complementary components; S^2 minus an embedded arc is connected) are supplied
  IN-REPO, with no read join, by h4-k8-topology-mayer-vietoris-read, Proposition J
  and Proposition A at k=1; that leaf derives them from the reduced Mayer-Vietoris
  sequence, itself derived from the small-chains lemma reproduced from the
  singular-homology definitions. The leaf's single imported primitive is that
  reduced Mayer-Vietoris sequence, B0 in the .md. The previous pass's read-only
  join (Hatcher, Algebraic Topology (2002), Prop 2B.1(a),(b)) is removed; the read
  of Hatcher 1.30/1.34 remains removed by the in-file Lemma L. No Schoenflies, no
  invariance of domain, no Thomassen, no graph separation, no smooth-Jordan route.
"""

from chemlean import *


@theorem
def the_winding_number_about_zero_is_the_degree():
    """n(gamma,0) = (2 pi d)/(2 pi) = d, by the lifted change of argument (Lemma A(c))."""
    d = unknown("d")
    return show((2 * d) / 2 == d)


@theorem
def a_nonzero_degree_gives_a_nonzero_winding_number():
    """d != 0 gives 2 d != 0, so n(gamma,0) != 0. This is what Lemma S uses."""
    d = unknown("d")
    with given(d != 0):
        return show(2 * d != 0)


@theorem
def a_degree_of_plus_or_minus_one_is_not_zero():
    """d*d = 1 gives d*d > 0, so d is not 0. The proof uses only d != 0."""
    d = unknown("d")
    with given(d * d == 1):
        return show(d * d > 0)


@theorem
def the_two_end_halflines_are_disjoint():
    """With J0 <= J1, j > J1 and j < J0 put the two ends on opposite sides of C (Lemma S)."""
    j_hi, j_lo, J1, J0 = unknown("j_hi"), unknown("j_lo"), unknown("J1"), unknown("J0")
    with given(j_hi > J1, J0 <= J1, j_lo < J0):
        return show(j_lo < j_hi)


@theorem
def rank_one_gives_two_components():
    """H~_0(S^2 \\ C) = Z^(c-1) = Z gives c - 1 = 1, so c = 2 (Lemma J(i))."""
    c = unknown("c")
    with given(c - 1 == 1):
        return show(c == 2)


@theorem
def the_covering_space_lifting_theorems():
    """Lemma L: path lifting, uniqueness of lifts, and homotopy lifting for q : R -> S^1."""
    return sorry(
        "Lemma L of the .md: proved from the definitions F0-F5 (uniform continuity on "
        "the compact [0,1] and [0,1]^2, local sections of q over evenly covered arcs, "
        "the pasting lemma), with homotopy lifting written out cell by cell. The "
        "covering-lifting read of the sibling leaf is removed, not cited. Not "
        "expressible in chemlean"
    )


@theorem
def winding_number_facts():
    """Lemma A: n(gamma,w) is locally constant, is 0 far out, and is the lifted
    change of argument."""
    return sorry(
        "Lemma A of the .md: the three winding facts, proved here from Lemma L "
        "(path lifting for the degree, homotopy lifting for free-homotopy invariance, "
        "the convex-disk argument for the far field, the lifted change of argument). "
        "Not expressible in chemlean; used in Lemma S and in parts (1) and (2)"
    )


@theorem
def reduced_mayer_vietoris_sequence():
    """B0: the reduced Mayer-Vietoris sequence for singular homology, with
    H~_0(X) = Z^(c-1). The leaf's single imported primitive."""
    return sorry(
        "B0 of the .md: the reduced Mayer-Vietoris sequence and the H~_0 count. NOT "
        "read from a source this pass; reproduced in-repo with no read join in "
        "h4-k8-topology-mayer-vietoris-read (small-chains lemma, LES of a short exact "
        "sequence of complexes, reduced MV, the H~_0 count), which I read and ran this "
        "pass. Strictly weaker than the Jordan theorem the previous pass read. Used to "
        "derive the Jordan facts and parts (1) and (3). Not expressible in chemlean"
    )


@theorem
def jordan_facts_supplied_in_repo():
    """Lemma J: an embedded circle in S^2 has exactly two complementary components;
    S^2 minus an embedded closed arc is connected."""
    return sorry(
        "Lemma J of the .md: supplied IN-REPO, no read join. h4-k8-topology-mayer-vietoris-read "
        "Proposition J gives H~_0(S^2 \\ h(S^1)) = Z (two components) and Proposition A at "
        "k = 1 gives H~_0(S^2 \\ h(D^1)) = 0 (arc complement connected), both derived from B0. "
        "Verified this pass. The previous pass's read of Hatcher 2B.1 is removed. Lemma E "
        "shows part (1) is exactly the essential Jordan curve theorem, so B0 cannot be removed"
    )


@theorem
def the_count_and_the_frontier_consequences():
    """Parts (1) and the C subset Fr half of (3): A\\C has two components, C the
    frontier."""
    return sorry(
        "Parts (1) and (3) of the .md from Lemma J: S\\C has two components W_inf (holds "
        "inf) and W_other (holds 0); A\\C = (W_inf\\{inf}) u (W_other\\{0}), each connected "
        "by the puncture lemma; C is the frontier by the arc-complement step 3b and "
        "cl_A = cl_S n A. Not expressible in chemlean"
    )
