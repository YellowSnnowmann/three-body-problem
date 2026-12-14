"""Scalar steps of h4-k7-clock-lifted-hit (see the markdown beside it).

The lemma is the lifted-eccentricity-angle route to a note 89 section 3 periapsis,
in the large-eccentricity regime |s(0)| <= 1/2 (which forces e(0) >= sqrt(3)/2),
under the hypothesis that the classical solution exists on [0,7] and all mutual
distances are positive there.  The program checks the exact scalar arithmetic.
The analytic steps J1 to J9 are proved by hand in the .md. The linear, quadratic and cubic
turn integrals and the cos^2 window bound are imported from independently strict
K7-I06a/I07a/I08a/I11a; the absolute-wave and by-parts steps use the merged chemlean
rules (ADRs 46, 47) where their scope reaches, and the angle-lift rule (ADR 49) keeps a
supplied matching lift.  The open steps stay named `sorry`s below: the arbitrary-interval
period bound (I02 remainder), the zero-width by-parts case (I14 remainder), the change of
variables in the angle (I13), and the existence of the lift for a general continuous path
(A17).

The whole point is the turn-time bound t_m <= 6.5275 < 6.53 reached WITHOUT any
circularity.  The earlier write-up integrated dt/dtheta over the turn window W and
used the safe-prefix estimates, which hold only on a prefix; that is circular
unless the window is already known to sit inside the prefix.  The repair is a
dichotomy, evaluated on the fixed horizon 7 (note 89's own horizon):

  * (b) t_m > 7 is impossible.  If the lifted angle has not reached a multiple of
    2 pi by time 7, then the elapsed length 7 = int_0^7 dt = int (dt/dtheta) dtheta
    over an arc of length < 2 pi, and the PERIODIC majorant
        dt/dtheta <= (1 - e0 cos t + 29 lambda |cos t|) / (1 - A - 16 lambda)
    (a function of the angle alone, 2 pi-periodic) gives
        7 <= (2 pi + 4 * 29 lambda)/(1 - 21.168 lambda - 16 lambda) <= 6.646 < 7,
    a contradiction.  Hence t_m <= 7 and W = image[0,t_m] lies inside [0,7].
  * (a) With W inside [0,7] the SHARP window integral is non-circular.  It keeps
    the eccentricity variation e = e0 + g through the single quantity
        M1 = int_W g cos t dt,
    bounded SHARPLY (not by the crude max|de/dtheta| * int|sin|, which is not
    sharp) by the correlation
        |M1| <= sup|de/dt| * int_W (dt/dtheta)|sin t| dt <= 4.113 lambda * 4.672
             <= 19.22 lambda,
    so t_m <= 6.5275 < 6.53.

Every number below is exact rational; no float and no measurement.
"""

from chemlean import *

_i06 = use("h5-mech-k7-i06a")
_i07 = use("h5-mech-k7-i07a")
_i08 = use("h5-mech-k7-i08a")
_i11 = use("h5-mech-k7-i11a")

LAM = exact("1/1000")
PI_UP = exact("31416/10000")  # pi < 3.1416 (quoted)
TARGET = exact("653/100")  # 6.53
QUARTER = exact("1/4")

SQ3_HALF_LO = exact("866/1000")  # sqrt(3)/2 > 866/1000  (0.866^2 = .749956 < .75)
E_MIN_LO = exact("837/1000")  # e >= sqrt(3)/2 - 29 lam > 837/1000
E_MAX = exact("1")  # e <= 1 exactly
R_REM = 8  # |rem| <= 8 lam

