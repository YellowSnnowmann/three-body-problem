"""Scalar steps of the leaf r2-g6a-tide-bound (note 89, section 2).

Joins by reading, not checked here (each is a named sorry below):
  J1  The equations of motion in the units m1+m2=1, G=1, and the algebra
      q'' = -q/r^3 + T, Y'' = -(1+g)(m1 F(x1) + m2 F(x2)) (by hand in the .md).
  J2  DF(x) = (3 n n^T - I)/rho^3 has eigenvalues 2/rho^3, -1/rho^3, -1/rho^3
      (by hand in the .md), so the operator norm of DF is 2/rho^3.
  J3  The mean value inequality |F(x1)-F(x2)| <= sup|DF| |x1-x2| on a segment
      where F is C^1 (textbook; stated, not proved here).
This file checks only scalar inequality steps.
"""

from chemlean import *


@theorem
def barycentre_offset_is_at_most_c_times_r():
    """A point x2 + s q, s in [0,1], is at offset |s - m1| r from the centre
    x2 + m1 q.  With m1+m2 = 1, m_i >= 0 this is at most max(m1,m2) r."""
    s, m1, m2, c, k = (unknown(n) for n in ("s", "m1", "m2", "c", "k"))
    with given(s >= 0, s <= 1, m1 >= 0, m2 >= 0, m1 + m2 == 1,
               c >= m1, c >= m2, k == s - m1,
               example=[s == exact("1/2"), m1 == exact("1/3"), m2 == exact("2/3"),
                        c == exact("2/3"), k == exact("1/6")]):
        # k <= 1 - m1 = m2 <= c and k >= -m1 >= -c, i.e. |k| <= c
        return show(k <= c) and show(k >= -c)


@theorem
def hessian_norm_bound_is_monotone_in_distance():
    """With p c = 1 and P d = 1 (c = rho^3, d = D^3), c >= d > 0 gives p <= P."""
    c, d, p, P = (unknown(n) for n in ("c", "d", "p", "P"))
    with given(d > 0, c >= d, p > 0, P > 0, p * c == 1, P * d == 1,
               example=[d == 1, c == 8, p == exact("1/8"), P == 1]):
        return show(p <= P)


@theorem
def centre_acceleration_is_a_convex_combination():
    """a1,a2 <= B, m1+m2 = 1, m_i >= 0 give m1 a1 + m2 a2 <= B (norm step)."""
    m1, m2, a1, a2, B = (unknown(n) for n in ("m1", "m2", "a1", "a2", "B"))
    with given(m1 >= 0, m2 >= 0, m1 + m2 == 1, a1 <= B, a2 <= B,
               example=[m1 == exact("1/3"), m2 == exact("2/3"), a1 == 1, a2 == 1, B == 1]):
        return show(m1 * a1 + m2 * a2 <= B)


@theorem
def distance_to_third_body_stays_at_least_D():
    """R >= D + k c, r <= k, offset <= c r, give |x3 - x| >= R - c r >= D."""
    R, D, c, r, k, off, dist = (unknown(n) for n in ("R", "D", "c", "r", "k", "off", "dist"))
    with given(c > 0, r >= 0, r <= k, off <= c * r, R >= D + k * c, dist >= R - off,
               example=[R == 5, D == 1, c == 1, r == 2, k == 2, off == 2, dist == 3]):
        return show(dist >= D)


@theorem
def the_pair_pull_constants():
    """g >= 0, rho >= D > 0, P = 1/D^3: lam = 2 g P gives g (2P) r = lam r,
    and (1+g)(1/D^2) is the centre bound; here the product form."""
    g, P, lam, r, T, nrm = (unknown(n) for n in ("g", "P", "lam", "r", "T", "nrm"))
    with given(g >= 0, P > 0, r >= 0, lam == 2 * g * P, T >= 0,
               nrm <= 2 * P * r, T == g * nrm,
               example=[g == 1, P == 1, r == 1, lam == 2, T == 2, nrm == 2]):
        return show(T <= lam * r)


@theorem
def vector_and_dynamical_joins():
    """J1 to J3 above."""
    return (
        sorry("J1: equations of motion, q'' = -q/r^3 + T and Y'' = -(1+g)(m1 F(x1) + m2 F(x2))")
        and sorry("J2: DF = (3 n n^T - I)/rho^3 has eigenvalues 2, -1, -1 over rho^3, so |DF| = 2/rho^3")
        and sorry("J3: mean value inequality for the C^1 map F along a segment missing x3")
    )
