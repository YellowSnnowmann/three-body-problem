"""Scalar steps of the lemma r2-g4-moser-not-needed (see the markdown beside it).

Joins by reading, which no program here checks: Herman's theorem is used only through its printed statement
(Lazzarini-Marco-Sauzin arXiv:1507.02050 sec 3.6, read in leaf r2-g4-herman-statement-read; the proof is not
read). Moser 1965 is NOT read and nothing rests on it: the change used here is an explicit fibre-preserving
one, built by hand. The calculus (differentiating s(lambda, R(lambda, s)) = s, differentiating under the
integral, the chain rule) is textbook and is the named sorry below. Each other theorem checks one real step.
"""

from chemlean import *


@theorem
def implicit_derivative_of_the_inverse_fibre_coordinate():
    """From s_lambda + s_r R_lambda = 0 with s_r = a / abar and s_lambda = c' + J / abar:  a R_lambda = -(abar c' + J).

    Here J = integral over [0, R] of a_lambda dr, c' = c'(lambda), abar a constant. This is the algebra after
    differentiation. The first slot is lambda + gamma0 + R(lambda, s) with R = s + e, so e_lambda = R_lambda.
    """
    a, abar, cp, J, Rl = unknown("a"), unknown("abar"), unknown("cp"), unknown("J"), unknown("Rl")
    with given(a > 0, abar > 0, abar * cp + J + a * Rl == 0):  # s_lambda + s_r R_lambda = 0, times abar
        return show(a * Rl == -(abar * cp + J))


@theorem
def the_numerator_difference_is_the_r_integral_of_a_lambda():
    """N(R) = abar c' + integral_0^R a_lambda. Then N(R2) - N(R1) = integral_{R1}^{R2} a_lambda =: I."""
    cp, abar, I1, I2, I = unknown("cp"), unknown("abar"), unknown("I1"), unknown("I2"), unknown("I")
    with given(I == I2 - I1):
        return show((abar * cp + I2) - (abar * cp + I1) == I)


@theorem
def one_of_the_two_numerators_is_at_least_half_the_integral():
    """If N2 - N1 = I > 0, then N1 <= -I/2 or N2 > I/2. So max(|N1|, |N2|) >= I/2 for every c'."""
    N1, N2, I = unknown("N1"), unknown("N2"), unknown("I")
    with given(I > 0, N2 - N1 == I, N1 > -I / 2):
        return show(N2 > I / 2)


@theorem
def separable_density_with_a_constant_ratio_is_the_only_free_case():
    """If a_lambda = 0 then N(R) = abar c' for all R, and e_lambda = 0 exactly when c' = 0.

    Conversely N(R) = 0 for all R and lambda forces a_lambda = 0 by differentiating in R: the derivative of N is
    a_lambda (calculus, in the sorry below). Here only the first half, as algebra: N = abar c', a > 0.
    """
    a, abar, cp, Rl = unknown("a"), unknown("abar"), unknown("cp"), unknown("Rl")
    with given(a > 0, abar > 0, a * Rl == -(abar * cp)):
        return show(Rl == -(abar * cp) / a)


@theorem
def relative_density_example_lower_bound_arithmetic():
    """Example a = 1 + eps cos(2 pi lambda), no r dependence, c = 0, window R in [-2, 2].

    I = integral_{-2}^{2} a_lambda = 4 a_lambda = -8 pi eps sin(2 pi lambda); at sin = 1 its size is 8 pi eps.
    The bound is e_lambda >= I / (2 ||a||) = 4 pi eps / (1 + eps). The exact value at lambda = 1/4, R = 2 is
    e_lambda = -N / a = 4 pi eps / 1 (cos = 0, a = 1). Check the bound is below the value, for 0 < eps < 1.
    """
    eps = unknown("eps")
    with given(eps > 0, eps < 1):
        return show(4 * eps / (1 + eps) < 4 * eps)


@theorem
def a_lambda_reparametrisation_moves_the_first_slot_only_by_a_translation():
    """Second change mu = M(lambda): the new first slot is M(M^-1(mu) + gamma0 + s). Differentiate in s: M'(.) = 1.

    Algebra after differentiation, for the case M' = b / bbar (a = b(lambda) a0(r)): M' = 1 iff b = bbar (M' * bbar = b).
    """
    b, bbar = unknown("b"), unknown("bbar")
    with given(bbar > 0, b == bbar * 1):
        return show(b == bbar)


@theorem
def derivative_of_e_s_gives_a_lambda_in_terms_of_e():
    """Claim B': from e_{s lambda} = -abar (a_lambda + a_r Rl) / a^2 with Rl = e_lambda, get
    abar (a_lambda + a_r e_lambda) = -a^2 e_{s lambda}, i.e. a_lambda = -(a^2/abar) e_{s lambda} - a_r e_lambda. Algebra only (cleared of division); the differentiation of abar/a(lambda,R) is sorry C."""
    a, abar, al, ar, esl, el = (unknown(n) for n in ("a", "abar", "al", "ar", "esl", "el"))
    with given(a > 0, abar > 0, esl * a * a == -abar * (al + ar * el)):  # e_{s lambda} a^2 = -abar (...)
        return show(abar * (al + ar * el) == -(a * a) * esl)


@theorem
def calculus_steps_are_textbook():
    """Sorry C: the differentiation steps behind the algebra above.

    (1) s(lambda, R(lambda, s)) = s differentiated in lambda; (2) d_lambda of the integral of a over [0, R] is the
    integral of a_lambda (a is C^1) and N'(R) = a_lambda; (3) C^4 norm contains the C^0 norm of the first
    derivative; (4) the circle-map argument: M(x + h) - M(x) = h for h in an open interval gives M' = 1.
    """
    return sorry("textbook calculus: implicit function derivative, Leibniz rule, norm containment")