# safe-prefix constants on [0, 7] (section 2 of the .md; condition (1) is calibrated
# for time seven, 2.016 * 7 = 14.112 < 15)
DELTA = exact("14112/1000000")  # |rho - 1| <= 14.112 lam
A_MAX = exact("3/2") * DELTA  # a = 1 - rho^{3/2} <= 21.168 lam
R_MAX = exact("204/100")  # r < 2.04
RU_MAX = exact("1008/1000")  # r |u| < 1.008
RHO_PRIME = exact("2016/1000000")  # |rho'| <= 2.016 lam
DTAU = exact("4113/1000000")  # sup |de/dt| <= 4.113 lam
GMAX = exact("28791/1000000")  # |e - e0| <= 28.791 lam  (4.113 * 7 = 28.791)
DTMAX = exact("2077206/1000000")  # sup dt/dtheta <= 2.077206
GDMAX = exact("8544/1000000")  # sup |de/dtheta| <= 8.544 lam
CASEB = exact("6646/1000")  # the periodic majorant over a turn: 6.646 < 7


# ----------------------------------------------------- e0 >= sqrt(3)/2 from |s0|


@theorem
def s0_half_gives_e0_arithmetic():
    """|s0| <= 1/2 gives |s0|^2 <= 1/4, so e0^2 = 1 - |s0|^2 >= 3/4 = (sqrt(3)/2)^2."""
    return exact("1/2") ** 2 == exact("1/4") and 1 - exact("1/4") == exact("3/4")


@theorem
def s0_half_gives_e0():
    """Symbolic: e0 >= 0, e0^2 = 1 - s0^2, -1/2 <= s0 <= 1/2 give e0^2 >= 3/4."""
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
def sqrt3_half_exceeds_866():
    """(866/1000)^2 = 749956/1000000 < 3/4, so sqrt(3)/2 > 866/1000."""
    return exact("749956/1000000") == SQ3_HALF_LO**2 and exact("3/4") > SQ3_HALF_LO**2


@theorem
def e_min_is_positive():
    """e >= sqrt(3)/2 - 29 lam > 866/1000 - 29/1000 = 837/1000 > 0."""
    return SQ3_HALF_LO - 29 * LAM == E_MIN_LO and E_MIN_LO > 0


@theorem
def circle_identity():
    """(1 - rho r)^2 + rho y^2 = 1 - rho|s|^2, i.e. X^2 + Z^2 = e^2 with X = 1 - rho r,
    Z = sqrt(rho) y, rho = 2/r - |u|^2, y = q.u, |s|^2 = r^2|u|^2 - y^2, r > 0."""
    r, rho, U, y, ss = (unknown(n) for n in ("r", "rho", "U", "y", "ss"))
    with given(
        rho * r == 2 - U * r,
        ss == r * r * U - y * y,
        example=[r == 1, rho == 1, U == 1, y == 0, ss == 1],
    ):
        return show((1 - rho * r) ** 2 + rho * y * y == 1 - rho * ss, using=[y * y])


@theorem
def e_squared_is_at_most_one():
    """e^2 = 1 - rho|s|^2 and rho > 0, |s|^2 >= 0 give e^2 <= 1, so e <= 1."""
    rho, ss, e2 = (unknown(n) for n in ("rho", "ss", "e2"))
    with given(
        rho >= exact("985888/1000000"),
        ss >= 0,
        e2 == 1 - rho * ss,
        example=[rho == 1, ss == 0, e2 == 1],
    ):
        return show(e2 <= 1, using=[rho * ss])


@theorem
def the_exact_rate_identity():
    """X l y' + Z rho r' = l e^2 / r + X l B, with X = 1 - rho r, Z = l y, l^2 = rho,
    y' = U - 1/r + B, r' = y/r, e^2 = 1 - rho ss, and rho r = 2 - U r, ss = r^2 U - y^2."""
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


# ------------------------------------------------ safe-prefix constants on [0,7]


@theorem
def drift_constant_is_14_112():
    """|rho'| <= 2 |u| |T| <= 2 (1.008/r)(lam r) = 2.016 lam; over 7 time units
    |rho - 1| <= 2.016 * 7 * lam = 14.112 lam.  Checked: 2.016 * 7 * lam = DELTA."""
    return exact("2016/1000") * 7 * LAM == DELTA


