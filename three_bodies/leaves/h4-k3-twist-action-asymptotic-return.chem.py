"""Scalar checks for lemma h4-k3-twist-action-asymptotic-return (see the .md proof).

The route: a two-point action S for the averaged outer Hamiltonian, with the singular
Kepler action S_K factored exactly, S = S_K + p^4 S_1 (scaled so S_K = O(1)).  The return
time T and the longitude increment omega come from the first variation and the Legendre
transform of S, so the C^8 twist bound becomes a bound on the scalar S_1 (no differentiation
of the long-period orbit integral, no 1/W pole).

Joins by reading (named sorries): U-A, CHG, N185-3, N185-4.  Textbook by hand (not looked
up): smooth dependence of an integral on its parameters; the implicit function theorem; the
Kepler eccentric-anomaly integral; Faa di Bruno.

This program proves scalar algebra and order counts only.  It proves no dynamics.  No floats.
"""

from chemlean import *

# --------------------------------------------------------------------------
# 1. The exact Kepler action is the main term.
# --------------------------------------------------------------------------


@theorem
def the_outer_kepler_period_is_the_main_term():
    """Outer radial action I_r = -H + K/sqrt(-2B) for binding B; dI_r/dB = K(-2B)^(-3/2);
    period T = 2 pi dI_r/dB = (2 pi K/p^3) (rho/(2D))^(3/2) once B = -p^2 D/rho (U dropped).
    Cubed and without the 2 pi: K^2 / f^3 == (K/p^3)^2 (rho/(2D))^3 with f = -2B = 2 p^2 D/rho."""
    K, D, rho, p = (unknown(n, above=0) for n in ("K", "D", "rho", "p"))
    f = 2 * p**2 * D / rho
    return show(K**2 / f**3 == (K / p**3) ** 2 * (rho / (2 * D)) ** 3)


@theorem
def the_correction_to_the_period_is_p4_relative():
    """T = 2 pi dS/dB, S = S_K + p^4 S_1, so T - T_K = 2 pi p^4 dS_1/dB.  Relative error
    (T - T_K)/T_K = p^4 (dS_1/dB)/(dS_K/dB).  If |dS_1/dB| <= C |dS_K/dB| (C^9 bound of S_1
    against the C^9 bound of S_K) then |(T - T_K)/T_K| <= C p^4."""
    dsK, ds1, p4, c = (unknown(n) for n in ("dsK", "ds1", "p4", "C"))
    with given(dsK > 0, p4 >= 0, ds1 <= c * dsK, ds1 >= -c * dsK):
        rel = p4 * ds1 / dsK
        return show(rel <= c * p4) and show(rel >= -c * p4) and show(p4 >= 0)


@theorem
def the_inner_action_cube_cancels_between_time_and_turns():
    """T = 2 pi I^3 omega (rate correction below).  If p^3 omega = (K/I^3) M then p^3 T = 2 pi K M:
    the I^3 cancels, so the period main term carries no inner action and no q."""
    I, K, M = (unknown(n, above=0) for n in ("I", "K", "M"))
    return show(I**3 * (K / I**3) * M == K * M)


# --------------------------------------------------------------------------
# 2. Regularity: the W^3 factor cancels the Kepler measure, so S_1 has no 1/W pole.
# --------------------------------------------------------------------------


@theorem
def the_w_cubed_perturbation_times_the_kepler_measure_is_regular():
    """W = (1-e^2)/(1-e cos E).  Time element dt = (1-e cos E) dE/n, so the perturbation
    W^3 in the action integrand carries (1-e^2)^3/(1-e cos E)^2: the numerator power 3 cancels
    one power of the denominator, leaving no 1/W.  Exact for W = (1-e^2)/(1-e u)."""
    e, u = (unknown(n) for n in ("e", "u"))
    with given(1 - e * u > 0):
        W = (1 - e**2) / (1 - e * u)
        return show(W**3 * (1 - e * u) == (1 - e**2) ** 3 / (1 - e * u) ** 2)


@theorem
def the_rate_correction_contributes_an_absolute_p6_not_a_w_inverse():
    """Longitude-rate correction p^6 xi^3 h, xi = W/q, times the time integrand q^(3/2)/(sqrt K W^2):
    absolute p^6 W q^(-3/2)/sqrt K, a positive power of W.  Squared: p^12 W^2/(q^3 K)."""
    q, k, p, w = (unknown(n, above=0) for n in ("q", "K", "p", "W"))
    return show((p**6 * (w / q) ** 3) ** 2 * q**3 / (k * w**4) == p**12 * w**2 / (q**3 * k))


@theorem
def the_absolute_p6_is_below_p4_relative_to_the_period():
    """The longitude correction is absolute C p^6; the period main term is at least c d^(-3/2) >= c.
    Relative size p^6/c <= p^4 for 0 < p <= 1.  (Used for p^3 omega = (K/I^3)(rho/(2D))^(3/2)(1+O(p^4)).)"""
    p = unknown("p", above=0)
    with given(p <= 1):
        return show(p**6 <= p**4)


