"""K7-I06a: the derivative half of  int_0^{2 pi} (1 - e cos t) dt = 2 pi.

The parent obligation is K7-I06 in three_bodies/leaves/K7-MICRO-LEDGER.md, the
named sorry `sorry_integral_of_u_over_a_turn` at
h4-k7-clock-lifted-hit.chem.py line 236.  The proof route is the elementary one:

  F(t) = t - e sin t,   F'(t) = 1 - e cos t,
  int_a^b F' = F(b) - F(a) = (b - e sin b) - (a - e sin a),
  sin(0) = sin(2 pi k) = 0, so F(2 pi k) - F(0) = 2 pi k.

Setting k = 1 gives int_0^{2 pi} (1 - e cos t) dt = 2 pi.

What this program checks, exactly, under the stated assumptions:
  * `d_dt_t_minus_e_sin_is_one_minus_e_cos`: the chain-rule identity
        d/dt (t - e st) = 1 - e ct
    under the DECLARED rates dt = 1, de = 0, dst = ct, dct = -st, with the unit
    circle st^2 + ct^2 = 1.  This is `change`/`show`, a rational identity, not a
    numerical approximation.
  * `d_dt_t_minus_e_sin_without_circle_identity`: the same identity with no
    assumption.  The circle identity is not needed for the derivative; this
    theorem is stronger and shows the `given` in the previous theorem is carried
    for the stated setup, not to make the algebra go through.
  * `unit_tangent_speed_is_one` and `circle_radius_is_constant_along_rates`:
    the circle identity's real job.  Along the declared rates the tangent speed
    squared is st'^2 + ct'^2 = ct^2 + st^2 = 1 and the radius st^2 + ct^2 has
    rate zero.  This is what makes t a unit-speed angle and a full turn of t
    have length 2 pi, the reading behind `int dt` over one turn.
  * `boundary_difference_decomposes`: the exact algebra
        (b - e st(b)) - (a - e st(a)) = (b - a) - e (st(b) - st(a)).
  * `antiderivative_boundary_terms_vanish`: the FTC-2 boundary arithmetic
        st(a) = 0 and st(b) = 0  ==>  (b - e st(b)) - (a - e st(a)) = b - a.
  * `antiderivative_at_zero_is_zero`: st(0) = 0  ==>  F(0) = 0 - e st(0) = 0.
  * `endpoint_sine_is_zero_at_whole_turns`: at whole turns k, chemlean's exact
    `turn(k)` satisfies turn(k) == 1, so its imaginary part (the sine of the
    share) is 0 and its real part (the cosine) is 1.  This is the endpoint fact
    sin(2 pi k) = 0 for k = 0, 1, 2, 7, -1, -5, checked exactly; the reading of
    turn(k) as (cos 2 pi k, sin 2 pi k) is the A15 join.
  * `the_surface_has_no_integral_term_former`: chemlean's exported surface has
    no name for an integral, and calling one is a NameError.  This machine-
    witnesses the claim below that the integral cannot even be stated.

What this program does NOT check, and cannot: the integral equality itself.  The
language has no definite-integral term former, so the statement int_0^{2 pi}
(1 - e cos t) dt = 2 pi cannot even be written here (the last theorem checks the
absence, and h5-mech-k7-a06.chem.py checks the closed step/rule surface).  The
step that turns the derivative identity into the value is K7-A06 (FTC part 2),
whose certificate does not exist in chemlean; and the endpoint value
sin(2 pi k) = 0 at a symbolic angle is K7-A15, whose trig-circle certificate
also does not exist.  Both are named external dependencies of this leaf, not
local gaps.  With those two certificates supplied, the theorems below supply
every other step of I06: the derivative identity, the unit-speed reading of the
turn, and the exact boundary arithmetic.

Joins by reading (also stated in the .md beside this file):
  * K7-A15: st' = ct, ct' = -st and the circle identity st^2 + ct^2 = 1 are
    declared here as rates and as the `given`.  The endpoint value
    sin(2 pi k) = 0 is checked exactly at whole turns through `turn`; the
    identification of `turn(k)` with (cos 2 pi k, sin 2 pi k) is the join.
  * K7-A06: int_a^b F' = F(b) - F(a) for C1 F (FTC part 2).  Applied between
    the theorems; no term former for the integral exists, so the application is
    by hand, recorded in the .md.
  * The physical meaning of t as the eccentric-anomaly angle and e as the
    eccentricity is the lifted-hit leaf's setup, not re-derived here.
"""

import chemlean
from chemlean import *

# Names a definite-integral term former would have on the checker's surface.
INTEGRAL_NAMES = (
    "integral",
    "Integral",
    "integrate",
    "antiderivative",
    "primitive",
    "quadrature",
    "integral_between",
)


@theorem
def d_dt_t_minus_e_sin_is_one_minus_e_cos():
    """With dt = 1, de = 0, dst = ct, dct = -st and st^2 + ct^2 = 1:
    d/dt (t - e st) = 1 - e ct.

    `change` is the exact chain rule over the unknowns; the right side is the
    declared rate of t (namely 1) minus e times the declared rate of st (namely
    ct), the e st term having no de contribution.  No calculus is assumed beyond
    the declared rates: the identity is the rational identity
    change(t - e st, rates) == 1 - e ct.
    """
    e, t, st, ct = (unknown(n) for n in ("e", "t", "st", "ct"))
    with given(ct * ct + st * st == 1):
        return show(change(t - e * st, [(t, 1), (e, 0), (st, ct), (ct, -st)]) == 1 - e * ct)


