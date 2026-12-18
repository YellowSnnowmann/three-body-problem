"""Scalar checks for lemma h44-tube-entry-growth (see h44-tube-entry-growth.md).

Setting: m is a maximum weighted component, a = kappa p^5 is the diagonal gap, the error per
step is at most a/4 times the maximum at the SOURCE node plus a constant delta <= a/4 p^M.

Joins by reading, not checked here (named sorries at the end):
  J1  H3 (H31 to H33) puts every node of the safe prefix in the weighted neighbourhood. Since
      2026-12-17 this is `traverse_stays_in_the_neighbourhood` of leaf h5 (its J2, a sorry
      there), which `joins_of_the_tube_entry_lemma` calls. Joined by reading (J1'): it is the same
      output of H3, for the same nodes (h5's traverse is the long safe crossing, our safe
      prefix) and the same weighted max norm of the normal displacement from z_*(t_j) (note 184
      sec 3), with h5's r0 our rho; this lemma takes rho <= 1, and p^M < rho holds for p small.
      Section 5 of the markdown asks the weight w = 24 b_sf / a; H3 must give the neighbourhood
      in that norm, for both leaves.
  J2  Note 184 section 3 gives the form y+ = D y + r(x,y), the gaps, the weights and the sizes of r.
      Since 2026-12-18 this is `exact_return_map_has_the_row_form` of leaf h5 (its J1, a sorry
      there), which `joins_of_the_tube_entry_lemma` calls. Joined by reading (J2'): h5's J1 is
      the same reading of note 184 section 3, the exact return map in the weighted eigenbasis
      near z_*(t) (its section 3 is the dictionary from that form to its row form (F)), and the
      merged sorry text names this form: y+ = D(T) y + r(x,y) with gaps kappa p^5, r with C^1
      norm O(p^12), r(x,0) = O(p^N), t increments O(p^N_t), weights polynomial in 1/p.
  J3  is shown now, in two halves. ln(1+x) >= x/2 on (0,1] is `ln_one_plus_x_at_least_half_x`
      of leaf h5 (same hypotheses and claim). The mean value inequality on the convex ball is
      `a_component_with_a_bounded_rate_moves_at_most_the_bound` (`lasts`), joined by reading:
      for v, v' in the ball |v| <= rho the segment v' + t (v - v'), 0 <= t <= 1, lies in the
      ball (it is convex); along it each component of r(x, .) has the rate of that component of
      D_v r (v - v') (the chain rule), at most M = L |v - v'| in size when the C^1 norm of r on
      the ball is at most L (weighted max norm); so at t = 1, |r(x,v) - r(x,v')| <= L |v - v'|.
This file checks only the inequalities that join those facts. No float is used.
"""

from totum import *

_h5 = use("h5-hyperbolic-max-step")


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


_t = unknown("t")  # how far along the segment from v' to v, from 0 to 1
_z = unknown("z")  # one component of r(x, .) along the segment
_g = unknown("g")  # its rate: any number at each t, at most M in size
_z0 = unknown("z0")  # its value at t = 0, at v'
_m = unknown("M")  # L |v - v'|: the bound on the rate


@theorem
def a_component_with_a_bounded_rate_moves_at_most_the_bound():
    """The mean value inequality along a segment (J3): if z' = g and |g| <= M at every t, then
    z0 - M t <= z <= z0 + M t at every later t of a path that starts at t = 0 with z = z0.

    Shown by `lasts`: both claims hold at the start, and their rates g + M and M - g are not below
    zero. g has no rate of its own, so it may be another number at each t; M and z0 are fixed.
    That a component of r(x, .) along the segment is such a z is joined by reading (J3).
    """
    return lasts(
        [(_t, 1), (_z, _g)],
        always=[],
        never_falls=[_z - _z0 + _m * _t >= 0, _z0 + _m * _t - _z >= 0],
        throughout=[_g <= _m, _g >= -_m],
    )


