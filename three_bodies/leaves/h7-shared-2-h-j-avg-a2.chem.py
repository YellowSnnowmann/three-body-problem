"""Exact checks for the shared join H-J-AVG, independent attempt 2 (see the .md beside it).

The join. Over a full turn of the free inner phase lam_0, at fixed slow data so that the advance
A and the coefficients are constants in lam_0,

    avg cos 2(lam_0 + A) = 0        and        avg cos 2 lam_0 = 0,

so the lam_0-average of J = c1 cos 2(lam_0 + A) - c0 cos 2 lam_0 vanishes for every real constant
advance A and every real constants c1, c0. And if every increment is >= 0 then its average is
>= 0, so a negative average forces a negative increment.

The proof in the .md uses the half-turn pairing cos(x + pi) = -cos x and translation invariance
of the integral, not antiderivatives. Chemlean cannot integrate. This program checks, exactly:

  * the half-turn negation at rational turns, the finite identity behind the pairing;
  * the pairing of grid terms at k and k + N/2, which cancel exactly, for rational advances
    A = m pi/4;
  * a one-point sample showing that if A depends on lam_0 the zero can fail, so A's
    lam_0-independence is essential;
  * the exact algebra of the zero mean with two independent coefficients;
  * the finite monotonicity of the average.

The integral and its monotonicity are in the .md (elementary calculus, Appendices A and B). No
float is used as proof, no sorry, no new read join. The only non-machine part is that elementary
calculus base, stated in the .md.
"""

from chemlean import *

# --- 1. The half-turn identity and the finite pairing ------------------------------------------


@theorem
def the_half_turn_negates_the_cosine():
    """cos(x + pi) = -cos x at exact rational turns.

    turn(s + 1/2).re = cos(2 pi s + pi) and turn(s).re = cos(2 pi s). This is the identity used
    to pair the two halves of a full period in Lemma 1 of the .md.
    """
    ok = True
    for s in (0, 1 / 8, 1 / 7, 1 / 6, 1 / 5, 1 / 4, 1 / 3, 3 / 8, 1 / 2, 7 / 12):
        ok = ok and (turn(s + 1 / 2).re == -turn(s).re)
    return ok


@theorem
def the_paired_grid_terms_cancel():
    """cos(4 pi k/N + 2A) + cos(4 pi (k + N/4)/N + 2A) = 0 for N = 4, 8, 12 and A = m pi/4.

    With lam_k = 2 pi k/N, the partner lam_k + pi/2 gives 2(lam_k + pi/2) = 2 lam_k + pi, so the
    two terms are cos v and cos(v + pi), which cancel. This is the finite mirror of the pairing
    proof of Lemma 1, pairing v and v + pi over one period of cos v.
    """
    ok = True
    for N in (4, 8, 12):
        for m in (0, 1, 2, 3):
            for k in range(N // 4):
                first = turn(2 * k / N + m / 4).re
                partner = turn(2 * (k + N // 4) / N + m / 4).re
                ok = ok and (first + partner == 0)
    return ok


# --- 2. The hypotheses cannot be dropped --------------------------------------------------------


@theorem
def a_varying_advance_samples_nonzero():
    """If A depends on lam_0, the sampled integrand can be nonzero: at lam_0 = 0 and
    A(lam_0) = -lam_0 + 1/4, the value is cos(2(lam_0 + A)) = cos(1/2 turn) = -1.

    This is a one-point sample, not an integral; it records that the zero mean needs A to be a
    constant in lam_0, which is the consumer's own slow-data input. It is a counterexample to the
    variable-advance reading, not to the join.
    """
    lam = 0
    advance = -lam + 1 / 4
    return turn(2 * (lam + advance)).re == -1


# --- 3. The zero mean and the finite monotonicity -----------------------------------------------


@theorem
def two_coefficients_give_a_zero_mean():
    """If the two means m1 = avg cos 2(lam_0 + A) and m0 = avg cos 2 lam_0 vanish, then
    avg [c1 cos 2(lam_0 + A) - c0 cos 2 lam_0] = c1 m1 - c0 m0 = 0, for every c1 and c0.

    This is the exact algebra of Theorem 6 of the .md. The two coefficients may differ, as they
    do when the slow W is read at the two sections of a circuit.
    """
    c1, c0, m1, m0 = unknown("c1"), unknown("c0"), unknown("m1"), unknown("m0")
    with given(m1 == 0, m0 == 0):
        return show(c1 * m1 - c0 * m0 == 0)


@theorem
def two_nonnegative_increments_have_a_nonnegative_average():
    """a >= 0 and b >= 0 give (a + b)/2 >= 0.

    The two-term finite case of the monotonicity of the average. The passage to the integral
    average over lam_0 is Lemma 7 of the .md.
    """
    a, b = unknown("a"), unknown("b")
    with given(a >= 0, b >= 0):
        return show((a + b) / 2 >= 0)


@theorem
def four_nonnegative_increments_have_a_nonnegative_average():
    """a, b, c, d >= 0 give (a + b + c + d)/4 >= 0, the four-term finite case."""
    a, b, c, d = unknown("a"), unknown("b"), unknown("c"), unknown("d")
    with given(a >= 0, b >= 0, c >= 0, d >= 0):
        return show((a + b + c + d) / 4 >= 0)


@theorem
def the_average_sign_forcing_collects_the_steps():
    """The join at the level the consumer uses it: the two zero means give a zero J mean for
    arbitrary coefficients c1, c0, and nonnegative increments have a nonnegative average.
    Nothing here asserts the integral; that is the .md.
    """
    c1, c0, m1, m0 = unknown("c1"), unknown("c0"), unknown("m1"), unknown("m0")
    a, b = unknown("a"), unknown("b")
    with given(m1 == 0, m0 == 0, a >= 0, b >= 0):
        return show(c1 * m1 - c0 * m0 == 0) and show((a + b) / 2 >= 0)


# Prints:
#
#     J average: at fixed slow data the advance A and the coefficients are constants in lam_0,
#     so cos 2(lam_0 + A) and cos 2 lam_0 both average to zero over a full turn and avg J = 0;
#     nonnegative increments have a nonnegative average, so a negative average forces a negative
#     increment. Checked exactly on paired grids and in the finite monotonicity; the integral is
#     elementary calculus (Appendix A), not a finite check.
#
@main
def report():
    print(
        "J average: at fixed slow data the advance A and the coefficients are constants in lam_0,"
    )
    print(
        "so cos 2(lam_0 + A) and cos 2 lam_0 both average to zero over a full turn and avg J = 0;"
    )
    print(
        "nonnegative increments have a nonnegative average, so a negative average forces a negative"
    )
    print(
        "increment. Checked exactly on paired grids and in the finite monotonicity; the integral is"
    )
    print("elementary calculus (Appendix A), not a finite check.")
