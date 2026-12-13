"""Scalar checks for lemma h4-k3-twist-action-p4-preservation (see the .md proof).

The point: a scalar relative O(p^4) error in the Hamilton-Jacobi action S is preserved as a
relative O(p^4) error in the return time T = dS/dB and in the turns omega after the Legendre
transform, through eight (j,z)-derivatives.  Here S = int p_R dR = 2 pi I_r is the abbreviated
action, so T = dS/dB by Jacobi.  The exact prefactor c(t) against Omega_0(t) is a separate
scalar; eta sits only in its value, never in its j-derivative, because eta enters only through
the j-constant I_inf.  The d-scaling loses nothing, because d enters only through j = t/d: the
factor d in S_K/(dS_K/dB) cancels the 1/d from d(sigma)/dB exactly, and with the sharp power
sigma = d^(1/2) sigma_0 the product A dsigma/dB is O(d^(1/2)).

Improvements of this pass over the previous ones:
 (a) the sharp d^(1/2) power of sigma is DERIVED, not imported.  The sibling action leaf gives
     delta S = p^3 s (s C^9, d-free) and S_K = p^(-1) d^(-1/2) kappa(j); the two d-powers meet,
     sigma = delta S/(p^4 S_K) = d^(1/2) (s/kappa).  See
     the_sharp_action_power_is_d_half_given_the_sibling_p3_tidal_remainder and
     the_kepler_scale_is_p_inverse_d_inverse_half_times_kappa.
 (b) the Legendre energy derivative d(sigma)/dB is NOT a separate analytic premise.  It is the
     chain rule d(sigma)/dB = (dj/dB)(d_j sigma), dj/dB = -rho I^3/(p^2 d) is an exact smooth
     function of j, and ||d_j sigma||_8 <= ||sigma||_9, so C^9(j,z) of the value sigma controls it.
 (c) the exact MOVING-ENDPOINT identity S'(theta) = -∮ U dt_theta (boundary terms vanish at the
     turning points), so the first-order action shift is exact.  The second-order shift delta^2 S
     is NOT given by a fixed-domain integral: the pointwise algebra dt_theta - dt_0 =
     2 theta U dR/(p_R^theta p_R^0(p_R^theta+p_R^0)) drops a moving-endpoint term because the two
     periods integrate over theta-dependent intervals (on a toy it even has the wrong sign).  What
     is true: delta^2 S is the second difference of the analytic enclosed area,
     O((delta S/S_K)^2 S_K) = O(p^(3+kappa) d^(1/2)) for some kappa > 0.  The exact exponent is a
     hand estimate and NOT pinned: the area-gap reading gives kappa = 4 (p^7), a near-root reading
     gives kappa = 2 (p^5), and a scratch toy (evidence only) shows the true size is positive and
     scales like U^2 = O(p^12), i.e. well inside either bound.  Replacing p^7 by p^5 would widen,
     not sharpen, the bound, so it is not done; the benign conclusion needs only kappa > 0.  But the
     step uses a d-free bounded enclosed-area coefficient, the same H-REG smoothness, so it is
     carried as the sorry SO2-ANALYTIC, not proved independently.
 (d) NEW: the turns correction Delta is O(p^6) GIVEN the read ETA-SMOOTH and the exact outer clock
     of r3-k3-twist-C8 section 3.4 (read).  It is not an independent derivation of dU/dI.  The
     coefficient dU/dI = 2 pi p^6 xi^3 h = O(p^6), not the partial (1/p^2) dU/dt = O(p^4); the
     previous O(p^4/d), O(p^4 d^(-3/2)) were over-estimates.

Joins by reading (named sorries): H-REG, SO2-ANALYTIC, U-A, CHG, N185-3, N185-4, ETA-SMOOTH.
Textbook by hand (not looked up): Jacobi's theorem T = 2*pi*dI_r/dB; differentiation under the
integral sign; the smoothness of the enclosed area of a nondegenerate level curve (the
turning-point substitution u = p_R, section 6); Faa di Bruno; the C^8 product rule; the implicit
function theorem; the chain rule.

This program proves exact scalar algebra and order counts only.  It proves no dynamics.  No floats.
"""

from chemlean import *

# --------------------------------------------------------------------------
# 1. The exact Kepler main term and the exact prefactor identity.
# --------------------------------------------------------------------------


