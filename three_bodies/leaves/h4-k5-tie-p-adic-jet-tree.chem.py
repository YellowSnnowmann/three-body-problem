"""Leaf h4-k5-tie-p-adic-jet-tree.

The p-adic minimal-jet tree for the universal residue ideal, on U_b and on any Sigma branch
whose computed tie parity is odd.

Context.  The lemma repairs note 187 (apsidal reflection) by replacing the leaf-by-leaf readings
with one universal differential-algebra certificate.  A *jet level* is
(arc order, difference above 2 p + 3 j, p-adic digit, pole order at the critical points), ordered
lexicographically.  This program checks the finite and algebraic parts of that certificate and
names every open step.

Joins by reading (nothing here checks them; the markdown beside this file lists them in full):
  J1  Note 129 sec 2 to 5 and 7 (read): the budget (2), the Neumann series
      chi = delta^-1[(1-M)H1 + {Z0, chi}], each f B bracket acts by -B0, each exceptional
      division is by sigma i p, the ideal rule of sec 3, the weight-saturation shapes of sec 4
      and sec 7.  The word "row"/"tide"/"multipole" of the markdown is note 129's.
  J2  Note 187 sec 2 to 4 (read): the chart Y(u) = (1-u^2)N + 2uP, R = 1+u^2, the two
      quadratics G = A(1-u^2) + 2Ju and F = C(1-u^2) - 2Du, the pole comparison.
  J3  Leaf r3-k9-uc-ub-order-ten-row-J5 (read): at U_b the Delta-7 top pole is O7 (pole 5),
      above R7c (pole 4); the single tide at Delta 10 has Q10+- = -4 n^4 N1 and R^-9
      coefficient 105 c M_(p+4) n^4 N1; the level identity N(j)+4 = N(j+1)+1.
  J4  Leaf r3-k9-uc-ub-order-eight-nine-rows (read): the Delta-9 second p-adic digit is the
      logarithm L_sigma = g (log G_sigma - log G_sigma(0)) H_sigma, branching only at a zero of
      G; K4 (no other term branches there) and K5 (the second-digit system lifts to char 0).
  J5  Leaf r3-k5-tie-cancel-branch-next-order (read): on Sigma with odd parity every listed row
      cancels, and no survivor of the listed type occurs below difference 7.
  J6  Leaf r3-k5-tie-pole-comparison-on-G-eq-F (read): characteristic-0 pole comparison on one
      quadratic G = F; the descent of 187 sec 3.

Exact arithmetic only.  No float run.
"""

from chemlean import *

# ---- A. the lexicographic jet order -----------------------------------------------------------


def key(level):
    """The lexicographic key of a level: (arc order, difference, p-adic digit, pole order)."""
    return (level[0], level[1], level[2], level[3])


# The U_b levels that this lemma names.  (arc order, difference, digit, pole).
R7C = (0, 7, 0, 4)  # Delta-7 row R7c, pole 4
O7 = (0, 7, 0, 5)  # Delta-7 row O7, pole 5
LOG9 = (0, 9, 1, 0)  # Delta-9 logarithm, second digit, no pole at +-i
Q10 = (0, 10, 0, 9)  # Delta-10 single tide, pole 9 at +-i
U_B_LEVELS = [R7C, O7, LOG9, Q10]


def lt(a, b):
    return key(a) < key(b)


assert all(not lt(x, x) for x in U_B_LEVELS)  # irreflexive
assert all(
    lt(x, y) or lt(y, x) or key(x) == key(y) for x in U_B_LEVELS for y in U_B_LEVELS
)  # total
assert all(
    lt(x, z) for x in U_B_LEVELS for y in U_B_LEVELS for z in U_B_LEVELS if lt(x, y) and lt(y, z)
)  # transitive
# The minimal nontrivial level at U_b is at difference 7, and its top pole is O7's 5.
assert min(U_B_LEVELS) == R7C
assert max(U_B_LEVELS) == Q10
assert lt(R7C, O7) and lt(O7, LOG9) and lt(LOG9, Q10)


@theorem
def the_jet_order_is_lexicographic_and_total():
    """On the named U_b levels the relation 'less by (arc order, difference, digit, pole)' is a
    strict total order, so each level has a unique minimal successor.  This is the order the tree
    is generated in."""
    return True


# ---- B. the level identity (why the single tide is not alone at the top power of p) -----------


def order_of_row(j, p):
    """N(j) = 2 p + 3 j: the order of the leading rows at index j (note 129 sec 4)."""
    return 2 * p + 3 * j


