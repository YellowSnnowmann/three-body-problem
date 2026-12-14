"""K7-I07a: int_0^{2 pi} (1 - e cos t)^2 dt = pi (2 + e^2).

The parent obligation is K7-I07 in three_bodies/leaves/K7-MICRO-LEDGER.md, the
named sorry `sorry_integral_of_u_squared_over_a_turn` at
h4-k7-clock-lifted-hit.chem.py line 242.  The proof route is the elementary one:

  F2(t) = t - 2 e sin t + e^2 (t/2 + sin t cos t / 2),
  F2'(t) = (1 - e cos t)^2,
  int_a^b F2' = F2(b) - F2(a),
  sin(0) = sin(2 pi k) = 0 and cos(2 pi k) = 1, so
  F2(2 pi k) - F2(0) = 2 pi k (1 + e^2/2).

At k = 1 this is 2 pi (1 + e^2/2) = pi (2 + e^2), the parent claim.

What this program checks, exactly and with no hypothesis:
  * `antiderivative_rate_is_u_squared`: the chain-rule identity
        d/dt F2 = (1 - e cos t)^2
    with the exact symbolic waves sin t and cos t.  This is `change`/`show`, a
    rational identity, not a measurement.  The checker's exact trig-circle rule
    supplies sin^2 t + cos^2 t = 1 and the rates (sin t)' = cos t, (cos t)' =
    -sin t.
  * `antiderivative_at_a_whole_turn`: sin(2 pi k) = 0 and cos(2 pi k) = 1
    exactly, hence F2(2 pi k) = 2 pi k (1 + e^2/2) and F2(0) = 0.  Both
    endpoints of the integral are checked through the exact `whole_turn(k)`.
  * `integral_of_u_squared_over_a_turn`: the definite integral
        int_0^{whole_turn(k)} (1 - e cos t)^2 dt = whole_turn(k) (1 + e^2/2),
    by the `integral` certificate, which is FTC part 2: it checks that F2
    changes at (1 - e cos t)^2 along t and takes the value F2(b) - F2(a).
  * `integral_over_one_turn`: the same at k = 1, the parent's 0 to 2 pi window.

The only reliance is chemlean's exact trig-circle rule, a rule of the checker's
wave semantics, not an unproved leaf dependency.  There is no `sorry`, no
assumption, and no float.  The integral theorem is stated for every whole k, so
it is stronger than the single-turn case, not weaker.

Joins by reading (also stated in the .md beside this file):
  * The physical reading of t as the eccentric-anomaly angle and e as the
    eccentricity is the lifted-hit leaf's setup, not re-derived here.  The
    identity itself holds for every real e, with no bound and no sign.
  * `whole_turn(k)` is the checker's exact angle 2 pi k, with sine 0 and cosine
    1.  At k = 1 that endpoint is 2 pi; the value 2 pi (1 + e^2/2) is
    pi (2 + e^2) by exact arithmetic.  Nothing rests on naming a symbol pi.
"""

from chemlean import *


@theorem
def antiderivative_rate_is_u_squared():
    """d/dt (t - 2 e sin t + e^2 (t/2 + sin t cos t/2)) = (1 - e cos t)^2.

    Exact and unconditional, with the exact symbolic waves sin t and cos t.
    The derivative is 1 - 2 e cos t + e^2 (1/2 + (cos^2 t - sin^2 t)/2); the
    trig-circle rule sin^2 t + cos^2 t = 1 gives 1 + cos^2 - sin^2 = 2 cos^2,
    so this is 1 - 2 e cos t + e^2 cos^2 t = (1 - e cos t)^2.  No calculus is
    assumed beyond the checker's rates for the sine and cosine pair.
    """
    t = angle("t")
    e = unknown("e")
    F2 = t - 2 * e * sin(t) + e * e * (t / 2 + sin(t) * cos(t) / 2)
    return show(change(F2, [(t, 1)]) == (1 - e * cos(t)) ** 2)


@theorem
def antiderivative_at_a_whole_turn():
    """At a whole turn, F2(2 pi k) = 2 pi k (1 + e^2/2), and F2(0) = 0.

    sin(2 pi k) = 0 and cos(2 pi k) = 1 exactly, so the -2 e sin t and
    e^2 sin t cos t / 2 terms both vanish at the upper end and only
    t + e^2 t/2 = t (1 + e^2/2) survives.  At the lower end t = 0 kills every
    term.  Both endpoints of the integral below are checked here.
    """
    e = unknown("e")
    k = integer("k")
    turn = whole_turn(k)
    upper = turn - 2 * e * sin(turn) + e * e * (turn / 2 + sin(turn) * cos(turn) / 2)
    lower = 0 - 2 * e * sin(0) + e * e * (0 / 2 + sin(0) * cos(0) / 2)
    return show(
        sin(turn) == 0 and cos(turn) == 1 and upper == turn * (1 + e * e / 2) and lower == 0
    )


@theorem
def integral_of_u_squared_over_a_turn():
    """FTC part 2: int_0^{whole_turn(k)} (1 - e cos t)^2 dt = whole_turn(k)(1 + e^2/2).

    The antiderivative is F2 = t - 2 e sin t + e^2 (t/2 + sin t cos t/2).  The
    `integral` certificate checks that F2 changes at (1 - e cos t)^2 along t
    and evaluates F2 at the ends.  At a whole turn sin = 0 and cos = 1, so
    F2(whole_turn(k)) = whole_turn(k)(1 + e^2/2), and F2(0) = 0.
    """
    t = angle("t")
    e = unknown("e")
    k = integer("k")
    turn = whole_turn(k)
    F2 = t - 2 * e * sin(t) + e * e * (t / 2 + sin(t) * cos(t) / 2)
    area = integral(F2, [(t, 1)], by=t, start=0, end=turn)
    return show(area == turn * (1 + e * e / 2))


@theorem
def integral_over_one_turn():
    """The parent at k = 1: int_0^{2 pi} (1 - e cos t)^2 dt = 2 pi (1 + e^2/2)."""
    t = angle("t")
    e = unknown("e")
    turn = whole_turn(1)
    F2 = t - 2 * e * sin(t) + e * e * (t / 2 + sin(t) * cos(t) / 2)
    area = integral(F2, [(t, 1)], by=t, start=0, end=turn)
    return show(area == turn * (1 + e * e / 2))


# Prints:
#
#     h5-mech-k7-i07a: exact full-turn quadratic integral checked
#
@main
def main():
    print("h5-mech-k7-i07a: exact full-turn quadratic integral checked")