@theorem
def a_max_from_drift():
    """rho >= 1 - 14.112 lam, so rho^{3/2} >= 1 - (3/2)(14.112 lam) = 1 - 21.168 lam
    (convexity: (1-x)^{3/2} >= 1 - 3x/2 on [0,1]).  Hence a = 1 - rho^{3/2} <= A_MAX."""
    return exact("3/2") * DELTA == A_MAX and exact("21168/1000000") == A_MAX


@theorem
def r_and_ru_bounds():
    """r <= 2/rho <= 2/(1 - 14.112 lam) < 2.04 and r|u| <= 1/sqrt(rho) < 1.008.
    Checked as: 2.04 (1 - 14.112 lam) >= 2 and 1.008^2 (1 - 14.112 lam) >= 1."""
    return R_MAX * (1 - DELTA) >= 2 and RU_MAX**2 * (1 - DELTA) >= 1


@theorem
def sup_de_dt_is_4_113():
    """|b'| <= 2 lam r^2 |u| = 2 lam r (r|u|) <= 2 * 2.04 * 1.008 lam = 4.11264 lam
    <= 4.113 lam, and |de/dt| = |b.b'|/e <= |b'|."""
    return 2 * R_MAX * RU_MAX * LAM <= DTAU


@theorem
def e_variation_is_28_791():
    """|e - e0| <= |b'| * 7 <= 4.113 * 7 lam = 28.791 lam."""
    return DTAU * 7 <= GMAX


@theorem
def sup_dt_dtheta_is_2_077206():
    """dt/dtheta = u/(rho^{3/2} - 8 lam u) <= 2/(1 - A_MAX - 16 lam) <= 2.077206,
    using u <= 2 and rho^{3/2} >= 1 - A_MAX, 8 lam u <= 16 lam."""
    return 2 / (1 - A_MAX - 16 * LAM) <= DTMAX


@theorem
def sup_de_dtheta_is_8_544():
    """|de/dtheta| = |de/dt| (dt/dtheta) <= 4.113 * 2.077206 lam = 8.5436 lam <= 8.544 lam."""
    return DTAU * DTMAX <= GDMAX


# ------------------------------------------------------- the remainder at most 8 lam


@theorem
def remainder_coefficients():
    """c1 = |l'y| + |l B| and c2 = |rho' r| on [0,7], with l in [0.99,1.01], |y| < 1.008,
    r < 2.04, |rho'| <= 2.016 lam:
      |l'y| <= 2.016 lam * 1.008 / 1.98 = 1.0264 lam,
      |l B| <= 1.01 * lam * 2.04^2 = 4.2033 lam,   so  c1 <= 5.2297 lam;
      |rho' r| <= 2.016 * 2.04 lam = 4.1127 lam,   so  c2 <= 4.1127 lam."""
    piece1 = RHO_PRIME * RU_MAX / exact("198/100")
    piece2 = exact("101/100") * R_MAX**2 * LAM
    c2 = RHO_PRIME * R_MAX
    return (
        piece1 <= exact("10264/10000000")
        and piece2 <= exact("42033/10000000")
        and c2 <= exact("41127/10000000")
        and piece1 + piece2 <= exact("52297/10000000")
    )


@theorem
def cauchy_gives_remainder_below_8_lam():
    """rem = (cos t (l'y+lB) + sin t (rho'r))/e.  Cauchy-Schwarz with cos^2+sin^2 = 1:
    |rem| <= sqrt((l'y+lB)^2 + (rho'r)^2)/e <= sqrt(c1^2 + c2^2)/e.
    c1 <= 5.2297 lam, c2 <= 4.1127 lam, so c1^2 + c2^2 <= 44.262 lam^2 <= (8 * 0.837 lam)^2
    = 44.836 lam^2, and e >= 837/1000, giving |rem| <= 8 lam."""
    c1 = exact("52297/10000000")
    c2 = exact("41127/10000000")
    return c1 * c1 + c2 * c2 <= (R_REM * LAM * E_MIN_LO) ** 2