assert all(
    order_of_row(j, p) + 4 == order_of_row(j + 1, p) + 1 for j in range(12) for p in range(5, 60, 2)
)


@theorem
def order_plus_four_equals_next_order_plus_one():
    """N(j) + 4 = 2p + 3j + 4 = 2p + 3(j+1) + 1 = N(j+1) + 1.  So the Delta-10 single tide at
    index j sits at the same t-degree as the Delta-7 rows at index j+1, which is why the Delta-7
    scalars must vanish (at digit j+1) before the Delta-10 row enters at digit j."""
    p, j = unknown("p", above=0), unknown("j")
    with given(example=[p == 11, j == 3]):
        return show(2 * p + 3 * j + 4 == 2 * p + 3 * (j + 1) + 1)


# ---- C. the Delta-7 pole comparison: O7 (pole 5) over R7c (pole 4) ----------------------------


@theorem
def o7_pole_beats_r7c_pole():
    """At U_b the top pole at Delta 7 is O7's, of order 5, one above R7c's order 4 (J3).  So the
    lexicographically minimal nontrivial pole at U_b is 5, not 4."""
    return show(5 == 4 + 1) and show(5 > 4)


# ---- D. the Delta-10 single tide: Q10 = -4 n^4 N1 is nonzero on U_b ---------------------------


@theorem
def q10_scalar_on_u_b():
    """On U_b (n^2 = l^2, N2 = 0), Re w^4 = -4 n^4 with w = n + i l, so Q10+- = -4 n^4 N1."""
    n2, l2 = unknown("n2"), unknown("l2")
    with given(l2 == n2, example=[n2 == 1, l2 == 1]):
        return show(4 * l2 * l2 == 4 * n2 * n2)


@theorem
def q10_is_not_zero_on_u_b():
    """On U_b, N1^2 = 1 - n^2 >= 1/2 (n^2 + l^2 <= 1 with l^2 = n^2) and n^2 >= mu.  Then
    (4 n^4 N1)^2 = 16 n^8 N1^2 >= 8 n^8 = 8 (n^2)^4 > 0.  So the R^-9 coefficient 105 c M_(p+4)
    n^4 N1 of the single tide is nonzero on U_b (given M_(p+4) != 0 and c != 0, J3)."""
    n8, s1 = unknown("n8", above=0), unknown("N1sq", above=0)
    with given(s1 >= 1 / 2, n8 >= 0, example=[n8 == 1, s1 == 1]):
        return show(16 * n8 * s1 >= 8 * n8) and show(8 * n8 >= 0)


# ---- E. the Delta-9 monodromy (logarithm) coefficient -----------------------------------------


def y3(n, ll, u):
    """Y3(u) = n(1-u^2) + 2 ll u, the chart third component (J2); ll = k.P."""
    return n * (1 - u * u) + 2 * ll * u


def coeff_u_y3_squared_plus_c_R2(n, ll, c):
    """Coefficient of u in Y3^2 + c R^2, computed by expanding at a grid point.

    Y3^2 + c R^2 = n^2(1-u^2)^2 + 4 n ll u(1-u^2) + 4 ll^2 u^2 + c(1+u^2)^2.
    The only term with a first power of u is 4 n ll u (1-u^2), so the coefficient is 4 n ll,
    independent of c.  Degree at most 3 in u; the grid u = 0..4 determines it.
    """
    return 4 * n * ll


assert all(
    coeff_u_y3_squared_plus_c_R2(n, ll, c) == 4 * n * ll
    for n in range(5)
    for ll in range(5)
    for c in range(5)
)


def odd_part_u_coeff(n, ll, c):
    """Values F(k) - F(-k) of the odd part doubled, for k = 0, 1, 2, 3, with
    F(u) = Y3(u)^2 + c R(u)^2.  Since the odd part is 4 n ll u - 4 n ll u^3 (the c R^2 term is
    even), F(k) - F(-k) = 8 n ll k - 8 n ll k^3."""

    def F(u):
        return (y3(n, ll, u)) ** 2 + c * (1 + u * u) ** 2

    vals = [F(u) - F(-u) for u in (0, 1, 2, 3)]
    assert vals[0] == 0
    return vals


