"""Exact checks for the shared join H-J-AVG, synthesized (see the .md beside it).

The cluster. Over one full turn of the free inner phase lam_0, with the circuit advance A a
function of the slow data alone (so a fixed real parameter as lam_0 varies),

    int_0^{2 pi} cos 2(lam_0 + A) dlam_0 = 0      and      int_0^{2 pi} cos 2 lam_0 dlam_0 = 0,

hence the lam_0-mean of the per-circuit bracket

    J(lam_0) = c1 cos 2(lam_0 + A) - c0 cos 2 lam_0

vanishes for every real A and every real c0, c1. And if every increment is >= 0 then its
mean is >= 0, so a negative mean forces a negative increment. The consumer
h4-k4-cnew-physical-per-circuit-impossible section 7 uses exactly this: from its
avg D0 v_old = p^2 Lambda s + e0 < 0 it concludes that some increment is negative.

This program consolidates the exact checks of the three independent attempts. The proof route
in the .md is the quarter-turn pairing: cos(2(lam + pi/2) + 2A) = -cos(2 lam + 2A), so the four
quarters of a full turn cancel in two pairs. Chemlean cannot integrate, so it checks, exactly
and for every listed case, the finite parts:

  * the exact full-turn endpoint values of sin and cos (via turn), the antiderivative route's
    endpoints, as an independent cross-check on the integral value;
  * the pointwise quarter-turn and half-turn negations, at exact rational phases and advances,
    via turn(s + 1/2) = -turn(s);
  * the four quarter values add to zero, at the same exact phases, including the degenerate A;
  * the exact algebra: two zero means give a zero bracket mean for every c0, c1, and the
    consumer's mean collects as p^2 Lambda s + e0;
  * the two-term, four-term and weighted finite monotonicity of a mean, and the consumer's
    sign step p^2 Lambda s + e0 < 0 (and its mirror > 0);
  * one single sample that does NOT vanish, and a lam_0-dependent advance that breaks the zero
    mean, to show which hypotheses are needed and that a finite sample is not the mean.

No float, no sorry, no new read join. The full-turn integral and its monotonicity are
elementary analysis, stated in the .md (Appendix B), not a finite check; the program says so.
"""

from chemlean import *

# --- 1. The pointwise quarter-turn negation, exact at rational phases ---------------------------


