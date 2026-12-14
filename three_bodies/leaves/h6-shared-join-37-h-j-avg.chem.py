"""Exact checks for the shared join h6-shared-join-37-h-j-avg (see the .md beside it).

The cluster. Over a full turn of the free inner phase lam_0, with the advance A a slow function,

    avg cos 2(lam_0 + A) = 0        and        avg cos 2 lam_0 = 0,

so the lam_0-average of the per-circuit bracket

    J(lam_0) = C0 [cos 2(lam_0 + A) - cos 2 lam_0]

vanishes for every advance A and every coefficient C0. And if every increment is >= 0 then its
average is >= 0, so a negative average forces a negative increment. The consumer
h4-k4-cnew-physical-per-circuit-impossible section 7 uses exactly this: from its
avg D0 v_old = p^2 Lambda s + e0 < 0 it concludes that some increment is negative.

Chemlean cannot integrate. This program checks, exactly and for every case, the finite parts:

  * the full-turn endpoint values sin 0 = sin 4 pi = 0 and cos 0 = cos 4 pi = 1, via turn(s);
  * the uniform-grid shadows of the two zero integrals,
        sum_{k<N} cos(4 pi k/N) = 0      for N = 3, 4, 5, 6, 8, 12,
    and the shifted sums sum_{k<N} cos(2(2 pi k/N) + 2A) = 0 for rational advances A = m pi/4,
    which is the finite form of the shifted integral for those A;
  * cos(x + pi) = -cos x at exact turns, the half-turn negation behind the translation argument;
  * the exact algebra that the average of J is C0 times the difference of the two means, so two
    zero means give zero average for every C0;
  * the two-term and four-term monotonicity of the average: nonnegative increments have a
    nonnegative average, the finite case of the integral monotonicity.

The proof for every real A, the actual integral, and its monotonicity are in the .md (elementary
calculus, Appendices A and B). No float, no sorry, no new read join. The only non-machine part is
that elementary calculus base, stated in the .md.
"""

from chemlean import *

# --- 1. The full-turn endpoint values and the half-turn negation -------------------------------


@theorem
def the_full_turn_endpoint_values():
    """sin 0 = sin 2 pi = sin 4 pi = 0 and cos 0 = cos 2 pi = cos 4 pi = 1.

    turn(s) is exp(2 pi i s), so turn(0).re = cos 0, turn(1).re = cos 2 pi and turn(2).re =
    cos 4 pi; likewise the imaginary parts are the sines. These are the exact values at which the
    antiderivative (1/2) sin 2 x is evaluated at x = 0 and x = 2 pi in Appendix A.1.
    """
    return (
        turn(0).re == 1
        and turn(0).im == 0
        and turn(1).re == 1
        and turn(1).im == 0
        and turn(2).re == 1
        and turn(2).im == 0
    )


@theorem
def the_half_turn_negates_the_cosine():
    """cos(x + pi) = -cos x at exact turns x = 2 pi s, for the listed rational s.

    turn(s + 1/2).re = cos(2 pi s + pi) and turn(s).re = cos(2 pi s). Exact for every listed s.
    This is the identity behind the translation cross-check (A.2): over a full period the
    half-turn shift changes I = int cos 2 u to -I.
    """
    ok = True
    for s in (0, 1 / 7, 1 / 5, 1 / 4, 1 / 3, 2 / 5, 1 / 2, 3 / 10):
        ok = ok and (turn(s + 1 / 2).re == -turn(s).re)
    return ok


# --- 2. The uniform-grid shadows of the two zero integrals --------------------------------------


@theorem
def the_uniform_grid_cosine_sum_vanishes():
    """sum_{k<N} cos(2 * 2 pi k/N) = 0 for N = 3, 4, 5, 6, 8, 12.

    This is the N-point Riemann sum of int_0^{2 pi} cos 2 lam dlam at the uniform grid
    lam_k = 2 pi k/N, with the midpoint-free left endpoint. Each term is
    cos(4 pi k/N) = turn(2k/N).re, an exact algebraic number. The sum is exactly zero for every
    listed N; the integral is the limit (Appendix A.1). No float is used.
    """
    ok = True
    for N in (3, 4, 5, 6, 8, 12):
        total = 0
        for k in range(N):
            total = total + turn(2 * k / N).re
        ok = ok and (total == 0)
    return ok


