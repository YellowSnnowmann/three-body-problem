"""Leaf h4-k9-uc-pole-descent-assembly.

Assembles the r2 uniform-reciprocal descent statement R of
`r2-g6b-uniform-reciprocal-bound-descent` with the U_b top pole of the order-ten single tide.

Three things are checked here that the markdown proves or reduces by hand:

  (1) In the physical chart the energy coefficients J_j are polynomials in bounded coordinates
      (note 125 sec 1), so after the substitution w' = s^eps * w the adjoined coordinate is
      bounded by 1 and the descent's dimension count is unchanged.  (R2) is therefore not the
      obstruction; only its Groebner step is a hand join.
  (2) On U_b the order-six functional P± vanishes; the order-ten functional Q10 = -4 n^4 N1
      never vanishes, |Q10| >= mu^2 / sqrt 2.  The premise "Q10's coefficient degenerates on
      U_b" is false: the vanishing functional is the order-six pair.
  (3) The rival rows of the top equation: the b = 1, d = 1 fixed rows of the order-six tide
      and the a > 0 rows of note 129 sec 7, and the arc variations, all have pole order at most
      8 at u = +-i, one below Q10's 9.  Two of those bounds are shown at two points only in the
      J5 leaf; the assembly imports them.

Joins by reading (no program checks them; the markdown lists them with sources):
  J1  Note 125 sec 1 (read in full): F = sum s^j J_j with J_j polynomials in r, q, u, e, z of
      degree O(j+1); the descent's items (i), (ii), (iii); sec 6 the final count and the
      Groebner degree control; J-Rec: the J_j carry no reciprocal of q.
  J2  Note 123 sec 4 (not read here; quoted through note 125): the height bound |P| >= R^(-A1 l).
  J3  Note 187 sec 2 and 4 (read through r2-g6b-order-seven-row and r3-k9-uc-ub-order-ten-row-J5):
      the chart Y(u) = (1-u^2) N + 2u P, R = 1+u^2, Y3 = n(1-u^2) + 2 l u, and the weights
      A = (N1 - i N2)/2, C = (N1 + i N2)/2.
  J4  h77 (read in full): Lemma 1 (q = n^2 - l^2 is 0 or >= S^(-c)), U_b = {n^2 = l^2, N2 = 0},
      and n^2 + l^2 = rho^2 >= mu.
  J5  Leaf r2-g6b-uniform-reciprocal-bound-descent (read in full): Statement R and the toy.
  J6  Leaf r3-k9-uc-ub-order-ten-pole-not-in-span (read in full): F10, the R^-9 coefficient
      -105 N1 n^4, and the four gaps.
  J7  Leaf r3-k9-uc-ub-order-ten-row-J5 (read in full): the level N(j)+4 = N(j+1)+1, the rows
      R7c (pole 4) and O7 (pole 5) at Delta 7, and the b = 1, d = 1 Laurent bound pole <= 8.
  J8  Leaf r2-g6b-order-seven-row (read in full): Proposition 7 and the moving-chart argument,
      which excludes the band |n^2 - l^2| >= mu s^theta for every theta < 2.
Exact arithmetic only.  No float run.
"""

from chemlean import *

# ---- A. the complex coefficient identities at u = +-i -----------------------------------------


@theorem
def real_part_of_w_fourth():
    """Re((n + i l)^4) = n^4 - 6 n^2 l^2 + l^4 = (n^2 - l^2)^2 - 4 n^2 l^2."""
    n, ell = unknown("n"), unknown("ell")
    return show((n**2 - ell**2) ** 2 - 4 * n**2 * ell**2 == n**4 - 6 * n**2 * ell**2 + ell**4)


@theorem
def imag_part_of_w_fourth():
    """Im((n + i l)^4) = 4 n l (n^2 - l^2)."""
    n, ell = unknown("n"), unknown("ell")
    return show(4 * n * ell * (n**2 - ell**2) == 4 * n**3 * ell - 4 * n * ell**3)


@theorem
def re_w_fourth_on_u_b():
    """On U_b (l^2 = n^2): Re w^4 = (n^2 - l^2)^2 - 4 n^2 l^2 = -4 n^4."""
    n2, l2 = unknown("n2"), unknown("l2")
    with given(n2 == l2, example=[n2 == 1 / 4, l2 == 1 / 4]):
        return show((n2 - l2) ** 2 - 4 * n2 * l2 == -4 * n2**2)


@theorem
def order_six_pair_vanishes_on_u_b():
    """P+ = (n^2 - l^2) N1 + 2 n l N2 and P- = (n^2 - l^2) N1 - 2 n l N2 both vanish when
    n^2 = l^2 and N2 = 0.  This is the order-six degeneration on U_b."""
    n, ell, N1, N2 = unknown("n"), unknown("ell"), unknown("N1"), unknown("N2")
    with given(n**2 == ell**2, N2 == 0, example=[n == 1 / 2, ell == 1 / 2, N1 == 3 / 4, N2 == 0]):
        return show((n**2 - ell**2) * N1 + 2 * n * ell * N2 == 0) and show(
            (n**2 - ell**2) * N1 - 2 * n * ell * N2 == 0
        )


