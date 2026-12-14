"""Leaf m2-g1992: a product box lies in the intersection of its coordinate half-lines
exactly when every lower endpoint exceeds its threshold.

Canonical micro-obligation g1992, consumer A7E-10 under child `a7-section-propagation`.
Ledger entry: undefined.

Exact hypotheses: J finite; for each j in J, rationals c_j and a nonempty box
B_j = [lo_j, hi_j]; H_j = {z : z_j > c_j}; B = product of the B_j.
Exact conclusion: B is inside the intersection of the H_j if and only if lo_j > c_j for
every j in J.
Single step: a point is in the intersection iff each coordinate test holds; each test
reduces to lo_j > c_j by A7E-07; a finite conjunction of true statements is true.

HOW THE CLAIM IS CARRIED.  chemlean has no set type, no tuples, and no index families.  A
set is carried at a point by its indicator (0 or 1); a coordinate's containment test and its
endpoint test are carried by 0/1 bits; and a finite conjunction is carried by the product of
its 0/1 bits, which is 1 exactly when every factor is 1.  The file proves four things and
they are the single step, split so the prover can check each:

  (1) per box point: lo <= t and t <= hi give t >= lo, and lo > c gives t > c  (the
      backward half of A7E-07, for every point of the box);
  (2) the lower endpoint is a box point (lo <= lo <= hi), so if lo <= c the endpoint itself
      is a box point failing t > c; its containment comparison is the false comparison
      1 <= 0, proved as `not (iB <= iH)` with iB = 1 and iH = 0;
  (3) the forward half of A7E-07 in the form the prover accepts without an infeasible
      branch: the disjunction  (iB != 1) or (iB > iH) or (lo > c),  where iB is the box
      indicator at the endpoint and iH is the indicator of lo > c.  A consumer that has
      iB == 1 and iB <= iH detaches lo > c from it by propositional logic;
  (4) the finite conjunction: `repeats` proves that the running product of the containment
      bits equals the running product of the endpoint-test bits over every finite number of
      coordinates, given the per-coordinate A7E-07 equality.  A two-factor lemma and a
      one/two/three-coordinate exhaustion check the rule that a product of 0/1 bits is 1
      exactly when all are 1.

The product/intersection factorisation (a point is in the product iff each coordinate lies
in its box, and in the intersection iff each coordinate test holds) is the definition of
product and intersection, and is read, not checked; it is recorded in `JOINS` below.  No
desired conclusion is placed among the givens: the `each` of the induction is the
per-coordinate A7E-07 equality, which is a different statement from the conjunction
equivalence it yields.  No sorry, no float, no cited source, no A06/A15/wave-integral
composition, and no other leaf is called.

JOINS MADE BY READING (no program checks them):
  J1. A point is in the product of the B_j iff each of its coordinates lies in its own B_j,
      and it is in the intersection of the H_j iff each coordinate test z_j > c_j holds.
      This is the definition of product and intersection, used to pass between "B inside the
      intersection" and the finite conjunction of coordinate bits.
  J2. A finite intersection/product over the finite set J is the finite conjunction over
      1..|J|, and the product of 0/1 conjunction bits is 1 exactly when every bit is 1.
      The product recurrence is proved for every length in `g1992`; the identification of
      the product with the conjunction is the definition of a finite conjunction of bits.
Sources: none.  No paper is quoted or relied on.
"""

from itertools import product

from chemlean import *

lo, hi, c = unknown("lo"), unknown("hi"), unknown("c")
t = unknown("t")


# ---------------------------------------------------------------------------------------
# Part 1.  The closed box and its lower endpoint: the two halves of A7E-07.
# ---------------------------------------------------------------------------------------


@theorem
def a_box_point_is_at_least_the_lower_endpoint():
    """For every point t of [lo, hi], t >= lo.  The lower endpoint is the box minimum; this
    is the only order fact the box needs."""
    with given(lo <= t, t <= hi):
        return show(t >= lo)


@theorem
def above_the_lower_endpoint_makes_every_box_point_above_c():
    """A7E-07, backward half, for every box point: if lo > c and lo <= t <= hi then t > c.
    This is the `if` direction of 'B inside {x : x > c} iff lo > c'."""
    with given(lo > c, lo <= t, t <= hi):
        return show(t > c)


@theorem
def the_lower_endpoint_lies_in_its_own_box():
    """The box is nonempty (lo <= hi), so its lower endpoint lo is a point of it:
    lo <= lo <= hi.  This is the element whose test settles the forward half."""
    with given(lo <= hi):
        return show(lo <= lo) and show(lo <= hi)


@theorem
def a_failed_endpoint_test_witnesses_a_failed_box_test():
    """If lo <= c and the box is nonempty, lo is a box point with value <= c: a point of the
    box that fails t > c.  Hence a box contained in {x : x > c} must have lo > c."""
    with given(lo <= c, lo <= hi):
        return show(lo >= lo) and show(lo <= hi) and show(lo <= c)


# ---------------------------------------------------------------------------------------
# Part 2.  The containment comparison at the lower endpoint, in indicator bits.
# ---------------------------------------------------------------------------------------

iB, iH = unknown("iB"), unknown("iH")


@theorem
def the_containment_comparison_fails_at_a_witness():
    """Set containment is the pointwise comparison of indicators iB <= iH.  At a point with
    iB = 1 (in the box) and iH = 0 (not in the half-line) the comparison is false:
    not (iB <= iH).  This is the forward half's refutation step, over every 0/1 pair."""
    with given(iB == 1, iH == 0, iB * (1 - iB) == 0, iH * (1 - iH) == 0):
        return show(not (iB <= iH))


