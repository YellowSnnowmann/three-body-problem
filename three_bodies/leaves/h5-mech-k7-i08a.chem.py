"""K7-I08a: the antiderivative certificate behind int_0^{2 pi} (1 - e cos t)^3 dt.

I08 of three_bodies/leaves/K7-MICRO-LEDGER.md asks for
    int_0^{2 pi} (1 - e cos t)^3 dt = pi (2 + 3 e^2).
The route this leaf takes is the one the task names: an explicit cubic
antiderivative
    F3(t) = t - 3 e st + 3 e^2 (t/2 + st ct/2) - e^3 (st - st^3/3),
with st = sin t and ct = cos t, whose derivative is (1 - e ct)^3.  FTC2 then gives
    int_0^{2 pi} (1 - e cos t)^3 dt = F3(2 pi) - F3(0) = 2 pi + 3 e^2 pi.

What is checked here, exactly and with no float:

  * I08a-1  dF3/dt = (1 - e ct)^3.  This is `change` applied to the polynomial F3 with
            the rates dt/dt = 1, dst/dt = ct, dct/dt = -st, inside the circle relation
            ct^2 + st^2 = 1.  The result is a polynomial identity, so `show` closes it.
            The rates are the K7-A15 trig derivatives; they are an input to `change`,
            not something this file derives (see the joins below).
  * I08a-2  F3(0) = 0.
  * I08a-3  F3(T) = T (1 + 3 e^2/2) at a point where st = 0 and ct = 1.  This is the
            value at any angle that is a whole number of turns, with T the elapsed
            angle there.  For T = 2 pi k it reads 2 pi k + 3 e^2 pi k = pi k (2 + 3 e^2).

What is NOT checked, and is the missing certificate: the definite integral itself.
chemlean has no integral (or definite-integral) term former, so FTC2
    int_a^b f'(t) dt = f(b) - f(a)
cannot be written or checked here; K7-A06 is exactly that open rule, and chemlean also
has no exact constant pi (only the inexact `pi` with a bound, and exact `turn` at
rational shares, which is not a symbolic angle).  So I08a-1, I08a-2 and I08a-3 are the
complete polynomial/arithmetic part of the obligation, and the final integral equality
is left open in `sorry_I08a_needs_FTC2` with the precise missing certificate named.
Nothing below is bent to make it pass: the open step is a `sorry`, not a weakened claim.

Dependencies, as the task lists them: K7-A15 (the trig rates, and the endpoints
st(0) = st(2 pi k) = 0, ct(0) = ct(2 pi k) = 1) and K7-A06 (FTC2).  The ledger row for I08
also lists K7-A05 (FTC part 1) and K7-I06.  Neither is used: F3 is an explicit
antiderivative, so no `H(x) = int_a^x h` is formed (A05), and the cubic is integrated
directly rather than through the linear result I06.

Joins by reading (also stated in the markdown beside this file):

  * J1. `st` and `ct` are `sin t` and `cos t`.  In `change` they are separate unknowns;
        the rates dst/dt = ct and dct/dt = -st, and the relation ct^2 + st^2 = 1, are
        K7-A15.  The file checks that those rates and that relation force the polynomial
        identity; it does not derive the trig derivatives.
  * J2. At an angle t = 2 pi k, st = 0 and ct = 1, so I08a-3 with T = 2 pi k gives the
        endpoint value.  That `sin(2 pi k) = 0` and `cos(2 pi k) = 1` is again K7-A15
        (period 2 pi).
  * J3. The integrand of I08 is `(1 - e cos t)^3`, which is the right-hand side of
        I08a-1.  Identifying the symbol `ct` there with `cos t` is J1.
  * J4. `pi (2 + 3 e^2)` is written below as the exact expression `P * (2 + 3 e^2)`
        with `P` a symbol for pi, because chemlean has no exact pi.  Naming `P` as pi
        is a hand join, and it is why the closed form rests on the same exact-pi gap as
        the missing integral certificate.  It is not used to prove anything; the open
        step says the value is `2 pi + 3 pi e^2`.
"""

from chemlean import *


