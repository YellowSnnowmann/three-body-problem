"""Scalar steps of h4-k7-clock-lifted-periapsis (see the markdown beside it).

The lemma is an independent osculating-element proof of the note 89 section 3
periapsis hit, in the large-eccentricity regime |s(0)| <= 1/2 (which forces
e(0) >= sqrt(3)/2).  The proof uses the lifted eccentricity-vector angle
(X, Z) = (1 - rho r, sqrt(rho) y) instead of Duhamel or an integrated-twice
argument.  The program checks only the exact scalar arithmetic and two
polynomial identities.  It assumes no calculus: the analytic steps J1 to J9 are
proved by hand in the .md, because chemlean has no derivative and no integral.

  J1  Newton in the units G(m1+m2)=1, for the pair (q,u) and the third body Y
        q'' = -q/r^3 + T,   Y'' = -(1+gamma)(mu1 F(x1)+mu2 F(x2)),
        rho = 2/r - |u|^2,  rho' = -2 u.T,  y = q.u,  B = q.T.     (.md sec 2)
  J2  the safe-prefix scalar estimates on [0,6.53]: |rho-1| <= 14.112 lam,
        r < 2.04, r|u| < 1.008, |T| <= lam r, |B| <= lam r^2,     (.md sec 3)
        |s-s0| <= 29 lam, |e-e0| <= 29 lam, rho >= 0.9859.
  J3  e0^2 = 1 - rho0 |s0|^2 = 1 - |s0|^2 >= 3/4, and rho0 = 1.   (.md sec 2)
  J4  the lifted angle theta with (X,Z) = e(cos t, sin t) exists continuously
        even if s = 0, and its exact rate is                          (.md sec 4)
        theta' = l/r + [X(l' y + l B) + Z rho' r]/e^2,  l = sqrt(rho).
  J5  the exact identity X^2 + Z^2 = e^2, and e^2 = 1 - rho |s|^2 <= 1
        because rho > 0.                                             (checked)
  J6  the remainder bound |rem| <= (sqrt(c1^2+c2^2)/e) lam <= 8 lam, by
        Cauchy-Schwarz, c1 <= 5.2296, c2 <= 4.1127, e >= 0.837.   (.md sec 5)
  JF  the turn integrals int_0^{2pi} u dθ = 2 pi, int u^2 = pi(2+e^2),
        int u^3 = pi(2+3e^2), u = 1 - e cos t.   (calculus, four named sorries)
  J7  dt/dθ <= u/(1 - a - 8 lam u) with a = 1 - rho^{3/2} <= 21.168 lam, and
        integrating gives t_m <= pi * C_UB < 6.53.                  (.md sec 6)
  J8  r(t_m) = (1-e)/rho <= 1 - e0 + 44 lam <= 1 - e0 + 157 lam.   (.md sec 7)
  J9  time reversal: w0 -> -w0, the scalars r, |u|, R, rho, T, B, e are kept
        (.md sec 8).

Every number below is exact rational; no float and no measurement.
"""

from chemlean import *

LAM = exact("1/1000")
SQ3_HALF_LO = exact("866/1000")  # sqrt(3)/2 > 866/1000   (0.866^2 = .749956 < .75)
E_MIN_LO = exact("837/1000")  # e >= sqrt(3)/2 - 29 lam > 837/1000
E_MAX = exact("1")  # e <= 1 exactly, since e^2 = 1 - rho |s|^2 and rho > 0
RHO_LO = exact("9859/10000")  # rho >= 1 - 14.112 lam
A_MAX = exact("21168/1000000")  # a = 1 - rho^{3/2} <= 21.168 lam
R_REM = 8  # |rem| <= 8 lam
PI_UP = exact("31416/10000")  # pi < 3.1416 (quoted)
TARGET = exact("653/100")  # 6.53


# ----------------------------------------------------- e0 >= sqrt(3)/2 from |s0|


@theorem
def s0_half_gives_e0_arithmetic():
    """|s0| <= 1/2 gives |s0|^2 <= 1/4, so e0^2 = 1 - |s0|^2 >= 3/4 = (sqrt(3)/2)^2.
    (1/2)^2 = 1/4 and 1 - 1/4 = 3/4, exactly."""
    return exact("1/2") ** 2 == exact("1/4") and 1 - exact("1/4") == exact("3/4")