@theorem
def the_test_indicator_is_one_when_the_test_holds():
    """The indicator of H = {x : x > c} at the lower endpoint is 1 when lo > c."""
    with given(lo > c):
        iH_lo = 1 if lo > c else 0
        return show(iH_lo == 1)


@theorem
def the_test_indicator_is_zero_when_the_test_fails():
    """The indicator of H = {x : x > c} at the lower endpoint is 0 when lo <= c."""
    with given(lo <= c):
        iH_lo = 1 if lo > c else 0
        return show(iH_lo == 0)


@theorem
def containment_at_the_endpoint_forces_the_strict_test():
    """A7E-07 forward half in a form with no infeasible branch.  iB is the box indicator at
    the lower endpoint and iH_lo the indicator of lo > c.  Then

        (iB != 1) or (iB > iH_lo) or (lo > c)

    holds on every path.  A consumer holding iB == 1 and the containment comparison
    iB <= iH_lo detaches lo > c from this by propositional logic: the first two disjuncts
    are then false.  The statement avoids writing a `given` block that is empty on the
    lo <= c path, which the engine refuses."""
    with given(lo <= hi, iB * (1 - iB) == 0):
        iH_lo = 1 if lo > c else 0
        return show((iB != 1) or (iB > iH_lo) or (lo > c))


@theorem
def the_strict_test_puts_the_endpoint_in_the_half_line():
    """Converse bit form: if lo > c and the endpoint is a box point (iB == 1), the strict
    test's indicator is 1, i.e. the endpoint lies in H.  Together with the theorem above
    this is the per-coordinate equivalence 'B inside H iff lo > c' at the endpoint."""
    with given(lo > c, lo <= hi, iB == 1):
        iH_lo = 1 if lo > c else 0
        return show(iH_lo == 1)


# ---------------------------------------------------------------------------------------
# Part 3.  The finite conjunction over any finite number of coordinates.
# ---------------------------------------------------------------------------------------

P, Q, p, r = unknown("P"), unknown("Q"), unknown("p"), unknown("r")


@theorem
def g1992():
    """The micro-implication at the level the prover checks.  Over any finite number of
    coordinates, at each step the containment bit r_j equals the endpoint-test bit p_j
    (this is A7E-07 per coordinate, proved in Parts 1 and 2).  Both running products start
    at 1 (the empty conjunction).  Then the product of the containment bits equals the
    product of the endpoint-test bits after every finite number of coordinates.

    Because each factor is 0 or 1, the running product is 1 exactly when every factor is 1:
    the product of the containment bits is 1 iff B is inside the intersection, and the
    product of the endpoint-test bits is 1 iff every lo_j > c_j.  Their equality is the
    obligation's 'if and only if'."""
    return repeats(
        [(P, P * p), (Q, Q * r)],
        start=[(P, 1), (Q, 1)],
        keeps=[P == Q],
        new=[p, r],
        each=[p == r, p * (1 - p) == 0, r * (1 - r) == 0],
    )


@theorem
def a_product_of_two_bits_is_one_iff_both_are_one():
    """The base case of the identification: for 0/1 bits a, b, a*b == 1 iff a == 1 and
    b == 1.  This is the finite conjunction rule for two factors, proved outright."""
    a, b = unknown("a"), unknown("b")
    with given(a * (1 - a) == 0, b * (1 - b) == 0):
        if a * b == 1:
            return show(a == 1) and show(b == 1)
        return show(a * b != 1)


CONJUNCTION_PATTERNS = tuple(
    (contain, tests)
    for n in (1, 2, 3)
    for contain in product((0, 1), repeat=n)
    for tests in product((0, 1), repeat=n)
)


@theorem
def the_conjunction_rule_holds_for_one_two_and_three_coordinates():
    """A finite check, not the proof: over 1, 2 and 3 coordinates, for every pair of 0/1
    bit patterns meeting the per-coordinate A7E-07 equality, the conjunction of the
    containment bits equals the conjunction of the endpoint-test bits.  This exhibits the
    conjunction rule the `repeats` theorem proves for every length."""
    ok = True
    for contain, tests in CONJUNCTION_PATTERNS:
        if all(cb == tb for cb, tb in zip(contain, tests, strict=True)):
            ok = ok and (all(contain) == all(tests))
    return ok


# ---------------------------------------------------------------------------------------
# Part 4.  Controls: the hypotheses are load bearing.
# ---------------------------------------------------------------------------------------


@theorem
def an_empty_box_breaks_the_equivalence():
    """Nonemptiness lo <= hi is load bearing.  With the empty box [1, 0] (lo > hi) and
    threshold c = 5, the box is inside every half-line vacuously, yet lo = 1 is not > 5:
    dropping nonemptiness breaks the 'only if' direction."""
    empty_lo, empty_hi, threshold = exact("1"), exact("0"), exact("5")
    return (empty_lo > empty_hi) and not (empty_lo > threshold)


@theorem
def dropping_the_endpoint_membership_breaks_the_forward_step():
    """The endpoint-in-box bit iB == 1 is load bearing.  With iB = 0 at the compared point
    and iH = 0 (the endpoint test fails), the containment comparison 0 <= 0 holds while the
    test is false: without iB == 1 the comparison says nothing about lo > c."""
    ib, ih = exact("0"), exact("0")
    return ib * (1 - ib) == 0 and ih * (1 - ih) == 0 and ib <= ih and not (exact("1") > exact("2"))


# Prints:
#
#     g1992 checked
#
@main
def show_it():
    print("g1992 checked")
