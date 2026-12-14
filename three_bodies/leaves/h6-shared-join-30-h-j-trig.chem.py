"""Exact checks for the shared join h6-shared-join-30-h-j-trig (see the .md beside it).

The cluster: the standard trig facts cos 0 = 1, cos pi = -1, cos(pi + x) = -cos x,
sin 2 phi = 2 sin phi cos phi, and the expansion
cos 2(lam_0 + A) - cos 2 lam_0 = (cA - 1) cos 2 lam_0 - sA sin 2 lam_0, hence
B(0) = cA - 1, B(pi/2) = 1 - cA and amplitude^2 = 2 - 2 cA.

Chemlean's cos/sin are inexact (they carry an error ball), so `cos(pi) == -1` is an error, not
a check. Two exact routes are used here:

  * the algebraic consequences, which are polynomial identities in the unknowns
    cA, sA, c0, s0, and therefore hold for every case. These are the parts the consumer's
    program uses: the expansion, B(0), B(pi/2), amplitude^2 = 2 - 2 cA, and the amplitude
    bound (a Cauchy-Schwarz square identity);
  * the trig identities themselves at exact rational turns, via `turn(s) = exp(2 pi i s)`,
    whose real and imaginary parts are exact algebraic numbers. These are exact spot checks at
    the listed shares, not a proof for every real angle; the proof for every angle is the hand
    argument of the .md (power series and the addition formula, stated and shown there).

No float, no sorry, no new read join. The only non-machine part is the standard real-analytic
development of cos and sin, which is the .md's Appendix A.
"""

from chemlean import *

# --- 1. The trig identities at exact rational turns (spot checks, exact algebraic values) -------


@theorem
def the_exact_endpoint_values():
    """cos 0 = 1, sin 0 = 0, cos pi = -1, sin pi = 0, cos(pi/2) = 0, sin(pi/2) = 1.

    `turn(s)` is exp(2 pi i s), so its real part is cos(2 pi s) and its imaginary part
    sin(2 pi s). At s = 0, 1/4, 1/2 these are the endpoint values the consumer's (3.1), (3.2)
    use. Exact algebraic numbers, not floats.
    """
    return (
        show(turn(0).re == 1)
        and show(turn(0).im == 0)
        and show(turn(1 / 4).re == 0)
        and show(turn(1 / 4).im == 1)
        and show(turn(1 / 2).re == -1)
        and show(turn(1 / 2).im == 0)
    )


@theorem
def the_half_turn_shift_negates_the_cosine():
    """cos(pi + x) = -cos x at exact turns x = 2 pi s, for several rational s.

    turn(s + 1/2).re = cos(2 pi s + pi) and turn(s).re = cos(2 pi s). Exact, every listed s.
    A spot check: the identity for every real x is the addition formula of the .md, case (C1).
    """
    ok = True
    for s in (1 / 7, 1 / 5, 1 / 4, 1 / 3, 2 / 5, 1 / 2, 3 / 10):
        ok = ok and (turn(s + 1 / 2).re == -turn(s).re)
    return ok


@theorem
def the_addition_formula_at_exact_turns():
    """cos(x + y) and sin(x + y) by cos x cos y -+ sin x sin y, at rational turns.

    turn(s + t) = turn(s) turn(t) exactly, so both real and imaginary parts are checked for the
    listed pairs (s, t). This is the exact algebraic shadow of the addition formula B2 of the
    .md, which proves it for every real x, y.
    """
    ok = True
    for s, t in ((1 / 7, 1 / 5), (1 / 3, 1 / 4), (2 / 5, 1 / 6), (3 / 10, 1 / 7)):
        a, b = turn(s), turn(t)
        c = turn(s + t)
        ok = ok and (c.re == a.re * b.re - a.im * b.im)
        ok = ok and (c.im == a.im * b.re + a.re * b.im)
    return ok


@theorem
def the_sine_double_angle_at_exact_turns():
    """sin 2 phi = 2 sin phi cos phi at exact turns phi = 2 pi s, for several rational s.

    With z = turn(s), sin(2 phi) = turn(2 s).im and sin phi cos phi = z.im z.re. Exact, every
    listed s. A spot check; the identity for every phi is (C2) of the .md.
    """
    ok = True
    for s in (1 / 7, 1 / 5, 1 / 4, 1 / 3, 2 / 5, 1 / 2, 3 / 10):
        z = turn(s)
        ok = ok and (turn(2 * s).im == 2 * z.im * z.re)
    return ok


@theorem
def the_cosine_double_angle_at_exact_turns():
    """cos 2 phi = cos^2 phi - sin^2 phi at exact turns phi = 2 pi s, for several rational s.

    The half-angle form 1 - cos 2A = 2 sin^2 A that the consumer's section 9 uses is the
    rearrangement of this with the Pythagorean identity. Exact, every listed s; the identity for
    every phi is (C2') of the .md.
    """
    ok = True
    for s in (1 / 7, 1 / 5, 1 / 4, 1 / 3, 2 / 5, 1 / 2, 3 / 10):
        z = turn(s)
        ok = ok and (turn(2 * s).re == z.re * z.re - z.im * z.im)
    return ok


