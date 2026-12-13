"""Leaf r3-k9-uc-ub-order-ten-pole-not-in-span.

Is the R^-9 pole of the order-ten single tide, at u = +-i on U_b, outside the span S of the
lower-order unknown-scalar functions?  This file splits that into pieces and proves the ones
that are algebra or finite enumeration.  The rest are named sorries.

Joins by reading (no program here checks them; the markdown beside this file lists them in full):
  J1  Note 187 sec 4 and note 129 sec 5 (read): the contradiction is a coefficient comparison of
      the top pole at u = +-i, between a fixed-scalar function and a span of functions of lower
      pole order.
  J2  Leaf r2-g6b-ub-seventh-pole-nonvanishing (read): the row budget Delta, the rules V1 to V5,
      the order-ten function F10 = [9 R^4 - 90 Y3^2 R^2 + 105 Y3^4] / (64 R^9) and its pole pair
      Q10+- = -4 n^4 N1 on U_b.  Its own joins J3 (Legendre drop) and J5 (the row is the P_4
      version of 129 (4)) are inherited, not checked.
  J3  The pole-order estimate for a row, pole <= r + 2 (L-p) + 2 (b + x + d), is a weight count
      by hand (leaf r2-g6b-ub-seventh-pole-nonvanishing sec 4 item 2).  Not a theorem here.
Exact arithmetic only.  No float run.
"""

from chemlean import *

# ---- A. the explicit bound on U_b ------------------------------------------------------------


@theorem
def u_b_has_n_squared_at_most_one_half():
    """On U_b, l^2 = n^2 and n^2 + l^2 <= 1, so n^2 <= 1/2 and N1^2 = 1 - n^2 >= 1/2."""
    n2, l2 = unknown("n2"), unknown("l2")
    with given(l2 == n2, n2 + l2 <= 1, n2 >= 0, example=[n2 == 0, l2 == 0]):
        return show(n2 <= 1 / 2) and show(1 - n2 >= 1 / 2)


@theorem
def q10_on_u_b_is_at_least_two_root_two_n_to_the_fourth():
    """(4 n^4 N1)^2 = 16 n^8 N1^2 >= 8 n^8, i.e. 4 n^4 |N1| >= 4 n^4 sqrt(1 - n^2) >= 2 sqrt 2 n^4,
    when N1^2 = 1 - n^2 >= 1/2.  Here n8 stands for n^8 >= 0."""
    n8, s1 = unknown("n8"), unknown("N1sq")
    with given(n8 >= 0, s1 >= 1 / 2, example=[n8 == 1, s1 == 1]):
        return show(16 * n8 * s1 >= 8 * n8, using=[n8 * (s1 - 1 / 2)])


@theorem
def q10_on_u_b_beats_the_general_bound():
    """On U_b with |nl| = n^2 >= mu, 0 < mu <= 1/2: n^4 >= mu^2, so Q10^2 >= 8 mu^4 and
    sqrt 8 mu^2 >= max-bound min(mu^2/2, 3 mu^3/2) (squared: 8 mu^4 >= mu^4/4 and
    8 mu^4 >= 9 mu^6/4).  So on exact U_b the bound is far from sharp: it is 2 sqrt 2 mu^2."""
    n2, mu = unknown("n2"), unknown("mu", above=0)
    with given(n2 >= mu, mu <= 1 / 2, example=[n2 == 1 / 2, mu == 1 / 2]):
        n4 = show(n2**2 >= mu**2, using=[(n2 - mu) * (n2 + mu)])
        return (
            n4
            and show(8 * n2**4 >= 8 * mu**4, using=[(n2**2 - mu**2) * (n2**2 + mu**2)])
            and show(8 * mu**4 >= mu**4 / 4)
            and show(8 * mu**4 >= 9 * mu**6 / 4, using=[mu**4 * (1 / 4 - mu**2)])
        )


@theorem
def top_coefficient_of_f10_on_u_b():
    """F10 on U_b (A = C = N1/2, l = n) is N1/64 [ c0 R^-5 + 1680 n^4 (R-1)(R-2)^2 R^-9 ].  At R = 0
    the factor (R-1)(R-2)^2 is -4, so the R^-9 coefficient is 1680 * (-4) / 64 = -105 times N1 n^4."""
    return show(1680 * (-4) / 64 == -105)


# ---- B. the comparison step -------------------------------------------------------------------


@theorem
def top_pole_cannot_be_matched_by_lower_pole_terms():
    """If every member of S has pole order <= 8 at u = +-i (coefficient s_i of R^-9 is zero) and the
    constant has none, then the R^-9 coefficient of  F10 + sum c_i s_i-functions = const  reads
    c = 0 with c = -105 N1 n^4.  So c != 0 contradicts the equation.  This is J1, made linear."""
    c, s1, s2, s3 = (unknown(k) for k in ("c", "s1", "s2", "s3"))
    with given(s1 == 0, s2 == 0, s3 == 0, c + s1 + s2 + s3 == 0,
               example=[c == 0, s1 == 0, s2 == 0, s3 == 0]):
        return show(c == 0)


@theorem
def top_coefficient_is_nonzero_on_u_b():
    """c = -105 N1 n^4 != 0 on U_b: N1^2 >= 1/2 > 0 and n^2 >= mu > 0."""
    n2, s1 = unknown("n2", above=0), unknown("N1sq", above=0)
    return show(105**2 * s1 * n2**2 > 0)


# ---- C. finite enumeration: which rows can reach pole order 9 ---------------------------------


def rows(delta):
    """All (r,b,L-p,k,loss,x,d,e) at a = 0 with budget exactly delta (budget as in the leaf
    r2-g6b-ub-seventh-pole-nonvanishing)."""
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
    """V1 to V5 (J2)."""
    r, b, lp, k, loss, x, d, e = row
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
    if loss == 0 and r == 2 and lp <= 1:
        return False
    return True