@theorem
def cauchy_schwarz_on_the_circle():
    """(c cos t + d sin t)^2 <= c^2 + d^2 for real t with cos^2+sin^2=1."""
    c, d, ct, st = (unknown(n) for n in ("c", "d", "ct", "st"))
    with given(
        ct * ct + st * st == 1,
        example=[c == 1, d == 2, ct == 1, st == 0],
    ):
        return show((c * ct + d * st) ** 2 <= c * c + d * d, using=[(c * st - d * ct) ** 2])


# ------------------------- calculus (strict imports; wave, by-parts and lift rules)


@theorem
def integral_of_u_over_a_turn():
    """The exact full-turn linear integral, imported from strict K7-I06a."""
    return _i06.one_turn_integral_is_two_pi()


@theorem
def integral_of_u_squared_over_a_turn():
    """The exact full-turn quadratic integral, imported from strict K7-I07a."""
    return _i07.integral_over_one_turn()


@theorem
def integral_of_u_cubed_over_a_turn():
    """The exact full-turn cubic integral and endpoint algebra, from strict K7-I08a."""
    return _i08.I08a_assembled()


@theorem
def sorry_integral_of_abs_sin_over_a_period():
    """int_0^{2 pi} |sin t| dt = 4, exactly, by `abs_wave_integral` at the exact pi ends.

    Formerly a named sorry.  The sign split at the zeros 0, pi, 2 pi and the endpoint
    values sin 0 = sin(2 pi) = 0, sin(pi/2) = 1 are recomputed by the checker, with
    F = -cos t changing at sin t.  The subinterval bound is the next theorem, which uses
    `abs_wave_integral`'s window rule.
    """
    t = angle("t")
    turn = 2 * pi_angle
    total = abs_wave_integral(-cos(t), [(t, 1)], by=t, wave=sin(t), start=0, end=turn)
    return show(total == 4)


@theorem
def abs_sin_over_a_subinterval_is_at_most_four():
    """For 0 <= a <= b <= 2 pi, int_a^b |sin t| dt <= 4, by the window rule.

    The window [a, b] lies inside the whole period [0, 2 pi], whose integral is 4; the
    three orders are hypotheses, as the rule requires.  This is the conditional machine
    form of the 'hence' in the period statement.
    """
    t, a, b = angle("t"), angle("a"), angle("b")
    turn = 2 * pi_angle
    whole = abs_wave_integral(-cos(t), [(t, 1)], by=t, wave=sin(t), start=0, end=turn)
    part = abs_wave_integral(None, [(t, 1)], by=t, wave=sin(t), start=a, end=b)
    with given(a >= 0, b >= a, b <= turn):
        return show(part <= 4, using=[part <= whole])


@theorem
def sorry_abs_sin_over_any_interval_of_length_at_most_two_pi():
    """For any real a and any length L with 0 <= L <= 2 pi, int_a^{a+L} |sin t| dt <= 4.

    This is the arbitrary-interval 'hence' of the original period statement, beyond the
    subinterval [a, b] with 0 <= a <= b <= 2 pi that the window rule proves above.  It
    needs the periodicity of |sin| and a change of variable that shifts the parameter by a
    whole number of turns; the window rule compares only windows inside one chosen period,
    and chemlean has no substitution that shifts the parameter by a whole turn.  Named
    sorry, the exact periodic remainder.  The period value and the subinterval bound are
    proved above.
    """
    return sorry(
        "for any real a and length L with 0 <= L <= 2 pi, int_a^{a+L} |sin t| dt <= 4 "
        "(periodicity and a whole-turn change of variable are missing)"
    )