@theorem
def order_ten_function_on_u_b():
    """With F10 = [9 R^4 - 90 Y3^2 R^2 + 105 Y3^4] / (64 R^9), A = C = N1/2 and l = n on U_b,
    32 (F10(u) + F10(-u)) R^9 = (9 - 90 n^2 + 105 n^4) R^4 + 1680 n^4 (R-1)(R-2)^2,
    where Y+- = n (1-u^2) +- 2 n u and R = 1 + u^2."""
    u, n = unknown("u"), unknown("n")
    R = 1 + u**2
    Yp = n * (1 - u**2) + 2 * n * u
    Ym = n * (1 - u**2) - 2 * n * u
    lhs = (18 * R**4 - 90 * (Yp**2 + Ym**2) * R**2 + 105 * (Yp**4 + Ym**4)) / 2
    rhs = (9 - 90 * n**2 + 105 * n**4) * R**4 + 1680 * n**4 * (R - 1) * (R - 2) ** 2
    return show(lhs == rhs)


@theorem
def order_ten_leading_coefficient():
    """At R = 0 the factor (R-1)(R-2)^2 equals -4, so the R^-9 coefficient of the U_b function is
    1680 * (-4) / 64 = -105 times N1 n^4 (after dividing by N1)."""
    return show(1680 * (-4) / 64 == -105)


# ---- B. Q10 is nonzero on all of U_b -----------------------------------------------------------


@theorem
def q10_bound_squared():
    """On U_b: n^2 = rho^2 / 2 >= mu / 2 and N1^2 = 1 - n^2 >= 1/2.  So
    (4 n^4 N1)^2 = 16 n^8 N1^2 >= 8 (mu/2)^4 = mu^4 / 2."""
    n2, s1, mu = unknown("n2"), unknown("N1sq"), unknown("mu", above=0)
    with given(
        n2 >= mu / 2, n2 <= 1 / 2, s1 >= 1 / 2, mu <= 1, example=[n2 == 1 / 2, s1 == 1, mu == 1]
    ):
        return show(16 * n2**4 * s1 >= 8 * (mu / 2) ** 4)


@theorem
def q10_is_nonzero_on_u_b():
    """Q10 = -4 n^4 N1 is nonzero on U_b: with n^2 >= mu/2 > 0 and N1^2 >= 1/2,
    (4 n^4 N1)^2 = 16 n^8 N1^2 > 0."""
    n2, s1, mu = unknown("n2"), unknown("N1sq"), unknown("mu", above=0)
    with given(n2 >= mu / 2, s1 >= 1 / 2, mu <= 1, example=[n2 == 1 / 2, s1 == 1, mu == 1]):
        return show(16 * n2**4 * s1 > 0)


@theorem
def mass_moment_nonzero_example():
    """alpha = 3/5, gamma = 2/5: M_(p+4) mod p = alpha gamma (alpha^2 - gamma^2)(alpha^2 + gamma^2)
    = (3/5)(2/5)(1/5)(13/25) is nonzero, so the order-ten fixed scalar is nonzero for this ratio
    (off the finitely many excluded primes)."""
    a, g = 3 / 5, 2 / 5
    return show(a * g * (a**2 - g**2) * (a**2 + g**2) != 0)


@theorem
def double_tide_pole_below_ten():
    """The rivals of the top pole sit strictly below it.  The single tide has pole 9; the b = 1,
    d = 1 fixed rows have pole at most 8 (J7 sec 8); R7c has pole 4 and O7 has pole 5 (J7 sec 7).
    So 9 is above every rival: 8 < 9, 5 < 9, 4 < 9."""
    return show(8 < 9) and show(5 < 9) and show(4 < 9)


# ---- C. the rescaled descent coordinate is bounded ---------------------------------------------


@theorem
def rescaled_coordinate_is_bounded():
    """If |q| >= s^e > 0 and w' = s^e w = s^e / q, then |w'| <= 1."""
    q, se = unknown("q"), unknown("se")
    with given(q > 0, se > 0, q >= se, example=[q == 1, se == 1]):
        return show(se / q <= 1)


@theorem
def height_scaling_concrete():
    """Note 125 has S = s^(-2).  For s = 1/2, S = 4 and S^(-1) = 1/4 = s^2; a height exponent c
    in S-units becomes 2c in s-units.  So eps = 2 c_H."""
    return show((4) ** -1 == (1 / 2) ** 2) and show((1 / 4) ** -1 == 2**2)


