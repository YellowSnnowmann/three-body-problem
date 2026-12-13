"""Lemma h5-mech-k4-lc-04: the polar identity `X Y1 = (r2/2) sin 2 phi`, and the sign of `X Y1`.

Serves core k4-cnew.  Source: h4-k4-cnew-covariance-and-sign section 5, Prop D(ii), where the
old gap is the single step

    s = X Y1 = (r2/2) sin 2 phi = (r2/2) sin 2 delta,   so sign(s) = sign(delta)
    on |delta| < pi/2.

The obligation has two halves.

  (a) THE IDENTITY.  With r = |A| > 0, X = r cos phi, Y1 = r sin phi and r2 = X^2 + Y1^2, one
      has X Y1 = r2 sin phi cos phi = (r2/2) sin 2 phi.  This half is exact algebra once
      `sin 2 phi = 2 sin phi cos phi` names the double angle, and `cos^2 phi + sin^2 phi = 1`
      is given.  It is checked here in the same (c, s) form as the source's
      `X_Y1_is_A_squared_sin_cos`, and again with `sin 2 phi` carried as its own letter.  The
      (c, s) form rests on J1 alone; the `sin 2 phi` display also rests on J2, a `given` of
      that theorem, not a checked step.

  (b) THE SIGN.  For phi = pi n + delta and |delta| < pi/2, sign(X Y1) = sign(delta).  With
      r > 0 this is sign(sin delta cos delta) = sign(delta): the algebraic part is that a
      positive r^2 and a positive cos delta leave the sign of sin delta, and the analytic part
      is that sin delta has the sign of delta and cos delta is positive on |delta| < pi/2.

What this program checks, exactly (all rational arithmetic, no float):

  * the identity X Y1 = r^2 c s, that r2 = X^2 + Y1^2 = r^2 on the circle, and the form
    X Y1 = (r2/2) sin2phi from the double angle;
  * the sign algebra: with cos phi = e cos delta and sin phi = e sin delta, e^2 = 1 (the parity
    of the half-turn), and cos delta > 0, the sign of X Y1 is the sign of sin delta, in the
    three cases delta > 0, delta < 0, delta = 0;
  * the algebraic core of the sign rule in the half-angle parameter u: the point
    ((1-u^2)/(1+u^2), 2u/(1+u^2)) lies on the circle for every u, and for -1 < u < 1 its
    product X Y1 has the sign of u, for r > 0;
  * the reason the sign half cannot be stated in chemlean: `sin` and `cos` refuse a symbolic
    angle, and a finite check of a named list finds no interval type and no sign rule for a wave
    on the surface (the surface's own `for_each_n` counts over the naturals, and `rising` and
    `gronwall` are dynamical rules, not sign rules).

What this program does NOT check, and cannot: that `sd` and `cd` are `sin delta` and
`cos delta`; that `cos delta > 0` and `sign(sin delta) = sign(delta)` on `|delta| < pi/2`; that
`sin(pi n + delta) = (-1)^n sin delta`; and the double-angle identity.  These are trigonometric
facts about a symbolic real angle.  chemlean has no exact wave of a variable and no rule over a
real interval, so they cannot be written as a theorem.  The named `sorry` below stands for
exactly this certificate, and nothing smaller.  The obligation is not weakened, not replaced by
a finite sample of angles, and not closed.

The joins read rather than checked are listed in the markdown beside this file: J1 the definition
of X, Y1 from r, phi; J2 the double-angle identity; J3 the half-turn parity of sin and cos;
J4 cos > 0 on (-pi/2, pi/2); J5 sign(sin t) = sign(t) on (-pi/2, pi/2); J6 the half-angle
parametrisation c = (1-u^2)/(1+u^2), s = 2u/(1+u^2) with u = tan(delta/2).  The program takes
J2 to J5 as explicit `given` hypotheses where it uses them, so `--evidence` names the theorems
that rest on them.
"""

import chemlean
from chemlean import *


def _message(call):
    """The message of the error a call raises, or an empty string if it raises none."""
    try:
        call()
    except Exception as error:
        return str(error)
    return ""


# ------------------------------------------------------- (a) the polar identity


@theorem
def X_Y1_is_r_squared_times_sine_cosine():
    """With c = cos phi, s = sin phi, c^2 + s^2 = 1, X = r c and Y1 = r s: X Y1 = r^2 c s.

    The source's `X_Y1_is_A_squared_sin_cos`, restated with r2 in place of r^2.  It holds for
    every r, including r = 0.
    """
    r = unknown("r")
    c = unknown("c")
    s = unknown("s")
    with given(c**2 + s**2 == 1):
        X = r * c
        Y1 = r * s
        return show(r * r * c * s == X * Y1)