@theorem
def the_shifted_grid_cosine_sum_vanishes():
    """sum_{k<N} cos(2(2 pi k/N) + 2A) = 0 for N = 4, 8, 12 and A = m pi/4, m = 0, 1, 2, 3.

    The term is cos(4 pi k/N + 2A) = turn(2k/N + m/4).re, exact. This is the uniform-grid shadow
    of int_0^{2 pi} cos 2(lam + A) dlam = 0 at the rational advances A = m pi/4; the proof for
    every real A is Appendix A.3. The shift is not a grid shift for every m, so the check also
    covers the genuinely shifted case, not only the unshifted one.
    """
    ok = True
    for N in (4, 8, 12):
        for m in (0, 1, 2, 3):
            total = 0
            for k in range(N):
                total = total + turn(2 * k / N + m / 4).re
            ok = ok and (total == 0)
    return ok


# --- 3. The average of J, and the finite monotonicity of the average ----------------------------


@theorem
def the_average_of_J_is_C0_times_the_difference_of_the_means():
    """If the two means m1 = avg cos 2(lam_0 + A) and m0 = avg cos 2 lam_0 vanish, then the mean
    of J = C0 [cos 2(lam_0 + A) - cos 2 lam_0] is zero, for every C0.

    This is the exact algebra of the average identity, independent of the size or sign of C0. The
    two zero means are SS1 and SS3 of the .md.
    """
    C0, m1, m0 = unknown("C0"), unknown("m1"), unknown("m0")
    with given(m1 == 0, m0 == 0):
        return show(C0 * (m1 - m0) == 0)


@theorem
def two_nonnegative_increments_have_a_nonnegative_average():
    """a >= 0 and b >= 0 give (a + b)/2 >= 0.

    This is the consumer's two-term finite case of the monotonicity of the average, reproved
    here rather than taken from it.
    """
    a, b = unknown("a"), unknown("b")
    with given(a >= 0, b >= 0):
        return show((a + b) / 2 >= 0)


@theorem
def four_nonnegative_increments_have_a_nonnegative_average():
    """a, b, c, d >= 0 give (a + b + c + d)/4 >= 0.

    The four-term case, showing the finite monotonicity is not special to two terms. The passage
    to the integral average over lam_0 is Appendix A.4.
    """
    a, b, c, d = unknown("a"), unknown("b"), unknown("c"), unknown("d")
    with given(a >= 0, b >= 0, c >= 0, d >= 0):
        return show((a + b + c + d) / 4 >= 0)


@theorem
def the_average_sign_forcing_collects_the_steps():
    """The cluster at the level the consumer uses it, for arbitrary C0 and means:

    given m1 = 0 and m0 = 0, the mean of J is zero for every C0; and if every increment is
    nonnegative then so is the average. Nothing here asserts the integral; that is Appendix A.
    """
    C0, m1, m0 = unknown("C0"), unknown("m1"), unknown("m0")
    a, b = unknown("a"), unknown("b")
    with given(m1 == 0, m0 == 0, a >= 0, b >= 0):
        return show(C0 * (m1 - m0) == 0) and show((a + b) / 2 >= 0)


# Prints:
#
#     J average: cos 2(lam_0 + A) and cos 2 lam_0 both average to zero over a full turn, so
#     avg J = 0 for every advance A and every coefficient C0; nonnegative increments have a
#     nonnegative average, so a negative average forces a negative increment. Checked exactly on
#     uniform grids and in the finite monotonicity; the integral is elementary calculus
#     (Appendix A), not a finite check.
#
@main
def report():
    print("J average: cos 2(lam_0 + A) and cos 2 lam_0 both average to zero over a full turn, so")
    print("avg J = 0 for every advance A and every coefficient C0; nonnegative increments have a")
    print(
        "nonnegative average, so a negative average forces a negative increment. Checked exactly on"
    )
    print("uniform grids and in the finite monotonicity; the integral is elementary calculus")
    print("(Appendix A), not a finite check.")