@theorem
def sorry_integral_of_abs_cos_over_a_period():
    """int_0^{2 pi} |cos t| dt = 4 and int_0^{2 pi} cos t dt = 0, both exact.

    Formerly a named sorry.  The absolute value is `abs_wave_integral` with F = sin t at
    the whole-turn ends; the signed integral is `integral` of the same antiderivative,
    whose value is sin(2 pi k) - sin 0 = 0 with the exact whole-turn sine.
    """
    t = angle("t")
    turn = whole_turn(1)
    absolute = abs_wave_integral(sin(t), [(t, 1)], by=t, wave=cos(t), start=0, end=turn)
    signed = integral(sin(t), [(t, 1)], by=t, start=0, end=turn)
    return show(absolute == 4) and show(signed == 0)


@theorem
def sorry_integral_of_cos_times_abs_sin():
    """int_W cos t |sin t| dt = -(1/2) sin(theta0) |sin(theta0)| for W = [theta0, 2 pi k].

    Formerly a named sorry.  `abs_wave_integral` takes the closed form with F = sin^2 t / 2
    (the polynomial antiderivative that is zero where the sine is; its change is
    cos t sin t = cos t |sin t| where the sine is not below zero).  At the whole turn
    sin(2 pi k) = 0, so only the lower end contributes, giving the stated value.
    """
    t, theta0, k = angle("t"), angle("theta0"), integer("k")
    area = abs_wave_integral(
        sin(t) ** 2 / 2,
        [(t, 1)],
        by=t,
        wave=sin(t),
        start=theta0,
        end=whole_turn(k),
        factor=cos(t),
    )
    return show(area == -sin(theta0) * abs(sin(theta0)) / 2)


@theorem
def sorry_integral_of_cos_squared_times_abs_sin():
    """int_0^{2 pi} cos^2 t |sin t| dt = 4/3, and at most 4/3 over a subinterval.

    Formerly a named sorry.  With F = -cos^3 t / 3 (change cos^2 t sin t) and the factor
    cos^2 t, `abs_wave_integral` runs the sign split over the four quarters.  The window
    theorem below gives the subinterval bound from the nonnegative factor cos^2 t.
    """
    t = angle("t")
    turn = 2 * pi_angle
    area = abs_wave_integral(
        -(cos(t) ** 3) / 3,
        [(t, 1)],
        by=t,
        wave=sin(t),
        start=0,
        end=turn,
        factor=cos(t) ** 2,
    )
    return show(area == exact("4/3"))


@theorem
def cos_squared_abs_sin_over_a_subinterval_is_at_most_four_thirds():
    """For 0 <= a <= b <= 2 pi, int_a^b cos^2 t |sin t| dt <= 4/3, by the window rule.

    The factor cos^2 t is a nonnegative even power of a wave, so the window rule applies.
    """
    t, a, b = angle("t"), angle("a"), angle("b")
    turn = 2 * pi_angle
    whole = abs_wave_integral(
        -(cos(t) ** 3) / 3,
        [(t, 1)],
        by=t,
        wave=sin(t),
        start=0,
        end=turn,
        factor=cos(t) ** 2,
    )
    part = abs_wave_integral(None, [(t, 1)], by=t, wave=sin(t), start=a, end=b, factor=cos(t) ** 2)
    with given(a >= 0, b >= a, b <= turn):
        return show(part <= exact("4/3"), using=[part <= whole])


@theorem
def integral_of_cos_squared_over_a_period():
    """The exact cos^2 window bound, imported from strict K7-I11a."""
    return _i11.window_integral_at_most_pi_plus_quarter()


