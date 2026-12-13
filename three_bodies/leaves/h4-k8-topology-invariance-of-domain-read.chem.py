"""Leaf h4-k8-topology-invariance-of-domain-read: the open-and-closed step.

This lemma is point-set topology with classic plane topology as its input.
chemlean checks only the decidable scalar arithmetic below; the topology is the
hand proof in the .md file. The program is a ledger of what the hand proof uses.

What the new proof of part (a) uses (see the .md, Stage 1):

  1. ONE separation input (WS): for every continuous injective f : D -> R^2,
     the winding number of the boundary loop f|S^1 about f(0) is non-zero.
     This is the disc form of "the local degree of an embedded disc is +/-1".
     It is the disc form of the Jordan separation theorem, is implied by the
     plane Jordan-Schoenflies theorem (Thomassen 1992, Theorem 3.1, proof read
     in the sibling leaf h4-k8-topology-read-thomassen-schoenflies) and by
     Hatcher Theorem 2B.3 (read in h4-k8-topology-read-invariance-of-domain);
     it is STRICTLY WEAKER than Schoenflies. Not re-read in this pass.
  2. The winding facts (Lemma A of h4-k8-topology-read-jordan-winding-essential-
     separation): degree is homotopy invariant, and a loop that extends over the
     disc has degree 0. PROVED in that sibling leaf from the covering-space
     lifting theorems (Hatcher 1.30 and 1.34, read there). Not re-derived here;
     chemlean cannot state a degree.
  3. R = S - (bar D_a u bar D_b) is connected. Hypothesis (H2), inherited from
     r2-g3-annulus-embedding-extends step 4. Not this leaf's claim.
  4. F(int B) is contained in R. Hypothesis (H3), inherited from
     r2-g3-annulus-embedding-extends step 3. Not this leaf's claim.

What the new proof does NOT use: the Schoenflies theorem, singular homology, the
Mayer-Vietoris sequence, Hatcher Proposition 2B.1, and the winding fact that the
unit circle winds once about its interior (W2). The previous pass rested the
reduction on Schoenflies; this pass rests it on (WS) alone, which Schoenflies
implies.
"""

from chemlean import *


@theorem
def the_two_edges_are_distinct():
    """B = [a, b] x S^1 with a < b: the two edge circles lie at different levels."""
    a, b = unknown("a"), unknown("b")
    with given(a < b):
        return show(a != b)


@theorem
def the_open_strip_meets_its_midpoint():
    """int B = (a, b) x S^1 is nonempty: a < b puts the midpoint (a + b) / 2 strictly inside."""
    a, b = unknown("a"), unknown("b")
    with given(a < b):
        return show(a < (a + b) / 2) and show((a + b) / 2 < b)


@theorem
def an_interior_level_is_on_neither_edge():
    """If a < j < b then j != a and j != b: an interior point lies on neither edge circle."""
    a, b, j = unknown("a"), unknown("b"), unknown("j")
    with given(a < j, j < b):
        return show(j != a) and show(j != b)


@theorem
def a_band_level_is_on_an_edge_or_inside():
    """For a <= j <= b a level is the lower edge, strictly inside, or the upper edge."""
    a, b, j = unknown("a"), unknown("b"), unknown("j")
    with given(a <= j, j <= b, a < b):
        if j == a:
            return show(j == a)
        if j == b:
            return show(j == b)
        return show(a < j) and show(j < b)


@theorem
def an_interior_point_is_off_the_boundary_circle():
    """A point of the open unit disc is not on the unit circle: 0 <= s < 1 gives s != 1."""
    s = unknown("s")
    with given(s >= 0, s < 1):
        return show(s != 1)


@theorem
def the_near_point_lies_inside_the_curve_radius():
    """The hole y at distance d < rho from f(0), where rho = dist(f(0), f(S^1)) > 0."""
    d, rho = unknown("d"), unknown("rho")
    with given(d >= 0, rho > d):
        return show(rho > 0)


@theorem
def the_moving_segment_endpoint_stays_inside_the_radius():
    """q_s = f(0) + (1-s)(y - f(0)): |q_s - f(0)| = (1-s) d <= d for 0 <= s <= 1 and d >= 0."""
    s, d = unknown("s"), unknown("d")
    with given(s >= 0, s <= 1, d >= 0):
        return show((1 - s) * d <= d)


@theorem
def the_homotopy_denominator_never_vanishes():
    """The curve radius r >= rho exceeds the segment radius d < rho: |f(x) - q_s| >= r - d > 0."""
    r, rho, d = unknown("r"), unknown("rho"), unknown("d")
    with given(r >= rho, rho > d, d >= 0):
        return show(r - d > 0)


@theorem
def the_local_degree_of_an_embedded_disc_is_nonzero():
    """(WS): for f : D -> R^2 continuous and injective, n(f|S^1, f(0)) != 0.

    The disc form of the local-degree theorem, equivalently the disc form of
    Jordan separation. Implied by the plane Jordan-Schoenflies theorem (Thomassen
    1992 Thm 3.1, proof read in the sibling leaf h4-k8-topology-read-thomassen-
    schoenflies) and by Hatcher Thm 2B.3 (read in the elder leaf). STRICTLY
    WEAKER than Schoenflies: only one winding number is asserted non-zero, not
    the extension of the boundary homeomorphism. Not re-read in this pass.
    """
    return sorry(
        "(WS) the local degree of an embedded disc is non-zero, i.e. "
        "n(f|S^1, f(0)) != 0 for continuous injective f : D -> R^2. The disc form "
        "of the Jordan separation / local-degree theorem; implied by Thomassen "
        "3.1 (read in the sibling leaf) and by Hatcher 2B.3 (read in the elder "
        "leaf); strictly weaker than Schoenflies; chemlean cannot state a winding number"
    )


@theorem
def the_winding_number_facts():
    """Degree is homotopy invariant, and a loop that extends over the disc has degree 0."""
    return sorry(
        "winding number of a loop in C minus a point: degree is homotopy invariant "
        "and a loop that extends over the disc has degree 0. PROVED from the "
        "covering-space lifting theorems (Hatcher 1.30 and 1.34, read) in the "
        "sibling leaf h4-k8-topology-read-jordan-winding-essential-separation "
        "(Lemma A: W1 homotopy invariance, and the null-homotopic case). Not "
        "re-derived here; chemlean cannot express it"
    )


@theorem
def the_region_between_the_discs_is_connected():
    """R = S - (bar D_a u bar D_b) is connected. Hypothesis (H2) of parts (b) to (d)."""
    return sorry(
        "connectedness of the region between the two closed discs; hypothesis (H2), "
        "inherited from r2-g3-annulus-embedding-extends step 4 (Jordan, winding number "
        "and Schoenflies). Taken as a hypothesis here, not shown in this leaf"
    )


@theorem
def the_interior_lands_in_the_region():
    """F(int B) is contained in R. Hypothesis (H3) of parts (b) to (d)."""
    return sorry(
        "F(int B) is contained in R; hypothesis (H3), inherited from "
        "r2-g3-annulus-embedding-extends step 3. Taken as a hypothesis here, not shown "
        "in this leaf"
    )
