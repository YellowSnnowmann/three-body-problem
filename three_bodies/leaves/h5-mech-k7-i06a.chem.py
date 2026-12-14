"""K7-I06a: the derivative and full-turn integral of int_0^{2 pi} (1 - e cos t) dt.

The parent obligation is K7-I06 in three_bodies/leaves/K7-MICRO-LEDGER.md, the
named sorry `sorry_integral_of_u_over_a_turn` at
h4-k7-clock-lifted-hit.chem.py line 236.  The proof route is the elementary one:

  F(t) = t - e sin t,   F'(t) = 1 - e cos t,
  int_a^b F' = F(b) - F(a) = (b - e sin b) - (a - e sin a),
  sin(0) = sin(2 pi k) = 0, so F(2 pi k) - F(0) = 2 pi k.

Setting k = 1 gives int_0^{2 pi} (1 - e cos t) dt = 2 pi.

The merged chemlean (0269143d: A06 #119, A15 #120, composition #121, soundness
fixes #122) supplies the two rules this leaf used to lack.  `integral` is the
definite integral and FTC part 2 (ADR 33); `sin` and `cos` of a symbolic angle
are exact waves with the exact whole-turn endpoint values sine 0 and cosine 1
(ADR 34), composed into the integral on the wave-aware path (ADR 35).  So the
parent integral is now checked, not merely reduced.

What this program checks, exactly, with no float:
  * `d_dt_t_minus_e_sin_is_one_minus_e_cos`: the chain-rule identity
        d/dt (t - e st) = 1 - e ct
    under the DECLARED rates dt = 1, de = 0, dst = ct, dct = -st, with the unit
    circle st^2 + ct^2 = 1.  This is `change`/`show`, a rational identity.
  * `d_dt_t_minus_e_sin_without_circle_identity`: the same identity with no
    assumption.  The circle identity is not needed for the derivative; this
    theorem is stronger and shows the `given` above is carried for the stated
    setup, not to make the algebra go through.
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
  * `endpoint_sine_is_zero_at_whole_turns`: at a symbolic whole turn
    `whole_turn(k)`, chemlean's exact waves satisfy sin = 0 and cos = 1.  This
    is the endpoint fact sin(2 pi k) = 0, cos(2 pi k) = 1, checked exactly.
  * `integral_of_u_over_a_turn`: the exact semantic integral
        integral_0^{whole_turn(k)} (1 - e cos t) dt = whole_turn(k)
    with exhibited antiderivative F(t) = t - e sin t on the rate t' = 1.  This
    is FTC part 2 on the wave-aware path; the endpoint waves are evaluated
    exactly at the whole turn, so no endpoint value is assumed.
  * `one_turn_integral_is_two_pi`: the same at k = 1, the exact parent claim
        int_0^{2 pi} (1 - e cos t) dt = 2 pi,
    where `whole_turn(1)` is chemlean's exact 2 pi.

There is no `sorry`, no read join and no open reduction in these results.  The
integral theorem uses the checker's own exact waves and FTC rule; it does not
rest on the declared-rate lemmas above, which are retained as the elementary
route and for the separate A15 derivative reading.  No claim was weakened: the
general whole-turn form is checked, and the k = 1 specialization is the parent.

Sources.  K7-MICRO-LEDGER.md and the lifted-hit parent: **read**.  Combined
chemlean docs/specs/language.md, integrals.md, and ADRs 0033--0035: **read**.
No outside paper was read.
"""

from chemlean import *


@theorem
def d_dt_t_minus_e_sin_is_one_minus_e_cos():
    """With dt = 1, de = 0, dst = ct, dct = -st and st^2 + ct^2 = 1:
    d/dt (t - e st) = 1 - e ct.

    `change` is the exact chain rule over the unknowns; the right side is the
    declared rate of t (namely 1) minus e times the declared rate of st (namely
    ct), the e st term having no de contribution.
    """
    e, t, st, ct = (unknown(n) for n in ("e", "t", "st", "ct"))
    with given(ct * ct + st * st == 1):
        return show(change(t - e * st, [(t, 1), (e, 0), (st, ct), (ct, -st)]) == 1 - e * ct)


@theorem
def d_dt_t_minus_e_sin_without_circle_identity():
    """The derivative identity needs no hypothesis: d/dt (t - e st) = 1 - e ct.

    Same `change`/`show` as above with the `given` removed.  The left side is
    (1)(1) + (-e)(ct) = 1 - e ct.  The circle condition plays no part in this
    algebra, so the theorem is stated without it and is strictly stronger.
    """
    e, t, st, ct = (unknown(n) for n in ("e", "t", "st", "ct"))
    return show(change(t - e * st, [(t, 1), (e, 0), (st, ct), (ct, -st)]) == 1 - e * ct)


@theorem
def unit_tangent_speed_is_one():
    """Under st^2 + ct^2 = 1 the declared motion has tangent speed squared 1.

    change(st) = ct and change(ct) = -st, so the squared speed is
    ct^2 + (-st)^2 = ct^2 + st^2 = 1.  This is where the circle identity is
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
    value st^2 + ct^2 = 1 this is the ODE face of the circle invariance.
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
    b = 2 pi k, with st(0) = st(2 pi k) = 0, this is F(2 pi k) - F(0) = 2 pi k,
    and F(0) = 0 - e * 0 = 0.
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
    """At a symbolic whole turn, sin = 0 and cos = 1, exactly.

    `whole_turn(k)` is chemlean's exact angle 2 pi k.  Its exact waves satisfy
    sin = 0 and cos = 1 for every whole k, so the endpoint value sin(2 pi k) = 0
    is checked rather than assumed.
    """
    k = integer("k")
    return show(sin(whole_turn(k)) == 0 and cos(whole_turn(k)) == 1)


@theorem
def integral_of_u_over_a_turn():
    """FTC2 evaluates the exact parent integral over every symbolic whole turn.

    The antiderivative is F(t) = t - e sin t, whose exact wave-aware derivative
    on the rate t' = 1 is 1 - e cos t.  At the whole-turn end the endpoint sine
    is exactly 0, so the value F(whole_turn(k)) - F(0) is whole_turn(k).
    """
    t = angle("t")
    e = unknown("e")
    turn = whole_turn(integer("k"))
    area = integral(t - e * sin(t), [(t, 1)], by=t, start=0, end=turn)
    return show(area == turn)


@theorem
def one_turn_integral_is_two_pi():
    """The parent claim at k = 1: int_0^{2 pi} (1 - e cos t) dt = 2 pi.

    `whole_turn(1)` is chemlean's exact 2 pi.  This theorem states the K7-I06
    obligation itself, not only its general whole-turn form.
    """
    t = angle("t")
    e = unknown("e")
    turn = whole_turn(1)
    area = integral(t - e * sin(t), [(t, 1)], by=t, start=0, end=turn)
    return show(area == turn)


# Prints:
#
#     h5-mech-k7-i06a: derivative identity and full-turn integral checked
#
@main
def main():
    print("h5-mech-k7-i06a: derivative identity and full-turn integral checked")