@theorem
def the_full_turn_endpoint_values():
    """sin 0 = sin 2 pi = sin 4 pi = 0 and cos 0 = cos 2 pi = cos 4 pi = 1, exactly.

    turn(s) = exp(2 pi i s), so turn(0).re = cos 0, turn(1).re = cos 2 pi, turn(2).re =
    cos 4 pi, and the imaginary parts are the corresponding sines. These are the endpoint
    values at which (1/2) sin(2 lam + X) is evaluated in the independent antiderivative route
    cross-checking Appendix A.2; they confirm that route gives the same zero as the pairing.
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
def the_quarter_turn_shift_negates_the_cosine():
    """cos(2(lam + pi/2) + 2A) = -cos(2 lam + 2A) at exact rational phases and advances.

    With lam = 2 pi x and A = 2 pi a the integrand is f = cos(4 pi (x + a)) = turn(2(x+a)).re.
    A quarter turn in lam adds pi/2 to 2 lam, i.e. 1/2 to the turn share 2(x+a), and
    turn(s + 1/2) = -turn(s). The check is exact for every listed rational x, a. The identity
    for every real lam, A is cos(u + pi) = -cos u (Appendix A.1).
    """
    ok = True
    for x in (0, 1 / 8, 1 / 7, 1 / 6, 1 / 5, 1 / 4, 1 / 3, 2 / 5, 1 / 2, 3 / 5, 2 / 3, 3 / 4):
        for a in (0, 1 / 12, 1 / 8, 1 / 6, 1 / 4, 1 / 3, 3 / 8, 1 / 2, 7 / 12):
            here = turn(2 * (x + a)).re
            shift = turn(2 * (x + a) + 1 / 2).re
            ok = ok and (shift == -here)
    return ok


@theorem
def the_four_quarter_values_add_to_zero():
    """f(lam) + f(lam+pi/2) + f(lam+pi) + f(lam+3pi/2) = 0 at exact rational phases.

    The share shifts are 0, 1/2, 1, 3/2, so the four exact values are c, -c, c, -c with
    c = turn(2(x+a)).re: the two pairs (0,1) and (2,3) each cancel. This is the finite form
    of the pairing that gives the full-turn integral zero (Appendix A.2, A.3). No float.
    """
    ok = True
    for x in (0, 1 / 8, 1 / 7, 1 / 6, 1 / 5, 1 / 4, 1 / 3, 2 / 5, 1 / 2, 3 / 5, 2 / 3, 3 / 4):
        for a in (0, 1 / 12, 1 / 8, 1 / 6, 1 / 4, 1 / 3, 3 / 8, 1 / 2, 7 / 12):
            total = 0
            for j in range(4):
                total = total + turn(2 * (x + a) + j / 2).re
            ok = ok and (total == 0)
    return ok


@theorem
def the_degenerate_advance_still_has_zero_quarter_sum():
    """A in pi Z, the degenerate advance the consumer singles out, at A = 0 and A = pi/2.

    A = 0 (share a = 0) gives f = cos 2 lam; A = pi/2 (a = 1/4) gives f = cos(2 lam + pi) =
    -cos 2 lam. Both have zero quarter sums at every listed phase, so the zero mean does not
    need cos 2A < 1. The proof for every real A is Appendix A.3; this is the exact spot check.
    """
    ok = True
    for x in (0, 1 / 8, 1 / 6, 1 / 4, 1 / 3, 3 / 8, 1 / 2, 2 / 3, 3 / 4):
        for a in (0, 1 / 4):
            total = 0
            for j in range(4):
                total = total + turn(2 * (x + a) + j / 2).re
            ok = ok and (total == 0)
    return ok


# --- 2. The exact algebra of the zero bracket mean ----------------------------------------------


@theorem
def the_quarter_turn_cosines_and_sines_are_exact():
    """At 2 lam = j pi/2 (lam = j pi/4) the pair (cos 2lam, sin 2lam) is exact.

    lam = 2 pi x with x = j/8, so 2 lam = 4 pi x and (cos 2lam, sin 2lam) =
    (turn(2x).re, turn(2x).im). The four pairs are (1,0), (0,1), (-1,0), (0,-1).
    """
    return (
        turn(0).re == 1
        and turn(0).im == 0
        and turn(1 / 4).re == 0
        and turn(1 / 4).im == 1
        and turn(1 / 2).re == -1
        and turn(1 / 2).im == 0
        and turn(3 / 4).re == 0
        and turn(3 / 4).im == -1
    )


@theorem
def the_four_quarter_values_cancel_for_every_advance():
    """The four quarter values of cos 2(lam + A) sum to zero for every real A.

    Write c = cos 2A and s = sin 2A. The addition formula gives
    cos 2(lam + A) = c cos 2lam - s sin 2lam, and at lam = j pi/4 the pair (cos 2lam,
    sin 2lam) is (1,0), (0,1), (-1,0), (0,-1) (the exact turns above). The four values are
    c, -s, -c, s, whatever c and s are, so the sum is zero for every A, not only rational A.
    This is the algebraic form of the pairing of Appendix A.1; the integral passage is A.3.
    """
    c, s = unknown("c"), unknown("s")
    return show(c * 1 - s * 0 + (c * 0 - s * 1) + (c * (-1) - s * 0) + (c * 0 - s * (-1)) == 0)


@theorem
def two_cancelling_pairs_have_zero_mean():
    """If the first two quarter means cancel and the last two cancel, the full-turn mean is 0.

    With q_j the mean of f over the j-th quarter, the exact pair identities q0 + q1 = 0 and
    q2 + q3 = 0 give (q0 + q1 + q2 + q3)/4 = 0. This is the algebra of A.3, independent of
    the values of the quarters. It is exact for every real q_j.
    """
    q0, q1, q2, q3 = unknown("q0"), unknown("q1"), unknown("q2"), unknown("q3")
    with given(q0 + q1 == 0, q2 + q3 == 0):
        return show((q0 + q1 + q2 + q3) / 4 == 0)


@theorem
def the_two_zero_means_give_a_zero_bracket_mean():
    """If m1 = avg cos 2(lam_0 + A) and m0 = avg cos 2 lam_0 both vanish, then the mean of
    J = c1 cos 2(lam_0 + A) - c0 cos 2 lam_0 is c1*m1 - c0*m0 = 0, for every real c0, c1.

    The average is linear, so this is the exact algebra of Appendix A.5. It holds for every
    sign of c0 and c1, including 0, and for the two-section case c0 != c1.
    """
    c0, c1, m1, m0 = unknown("c0"), unknown("c1"), unknown("m1"), unknown("m0")
    with given(m1 == 0, m0 == 0):
        return show(c1 * m1 - c0 * m0 == 0)


@theorem
def the_consumer_mean_is_p2_Lambda_s_plus_e0():
    """With avg J = Jbar = 0, the mean of g = p^2 (Lambda s + J) + e0 is p^2 Lambda s + e0.

    This is the consumer's (7.1): the zero mean of J contributes nothing, and the exact
    algebra collects the rest. p, Lambda, s and e0 are arbitrary reals here; the consumer
    supplies their signs and bounds.
    """
    p, lam, s, jbar, e0 = (
        unknown("p"),
        unknown("lam"),
        unknown("s"),
        unknown("jbar"),
        unknown("e0"),
    )
    with given(jbar == 0):
        return show(p**2 * lam * s + p**2 * jbar + e0 == p**2 * lam * s + e0)


# --- 3. The finite monotonicity of a mean, and the consumer's sign step -------------------------


@theorem
def two_nonnegative_increments_have_a_nonnegative_mean():
    """a >= 0 and b >= 0 give (a + b)/2 >= 0: the consumer's two-term finite case."""
    a, b = unknown("a"), unknown("b")
    with given(a >= 0, b >= 0):
        return show((a + b) / 2 >= 0)