@theorem
def r2_is_r_squared_on_the_circle():
    """With X = r c and Y1 = r s and c^2 + s^2 = 1: X^2 + Y1^2 = r^2.  So r2 = |A|^2 is r^2."""
    r = unknown("r")
    c = unknown("c")
    s = unknown("s")
    with given(c**2 + s**2 == 1):
        X = r * c
        Y1 = r * s
        return show(r**2 == X**2 + Y1**2) and show(r**2 * (c**2 + s**2) == X**2 + Y1**2)


@theorem
def X_Y1_is_half_r2_times_sine_two_phi():
    """With sin2phi = 2 c s (the double angle, J2) and c^2 + s^2 = 1:
    X Y1 = (r2/2) sin2phi, where r2 = X^2 + Y1^2.

    `sin2phi` is carried as its own letter, because chemlean cannot write `sin(2 phi)` for a
    symbolic phi.  The content checked is `(r2/2) (2 c s) = r^2 c s`.
    """
    r = unknown("r")
    c = unknown("c")
    s = unknown("s")
    sin2 = unknown("sin2phi")
    with given(c**2 + s**2 == 1, sin2 == 2 * c * s):
        X = r * c
        Y1 = r * s
        r2 = X**2 + Y1**2
        return (
            show(r2 == r**2)
            and show((r2 / 2) * sin2 == X * Y1)
            and show((r2 / 2) * sin2 == r * r * c * s)
        )


@theorem
def with_r_zero_the_product_vanishes_for_every_angle():
    """At r = 0, X = Y1 = 0 and X Y1 = 0 for every (c, s).

    This is why the sign claim needs |A| > 0: at r = 0 the product is 0 while a nonzero delta
    has a nonzero sign, so `sign(X Y1) = sign(delta)` is false without r > 0.  The exact
    correction is recorded in the markdown; the identity (a) does not need it.
    """
    c = unknown("c")
    s = unknown("s")
    return show((0 * c) * (0 * s) == 0)


# ------------------------------------ (b) the sign algebra, from the trig facts


@theorem
def X_Y1_is_epsilon_squared_r2_sin_delta_cos_delta():
    """With cos phi = e cd, sin phi = e sd, e^2 = 1 (the half-turn parity, J3), and
    cd^2 + sd^2 = 1: X Y1 = r^2 sd cd and X^2 + Y1^2 = r^2.

    The factor e is the sign (-1)^n of the half-turn: it cancels in the product, so the sign of
    X Y1 is the sign of sd cd, not of phi's quadrant.
    """
    r = unknown("r")
    cd = unknown("cd")
    sd = unknown("sd")
    e = unknown("e")
    with given(
        cd**2 + sd**2 == 1,
        e**2 == 1,
        example=[r == 1, cd == exact("3/5"), sd == exact("4/5"), e == 1],
    ):
        X = r * (e * cd)
        Y1 = r * (e * sd)
        return show(r * r * sd * cd == X * Y1) and show(r**2 == X**2 + Y1**2)


@theorem
def X_Y1_is_half_r2_times_sine_two_delta():
    """With sin2delta = 2 sd cd (the double angle in delta), X Y1 = (r2/2) sin2delta.

    This is the source's display `s = (r2/2) sin 2 delta`, in letters chemlean accepts: the
    parity factor e of J3 has cancelled in the product, and the double angle J2 names the sine
    of twice delta.  `sin2delta` is a free letter because chemlean cannot write `sin(2 delta)`.
    """
    r = unknown("r")
    cd = unknown("cd")
    sd = unknown("sd")
    e = unknown("e")
    sin2d = unknown("sin2delta")
    with given(
        cd**2 + sd**2 == 1,
        e**2 == 1,
        sin2d == 2 * sd * cd,
        example=[r == 1, cd == exact("3/5"), sd == exact("4/5"), e == 1, sin2d == exact("24/25")],
    ):
        X = r * (e * cd)
        Y1 = r * (e * sd)
        r2 = X**2 + Y1**2
        return (
            show(r2 == r**2)
            and show((r2 / 2) * sin2d == X * Y1)
            and show((r2 / 2) * sin2d == r * r * sd * cd)
        )


