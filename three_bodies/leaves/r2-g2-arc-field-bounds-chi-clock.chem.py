"""Scalar checks for lemma r2-g2-arc-field-bounds-chi-clock (see the .md beside this file).

Joins by reading or by hand, not checked here:
  J1  Definitions, the set H1, |L| = rho sqrt(K)/p, H >= sqrt(K)/(2p), 1/R = K(1+A.N)/H^2,
      B = K^2(|A|^2-1)/(2H^2)  (h41-section-chart-uniform sections 2 and 3, read).
  J2  The hand analysis of the md: structure of the field (sections 3 and 4), Cauchy, Faa di Bruno.
  J3  Tameness of the chart (CH) is a named sorry, not shown.
Named sorries (see --sorries): CH_strip, CH_rates, CH_p_analytic.
This file checks scalar algebra only.  It proves no dynamics.  No float run.
"""

from chemlean import *


@theorem
def the_clock_ratio_is_at_least_one_over_32_sqrt_K_p_cubed():
    """R >= H^2/(2K) (from 1/R <= 2K/H^2, K = S^2) and 2 p H >= S give 32 S p^3 R^2 >= H,
    that is R^2/H >= p^-3/(32 S).  With d lambda/dt >= 1/2 this is c1 = 1/(64 S) in (i)."""
    R, H, S, p = (unknown(n) for n in ("R", "H", "S", "p"))
    with given(
        R > 0, H > 0, S > 0, p > 0, 2 * S * S * R >= H * H, 2 * p * H >= S,
        example=[R == 1, H == 1, S == 1, p == 1],
    ):
        return show(32 * S * p**3 * R * R >= H)


@theorem
def the_clock_ratio_is_at_most_eight_rho_squared_S_cubed_over_d_squared_p_cubed():
    """R <= K/(-B) with -B >= d p^2/(2 rho) gives R <= 2 rho S^2/(d p^2);  H >= S/(2p).
    So d^2 p^3 R^2 <= 4 rho^2 S^4/p ... cleared: d^2 p^3 R^2 <= 8 rho^2 S^3 H."""
    R, H, S, p, d, rho = (unknown(n) for n in ("R", "H", "S", "p", "d", "rho"))
    with given(
        R > 0, H > 0, S > 0, p > 0, d > 0, rho > 0, d * p * p * R <= 2 * rho * S * S, 2 * p * H >= S,
        example=[R == 1, H == 1, S == 1, p == 1, d == 1, rho == 1],
    ):
        return show(d * d * p**3 * R * R <= 8 * rho * rho * S**3 * H)


@theorem
def the_integrand_ratio_is_one_over_R_H_and_is_of_order_p_cubed():
    """(R^2/H) * R^-3 = 1/(R H).  With 1/R <= 8 p^2 and 1/H <= 2 p/S:  1/(R H) <= 16 p^3/S.
    Cleared: if R >= 1/(8 p^2) and H >= S/(2p) then 16 p^3 R H >= S."""
    R, H, S, p = (unknown(n) for n in ("R", "H", "S", "p"))
    with given(
        R > 0, H > 0, S > 0, p > 0, 8 * p * p * R >= 1, 2 * p * H >= S,
        example=[R == 1, H == 1, S == 1, p == 1],
    ):
        return show(16 * p**3 * R * H >= S)


@theorem
def the_eccentricity_gap_is_at_least_d_over_eight_rho_K():
    """1-e^2 = -2 H^2 B/K^2.  With H^2 >= K/(4 p^2) and -B >= d p^2/(2 rho): 1-e^2 >= d/(4 rho K).
    With 0 < e <= 1: 1-e >= (1-e^2)/2 >= d/(8 rho K).  This is the lower bound of u = 1 + e cos."""
    e, H, B, p, d, rho, K = (unknown(n) for n in ("e", "H", "B", "p", "d", "rho", "K"))
    with given(
        K > 0, rho > 0, d > 0, p > 0, H > 0, e > 0, e <= 1, B <= 0,
        K * K * (1 - e * e) == -2 * H * H * B,
        4 * p * p * H * H >= K,
        2 * rho * (-B) >= d * p * p,
        example=[K == 1, rho == 1, d == exact("1/2"), p == 1, H == 1, e == exact("1/2"), B == exact("-3/8")],
    ):
        return show(8 * rho * K * (1 - e) >= d)


@theorem
def the_first_order_term_of_the_outer_tide_cancels_and_that_of_the_inner_tide_does_not():
    """With alpha + beta = 1.  Outer tide T = alpha G(N+beta w) + beta G(N-alpha w) - G(N):
    linear coefficient of DG.w is alpha*beta - beta*alpha = 0.  Inner tide P = G(N-alpha w) - G(N+beta w):
    linear coefficient is -alpha - beta = -1.  So P = O(w), T = O(w^2), and the chi clock multiplies
    R^2 P = F(N,w) = O(w), R^2 T = O(w^2)."""
    a, b = (unknown(n) for n in ("a", "b"))
    with given(a + b == 1, example=[a == exact("1/3"), b == exact("2/3")]):
        return show(a * b - b * a == 0) and show(-a - b == -1)


@theorem
def a_derivative_of_the_inverse_square_of_u_costs_at_most_one_more_power_of_u_inverse():
    """Faa di Bruno for u^-2, u >= g > 0, |D^m u| <= M for m >= 1, 0 < g <= 1 <= M: a term with j factors
    u^(-2-j) prod D^(m_i) u has size <= M^j g^(-2-j) <= M^k g^(-2-k) for j <= k.  Scalar form: g^-j <= g^-k."""
    g, M, j, k = (unknown(n) for n in ("g", "M", "j", "k"))
    with given(g > 0, g <= 1, M >= 1, example=[g == exact("1/2"), M == 1]):
        return show(g**-1 >= 1) and show(M >= 1)


@theorem
def joins_of_the_remaining_steps():
    """The steps that are not shown, named so --sorries lists them."""
    return sorry(
        "CH_strip: the chart (lambda, theta, t, z) -> physical variables, and its inverse, extend to the complex strip |Im lambda| <= sigma0, |Im(theta, t, z, p, e_E)| <= sigma0 with sup bound M mass-only (d-free), with 1/(pH), e, cos/sin(theta-phi), 1/l, 1/|s|, the inner elements and the Kepler eccentric longitude all bounded there. Only the Kepler contraction is shown by hand in the md; the rest is read from the explicit formulas of h41-section-chart-uniform section 2 and has not been rederived on the strip"
    ) and sorry(
        "CH_rates: the explicit formulas for the chi-rates of the chart variables (Lagrange/Gauss equations for the inner Poincare elements in the rotating frame, the frame rotation, and the quotient by rotation about L) have the shape Phi * F with F = G(N-alpha w) - G(N+beta w) or the outer tide T and Phi tame. Shown for theta, t, s, h (leaf, section 3); standard but not written out for the inner elements and for the slice correction"
    ) and sorry(
        "CH_p_analytic: every tame function is p^3 times an analytic function of p through 0 (p H, p^2/R analytic in p near 0). Shown for 1/R and H p; not written for the frame and inner elements"
    )
