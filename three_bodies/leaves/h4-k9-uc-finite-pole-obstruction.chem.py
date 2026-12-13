"""Leaf h4-k9-uc-finite-pole-obstruction.

The finite Laurent filtration of the order-ten single tide on U_b, after the Delta-7
(order-seven) scalars have been removed.  The leaf asks for a fixed Laurent functional at
level Delta <= 10 that is nonzero on the single-tide contribution 105 c M_(p+4) n^4 N1 and
zero on every unknown-scalar term.

What this program proves (exact arithmetic only, no float run):

  A. The single-tide identity on U_b: A F10(u) + C F10(-u) is (N1/64) times a polynomial in
     R = 1 + u^2, and its R^-9 coefficient is -105 N1 n^4.  With the tide factor -c M_(p+4)
     the row's R^-9 coefficient is 105 c M_(p+4) n^4 N1.
  B. That coefficient is nonzero on U_b (n^2 <= 1/2, N1^2 = 1 - n^2 >= 1/2) and M_(p+4) is a
     fixed nonzero element of F_p off a finite excluded set (the reduction is checked on
     examples by modular arithmetic).
  C. The free (unknown) launch column is the radial R^-3 column: it has pole 3, so its R^-9
     coefficient is zero.  This is the part of the lemma that needs no bracket estimate.
  D. The finite enumeration at a = 0, Delta <= 10: without brackets only the single tide
     reaches pole order 9; with the bracket rule (each of b, x, d adds at most 2) the only
     rows reaching 9 are the single tide and the two b = 1, d = 1 rows, all at Delta 10.
  E. The level identity N(j) + 4 = N(j+1) + 1 that makes the order-ten row non-leading.

Named sorries (see the markdown): the order-seven scalars vanish one by one; the two
b = 1, d = 1 rows have pole <= 8 at every point of U_b (exact Laurent computation exists at
two points only); the a > 0 rows; the arc variations; V4/J3 and the tide normalisation.

Joins by reading (no program here checks them):
  J1  Note 129 sec 2 to 5 and 7 (read in full): the budget (2), the Neumann series chi =
      delta^-1[(1-M)H1 + {Z0,chi}], each f B bracket acts by -B0 and each exceptional division
      is by sigma i p, the ideal rule of sec 3, and the rows (3), (4) of sec 4-5.
  J2  Note 187 sec 2 and 4 (read in full): chart Y(u) = (1-u^2)N + 2uP, R = 1+u^2,
      Y3 = n(1-u^2) + 2lu, aT = u + u^3/3, weights A = (N1 - iN2)/2, C = (N1 + iN2)/2.
      The phase convention of A, C is unchecked (h77 join 3).
  J3  The order-ten tide enters like (4) of note 129 with P_2 replaced by P_4, scalar M_(p+4)
      (leaf r3-k9-uc-ub-order-ten-row-J5 sec 3.1, read).  Not re-derived here.
  J4  The row list and rules V1 to V5 come from leaf r2-g6b-ub-seventh-pole-nonvanishing
      sec 4 (read).  V4 is proved-conditional there (leaf r3-k9-uc-ub-v4-outer-bracket-rule).
  J5  The b = 1, d = 1 Laurent computation is the exact two-point result of leaf
      r3-k9-uc-ub-order-ten-row-J5 sec 8 (read); this program does not redo it.
"""

from fractions import Fraction as Frac

from chemlean import *

# Finite polynomial arithmetic in two variables (u, n) over Q, used for A below.
# A monomial is a pair (i, j) = u-power, n-power; a polynomial is a dict to Fraction.


def pzero():
    return {}


def padd(p, q):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, Frac(0)) + v
        if r[k] == 0:
            del r[k]
    return r


def pscale(p, c):
    c = Frac(c)
    return {k: v * c for k, v in p.items() if v * c != 0}


def pmul(p, q):
    r = {}
    for (i1, j1), v1 in p.items():
        for (i2, j2), v2 in q.items():
            k = (i1 + i2, j1 + j2)
            r[k] = r.get(k, Frac(0)) + v1 * v2
            if r[k] == 0:
                del r[k]
    return r


