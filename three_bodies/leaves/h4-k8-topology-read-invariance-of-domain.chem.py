"""Leaf h4-k8-topology-read-invariance-of-domain: the open-and-closed bookkeeping.

This lemma is pure point-set topology plus one deep input. chemlean checks only
the decidable order facts below. The topology is by hand in the .md file.

Named gaps (the `.md` proves everything else):
  1. Brouwer invariance of domain (Hatcher 2B.3). Read in this leaf, no longer
     from memory. Its own proof rests on Hatcher Proposition 2B.1 (a subspace of
     S^n homeomorphic to S^{n-1} separates S^n into two components), proved by
     Mayer-Vietoris and singular homology. Neither is reproduced here.
  2. R is connected. Hypothesis of part (c); shown in r2-g3-annulus-embedding-
     extends.md step 4 from the Jordan and Schoenflies theorems. Not this
     leaf's claim.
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
    """int B = (a, b) x S^1 is nonempty: a < b puts the midpoint (a+b)/2 strictly inside."""
    a, b = unknown("a"), unknown("b")
    with given(a < b):
        return show(a < (a + b) / 2) and show((a + b) / 2 < b)


@theorem
def a_midpoint_is_strictly_inside_both_ends():
    """The same fact read as "the strip has an interior level": a < m < b for m = (a+b)/2."""
    a, b, m = unknown("a"), unknown("b"), unknown("m")
    with given(m == (a + b) / 2, a < b):
        return show(m > a) and show(m < b)


@theorem
def brouwer_invariance_of_domain():
    """U open in R^n, h : U -> R^n continuous and injective: h(U) is open in R^n (Hatcher 2B.3)."""
    return sorry(
        "Brouwer invariance of domain, Hatcher Theorem 2B.3. READ in this leaf "
        "(ATch2.pdf, section 2.B); its proof reduces to Hatcher Proposition 2B.1 "
        "(S^n minus an embedded S^{n-1} has two components), proved by singular "
        "homology and Mayer-Vietoris, not reproduced here. Used in .md (a) and (b)"
    )


@theorem
def the_region_between_the_discs_is_connected():
    """R = S minus the two closed discs (bar D_a u bar D_b) is connected. Hypothesis of part (c)."""
    return sorry(
        "connectedness of the region between the two discs; the sorry of "
        "r2-g3-annulus-embedding-extends.md step 4 (Jordan and Schoenflies). "
        "Taken as a hypothesis here, not shown in this leaf"
    )