@theorem
def sorry_integration_by_parts_for_M1():
    """M1 = int_W (e - e0) cos t dt = -int_W (de/dt) sin t dt on W = [theta0, 2 pi k].

    Formerly a named sorry; now `by_parts` (ADR 47).  The product F = (e - e0) sin t has
    the rate (e - e0) cos t + edot sin t along t' = 1, e' = edot, so the closing integral's
    value is [F] at the ends less the open integral.  The boundary term vanishes because
    e(theta0) = e0 kills the lower end and sin(2 pi k) = 0 kills the upper one; these are
    the lemma's hypotheses, given below with the positive width theta0 < 2 pi k that the
    rule needs for a changing unknown.
    """
    t, e, edot, e0, e_a, e_b = (unknown(n) for n in ("t", "e", "edot", "e0", "e_a", "e_b"))
    theta0, k = angle("theta0"), integer("k")
    m1, m2 = by_parts(
        e - e0,
        sin(t),
        [(t, 1), (e, edot)],
        by=t,
        start=theta0,
        end=whole_turn(k),
        at_start=[(e, e_a)],
        at_end=[(e, e_b)],
    )
    with given(whole_turn(k) > theta0, e_a == e0):
        return show(m1 == -m2)


@theorem
def sorry_integration_by_parts_for_M1_at_zero_width():
    """The case theta0 = 2 pi k: W is one point, so both integrals are zero and equal.

    `by_parts` needs the ends of a changing unknown to differ, so the theorem above covers
    theta0 < 2 pi k only.  At theta0 = 2 pi k the window has no width, the identity holds
    with both sides 0, but chemlean cannot form an integral over a point without that rule.
    Named sorry, the exact remaining case.
    """
    return sorry(
        "int_W (e-e0) cos t dt = -int_W (de/dt) sin t dt for the zero-width window "
        "W = [2 pi k, 2 pi k] (by_parts needs distinct ends)"
    )


_lift_x, _lift_z, _lift_p, _lift_q = (unknown(n) for n in ("x", "z", "p", "q"))
_lift_dp, _lift_dq = unknown("dp"), unknown("dq")
_lift_theta = angle("theta")
_lift_motion = [
    (_lift_x, _lift_p),
    (_lift_z, _lift_q),
    (_lift_p, _lift_dp),
    (_lift_q, _lift_dq),
]


@theorem
def a_matching_supplied_angle_stays_a_lift():
    """A supplied angle that matches the point exactly at the start stays a lift.

    This is the scoped `lift_angle` result (ADR 49): on a nonvanishing point (the
    `throughout`), an angle theta with the rate (x z' - z x')/(x^2 + z^2) whose start
    matches x = e cos theta, z = e sin theta is kept as that angle for ever.  It assumes a
    differentiable motion and an angle that already matches at the start; it does not show
    that a general continuous path has such an angle, that is the remaining obligation in
    the named sorry below.
    """
    return lift_angle(
        _lift_x, _lift_z, _lift_motion, _lift_theta, throughout=[_lift_x**2 + _lift_z**2 > 0]
    )


@theorem
def lifted_angle_matches_at_the_start():
    """Given x^2 + z^2 > 0, the exact match x = e cos theta, z = e sin theta lasts for ever.

    Joins the `lift_angle` claims to the exact start match and the always-match, with
    e = sqrt(x^2 + z^2).  The nonvanishing is assumed and listed, as `lift_angle` requires.
    """
    with given(_lift_x**2 + _lift_z**2 > 0):
        e = sqrt(_lift_x**2 + _lift_z**2)
        lifted = [
            *_lift_motion,
            (_lift_theta, (_lift_x * _lift_q - _lift_z * _lift_p) / (_lift_x**2 + _lift_z**2)),
        ]
        return joined(
            [a_matching_supplied_angle_stays_a_lift],
            lifted,
            start=[_lift_x == e * cos(_lift_theta), _lift_z == e * sin(_lift_theta)],
            always=[_lift_x == e * cos(_lift_theta), _lift_z == e * sin(_lift_theta), e > 0],
            throughout=[_lift_x**2 + _lift_z**2 > 0],
        )