@theorem
def s0_half_gives_e0():
    """Symbolic form: e0 >= 0, e0^2 = 1 - s0^2, -1/2 <= s0 <= 1/2 give e0^2 >= 3/4."""
    s0, e0 = unknown("s0"), unknown("e0")
    with given(
        s0 <= exact("1/2"),
        s0 >= exact("-1/2"),
        e0 >= 0,
        e0 * e0 == 1 - s0 * s0,
        example=[s0 == 0, e0 == 1],
    ):
        return show(e0 * e0 >= exact("3/4"), using=[exact("1/4") - s0 * s0])


@theorem
def sqrt3_half_exceeds_866_over_1000():
    """(866/1000)^2 = 749956/1000000 < 3/4 = (sqrt(3)/2)^2, so sqrt(3)/2 > 866/1000."""
    return exact("749956/1000000") == SQ3_HALF_LO**2 and exact("3/4") > SQ3_HALF_LO**2


@theorem
def e_min_is_positive():
    """e >= sqrt(3)/2 - 29 lam > 866/1000 - 29/1000 = 837/1000 > 0."""
    return SQ3_HALF_LO - 29 * LAM == E_MIN_LO and E_MIN_LO > 0


@theorem
def circle_identity():
    """(1 - rho r)^2 + rho y^2 = 1 - rho|s|^2, i.e. X^2 + Z^2 = e^2 with X = 1 - rho r,
    Z = sqrt(rho) y, using rho = 2/r - |u|^2, y = q.u, |s|^2 = r^2|u|^2 - y^2, r > 0.
    Exact algebraic identity after clearing r^2.  Checked as a rational identity."""
    r, rho, U, y, ss = (unknown(n) for n in ("r", "rho", "U", "y", "ss"))
    # rho = 2/r - U, ss = r^2 U - y^2 ; want (1 - rho r)^2 + rho y^2 = 1 - rho ss.
    # multiply through by r^2 after substituting rho r = 2 - U r :
    with given(
        rho * r == 2 - U * r,
        ss == r * r * U - y * y,
        example=[r == 1, rho == 1, U == 1, y == 0, ss == 1],
    ):
        return show(
            (1 - rho * r) ** 2 + rho * y * y == 1 - rho * ss,
            using=[y * y],
        )


@theorem
def e_squared_is_at_most_one():
    """e^2 = 1 - rho |s|^2 and rho >= 9859/10000 > 0, |s|^2 >= 0 give e^2 <= 1, so e <= 1.
    Exact: if e2 = 1 - rho ss with rho > 0, ss >= 0, then e2 <= 1."""
    rho, ss, e2 = (unknown(n) for n in ("rho", "ss", "e2"))
    with given(
        rho >= RHO_LO,
        ss >= 0,
        e2 == 1 - rho * ss,
        example=[rho == 1, ss == 0, e2 == 1],
    ):
        return show(e2 <= 1, using=[rho * ss])


@theorem
def the_exact_rate_identity():
    """The exact step of (11): X l y' + Z rho r' = l e^2 / r + X l B, with X = 1 - rho r,
    Z = l y, l^2 = rho, y' = U - 1/r + B, r' = y/r, e^2 = 1 - rho ss, and the inner
    relations rho r = 2 - U r, ss = r^2 U - y^2.  After multiplying by l and r the
    LHS - RHS is rho (y^2 + ss - r^2 U) with rho r = 2 - U r, hence zero."""
    r, rho, U, y, ss, B = (unknown(n) for n in ("r", "rho", "U", "y", "ss", "B"))
    with given(
        rho * r == 2 - U * r,
        ss == r * r * U - y * y,
        example=[r == 1, rho == 1, U == 1, y == 0, ss == 1, B == 0],
    ):
        return show(
            (1 - rho * r) * (U * r - 1 + B * r) + rho * y * y
            == (1 - rho * ss) + (1 - rho * r) * B * r,
            using=[rho * (y * y + ss - r * r * U)],
        )


# ------------------------------------------------------------------- drift and a


@theorem
def drift_constant_is_14_112():
    """|rho'| <= 2 |u| |T| <= 2 (1.008/r)(lam r) = 2.016 lam; over 7 units <= 14.112 lam.
    2 * 1008/1000 = 2016/1000 and 7 * 2016/1000 = 14112/1000 < 15."""
    return (
        2 * exact("1008/1000") == exact("2016/1000")
        and 7 * exact("2016/1000") == exact("14112/1000")
        and exact("14112/1000") < 15
    )


@theorem
def a_max_from_drift():
    """rho >= 1 - 14.112 lam, so rho^{3/2} >= 1 - (3/2)(14.112 lam) = 1 - 21.168 lam
    (convexity: (1-x)^{3/2} >= 1 - 3x/2 on [0,1]).  Hence a = 1 - rho^{3/2} <= 21.168 lam.
    The arithmetic: (3/2)(14.112) = 21.168."""
    return (
        exact("3/2") * exact("14112/1000") == exact("21168/1000")
        and exact("21168/1000000") == A_MAX
    )