@theorem
def four_nonnegative_increments_have_a_nonnegative_mean():
    """a, b, c, d >= 0 give (a + b + c + d)/4 >= 0: the four-term case, not two-term only."""
    a, b, c, d = unknown("a"), unknown("b"), unknown("c"), unknown("d")
    with given(a >= 0, b >= 0, c >= 0, d >= 0):
        return show((a + b + c + d) / 4 >= 0)


@theorem
def a_weighted_mean_of_nonnegative_increments_is_nonnegative():
    """Nonnegative weights with positive total and nonnegative increments give a
    nonnegative weighted mean: (w1 g1 + w2 g2 + w3 g3 + w4 g4)/total >= 0.

    The unweighted mean is the equal-weight case; the weighted form shows the finite
    monotonicity is not an artefact of equal weights. The passage to the lam_0-integral is
    Appendix A.6.
    """
    w1, w2, w3, w4 = unknown("w1"), unknown("w2"), unknown("w3"), unknown("w4")
    g1, g2, g3, g4 = unknown("g1"), unknown("g2"), unknown("g3"), unknown("g4")
    total = unknown("total")
    with given(
        w1 >= 0,
        w2 >= 0,
        w3 >= 0,
        w4 >= 0,
        g1 >= 0,
        g2 >= 0,
        g3 >= 0,
        g4 >= 0,
        total == w1 + w2 + w3 + w4,
        total > 0,
    ):
        return show((w1 * g1 + w2 * g2 + w3 * g3 + w4 * g4) / total >= 0)


