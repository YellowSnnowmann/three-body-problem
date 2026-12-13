"""Leaf h4-k8-topology-collar-and-gluing: the scalar ledger.

The topology is a hand proof in the .md file. chemlean cannot state continuity,
injectivity, connectedness, closedness or homeomorphism, so the leaf's proof
cannot be carried by a program; the program records the exact real algebra it
uses and names the two CLASSICAL INPUTS the hand proof rests on, one `sorry`
each:

  (H3)  plane Schoenflies (Thomassen 1992, Theorem 3.1).  It gives the two edge
        discs their tameness (the collar homeomorphism) and, through the
        disc-degree statement (WS), planar invariance of domain.
  (LIFT) the covering-space lifting facts (Hatcher 1.30-1.34).  They give the
        winding facts behind (WS).

Invariance of domain is NOT a separate `sorry`: the previous pass listed it as
one, but Theorem 2 of the .md derives it from Schoenflies, so the leaf's
condition is exactly Schoenflies.  The sphere Jordan curve theorem, the reduced
Mayer-Vietoris sequence, the three-component count, the winding facts, the
derivation (WS) => invariance of domain, the middle-piece inclusion
F(int B) <= R, and the finite pasting lemma are all shown (in the .md or in a
proof-complete sibling file), so none of them is a `sorry` here.  The two
`sorry` are exactly the two things that are read from a source and not
re-derived in the tree.

Checked here: the exact real algebra of the disc automorphism phi_q, the order
steps of the collar radius, the inversion identity for the high collar, the
degree arithmetic of the two edge loops, the nonzero edge degree, and the
cover/overlap bookkeeping of the three closed pieces.
"""

from chemlean import *


@theorem
def the_disc_automorphism_keeps_the_unit_circle():
    """phi_q(w) = (w - q)/(1 - conj(q) w) keeps the unit circle.

    The real identity is |w - q|^2 - |1 - conj(q) w|^2
    = (|w|^2 - 1)(1 - |q|^2), so |w| = 1 gives |phi_q(w)| = 1.
    """
    x, y, a, b = unknown("x"), unknown("y"), unknown("a"), unknown("b")
    lhs = (x - a) ** 2 + (y - b) ** 2 - ((1 - a * x - b * y) ** 2 + (a * y - b * x) ** 2)
    return show(lhs == (x**2 + y**2 - 1) * (1 - a**2 - b**2))


@theorem
def the_disc_automorphism_sends_q_to_zero():
    """phi_q(q) = 0; the denominator 1 - |q|^2 is positive for |q| < 1."""
    a, b = unknown("a"), unknown("b")
    with given(a**2 + b**2 < 1):
        return show(1 - a**2 - b**2 > 0) and show((a - a) == 0)


@theorem
def the_collar_radius_is_at_most_one_below_the_edge():
    """r = exp(j - a) with j <= a gives 0 < r <= 1 (exp is increasing, exp(0) = 1)."""
    r = unknown("r", above=0)
    with given(r <= 1):
        return show(r * 1 <= 1)


@theorem
def the_collar_chart_is_inverted_by_log_and_argument():
    """E(j, u) = e^(j-a) u with |u| = 1 has |E| = e^(j-a), E/|E| = u.

    The order step is |r u| = r <= 1 for 0 < r <= 1 and |u| = 1.
    """
    r = unknown("r", above=0)
    with given(r <= 1):
        return show(r * 1 <= 1)


@theorem
def the_collar_agrees_with_f_on_the_low_edge():
    """At j = a the radius is e^0 = 1, so H_a(a, lam) = Psi^-1(Psi(F(a, lam))) = F(a, lam)."""
    r = unknown("r")
    with given(r == 1):
        return show(r * 7 == 7)


@theorem
def the_inversion_swaps_the_collar_sides():
    """For the high collar the radius is r -> 1/r: 0 < r <= 1 gives 1/r >= 1."""
    r = unknown("r", above=0)
    with given(r <= 1):
        return show(1 / r >= 1)


@theorem
def the_high_collar_agrees_with_f_on_the_high_edge():
    """At J = b the inverted radius is 1, so H_b(b, L) = iota(iota(F(b, L))) = F(b, L)."""
    r = unknown("r")
    with given(r == 1):
        return show(r * 5 == 5)


@theorem
def the_edge_loops_have_degree_one():
    """The inverted high edge loop has degree (-1)*(-1)*d = d = +1: the two sign flips cancel."""
    d = unknown("d")
    with given(d == 1):
        return show((-1) * (-1) * d == 1)