@theorem
def convexity_step_hand():
    """The step (1-x)^{3/2} >= 1 - 3x/2 for 0 <= x <= 1 is by hand (f(x) = (1-x)^{3/2} -
    (1-3x/2) has f(0)=0 and f'(x) = (3/2)(1 - (1-x)^{1/2}) >= 0).  It is not a rational
    identity, so the program only records the constant: 3/2 is exact."""
    return exact("3/2") * 2 == 3


# ----------------------------------------------------------- remainder is at most 8 lam


@theorem
def remainder_coefficients():
    """c1 = |l'y| + |l B| <= (2.016/(2*0.99))*1.008 lam + 1.01*2.04^2 lam
       <= (1.0182)(1.008) lam + (1.01)(4.1616) lam = (1.02635 + 4.20322) lam = 5.22957 lam.
    c2 = |rho' r| <= 2.016*2.04 lam = 4.11264 lam."""
    c1 = exact("102635/100000") + exact("420322/100000")
    c2 = exact("2016/1000") * exact("204/100")
    return c1 == exact("522957/100000") and c2 == exact("411264/100000")


@theorem
def cauchy_gives_remainder_below_8_lam():
    """rem = (cos t (l'y+lB) + sin t (rho'r))/e.  Cauchy-Schwarz with cos^2+sin^2 = 1:
    |rem| <= sqrt((l'y+lB)^2 + (rho'r)^2)/e <= sqrt(c1^2 + c2^2) lam / e.
    c1 <= 522957/100000, c2 <= 411264/100000, so c1^2 + c2^2 <= 44.2623 <= (8*0.837)^2 = 44.836,
    and e >= 837/1000, giving |rem| <= 8 lam.  (Margin 44.2623 < 44.836.)"""
    c1 = exact("522957/100000")
    c2 = exact("411264/100000")
    return c1 * c1 + c2 * c2 <= (R_REM * E_MIN_LO) ** 2


@theorem
def cauchy_schwarz_on_the_circle():
    """(c cos t + d sin t)^2 <= c^2 + d^2 for every real t with cos^2+sin^2 = 1.
    Exact: (c^2 + d^2) - (c cos t + d sin t)^2 = (c sin t - d cos t)^2 >= 0."""
    c, d, ct, st = (unknown(n) for n in ("c", "d", "ct", "st"))
    with given(
        ct * ct + st * st == 1,
        example=[c == 1, d == 2, ct == 1, st == 0],
    ):
        return show(
            (c * ct + d * st) ** 2 <= c * c + d * d,
            using=[(c * st - d * ct) ** 2],
        )


# ------------------------------------------------------------- exact turn integrals


@theorem
def sorry_integral_of_u_over_a_turn():
    """int_0^{2 pi} (1 - e cos t) dt = 2 pi.  Antiderivative t - e sin t; sin(2 pi)=sin(0)=0.
    NOT checked by the program (chemlean has no integral): named sorry."""
    return sorry("integral of 1 - e cos t over [0, 2 pi] equals 2 pi (FTC, sin period)")


@theorem
def sorry_integral_of_u_squared_over_a_turn():
    """int_0^{2 pi} (1 - e cos t)^2 dt = pi (2 + e^2).  Expand: 1 - 2e cos t + e^2 cos^2 t;
    int cos = 0, int cos^2 = pi over a period.  Named sorry."""
    return sorry("integral of (1 - e cos t)^2 over [0, 2 pi] equals pi (2 + e^2)")


@theorem
def sorry_integral_of_u_cubed_over_a_turn():
    """int_0^{2 pi} (1 - e cos t)^3 dt = pi (2 + 3 e^2).  Expand;
    int 1 = 2 pi, int cos = int cos^3 = 0, int cos^2 = pi.  Named sorry."""
    return sorry("integral of (1 - e cos t)^3 over [0, 2 pi] equals pi (2 + 3 e^2)")


@theorem
def sorry_lifted_angle_is_globally_defined():
    """The continuous lift theta with (X,Z) = e (cos t, sin t) exists on [0, 6.53] because
    (X,Z) is continuous, never zero (X^2+Z^2 = e^2 >= (837/1000)^2 > 0), so arctan2(X,Z)
    unwraps to a continuous t -> theta(t).  NOT a program step: named sorry."""
    return sorry("continuous lift of the angle of a continuous nonvanishing vector")


