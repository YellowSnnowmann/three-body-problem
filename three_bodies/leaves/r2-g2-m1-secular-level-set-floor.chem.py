"""Lemma r2-g2-m1-secular-level-set-floor (serves g2-m1, kind computation).

See r2-g2-m1-secular-level-set-floor.md.  Notation as in
m1o-quadrupole-secular-classification: x = 1 - e^2, T = Theta = (1 - e^2) cos^2 i = h^2,
s = sin^2 omega, and the level function
    x * Phi = x (6 x - 5 - 3 T) + 15 s (1 - x) (x - T).
On the level Phi = F put  S = 10 + 12 T - F  and  q(x) = 9 x^2 - S x + 15 T.
Claims here: the allowed x on a level is {q <= 0, x <= x_a}, x_a = (F + 5 + 3T)/6, so the
smallest x is the smaller root r_- of q, and e_max^2 = 1 - r_-.  Then the membership test for
"pair gap stays above d" is two rational inequalities.

JOINS BY READING (no program checks them):
  J1. The averaged quadrupole flow is the model of the real flow (Kepler averaging).  Textbook,
      not shown.  It is the join J1 of m1o-quadrupole-secular-classification.
  J4. A regular compact level curve of a one degree of freedom flow is one orbit (so the bound
      e <= e_max is attained on the orbit, not just on the level).  Textbook, sorry below.
      The floor bound itself (gap >= a (1 - e_max)) does not use J4.
  J5. Real-root bookkeeping of a quadratic (r_- <= vertex <= r_+) is used as read.
No float is used as proof.  Every number below is exact.
"""

from fractions import Fraction as Q

from chemlean import *

x, T, s, F, k = unknown("x"), unknown("T"), unknown("s"), unknown("F"), unknown("k")
xa, r1, r2 = unknown("xa"), unknown("r1"), unknown("r2")


def S_of(T_, F_):
    return 10 + 12 * T_ - F_


def q_of(x_, T_, F_):
    return 9 * x_**2 - S_of(T_, F_) * x_ + 15 * T_


def A_of(x_, T_, F_):
    return x_ * (F_ + 5 + 3 * T_ - 6 * x_)


def B_of(x_, T_):
    return 15 * (1 - x_) * (x_ - T_)


# ---------------------------------------------------------------------------------------------
# 1.  The level equation and the quadratic q.
# ---------------------------------------------------------------------------------------------
@theorem
def level_equation_is_s_B_minus_A():
    """x (Phi - F) = s B - A as polynomials, so Phi = F iff s B = A (x > 0)."""
    xphi = x * (6 * x - 5 - 3 * T) + 15 * s * (1 - x) * (x - T)
    return xphi - x * F == s * B_of(x, T) - A_of(x, T, F)


@theorem
def B_minus_A_is_minus_q():
    """B - A = -q(x) with q = 9 x^2 - S x + 15 T, S = 10 + 12 T - F."""
    return B_of(x, T) - A_of(x, T, F) == -q_of(x, T, F)


@theorem
def point_on_level_forces_q_nonpositive():
    """x > 0, 0 <= s <= 1 and s B = A give A >= 0 and q(x) <= 0 (so x is between the roots of q)."""
    with given(x > 0, s >= 0, s <= 1, s * B_of(x, T) == A_of(x, T, F), B_of(x, T) >= 0):
        # B - A = (1 - s) B  >= 0 because B >= 0 and s <= 1
        a = (1 - s) * B_of(x, T) >= 0
        return show(q_of(x, T, F) <= 0, using=[a])


# ---------------------------------------------------------------------------------------------
# 2.  Roots: sum S/9 and product 5 T / 3.  The smallest x on a level is r_-.
# ---------------------------------------------------------------------------------------------
@theorem
def difference_of_q_values_splits():
    """q(r1) - q(r2) = (r1 - r2)(9 (r1 + r2) - S): two roots r1 != r2 of q have r1 + r2 = S/9."""
    return q_of(r1, T, F) - q_of(r2, T, F) == (r1 - r2) * (9 * (r1 + r2) - S_of(T, F))