@theorem
def joins_of_the_tube_entry_lemma():
    """Steps that rest on reading, named so --sorries lists them, and J3, shown in two halves.

    The log half of J3, ln(1+x) >= x/2 on (0,1], is `ln_one_plus_x_at_least_half_x` of leaf h5,
    shown there from the rate (`increases`) with the same hypotheses, 0 < x <= 1, and the same
    claim. The mean value half is `a_component_with_a_bounded_rate_moves_at_most_the_bound`, with
    the reading of the module docstring. J1 is h5's `traverse_stays_in_the_neighbourhood` (its J2,
    a sorry there), read as J1' of the module docstring (since 2026-12-17). J2 is h5's
    `exact_return_map_has_the_row_form` (its J1, a sorry there), read as J2' (since 2026-12-18).
    """
    return (
        _h5.traverse_stays_in_the_neighbourhood()
        and _h5.exact_return_map_has_the_row_form()
        and _h5.ln_one_plus_x_at_least_half_x()
        and a_component_with_a_bounded_rate_moves_at_most_the_bound()
    )


@theorem
def the_log_step_follows_from_an_exp_upper_bound():
    """The log half of J3, reduced.  If e^(x/2) <= 1+x, then log(1+x) >= x/2.

    e only climbs, so 1+x >= e^(x/2) gives log(1+x) >= log(e^(x/2)), and log(e^(x/2)) = x/2.
    This is the half the exit count uses.  It does not prove e^(x/2) <= 1+x."""
    x = unknown("x")
    with given(x > 0), given(exp(x / 2) <= 1 + x):
        return show(
            log(1 + x) >= x / 2,
            using=[log(1 + x) >= log(exp(x / 2)), log(exp(x / 2)) == x / 2],
        )


@theorem
def the_exp_upper_bound_follows_from_the_log_step():
    """The other half of the same reduction: the log step gives back e^(x/2) <= 1+x.

    e only climbs, so log(1+x) >= x/2 gives e^(log(1+x)) >= e^(x/2), and e^(log(1+x)) = 1+x.
    So the log step and the exp upper bound are the same obligation, not two."""
    x = unknown("x")
    with given(x > 0), given(log(1 + x) >= x / 2):
        return show(
            exp(x / 2) <= 1 + x,
            using=[exp(x / 2) <= exp(log(1 + x)), exp(log(1 + x)) == 1 + x],
        )


@theorem
def the_exit_count_from_the_log_denominator():
    """The count algebra after J3, with the three logs named by reading.

    logr is ln(rho p^-M), logden is ln(1+a/2) and loginv is ln(1/p).  If
    logden >= a/4 > 0 and logr <= M loginv, then L = logr/logden <= 4 M loginv/a.
    This is the step from the log lower bound to the O(p^-5 log(1/p)) count."""
    logr, logden, loginv, a, M = (unknown(n) for n in ("logr", "logden", "loginv", "a", "M"))
    with given(a > 0, logden >= a / 4, logden > 0, logr <= M * loginv, loginv >= 0, M >= 0):
        return show(logr / logden <= 4 * M * loginv / a)


@theorem
def the_exit_count_substitutes_the_gap():
    """With a = kappa p^5 the count bound 4 M loginv/a is 4 M ln(1/p) / (kappa p^5)."""
    loginv, a, M, kappa, p = (unknown(n) for n in ("loginv", "a", "M", "kappa", "p"))
    with given(a > 0, kappa > 0, p > 0, M >= 0, loginv >= 0, a == kappa * p**5):
        return show(4 * M * loginv / a == 4 * M * loginv / (kappa * p**5))


@theorem
def the_ceiling_adds_at_most_one():
    """ceil of the quotient adds at most one to the count, the '+1' of L <= 1 + 4 M ln(1/p)/a."""
    exit_count, logr, logden, loginv, a, M = (
        unknown(n) for n in ("exit_count", "logr", "logden", "loginv", "a", "M"))
    with given(
        a > 0, logden >= a / 4, logden > 0, logr <= M * loginv, loginv >= 0, M >= 0
    ), given(exit_count <= 1 + logr / logden):
        return show(exit_count <= 1 + 4 * M * loginv / a)
