"""Leaf m2-g0953: the distance from a nonempty set with minimum lo to the point c.

Micro-obligation g0953 for consumer child a7-section-propagation (a leaf under A in
LEAF_B.md), ledger row A7E-09, the margin at a single start
(three_bodies/leaves/m1-extract-a7-section-propagation.md, row A7E-09; the child is
three_bodies/leaves/a7-section-propagation.md, sections 4 and 6).

Exact hypotheses, exactly those of the micro-implication:
  B is nonempty;
  min(B) = lo;
  lo > c;
  the boundary of H = {x : x > c} is the point c.
Exact conclusion: dist(B, {c}) >= lo - c > 0.
Single step: every x in B has x >= lo, so x - c >= lo - c > 0.

How B and dist are carried. chemlean has no set type and no infimum, so the program uses the
project's indicator encoding of sets (m2-g1207, m2-g1209): at a point x, iB is 1 when x is in
B and 0 otherwise, and the Boolean law iB * (1 - iB) = 0 is what it means for iB to be an
indicator. With that encoding:

  * min(B) = lo has the two halves the row uses. Attainment: lo is a member, iBlo = 1. Lower
    bound: at every point x, iB * (lo - x) <= 0, which for an indicator says exactly "if x
    is in B then x >= lo".
  * dist(B, {c}) >= lo - c is, by the definition of distance to a set as the infimum of the
    member distances, the statement that lo - c is a lower bound of those distances: at
    every point x, iB * ((lo - c) - |x - c|) <= 0, which for an indicator says exactly "if x
    is in B then |x - c| >= lo - c". No value of an infimum is computed; the conclusion is
    stated in the lower-bound form by which it is defined.

The proof is then one machine-checked pointwise step: at an arbitrary point x, the indicator
law and iB * (lo - x) <= 0 give iB * ((lo - c) - |x - c|) <= 0, and lo > c gives lo - c > 0.
Theorem `g0953` is the exact implication, for an arbitrary nonempty B, not only for a box.

Definitions the encoding uses (not joins): the indicator encoding of a set; min as an attained
least value; "dist(B, {c}) >= L" as the pointwise lower bound above (the infimum is the greatest
lower bound); and the boundary of {x : x > c} named by the point c. None of these adds a
mathematical claim: each is the meaning of a hypothesis or of the conclusion.

Sources: none. No paper is quoted, read, or relied on.

There is no `sorry`, no float, no cited source, no other leaf called, no A06/A15/wave
dependency, and no hidden desired conclusion: the givens are only the encoded hypotheses. The
finite and exact theorems are checks of the same inequality, not its proof.
"""

from chemlean import *

# --- The single step at an arbitrary point of B ------------------------------------------------


@theorem
def every_member_is_at_least_lo_minus_c_from_c():
    """At an arbitrary point x, every member of B is >= lo, so it is >= lo - c from c.

    The Boolean law says iB is the indicator of a set. The given iB * (lo - x) <= 0 is the
    lower-bound half of min(B) = lo: where x is in B (iB = 1) it says x >= lo, and where it is
    not (iB = 0) it is vacuous. The conclusion is the same statement about the distance: where
    x is in B it says |x - c| >= lo - c, and where it is not it is vacuous. Since the point x
    is an unknown, the theorem covers every point of every such B, not a sample. The positivity
    lo - c > 0 comes from lo > c.
    """
    x, lo, c, iB = (unknown(n) for n in ("x", "lo", "c", "iB"))
    with given(iB * (1 - iB) == 0, iB * (lo - x) <= 0, lo > c):
        return show(iB * ((lo - c) - abs(x - c)) <= 0) and show(lo - c > 0)


@theorem
def the_least_member_sits_exactly_lo_minus_c_from_c():
    """Attainment: lo is a member of B and sits exactly lo - c from c.

    The given iBlo = 1 is the attainment half of min(B) = lo, read at the least value lo. The
    arithmetic uses only lo > c: |lo - c| = lo - c > 0. This records that the lower bound of
    the distance is attained, though the >= conclusion of g0953 needs only the lower bound.
    """
    lo, c, iBlo = (unknown(n) for n in ("lo", "c", "iBlo"))
    with given(iBlo * (1 - iBlo) == 0, iBlo == 1, lo > c):
        return show(abs(lo - c) == lo - c) and show(lo - c > 0)


# --- The micro-implication in full, for an arbitrary nonempty B --------------------------------


@theorem
def g0953():
    """The micro-implication g0953 for an arbitrary nonempty B with min(B) = lo and lo > c.

    Antecedents, all encoded and none of them the conclusion: the Boolean law for the
    indicator iB (B is a set); iBlo = 1 (lo is a member, so B is nonempty and the minimum is
    attained); iB * (lo - x) <= 0 (every member x of B is >= lo); and lo > c. Conclusion, in
    the lower-bound form by which distance to a set is defined: at every point x,
    iB * ((lo - c) - |x - c|) <= 0 (every member is at distance at least lo - c from c), and
    lo - c > 0. No desired conclusion is among the givens: the bound on the distance is derived
    from the lower bound on the members and lo > c.
    """
    x, lo, c, iB, iBlo = (unknown(n) for n in ("x", "lo", "c", "iB", "iBlo"))
    with given(
        iB * (1 - iB) == 0,
        iBlo * (1 - iBlo) == 0,
        iBlo == 1,
        iB * (lo - x) <= 0,
        lo > c,
    ):
        return show(iB * ((lo - c) - abs(x - c)) <= 0) and show(lo - c > 0)


# --- Checks: a finite set, and one exact rational instance -------------------------------------


@theorem
def the_minimum_distance_over_a_finite_set_is_at_least_lo_minus_c():
    """For a finite set B = {b0, b1, b2} with lo = min(B) and lo > c, min_i |b_i - c| >= lo - c.

    This checks the same inequality with several members at once. chemlean's `min` takes the
    cases on which member is least, so every ordering of b0, b1, b2 is covered; no case is left
    implicit. It is a check of the bound on a finite set, not the general proof.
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

    The least member is one of the b_i and sits exactly lo - c from c, so the minimum over the
    members is lo - c.
    """
    b0, b1, b2, c = (unknown(n) for n in ("b0", "b1", "b2", "c"))
    B = [b0, b1, b2]
    lo = min(B)
    with given(lo > c):
        dist = min(abs(b0 - c), abs(b1 - c), abs(b2 - c))
        return show(dist == lo - c)


@theorem
def a_concrete_set_has_distance_lo_minus_c():
    """B = {2, 5, 9}, c = 1: lo = min(B) = 2, and min(|2-1|, |5-1|, |9-1|) = 1 = lo - c > 0.

    All numbers are exact rationals, so this is a check of the inequality on one instance, not
    the proof; theorem `g0953` is the proof.
    """
    B = [exact("2"), exact("5"), exact("9")]
    c = exact("1")
    lo = min(B)
    dist = min(abs(b - c) for b in B)
    return show(lo > c) and show(dist == lo - c) and show(dist >= lo - c) and show(dist > 0)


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