@theorem
def product_of_roots():
    """If r1 + r2 = S/9 and q(r1) = 0 then 15 T = 9 r1 r2, so r1 r2 = 5 T / 3."""
    with given(9 * (r1 + r2) == S_of(T, F), q_of(r1, T, F) == 0):
        return show(15 * T == 9 * r1 * r2)


@theorem
def q_factors_with_its_roots():
    """q(x) = 9 (x - r1)(x - r2) once r1 + r2 = S/9 and r1 r2 = 5T/3."""
    with given(9 * (r1 + r2) == S_of(T, F), 3 * r1 * r2 == 5 * T):
        return show(q_of(x, T, F) == 9 * (x - r1) * (x - r2))


@theorem
def separatrix_roots():
    """At F = Phi_s = 1 - 3T:  q = 9 (x - 1)(x - 5T/3).  So r_- = min(1, 5T/3): e = 0 for T >= 3/5."""
    return q_of(x, T, 1 - 3 * T) == 9 * (x - 1) * (x - Q(5, 3) * T)


@theorem
def coplanar_level_roots():
    """At F = Phi_p = 3T - 5:  q = 9 (x - T)(x - (15 + ... )):  q(T) = 0, so r_- = T (e^2 = 1 - T)."""
    return q_of(T, T, 3 * T - 5) == 0


@theorem
def kozai_level_double_root():
    """At F = Phi_K = 10 + 12 T - 18 c with 3 c^2 = 5 T: q = 9 (x - c)^2.  So r_- = r_+ = c = sqrt(5T/3)."""
    c = unknown("c")
    with given(3 * c**2 == 5 * T):
        return show(q_of(x, T, 10 + 12 * T - 18 * c) == 9 * (x - c) ** 2)


# ---------------------------------------------------------------------------------------------
# 3.  The smallest x on the level is attained (point with s = 1), when r_- <= x_a.
# ---------------------------------------------------------------------------------------------
@theorem
def q_at_xa_factors():
    """With F = 6 xa - 5 - 3 T (so A(xa) = 0):  q(xa) = 15 (xa - 1)(xa - T)."""
    return q_of(xa, T, 6 * xa - 5 - 3 * T) == 15 * (xa - 1) * (xa - T)


@theorem
def circulating_levels_have_rminus_below_xa():
    """If T <= xa <= 1 then q(xa) <= 0, so xa lies between the roots: r_- <= xa <= r_+  (F = 6 xa - 5 - 3 T)."""
    with given(T <= xa, xa <= 1):
        return show(15 * (xa - 1) * (xa - T) <= 0)


@theorem
def xa_above_one_is_above_vertex_iff():
    """With F = 6 xa - 5 - 3 T: S = 15 + 15 T - 6 xa, and xa >= S/18 iff 24 xa >= 15 (1 + T)."""
    return S_of(T, 6 * xa - 5 - 3 * T) == 15 + 15 * T - 6 * xa


@theorem
def top_of_range_above_threshold_is_empty_when_T_big():
    """At the largest real level F_c = 10 + 12 T - 6 sqrt(15 T) (u = sqrt(15 T) > 3):
    x_a - 5(1+T)/8 = (u - 3)(u - 5)/8 < 0  (u^2 = 15 T), so the level has no point."""
    u = unknown("u")
    xa_c = (10 + 12 * T - 6 * u + 5 + 3 * T) / 6
    with given(u**2 == 15 * T):
        return show(xa_c - 5 * (1 + T) / 8 == (u - 3) * (u - 5) / 8)


@theorem
def top_of_range_below_threshold_sign():
    """u in (3, 5):  (u - 3)(u - 5) < 0."""
    u = unknown("u")
    with given(u > 3, u < 5):
        return show((u - 3) * (u - 5) < 0)


