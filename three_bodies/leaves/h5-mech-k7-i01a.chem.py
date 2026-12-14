"""K7-I01a: the antiderivative identity and the turn integral of k = 1 + a cos + b sin.

The obligation (K7-I01 in three_bodies/leaves/K7-MICRO-LEDGER.md) is

    int_0^{2 pi} (1 + a cos u + b sin u) du = 2 pi,

with the antiderivative F0(u) = u + a sin u - b cos u.  The parent program,
h4-k7-clock-direct-sundman-oscillator.chem.py, checked only the endpoint arithmetic of
this identity and left both the derivative step and the integral to hand.

This file now checks the whole obligation:

  1. The derivative step, exactly.  change(F0, rates) with du = 1, da = db = 0,
     dst = ct, dct = -st is 1 + a ct + b st.  It holds for arbitrary st and ct, so it
     needs no Pythagoras; the second theorem carries the same identity with the
     Pythagoras hypothesis in force only to record the route in the ledger.
  2. The integral itself, exactly.  `turn_integral_of_the_linear_combination` exhibits
     F0 = u + a sin(u) - b cos(u) and takes the wave-aware definite integral of its
     exact change along u' = 1, from 0 to whole_turn(k).  The checker recomputes both
     the derivative and the value F0(whole_turn(k)) - F0(0), and gets whole_turn(k).
     At k = 1 that value is exactly 2 pi, so this is K7-I01.

The wave-aware integral is the rule merged in chemlean main at 0269143d (A06, A15,
wave composition, and the follow-up soundness fixes; ADRs 33, 34 and 35).  The prover
derives it from the exhibited antiderivative and the exact rate map, and the
independent checker in certificates.py rechecks it from the certificate.  So the former
A06 (FTC2) and A15 (symbolic trigonometry) read joins are supplied by that rule for
this row, not assumed.  The only A15 content used here is (sin u)' = cos u,
(cos u)' = -sin u, sin(0) = sin(whole_turn(k)) = 0, and cos(0) = cos(whole_turn(k)) = 1,
all recomputed exactly.  A15's angle-addition, period and unit-vector parts are not used.

The literal `2 * pi` cannot be written: chemlean's `pi` is an inexact error ball.
`whole_turn(1)` is the exact 2 pi, so carrying the end as whole_turn(k) and stating the
value for every whole k is the exact statement, not a widened bound and not a dropped
case: k = 1 is the obligation.

The two conditional theorems are non-integral lemmas retained for the parent's route:
`derivative_of_F0_is_the_integrand_under_pythagoras` rests on its stated Pythagoras
hypothesis, and `F0_at_two_pi_minus_F0_at_zero_is_two_pi` rests on its four stated
endpoint values and the symbolic angle.  The strict integral theorem does not call
them; it rechecks the derivative and the endpoint value inside the certificate.

Sources.  K7-MICRO-LEDGER.md: **read**.  h4-k7-clock-direct-sundman-oscillator.chem.py
and .md, section 8 (the turn integrals) and section 12 (the calculus base): **read**.
chemlean docs/specs/language.md (the `integral`, `change`, and wave rows) and
docs/specs/integrals.md: **read**.  chemlean ADRs 0033, 0034 and 0035: **read**.  No
outside paper was read.  Every number is exact; no float appears; no `sorry`; no claim
is weakened.
"""

from chemlean import *

# ------------------------------------------- 1. the antiderivative identity


@theorem
def derivative_of_F0_is_the_integrand():
    """F0(u) = u + a st - b ct with du = 1, da = db = 0, dst = ct, dct = -st has

        dF0/du = 1 + a ct + b st.

    This is `change`'s exact chain rule.  It is an identity in the five letters
    u, a, b, st, ct: the rate of st is ct and the rate of ct is -st, so the term
    -b ct contributes -b(-st) = +b st.  No relation between st and ct is used.
    """
    u, a, b, st, ct = (unknown(n) for n in ("u", "a", "b", "st", "ct"))
    F0 = u + a * st - b * ct
    rates = [(u, 1), (a, 0), (b, 0), (st, ct), (ct, -st)]
    return show(change(F0, rates) == 1 + a * ct + b * st)