@theorem
def sorry_lifted_angle_is_globally_defined():
    """The continuous lift theta of a continuous nonvanishing (X,Z) exists, for a general
    continuous path.

    This is the original obligation, and it stays open: the angle motion must be extended
    along the whole path, including through turns of the angle, and every point off the
    origin must have a start angle (K7-A16).  `lift_angle` above only keeps a supplied
    differentiable angle that already matches at the start, so it does not show this.  Named
    sorry, the full remaining existence and general-continuous-path obligation.
    """
    return sorry(
        "continuous lift of the angle of a continuous nonvanishing vector: existence of the "
        "extended angle motion for a general continuous path (K7-A16/A17)"
    )


@theorem
def sorry_change_of_variables_angle_time():
    """On a monotonically increasing angle clock, int_0^t ds = int_{theta(0)}^{theta(t)}
    (ds/dtheta) dtheta, and for a 2 pi-periodic k >= 0 the integral over an interval of
    length <= 2 pi is at most int_0^{2 pi} k.  Named sorry (FTC/substitution)."""
    return sorry("substitution t <-> theta, and periodicity of the majorant")


# ---------------------------------------------------------------- the turn time


@theorem
def one_over_one_minus_y_below_quadratic():
    """For y <= 1/2 and 1 - y > 0: 1/(1-y) <= 1 + y + 2 y^2.
    Exact: (1+y+2y^2)(1-y) = 1 + y^2 - 2 y^3, so (1+y+2y^2) - 1/(1-y) = y^2(1-2y)/(1-y) >= 0."""
    y = unknown("y")
    with given(y <= exact("1/2"), example=[y == exact("1/2")]):
        return show((1 + y + 2 * y * y) * (1 - y) >= 1, using=[-y * y * (2 * y - 1)])


@theorem
def case_b_periodic_majorant_below_seven():
    """Case (b) of the dichotomy.  The PERIODIC majorant
        dt/dtheta <= U(t)/(1 - A_MAX - 16 lam),  U(t) = 1 - e0 cos t + GMAX |cos t|,
    is a non-negative 2 pi-periodic function of the angle alone.  Over a turn,
        int_0^{2 pi} U dt = 2 pi + 4 GMAX,
    so a turn takes at most (2 pi + 4 GMAX)/(1 - A_MAX - 16 lam) <= 6.646 < 7.
    Hence if the angle had not reached the next multiple of 2 pi by time 7, the elapsed
    length 7 = int_0^7 dt would be at most 6.646: impossible, so t_m <= 7."""
    d0 = 1 - A_MAX - 16 * LAM
    i_tot = (2 * PI_UP + 4 * GMAX) / d0
    return i_tot <= CASEB and CASEB < 7 and i_tot < 7


@theorem
def sharp_integral_bounds():
    """The three integrals of the SHARP bound, in lam-units of the integrand times |sin|:
      j_s = int u   |sin| <= 4 + 1/2 + (1/2) gdmax (pi + 1/4) = 4.5145,
      j_t = int u^2 |sin| <= 4 + 1 + gdmax (pi + 1/4) + gmax^2 (pi + 1/4) + 4/3 = 6.3652,
      j_v = int u^3 |sin| <= 4 j_s = 18.058.
    The '+1/2' is (e0/2) sin(theta0) |sin(theta0)| <= 1/2 (e0 <= 1); the gdmax (pi+1/4)
    terms are the e-variation, bounded by parts; the gmax^2 (pi+1/4) term in j_t is a
    nonnegative slack not needed by the direct expansion, so the bound is valid but loose.
    Checked as exact rational inequalities."""
    js = 4 + exact("1/2") + exact("1/2") * GDMAX * (PI_UP + QUARTER)
    jt = 4 + 1 + GDMAX * (PI_UP + QUARTER) + GMAX * GMAX * (PI_UP + QUARTER) + exact("4/3")
    jv = 4 * js
    return js <= exact("45145/10000") and jt <= exact("63652/10000") and jv <= exact("180580/10000")


