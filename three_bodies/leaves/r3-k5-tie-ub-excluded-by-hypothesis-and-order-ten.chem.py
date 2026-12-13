"""Leaf r3-k5-tie-ub-excluded-by-hypothesis-and-order-ten.

Joins by reading (no program here checks them; the markdown beside this file lists them in full):
  J1  Note 187 sec 1 and 4 (read): the hypotheses are |nl| >= m_y > 0 and |n^2 - l^2| >= m_x > 0,
      and the order-six pole condition is (n+il)^2 A + (n-il)^2 C = 0 and its conjugate, with
      A = (N1 - i N2)/2, C = (N1 + i N2)/2.  So P+- = N1 x +- N2 y, x = n^2 - l^2, y = 2nl.
  J2  N = (N1,N2,N3) is a unit vector with N3 = n, P a unit vector with P3 = l, N.P = 0, so
      N1^2 + N2^2 = 1 - n^2 and n^2 + l^2 <= 1 (the unit vector k has components n, l on N, P).
  J3  U_b = {n^2 = l^2, N2 = 0} (leaf r2-g6b-ub-seventh-pole-nonvanishing, read).
  J4  Q10+- = N1 Re w^4 +- N2 Im w^4 is the R^-9 pole pair of the order-ten single tide.  This
      is J5 of leaf r2-g6b-ub-seventh-pole-nonvanishing: nobody has computed that row in the
      series.  Whether it is an obstruction rests on rule V4 and the sorry below.
Exact arithmetic only.  No float run.
"""

from chemlean import *

# ---- A. order six: the zero set of P+- and its lower bound under the hypotheses of 187 ----------


@theorem
def p_pair_is_the_two_products():
    """P+ = N1 x + N2 y and P- = N1 x - N2 y; both vanish iff N1 x = 0 and N2 y = 0."""
    a, b = unknown("a"), unknown("b")  # a = N1 x, b = N2 y
    with given(a + b == 0, a - b == 0, example=[a == 0, b == 0]):
        return show(a == 0) and show(b == 0)


@theorem
def zero_set_of_p_pair_is_exactly_u_b_when_nl_is_nonzero():
    """If y != 0 (nl != 0) and N1^2 + N2^2 > 0, then N1 x = 0 = N2 y forces N2 = 0, then N1 != 0,
    then x = 0.  So {P+ = P- = 0} = {N2 = 0, n^2 = l^2} = U_b.  Here: N2 y = 0, y^2 > 0 gives
    N2^2 = 0; then N1^2 > 0 and (N1 x)^2 = 0 give x^2 = 0."""
    x2, y2, s1, s2 = unknown("x2"), unknown("y2", above=0), unknown("N1sq"), unknown("N2sq")
    with given(s1 >= 0, s2 >= 0, s1 + s2 > 0, s2 * y2 == 0, s1 * x2 == 0, x2 >= 0,
               example=[x2 == 0, y2 == 1, s1 == 1, s2 == 0]):
        n2zero = show(s2 == 0)
        n1pos = show(s1 > 0, using=[n2zero])
        return n2zero and n1pos and show(x2 == 0)


@theorem
def u_b_has_x_equal_zero_so_it_fails_the_hypothesis_of_187():
    """On U_b, x = n^2 - l^2 = 0 < m_x for every m_x > 0."""
    n2, l2, mx = unknown("n2"), unknown("l2"), unknown("mx", above=0)
    with given(n2 == l2, example=[n2 == 1, l2 == 1, mx == 1]):
        return show(n2 - l2 < mx)


@theorem
def order_six_pole_pair_has_an_explicit_lower_bound_under_187():
    """With x^2 >= m^2, y^2 >= m^2 (m = min of the two bounds), N1^2 + N2^2 >= l^2 and
    y^2 = 4 n^2 l^2 <= 4 l^2 (n^2 <= 1): S = (N1 x)^2 + (N2 y)^2 >= m^2 (N1^2 + N2^2) >= m^4/4.
    And max(P+^2, P-^2) >= (P+^2 + P-^2)/2 = S.  So max|P+-| >= m^2/2."""
    x2, y2, s1, s2, l2, m = (unknown(k) for k in ("x2", "y2", "N1sq", "N2sq", "l2", "m"))
    with given(m > 0, x2 >= m**2, y2 >= m**2, s1 >= 0, s2 >= 0, s1 + s2 >= l2, 4 * l2 >= y2,
               example=[m == 1, x2 == 1, y2 == 1, s1 == 1, s2 == 0, l2 == 1]):
        return (
            show(s1 * x2 + s2 * y2 >= m**2 * (s1 + s2), using=[s1 * (x2 - m**2), s2 * (y2 - m**2)])
            and show(s1 + s2 >= m**2 / 4)
            and show(s1 * x2 + s2 * y2 >= m**4 / 4, using=[m**2 * (s1 + s2 - m**2 / 4)])
        )


