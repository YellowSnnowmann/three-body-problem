"""Exact finite checks for the shared join H-J-AVG (see the .md beside it).

The obligation. Over one full turn of the free inner phase lam_0, at fixed slow data, the
per-circuit bracket

    J(lam_0) = C0 [ cos 2(lam_0 + A) - cos 2 lam_0 ]

has zero lam_0-average, for every real advance A and every real coefficient C0. And the
lam_0-average is monotone: if every increment is >= 0 then the average is >= 0, so a negative
average forces a negative increment. The consumer is
h4-k4-cnew-physical-per-circuit-impossible, section 7, equation (7.1).

Chemlean has no integral and no elementary calculus. This program therefore checks only the
exact finite and algebraic consequences, and the .md carries the analytic proof:

  * the exact full-turn endpoint values of sin and cos (via turn), which the antiderivative
    evaluation uses at lam = 0 and lam = 2 pi;
  * the algebra that two zero means give a zero mean of J, for every C0;
  * the addition-formula form B = (cos 2A - 1) cos 2 lam_0 - sin 2A sin 2 lam_0, the zero
    bracket when cos 2A = 1 and sin 2A = 0 (the degenerate advance A in pi Z), and the fact
    that B's mean is zero as soon as the two base means are zero;
  * the finite monotonicity of the average (two and four terms, both signs), which is the
    consumer's own finite instance and the finite shadow of the integral monotonicity;
  * the exact sign arithmetic that turns avg g = p^2 Lambda s + e0 with |e0| <= M p^3 into a
    negative or a positive average under the consumer's hypotheses.

No float, no sorry, no new read join. The analytic base is Appendix B of the .md; it is not
machine-checked, and this program does not pretend to check it.
"""

from chemlean import *

# --- 1. Endpoint values at a full turn -----------------------------------------------------------


@theorem
def the_full_turn_endpoint_values():
    """sin 0 = sin 2 pi = sin 4 pi = 0 and cos 0 = cos 2 pi = cos 4 pi = 1, exactly.

    turn(s) = exp(2 pi i s), so turn(0).re = cos 0, turn(1).re = cos 2 pi, turn(2).re =
    cos 4 pi, and the imaginary parts are the corresponding sines. These are the endpoint
    values at which (1/2) sin(2 lam) is evaluated in the antiderivative route (Appendix A.2).
    """
    return (
        turn(0).re == 1
        and turn(0).im == 0
        and turn(1).re == 1
        and turn(1).im == 0
        and turn(2).re == 1
        and turn(2).im == 0
    )


# --- 2. The zero mean of J -----------------------------------------------------------------------


@theorem
def the_two_zero_means_give_a_zero_average():
    """If the mean of cos 2(lam_0 + A) and the mean of cos 2 lam_0 both vanish, then the mean of
    J = C0 [cos 2(lam_0 + A) - cos 2 lam_0] vanishes, for every real C0.

    This is linearity of the average and nothing else. It is SS4 of the .md, whose two zero
    means are SS3 and SS1. It includes C0 = 0, either sign of C0, and every advance A: none of
    them enters the algebra.
    """
    C0, mean_shift, mean_base = unknown("C0"), unknown("mean_shift"), unknown("mean_base")
    with given(mean_shift == 0, mean_base == 0):
        return show(C0 * (mean_shift - mean_base) == 0)


@theorem
def the_bracket_is_a_combination_of_the_base_means():
    """With cA = cos 2A, sA = sin 2A, and m_c, m_s the means of cos 2 lam_0 and sin 2 lam_0,

        mean(cos 2(lam_0 + A) - cos 2 lam_0) = (cA - 1) m_c - sA m_s.

    So the zero mean of the bracket follows from the two base zero means even in this expanded
    form, for every advance and every C0.
    """
    cA, sA, m_c, m_s, C0 = (
        unknown("cA"),
        unknown("sA"),
        unknown("m_c"),
        unknown("m_s"),
        unknown("C0"),
    )
    with given(m_c == 0, m_s == 0):
        return show((cA - 1) * m_c - sA * m_s == 0) and show(C0 * ((cA - 1) * m_c - sA * m_s) == 0)