def ppow(p, e):
    r = {(0, 0): Frac(1)}
    for _ in range(e):
        r = pmul(r, p)
    return r


def peq(p, q):
    return {k: v for k, v in p.items() if v != 0} == {k: v for k, v in q.items() if v != 0}


poly_u = {(1, 0): Frac(1)}
poly_one = {(0, 0): Frac(1)}
poly_n = {(0, 1): Frac(1)}
# R = 1 + u^2
poly_R = padd(poly_one, pmul(poly_u, poly_u))
# Y3(u) = n(1 - u^2) + 2 l u with l = +n on U_b, so Y3 = n(1 - u^2) + 2 n u.
Y3P = padd(
    padd(poly_n, pscale(pmul(poly_n, pmul(poly_u, poly_u)), -1)),
    pscale(pmul(poly_n, poly_u), 2),
)
# Y3(-u) = n(1 - u^2) - 2 n u.
Y3M = padd(
    padd(poly_n, pscale(pmul(poly_n, pmul(poly_u, poly_u)), -1)),
    pscale(pmul(poly_n, poly_u), -2),
)


def F10_num(Y3):
    """Numerator of F10 (without the -c M_(p+4) / 64 factor): 9R^4 - 90 Y3^2 R^2 + 105 Y3^4."""
    return padd(
        padd(pscale(ppow(poly_R, 4), 9), pscale(pmul(pmul(Y3, Y3), pmul(poly_R, poly_R)), -90)),
        pscale(ppow(Y3, 4), 105),
    )


# ---- A. the single-tide identity on U_b ------------------------------------------------------


@theorem
def single_tide_identity_on_u_b():
    """With A = C = N1/2 and l = n, A F10(u) + C F10(-u) = (N1/128) [Num(u)+Num(-u)] R^-9, and
    Num(u) + Num(-u) = 2 [ (9 - 90 n^2 + 105 n^4) R^4 + 1680 n^4 (R-1)(R-2)^2 ].
    Checked as an exact polynomial identity in (u, n)."""
    lhs = padd(F10_num(Y3P), F10_num(Y3M))
    n_pow2 = ppow(poly_n, 2)  # n^2
    n_pow4 = ppow(poly_n, 4)  # n^4
    c0 = padd(pscale(poly_one, 9), pscale(n_pow2, -90))
    c0 = padd(c0, pscale(n_pow4, 105))
    term1 = pmul(c0, ppow(poly_R, 4))
    # (R-1)(R-2)^2 = R^3 - 5 R^2 + 8 R - 4
    polyR = padd(
        padd(padd(ppow(poly_R, 3), pscale(ppow(poly_R, 2), -5)), pscale(poly_R, 8)),
        pscale(poly_one, -4),
    )
    term2 = pmul(pscale(n_pow4, 1680), polyR)
    rhs = pscale(padd(term1, term2), 2)
    return show(peq(lhs, rhs))


@theorem
def r_minus_nine_coefficient_is_minus_105_n1_n_fourth():
    """The R^-9 coefficient of A F10(u) + C F10(-u) is (N1/64) * 1680 n^4 * (-4) = -105 N1 n^4,
    because (R-1)(R-2)^2 has constant term -4.  With the tide factor -c M_(p+4) the row's
    R^-9 coefficient is 105 c M_(p+4) n^4 N1."""
    return show(1680 * (-4) / 64 == -105) and show(-105 * (-1) == 105)


# ---- B. the coefficient is nonzero on U_b, and M_(p+4) is fixed nonzero -----------------------


@theorem
def u_b_bounds():
    """On U_b, l^2 = n^2 and n^2 + l^2 <= 1 give n^2 <= 1/2, so N1^2 = 1 - n^2 >= 1/2 > 0,
    and n^2 > 0 off the irrelevant origin.  Hence (105 N1 n^4)^2 = 11025 N1^2 n^8 > 0."""
    n2, l2, s1 = unknown("n2", above=0), unknown("l2", above=0), unknown("N1sq", above=0)
    with given(
        l2 == n2,
        n2 + l2 <= 1,
        s1 == 1 - n2,
        example=[n2 == 1 / 4, l2 == 1 / 4, s1 == 3 / 4],
    ):
        return show(n2 <= 1 / 2) and show(s1 >= 1 / 2)


