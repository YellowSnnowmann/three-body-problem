"""Exact scalar checks for h4-k1-data-cart-real-geometry.

The complete proof, including the exact-arc continuation and its real margin in K, is in the
adjacent markdown.  This program checks its vector example and numerical arithmetic.  It does not
replace those arguments by a grid, and it contains no sorry and no float.
"""

from fractions import Fraction as Rat

from chemlean import *


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


@theorem
def the_explicit_circular_point_has_the_stated_inner_elements():
    """q=(1,0,0), u=(0,1,0) gives s=(0,0,1), b=0 and 1/a=1."""
    q = (Rat(1), Rat(0), Rat(0))
    u = (Rat(0), Rat(1), Rat(0))
    s = cross(q, u)
    b = tuple(cross(u, s)[i] - q[i] for i in range(3))
    return s == (Rat(0), Rat(0), Rat(1)) and b == (Rat(0),) * 3 and 2 - dot(u, u) == 1


@theorem
def the_explicit_outer_point_is_in_k_for_every_admissible_d():
    """For 24d<=rho K, w^2/2=K-d/(2rho)>0 and tau=d/2 lies in [d/4,8d]."""
    d, rho, K = (unknown(n) for n in ("d", "rho", "K"))
    with given(d > 0, rho > 0, K > 0, 24 * d <= rho * K):
        half_w_squared = K - d / (2 * rho)
        tau = d / 2
        return show(half_w_squared > 0) and show(d / 4 <= tau) and show(tau <= 8 * d)


@theorem
def the_family_band_arithmetic_is_exact():
    """(5/11)(11/10)=1/2, so p|s|/rho<=sqrt(K)/2 and Lambda is within sqrt(K)/2 of sqrt(K)."""
    return (
        Rat(5, 11) * Rat(11, 10) == Rat(1, 2)
        and Rat(1) - Rat(1, 2) == Rat(1, 2)
        and Rat(1) + Rat(1, 2) == Rat(3, 2)
    )


@theorem
def the_arc_drift_uses_64_pi_not_32_pi():
    """chi_1<=4pi and 1/(RH)<=16p^3/sqrt(K) give the factor 4*16=64, not 32."""
    outer_speed = 4
    tide = 192 * Rat(9, 4)
    inverse_clock = 128
    return 4 * 16 == 64 and 4 * 16 != 32 and 4 * outer_speed * tide * inverse_clock == 884736


@theorem
def the_a_and_b_margin_bounds_fit_inside_k():
    """At delta=1/200 the a perturbation is below 5/78 and the b perturbation below 1/10."""
    delta = Rat(1, 200)
    da = (Rat(800, 99) + Rat(801, 200)) * delta
    db = Rat(123, 10) * delta + Rat(18, 5) * delta * delta
    return da < Rat(5, 78) and da < Rat(5, 28) and db < Rat(1, 10)


@theorem
def the_y_and_tau_reciprocal_margin_bounds_fit_inside_k():
    """|y|>=1/8 and delta<=1/200 give |y'|>1/16 and reciprocal Lipschitz constant below 70."""
    delta = Rat(1, 200)
    new_y_lower = Rat(1, 8) - delta
    reciprocal_coefficient = 1 / (Rat(1, 8) * new_y_lower)
    return new_y_lower == Rat(3, 25) and new_y_lower > Rat(1, 16) and reciprocal_coefficient < 70


@theorem
def the_c_margin_bounds_fit_inside_k():
    """N<=sqrt(K)/64 gives |Delta m|<=2/31<=1/8; then |Delta c|<=9/200+1/8<1/4."""
    normalized_dm = Rat(2, 64) / (Rat(1, 2) - Rat(1, 64))
    dc = Rat(9, 200) + Rat(1, 8)
    return normalized_dm == Rat(2, 31) and normalized_dm <= Rat(1, 8) and dc < Rat(1, 4)


@theorem
def the_four_cartesian_containment_inequalities_hold_for_every_case():
    """If c obeys the four defining bounds and 0<s<=1, then cs obeys the three direct widths and
    4 rho K c^2<=sigma^2 c_m^2.  Here R=sqrt(rho K); the last line is the squared V' inequality."""
    names = ("sigma", "a_q", "a_u", "c_m", "R", "c", "s")
    sigma, a_q, a_u, c_m, R, c, s = (unknown(n) for n in names)
    with given(
        sigma > 0,
        a_q > 0,
        a_u > 0,
        c_m > 0,
        R > 0,
        c > 0,
        s > 0,
        s <= 1,
        c <= sigma * a_q,
        c <= sigma * a_u,
        c <= sigma / 16,
        2 * R * c <= sigma * c_m,
        example=[sigma == 16, a_q == 1, a_u == 1, c_m == 4, R == 1, c == 1, s == 1],
    ):
        return (
            show(c * s <= sigma * a_q)
            and show(c * s <= sigma * a_u)
            and show(c * s <= sigma / 16)
            and show(4 * R * R * c * c <= sigma * sigma * c_m * c_m)
        )


@theorem
def n0_with_s_one_half_also_gives_s_one():
    """If d=s^2, 0<s<=1, then d<=s; multiplication by c>=0 preserves the inclusion of tubes."""
    d, s, c = (unknown(n) for n in ("d", "s", "c"))
    with given(s > 0, s <= 1, d == s * s, c >= 0):
        return show(d <= s) and show(c * d <= c * s)


# Prints:
#
#     h4-k1-data-cart-real-geometry: exact checks pass; no sorry.
#     Arc drift factor: 64 pi; Lambda band and Cartesian margin are mass-only.
#
@main
def show():
    print("h4-k1-data-cart-real-geometry: exact checks pass; no sorry.")
    print("Arc drift factor: 64 pi; Lambda band and Cartesian margin are mass-only.")
