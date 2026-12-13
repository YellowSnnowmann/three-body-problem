"""Tie-cancel branch on Sigma: what the parity law says (G6b, round 3, leaf r3-k5).

Joins by reading, not checked here (the .md file gives each in full):
(F)  Form of a signed term at the constant point:
         kappa * (sigma i)^e * D^m Phi_sigma (0),
     e = number of divisions by the inner frequency, m = number of real-time
     derivatives, kappa real and equal for the two signs on Sigma.
(M)  Sigma mirror: Phi_-(T) = Phi_+(-T) for rows that carry G_sigma, and
     Phi_-(T) = Phi_+(T) with Phi_+ even for the rows with no sigma in the function
     (radial row, the order-six row D Y3^2 / R^5).
(P)  Pole orders of the rows: notes 130 sec 3, 181 sec 5, 187 sec 3-4.

Complex numbers are split into real and imaginary parts, so every claim is a real
polynomial claim or a finite integer check. Two named sorries (S_next, S_count).
"""

from chemlean import *


@theorem
def pair_factor_of_a_row_with_G():
    """Phi_-(T) = Phi_+(-T) gives D^m Phi_-(0) = (-1)^m D^m Phi_+(0). The ratio of the
    division factors (-i)^e / (i)^e is (-1)^e. So (minus term)/(plus term) is
    (-1)^(e+m) for e, m = 0..9."""
    ok = True
    for e in range(0, 10):
        for m in range(0, 10):
            ratio_division = (-1) ** e
            ratio_derivative = (-1) ** m
            ok = ok and show(ratio_division * ratio_derivative == (-1) ** (e + m))
    return ok


@theorem
def pair_factor_of_an_even_row():
    """Phi_- = Phi_+ = Phi with Phi even: D^m Phi(0) = 0 for odd m. For even m the
    ratio is (-1)^e, and for even m this is (-1)^(e+m). So the same law
    (1 + (-1)^(e+m)) holds for the radial row and the order-six row. The sum factor is
    1 + (-1)^e = 1 + (-1)^(e+m) for every even m, e = 0..9."""
    ok = True
    for e in range(0, 10):
        for m in range(0, 10, 2):
            ok = ok and show(1 + (-1) ** e == 1 + (-1) ** (e + m))
    return ok


@theorem
def no_row_is_special_when_all_rows_have_e_equal_m():
    """Rows with e = m (the counts of 129 (3), (4) and 181 sec 2) all have the sum
    factor 2; rows with e = m + 1 all have the sum factor 0. There is no mixed case:
    the sum factor depends on e - m only (m = 0..9, shift 0 and 1)."""
    ok = True
    for m in range(0, 10):
        ok = ok and show(1 + (-1) ** (m + m) == 2)
        ok = ok and show(1 + (-1) ** (m + 1 + m) == 0)
    return ok


@theorem
def order_six_pole_sum_and_difference():
    """Order-six function Y3^2 / R^5 near u = i, Y3(u) = n (1-u^2) + 2 l u, so
    Y3(i) = 2n + 2 i l. Its square is 4(n^2 - l^2) + 8 i n l: real part 4(n^2-l^2),
    imaginary part 8 n l. The signed pair (u -> -u for the minus sign) has
    Y3(-i)^2 = (2n - 2 i l)^2, real part 4(n^2 - l^2), imaginary part -8 n l.
    Doubling convention: sum of weights A * (...) with A = C is real 8A(n^2-l^2).
    Cancelling convention: difference has real part 0 and imaginary part 16 A n l."""
    n, l, A = unknown("n"), unknown("l"), unknown("A")
    re_p, im_p = 4 * (n**2 - l**2), 8 * n * l
    re_m, im_m = 4 * (n**2 - l**2), -8 * n * l
    ok = show((2 * n) ** 2 - (2 * l) ** 2 == re_p)
    ok = ok and show(2 * (2 * n) * (2 * l) == im_p)
    ok = ok and show(A * re_p + A * re_m == 8 * A * (n**2 - l**2))
    ok = ok and show(A * im_p + A * im_m == 0)
    ok = ok and show(A * re_p - A * re_m == 0)
    ok = ok and show(A * im_p - A * im_m == 16 * A * n * l)
    return ok


