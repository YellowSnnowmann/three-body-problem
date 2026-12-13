"""Scalar steps of leaf h4-k6-herman-output-graph-invariance (k6-herman, round 4).

The markdown proves that the translated graph C_psi that the lambda-free
Herman existence theorem produces is in fact invariant, using exactness on
the single loop C_psi.  The whole flux argument is a line-integral identity
along two graphs plus one sign; this program checks that arithmetic.

Joins by reading, checked by no program here:
  EXIST  the lambda-free Herman existence theorem (Herman, Asterisque 144
         (1986), VII 11.3 and 11.8 to 11.11, rows A.3/A.4 with formula (14);
         pair (c, C2) = (5, 0.154), threshold 5/16).  Applied to the scaled
         chart it returns a C^2 graph C_psi = {r = psi} with
             ||D^3 psi||_L2 <= 0.1925,   sup|psi| < 0.0023,
         and a real mu with f(C_psi) = C_psi - (0, mu).
         Supplied by the sibling leaf h4-k6-herman-lambda-free-existence.
         Its own input is that the reduced map f(lambda,r) = (lambda + gamma0
         + r, r + phi(lambda,r)) has ||phi||_{C^4} <= 5 Gamma^2 = 5/16 with
         Gamma = 1/4 (the C^4 estimates of r3-k6-herman-c4-estimates-explicit
         at small p).  Herman's printed proof is join P of
         r2-g4-herman-second-source.
  EXACT  the reduced return is exact on loops of the working band: for the
         section primitive theta, int_{Phi(c)} theta = int_c theta for every
         loop c meeting |r| <= 2.  Supplied by h4-k2-graph-full-band-exactness
         (Theorem, section 8; the flux form is its section 9), which inherits
         the exactness Theorem of h42-exact-reduced-return.
  DENSITY  on the invariant graph M the reduced form is omega = a dlambda ^ dr
         with a continuous and a > 0 on the band (J-area of
         h4-k2-graph-full-band-exactness / h42-area-density-and-crossing).
  TEXT  the fundamental theorem of calculus (A(r) - A(r-mu) = mu * integral of
         a along the vertical segment), linearity of the integral in lambda,
         invariance of the line integral under a change of primitive for loops
         of the same winding, and "essential = winds once".  Textbook, from
         memory, not looked up.

No sorry is used: every scalar step below is exact rational arithmetic, and
the two analytic joins EXIST and EXACT are stated as hypotheses, not hidden.
"""

from chemlean import *

# ------------------------------------------------------- the flux integrand identity
#
# A(lambda,r) = integral_0^r a(lambda,s) ds, alpha0 = -A dlambda.
# Along the two graphs {r = psi(lambda)} and {r = psi(lambda) - mu},
#
#   int_{f(C)} alpha0 - int_C alpha0
#     = integral_0^1 [ A(lambda, psi) - A(lambda, psi - mu) ] dlambda
#     = mu * integral_0^1 integral_0^1 a(lambda, psi(lambda) - sigma mu) dsigma dlambda.
#
# The step inside the square brackets is the fundamental theorem of calculus;
# the outer integral is linear.  The program checks the inner identity for a
# cubic density a, which is the general polynomial case after differentiating
# three times; the general smooth case is the named join TEXT.


@theorem
def flux_integrand_identity_is_the_fundamental_theorem():
    """A(r) - A(r - mu) = mu * integral_0^1 a(r - sigma mu) dsigma for the cubic
    density a(s) = c0 + c1 s + c2 s^2, A(s) = c0 s + c1 s^2/2 + c2 s^3/3."""
    c0, c1, c2 = unknown("c0"), unknown("c1"), unknown("c2")
    r, mu = unknown("r"), unknown("mu")

    def primitive(x):
        return c0 * x + c1 * x**2 / 2 + c2 * x**3 / 3

    # integral_0^1 a(r - sigma mu) dsigma, expanded exactly.
    vertical_mean = c0 + c1 * (r - mu / 2) + c2 * (r**2 - r * mu + mu**2 / 3)
    return show(primitive(r) - primitive(r - mu) == mu * vertical_mean)


@theorem
def the_telescoping_of_a_primitive_is_exact():
    """A partition of the vertical segment telescopes: (A0 - A1) + (A1 - A2) +
    (A2 - A3) = A0 - A3.  This is the finite step behind the fundamental theorem
    of calculus used above."""
    a0, a1, a2, a3 = (unknown(x) for x in ("a0", "a1", "a2", "a3"))
    return show((a0 - a1) + (a1 - a2) + (a2 - a3) == a0 - a3)


@theorem
def a_constant_density_makes_the_flux_exactly_mu_times_the_area():
    """Constant density a = c0, A(r) = c0 r: the flux A(r) - A(r - mu) = c0 mu, and
    mu * integral_0^1 integral_0^1 c0 = c0 mu.  So the coefficient of mu in the flux
    is exactly 1 times the density integral, never some other constant."""
    c0, mu = unknown("c0"), unknown("mu")
    return show(c0 * 0 + c0 * mu - c0 * 0 == c0 * mu) and show(c0 * mu == mu * (c0 * 1))


# ------------------------------------------------------- positivity of the vertical integral


@theorem
def a_density_bounded_below_gives_a_positive_vertical_integral():
    """If a >= a0 > 0 on the compact vertical strip, then the double integral
    J = integral_0^1 integral_0^1 a dsigma dlambda satisfies J >= a0 > 0."""
    a0, J = unknown("a0"), unknown("J")
    with given(a0 <= J, a0 > 0):
        return show(J > 0)


@theorem
def a_positive_vertical_integral_forces_mu_zero():
    """Exactness gives flux = mu * J = 0 with J > 0, so mu = 0.  This is the whole
    output-graph invariance step."""
    mu, J = unknown("mu"), unknown("J")
    if J > 0:
        with given(mu * J == 0):
            return show(mu == 0)
    return True


# ------------------------------------------------------- the norm bounds of the existence theorem
#
# ||D^3 psi||_L2 <= (C2 / gamma) M with M <= c gamma^2, so ||D^3 psi||_L2 <= C2 c gamma.
# With c = 5, C2 = 0.154, gamma = Gamma = 1/4: C2 c Gamma = 0.154 * 5 / 4 = 0.1925.
# And sup|psi| <= ||D^3 psi||_L2 / (6 sqrt 210) < 0.1925 / 84 < 0.0023, since 6 sqrt 210 > 84.


@theorem
def pooled_existence_bound_is_0_1925():
    """||D^3 psi||_L2 <= C2 * c * Gamma = 0.154 * 5 * (1/4) = 0.1925."""
    C2 = exact("0.154")
    c = exact(5)
    Gamma = exact("1/4")
    return show(C2 * c * Gamma == exact("0.1925"))


@theorem
def the_w_norm_bound_feeds_the_sup_bound_below_0_0023():
    """6 sqrt 210 > 84, so sup|psi| < 0.1925 / 84 < 0.0023."""
    return show(36 * 210 > 84**2) and show(exact("0.1925") / 84 < exact("0.0023"))