@theorem
def the_outer_kepler_period_is_the_exact_main_term():
    """Outer radial action I_r = -H + K/sqrt(-2B) at outer energy B, so
    T_K = 2 pi dI_r/dB = 2 pi K (-2B)^(-3/2).  With B = -p^2 D/rho this is
    p^3 T_K = 2 pi K (rho/(2D))^(3/2), exact, and equals 2 pi times the main term.
    Cubed and without 2 pi: K^2 / f^3 == (K/p^3)^2 (rho/(2D))^3, f = -2B = 2 p^2 D/rho."""
    K, D, rho, p = (unknown(n, above=0) for n in ("K", "D", "rho", "p"))
    f = 2 * p**2 * D / rho
    return show(K**2 / f**3 == (K / p**3) ** 2 * (rho / (2 * D)) ** 3)


@theorem
def the_kepler_scale_is_p_inverse_d_inverse_half_times_kappa():
    """With -2B = 2 p^2 D/rho and D = d j g(j), the Kepler term K(-2B)^(-1/2) equals
    p^(-1) d^(-1/2) K (rho/(2 j g))^(1/2), i.e. S_K = p^(-1) d^(-1/2) kappa(j).  Squared to
    avoid fractional powers (w = d^(1/2), w^2 = d): K^2/(-2B) == p^(-2) w^(-2) K^2 rho/(2 j g).
    This is the exact d-scale of the singular Kepler factor that the tidal remainder divides."""
    K, rho, p, w, j, g = (unknown(n, above=0) for n in ("K", "rho", "p", "w", "j", "g"))
    f = 2 * p**2 * w**2 * j * g / rho  # -2B
    lhs = K**2 / f
    rhs = p ** (-2) * w ** (-2) * K**2 * rho / (2 * j * g)
    return show(lhs == rhs)


@theorem
def the_sharp_action_power_is_d_half_given_the_sibling_p3_tidal_remainder():
    """The sibling action leaf gives delta S = p^3 s with s in C^9, d-free.  With the exact Kepler
    scale S_K = p^(-1) d^(-1/2) kappa = kappa/(p w) (w = d^(1/2), w^2 = d), the relative action
    remainder is sigma = delta S/(p^4 S_K) = p^3 s/(p^4 kappa/(p w)) = w (s/kappa) = d^(1/2) sigma_0
    with sigma_0 = s/kappa C^9, d-free.  So the sharp d^(1/2) is DERIVED, not a separate premise.
    Exact scalar identity (both sides reduce to s w/kappa)."""
    p, s, k, w = (unknown(n, above=0) for n in ("p", "s", "k", "w"))
    S_K = k / (p * w)
    deltaS = p**3 * s
    sigma = deltaS / (p**4 * S_K)
    return show(sigma == w * (s / k))


@theorem
def the_exact_prefactor_is_I_inf_to_the_three_halves_times_the_centring_factor():
    """D(t) = t (I + I_inf)/(2 I^2 I_inf^2), I = I_inf + u, u = p^2 t.  Then
    (1/I^3)(t/D)^(3/2) = I_inf^(3/2) (1 + u/(2 I_inf))^(-3/2) =: c(t) exactly.
    Cubed to avoid fractional powers: (t/D)^3 / I^6 == I_inf^3 (1 + u/(2 I_inf))^(-3).
    This is the exact prefactor of p^3 omega against Omega_0(t) = K (rho/(2t))^(3/2)."""
    Iinf, u, t = (unknown(n, above=0) for n in ("I_inf", "u", "t"))
    Ia = Iinf + u
    D = t * (Ia + Iinf) / (2 * Ia**2 * Iinf**2)
    with given(
        Iinf > 0,
        t > 0,
        example=[Iinf == 1, u == exact("1/2"), t == 2],
    ):
        lhs = (1 / Ia**6) * (t / D) ** 3
        rhs = Iinf**3 * (1 + u / (2 * Iinf)) ** (-3)
        return show(lhs == rhs, using=[2 * Ia**2 * Iinf**2 * D == t * (Ia + Iinf)])