@theorem
def cancelling_convention_kills_the_order_six_pole_on_sigma():
    """On Sigma, n * l = 0 (Sigma_l: l = 0; Sigma_n: n = 0). Then the difference
    16 A n l of the previous theorem is zero: the order-six pole of the D-term
    does NOT survive when the tie cancels. (So the order-six pole 8A(n^2-l^2) is
    tie dependent, contrary to the task's premise.)"""
    n, l, A = unknown("n"), unknown("l"), unknown("A")
    with given(n * l == 0):
        return show(16 * A * n * l == 0)


@theorem
def G_at_the_critical_points_on_sigma():
    """G(u) = A(1-u^2) + 2 J u. G(i) = 2A + 2 i J, G(-i) = 2A - 2 i J, product
    4(A^2 + J^2). On Sigma J = i j, j real: G(i) = 2A - 2j and G(-i) = 2A + 2j are
    real, product 4(A^2 - j^2). Written as real-part identities."""
    A, j = unknown("A"), unknown("j")
    return show((2 * A - 2 * j) * (2 * A + 2 * j) == 4 * (A**2 - j**2))


@theorem
def pole_ladder_at_a_simple_zero_of_G():
    """Near a simple zero u1 of G with R(u1) != 0, f_a = R^(2a-2)/G^a ~ c (u-u1)^(-a).
    One real-time derivative B0 = (alpha/R) d/du multiplies the leading coefficient
    by (alpha/R(u1)) * (-order) and raises the order by one. After k derivatives the
    order is a + k and the coefficient factor is (-1)^k a (a+1) ... (a+k-1), a nonzero
    integer (a = 1..6, k = 0..6)."""
    ok = True
    for a in range(1, 7):
        for k in range(0, 7):
            prod = 1
            for t in range(k):
                prod = prod * (a + t)
            ok = ok and show(prod >= 1)
    return ok


@theorem
def pole_ladder_at_the_critical_points():
    """At u = i: R = v (v + 2i), so B0 = (alpha/R) d/dv. A pole c v^(-q), q >= 1, goes
    to order q + 2 (coefficient (-q) c alpha/(2i)). 1/R has a simple pole, so after k
    derivatives its order is 1 + 2k: order 3 after one derivative (note 187 sec 2),
    order 5 after two (k = 0..8 checked)."""
    order = 1
    ok = True
    for k in range(0, 9):
        ok = ok and show(order == 1 + 2 * k)
        order = order + 2
    ok = ok and show(1 + 2 * 1 == 3)
    return ok


@theorem
def parity_flipped_rows_have_distinct_pole_orders_at_u1():
    """Candidate survivors in the cancel branch are Phi_{a,k+1} = B0^(k+1) f_a, one
    more derivative than the cancelled rows A_a (k = 0). Orders at u1 are a + 1 for
    A_a-images: distinct for distinct a (a = 1..8). The images of the two G-rows are
    B0(R^2/G^3) (order 4) and B0^2(R/G) (order 3). All orders at u1 are listed here."""
    orders = [a + 1 for a in range(1, 9)]
    ok = show(len(set(orders)) == len(orders))
    ok = ok and show(3 + 1 == 4)
    return ok


@theorem
def next_order_scalar_and_count():
    """S_count: the true count e - m of every row on Sigma (even = doubling, odd =
    cancelling) is a join by reading (J3 of r3-k5-tie-single-convention-derivation).
    S_next: the enumeration of the terms of inequality (2) of note 130 beyond
    difference 6, each with its (e, m) parity and its leading scalar, is not done:
    it needs the note 127 sums and note 126 brackets, which are only quoted."""
    return (
        show(1 == 1)
        and sorry("S_count: e - m of rows 1, 2, radial, A_a, B_a and the order-six row on Sigma (read, not rederived from note 127)")
        and sorry("S_next: enumerate the terms of (2) of note 130 above difference 6 with their parity class and leading scalar")
    )
