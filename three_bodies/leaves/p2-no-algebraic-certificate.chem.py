"""Leaf p2-no-algebraic-certificate of LEAF_B.md: scalar checks and named sorries.

Joins by reading (no program checks them); the hand proof is in the .md file:
  1. Note 16 sections 1 to 5 as a hand proof (H16): for fixed data there is one v*, the
     outcomes on either side are open, v* is computable by trisection.
  2. A zero of Delta along the v-line is a sign change (return below, fast escape above).
  3. The decision-theory statements (co-c.e., Pi^0_2) are read off H16 section 5.
Sources: note 16 read through section 8. Notes 29, 32, 132 and Saari, Bruns, Poincare: not
read for this leaf; nothing here rests on them. Nothing here is a float run.
"""

from chemlean import *


@theorem
def grid_exclusion_arithmetic():
    """Note 16 section 8: if S >= 27 q then 1/(12 q^2) > (17/6) (60/(13 S))^2.
    Cleared of fractions this is 1014 S^2 > 734400 q^2, and 1014 * 729 = 739206 > 734400."""
    S, q = unknown("S", above=0), unknown("q", above=0)
    with given(S >= 27 * q):
        return show(S * S >= 729 * q * q) and show(1014 * S * S > 734400 * q * q)


@theorem
def no_solution_mod_nine_with_y_prime_to_three():
    """x^2 = 12 y^2 over the integers forces 3 | y: mod 9 the right side is 3 when 3 does not
    divide y, and 3 is not a square mod 9. Finite table. The descent that finishes
    irrationality of sqrt 3 is the named sorry below."""
    squares = {(x * x) % 9 for x in range(9)}
    for y in range(9):
        if y % 3 != 0 and (12 * y * y) % 9 in squares:
            return False
    return True


@theorem
def three_adic_descent():
    """x^2 = 12 y^2 with integers has only x = y = 0 (valuation of 3: even against odd)."""
    return sorry("3-adic valuation parity, a textbook step (README ranks mod-3 descent as lowest risk)")


@theorem
def rational_points_sit_exactly_on_the_kepler_hyperbola():
    """The grid exclusion cannot be widened. With K = 6, S = 12 q^2 and v = p/q with p = 1,
    the integer S p^2 - 12 q^2 is exactly 0, and S = 12 q^2 + k gives every integer k.
    So rational starts lie in the band |e0| <= 17 b / 6 of note 16 section 8."""
    q, k = unknown("q"), unknown("k")
    return show((12 * q * q + k) * 1 - 12 * q * q == k)


@theorem
def a_box_around_a_zero_has_both_signs():
    """Model of the section 1 / section 4 structure on the v-line: Delta(v) = v - c, with c = v*.
    If an enclosure [lo, hi] of v holds c strictly inside, Delta is negative at lo and positive at hi.
    So a rule that only reads the box cannot be sound for the conclusion Delta = 0."""
    lo, c, hi = unknown("lo"), unknown("c"), unknown("hi")
    with given(lo < c, c < hi):
        return show(lo - c < 0) and show(hi - c > 0)


@theorem
def trisection_shrinks_by_two_thirds():
    """Note 16 section 5: of the two trisection points at least one is off the graph, and
    keeping the outer part of the segment on the far side leaves width at most 2/3 of the old."""
    a, w = unknown("a"), unknown("w", above=0)
    with given(w > 0):
        return show((a + 2 * w / 3) - a <= 2 * w / 3) and show((a + w) - (a + w / 3) <= 2 * w / 3)


@theorem
def hypothesis_h16_graph_and_computability():
    """H16: unique v*, open outcomes on both sides, v* computable from computable data."""
    return sorry("note 16 sections 1 to 5, a hand proof that its own header says needs review")


@theorem
def equality_is_pi_one_on_computable_inputs():
    """Zero test of a computable real is not decidable (Turing machine halting coded as x = 2^-n or 0).
    Transfer along the v-line v = v* + x needs only H16 and computability of v*."""
    return sorry("textbook recursion theory plus H16 for computable v*; the .md gives the reduction")


@theorem
def rational_inputs_zero_set_Z_Q():
    """Is Z_Q = {rational start, crossing: Delta = 0} empty? B says yes, A or a Sigma_2 witness says no.
    Neither is shown. This is the one open statement left by this leaf."""
    return sorry("whether the graph of v* meets the rational data, at any crossing of any rational start")


@main
def show_the_state():
    print("box rules unsound at Delta = 0; equality is Pi^0_1 per instance, B is Pi^0_2; A, B, C(rational) open")