@theorem
def sign_X_Y1_is_sign_of_delta_when_delta_is_positive():
    """With delta > 0, sin delta = sd > 0, cos delta = cd > 0 and e^2 = 1: X Y1 > 0.

    The analytic inputs are J4 (cos delta > 0) and J5 (sign(sin delta) = sign(delta)); the
    step from them to the sign of the product is the algebra checked here.
    """
    d = unknown("delta")
    r = unknown("r")
    cd = unknown("cd")
    sd = unknown("sd")
    e = unknown("e")
    with given(
        d > 0,
        r > 0,
        cd > 0,
        sd > 0,
        cd**2 + sd**2 == 1,
        e**2 == 1,
        example=[d == 1, r == 1, cd == exact("3/5"), sd == exact("4/5"), e == 1],
    ):
        X = r * (e * cd)
        Y1 = r * (e * sd)
        return show(X * Y1 > 0) and show(r * r * sd * cd == X * Y1)


@theorem
def sign_X_Y1_is_sign_of_delta_when_delta_is_negative():
    """With delta < 0, sin delta = sd < 0, cos delta = cd > 0 and e^2 = 1: X Y1 < 0."""
    d = unknown("delta")
    r = unknown("r")
    cd = unknown("cd")
    sd = unknown("sd")
    e = unknown("e")
    with given(
        d < 0,
        r > 0,
        cd > 0,
        sd < 0,
        cd**2 + sd**2 == 1,
        e**2 == 1,
        example=[d == -1, r == 1, cd == exact("3/5"), sd == exact("-4/5"), e == 1],
    ):
        X = r * (e * cd)
        Y1 = r * (e * sd)
        return show(X * Y1 < 0) and show(r * r * sd * cd == X * Y1)


@theorem
def X_Y1_vanishes_when_delta_is_zero():
    """With delta = 0, sin delta = sd = 0 and cos delta = cd = 1: X Y1 = 0.

    Together with the two theorems above this is the whole three-case statement
    `sign(X Y1) = sign(delta)` on |delta| < pi/2, conditional on the trig facts J3 to J5.
    """
    d = unknown("delta")
    r = unknown("r")
    cd = unknown("cd")
    sd = unknown("sd")
    e = unknown("e")
    with given(
        d == 0,
        r > 0,
        cd > 0,
        sd == 0,
        cd**2 + sd**2 == 1,
        e**2 == 1,
        example=[d == 0, r == 1, cd == 1, sd == 0, e == 1],
    ):
        X = r * (e * cd)
        Y1 = r * (e * sd)
        return show(X * Y1 == 0)


# ------------------------- (b') the sign rule in the half-angle parameter: its algebraic core


@theorem
def one_plus_u_squared_is_positive():
    """1 + u^2 > 0 for every real u.  Rests on nothing."""
    u = unknown("u")
    return show(1 + u**2 > 0)


@theorem
def half_angle_point_is_on_the_circle():
    """c = (1 - u^2)/(1 + u^2) and s = 2u/(1 + u^2) satisfy c^2 + s^2 = 1.

    This is the rational parametrisation of the circle, every point except (-1, 0), with u the
    half-angle tangent.  The identity of the two is a trig fact (J6 in the markdown); the
    polynomial identity checked here is exact for every u.
    """
    u = unknown("u")
    c = (1 - u**2) / (1 + u**2)
    s = 2 * u / (1 + u**2)
    return one_plus_u_squared_is_positive() and show(c**2 + s**2 == 1)


@theorem
def half_angle_sign_is_the_sign_of_u_positive():
    """For r > 0 and 0 < u < 1: X Y1 > 0, with c, s the half-angle point.

    This is the polynomial form of `sign(X Y1) = sign(u)`: on 0 < u < 1 both factors
    (1 - u^2)/(1 + u^2) and 2u/(1 + u^2) are positive.
    """
    r = unknown("r")
    u = unknown("u")
    with given(r > 0, u > 0, u < 1, example=[r == 1, u == exact("1/2")]):
        c = (1 - u**2) / (1 + u**2)
        s = 2 * u / (1 + u**2)
        return (
            one_plus_u_squared_is_positive()
            and show(c > 0)
            and show(s > 0)
            and show(r * c * r * s > 0)
        )