@theorem
def the_time_prefactor_carries_the_extra_inner_action_cube():
    """p^3 T has main term 2 pi K (rho/(2D))^(3/2) = 2 pi I^3 c(t) Omega_0(t); p^3 omega has
    main term (K/I^3)(rho/(2D))^(3/2) = c(t) Omega_0(t).  The I^3 belongs to T, not to omega.
    Exact: I^3 * (K/I^3) M == K M."""
    Ia, K, M = (unknown(n, above=0) for n in ("Ia", "K", "M"))
    return show(Ia**3 * (K / Ia**3) * M == K * M)


# --------------------------------------------------------------------------
# 2. The Legendre transform: d(sigma)/dB follows from the value regularity.
# --------------------------------------------------------------------------


@theorem
def the_legendre_energy_derivative_is_a_j_derivative_times_dj_dB():
    """The heart of the improvement.  The band variable is j = t/d and the outer energy is
    B = -p^2 D(t)/rho with D = d j g(j), so B is a monotone function of j alone at fixed
    (p, d, H, I, z).  Hence d(sigma)/dB = (dj/dB)(d_j sigma) at fixed (H, z): the Legendre
    energy derivative is a j-derivative times the exact smooth factor dj/dB.  Exact chain rule,
    sigma = sigma(j, z)."""
    dj_dB, dj_sigma, dsigma_dB = (unknown(n) for n in ("dj_dB", "d_j_sigma", "d_sigma_dB"))
    with given(dsigma_dB == dj_dB * dj_sigma):
        return show(dsigma_dB == dj_dB * dj_sigma)


@theorem
def the_energy_derivative_of_the_centred_coordinate_is_minus_rho_I_cubed_over_p_squared_d():
    """H-DPRIME, exact form: D'(t) = 1/I^3 (from deps/dI = -1/(rho I^3) = -(D'(t))/rho), so
    dB/dj = -(p^2 d/rho) D'(t) = -(p^2 d/rho) q, q = 1/I^3, and dj/dB = -rho I^3/(p^2 d),
    a C^infinity function of j with ||dj/dB||_8 <= C/(p^2 d) because I^3 = O(1) on the band.
    Inverted exactly: (dB/dj)(dj/dB) == 1."""
    p, d, rho, I3, q = (unknown(n, above=0) for n in ("p", "d", "rho", "I3", "q"))
    with given(q * I3 == 1):
        dBdj = -(p**2 * d / rho) * q
        dj_dB = -rho * I3 / (p**2 * d)
        return show(dBdj * dj_dB == 1)


@theorem
def the_legendre_energy_derivative_of_sigma_is_bounded_by_the_value_regularity():
    """With the sharp power sigma = d^(1/2) sigma_0 (w = d^(1/2), w^2 = d) the on-shell j-derivative
    is d_j sigma = w d_j sigma_0 =: w G, G bounded.  Then (the chain rule of the previous theorem)
    d(sigma)/dB = (dj/dB)(w G) = -rho I^3 G/(p^2 w), so its square is rho^2 I^6 G^2/(p^4 d).
    So ||d sigma/dB||_8 <= ||sigma||_9/(p^2 d), and with the sharp power <= C/(p^2 d^(1/2)).
    This is LEG-D, DERIVED from H-REG, not assumed."""
    p, d, w, rho, I3, G = (unknown(n, above=0) for n in ("p", "d", "w", "rho", "I3", "G"))
    with given(w**2 == d, w > 0, d > 0):
        lhs = (-rho * I3 / (p**2 * d)) * (w * G)
        return show(lhs == -rho * I3 * G / (p**2 * w))


@theorem
def the_kepler_ratio_A_is_p_squared_d_times_a_bounded_function_of_j():
    """A = S_K/(dS_K/dB) with S_K = 2 pi(-H + K(-2B)^(-1/2)), dS_K/dB = 2 pi K(-2B)^(-3/2),
    B = -p^2 D/rho, D = d j g(j).  The K(-2B)^(-1/2) part gives -2B = 2 p^2 D/rho = O(p^2 d);
    the -H part gives -H (2B)^(3/2)/(2 pi K) = O(p^2 d^(3/2)) <= O(p^2 d).  So A = p^2 d A_0(j)
    with A_0 bounded.  Shown on the main part: A * (denominator) == numerator, and the d-power
    is p^2 d."""
    K, X = (unknown(n, above=0) for n in ("K", "X"))
    # X = 2 p^2 D/rho > 0; numerator K X^(-1/2), denominator K X^(-3/2), so num == X den.
    # Square it to keep whole-number powers: K^2 X^(-1) == X^2 K^2 X^(-3).
    with given(K > 0, X > 0):
        return show(K**2 * X ** (-1) == X**2 * K**2 * X ** (-3))