@theorem
def I08a_1_derivative_of_F3_is_u_cubed():
    """dF3/dt = (1 - e ct)^3, with F3 = t - 3 e st + 3 e^2 (t/2 + st ct/2)
    - e^3 (st - st^3/3) and the K7-A15 rates dt/dt = 1, dst/dt = ct, dct/dt = -st,
    inside the circle relation ct^2 + st^2 = 1.

    Expanding, dF3/dt = 1 - 3 e ct + (3/2) e^2 + (3/2) e^2 (ct^2 - st^2) - e^3 ct^3,
    and (1 - e ct)^3 = 1 - 3 e ct + 3 e^2 ct^2 - e^3 ct^3.  The gap between them is
    (3/2) e^2 (1 - st^2 - ct^2), which is zero on the circle.  Exact, no floats.
    """
    t, st, ct, e = (unknown(name) for name in ("t", "st", "ct", "e"))
    with given(ct * ct + st * st == 1, example=[ct == 1, st == 0]):
        return show(
            change(
                t
                - 3 * e * st
                + 3 * e * e * (t / 2 + st * ct / 2)
                - e * e * e * (st - st * st * st / 3),
                [(t, 1), (st, ct), (ct, -1 * st)],
            )
            == (1 - e * ct) ** 3,
            using=[e * e * (1 - st * st - ct * ct)],
        )


@theorem
def I08a_2_F3_at_zero_is_zero():
    """F3(0) = 0: at t = 0 with st = 0, ct = 1 every term but the first vanishes, and
    the first is 0.  Exact arithmetic in the eccentricity e."""
    e = unknown("e")
    return show(0 - 3 * e * 0 + 3 * e * e * (0 / 2 + 0 * 1 / 2) - e * e * e * (0 - 0) == 0)


@theorem
def I08a_3_F3_at_a_whole_number_of_turns():
    """At a point with st = 0 and ct = 1, and elapsed angle T, F3(T) = T (1 + 3 e^2/2).

    For T = 2 pi k this is the endpoint value 2 pi k + 3 e^2 pi k = pi k (2 + 3 e^2)
    of I08a-3/J2.  Exact arithmetic in T and e; no trig value is derived here.
    """
    T, e = unknown("T"), unknown("e")
    left = T - 3 * e * 0 + 3 * e * e * (T / 2 + 0 * 1 / 2) - e * e * e * (0 - 0)
    right = T * (1 + 3 * e * e / 2)
    return show(left == right, using=[T * (3 * e * e / 2)])


@theorem
def I08a_4_endpoint_value_is_pi_times_two_plus_three_e_squared():
    """The endpoint difference, before the integral is taken: with T = 2 pi k the value
    F3(T) - F3(0) = 2 pi k + 3 e^2 pi k.  At k = 1 it is 2 pi + 3 pi e^2 = pi (2 + 3 e^2).

    Checked as exact arithmetic in a symbol P standing for pi (J4), at k = 1:
        P * 1 * (1 + 3 e^2/2) * 2 = P * (2 + 3 e^2).
    This is the polynomial endpoint algebra only; that P is pi is a hand join.
    """
    P, e = unknown("P"), unknown("e")
    return show(
        P * 2 * (1 + 3 * e * e / 2) == P * (2 + 3 * e * e),
        using=[P * 3 * e * e],
    )


@theorem
def sorry_I08a_needs_FTC2():
    """int_0^{2 pi} (1 - e cos t)^3 dt = F3(2 pi) - F3(0) = 2 pi + 3 e^2 pi = pi (2 + 3 e^2).

    Missing certificate: FTC2, `int_a^b f'(t) dt = f(b) - f(a)` for C1 f, with the
    exact constant pi and the endpoints sin(2 pi k) = 0, cos(2 pi k) = 1 (K7-A15).
    The antiderivative derivative is I08a-1; the endpoint values are I08a-2 and
    I08a-3/I08a-4.  chemlean has no integral term former, so this step cannot be
    written here and is left open.
    """
    return sorry(
        "FTC2 (K7-A06): int_0^{2 pi} f' = f(2 pi) - f(0) for f = F3, with exact pi "
        "and the K7-A15 endpoints st(0) = st(2 pi k) = 0, ct = 1 there"
    )


@theorem
def I08a_assembled():
    """The obligation I08a assembled from its checked parts and the one open step.

    Everything except the FTC2 evaluation is proved above; this theorem states the whole
    I08a claim, resting on the named gap, so `--sorries` reports exactly one open step.
    """
    return (
        I08a_1_derivative_of_F3_is_u_cubed()
        and I08a_2_F3_at_zero_is_zero()
        and I08a_3_F3_at_a_whole_number_of_turns()
        and I08a_4_endpoint_value_is_pi_times_two_plus_three_e_squared()
        and sorry_I08a_needs_FTC2()
    )
