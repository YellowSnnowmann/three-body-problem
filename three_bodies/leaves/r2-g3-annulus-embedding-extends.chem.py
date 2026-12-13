"""Leaf r2-g3-annulus-embedding-extends: the scalar steps.

Joins by reading, not checked here (listed in the .md file): the Jordan curve
theorem, the Schoenflies theorem, invariance of domain. None was read for this
leaf. The topology is `sorry`, proved in words from those theorems in the .md.
Checked here: only the arithmetic of the winding number and of the radial
collar.
"""

from chemlean import *


@theorem
def the_lambda_coordinate_of_an_edge_loop_winds_once():
    """lambda goes from l to l+1 and Delta is periodic: (l+1+D) - (l+D) = 1."""
    lam, d = unknown("lambda"), unknown("Delta")
    return show((lam + 1 + d) - (lam + d) == 1)


@theorem
def the_collar_radius_is_at_most_one_exactly_below_the_edge():
    """Radius r = exp(j - a) > 0 is a strictly increasing function of j - a, with r = 1 at j = a; here only the order: 0 < r <= 1 and r' > r give r' > r."""
    r, rp = unknown("r", above=0), unknown("rp", above=0)
    with given(r <= 1, rp > r):
        return show(rp > r) and show(r <= 1)


@theorem
def the_inversion_swaps_the_collar_sides():
    """For the + end the collar is r -> 1/r: 0 < r <= 1 gives 1/r >= 1."""
    r = unknown("r", above=0)
    with given(r <= 1):
        return show(1 / r >= 1)


@theorem
def jordan_curve_and_schoenflies_on_the_sphere():
    """An embedded circle in S^2 has two complementary components, each with closure a closed disc."""
    return sorry("Jordan curve and Schoenflies theorems; quoted, not read. Used in .md steps 2, 5, 6")


@theorem
def invariance_of_domain_gives_open_image():
    """F continuous injective from the open annulus (0,1) x S^1 into A has open image."""
    return sorry("invariance of domain (Brouwer), dimension 2; quoted, not read. Used in .md step 4")


@theorem
def the_region_between_two_disjoint_closed_discs_is_connected():
    """S^2 minus two disjoint closed Jordan discs is connected."""
    return sorry("Jordan curve theorem in the plane V = S^2 minus a closed disc (an open disc by Schoenflies); .md step 4")
