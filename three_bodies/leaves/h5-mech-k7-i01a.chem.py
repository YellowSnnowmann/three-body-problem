"""K7-I01a: the antiderivative identity behind the turn integral of k = 1 + a cos + b sin.

The obligation (K7-I01 in three_bodies/leaves/K7-MICRO-LEDGER.md) is

    int_0^{2 pi} (1 + a cos u + b sin u) du = 2 pi,

with the antiderivative F0(u) = u + a sin u - b cos u.  The parent program,
h4-k7-clock-direct-sundman-oscillator.chem.py (`turn_integral_of_the_linear_combination`),
checked only the endpoint arithmetic and left the derivative step to hand.  This program
supplies that missing step exactly:

    dF0/du = 1 + a cos u + b sin u,

which is `change(F0, rates)` with du = 1, da = db = 0, dst = ct, dct = -st, checked by
`show` as an exact rational identity.  It holds for arbitrary st and ct, so it needs no
Pythagoras: the templates st, ct are carried with their declared rates, and no relation
between them enters the chain rule.  The endpoint arithmetic F0(2 pi) - F0(0) = 2 pi is also
checked exactly, with st(2 pi) = st(0) = 0 and ct(2 pi) = ct(0) = 1.

Joins made by reading (no program checks these; both are declared dependencies of K7-I01):

  * A15.  st = sin u and ct = cos u, with (sin u)' = cos u and (cos u)' = -sin u, and the
    endpoint values sin 0 = sin 2 pi = 0, cos 0 = cos 2 pi = 1.  The rates below are exactly
    these derivative facts; the identification of st, ct with the sine and cosine of the same
    angle u is A15, not a calculus step this program can state.  chemlean refuses `sin` and
    `cos` of a symbolic angle (they must be taken of an exact number), and its `pi` is an
    inexact error ball, so neither the identification nor a literal `2 * pi` can be written;
    the endpoint arithmetic below carries the angle as a symbolic unknown instead.  Read in
    h4-k7-clock-direct-sundman-oscillator.md, section 12.
  * A06.  The fundamental theorem of calculus, second part: int_a^b F0'(u) du = F0(b) - F0(a)
    for F0 of class C1.  chemlean has no term former for an integral, so this application
    cannot be written as a formula; it is the single join that turns the checked derivative
    identity and the checked endpoints into the stated integral.  Read in
    h4-k7-clock-direct-sundman-oscillator.md, section 12, and
    three_bodies/leaves/K7-MICRO-LEDGER.md (K7-A06).

Sources.  K7-MICRO-LEDGER.md: **read**.  h4-k7-clock-direct-sundman-oscillator.chem.py and
.md, section 8 (the turn integrals) and section 12 (the calculus base): **read**.  chemlean
docs/specs/language.md, the `change` row: **read**.  No other source was read.  Every number
is exact; no float appears; no `sorry`; no claim is weakened.

What this program checks (the conditional proof is complete):
  1. dF0/du = 1 + a ct + b st, exactly, from the declared rates.
  2. F0(2 pi) - F0(0) = 2 pi, exactly, from the declared endpoints.
What it does not check, and names above: A15 (st, ct are sin, cos of u) and A06 (FTC2).  Given
those two, 1 and 2 give the integral.  The turn-integral identity is therefore closed modulo
A06 and A15, and its previously hand derivative step is now machine-checked.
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
    """The same identity stated with st^2 + ct^2 = 1 in force, as the proposed route gives it.

    The hypothesis is unnecessary, which is why the theorem above omits it; carrying it here
    only shows the identity is unchanged by it and records the route in the ledger.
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
    the same angle is added at both ends.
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


# Prints:
#
#     h5-mech-k7-i01a: antiderivative and endpoint identities checked; integral rests on A06 + A15
#
@main
def main():
    print(
        "h5-mech-k7-i01a: antiderivative and endpoint identities checked; "
        "integral rests on A06 + A15"
    )