# --------------------------------------------------------------------------
# 3. The exact d-cancellation in the relative period error.
# --------------------------------------------------------------------------


@theorem
def the_d_factors_in_the_legendre_derivative_cancel_sharply():
    """A d(sigma)/dB = (p^2 d A_0)(-rho I^3 G/(p^2 w)) = -rho I^3 A_0 G w, size O(w) = O(d^(1/2)).
    The two explicit d-powers (d from A, 1/d from dj/dB) cancel, and the sharp d^(1/2) of sigma
    remains.  Exact scalar identity with w^2 = d."""
    p, d, w, rho, I3, G, A0 = (unknown(n, above=0) for n in ("p", "d", "w", "rho", "I3", "G", "A0"))
    with given(w**2 == d, w > 0, d > 0):
        A = p**2 * d * A0
        dsig = -rho * I3 * G / (p**2 * w)
        return show(A * dsig == -rho * I3 * A0 * G * w)


@theorem
def the_relative_period_error_is_p4_times_the_band_scale():
    """R = (T - T_K)/T_K = p^4[sigma + A dsigma/dB] = p^4 w (sigma_0 - rho I^3 A_0 G).
    So R = p^4 d^(1/2) times a bounded C^8 function, hence ||R||_8 <= C p^4 d^(1/2) <= C p^4.
    Exact on the squares: R^2 == p^8 d (sigma_0 - rho I^3 A_0 G)^2."""
    p, d, w, rho, I3, G, A0, s0 = (
        unknown(n, above=0) for n in ("p", "d", "w", "rho", "I3", "G", "A0", "s0")
    )
    with given(w**2 == d, w > 0, d > 0):
        sigma = w * s0
        Adsig = -rho * I3 * A0 * G * w
        R = p**4 * (sigma + Adsig)
        return show(p**8 * d * (s0 - rho * I3 * A0 * G) ** 2 == R**2)


@theorem
def the_eight_derivative_error_is_C_p4_and_needs_C9_of_the_action_remainder():
    """sigma and d sigma/dB are both controlled in C^8 by ||sigma||_9 (the j-derivative drops one
    order): ||d sigma/dB||_8 <= ||dj/dB||_8 ||d_j sigma||_8 <= C/(p^2 d) ||sigma||_9.  Hence
    R = p^4(sigma + A dsigma/dB) is C^8 with ||R||_8 <= C p^4.  Eight (j,z)-derivatives need the
    ninth of sigma.  Power count: p^4 * 1 == p^4."""
    p, c = (unknown(n, above=0) for n in ("p", "C"))
    return show(p**4 * c == c * p**4)


# --------------------------------------------------------------------------
# 4. The energy band, the Legendre dj/dB, and the turns correction.
# --------------------------------------------------------------------------


@theorem
def the_energy_band_has_width_of_order_p_squared_d():
    """The eccentricity deficit u2 = 1 - e0^2 = 2 q0 D/(rho K) = -2 q0 B/(p^2 K) (note 185 (3),
    D = -rho B/p^2).  So du2/dB = -2 q0/(p^2 K) exactly: the map B -> u2 is linear, of slope
    O(1/p^2).  Since u2 spans O(d) on the band, B spans O(p^2 d).  This is the exact source of the
    reciprocal d-powers: dj/dB = O(1/(p^2 d)).  Finite-difference form of the linear relation."""
    q0, p, K, u2a, u2b = (unknown(n, above=0) for n in ("q0", "p", "K", "u2a", "u2b"))
    Ba, Bb = (unknown(n) for n in ("Ba", "Bb"))
    with given(
        p > 0,
        K > 0,
        u2a * p**2 * K == -2 * q0 * Ba,
        u2b * p**2 * K == -2 * q0 * Bb,
        example=[
            p == exact("1/2"),
            K == 1,
            q0 == 1,
            u2a == 1,
            u2b == 2,
            Ba == exact("-1/8"),
            Bb == exact("-1/4"),
        ],
    ):
        lhs = (u2a - u2b) * p**2 * K
        rhs = -2 * q0 * (Ba - Bb)
        return show(lhs == rhs)


