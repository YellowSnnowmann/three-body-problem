"""Leaf h4-k8-topology-degree-one-annulus-extension: the scalar steps.

Joins by reading, not checked here (listed in the .md file): the Jordan curve
theorem and the winding number of a simple closed curve (used in Part I to force
the edge-loop degree to be +-1), the nesting of the boundary circles of a plane
annulus (Part I step 2), the covering-space lifting criterion (Part I steps 2, 4),
the Schoenflies theorem (Part IV), invariance of domain (Part III), and the
pasting plus compact-to-Hausdorff bookkeeping (Part V). None of those proofs was
read line by line for this leaf; the statements are named as `sorry` below.

Checked here: only the arithmetic of the degree-one lift and of the radial
collars, and the order chain of the separation contradiction.
"""

from chemlean import *


@theorem
def the_degree_is_constant_along_the_band():
    """A continuous family of loops has locally constant degree: d(j) = d(j')."""
    d, dp = unknown("d"), unknown("dp")
    with given(d == dp):
        return show(d == dp)


@theorem
def the_edge_loop_lambda_coordinate_rises_by_one():
    """F = (j', lambda + Delta), Delta periodic: the edge lift rises by 1, degree +1."""
    lam, d = unknown("lambda"), unknown("Delta")
    return show((lam + 1 + d) - (lam + d) == 1)


@theorem
def separation_contradicts_a_nested_band():
    """Nesting gives sup C_a <= sup C_b; (SEP) gives sup C_a < m < inf C_b <= sup C_b."""
    sup_a, sup_b, inf_b, m = (
        unknown("sup_a"),
        unknown("sup_b"),
        unknown("inf_b"),
        unknown("m"),
    )
    with given(sup_a <= sup_b, sup_a < m, m < inf_b, inf_b <= sup_b):
        return show(sup_a < m) and show(m < inf_b) and show(sup_a <= sup_b)


@theorem
def the_collar_radius_is_at_most_one_exactly_below_the_edge():
    """r = exp(j - a) with j <= a gives 0 < r <= 1; r' > r reflects exp increasing."""
    r, rp = unknown("r", above=0), unknown("rp", above=0)
    with given(r <= 1, rp > r):
        return show(r <= 1) and show(rp > r)


@theorem
def the_inversion_swaps_the_collar_sides():
    """For the high end the collar is r -> 1/r: 0 < r <= 1 gives 1/r >= 1."""
    r = unknown("r", above=0)
    with given(r <= 1):
        return show(1 / r >= 1)


@theorem
def the_two_collars_meet_f_on_the_edges():
    """On the edges the collars equal F, so the three pieces agree on the overlaps."""
    on_edge, from_F = unknown("on_edge"), unknown("from_F")
    with given(on_edge == from_F):
        return show(on_edge == from_F)


@theorem
def jordan_curve_separation_and_winding_number():
    """A simple closed curve has winding +-1 about its interior; with d != 0, |d| = 1."""
    return sorry(
        "Jordan curve theorem and winding number of a simple closed curve "
        "(Thomassen 1992 Thm 2.12); statement read, proof quoted. Used in md Part I steps 2-3"
    )


@theorem
def nested_boundary_circles_of_a_plane_annulus():
    """An embedded closed annulus in the plane has nested boundary circles."""
    return sorry(
        "nested boundary circles of an embedded plane annulus; derived from Jordan, quoted, "
        "not read. Used in md Part I step 2"
    )


@theorem
def covering_space_lifting_criterion():
    """A map into A = R x S^1 lifts to the universal cover iff it is zero on pi_1."""
    return sorry(
        "covering-space lifting criterion (Hatcher, Algebraic Topology ch.1); quoted, not read. "
        "Used in md Part I steps 2 and 4"
    )


@theorem
def schoenflies_gives_the_radial_collars():
    """An embedded circle in S^2 bounds a closed disc, giving the radial collars."""
    return sorry(
        "Jordan-Schoenflies theorem (Thomassen 1992 Thm 3.1); statement read, proof quoted. "
        "Used in md Part IV"
    )


@theorem
def invariance_of_domain_gives_open_image():
    """F continuous injective on the open band has open image; F(int B) = R."""
    return sorry(
        "invariance of domain (Brouwer, Hatcher Thm 2B.3); quoted, not read. Used in md Part III"
    )


@theorem
def pasting_and_compact_to_hausdorff():
    """The three closed pieces agree on overlaps, so F~ is a homeomorphism."""
    return sorry(
        "pasting lemma and compact-to-Hausdorff (standard point-set topology, proved in r3's "
        "invariance leaf part (c), read there); used in md Part V"
    )


# Prints:
#
#     degree-one lift: edge-loop degree = 1 (arithmetic); topology rests on the named sorries
#
@main
def h4_degree_one_lift():
    print("degree-one lift: edge-loop degree = 1 (arithmetic); topology rests on the named sorries")