@theorem
def derivative_of_F0_is_the_integrand_under_pythagoras():
    """The same identity stated with st^2 + ct^2 = 1 in force, as the ledger route gives it.

    The hypothesis is unnecessary, which is why the theorem above omits it; carrying it here
    only shows the identity is unchanged by it and records the route in the ledger.  This is
    a conditional non-integral lemma: it rests on its stated hypothesis.
    """
    u, a, b, st, ct = (unknown(n) for n in ("u", "a", "b", "st", "ct"))
    with given(st**2 + ct**2 == 1, example=[st == 0, ct == 1]):
        F0 = u + a * st - b * ct
        rates = [(u, 1), (a, 0), (b, 0), (st, ct), (ct, -st)]
        return show(change(F0, rates) == 1 + a * ct + b * st)


# ------------------------------------------- 2. the endpoint arithmetic


@theorem
def F0_at_two_pi_minus_F0_at_zero_is_two_pi():
    """F0(u) = u + a sin u - b cos u.  With sin 2 pi = sin 0 = 0 and cos 2 pi = cos 0 = 1,

        F0(2 pi) - F0(0) = (2 pi + a*0 - b*1) - (0 + a*0 - b*1) = 2 pi.

    The symbolic unknown `two_pi` below stands for the angle 2 pi.  It is not the literal
    `2 * pi` of chemlean: `pi` there is an inexact error ball, and `show` refuses an equality
    between error balls ("their bounds overlap; use agrees").  The identity is exact for every
    value of `two_pi`, so it holds in particular at 2 pi; no value is ever needed, only that
    the same angle is added at both ends.  This is a conditional non-integral lemma: it rests
    on its four stated endpoint values.
    """
    k_a, k_b, s2, s0, c2, c0, two_pi = (
        unknown(n) for n in ("k_a", "k_b", "s2", "s0", "c2", "c0", "two_pi")
    )
    with given(
        s2 == 0,
        s0 == 0,
        c2 == 1,
        c0 == 1,
        example=[
            k_a == 1,
            k_b == 1,
            two_pi == 6,
            s2 == 0,
            s0 == 0,
            c2 == 1,
            c0 == 1,
        ],
    ):
        F0_at_2pi = two_pi + k_a * s2 - k_b * c2
        F0_at_0 = 0 + k_a * s0 - k_b * c0
        return show(F0_at_2pi - F0_at_0 == two_pi)


# ------------------------------------------- 3. the exact integral


@theorem
def turn_integral_of_the_linear_combination():
    """FTC2 gives the exact signed K7 integral over every whole number of turns.

    The antiderivative is F0(u) = u + a sin(u) - b cos(u).  Its exact change along
    u' = 1 is 1 + a cos(u) + b sin(u), because (sin u)' = cos u and (cos u)' = -sin u,
    so the term -b cos(u) contributes +b sin(u).  The wave-aware integral checks that
    derivative and evaluates F0 at the ends: at 0, sin 0 = 0 and cos 0 = 1; at
    whole_turn(k), sin = 0 and cos = 1.  Hence

        F0(whole_turn(k)) - F0(0)
          = (whole_turn(k) - b) - (-b) = whole_turn(k).

    At k = 1 this is int_0^{2 pi} (1 + a cos u + b sin u) du = 2 pi, exactly.  a and b
    are fixed ordinary unknowns with no constraint, and k ranges over every whole
    number, so no sign, endpoint or case is dropped.
    """
    u = angle("u")
    a, b = unknown("a"), unknown("b")
    turn = whole_turn(integer("k"))
    F0 = u + a * sin(u) - b * cos(u)
    area = integral(F0, [(u, 1)], by=u, start=0, end=turn)
    return show(area == turn)


# Prints:
#
#     h5-mech-k7-i01a: exact full-turn linear-combination integral checked
#
@main
def main():
    print("h5-mech-k7-i01a: exact full-turn linear-combination integral checked")