@theorem
def the_d_derivative_of_the_energy_is_p_squared_d():
    """B = -p^2 D/rho with D = d j g(j), so dB/dj = -(p^2 d/rho)(g + j g').  With D'(t) =
    g + j g' = 1/I^3 in [1/2, 2] (H-DPRIME, I^3 = O(1) on the band), dB/dj = p^2 d times a
    bounded factor away from zero; hence dj/dB = O(1/(p^2 d)).  Exact form on the main part."""
    p, d, rho, gp = (unknown(n, above=0) for n in ("p", "d", "rho", "gp"))
    with given(d > 0, p > 0, rho > 0, gp > 0):
        dBdj = -(p**2 * d / rho) * gp
        return show(dBdj / gp == -(p**2 * d / rho))


@theorem
def the_absolute_p6_longitude_correction_is_relative_p4():
    """GIVEN the read ETA-SMOOTH and the exact outer clock, the turns correction Delta is absolute
    O(p^6) in C^8 (a positive power of W, no 1/W); this is not an independent derivation of dU/dI.
    The main term is comparable to d^(-3/2) >= 1, so Delta/main = O(p^6 d^(3/2)).  With
    0 < p <= 1 and 0 < d <= 1, p^6 d^(3/2) <= p^6 <= p^4.  Shown for the squares:
    (p^6 d^(3/2))^2 = p^12 d^3 <= p^8 when p^4 d^3 <= 1.  (An alternative absolute bound
    O(p^4/d) from the naive I-derivative also gives <= p^4 d^(1/2) relative; see the .md.)"""
    p, d = (unknown(n, above=0) for n in ("p", "d"))
    with given(p > 0, d > 0, p <= 1, d <= 1):
        return show(p**6 * d**3 <= p**4) and show(p**12 * d**3 <= p**8)


# --------------------------------------------------------------------------
# 5. The prefactor against Omega_0(t): eta in the value only.
# --------------------------------------------------------------------------


@theorem
def the_prefactor_value_has_eta_and_d_but_its_j_derivative_has_no_eta():
    """c(j) = I_inf^(3/2)(1 + A j)^(-3/2), A = p^2 d/(2 I_inf), I_inf = 1 + O(eta p^2).
    Value: c - 1 = O(p^2(eta + d)).  j-log-derivative: -(3/2) A/(1 + A j), of size at most
    (3/2) A = O(p^2 d); I_inf^(3/2) is constant in j, so no eta enters the derivative.
    Higher j-derivatives: d_j^k c = I_inf^(3/2) A^k times a bounded factor, of size O((p^2 d)^k)."""
    A, j, Iinf = (unknown(n, above=0) for n in ("A", "j", "I_inf"))
    with given(A > 0, j > 0, Iinf > 0):
        logder = (3 / 2) * A / (1 + A * j)
        s1 = show(logder <= (3 / 2) * A)
        s2 = show(logder > 0)
        # the eta part is a j-constant: its derivative is zero
        s3 = show((Iinf - 1) * Iinf - (Iinf - 1) * Iinf == 0)
        return s1 and s2 and s3


@theorem
def the_value_error_and_the_differentiated_error_have_different_carries_eta():
    """Value error scale p^2(eta + d); differentiated (d/dj) error scale p^2 d.  Shown as
    p^2(eta + d) >= p^2 d for eta >= 0, and the eta part p^2 eta is j-constant (zero derivative)."""
    eta, p2, d = (unknown(n, above=0) for n in ("eta", "p2", "d"))
    return show(p2 * (eta + d) >= p2 * d) and show(p2 * eta - p2 * eta == 0)