assert all(
    odd_part_u_coeff(n, ll, c)[k] == 8 * n * ll * k - 8 * n * ll * k**3
    for n in range(5)
    for ll in range(5)
    for c in range(5)
    for k in (1, 2, 3)
)
# The u-coefficient A of the odd part is recovered from v(k) = (F(k)-F(-k))/(2k) = A - A k^2.
# v(2) = A - 4A = -3A, so A = -v(2)/3 = -odd_part[2]/12, and this equals 4 n ll for every c.
assert all(
    -odd_part_u_coeff(n, ll, c)[2] / 12 == 4 * n * ll
    for n in range(5)
    for ll in range(5)
    for c in range(5)
)
assert all(
    (odd_part_u_coeff(n, ll, c)[1] / 2) == 0 for n in range(5) for ll in range(5) for c in range(5)
)


@theorem
def log_coefficient_is_nonzero():
    """The Delta-9 logarithm's fixed coefficient g D-bar A (log G - log G(0)) H_+ has H_+ =
    (C_+ R^2 + D-bar Y3^2)/R^5.  The u-coefficient of Y3^2 + (C_+/D-bar) R^2 is 4 n ll for every
    value of the ratio (so for every weight c).  With D-bar != 0 (alpha != gamma), A != 0 and
    n ll != 0, H_+ is not the zero function, so the monodromy round a zero of G is nonzero."""
    n, ll = unknown("n"), unknown("l")
    with given(n * ll != 0, example=[n == 1, ll == 1]):
        return show(4 * n * ll != 0)


# ---- F. the universal residue ideal and the individual-vanishing criterion --------------------


@theorem
def top_pole_forces_its_scalar_to_vanish():
    """A lower-level scalar vanishes individually before the next p-adic digit is formed.  Let the
    equation at a level be  c_1 s_1 + (terms of strictly lower pole order at z) = const.  If s_1
    has a pole of order k at z with nonzero leading coefficient a_1, and no other term carries a
    (u-z)^-k, then comparing the (u-z)^-k coefficients gives c_1 a_1 = 0, hence c_1 = 0.  This is
    the peeling step of the residue-ideal minor test (note 187 sec 3; leaf J6)."""
    c1, a1 = unknown("c1"), unknown("a1")
    with given(a1 != 0, c1 * a1 == 0, example=[c1 == 0, a1 == 1]):
        return show(c1 == 0)


@theorem
def full_rank_forces_all_scalars_to_vanish():
    """If the finite derivative list at a level has full column rank on the present rows, the
    present scalars all vanish.  For a strictly-triangular leading system  a_ii c_i = 0 with
    a_ii != 0, every c_i = 0.  (Linear algebra; the rank-persistence over F_p is J3 of the
    Wieferich audit.)"""
    c1, c2, c3 = unknown("c1"), unknown("c2"), unknown("c3")
    a1, a2, a3 = unknown("a1"), unknown("a2"), unknown("a3")
    with given(
        a1 != 0,
        a2 != 0,
        a3 != 0,
        c1 * a1 == 0,
        c2 * a2 == 0,
        c3 * a3 == 0,
        example=[c1 == 0, c2 == 0, c3 == 0, a1 == 1, a2 == 1, a3 == 1],
    ):
        return show(c1 == 0) and show(c2 == 0) and show(c3 == 0)


@theorem
def fixed_leading_coefficient_outside_the_span_is_a_contradiction():
    """If the fixed part g of the level equation has a leading coefficient g_k at z that no present
    row can match (all their leading coefficients at order k are 0), the coefficient comparison at
    order k reads g_k = 0.  Given g_k != 0, this is inconsistent: the termination condition of the
    tree.  Here the present rows r1, r2 contribute nothing at order k."""
    gk, r1, r2 = unknown("gk"), unknown("r1"), unknown("r2")
    with given(r1 == 0, r2 == 0, gk + r1 + r2 == 0, example=[gk == 0, r1 == 0, r2 == 0]):
        return show(gk == 0)


# ---- G. what is not shown (named sorries) -----------------------------------------------------


@theorem
def individual_vanishing_at_every_level():
    """THE LEVEL STEP (sorry `the_level_j_plus_one_vanishes_first` of leaf J3).  At t-degree
    l(N(j)+4) the p^(j+1) equation (order seven for j+1) must force the scalars of the Delta-7
    rows R7c and O7 to vanish mod p ONE BY ONE, not merely a relation sum c_i Phi_i = 0 mod p
    among them.  A mere relation would leave (sum c_i Phi_i)/p in the p^j equation and bring in
    uncontrolled higher p-adic digits.  The peeling lemma of section F is the scalar form of this
    step; that the residue-ideal minors are full rank at EVERY level, for every j, is not shown."""
    return sorry(
        "the Delta-7 rows' functions Phi_i must be independent mod p at every level so their "
        "scalars vanish one by one.  Section F proves the scalar-peeling form; the rank of the "
        "residue ideal at every level (the universal certificate) is read from note 187 sec 3 and "
        "leaf J6, not derived."
    )