# ----------------------------------------------------------------- the turn-time bound


@theorem
def one_over_one_minus_y_below_quadratic():
    """For 0 <= y <= 1/2: 1/(1-y) <= 1 + y + 2 y^2.  Exact:
    (1 + y + 2y^2)(1 - y) = 1 + y^2 - 2 y^3, so 1/(1-y) - (1+y+2y^2) = y^2(2y-1)/(1-y) <= 0."""
    y = unknown("y")
    with given(y >= 0, y <= exact("1/2"), example=[y == exact("1/2")]):
        return show(
            (1 + y + 2 * y * y) * (1 - y) >= 1,
            using=[-y * y * (2 * y - 1)],
        )


@theorem
def turn_time_upper_constant():
    """dt/dθ <= u/(1 - a - 8 lam u), u = 1 - e cos t, e <= E_MAX, a <= A_MAX.
    1/(1-x) <= 1 + x + 2x^2 with x = a + 8 lam u <= 1/2 gives
    t_m <= pi [ 2 + 2a + d(2+e^2) + 4a^2 + 4 a d (2+e^2) + 2 d^2 (2+3e^2) ],  d = 8 lam.
    With a = A_MAX, d = 8/1000, e = E_MAX this constant C_UB is below 6.53/pi."""
    a, d, e = A_MAX, R_REM * LAM, E_MAX
    two_e2 = 2 + e * e
    two_3e2 = 2 + 3 * e * e
    c_ub = 2 + 2 * a + d * two_e2 + 4 * a * a + 4 * a * d * two_e2 + 2 * d * d * two_3e2
    return PI_UP * c_ub < TARGET


@theorem
def turn_time_below_6_53():
    """The numerical value: with a = 0.021168, d = 0.008, e = 1 (so 2+e^2 = 3, 2+3e^2 = 5),
    C_UB = 2.070800, and pi < 3.1416, pi C_UB < 3.1416 * 2.070800 = 6.50563 < 6.53.
    Margin 0.0244."""
    a, d, e = A_MAX, R_REM * LAM, E_MAX
    two_e2 = 2 + e * e
    two_3e2 = 2 + 3 * e * e
    c_ub = 2 + 2 * a + d * two_e2 + 4 * a * a + 4 * a * d * two_e2 + 2 * d * d * two_3e2
    return PI_UP * c_ub < exact("6508/1000") and PI_UP * c_ub < TARGET


# --------------------------------------------------------------- the periapsis bound


@theorem
def periapsis_radius_below_44_lam():
    """At t_m, X = e, Z = 0, so r(t_m) = (1-e)/rho <= (1-e0+29 lam)/(1-14.112 lam).
    This is <= 1 - e0 + 44 lam because (1-e0+29lam) <= (1-e0+44lam)(1-14.112lam):
    difference = lam [15 - 14.112 (1 - e0 + 44 lam)] >= lam [15 - 14.112 * 1.044] > 0,
    using about 1 - e0 <= 1 and 44 lam <= 0.044.  (15 > 14.112 * 1.044 = 14.733.)"""
    return exact("14112/1000") * exact("1044/1000") < 15


@theorem
def forty_four_below_157():
    """44 lam < 157 lam, so the sharpened bound is stronger than note 89 (3)."""
    return 44 * LAM < 157 * LAM


@theorem
def shift_identity():
    """r = (1-e)/rho and 1-e <= 1-e0+29 lam, rho >= 1-14.112 lam together give
    r <= (1-e0+29 lam)/(1-14.112 lam).  Symbolic cross-multiplied form: for e0 <= 1,
    lam > 0, lam <= 1/1000,  (1-e0+29 lam) <= (1-e0+44 lam)(1-14.112 lam)."""
    e0, lam = unknown("e0"), unknown("lam")
    with given(
        e0 <= 1,
        e0 >= 0,
        lam > 0,
        lam <= LAM,
        example=[e0 == exact("1/2"), lam == LAM],
    ):
        return show(
            (1 - e0 + 29 * lam) <= (1 - e0 + 44 * lam) * (1 - exact("14112/1000") * lam),
            using=[lam * (15 - exact("14112/1000") * (1 - e0 + 44 * lam))],
        )


# Prints:
#
#     h4-k7-clock-lifted-periapsis: scalar checks pass (turn time < 6.53, r_m < 1-e0+44 lam)
#
@main
def main():
    print("h4-k7-clock-lifted-periapsis: scalar checks pass (turn time < 6.53, r_m < 1-e0+44 lam)")