@theorem
def half_angle_sign_is_the_sign_of_u_negative():
    """For r > 0 and -1 < u < 0: X Y1 < 0, with c, s the half-angle point.

    On -1 < u < 0 the cosine factor is positive and the sine factor is negative, so the
    product is negative: the polynomial form of `sign(X Y1) = sign(u)` on the other side.
    """
    r = unknown("r")
    u = unknown("u")
    with given(r > 0, u > -1, u < 0, example=[r == 1, u == exact("-1/2")]):
        c = (1 - u**2) / (1 + u**2)
        s = 2 * u / (1 + u**2)
        return (
            one_plus_u_squared_is_positive()
            and show(c > 0)
            and show(s < 0)
            and show(r * c * r * s < 0)
        )


# ------------------------------------------- the boundary: why the sign half is not statable


@theorem
def a_wave_refuses_a_symbolic_angle():
    """`sin(2 delta)` and `cos(delta)` for a symbolic delta are refused before they exist.

    This is the representational reason the sign half is a `sorry`: the source writes
    `sin 2 delta`, but chemlean's `sin` reads its argument as a number (or a quantity with a
    bound), and an unknown is neither.
    """
    delta = unknown("delta")
    sine = _message(lambda: sin(2 * delta))
    cosine = _message(lambda: cos(delta))
    return "not an exact number or quantity" in sine and "not an exact number or quantity" in cosine


@theorem
def the_surface_has_no_interval_or_quantifier_name():
    """A finite check of a named list: no interval type, real-interval quantifier or wave sign
    rule on chemlean's surface; and the surface's `for_each_n` counts naturals, not reals.

    The sign rule is a statement over `|delta| < pi/2`, a real interval.  The proof surface has
    no quantifier over a real interval and no order rule for a wave, which is the second half of
    why it cannot be stated.  This is a check of the named lists below, not a claim about every
    name on the surface by inspection: the surface does carry `for_each_n` (an Archimedean
    quantifier over n) and `rising`, `gronwall` (dynamical rules), and the theorem records that
    none of them is a real-interval quantifier or a sign rule for a wave.
    """
    surface = set(chemlean.__all__)
    absent = ("forall", "ForAll", "interval", "Set", "Function", "continuous", "monotone")
    # Present on the surface, but none is a real-interval quantifier or a wave sign rule.
    present = ("for_each_n", "rising", "gronwall")
    return all(name not in surface for name in absent) and all(name in surface for name in present)


# ------------------------------------------------------------ the open obligation


@theorem
def the_trigonometric_sign_rule_is_the_open_obligation():
    """The open half of the obligation: the analytic facts about a symbolic real angle.

    What stands open, exactly: for a real delta with 0 < |delta| < pi/2,
    (J4) cos(delta) > 0, and (J5) sign(sin(delta)) = sign(delta); with (J3) the half-turn parity
    sin(pi n + delta) = (-1)^n sin(delta), cos(pi n + delta) = (-1)^n cos(delta), and with (J2)
    the double angle sin 2 delta = 2 sin(delta) cos(delta).  Together with the algebra above,
    these give X Y1 = (r2/2) sin 2 delta and sign(X Y1) = sign(delta), for |A| = r > 0.

    chemlean has no exact `sin` or `cos` of a symbolic angle, no quantifier over a real
    interval, no positivity rule on a wave, and no derivative of a named trigonometric
    function.  So J2 to J5 cannot be written as theorems.  The same boundary is recorded in
    h5-mech-k4-lc-01 for Jordan's inequality; there the missing rule is quantitative (a lower
    bound), here only qualitative (a sign), but it is outside the language for the same reason.
    """
    return sorry(
        "TRIG-SIGN: an exact symbolic sine and cosine of a real angle, with the half-turn "
        "parity sin(pi n + delta) = (-1)^n sin(delta) and cos(pi n + delta) = (-1)^n "
        "cos(delta), the double angle sin 2 delta = 2 sin(delta) cos(delta), and the sign "
        "rule cos(delta) > 0, sign(sin(delta)) = sign(delta) on 0 < |delta| < pi/2.  chemlean "
        "refuses sin and cos of a symbolic angle and has no interval quantifier or wave "
        "positivity rule, so the sign half of Prop D(ii) cannot be stated, let alone proved"
    )


# Prints:
#
#     lc-04: the polar identity is exact; the sign half needs the symbolic trigonometric sign
#     rule, which chemlean cannot state
#
@main
def report():
    print(
        "lc-04: the polar identity is exact; the sign half needs the symbolic trigonometric "
        "sign rule, which chemlean cannot state"
    )