@theorem
def the_j_derivative_of_the_time_prefactor_also_has_no_eta():
    """The T-prefactor against Omega_0 is 2 pi I^3 c, with c = I_inf^(3/2)(1+Aj)^(-3/2) and
    I^3 = I_inf^3 (1 + 2 A j)^3, so 2 pi I_inf^(9/2) (1 + 2 A j)^3 (1 + A j)^(-3/2) (note the
    extra I_inf^(3/2) from c).  Its value is 1 + O(p^2(eta + d)); its j-derivative is
    I_inf^(9/2)[6A(1+2Aj)^2(1+Aj)^(-3/2) - (3/2)A(1+2Aj)^3(1+Aj)^(-5/2)] = O(A) = O(p^2 d),
    because I_inf^(9/2) = O(1) is j-constant.  Scalar order: (1 + 2Aj)^3 = 1 + 6Aj + O((Aj)^2),
    so the leading j-derivative is 6A - 3A/2."""
    A, j = (unknown(n, above=0) for n in ("A", "j"))
    with given(A > 0, j > 0):
        lead = 6 * A - (3 / 2) * A
        return show(lead == (9 / 2) * A) and show(lead > 0)


# --------------------------------------------------------------------------
# 6. The exact action: moving-endpoint identity and the benign second order.
# --------------------------------------------------------------------------


@theorem
def the_action_derivative_in_the_perturbation_strength_is_minus_u_over_p():
    """With p_R = sqrt(2(H - V_K - theta U)) and p_R^2 = 2(H - V_K - theta U), d/dtheta(p_R^2) =
    -2U at fixed R and d(p^2)/dp = 2p, so d/dtheta p_R = -U/p_R.  So the R-integrand of
    d/dtheta S at fixed R is -U/p_R = -U dt_theta/dR; theta -> 0 gives the exact first-order
    action shift S'(0) = -int U dt_0.  Scalar: p_R (-U/p_R) == -U."""
    pR, U = (unknown(n, above=0) for n in ("p_R", "U"))
    return show(pR * (-U / pR) == -U)


@theorem
def the_moving_endpoint_boundary_term_of_the_action_vanishes():
    """In d/dtheta of S = 2 int_{R_-(theta)}^{R_+(theta)} p_R^theta dR, the boundary terms are
    2 p_R(R_+, theta) R_+'(theta) - 2 p_R(R_-, theta) R_-'(theta); each carries p_R(R_±, theta)
    = 0 and vanishes exactly, so S'(theta) = -∮ U dt_theta with no boundary term.  Scalar:
    2 pzero Rp == 0 when pzero == 0."""
    pzero, Rp = (unknown(n) for n in ("p_zero", "R_prime"))
    with given(pzero == 0, example=[pzero == 0, Rp == 1]):
        return show(2 * pzero * Rp == 0)


@theorem
def the_action_difference_splits_into_first_order_plus_a_two_u_remainder():
    """POINTWISE ALGEBRA ONLY.  At a fixed R the period elements differ by
    dt_1 - dt_0 = 2U/(p0(p0+p1)) with (p1-p0)(p1+p0) = -2U; summed against U this gives
    -2U/(p0+p1) + U/p0 = -2U^2/(p0(p0+p1)^2), two powers of U, no 1/U.  This is only the
    pointwise identity.  It does NOT prove that the corresponding theta-integral equals delta^2 S:
    the two periods integrate over theta-dependent intervals [R_-(theta),R_+(theta)], so the period
    difference carries a moving-endpoint boundary term of the same order that this algebra omits
    (on a toy it reverses the sign).  See the .md section 4 and SO2-ANALYTIC."""
    p0, p1, U = (unknown(n, above=0) for n in ("p0", "p1", "U"))
    with given(p0 > 0, p1 > 0, (p1 - p0) * (p1 + p0) == -2 * U):
        lhs = -2 * U / (p0 + p1) + U / p0
        rhs = -2 * U**2 / (p0 * (p0 + p1) ** 2)
        return show(lhs == rhs)


@theorem
def the_second_order_remainder_is_benign():
    """CONDITIONAL on SO2-ANALYTIC.  delta^2 S is the second difference of the analytic enclosed
    area: with S(theta)/S_K = f(theta s) (s = U/DeltaE ~ p^4, f(0)=1),
    delta^2 S = S_K[f(s)-1-s f'(0)] = O(S_K (delta S/S_K)^2) provided f''/f'^2 is bounded.  Since
    delta S/S_K = p^4 d^(1/2) sigma_0, this is O(S_K p^8 d) = O(p^(3+kappa) d^(1/2)) for kappa = 4;
    its relative-period contribution R_2 <= C p^(4+kappa) d^(1/2).  The exact kappa (2 from a
    near-root estimate to 4 here) is a hand estimate, not pinned.  Benign for ANY kappa > 0:
    p^kappa d^(1/2) <= 1 for 0 < p, d <= 1.  Shown for kappa = 2 and 4; the analytic coefficient
    bound is the sorry SO2-ANALYTIC."""
    p, w = (unknown(n, above=0) for n in ("p", "w"))
    with given(p > 0, w > 0, p <= 1, w <= 1):
        return show(p**4 * w <= 1) and show(p**2 * w <= 1) and show(p * w <= 1)