# ---------------------------------------------------------------------------------------------
# 4.  The test.  kappa = 1 - rho^2, rho = 1 - d/a:  gap > d on the level iff r_- > kappa.
# ---------------------------------------------------------------------------------------------
def F_low(T_, kappa):
    """F_low = 10 - 9 kappa + (12 - 15 / kappa) T."""
    return 10 - 9 * kappa + (12 - 15 / kappa) * T_


@theorem
def q_at_kappa_is_kappa_times_F_minus_Flow():
    """kappa q(kappa) multiplied out:  q(kappa) = kappa F - (10 kappa - 9 kappa^2 + 12 T kappa - 15 T)."""
    return q_of(k, T, F) == k * F - (10 * k - 9 * k**2 + 12 * T * k - 15 * T)


@theorem
def membership_necessity():
    """If q(kappa) > 0, kappa > 0 and 18 kappa < S then 5 T > 3 kappa^2."""
    with given(k > 0, q_of(k, T, F) > 0, 18 * k < S_of(T, F)):
        u = k * (S_of(T, F) - 18 * k) > 0
        return show(5 * T > 3 * k**2, using=[u])


@theorem
def kappa_above_larger_root_forces_5T_below_3kappa_squared():
    """If 0 < r1 <= r2 < kappa then 3 kappa^2 > 3 r1 r2 (= 5 T when 3 r1 r2 = 5 T).  Contrapositive: 5 T >= 3 kappa^2 and
    kappa > 0 exclude kappa > r2.  (Used with the strict test 5 T > 3 kappa^2.)"""
    with given(0 < r1, r1 <= r2, r2 < k):
        pos = show(r2 > 0)
        pos2 = show(k + r2 > 0, using=[pos])
        a = show(k * k > r2 * r2, using=[pos2])
        b = show(r2 * r2 >= r1 * r2, using=[pos])
        return show(3 * k * k > 3 * r1 * r2, using=[a, b])


@theorem
def margin_identity():
    """q(kappa) = 9 (r2 - kappa)(r1 - kappa)  [with the factorisation]: sign of kappa - r1 from q(kappa) > 0."""
    with given(9 * (r1 + r2) == S_of(T, F), 3 * r1 * r2 == 5 * T):
        return show(q_of(k, T, F) == 9 * (k - r1) * (k - r2))


@theorem
def margin_lower_bound():
    """If kappa < r1 <= r2: 9 (r2 - kappa) < S - 18 kappa, so  r1 - kappa > q(kappa)/(S - 18 kappa)."""
    with given(9 * (r1 + r2) == S_of(T, F), k < r1, r1 <= r2):
        return show(9 * (r2 - k) < S_of(T, F) - 18 * k)


@theorem
def gap_from_x_margin():
    """With 0 <= kappa < r <= 1:  sqrt(1-kappa) - sqrt(1-r) >= (r - kappa)/2.  Written with
    u = sqrt(1-kappa), v = sqrt(1-r):  u^2 - v^2 = r - kappa and u + v <= 2."""
    u, v = unknown("u"), unknown("v")
    with given(v >= 0, v < u, u <= 1):
        return show(2 * (u - v) >= u * u - v * v)


# ---------------------------------------------------------------------------------------------
# 5.  Exact examples.  Build a level from chosen roots r1 <= r2:  T = 3 r1 r2 / 5, S = 9 (r1 + r2).
# ---------------------------------------------------------------------------------------------
def level_from_roots(r_lo, r_hi):
    T_ = Q(3, 5) * r_lo * r_hi
    S_ = 9 * (r_lo + r_hi)
    F_ = 10 + 12 * T_ - S_
    return T_, F_


def rminus_is(T_, F_, r_lo):
    return q_of(r_lo, T_, F_) == 0


