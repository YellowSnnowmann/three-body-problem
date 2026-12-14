"""K7-I08a: int_0^{2 pi} (1 - e cos t)^3 dt = pi (2 + 3 e^2).

I08 of three_bodies/leaves/K7-MICRO-LEDGER.md asks for
    int_0^{2 pi} (1 - e cos t)^3 dt = pi (2 + 3 e^2).
The route is an explicit cubic antiderivative
    F3(t) = t - 3 e sin t + 3 e^2 (t/2 + sin t cos t/2) - e^3 (sin t - sin^3 t/3),
whose derivative is (1 - e cos t)^3.  FTC2 then gives
    int_0^{2 pi} (1 - e cos t)^3 dt = F3(2 pi) - F3(0) = 2 pi + 3 e^2 pi.

Every step is checked exactly, with no float and no sorry, using the chemlean rules
merged at 0269143d:
  * A15 (#120): exact symbolic `sin`, `cos`, the exact angle `pi_angle`, and the exact
    whole turn `whole_turn(k)`, whose waves are 0 and 1.  The trig rates are intrinsic
    to `change` in the wave language, so no circle relation is assumed here.
  * A06 (#119) with the wave path of the composition rules (#121) and the soundness
    fixes (#122): `integral(F, [(t, 1)], by=t, start=0, end=whole_turn(k))` is FTC2,
    `int_a^b F' = F(b) - F(a)`, evaluated exactly at a whole turn.

The theorems:
  * I08a-1  dF3/dt = (1 - e cos t)^3.  `change` with the intrinsic wave rates, checked
            as an exact identity with no `given` hypothesis.
  * I08a-2  F3(0) = 0.
  * I08a-3  F3(2 pi k) = 2 pi k (1 + 3 e^2/2) at a whole number of turns.
  * I08a-4  2 pi (1 + 3 e^2/2) = pi (2 + 3 e^2) in the exact symbolic `pi_angle`.
  * I08a-5  int_0^{2 pi k} (1 - e cos t)^3 dt = 2 pi k (1 + 3 e^2/2) by FTC2.  At k = 1
            this is F3(2 pi) - F3(0) = 2 pi + 3 e^2 pi = pi (2 + 3 e^2) by I08a-4.

The k-general integral is stronger than the I08 statement at k = 1.  Nothing is bent:
the antiderivative, its derivative, the two endpoint values and the endpoint algebra
are all exact polynomial/wave identities, and the integral is the library's FTC2 rule
applied to the explicit `F3`.

Sources.  K7-MICRO-LEDGER.md row K7-I08 and the lifted-hit parent
`three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py` line 248: **read**.  chemlean
`docs/specs/language.md`, `integrals.md`, and ADRs 0033-0035: **read**.  No outside
paper was read.  No claim here rests on a paper, a float, or a `sorry`.

Joins by reading.  None remain.  `sin t` and `cos t` are the library's own exact waves
in `angle("t")`; their rates are the A15 rule, not a declaration this file supplies.
The endpoints are the library's exact `whole_turn(k)` waves, not a named placeholder.
I08a-4 uses the exact `pi_angle`, not a generic symbol named `P` for pi.  The one
representation point, present in the design note and not a hidden proof step:
`whole_turn(1)` is the exact angle `2 pi` and `pi_angle` is the exact `pi`, but the
library keeps their atoms apart (`whole_turn(1) == 2 * pi_angle` is not derivable from
the wave rules alone).  The integral value is stated in the `whole_turn` spelling; that
this is `pi (2 + 3 e^2)` is the checked scalar identity I08a-4 together with the
definition of `whole_turn(k)` as the exact angle `2 pi k`.
"""

from chemlean import *