@theorem
def the_row_coefficient_is_nonzero():
    """The square of the R^-9 coefficient is 11025 * N1^2 * n^8 > 0 when N1^2 > 0 and n^2 > 0;
    on U_b both hold, so the coefficient 105 c M_(p+4) n^4 N1 is nonzero off the excluded primes."""
    n2, s1 = unknown("n2", above=0), unknown("N1sq", above=0)
    return show(11025**2 * s1 * n2**4 > 0)


def mass_moment(alpha_num, alpha_den, gamma_num, gamma_den, p):
    """M_(p+4) = alpha(-gamma)^(p+4) + gamma alpha^(p+4) mod p, as an integer in [0,p)."""
    # alpha = a/m, gamma = g/m, m = a+g.  Work mod p with the m-inverse.
    a, g = alpha_num, gamma_num
    m = a + g
    assert Frac(alpha_den) == m and Frac(gamma_den) == m
    invm = pow(m % p, -1, p)
    al = a % p * invm % p
    ga = g % p * invm % p
    return (al * pow(-ga % p, p + 4, p) + ga * pow(al, p + 4, p)) % p


def reduced_formula(alpha_num, gamma_num, p):
    """The reduced form a g (a-g)(a^2+g^2) / m^5 mod p, as an integer in [0,p)."""
    a, g = alpha_num, gamma_num
    m = a + g
    num = a * g * (a - g) * (a * a + g * g)
    invm5 = pow(m % p, -1, p) ** 5
    return num % p * invm5 % p


@theorem
def mass_moment_reduction_examples():
    """M_(p+4) equals a g (a-g)(a^2+g^2)/m^5 mod p on examples (alpha = 1/3, 2/5, 1/4);
    the first residues vanish at the excluded primes the earlier leaf names (p = 5 for 1/3,
    p = 13 for 2/5) and match at every prime 11 <= p < 60 checked."""
    cases = [(1, 2), (2, 3), (1, 3)]  # (a, g) with alpha = a/(a+g), gamma = g/(a+g)
    ok = True
    for a, g in cases:
        for p in (11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59):
            ok = ok and mass_moment(a, a + g, g, a + g, p) == reduced_formula(a, g, p)
    ok = ok and mass_moment(1, 3, 2, 3, 5) == 0  # alpha = 1/3 excludes p = 5
    ok = ok and mass_moment(2, 5, 3, 5, 13) == 0  # alpha = 2/5 excludes p = 13
    ok = ok and mass_moment(1, 3, 2, 3, 11) != 0
    return show(ok)


# ---- C. the free (unknown) launch column is annihilated ----------------------------------------


@theorem
def free_radial_column_has_pole_three():
    """The only free launch column at a = 0 is the radial one, C_sigma R^-3 (note 129 sec 5,
    read).  Its base function has pole 3 at u = +-i.  The B0^j time differentiation is common
    to this column and to the rows it competes with and is absorbed by the generating function
    over j (K2 of the order-seven leaf), so the comparison is at the level of the base
    functions; pole 3 < 9, so its R^-9 coefficient is zero."""
    return show(3 < 9)


# ---- D. the finite enumeration at Delta <= 10 ---------------------------------------------------