def member(T_, F_, kappa):
    """The test: 5 T > 3 kappa^2 and F > F_low(T, kappa).  Exact rational arithmetic."""
    return 5 * T_ > 3 * kappa**2 and F_ > F_low(T_, kappa)


def kappa_of(d, a):
    eps = Q(d) / Q(a)
    return eps * (2 - eps)


@theorem
def examples_agree_with_known_root():
    """Levels built from rational roots r_- = r1.  The test says r1 > kappa exactly when it is so."""
    cases = [(Q(1, 2), Q(1), Q(1, 3)), (Q(1, 2), Q(1), Q(1, 2)), (Q(1, 2), Q(1), Q(3, 5)), (Q(1, 4), Q(9, 10), Q(1, 5)),
             (Q(1, 4), Q(9, 10), Q(1, 4)), (Q(1, 4), Q(9, 10), Q(3, 10)), (Q(1, 10), Q(2, 3), Q(1, 20)),
             (Q(1, 10), Q(2, 3), Q(1, 2)), (Q(3, 4), Q(1), Q(7, 10)), (Q(3, 4), Q(1), Q(4, 5))]
    for lo, hi, kap in cases:
        T_, F_ = level_from_roots(lo, hi)
        if not rminus_is(T_, F_, lo) or not rminus_is(T_, F_, hi):
            return False
        if member(T_, F_, kap) != (lo > kap):
            return False
    return True


@theorem
def planar_level_agrees_with_eccentricity():
    """Coplanar (i = 0): T = 1 - e^2, F = 3 T - 5, r_- = T.  The test says gap > d iff e < 1 - d/a."""
    for e_num in range(1, 20):
        e0 = Q(e_num, 20)
        T_ = 1 - e0**2
        F_ = 3 * T_ - 5
        for d_num in range(1, 20):
            kap = kappa_of(Q(d_num, 20), 1)
            if member(T_, F_, kap) != (e0 < 1 - Q(d_num, 20)):
                return False
    return True


@theorem
def polar_plane_is_never_admissible():
    """T = 0: 3 kappa^2 > 0 = 5 T for every kappa > 0, so the necessary condition 5 T > 3 kappa^2 fails."""
    with given(k > 0):
        return show(3 * k**2 > 5 * 0)


@theorem
def worked_example_a_1_d_one_tenth():
    """a = 1, d = 1/10: kappa = 19/100, Theta_d = 3 kappa^2 / 5 = 1083/50000, and at Theta = 1/10
    F_low = 3031/1900.  q(kappa) = 0 there, and the realised range tops out above it
    (Phi_K = 10 + 12 T - 6 sqrt(15 T) ~ 3.85, checked by the integer inequality (11.2 - F_low)^2 > 36 * 1.5)."""
    kap = kappa_of(Q(1, 10), 1)
    T_ = Q(1, 10)
    fl = F_low(T_, kap)
    top_ok = (Q(112, 10) - fl) ** 2 > 36 * Q(15, 10)
    return (
        kap == Q(19, 100)
        and Q(3, 5) * kap**2 == Q(1083, 50000)
        and fl == Q(3031, 1900)
        and q_of(kap, T_, fl) == 0
        and top_ok
        and not member(T_, 1 - 3 * T_, kap)  # separatrix level F = 7/10 is lost
        and member(T_, Q(2), kap)  # F = 2 is admissible
    )


# ---------------------------------------------------------------------------------------------
# 6.  The two textbook joins.
# ---------------------------------------------------------------------------------------------
@theorem
def level_curve_is_one_orbit():
    """J4: the regular compact component of a level of Phi is one periodic orbit of the reduced flow."""
    return sorry("one degree of freedom, regular compact level curve is one orbit: textbook, not shown")


@theorem
def averaged_flow_is_the_model():
    """J1: the averaged Delaunay flow models the real flow; a = const there."""
    return sorry("Kepler averaging of the tide: textbook, not shown; see m1o-quadrupole-secular-classification J1")