# --------------------------------------------------------------------------
# 3. The two error types against Omega_0(t): p^2(d+eta) value, p^2 d differentiated.
# --------------------------------------------------------------------------


@theorem
def the_prefactor_scalar_is_one_plus_p2_d_plus_eta_but_its_j_derivative_has_no_eta():
    """P(D(t)) = c(t) Omega_0(t) with c = Iinf^(3/2) (1 + A j)^(-3/2), A = p^2 d/(2 Iinf),
    Iinf = 1 + O(eta p^2).  Value: c = 1 + O(p^2(eta + d)) (Iinf^(3/2) - 1 and the A j term).
    j-log-derivative: -(3/2) A/(1 + A j), at most (3/2) A = (3/4) p^2 d/Iinf, with no eta
    term, since Iinf^(3/2) is constant in j."""
    A, j = (unknown(n, above=0) for n in ("A", "j"))
    logder = (3 / 2) * A / (1 + A * j)
    return show(logder <= (3 / 2) * A) and show(logder > 0)


@theorem
def the_value_error_and_the_differentiated_error_have_different_d_powers():
    """Value error scale p^2 (eta + d); differentiated (d/dj) error scale p^2 d.  Shown as:
    p^2 (eta + d) >= p^2 d for eta >= 0, and the eta part p^2 eta has zero j-derivative."""
    eta, p2, d = (unknown(n, above=0) for n in ("eta", "p2", "d"))
    return show(p2 * (eta + d) >= p2 * d) and show(p2 * eta - p2 * eta == 0)


# --------------------------------------------------------------------------
# 4. Named inputs (reads), listed so --sorries names them.
# --------------------------------------------------------------------------


@theorem
def input_u_a_the_averaged_hamiltonian_has_xi_cubed_extracted():
    """U-A (read, note 185 (1) and note 52): with F omitted, E = -1/(2 I^2) + rho B + U + F,
    U = -<Psi> + O(p^12 xi^3) = p^6 xi^3 u with u smooth, C^9-bounded free of p and d, through xi = 0,
    with no inner longitude and no outer velocity.  This is the averaged Hamiltonian the HJ route uses."""
    return sorry("U-A: note 185 (1) / note 52, read; the averaged Hamiltonian and its xi^3 extraction")


@theorem
def input_chg_the_chart_change_is_p7_xi4():
    """CHG (read, note 185 section 2): the changes of N, zeta, xi between the physical and transformed
    charts are O(p^7 xi^4), O(p^7 xi^4), O(p^7 xi^5), with derivatives.  Sets the outer potential to the
    Kepler monopole plus the perturbation U."""
    return sorry("CHG: note 185 section 2, read; physical-to-transformed chart change, with derivatives")


@theorem
def input_n185_3_the_slow_flow_is_smooth_through_w_zero():
    """N185-3 (read, note 185 section 3): at fixed psi the slow state is C^8 in the section data (j, z),
    with bounds free of p and d; the outer elements and the anomalies are smooth through W = 0."""
    return sorry("N185-3: note 185 section 3, read; smooth slow flow through W = 0")


@theorem
def input_n185_4_the_energy_root_is_w0_times_one_plus_p4_w0_squared():
    """N185-4 (read, note 185 (4)): W = W0 (1 + p^4 W0^2 h), h C^9-bounded, W0 the energy root with
    q_f frozen.  Gives the section energy root used to evaluate S_K."""
    return sorry("N185-4: note 185 (4), read; the energy root, W = W0 (1 + p^4 W0^2 h)")


# --------------------------------------------------------------------------
# 5. The Kepler mean of W^(-2): the exact (1-e^2)^(-3/2), cross-checked against h63.
# --------------------------------------------------------------------------


@theorem
def the_kepler_mean_of_w_inverse_squared_is_one_minus_e_squared_to_the_minus_three_halves():
    """Mean over one turn of W_f^(-2) is (1-e_f^2)^(-3/2) (h63 section 2, hand-derived there; the Kepler
    period).  Cross-check: the identity (1-e^2)/W^2 = 1/W - e (y/W)' integrates to mean(1/W) = (1-e^2)^(-1/2),
    so mean(1/W^2) = mean(1/W)/(1-e^2) = (1-e^2)^(-3/2).  Shown as the last algebraic step."""
    m1, m2, e2 = (unknown(n, above=0) for n in ("m1", "m2", "e2"))
    with given(1 - e2 > 0, m2 * (1 - e2) == m1, m1 * m1 * (1 - e2) == 1):
        return show(m2 * m2 * (1 - e2) ** 3 == 1)


# --------------------------------------------------------------------------
# Theorems above are checked when the file is run.  There is no @main: every
# claim here is a scalar identity or order count, and the named sorries list
# the read inputs.
# --------------------------------------------------------------------------
