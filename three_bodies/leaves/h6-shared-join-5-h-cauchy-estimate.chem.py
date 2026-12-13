"""Scalar checks for the shared join h6-shared-join-5-h-cauchy-estimate (see the .md beside it).

The join is the polydisc Cauchy estimate: if f is holomorphic on the polydisc
P(z_0; s_1,...,s_N) and M = sup_P |f| < infinity, then |d_i f(z_0)| <= M/s_i, and more
generally |d^alpha f(z_0)| <= alpha! M / s^alpha for every multi-index alpha.

The proof is in the .md.  It iterates the one-variable Cauchy integral formula, differentiates
under the integral, and takes the torus radii up to s_j.  This program checks only the exact
finite algebra that the estimate uses:
  * the angular measures 2*pi*r_j cancel with the factors in the Cauchy kernel, leaving M/r_i;
  * the alpha! factor is the exact derivative of a monomial z^alpha, so it cannot be dropped;
  * the consumer's ball fits: rho/4 + rho/2 = 3*rho/4 < rho, and M/(rho/2) = 2M/rho;
  * the displaced ball of radius delta/2 gives M/(delta/2) = 2M/delta;
  * a monomial attains the bound with equality;
  * M/r decreases as r grows, so the limit r -> s gives the sharp constant M/s.

It proves no complex-analysis statement: the Cauchy integral formula, differentiation under the
integral, Fubini and the passage to the limit are the hand proof in the .md.  No float run is
made.  There is no named sorry.
"""

from fractions import Fraction

from chemlean import *


@theorem
def the_angular_measures_cancel_to_one_over_the_radius():
    """On the torus |z_j - z0_j| = r_j the measure is (2 pi r_1)...(2 pi r_N) and the
    differentiated kernel contributes (r_1...r_N) r_i.  With w = 2 pi, the ratio

        (w r_1)...(w r_N) / ((r_1...r_N) r_i)

    is w^N/r_i, and the outer factor (2 pi)^-N = w^-N leaves exactly 1/r_i.  Written for N=2
    with the differentiated coordinate i=2: the bound is M/r_2."""
    w, r1, r2, M = (unknown(n, above=0) for n in ("w", "r1", "r2", "M"))
    return show((w * r1) * (w * r2) * M / ((r1 * r2 * r2) * w * w) == M / r2)


@theorem
def the_factorial_is_the_monomial_derivative():
    """f(z,w) = z^2 w has d_z^2 d_w f = 2 = 2! 1!, so the alpha! = 2! 1! in the Cauchy
    coefficient is the exact derivative, not an artefact.  On radii r=3, s=5 the torus sup is
    M = r^2 s = 45 and the bound 2! 1! M/(r^2 s) equals the derivative 2 with equality."""
    r, s = Fraction(3), Fraction(5)
    M = r**2 * s
    alpha_factorial = Fraction(2)  # 2! * 1!
    derivative = Fraction(2)
    return show(Fraction(45) == M) and show(alpha_factorial * M / (r**2 * s) == derivative)


@theorem
def the_single_variable_power_keeps_the_factorial():
    """On |z| < r, f(z) = z^k has M = r^k and f^(k)(0) = k!, so the bound k! M/r^k = k!.
    At r=2 and k=2,3,4 the bound is 2,6,24; dropping the factorial would give 1 and fail."""
    return (
        show(Fraction(2) * Fraction(2) ** 2 / Fraction(2) ** 2 == Fraction(2))
        and show(Fraction(6) * Fraction(2) ** 3 / Fraction(2) ** 3 == Fraction(6))
        and show(Fraction(24) * Fraction(2) ** 4 / Fraction(2) ** 4 == Fraction(24))
    )


@theorem
def the_consumer_work_ball_fits_the_cauchy_ball():
    """Lemma 3.1 of the consumer: z in B(z0,rho/4) and a coordinate disc of radius rho/2.
    Since rho/4 + rho/2 = 3 rho/4 < rho, the disc stays in B(z0,rho), where |Z| <= M.
    The estimate is then M/(rho/2) = 2M/rho.  Checked at rho = 1, M = 7."""
    rho, M = Fraction(1), Fraction(7)
    reach = rho / 4 + rho / 2
    return (
        show(reach == Fraction(3, 4)) and show(reach < rho) and show(M / (rho / 2) == 2 * M / rho)
    )


@theorem
def the_displaced_ball_gives_two_over_delta():
    """Lemma 8.1 of the consumer: the displaced point Phi_s z has a Cauchy ball of radius
    delta/2 inside T, where |{G,chi}| <= M.  The gradient bound is M/(delta/2) = 2M/delta.
    Checked at delta = 3/4, M = 5."""
    delta, M = Fraction(3, 4), Fraction(5)
    return show(M / (delta / 2) == 2 * M / delta)


@theorem
def a_larger_radius_gives_the_sharper_bound():
    """For 0 < r <= s and M >= 0, M/r >= M/s.  The estimate holds for every r_j < s_j, so the
    infimum over the radii is the bound at r_j = s_j, which is M/s.  This is the limit step."""
    r, s, M = (unknown(n, above=0) for n in ("r", "s", "M"))
    with given(r <= s, example=[r == 1, s == 2, M == 3]):
        return show(M / r >= M / s)