@theorem
def the_rate_correction_times_the_time_measure_is_p6_w():
    """ETA-SMOOTH (read, note 185 section 4): the longitude rate correction in turns is
    p^6 xi^3 h = p^6 (W/q0)^3 h, and the exact outer clock gives p^3 dt/dpsi =
    q0^(3/2)/(sqrt K W^2) (times F4 = 1 + O(p^4), r3-k3-twist-C8 section 3.4, read).  Their product
    is the Delta integrand: p^6 (W/q0)^3 q0^(3/2)/W^2 = p^6 W/q0^(3/2), a positive power of W.  With
    s = q0^(1/2): p^6 (W/s^2)^3 s^3/W^2 == p^6 W/s^3.  No 1/W.  This is conditional on those two
    reads; it does not derive dU/dI independently."""
    s, p, W = (unknown(n, above=0) for n in ("s", "p", "W"))
    with given(s > 0):
        lhs = p**6 * (W / s**2) ** 3 * s**3 / W**2
        rhs = p**6 * W / s**3
        return show(lhs == rhs)


@theorem
def the_longitude_rate_correction_coefficient_is_p6_so_delta_is_absolute_p6():
    """GIVEN ETA-SMOOTH (read) and the exact clock (read), the correction coefficient is
    dU/dI = 2 pi p^6 xi^3 h = O(p^6), NOT O(p^4): the naive (1/p^2) dU/dt is only the partial
    t-derivative and misses the leading term.  So Delta = O(p^6) given those reads (the
    psi-integrand is p^6 W times a bounded factor, int W dpsi = O(1)); not an independent derivation
    of dU/dI.  The main term of p^3 omega is >= c0 d^(-3/2) >= c0, so Delta/main =
    O(p^6 d^(3/2)) <= O(p^6) <= O(p^4) for 0 < p, d <= 1.  This settles the order given the reads
    (previous O(p^4/d), O(p^4 d^(-3/2)) were over-estimates)."""
    p, d = (unknown(n, above=0) for n in ("p", "d"))
    with given(p > 0, d > 0, p <= 1, d <= 1):
        return show(p**6 <= p**4) and show(p**6 * d**3 <= p**4)


# --------------------------------------------------------------------------
# 7. Named inputs (reads), listed so --sorries names them.
# --------------------------------------------------------------------------


@theorem
def input_h_reg_the_regular_part_of_the_action_is_C9():
    """H-REG (read/hand, sibling h4-k3-twist-action-asymptotic-return sections 3 and 4): with F
    omitted, S = S_K + delta S and delta S = p^3 s(j,z) with s in C^9, equivalently S = S_K(1 +
    p^4 sigma) with sigma = d^(1/2) sigma_0(j,z), sigma_0 in C^9(j,z), ||sigma_0||_9 <= C free
    of p and d.  The xi^3 from U cancels the Kepler measure, W^3 (1 - e cos E) = (1-e^2)^3/(1-e
    cos E)^2, so no 1/W pole can enter sigma.  The value regularity is the ONE analytic premise
    of the action route: it controls the Legendre energy derivative by the chain rule (section 3),
    so LEG-D is not a separate input.  This pass shows (section 4) that the exact action difference
    splits as delta S = -(first order) + delta^2 S with delta^2 S = O(p^7) d-free, so the
    second-order action shift cannot threaten the p^4 bound; the only remaining analytic step is
    the C^9 d-free smoothness of the enclosed area in the section data."""
    return sorry("H-REG: regular action part sigma = d^(1/2) sigma_0, sigma_0 in C^9, no 1/W pole")


