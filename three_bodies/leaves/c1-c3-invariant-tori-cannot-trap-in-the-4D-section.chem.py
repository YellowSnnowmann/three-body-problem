"""Leaf c1-c3: invariant tori cannot trap in the 4-dimensional launch section.

What the program shows (exact integer arithmetic, no float):
  1. The dimension count. A k degree of freedom system after the reductions has a launch section
     of dimension 2k-2. A Lagrangian torus section has dimension k-1, codimension k-1. By the
     dimension of Cantor x T^(k-1) (at most k-1), a union of such tori can separate only if
     k-1 >= (2k-2) - 1, that is k <= 2. Checked for k = 1..12. For k = 3 (planar 3BP), the
     section has dimension 4, T has dimension <= 2 = 4 - 2, so the Hurewicz-Wallman bound applies.
  2. The finite toy of the volume step: an injective map F of a finite set X to itself with
     F(I) inside I has F(I) = I (counting measure). Exhaustive for |X| = 5.
  3. The bookkeeping of the mixed case: a boundary point of I that maps into the interior of I
     is impossible when F(I) contains the interior of I and F is injective (toy on |X| = 4).
Everything that is the real argument is a named `sorry` at the foot. The hand proof is in the
.md next to this file.

Joins by reading (no program checks them):
  J-HW. Hurewicz-Wallman IV 4 / Engelking 1.8.13 and 1.8.E(a): a closed set of dimension <= n-2
        does not separate a region of R^n. Seen as quoted text in web search snippets (Engelking,
        Dimension Theory 1978; MathOverflow; Math.SE). NOT read. Nothing but the sorry rests on it.
  J-DIM. Dimension theory: monotone on subsets of a separable metric space; the product with a
        Cantor set has dimension <= the other factor. The product step has a hand proof in the .md.
  J-SEC. The launch section L of K5 (its Sigma') is a smooth 4-manifold after the rotation
        reduction, with the first return map F injective, a local diffeomorphism, and flux
        measure preserving. K5 Proposition N reads this in the same way. Not shown here.
  J-TORI. "Invariant 2-torus of F in L" is read as: the trace on L of an invariant 3-torus of the
        reduced flow. Nothing is assumed about how the family of tori is parametrised beyond
        the hypothesis of the .md.
Sources: r2-g4-ledger-K5-invariant-set-closure-decidable.md (section 6, read), r2-g2-m1-planar-slow-
reduction.md (section 2, dimension count, read).
"""

from itertools import product

from chemlean import *

# --- 1. Dimension count. ---


@theorem
def a_lagrangian_torus_family_can_separate_the_section_only_in_two_degrees_of_freedom():
    """k degrees of freedom: section dim 2k-2, torus dim k-1, union of a zero-dim family of
    tori has dim <= k-1. It is <= (2k-2)-2 exactly when k >= 3."""
    for k in range(1, 13):
        n = 2 * k - 2
        t = k - 1
        can_separate_by_dim = not (t <= n - 2)
        if can_separate_by_dim != (k <= 2):
            return False
    return True


@theorem
def the_planar_three_body_section_has_dimension_four_and_tori_have_codimension_two():
    # planar 3BP: 12 -> centre of mass 8 -> rotation 6 -> energy 5 -> section 4
    dim = 12
    dim -= 4  # centre of mass: position and momentum, 2 + 2
    dim -= 2  # rotation: fix J and quotient
    dim -= 1  # energy
    dim -= 1  # section
    torus_dim = 2
    return dim == 4 and (dim - torus_dim) == 2 and torus_dim <= dim - 2


# --- 2. Volume step on a finite toy. ---


@theorem
def an_injective_self_map_with_f_of_i_inside_i_has_f_of_i_equal_i():
    n = 5
    for f in product(range(n), repeat=n):
        if len(set(f)) != n:
            continue
        for mask in range(1 << n):
            I = {x for x in range(n) if mask >> x & 1}
            image = {f[x] for x in I}
            if image <= I and image != I:
                return False
    return True


# --- 3. The mixed case on a finite toy: no boundary point maps into the interior. ---


@theorem
def with_f_of_i_covering_the_interior_a_point_outside_i_cannot_share_an_image():
    """Toy of the last step of Proposition N-prime. X = 4 points, F injective from a larger
    domain D = X plus one outside point w (so F is injective on D). If the image of I covers
    a point p of 'interior', then no w outside I maps to p. This toy only restates injectivity;
    the real step (continuity, w near b) is by hand in the .md section 6."""
    domain = range(5)  # 0..3 are X, 4 is the outside point w
    for f in product(range(6), repeat=5):
        if len(set(f)) != 5:
            continue
        for mask in range(1, 1 << 4):
            I = {x for x in range(4) if mask >> x & 1}
            image = {f[x] for x in I}
            for p in image:
                if f[4] == p:  # w = 4 is outside I and shares the image p
                    return False
    return True


# --- 4. The real steps, not shown. ---


@theorem
def a_closed_set_of_dimension_at_most_n_minus_2_does_not_separate_a_region_of_R_n():
    return sorry("J-HW: Hurewicz-Wallman IV 4; Engelking 1.8.13 and 1.8.E(a). Textbook, quoted, not read.")


@theorem
def the_launch_section_is_a_smooth_four_manifold_with_return_map_injective_open_and_flux_preserving():
    return sorry("J-SEC: the dynamics of the planar reduced 3BP; the same hand join as K5 J4. Not coded.")


@theorem
def the_closed_union_of_tori_with_totally_disconnected_parameter_set_has_dimension_at_most_two():
    return sorry("J-DIM: hand proof in the .md section 3 (tube lemma and order-3 refinement); not coded.")