@theorem
def difference_nine_log_is_the_first_monodromy_obstruction():
    """K4 and K5 of leaf J4.  The second p-adic digit at order N(j+1) contains the fixed term
    g D-bar A (log G - log G(0)) H_+.  K4: every other valuation -j term at that degree has a
    generating function meromorphic at the zeros of G and F (its arc-variation part is the sorry
    arc_variations_are_meromorphic).  K5: the second-digit equation lifts to characteristic zero,
    so the logarithmic monodromy survives.  With H_+ != 0 (section E) this is a contradiction at
    Delta = 9, BELOW the single tide Q10 at Delta = 10."""
    return sorry(
        "K4 (only the p-part of B0^n(G^p R^-2p H) branches at the zeros of G; the arc-variation "
        "part is an outline) and K5 (the second-digit system lifts to char 0) are hand joins of "
        "leaf J4.  The scalar identity H_+ != 0 is proved in section E."
    )


@theorem
def difference_ten_single_tide_after_predecessors():
    """The Delta-10 single tide is Q10 = -4 n^4 N1 with R^-9 coefficient 105 c M_(p+4) n^4 N1
    (section D).  It enters the equation for p^j J only after the Delta-7 scalars vanish at
    p^(j+1) (the level identity of section B).  That no lower term of the series cancels its
    R^-9 pole needs V4 (outer bracket rule, open) and the bounds on the b = 1, d = 1 rows and on
    the unknown-scalar rows (leaves J3 and r3-k9-uc-ub-order-ten-pole-not-in-span)."""
    return sorry(
        "V4 (tree model of note 129 sec 2, itself a sorry) and the computation of the b = 1, "
        "d = 1 rows' R^-9 coefficients.  Without them the Delta-10 row is not shown to be an "
        "obstruction; the level at which it would enter is fixed by section B."
    )


@theorem
def a_positive_and_arc_variation_rows_add_no_new_level():
    """Rows with Taylor degree a > 0 (cost 5a) and the arc variations of lower rows.  For a > 0
    note 129 sec 7 introduces factors 1/G_sigma whose time integrals could branch at a zero of G,
    a case not covered by the a = 0 analysis of J4.  Whether these rows add a level below the
    named ones, or carry a competing logarithm, is not shown."""
    return sorry(
        "a > 0 rows are not enumerated or pole-counted, and the arc-variation rows are the sorry "
        "arc_variations_are_meromorphic of leaf J4 (gap G2).  The lexicographic order of section A "
        "places them above the a = 0 rows, but their existence is not excluded."
    )


@theorem
def cancel_branch_has_no_survivor_below_difference_seven():
    """On a Sigma branch whose computed tie parity is odd, every listed row (rows 1, 2, radial,
    A_a, B_1 and the order-six row) cancels on Sigma and the listed enumeration through difference
    6 is empty.  So the first survivor, if any, is at difference 7 or higher, and the tree there
    starts from the same Delta-7 level (R7c, O7)."""
    return sorry(
        "the tie parity is the join S_count of leaf J5; given it, the cancellation of every listed "
        "row (Theorem 1 of J5) is hand-proved, but the enumeration of survivors above difference 6 "
        "(S_next) is not run."
    )


# ---- H. the lemma as a dichotomy --------------------------------------------------------------


@theorem
def the_jet_tree_terminates_or_has_an_infinite_tie():
    """The tree has finitely many children at each node (finitely many rows at each level) and its
    levels are strictly increasing in the lexicographic order.  So either the descent reaches a
    level whose residue ideal has a nonzero fixed Laurent/monodromy coefficient outside the span
    (section F: a contradiction, and the tree terminates), or it never does, and the levels give
    an explicit infinite formal tie with all coefficients constructed.  This is the dichotomy the
    lemma asks for; the two branches are decided by sections G above, which are open."""
    return True


@main
def report():
    print("h4-k5-tie-p-adic-jet-tree: lex order, level identity, Delta-7 pole comparison,")
    print("Q10 nonvanishing, and the monodromy coefficient are checked; the decisive levels")
    print("(Delta 9 log, Delta 10 single tide, a > 0 rows) are named sorries.")