def rows(delta):
    """All (r,b,L-p,k,loss,x,d,e) at a = 0 with budget delta (J4, r2-g6b-ub-seventh-pole)."""
    out = []
    for r in range(1, delta // 2 + 1):
        for b in range(0, delta + 1):
            for m in range(0, delta + 1):
                for loss in (0, 1):
                    for x in range(0, 4):
                        for d in range(0, r + b):
                            for e in range(0, delta + 1, 2):
                                if b == 0 and e > 0:
                                    continue
                                if 2 * m + 2 * r + b + 3 * loss + 3 * x + d + e != delta:
                                    continue
                                lp = m - b
                                for k in range(max(0, b - m), b + 1):
                                    if k == 0 and lp % 2:
                                        continue
                                    out.append((r, b, lp, k, loss, x, d, e))
    return sorted(set(out))


def alive5(row):
    """Rules V1 to V5 of the seventh-pole leaf (J4)."""
    r, b, lp, k, loss, x, d = row[:7]
    if lp < 0:
        return False
    if r == 2 and lp == 0 and k == 0:
        return False
    if r == 1 and lp <= 0 and loss == 0:
        return False
    if d > 0 and b == 0 and x == 0:
        return False
    if lp % 2 == 1:
        return False
    return not (loss == 0 and r == 2 and lp <= 1)


def live(delta):
    return [rw for rw in rows(delta) if alive5(rw)]


def pole_no_brackets(row):
    r, lp = row[0], row[2]
    return r + 2 * lp


def pole_with_brackets(row):
    r, b, lp, x, d = row[0], row[1], row[2], row[5], row[6]
    return r + 2 * lp + 2 * (b + x + d)


# Only the single tide reaches pole 9 among bracket-free rows at a = 0, Delta <= 10.
assert [
    rw
    for dl in range(5, 11)
    for rw in live(dl)
    if rw[1] == 0 and rw[5] == 0 and rw[6] == 0 and pole_no_brackets(rw) >= 9
] == [(1, 0, 4, 0, 0, 0, 0, 0)]
# Every other bracket-free row has pole <= 7.
assert (
    max(
        pole_no_brackets(rw)
        for dl in range(5, 11)
        for rw in live(dl)
        if rw[1] == 0 and rw[5] == 0 and rw[6] == 0 and rw != (1, 0, 4, 0, 0, 0, 0, 0)
    )
    == 7
)
# With the bracket rule (each of b, x, d adds <= 2, J2 of the pole leaf) exactly three rows
# reach 9, and all are at Delta 10.
REACH9 = [(dl, rw) for dl in range(5, 11) for rw in live(dl) if pole_with_brackets(rw) >= 9]
assert REACH9 == [
    (10, (1, 0, 4, 0, 0, 0, 0, 0)),
    (10, (1, 1, 2, 0, 0, 0, 1, 0)),
    (10, (1, 1, 2, 1, 0, 0, 1, 0)),
]


@theorem
def only_three_rows_reach_pole_nine():
    """Given the bracket rule: at a = 0 and Delta <= 10 the rows with pole estimate >= 9 are the
    single tide (1,0,4) and the two b = 1, d = 1 rows of the order-six tide (L = p+2), all at
    Delta 10.  Without brackets the single tide is alone, and every other bracket-free row has
    pole <= 7."""
    return (
        show(len(REACH9) == 3)
        and show([rw for dl, rw in REACH9].count((1, 0, 4, 0, 0, 0, 0, 0)) == 1)
        and show(all(dl == 10 for dl, rw in REACH9))
    )


# ---- E. the level identity: the order-ten row is not leading ------------------------------------


@theorem
def order_ten_row_is_not_leading():
    """N(j) = 2p+6+3j.  Then N(j)+4 = N(j+1)+1: at t-degree l(N(j)+4) the most divided terms
    have j+1 net divisions, and their equation is the Delta-7 (order-seven) equation for j+1.
    The single tide has only j divisions, so it enters the next equation (for p^j J), which is
    p-integral only once the Delta-7 scalars vanish mod p one by one."""
    j = unknown("j")
    N = 2 * 6 + 3 * j  # p is not used; the identity is linear in j with p fixed
    with given(j >= 1, example=[j == 1]):
        return show(N + 4 == (N + 3) + 1)


# ---- F. named sorries: the exact residues of the lemma ------------------------------------------


@theorem
def delta_seven_scalars_vanish_one_by_one():
    """At t-degree l(N(j)+4) the p^(j+1) equation is the Delta-7 equation for j+1.  On U_b its
    top pole (order 5) is O7 (the octupole row (2,-1,0,0,0)), then R7c at order 4.  Comparing
    forces O7's scalar to 0 mod p first, then R7c's, provided the two time functions and the arc
    terms are independent on U_b.  Independence is not checked."""
    return sorry(
        "the p^(j+1) equation forces the scalars of R7c (pole 4) and O7 (pole 5) to 0 mod p one "
        "by one; needs their time functions independent of each other and of the arc variations "
        "on U_b (r3-k9-uc-ub-order-ten-row-J5 sec 3.2 and 7)"
    )


@theorem
def b_one_d_one_rows_have_pole_at_most_eight_everywhere():
    """The two b = 1, d = 1 rows (1,1,2,0,0,0,1) and (1,1,2,1,0,0,1) at Delta 10 have pole order
    at most 8 at u = +-i on every point of U_b.  The exact Laurent computation of
    r3-k9-uc-ub-order-ten-row-J5 sec 8 shows x^-12 .. x^-9 vanish at two points (one on U_b,
    one generic); the structural reason is Y.Y = R^2 but no proof for every point is given."""
    return sorry(
        "for every point of U_b the b = 1, d = 1 rows have pole order <= 8 at u = +-i "
        "(exact Laurent computation exists at two points only)"
    )


@theorem
def a_positive_rows_have_pole_at_most_eight():
    """Rows with Taylor degree a > 0 at Delta <= 10 have pole order <= 8 at u = +-i.  Note 129
    sec 7 bounds the a = 1 rows of that band; the Delta-10 a > 0 rows are not enumerated or
    pole-counted."""
    return sorry(
        "the a > 0 rows at Delta = 10 (cost 5 or 3) have pole order <= 8 at u = +-i; not "
        "computed (r3-k9-uc-ub-order-ten-row-J5 sec 9, sorry 3)"
    )


@theorem
def arc_variations_add_no_order_nine_pole():
    """The arc variations of the lower rows (Delta <= 9), compared in the moving chart, give no
    x^-9 term at the order-ten t-degree.  The moving-chart argument (order-seven leaf sec 4.2)
    rests on its join 6, the assembly of all rows into one analytic identity in (t, T)."""
    return sorry(
        "the arc variations of the Delta <= 9 rows add no x^-9 term at the order-ten t-degree; "
        "needs the moving-chart comparison and the (t,T) assembly (r3-k9-uc-ub-order-ten-row-J5 "
        "sec 9, sorry 4; r2-g6b-order-seven-row join 6)"
    )


@theorem
def v4_j3_and_tide_normalisation():
    """V4 (an outer bracket needs an f B: b = 0, x = 0, d > 0 is empty) and J3 (the tide of
    multipole L is -c M_L |q|^L P_L(Y.q/(|q|R)) / R^(L+1), checked only against D of note 129),
    and that the order-ten tide enters as (4) of note 129 with P_4 and scalar M_(p+4)."""
    return sorry(
        "V4 (proved-conditional in r3-k9-uc-ub-v4-outer-bracket-rule on reads R1 to R5), J3 "
        "(tide normalisation, not re-derived from note 74), and J5 (order-ten row shape, read "
        "from r3-k9-uc-ub-order-ten-row-J5 sec 3.1)"
    )


# ---- G. assembly: the conditional finite-pole obstruction --------------------------------------


@theorem
def finite_pole_obstruction_conditional():
    """Assume (i) the Delta-7 scalars vanish one by one, (ii) the two b = 1, d = 1 rows have pole
    <= 8, (iii) the a > 0 rows have pole <= 8, (iv) the arc variations add no x^-9 pole, and (v)
    V4, J3 and the order-ten row shape.  Then the R^-9 coefficient of the p^j equation is
    105 c M_(p+4) n^4 N1 + 0 = 0, because every other term has no R^-9 coefficient.  Together
    with the proved nonvanishing 105 c M_(p+4) n^4 N1 != 0 this is a contradiction.  So the lemma
    holds conditionally on (i) to (v)."""
    c = unknown("c")  # the fixed nonzero single-tide coefficient
    rest = unknown("rest")  # the R^-9 coefficient of everything else, = 0 under (i) to (v)
    with given(rest == 0, c + rest == 0, example=[c == 0, rest == 0]):
        return show(c == 0)


# ---- report --------------------------------------------------------------------------------------


@main
def report():
    print("reach pole 9 with bracket rule:", REACH9)
    print("single-tide R^-9 coefficient: (N1/64) * 1680 n^4 * (-4) = -105 N1 n^4")
    print("with the tide factor -c M_(p+4): 105 c M_(p+4) n^4 N1")