def pole_without_brackets(row):
    r, b, lp, k, loss, x, d, e = row
    return r + 2 * lp


def pole_with_brackets(row):
    r, b, lp, k, loss, x, d, e = row
    return r + 2 * lp + 2 * (b + x + d)


def live(delta):
    return [rw for rw in rows(delta) if alive5(rw)]


def reach_nine(rule):
    return [(dl, rw) for dl in range(5, 11) for rw in live(dl) if rule(rw) >= 9]


# Rigorous given J3 with no brackets: the single tide is the only row of order nine.
assert [rw for dl in range(5, 11) for rw in live(dl) if rw[1] == 0 and rw[5] == 0 and rw[6] == 0
        and pole_without_brackets(rw) >= 9] == [(1, 0, 4, 0, 0, 0, 0, 0)]
# With brackets each adding 2 (a guess, J3): three rows, all at Delta = 10.
assert reach_nine(pole_with_brackets) == [
    (10, (1, 0, 4, 0, 0, 0, 0, 0)),
    (10, (1, 1, 2, 0, 0, 0, 1, 0)),
    (10, (1, 1, 2, 1, 0, 0, 1, 0)),
]
# The order-ten single tide has the largest pole at every lower budget: nothing below 10 reaches 9.
assert all(dl == 10 for dl, rw in reach_nine(pole_with_brackets))
# Unknown-scalar rows at Delta <= 10 with b = x = d = 0 (r + 2 m, V1-V5): at most 7.
assert max(pole_without_brackets(rw) for dl in range(5, 11) for rw in live(dl)
           if rw[1] == 0 and rw[5] == 0 and rw[6] == 0 and rw != (1, 0, 4, 0, 0, 0, 0, 0)) == 7


@theorem
def only_three_rows_can_reach_pole_nine():
    """Given J3 (each of b, x, d adds at most 2 to the pole order): at a = 0 and Delta <= 10 the
    rows with pole estimate >= 9 are the single tide (1,0,4) and the two b = 1, d = 1 rows of
    the order-six tide (L = p+2).  Without brackets the single tide is alone.  The a > 0 rows are
    not enumerated here."""
    return show(len(reach_nine(pole_with_brackets)) == 3) and show(
        len([1 for dl in range(5, 11) for rw in live(dl)
             if rw[1] == 0 and rw[5] == 0 and rw[6] == 0 and pole_without_brackets(rw) >= 9]) == 1
    )


# ---- D. what is not shown -----------------------------------------------------------------------


@theorem
def pole_estimate_for_rows_with_brackets():
    """J3: the pole order of a row at u = +-i is at most r + 2 (L-p) + 2 (b + x + d)."""
    return sorry(
        "weight count for rows with a mean quadrupole bracket (b), f B bracket (x) or outer "
        "derivative (d): each adds at most 2 to the pole order at the simple zero of R.  Only the "
        "b = x = d = 0 case is a reading of 130 sec 2 and 129 sec 4; the rest is a guess."
    )


@theorem
def two_b_one_d_one_rows_do_not_cancel_f10():
    """The rows (1,1,2,k,0,0,1,0), k = 0, 1, at Delta = 10 (order-six tide, one mean quadrupole
    bracket, one outer derivative) have either pole order <= 8 or a computed R^-9 coefficient that
    does not equal 105 N1 n^4 on U_b."""
    return sorry(
        "not computed: needs the time integral Phi of the order-seven leaf (3.1), which may carry "
        "log terms, and the mean quadrupole bracket of the order-six tide on the apsidal orbit."
    )


@theorem
def a_positive_rows_and_arc_variations_add_no_order_nine_pole():
    """(i) rows with a > 0 (Taylor cost 5) at Delta <= 10 have pole order <= 8 at u = +-i;
    (ii) arc variations of lower rows (gap G2 of the order-seven leaf) add no order-9 pole."""
    return sorry(
        "a > 0 rows are not enumerated or pole-counted; G2 is a hand proof in the order-seven "
        "leaf (sec 4.2) that rests on its join 6, the assembly into one analytic identity."
    )


@theorem
def order_ten_row_enters_as_note_129_four_and_v4():
    """J5 of the seventh-pole leaf and V4 (open): the order-ten tide enters the equations of order
    N+4 as (4) of note 129 enters order N, with the same fixed scalar M_(p+4) = alpha gamma
    (alpha^2 - gamma^2)(alpha^2 + gamma^2) mod p."""
    return sorry("V4 (tree model of 129 sec 2, join M1 of leaf r3-k9-uc-ub-v4-outer-bracket-rule) and J5.")


@theorem
def order_ten_top_pole_not_in_span():
    """The lemma, on U_b with |nl| >= mu: F10's R^-9 coefficient is nonzero, and everything else in
    the equation has pole order <= 8.  Hence Q10 = 0 or a contradiction; and Q10 != 0 on U_b."""
    return (
        pole_estimate_for_rows_with_brackets()
        and two_b_one_d_one_rows_do_not_cancel_f10()
        and a_positive_rows_and_arc_variations_add_no_order_nine_pole()
        and order_ten_row_enters_as_note_129_four_and_v4()
        and show(1680 * (-4) / 64 == -105)
    )


@main
def report():
    print("rows reaching pole 9, no brackets:", [(dl, rw) for dl in range(5, 11) for rw in live(dl)
          if rw[1] == 0 and rw[5] == 0 and rw[6] == 0 and pole_without_brackets(rw) >= 9])
    print("rows reaching pole 9, brackets add 2:", reach_nine(pole_with_brackets))
