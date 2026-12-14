"""Finite exact checks for the shared join h6-shared-join-7-h-ode-uniqueness.

The join is the ODE uniqueness rule, proved in the .md beside this file:

  H-ODE-U (real time): if z1, z2 solve z' = Z(z) on a common connected interval I
  of real times and agree at one t0 in I, they agree on I.
  H-ODE-U-C (complex time): the same for holomorphic solutions on a connected open
  subset of C.

This program checks only finite exact scalar algebra.  It proves no ODE statement:
the local Lipschitz bound, Gronwall's integral comparison, the clopen argument and
the power-series recurrence are the hand proof in the .md.  No float is used, and
there is no named sorry.

What is checked exactly:
  * the disconnected-interval counterexample: two solutions of z'=0 that agree at
    3/2 and differ at -3/2;
  * the non-Lipschitz counterexample: x=0 and x(t)=t^2 solve x'=2 sqrt(x) on
    t >= 0, agree at 0 and differ at 1/2, with the derivative identities at exact
    rational points;
  * the first coefficients of a solution of w' = B w with w(0)=0 are forced to
    vanish by the recurrence;
  * the exact identity (b-a)(b+a) = b^2 - a^2 behind the local Lipschitz bound;
  * the group-law time arithmetic s/omega + t/omega = (s+t)/omega.
"""

from fractions import Fraction

from chemlean import *


@theorem
def the_disconnected_interval_is_a_counterexample():
    """z1=0 and z2=0 on (1,2), z2=1 on (-2,-1), are both C^1 solutions of z'=0
    on the disconnected set I=(-2,-1) u (1,2).  They agree at t0=3/2 and differ
    at -3/2.  So 'connected' cannot be dropped from H-ODE-U."""
    z1_three_halves = Fraction(0)
    z2_three_halves = Fraction(0)
    z1_minus_three_halves = Fraction(0)
    z2_minus_three_halves = Fraction(1)
    return (
        show(z1_three_halves == z2_three_halves)
        and show(z1_minus_three_halves != z2_minus_three_halves)
        and show(z2_minus_three_halves == 1)
    )


@theorem
def the_square_root_field_is_not_lipschitz():
    """x1=0 and x2(t)=t^2 (t>=0) both solve x'=2 sqrt(x) on t>=0: x2'(t)=2t and
    2 sqrt(t^2)=2t for t>=0.  They agree at 0 and differ at t=1/2.  The field is
    continuous but not Lipschitz at 0, and not holomorphic.  Hence continuity
    alone does not replace the local Lipschitz (holomorphic) hypothesis."""
    half = Fraction(1, 2)
    two = Fraction(2)
    return (
        show(2 * sqrt(half**2) == 2 * half)
        and show(2 * sqrt(two**2) == 2 * two)
        and show(half**2 == Fraction(1, 4))
        and show(half**2 != 0)
    )


@theorem
def a_zero_initial_linear_ode_has_zero_first_coefficients():
    """For w(s)=sum w_n s^n and B(s)=sum b_n s^n, the equation w'=B w gives
    (n+1) w_{n+1} = sum_{k=0}^n b_{n-k} w_k.  With w_0=0 the first three
    coefficients are forced to vanish.  This is the finite shadow of the
    recurrence used to prove H-ODE-U-C; the .md handles every n."""
    w0, w1, w2, w3 = (unknown(n) for n in ("w0", "w1", "w2", "w3"))
    b0, b1, b2 = (unknown(n) for n in ("b0", "b1", "b2"))
    ex = [w0 == 0, w1 == 0, w2 == 0, w3 == 0, b0 == 0, b1 == 0, b2 == 0]
    eq1 = w1 - b0 * w0
    eq2 = 2 * w2 - (b1 * w0 + b0 * w1)
    eq3 = 3 * w3 - (b2 * w0 + b1 * w1 + b0 * w2)
    with given(w0 == 0, example=ex):  # noqa: SIM117
        with given(eq1 == 0, example=ex):
            with given(eq2 == 0, example=ex):
                with given(eq3 == 0, example=ex):
                    return (
                        show(w1 == 0, using=[w0, eq1])
                        and show(w2 == 0, using=[w0, w1, eq2])
                        and show(w3 == 0, using=[w0, w1, w2, eq3])
                    )


@theorem
def the_difference_of_squares_factorises():
    """(b-a)(b+a) = b^2-a^2 is the exact identity behind the mean value bound
    |Z(y)-Z(x)| <= sup|DZ| |y-x| used in Lemma A.1 of the .md, in the scalar case."""
    a, b = unknown("a"), unknown("b")
    return show((b - a) * (b + a) == b**2 - a**2)


@theorem
def the_flow_times_add():
    """The group law needs the exact arithmetic s/omega + t/omega = (s+t)/omega,
    with omega != 0.  This checks the scalar identity; the ODE step that turns it
    into g_s o g_t = g_{s+t} is the hand proof in section C of the .md."""
    omega, s, t = (unknown(n) for n in ("omega", "s", "t"))
    ex = [omega == 3, s == Fraction(1, 2), t == Fraction(2, 3)]
    with given(omega != 0, example=ex):
        return show(s / omega + t / omega == (s + t) / omega) and show(omega * (s / omega) == s)
