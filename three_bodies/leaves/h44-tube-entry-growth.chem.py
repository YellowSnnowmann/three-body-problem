"""Scalar checks for lemma h44-tube-entry-growth (see h44-tube-entry-growth.md).

Setting: m is a maximum weighted component, a = kappa p^5 is the diagonal gap, the error per
step is at most a/4 times the maximum at the SOURCE node plus a constant delta <= a/4 p^M.

Joins by reading, not checked here (named sorries at the end):
  J1  H3 (H31 to H33) puts every node of the safe prefix in the weighted neighbourhood.
  J2  Note 184 section 3 gives the form y+ = D y + r(x,y), the gaps, the weights and the sizes of r.
  J3  ln(1+x) >= x/2 on (0,1], and the standard fact that a C^1 bound on a convex ball
      bounds the increment (mean value inequality).
This file checks only the inequalities that join those facts. No float is used.
"""

from chemlean import *


@theorem
def forward_step_for_an_unstable_row():
    """|d| >= 1+a, error <= a/4 m + delta, delta <= a/4 m: the row grows by 1 + a/2."""
    a, m, d, v, e, delta = (unknown(n) for n in ("a", "m", "d", "v", "e", "delta"))
    # v = the row value at the source node, |v| = m; w = |d v| - error is a lower bound for the next row
    with given(a > 0, a <= 1, m > 0, d >= 1 + a, v == m, delta >= 0, 4 * delta <= a * m, e >= 0, 4 * e <= a * m + 4 * delta,
               example=[a == 1, m == 1, d == 2, v == 1, delta == 0, e == 0]):
        low = d * v - e
        return show(low >= (1 + a / 2) * m)


@theorem
def backward_step_for_a_stable_row():
    """|d| <= 1-a, error <= a/4 m' + delta with m' the maximum at the PREVIOUS node,
    delta <= a/4 m.  From m <= (1-a) m' + a/4 m' + delta follow m' >= (1 + a/2) m."""
    a, m, mp, delta = (unknown(n) for n in ("a", "m", "mp", "delta"))
    with given(a > 0, a <= 1, m > 0, mp > 0, delta >= 0, 4 * delta <= a * m, m <= (1 - a) * mp + a * mp / 4 + delta,
               example=[a == 1, m == 1, mp == 4, delta == 0]):
        return show(mp >= (1 + a / 2) * m)


@theorem
def the_constant_delta_cannot_hide_a_shrink():
    """The step above used delta <= a m / 4.  This holds when m > p^M and delta <= a p^M / 4."""
    a, m, pM, delta = (unknown(n) for n in ("a", "m", "pM", "delta"))
    with given(a > 0, pM > 0, m > pM, 4 * delta <= a * pM, example=[a == 1, pM == 1, m == 2, delta == 0]):
        return show(4 * delta <= a * m)


@theorem
def the_two_steps_are_not_both_possible():
    """No reversal: m_j >= c m_{j+1} and m_{j+1} >= c m_j with c > 1 and m_j > 0 is impossible."""
    x, y, c = unknown("x"), unknown("y"), unknown("c")
    with given(c > 1, x > 0, y > 0, x >= c * y, example=[x == 2, y == 1, c == 2]):
        # x >= c y > y, so c x > x > y: the reverse step y >= c x is false
        return show(x > y) and show(c * x > y)


@theorem
def the_row_error_budget_adds_up():
    """Three sources of error (t-basis change, coupling, nonlinear term), each at most a/24 and each
    carrying the factor 2 (for |d| <= 2 and for the basis), give at most a/4 in total."""
    a = unknown("a")
    et, ec, en = unknown("et"), unknown("ec"), unknown("en")
    with given(a > 0, et >= 0, ec >= 0, en >= 0, 24 * et <= a, 24 * ec <= a, 24 * en <= a, example=[a == 1, et == 0, ec == 0, en == 0]):
        return show(2 * et + 2 * ec + 2 * en <= a / 4)


@theorem
def the_weight_balances_the_two_coupling_blocks():
    """(b_us, b_su here are the fast-row and slow-row coupling blocks of the md, section 5.)
    Weight one block of coordinates by w = 24 b_us / a.  Then the unstable rows see b_us / w = a/24, and the
    stable rows see w b_su = 24 b_us b_su / a, which is at most a/24 exactly when 576 b_us b_su <= a^2."""
    a, bus, bsu, w = (unknown(n) for n in ("a", "bus", "bsu", "w"))
    with given(a > 0, bus > 0, bsu >= 0, w * a == 24 * bus, 576 * bus * bsu <= a * a,
               example=[a == 1, bus == 1, bsu == 0, w == 24]):
        return show(24 * bus == w * a) and show(w * bsu * a <= a * a / 24)


@theorem
def the_elementary_step_behind_the_exit_count():
    """For 0 < x <= 1: x - x^2/2 >= x/2.  With ln(1+x) >= x - x^2/2 (join J3) this gives ln(1+a/2) >= a/4,
    so (1+a/2)^k <= rho p^-M forces k <= 4 ln(rho p^-M)/a, of order p^-5 log(1/p) for fixed M."""
    x = unknown("x")
    with given(x > 0, x <= 1):
        return show(x - x * x / 2 >= x / 2)


@theorem
def joins_of_the_tube_entry_lemma():
    """Steps that rest on reading, named so --sorries lists them."""
    return (
        sorry("J1: H3 (H31 to H33) puts every node of the safe prefix in the weighted neighbourhood |v| <= rho")
        and sorry("J2: note 184 section 3: y+ = D(T) y + r(x,y) with gaps kappa p^5, r with C^1 norm O(p^12), r(x,0) = O(p^N), t increments O(p^N_t), weights polynomial in 1/p")
        and sorry("J3: ln(1+x) >= x/2 on (0,1] and the mean value inequality on the convex ball |v| <= rho")
    )