@theorem
def M1_is_19_22_lam():
    """|M1| <= sup|de/dt| * I with I = int_W (dt/dtheta) |sin t| dt.  By the quadratic
    expansion of dt/dtheta = u/(1 - a - 8 lam u), a <= A_MAX,
      I <= (1 + A + 2 A^2) j_s + (8 lam + 32 A lam) j_t + 128 lam^2 j_v <= 4.6717,
    so |M1| <= 4.113 * 4.6717 lam = 19.2147 lam <= 19.22 lam.  Exact check below."""
    js = 4 + exact("1/2") + exact("1/2") * GDMAX * (PI_UP + QUARTER)
    jt = 4 + 1 + GDMAX * (PI_UP + QUARTER) + GMAX * GMAX * (PI_UP + QUARTER) + exact("4/3")
    jv = 4 * js
    c1 = 1 + A_MAX + 2 * A_MAX * A_MAX
    c2 = 8 * LAM + 32 * A_MAX * LAM
    c3 = 128 * LAM * LAM
    big_i = c1 * js + c2 * jt + c3 * jv
    return DTAU * big_i <= exact("1922/100000")


@theorem
def turn_time_below_6_53():
    """Case (a) of the dichotomy.  With W = [theta(0), 2 pi k] inside [0,7] and the SHARP
    window integral (t_m = int_W (dt/dtheta) dtheta <= c1 J1 + c2 J2 + c3 J3) with
      J1 <= 2 pi + |M1|, J2 <= 3 pi + 2|M1| + (2 GMAX + GMAX^2)(pi+1/4), J3 <= 5 pi + 48 GMAX,
    |M1| <= 19.22 lam, GMAX <= 28.791 lam, A = 21.168 lam: t_m <= 6.5275 < 6.53.
    THE KEY THEOREM.  Exact rationals below."""
    js = 4 + exact("1/2") + exact("1/2") * GDMAX * (PI_UP + QUARTER)
    jt = 4 + 1 + GDMAX * (PI_UP + QUARTER) + GMAX * GMAX * (PI_UP + QUARTER) + exact("4/3")
    jv = 4 * js
    c1 = 1 + A_MAX + 2 * A_MAX * A_MAX
    c2 = 8 * LAM + 32 * A_MAX * LAM
    c3 = 128 * LAM * LAM
    big_i = c1 * js + c2 * jt + c3 * jv
    m1 = DTAU * big_i
    t_m = (
        c1 * (2 * PI_UP + m1)
        + c2 * (3 * PI_UP + 2 * m1 + 2 * GMAX * (PI_UP + QUARTER) + GMAX * GMAX * (PI_UP + QUARTER))
        + c3 * (5 * PI_UP + GMAX * 48)
    )
    return t_m < TARGET and t_m < exact("6528/1000") and m1 <= exact("1922/100000")


# ------------------------------------------------------------- the periapsis bound


@theorem
def periapsis_radius_below_44_lam():
    """At t_m, r = (1-e)/rho <= (1-e0+29 lam)/(1 - 14.112 lam) <= 1 - e0 + 44 lam, because
    the difference is lam [15 - 14.112 (1-e0+44 lam)] >= lam [15 - 14.112 * 1.044] > 0."""
    return DELTA * exact("1044/1000") < 15 * LAM


@theorem
def forty_four_below_157():
    """44 lam < 157 lam."""
    return 44 * LAM < 157 * LAM


@theorem
def shift_identity():
    """Cross-multiplied periapsis shift: for 0 <= e0 <= 1, 0 < lam <= 1/1000,
    (1-e0+29 lam) <= (1-e0+44 lam)(1 - 14.112 lam)."""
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
#     h4-k7-clock-lifted-hit: t_m <= 6.528 < 6.53 (non-circular dichotomy), r_m <= 1-e0+44 lam
#
@main
def main():
    print(
        "h4-k7-clock-lifted-hit: t_m <= 6.528 < 6.53 (non-circular dichotomy), r_m <= 1-e0+44 lam"
    )
