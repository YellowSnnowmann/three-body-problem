"""Leaf r3-k8-topology-invariance-of-domain-and-bookkeeping: the order steps only.

Joins by reading, not checked here (listed in the .md file): Brouwer invariance
of domain (Hatcher 2B.3, quoted, not read); the pasting lemma and compactness
facts are proved by hand in the .md, not here. Checked here: only the choice of
the bound J' in step (d), as inequalities.
"""

from chemlean import *


@theorem
def a_point_past_the_bound_is_past_b_and_past_the_compact_set():
    """J' >= b and J' >= s (s bounds j on F~^{-1}(K)): j(x) > J' gives j(x) >= b and j(x) > s."""
    jx, jp, b, s = unknown("jx"), unknown("Jp"), unknown("b"), unknown("s")
    with given(jp >= b, jp >= s, jx > jp):
        return show(jx > b) and show(jx > s)


@theorem
def a_point_of_the_compact_preimage_is_not_past_the_bound():
    """Contrapositive of the above: j(x) <= s <= J' means j(x) <= J'."""
    jx, jp, s = unknown("jx"), unknown("Jp"), unknown("s")
    with given(jx <= s, jp >= s):
        return show(jx <= jp)


@theorem
def a_compact_slab_is_nonempty_only_if_the_levels_are_ordered():
    """K sits in [J0, J] x S^1: a point with J0 <= j <= J forces J0 <= J (otherwise K is empty and J' = b works)."""
    j0, j, jj = unknown("J0"), unknown("j"), unknown("J")
    with given(j >= j0, j <= jj):
        return show(jj >= j0)


@theorem
def invariance_of_domain_gives_open_image():
    """U open in R^2, f : U -> R^2 continuous and injective: f(U) is open (Hatcher 2B.3 for n = 2)."""
    return sorry("Brouwer invariance of domain, dimension 2; quoted from memory, not read. Used in .md (a)")


@theorem
def connectedness_of_the_region_between_the_discs():
    """R = S^2 minus two disjoint closed Jordan discs is connected. Not part of this leaf: it is the sorry of r2-g3-annulus-embedding-extends; (b) takes it as a hypothesis."""
    return sorry("Jordan/Schoenflies, see r2-g3-annulus-embedding-extends.md step 4; hypothesis of (b), not shown here")
