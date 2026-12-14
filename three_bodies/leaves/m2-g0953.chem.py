"""Leaf m2-g0953: the distance from a nonempty set with minimum lo to the point c.

Micro-obligation g0953 for consumer child a7-section-propagation (a leaf under A in
LEAF_B.md), ledger row A7E-09, the margin at a single start
(three_bodies/leaves/m1-extract-a7-section-propagation.md, section "The exact remaining
claim", row A7E-09; the child is three_bodies/leaves/a7-section-propagation.md, section 6).

Exact hypotheses, exactly those of the micro-implication:
  B is nonempty;
  min(B) = lo;
  lo > c;
  the boundary of H = {x : x > c} is the point c.
Exact conclusion: dist(B, {c}) >= lo - c > 0.
Single step: every x in B has x >= lo, so x - c >= lo - c > 0.

How B is carried, and why nothing is dropped. chemlean has no set type and no infimum, so
the program carries the two halves of "min(B) = lo" that the step uses:

  * every member x of B has x >= lo (lo is a lower bound). The program proves the step for
    an arbitrary member x, given x >= lo. An unknown is universal, so this is every member
    of every such set, not a sampled element.
  * lo itself is a member and attains lo - c (the minimum is attained).

The consumer's B is a nonempty rational box; in the one dimension of H = {x : x > c} a box
is the closed interval [lo, hi] with lo <= hi, whose least point is lo. The program shows
the interval distance equals lo - c two ways: the nearest point of [lo, hi] to c is the left
endpoint lo (every point is no closer), and the minimum of the endpoint distances is lo - c.
A discrete realisation (a finite set, the min computed by chemlean's own `min`) checks the
same lower bound for several members at once, and an exact rational instance is evaluated in
`@main`. The distance dist(B, {c}) is the infimum of |x - c| over x in B; lo - c is a lower
bound for every member and is attained at lo, so that infimum is lo - c.

Joins made by reading (nothing mathematical rests on them):
  J1. A one-dimensional box is the closed interval [lo, hi], and its least point is lo. This
      is the consumer's own reading of B (a7-section-propagation.md section 4, and its chem
      file `box_in_open_halfspace(lo, hi, c)`). It fixes the representation, not an
      inequality.
  J2. The boundary of the open half-line {x : x > c} is the point c. This only names the
      singleton {c} in "dist(B, {c})"; no inequality in the proof uses it.
  J3. dist(B, {c}) is the infimum of the member distances. The single step supplies the
      lower bound over every member, and lo supplies attainment; the infimum is then that
      common value. This is the definition of distance to a set, not a new claim.
Sources: none. No paper is quoted, read, or relied on.

There is no `sorry`, no float, no cited source, no A06/A15/composition dependency, and no
hidden desired conclusion: the explicit antecedents are only the two halves of min(B) = lo
and lo > c. The finite and exact theorems are checks of the same inequality, not its proof.
"""

from chemlean import *

# --- The single step, for an arbitrary member of B -------------------------------------------


@theorem
def every_member_is_at_least_lo_minus_c_from_c():
    """Every member x of B is at least lo, so x - c >= lo - c > 0.

    This is the single step of g0953, stated for an arbitrary member x. The hypothesis
    x >= lo is the lower-bound half of min(B) = lo; lo > c is the third hypothesis. Since
    x >= lo > c the difference x - c is positive, so |x - c| = x - c and the chain
    x - c >= lo - c > 0 holds. The member x is an unknown, so the claim covers every member
    of every nonempty set whose minimum is lo.
    """
    x, lo, c = (unknown(n) for n in ("x", "lo", "c"))
    with given(x >= lo, lo > c):
        return show(abs(x - c) == x - c) and show(x - c >= lo - c) and show(lo - c > 0)


@theorem
def the_least_member_sits_exactly_lo_minus_c_from_c():
    """The member lo attains the bound: |lo - c| = lo - c and lo - c > 0.

    This is the attainment half of min(B) = lo together with lo > c. It is what makes the
    infimum in dist(B, {c}) equal to lo - c rather than merely at least it.
    """
    lo, c = unknown("lo"), unknown("c")
    with given(lo > c):
        return show(abs(lo - c) == lo - c) and show(lo - c > 0)


# --- The consumer's box B = [lo, hi], and its distance to {c} ---------------------------------