@theorem
def the_degenerate_advance_kills_the_bracket():
    """If cos 2A = 1 and sin 2A = 0 (that is, A in pi Z), then the bracket is zero at every
    lam_0, and its mean is zero. This is the degenerate case the shared statement must include;
    the zero mean does not need cos 2A < 1.
    """
    cA, sA, c0, s0 = unknown("cA"), unknown("sA"), unknown("c0"), unknown("s0")
    with given(cA == 1, sA == 0):
        return show((cA - 1) * c0 - sA * s0 == 0)


# --- 3. Finite monotonicity of the average -------------------------------------------------------


@theorem
def nonnegative_increments_have_a_nonnegative_two_term_average():
    """a >= 0 and b >= 0 give (a + b)/2 >= 0.

    This is the consumer's own finite check `a_negative_average_forces_a_negative_increment`,
    reproved here rather than taken from it: the passage to the lam_0-average is SS5.
    """
    a, b = unknown("a"), unknown("b")
    with given(a >= 0, b >= 0):
        return show((a + b) / 2 >= 0)


@theorem
def nonnegative_increments_have_a_nonnegative_four_term_average():
    """a, b, c, d >= 0 give (a + b + c + d)/4 >= 0. The finite monotonicity is not special to
    two terms; the general integrable case is Appendix A.4.
    """
    a, b, c, d = unknown("a"), unknown("b"), unknown("c"), unknown("d")
    with given(a >= 0, b >= 0, c >= 0, d >= 0):
        return show((a + b + c + d) / 4 >= 0)


@theorem
def nonpositive_increments_have_a_nonpositive_two_term_average():
    """a <= 0 and b <= 0 give (a + b)/2 <= 0, the mirror used for the positive-average branch."""
    a, b = unknown("a"), unknown("b")
    with given(a <= 0, b <= 0):
        return show((a + b) / 2 <= 0)


# --- 4. The sign arithmetic of the consumer ------------------------------------------------------


@theorem
def a_negative_average_forces_a_negative_increment():
    """With p > 0, Lambda > 0, M > 0, Lambda s < -(M p) and e0 <= M p^3,

        p^2 Lambda s + e0 <= p^2 Lambda s + M p^3 = p^2 (Lambda s + M p) < 0.

    So the average of D0 v_old = p^2 (Lambda s + J) + eps, which is p^2 Lambda s + e0, is
    negative. This is the exact arithmetic of the consumer's theorem of the same name; the
    existence of a lam_0 with a negative increment is the contrapositive of SS5 (Appendix A.4).
    """
    p, Lam, s, M, e0 = unknown("p"), unknown("Lam"), unknown("s"), unknown("M"), unknown("e0")
    with given(p > 0, Lam > 0, M > 0, Lam * s < -(M * p), e0 <= M * p**3):
        return show(p**2 * Lam * s + e0 < 0)


@theorem
def a_positive_average_forces_a_positive_increment():
    """With p > 0, Lambda > 0, M > 0, Lambda s > M p and e0 >= -(M p^3),

        p^2 Lambda s + e0 >= p^2 (Lambda s - M p) > 0.

    The mirror branch: the average is positive, so by the mirror of SS5 some lam_0 has a
    positive increment.
    """
    p, Lam, s, M, e0 = unknown("p"), unknown("Lam"), unknown("s"), unknown("M"), unknown("e0")
    with given(p > 0, Lam > 0, M > 0, Lam * s > M * p, e0 >= -(M * p**3)):
        return show(p**2 * Lam * s + e0 > 0)


# Prints:
#
#     J average: over a full turn cos 2(lam_0 + A) and cos 2 lam_0 have zero mean, so avg J = 0
#     for every advance A and every coefficient C0 (including A in pi Z); a nonnegative
#     increment everywhere gives a nonnegative average, so a negative average forces a negative
#     increment. Checked exactly: full-turn endpoints, the zero-mean algebra, finite
#     monotonicity, and the consumer's sign arithmetic. The integral itself is elementary
#     calculus (Appendix A), not a finite check.
#
@main
def report():
    print("J average: over a full turn cos 2(lam_0 + A) and cos 2 lam_0 have zero mean, so")
    print("avg J = 0 for every advance A and every coefficient C0 (including A in pi Z); a")
    print("nonnegative increment everywhere gives a nonnegative average, so a negative average")
    print("forces a negative increment. Checked exactly: full-turn endpoints, the zero-mean")
    print("algebra, finite monotonicity, and the consumer's sign arithmetic. The integral")
    print("itself is elementary calculus (Appendix A), not a finite check.")