@theorem
def band_to_residual_exponent():
    """r2 Proposition 7 excludes |n^2 - l^2| >= mu s^theta for every theta < 2, i.e. every
    |n^2 - l^2| >= mu S^(-theta/2).  The residual is |n^2 - l^2| = o(s^(2-eps)) = o(S^(-1+eps))
    for every eps > 0.  In S-units the excluded band reaches the exponent 1 from below."""
    theta = unknown("theta")
    with given(theta < 2, theta >= 0, example=[theta == 1]):
        return show(theta / 2 < 1) and show(theta < 2)


@theorem
def toy_tie_for_reciprocal():
    """The r2 toy with a = 2: s = 1/2, y = s^2 = 1/4, w = 1/y = 4, F = y - s^2 = 0, s^2 w = 1.
    One division by s^2 costs one w, so eps * gamma = 2 * (1/2) = 1 and the net exponent is zero.
    This is why (R2) fails when the reciprocal sits inside the series; by J-Rec it does not."""
    return (
        show((1 / 2) ** 2 == 1 / 4)
        and show((1 / 4) * 4 == 1)
        and show((1 / 2) ** 2 * 4 == 1)
        and show(2 * (1 / 2) == 1)
    )


# ---- D. the level arithmetic and pole ordering of the parent strategy --------------------------


@theorem
def level_shift_order_ten():
    """N(j) = 2p + 6 + 3j, so N(j) + 4 = N(j+1) + 1: the order-ten single tide sits one p-adic
    level below the order-seven equation at index j+1."""
    p, j = unknown("p"), unknown("j")
    return show((2 * p + 6 + 3 * j) + 4 == (2 * p + 6 + 3 * (j + 1)) + 1)


@theorem
def pole_order_ordering():
    """At u = +-i the order-ten pole (9) is above the order-seven O7 pole (5), which is above
    R7c's pole (4)."""
    return show(9 > 5) and show(5 > 4)


# ---- E. what is not shown ----------------------------------------------------------------------


@theorem
def the_rescaled_groebner_degree_does_not_grow():
    """(R2).  In the ring A_0' = A_0[w'] / (q w' - s^eps) with a total-degree-first monomial
    order, the two terms of q w' - s^eps have total degrees 2 and eps; reducing by the larger one
    gives the smaller, so no division raises the total degree.  The note-125 dimension count then
    gives remainders of degree O((l + C_1 k)^(d0-2)) against l^(d0) unknowns, independent of eps.
    This Groebner bookkeeping rests on J-Rec and is a hand join, not a machine check; it is the
    remaining content of (R2)."""
    return sorry(
        "(R2): the Groebner reduction by q w' - s^eps does not raise total degree, so the "
        "note-125 dimension count is unchanged.  Steps: J-Rec (J_j carries no reciprocal of q), "
        "and the leading-term comparison deg(q w') = 2 versus deg(s^eps) = eps.  Hand join; "
        "the r2 leaf left it as a condition (its sec 5)."
    )


@theorem
def the_rival_rows_have_pole_at_most_eight():
    """Every other row of the top equation at Delta <= 10 has pole order <= 8 at u = +-i: the
    b = 1, d = 1 fixed rows of the order-six tide (J7 sec 8, shown at two U_b/generic points
    only), the a > 0 rows of note 129 sec 7 (J7 sec 9 sorry 3), and the arc variations of the
    lower rows (J7 sec 9 sorry 4).  With this, the single tide's R^-9 pole Q10 is unmatched, and
    (R1) holds on the residual U_b'.  Not shown in general."""
    return sorry(
        "the b = 1, d = 1 Laurent bound pole <= 8 is proved at two points only "
        "(the_variation_rows_cancel_at_every_point of the J5 leaf); the a > 0 rows and the arc "
        "variations are not pole-counted at all.  Given these, Q10's R^-9 pole is unmatched."
    )


@theorem
def the_order_seven_scalars_vanish_one_by_one():
    """For the finite-order (selected-prime) route, the p^j equation at t-degree l(N(j)+4) exists
    only after the Delta-7 scalars of O7 (pole 5) and R7c (pole 4) vanish mod p one by one.  On an
    exact U_b arc their functions are R7c's signed sum and O7's Duhamel integral; their
    independence is asserted in the J5 and r2 order-seven-row leaves but not proved, and on a
    sequence approaching U_b the order-six D row's arc variation competes at t-order ord(q).  Not
    shown.  This step is not needed for the pointwise comparison on exact U_b."""
    return sorry(
        "the level j+1 vanishing: O7 (pole 5) and R7c (pole 4) are isolated by pole order on an "
        "exact U_b arc, but their independence, and the competition with the order-six arc "
        "variation on a sequence approaching U_b, are not shown."
    )


@main
def report():
    print("U_b: order-six P+- = 0, order-ten Q10 = -4 n^4 N1 != 0, |Q10|^2 >= mu^4/2")
    print("rivals: b=1,d=1 pole<=8 (two points), a>0 and arc variations open")
    print("rescaled w' = s^eps w is bounded by 1; (R2) reduced to its Groebner step")
    print("open: Groebner degree step; rival-row pole bound; order-seven sequential vanishing")