@theorem
def every_point_of_the_box_is_no_closer_than_the_left_endpoint():
    """For the box B = [lo, hi] with lo <= hi and lo > c, every x in B has |x - c| >= lo - c.

    The upper end hi is never used: since lo <= x and lo > c, every point of the box is to
    the right of c, its distance to c is x - c, and that is at least lo - c. So the left
    endpoint is the nearest point of the box to c.
    """
    lo, hi, c, x = (unknown(n) for n in ("lo", "hi", "c", "x"))
    with given(lo <= x, x <= hi, lo > c):
        return show(abs(x - c) >= lo - c)


@theorem
def the_distance_to_the_box_is_lo_minus_c():
    """The distance from the box B = [lo, hi] to {c} is lo - c, and it is positive.

    Since lo > c, the nearest point of [lo, hi] to c is the left endpoint lo, so the
    distance is the smaller of the two endpoint distances, min(|lo - c|, |hi - c|). That
    minimum is lo - c: |lo - c| = lo - c and |hi - c| = hi - c >= lo - c. Hence the distance
    is lo - c >= lo - c > 0, which is the conclusion of g0953 for the box B.
    """
    lo, hi, c = (unknown(n) for n in ("lo", "hi", "c"))
    with given(lo <= hi, lo > c):
        dist = min(abs(lo - c), abs(hi - c))
        return show(dist == lo - c) and show(dist >= lo - c) and show(lo - c > 0)


# --- A discrete realisation: a finite nonempty set, min computed by chemlean's `min` ----------


@theorem
def the_minimum_distance_over_a_finite_set_is_at_least_lo_minus_c():
    """For a finite nonempty set B = {b0, b1, b2} with lo = min(B) and lo > c, the minimum
    distance min_i |b_i - c| is at least lo - c, and lo - c > 0.

    This checks the bound with several members at once. chemlean's `min` takes the cases on
    which member is the least, so every ordering of b0, b1, b2 is covered; no case is left
    implicit.
    """
    b0, b1, b2, c = (unknown(n) for n in ("b0", "b1", "b2", "c"))
    B = [b0, b1, b2]
    lo = min(B)
    with given(lo > c):
        dist = min(abs(b0 - c), abs(b1 - c), abs(b2 - c))
        return show(dist >= lo - c) and show(lo - c > 0)


@theorem
def the_minimum_distance_over_a_finite_set_is_exactly_lo_minus_c():
    """The same finite set attains the bound: min_i |b_i - c| = lo - c.

    The equality holds because the least member is one of the b_i and sits exactly lo - c
    from c.
    """
    b0, b1, b2, c = (unknown(n) for n in ("b0", "b1", "b2", "c"))
    B = [b0, b1, b2]
    lo = min(B)
    with given(lo > c):
        dist = min(abs(b0 - c), abs(b1 - c), abs(b2 - c))
        return show(dist == lo - c)


# --- An exact rational instance, evaluated without a float -----------------------------------


@theorem
def a_concrete_set_has_distance_lo_minus_c():
    """B = {2, 5, 9}, c = 1: lo = min(B) = 2, and min(|2-1|, |5-1|, |9-1|) = 1 = lo - c > 0.

    All numbers are exact rationals, so this is a check of the inequality on one instance,
    not the proof; the general statements above are the proof.
    """
    B = [exact("2"), exact("5"), exact("9")]
    c = exact("1")
    lo = min(B)
    dist = min(abs(b - c) for b in B)
    return show(lo > c) and show(dist == lo - c) and show(dist >= lo - c) and show(dist > 0)


# --- The micro-implication in full -----------------------------------------------------------


@theorem
def g0953():
    """The micro-implication g0953 in full, for the consumer's box B = [lo, hi].

    Antecedents: B nonempty (lo <= hi), min(B) = lo, and lo > c. Conclusion:
    dist(B, {c}) >= lo - c > 0, with dist(B, {c}) = min(|lo - c|, |hi - c|) the distance
    from the box to the point c. No desired conclusion is among the givens: the distance is
    computed from the endpoints, and the bound follows from lo > c.
    """
    lo, hi, c = (unknown(n) for n in ("lo", "hi", "c"))
    with given(lo <= hi, lo > c):
        dist = min(abs(lo - c), abs(hi - c))
        return show(dist >= lo - c) and show(lo - c > 0)


# Prints:
#
#     B = ['2', '5', '9']  c = 1  lo = 2  dist = 1
#
@main
def print_the_example():
    B = [exact("2"), exact("5"), exact("9")]
    c = exact("1")
    lo = min(B)
    dist = min(abs(b - c) for b in B)
    print("B =", [str(b) for b in B], " c =", c, " lo =", lo, " dist =", dist)