@theorem
def d_dt_t_minus_e_sin_without_circle_identity():
    """The derivative identity needs no hypothesis: d/dt (t - e st) = 1 - e ct.

    Same `change`/`show` as above with the `given` removed.  The left side is
    the sum of partials times declared rates: (1)(1) + (-e)(ct) = 1 - e ct.
    The circle condition plays no part in this algebra, so the theorem is
    stated without it and is strictly stronger than the one above.
    """
    e, t, st, ct = (unknown(n) for n in ("e", "t", "st", "ct"))
    return show(change(t - e * st, [(t, 1), (e, 0), (st, ct), (ct, -st)]) == 1 - e * ct)


@theorem
def unit_tangent_speed_is_one():
    """Under st^2 + ct^2 = 1 the declared motion has tangent speed squared 1.

    change(st) = ct and change(ct) = -st, so the squared speed is
    ct^2 + (-st)^2 = ct^2 + st^2 = 1.  This is the place the circle identity is
    used: it is what makes t a unit-speed angle, so that a full turn of t has
    length 2 pi, the reading behind `int_0^{2 pi} dt = 2 pi`.
    """
    e, t, st, ct = (unknown(n) for n in ("e", "t", "st", "ct"))
    rates = [(t, 1), (e, 0), (st, ct), (ct, -st)]
    with given(ct * ct + st * st == 1):
        return show(change(st, rates) ** 2 + change(ct, rates) ** 2 == 1)


@theorem
def circle_radius_is_constant_along_rates():
    """The radius st^2 + ct^2 does not change under the declared rates.

    change(st^2 + ct^2) = 2 st ct + 2 ct (-st) = 0, exactly.  With the start
    value st^2 + ct^2 = 1 this is the ODE face of K7-A15's circle invariance.
    """
    e, t, st, ct = (unknown(n) for n in ("e", "t", "st", "ct"))
    return show(change(st * st + ct * ct, [(t, 1), (e, 0), (st, ct), (ct, -st)]) == 0)


@theorem
def boundary_difference_decomposes():
    """Exact algebra: (b - e st(b)) - (a - e st(a)) = (b - a) - e (st(b) - st(a)).

    No assumption.  This exposes the two independent boundary surpluses whose
    vanishing gives the FTC-2 boundary value below.
    """
    e, ta, tb, sta, stb = (unknown(n) for n in ("e", "ta", "tb", "sta", "stb"))
    return show((tb - e * stb) - (ta - e * sta) == (tb - ta) - e * (stb - sta))


@theorem
def antiderivative_boundary_terms_vanish():
    """F(t) = t - e st.  If st(a) = st(b) = 0 then F(b) - F(a) = b - a.

    The integral-free boundary arithmetic of FTC part 2.  At a = 0 and
    b = 2 pi k, with st(0) = st(2 pi k) = 0 (K7-A15), this is
    F(2 pi k) - F(0) = 2 pi k, and F(0) = 0 - e * 0 = 0, so the definite integral
    equals 2 pi k (K7-A06).  What is checked here is the exact subtraction
    (b - e st(b)) - (a - e st(a)) = b - a once the two endpoint sine values are
    zero; the integral symbol itself is not part of the language.
    """
    e, ta, tb, sta, stb = (unknown(n) for n in ("e", "ta", "tb", "sta", "stb"))
    with given(sta == 0, stb == 0):
        return show((tb - e * stb) - (ta - e * sta) == tb - ta)


@theorem
def antiderivative_at_zero_is_zero():
    """If st(0) = 0 then F(0) = 0 - e st(0) = 0.

    The other boundary value in FTC-2 at the lower endpoint a = 0.
    """
    e, sta = (unknown(n) for n in ("e", "sta"))
    with given(sta == 0):
        return show(0 - e * sta == 0)


@theorem
def endpoint_sine_is_zero_at_whole_turns():
    """At whole turns k, turn(k) = 1 exactly, so its imaginary part is 0.

    chemlean's `turn(q)` is the exact point of the unit circle at share q of a
    whole turn, an exact algebraic number, not a numeric error ball.  For the
    whole shares k = 0, 1, 2, 7, -1, -5 it equals 1, so re = 1 and im = 0.
    Read as (cos 2 pi k, sin 2 pi k) this is the endpoint value sin(2 pi k) = 0
    and cos(2 pi k) = 1 of K7-A15, checked exactly at those whole turns.  The
    reading turn(k) = (cos 2 pi k, sin 2 pi k) is the A15 join, not derived here.
    """
    return all(turn(k) == 1 and turn(k).re == 1 and turn(k).im == 0 for k in (0, 1, 2, 7, -1, -5))


@theorem
def the_surface_has_no_integral_term_former():
    """No name on chemlean's exported surface denotes an integral.

    `from chemlean import *` exports `change` but none of INTEGRAL_NAMES, so the
    statement int_a^b F' has no spelling in the language.  Calling one is a
    NameError, caught here.  The closed step and rule surface is checked in
    h5-mech-k7-a06.chem.py.
    """
    surface = set(chemlean.__all__)

    def missing():
        try:
            integral(exact(1), 0, 1)
        except NameError:
            return True
        return False

    return all(name not in surface for name in INTEGRAL_NAMES) and missing()


# Prints:
#
#     h5-mech-k7-i06a: derivative identity and FTC2 boundary arithmetic checked
#
@main
def main():
    print("h5-mech-k7-i06a: derivative identity and FTC2 boundary arithmetic checked")