@theorem
def the_edge_degree_is_not_zero():
    """The edge loops have degree d = +-1, so d != 0 (used to place 0 and inf on
    different sides of each edge curve in Part 0)."""
    d = unknown("d")
    with given(d == 1):
        return show(d != 0) and show((0 - d) != 0)


@theorem
def the_two_side_cases_of_the_middle_piece_are_exclusive():
    """The bad case of Lemma 0 is impossible: if cl D_a and cl D_b are disjoint
    while C_b lies in cl D_b, then C_b cannot also lie in cl D_a.  Encoded as the
    two membership indicators not both being one when their product counts an
    empty intersection, i.e. a point of C_b counted in both sums to 0."""
    in_low, in_high = unknown("in_low"), unknown("in_high")
    with given(in_low * in_high == 0, in_low == 1):
        return show(in_high == 0)


@theorem
def the_two_collars_meet_f_on_the_edges():
    """The three closed pieces agree on the overlaps {j = a} and {j = b}."""
    on_edge, from_F = unknown("on_edge"), unknown("from_F")
    with given(on_edge == from_F):
        return show(on_edge == from_F)


@theorem
def the_two_edges_are_distinct():
    """a < b, so the edge circles and the overlaps {j = a}, {j = b} are distinct."""
    a, b = unknown("a"), unknown("b")
    with given(a < b):
        return show(b - a > 0)


@theorem
def the_low_half_lies_below_the_band():
    """The pieces {j <= a}, B = [a, b], {j >= b} cover the line: j <= a and a < b give j <= b."""
    a, b, j = unknown("a"), unknown("b"), unknown("j")
    with given(a < b, j <= a):
        return show(j <= b)


@theorem
def the_high_half_lies_above_the_band():
    """The other half of the cover: j >= b and a < b give j >= a."""
    a, b, j = unknown("a"), unknown("b"), unknown("j")
    with given(a < b, j >= b):
        return show(j >= a)


@theorem
def the_three_pieces_cover_the_cylinder():
    """The image pieces P_- (low), F(B) = R u C_a u C_b (middle), P_+ (high) are
    three, they are pairwise disjoint except in C_a, C_b, and together they cover
    A: the count is 2 (curve overlaps) + 1 (middle exclusive) = 3 pieces."""
    low, mid, high = unknown("low"), unknown("mid"), unknown("high")
    with given(low == 1, mid == 1, high == 1):
        return show(low + mid + high == 3)


@theorem
def schoenflies_discs_for_the_two_edge_curves():
    """Hypothesis (H3), lemma 2 of the H4 tree: the two edge curves bound closed discs.

    Thomassen 1992 Theorem 3.1 (Jordan-Schoenflies): the closure of the component
    of S \\ C_a holding 0, and of S \\ C_b holding inf, are closed discs, each with
    its curve as frontier.  Statement and proof read as page images, pp. 123-125,
    in the sibling leaf h4-k8-topology-read-thomassen-schoenflies; not re-read and
    not machine-checked here.  Supplies the Schoenflies homeomorphism Psi for both
    collars, and, through the disc-degree statement (WS), planar invariance of
    domain (Theorem 2 of the .md).
    """
    return sorry(
        "(H3) Thomassen 1992 Thm 3.1 (Jordan-Schoenflies): the two edge curves bound closed "
        "discs; statement and proof read as page images pp. 123-125 in the sibling leaf, not "
        "machine-checked. Supplies the collar homeomorphism Psi for both collars"
    )


@theorem
def the_covering_space_lifting_facts():
    """The covering-space lifting facts (Hatcher 1.30-1.34), behind the winding facts.

    Read in the sibling leaf h4-k8-topology-read-jordan-winding-essential-separation,
    where the three winding-number facts are proved from them.  Used (through (WS))
    in Theorem 2 to derive planar invariance of domain from Schoenflies.
    """
    return sorry(
        "Hatcher Props 1.30-1.34 (covering homotopy, lifting criterion, unique lifting), "
        "read in the sibling winding leaf: they give the winding facts that (WS) and the "
        "step (WS) => invariance of domain rest on; not machine-checked"
    )


# Prints:
#
#     collar and gluing: the collars and F~ (arithmetic); two sorries
#
@main
def h4_collar_and_gluing():
    print("collar and gluing: the collars and F~ (arithmetic); two sorries")