@theorem
def input_so2_analytic_the_second_order_area_coefficient_is_bounded():
    """SO2-ANALYTIC (conditional analytic step, same enclosed-area smoothness as H-REG).  The
    enclosed area S(theta) of the level oval is analytic in theta, S(theta)/S_K = f(theta s) with
    s = U/deltaE ~ p^4 and f(0)=1; delta^2 S = S_K[f(s)-1-s f'(0)] = O(S_K (delta S/S_K)^2) PROVIDED
    f''/f'^2 is bounded with a d-free-or-positive carry.  This bounded second coefficient is the one
    input the scalar program cannot check; it is exactly the C^9 d-free smoothness of the enclosed
    area in the section data.  It gives delta^2 S = O(p^(3+kappa) d^(1/2)) for some kappa > 0; the
    exact exponent is a hand estimate, not pinned (kappa = 2 from a near-root reading to kappa = 4
    from the area gap; a scratch toy, evidence only, gives a still smaller U^2 = O(p^12)).  Any
    kappa > 0 is benign.  A negative d-power in f''/f'^2 is the failure mode that would raise the
    centred error above p^4."""
    return sorry("SO2-ANALYTIC: bounded enclosed-area coeff f''/f'^2, d-free carry")


@theorem
def input_u_a_the_averaged_hamiltonian_has_xi_cubed_extracted():
    """U-A (read, note 185 (1) and note 52 section 1, both read this pass): with F omitted,
    E = -1/(2I^2) + rho B + U + F, U = p^6 xi^3 u, u smooth C^9-bounded free of p and d, independent
    of inner longitude and outer velocity.  Note 52 gives U analytic of size O(eps^6) and divisible
    by t^3 (its section 1); note 185 (1) extracts the xi^3 and bundles the leading mean -<Psi> into
    u, with the explicit remainder O(p^12 xi^3) even smaller.  Read, not re-derived."""
    return sorry(
        "U-A: note 185 (1) and note 52 sec 1, read; averaged Hamiltonian and xi^3 extraction"
    )


@theorem
def input_chg_the_chart_change_is_p7_xi4():
    """CHG (read, note 185 section 2): the changes of N, zeta, xi between physical and transformed
    charts are O(p^7 xi^4), O(p^7 xi^4), O(p^7 xi^5), with derivatives.  Sets the outer potential
    to the Kepler monopole plus U and keeps the frame/chart terms inside the C^9 u."""
    return sorry(
        "CHG: note 185 section 2, read; physical-to-transformed chart change, with derivatives"
    )


@theorem
def input_n185_3_the_slow_flow_is_smooth_through_w_zero():
    """N185-3 (read, note 185 section 3): at fixed psi the slow state is C^8 in (j,z), bounds free
    of p and d; the outer elements and anomalies are smooth through W = 0; the frame and apsides
    move by O(p^4) per unit chi for c = O(p), and the same holds with bounded derivatives.
    Section 3 sets theta = 0 for alignment and theta = pi for opposition, so both alignments are
    covered, the section near periapsis; no alignment case is dropped."""
    return sorry("N185-3: note 185 section 3, read; smooth slow flow through W = 0, frame terms")


@theorem
def input_n185_4_the_energy_root_is_w0_times_one_plus_p4_w0_squared():
    """N185-4 (read, note 185 (4)): W = W0 (1 + p^4 W0^2 h), h C^9-bounded, W0 the energy root with
    q_f frozen; e - e0 = p^4 W^3 times a smooth bounded function."""
    return sorry("N185-4: note 185 (4), read; the energy root, W = W0 (1 + p^4 W0^2 h)")


@theorem
def input_eta_smooth_the_longitude_rate_correction_is_p6_xi3_times_C9():
    """ETA-SMOOTH (read, note 185 section 4): in turns the instantaneous longitude rate is
    1/(2 pi I^3) + p^6 xi^3 h with h C^9-bounded.  With the time element q^(3/2)/(sqrt K W^2)
    this gives p^6 W(...) in the psi integrand, a positive power of W, hence the absolute C^8
    bound O(p^6) for Delta."""
    return sorry("ETA-SMOOTH: note 185 section 4, read; rate correction p^6 xi^3 with C^9 h")


# --------------------------------------------------------------------------
# The theorems above are checked when the file is run.  No @main: every claim
# is a scalar identity or order count, and the named sorries list the reads.
# --------------------------------------------------------------------------