@theorem
def a_negative_mean_forces_a_negative_increment():
    """If Lambda s < -M p and e0 <= M p^3, the mean p^2 Lambda s + e0 is strictly negative.

    This is the consumer's sign step with its own hypotheses: p > 0, Lambda > 0, M > 0, its
    bound e0 <= M p^3 and its region condition Lambda s < -M p. Then
    p^2 Lambda s + e0 <= p^2 Lambda s + M p^3 = p^2 (Lambda s + M p) < 0.
    """
    p, lam, s, m, e0 = (
        unknown("p"),
        unknown("lam"),
        unknown("s"),
        unknown("m"),
        unknown("e0"),
    )
    with given(p > 0, lam > 0, m > 0, e0 <= m * p**3, lam * s < -(m * p)):
        return show(p**2 * lam * s + e0 < 0)


@theorem
def a_positive_mean_forces_a_positive_increment():
    """The mirror: if Lambda s > M p and -M p^3 <= e0, the mean is strictly positive.

    Same hypotheses with the opposite residual bound and region, so both one-sided
    conclusions of the consumer's section 7 are covered. The mirror of the integral
    monotonicity is Appendix A.6.
    """
    p, lam, s, m, e0 = (
        unknown("p"),
        unknown("lam"),
        unknown("s"),
        unknown("m"),
        unknown("e0"),
    )
    with given(p > 0, lam > 0, m > 0, -(m * p**3) <= e0, m * p < lam * s):
        return show(p**2 * lam * s + e0 > 0)


# --- 4. Why the finite sample is not the mean ---------------------------------------------------


@theorem
def a_single_sample_of_the_shifted_cosine_is_not_its_mean():
    """At lam_0 = 0 and A = 0 the integrand cos 2(lam_0 + A) equals 1, not 0.

    A finite sample is not the full-turn mean: the uniform quarter and half-turn sums vanish
    only because of the exact symmetry turn(s + 1/2) = -turn(s), while a generic sample does
    not. This is a caution about reading the grid checks as the integral, not a
    counterexample to the mean (Appendix A.3 proves the integral vanishes).
    """
    return turn(0).re == 1


@theorem
def an_advance_that_tracks_the_phase_breaks_the_zero_mean():
    """The join is conditional on A independent of lam_0: with A(lam_0) = -lam_0 the
    integrand cos 2(lam_0 + A) is identically cos 0 = 1, whose mean is 1, not 0.

    At every listed exact phase the value is turn(0).re = 1, so the four-value sum is 4.
    This is the counterexample of Appendix C.1 for a lam_0-dependent advance; the consumer
    supplies the independence A = A(slow) as its own J-NFLAM premise.
    """
    ok = True
    for x in (0, 1 / 8, 1 / 6, 1 / 4, 1 / 3, 3 / 8, 1 / 2, 2 / 3, 3 / 4):
        total = 0
        for j in range(4):
            lam = x + j / 4
            advance = -lam  # A(lam_0) = -lam_0, so 2(lam_0 + A) = 0 at every point.
            total = total + turn(2 * (lam + advance)).re
        ok = ok and (total == 4)
    return ok


# Prints:
#
#     The per-circuit bracket J has zero mean over the inner phase: cos 2(lam_0 + A) and
#     cos 2 lam_0 each average to zero over a full turn, by the quarter-turn pairing
#     cos(u + pi) = -cos u, for every real advance A and every real coefficient, so
#     avg J = 0. Nonnegative increments have a nonnegative mean, so a negative mean
#     forces a negative increment. Checked exactly on rational phases and in the finite
#     monotonicity; the full-turn integral is elementary analysis (Appendix A), not a
#     finite check.
#
@main
def report():
    print("The per-circuit bracket J has zero mean over the inner phase: cos 2(lam_0 + A) and")
    print("cos 2 lam_0 each average to zero over a full turn, by the quarter-turn pairing")
    print("cos(u + pi) = -cos u, for every real advance A and every real coefficient, so")
    print("avg J = 0. Nonnegative increments have a nonnegative mean, so a negative mean")
    print("forces a negative increment. Checked exactly on rational phases and in the finite")
    print("monotonicity; the full-turn integral is elementary analysis (Appendix A), not a")
    print("finite check.")