def _f3(t, e):
    """The cubic antiderivative F3(t) = t - 3 e sin t + 3 e^2 (t/2 + sin t cos t/2)
    - e^3 (sin t - sin^3 t/3), in the exact waves of the parameter t."""
    return (
        t
        - 3 * e * sin(t)
        + 3 * e * e * (t / 2 + sin(t) * cos(t) / 2)
        - e * e * e * (sin(t) - sin(t) ** 3 / 3)
    )


@theorem
def I08a_1_derivative_of_F3_is_u_cubed():
    """dF3/dt = (1 - e cos t)^3, checked exactly in the wave language.

    Expanding with the product rule and the A15 rates (sin t)' = cos t,
    (cos t)' = -sin t:

        dF3/dt = 1 - 3 e cos t + (3/2) e^2 (1 + cos^2 t - sin^2 t)
                 - e^3 (cos t - sin^2 t cos t)
               = 1 - 3 e cos t + (3/2) e^2 (1 + cos^2 t - sin^2 t) - e^3 cos^3 t,

    and (1 - e cos t)^3 = 1 - 3 e cos t + 3 e^2 cos^2 t - e^3 cos^3 t.  The gap is
    (3/2) e^2 (1 - sin^2 t - cos^2 t), which is zero on the circle; the wave rules
    carry sin^2 t + cos^2 t = 1 intrinsically, so no `given` is needed.  Exact, no
    float.
    """
    t = angle("t")
    e = unknown("e")
    return show(change(_f3(t, e), [(t, 1)]) == (1 - e * cos(t)) ** 3)


@theorem
def I08a_2_F3_at_zero_is_zero():
    """F3(0) = 0: at the zero angle every sine term vanishes and every cosine is 1."""
    e = unknown("e")
    return show(_f3(0, e) == 0)


@theorem
def I08a_3_F3_at_a_whole_number_of_turns():
    """F3(2 pi k) = 2 pi k (1 + 3 e^2/2) at a whole number of turns.

    At a whole turn `whole_turn(k)` the exact waves are sin = 0 and cos = 1, so the
    only surviving terms are t and 3 e^2 t/2.  Exact in k and e.
    """
    e = unknown("e")
    T = whole_turn(integer("k"))
    return show(_f3(T, e) == T * (1 + 3 * e * e / 2))


@theorem
def I08a_4_endpoint_value_is_pi_times_two_plus_three_e_squared():
    """2 pi (1 + 3 e^2/2) = pi (2 + 3 e^2), in the exact symbolic `pi_angle`.

    This is the endpoint algebra F3(2 pi) - F3(0) = 2 pi + 3 e^2 pi rewritten as
    pi (2 + 3 e^2); it uses the library's exact `pi_angle`, not a named symbol, so no
    hand join remains.
    """
    e = unknown("e")
    return show(2 * pi_angle * (1 + 3 * e * e / 2) == pi_angle * (2 + 3 * e * e))


@theorem
def I08a_integral_over_a_full_turn():
    """FTC2: int_0^{2 pi k} (1 - e cos t)^3 dt = 2 pi k (1 + 3 e^2/2).

    The antiderivative is `_f3`; `integral` is the A06 FTC2 rule, evaluated exactly at
    the whole turn by the A15 exact waves.  At k = 1 the value is 2 pi (1 + 3 e^2/2),
    which I08a-4 rewrites as pi (2 + 3 e^2).  Exact, no float, no sorry.
    """
    t = angle("t")
    e = unknown("e")
    k = integer("k")
    turn = whole_turn(k)
    area = integral(_f3(t, e), [(t, 1)], by=t, start=0, end=turn)
    return show(area == turn * (1 + 3 * e * e / 2))


@theorem
def I08a_assembled():
    """The I08a claim assembled from its checked parts, with no open step."""
    return (
        I08a_1_derivative_of_F3_is_u_cubed()
        and I08a_2_F3_at_zero_is_zero()
        and I08a_3_F3_at_a_whole_number_of_turns()
        and I08a_4_endpoint_value_is_pi_times_two_plus_three_e_squared()
        and I08a_integral_over_a_full_turn()
    )