# --- 2. The algebraic consequences, for every case (polynomial identities in the unknowns) ------


@theorem
def the_bracket_expands_to_the_addition_value():
    """(cA - 1) c0 - sA s0 = cA c0 - sA s0 - c0, for independent unknowns.

    This is cos 2(lam_0 + A) - cos 2 lam_0 after the addition formula has written the first
    cosine as cA c0 - sA s0, with cA = cos 2A, sA = sin 2A, c0 = cos 2 lam_0, s0 = sin 2 lam_0.
    The addition formula itself is trig (B2 of the .md); everything after it is this identity,
    which holds for every cA, sA, c0, s0.
    """
    cA, sA, c0, s0 = unknown("cA"), unknown("sA"), unknown("c0"), unknown("s0")
    return show((cA - 1) * c0 - sA * s0 == cA * c0 - sA * s0 - c0)


@theorem
def the_bracket_at_zero_is_cA_minus_one():
    """B(0) = cA - 1: at lam_0 = 0, c0 = cos 0 = 1 and s0 = sin 0 = 0, so
    B = (cA - 1) * 1 - sA * 0 = cA - 1. Holds for every cA, sA; the endpoint values are exact."""
    cA, sA = unknown("cA"), unknown("sA")
    return show((cA - 1) * 1 - sA * 0 == cA - 1)


@theorem
def the_bracket_at_the_half_turn_is_one_minus_cA():
    """B(pi/2) = 1 - cA: at lam_0 = pi/2, c0 = cos pi = -1 and s0 = sin pi = 0, so
    B = (cA - 1) * (-1) - sA * 0 = 1 - cA. Holds for every cA, sA; the endpoint values are exact."""
    cA, sA = unknown("cA"), unknown("sA")
    return show((cA - 1) * (-1) - sA * 0 == 1 - cA)


@theorem
def the_amplitude_squared_is_two_minus_two_cA():
    """(cA - 1)^2 + sA^2 = 2 - 2 cA whenever cA^2 + sA^2 = 1.

    This is amplitude^2 = (cA - 1)^2 + sA^2, the sum of the squares of the two coefficients of
    B as (c0, s0) runs over the unit circle, reduced with the Pythagorean identity at 2A. The
    consumer's program checks the same identity; here it closes the cluster's last claim.
    """
    cA, sA = unknown("cA"), unknown("sA")
    with given(cA**2 + sA**2 == 1):
        return show((cA - 1) ** 2 + sA**2 == 2 - 2 * cA)


@theorem
def the_bracket_bound_is_a_square_identity():
    """(a c0 - b s0)^2 + (a s0 + b c0)^2 = a^2 + b^2 whenever c0^2 + s0^2 = 1.

    Cauchy-Schwarz in the plane, exactly: the cross terms cancel and each group gives
    a^2 + b^2 times (c0^2 + s0^2). This supplies the amplitude bound (next theorem).
    """
    a, b, c0, s0 = unknown("a"), unknown("b"), unknown("c0"), unknown("s0")
    with given(c0**2 + s0**2 == 1):
        return show((a * c0 - b * s0) ** 2 + (a * s0 + b * c0) ** 2 == a**2 + b**2)


@theorem
def the_bracket_is_at_most_the_amplitude():
    """(a c0 - b s0)^2 <= a^2 + b^2 whenever c0^2 + s0^2 = 1.

    A square is nonnegative, so the first square of the previous identity is at most the total.
    With a = cA - 1 and b = sA this is |B|^2 <= amplitude^2: no value of B on the circle
    exceeds the amplitude, and the amplitude is attained where the second square vanishes. The
    bound holds for every a, b, c0, s0 with c0^2 + s0^2 = 1.
    """
    a, b, c0, s0 = unknown("a"), unknown("b"), unknown("c0"), unknown("s0")
    with given(c0**2 + s0**2 == 1):
        return show((a * c0 - b * s0) ** 2 <= a**2 + b**2)


@theorem
def the_quarter_turn_amplitude_is_four():
    """At a quarter turn mod pi, cA = -1 and amplitude^2 = 2 - 2(-1) = 4, so |B| = 2.

    The maximal nondegenerate case the consumer's section 3 records.
    """
    cA = unknown("cA")
    with given(cA == -1):
        return show(2 - 2 * cA == 4)


@theorem
def the_half_angle_form_is_two_sine_squared():
    """1 - cos 2A = 2 sin^2 A, written with ca = cos A, sa = sin A, cA = ca^2 - sa^2.

    The consumer's section 9 uses rho_A = 1 - cos 2A = 2 sin^2 A. Given ca^2 + sa^2 = 1 and the
    double angle cA = ca^2 - sa^2, this is exact for every ca, sa.
    """
    ca, sa = unknown("ca"), unknown("sa")
    with given(ca**2 + sa**2 == 1):
        return show(1 - (ca**2 - sa**2) == 2 * sa**2)