@theorem
def pair_square_sum_is_twice_the_sum_of_squares():
    """(a+b)^2 + (a-b)^2 = 2(a^2 + b^2), a = N1 x, b = N2 y."""
    a, b = unknown("a"), unknown("b")
    return show((a + b) ** 2 + (a - b) ** 2 == 2 * (a**2 + b**2))


# ---- B. the strip: no uniform constant in order six ---------------------------------------------


@theorem
def strip_bound_degrades_linearly_as_x_tends_to_zero():
    """On N2 = 0 the pair is P+ = P- = N1 x, so max|P+-|^2 = N1^2 x^2 <= x^2 (N1^2 <= 1).  So
    the order-six bound cannot be uniform as |x| -> 0, whatever the lower bound on |nl|."""
    s1, x2 = unknown("N1sq"), unknown("x2")
    with given(0 <= s1, s1 <= 1, x2 >= 0, example=[s1 == 1, x2 == 1]):
        return show(s1 * x2 <= x2, using=[(1 - s1) * x2])


# ---- C. order ten: the hypothesis |nl| >= t only; U_b and the strip are inside ------------------


@theorem
def l_squared_is_at_least_t_squared():
    """n^2 l^2 >= t^2 and n^2 <= 1 give l^2 >= t^2; with N1^2 + N2^2 >= l^2 this is >= t^2."""
    n2, l2, t = unknown("n2"), unknown("l2"), unknown("t", above=0)
    with given(n2 * l2 >= t**2, 0 <= n2, n2 <= 1, l2 >= 0):
        return show(l2 >= t**2, using=[l2 * (1 - n2)])


@theorem
def order_ten_pole_pair_on_u_b():
    """At n^2 = l^2, N2 = 0: Q10+ = Q10- = N1 (n^4 - 6 n^2 l^2 + l^4) = -4 n^4 N1."""
    n, l, N1 = unknown("n"), unknown("l"), unknown("N1")
    with given(n**2 == l**2, example=[n == 1, l == 1, N1 == 1]):
        return show(N1 * (n**4 - 6 * n**2 * l**2 + l**4) == -4 * n**4 * N1)


@theorem
def p_or_order_ten_pair_is_large_on_nl_at_least_t():
    """Squared form of the corrected bound.  y^2 >= 4 t^2, N1^2 + N2^2 >= t^2, and
    S = (N1 x)^2 + (N2 y)^2 < t^4/4 (so max|P+-| < t^2/2).  Then
    T = (x^2 - y^2)^2 N1^2 + 4 x^2 y^2 N2^2 >= 9 t^6/4, i.e. max|Q10+-| >= 3 t^3/2."""
    x2, y2, s1, s2, t = (unknown(k) for k in ("x2", "y2", "N1sq", "N2sq", "t"))
    with given(t > 0, x2 >= 0, y2 >= 4 * t**2, s1 >= 0, s2 >= 0, s1 + s2 >= t**2,
               s1 * x2 + s2 * y2 < t**4 / 4):
        n2_small = show(s2 < t**2 / 16, using=[s1 * x2])
        n1_large = show(s1 > 15 * t**2 / 16)
        x_small = show(x2 < t**2, using=[(s1 - 15 * t**2 / 16) * x2])
        gap = show(y2 - x2 > 3 * t**2)
        big = show((y2 - x2) ** 2 * s1 >= 9 * t**6 / 4, using=[(y2 - x2 - 3 * t**2) * (y2 - x2 + 3 * t**2)])
        return n2_small and n1_large and x_small and gap and big


# ---- D. what is not shown -----------------------------------------------------------------------


@theorem
def order_ten_row_is_an_obstruction_near_u_b():
    """The step that would make the order-ten pole a contradiction near and on U_b."""
    return sorry(
        "V4 (leaf r3-k9-uc-ub-v4-outer-bracket-rule rests on its own sorry, the tree model) and the "
        "rows at Delta = 9 and 10 of leaf r2-g6b-ub-seventh-pole-nonvanishing sec 4 items 1 to 4: "
        "the b = 1 rows have pole order <= 8 or give a contradiction; rows with unknown scalars have "
        "pole order <= 8; arc variations add no order-9 pole; and J4 (the row is as in note 129 (4) "
        "with P_2 replaced by P_4).  Without them Q10 is only a nonzero function, not a pole that "
        "no lower term can cancel."
    )
