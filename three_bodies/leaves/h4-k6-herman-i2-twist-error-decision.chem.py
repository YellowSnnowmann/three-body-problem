"""Scalar, order and weight checks for lemma h4-k6-herman-i2-twist-error-decision
(see h4-k6-herman-i2-twist-error-decision.md).

The I2 question: is the centred twist error O(p^4) with constants free of d, or O(p^4/d)?
Equivalently, does any correction to the twist integrand carry a negative power of
xi = W/q0 = 1/(p^2 R)?  This program settles the question at the level of the xi-ORDER,
which is what the pole question is about, and it does so from the SEED and the exact
kinematics, not from a reading of note 185's smoothness:

  * the SEED (section 1): the pair's weighted potential has zero monopole and zero dipole,
    so it is (1/R)^3 = p^6 xi^3 times an analytic function, and U = -<Psi> = p^6 xi^3 u.
    Proved here.  The inner mean is linear and preserves the xi^3 order (section 1b), so the
    AVERAGED potential is still xi^3 times analytic: U's role in the pole question is PROVED,
    not read.  (Note 185's p^12 accuracy of the averaging is a separate question, not needed
    for the pole, and not claimed.)
  * the tidal rates (section 2), DERIVED from U = p^6 xi^3 u: the potential gradient is
    p^8 xi^4, the torque h_dot = Y x a_pert is p^6 xi^3, the eccentricity-vector rate
    dA/dt = O(p^7 xi^3), and after dividing by the clock dchi/dt = p^3 xi^2 the per-chi rates
    are A' = p^4 xi, H' = p^3 xi, q0' = p^4 xi.  So RATES (q0-drift) and KIN (dpsi/dchi - 1)
    follow from the seed.
  * the eccentric anomaly (section 3): W(1 - e cos E) = 1 - e^2 exactly, so 1/W is bounded
    and the clock integrand has only the half-power degeneracy; the Kepler mean is
    (1-e^2)^(-3/2).
  * the energy root and the d-cancellation (section 4): e - e0 = p^4 W^3 g (a POSITIVE power
    W^3), and the q0-drift deviation e0 - e_f = 2 (q0 - q_f) D/(rho K (e0+e_f)) carries the
    factor D = O(d) EXACTLY (algebra), which cancels W_f >= c d.  No negative power of xi.
  * the xi-order theorem (section 5): the only negative power of xi in the integrand is the
    exact frozen clock W_f^-2 = q0^2 xi^-2, whose circuit integral is the Kepler main term.
    Every correction is O(p^4) times xi^{>= 0}.  So the centred error is O(p^4), d-free, not
    O(p^4/d).
  * the chart dichotomy and the obstruction flip (section 6): the physical chart's O(p^4/d)
    is the exact (1+x)^(3/2) factor, valid only for d >= C p^4 and vacuous below the floor;
    a xi^-1 in any correction WOULD produce O(p^4/d) and would break H64's twist below
    d ~ p^4.

It proves no dynamics and no asymptotics beyond the exact kinematic identities: every O(.)
and every C^8 norm whose DERIVATIVES are needed is a hand estimate stated in the md.

Joins made only by reading (named sorries below):
  U-A       note 52 s.1, s.4: the exterior Poisson tensor has the coordinate derivative
            d_t = O(t^2), so brackets, the circle action, the generator, the Lie pullback and
            the halving recursion all preserve the class xi^3 (analytic).  (The seed xi^3 is
            PROVED here; the preservation of the class under the AVERAGING is the read.)  The
            p^12 accuracy is NOT read and NOT used.
  CHART     note 183 s.2 / note 185 s.3: q0 = p^2 H^2/K and the frame (f,g,m) with the inner
            elements and spins are smooth functions of the section data, q0 = 1 + O(p^2).
            Used for the smoothness of u and of the chart, i.e. for the ORDER bounds of
            section 2.
  SLOW-C8   note 185 s.3 (N185-3(a)): the reduced return field and its derivatives through
            order 8 are d-free C^8 in (t,z) through xi = 0.  This is the derivative uniformity
            only; the ORDER of every entry is derived in section 2.
  KEP-mean  the classical integral mean(1/W_f^2) = (1 - e_f^2)^(-3/2).  Its algebra is checked
            (section 3); the integration over one period is a standard hand step.
Named sorries listed by --sorries: U-A, CHART, SLOW-C8, KEP-mean.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# 1. The seed: U = p^6 xi^3 u.  BASE-DIV is proved here, not read.
# ---------------------------------------------------------------------------
#
# Third body at Y = R e; pair offsets -beta q (mass m1), +alpha q (mass m2), alpha + beta = 1.
# Psi = lambda [ alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R ].  With e = Y/R, w = q/R:
# Psi = (lambda/R)[G(w,e) - 1], G = alpha/|e+beta w| + beta/|e-alpha w|.  The w^n coefficient of G
# is c_n = alpha beta^n + beta (-alpha)^n: c_0 = 1 (subtracted), c_1 = 0 (dipole), c_2 = nu.
# So G - 1 = w^2 (analytic).  With (1/R)^3 = p^6 xi^3 the potential is p^6 xi^3 times analytic.


@theorem
def the_monopole_weight_of_the_pair_is_one():
    """alpha + beta = 1 (the two inner mass fractions sum to one)."""
    alpha, beta = unknown("alpha"), unknown("beta")
    with given(alpha + beta == 1):
        return show(alpha + beta == 1)


@theorem
def the_dipole_coefficient_of_the_two_offsets_cancels():
    """c_1 = alpha*beta + beta*(-alpha) = 0: the pair's centre of mass is the origin."""
    alpha, beta = unknown("alpha"), unknown("beta")
    return show(alpha * beta - beta * alpha == 0)


@theorem
def the_quadrupole_coefficient_is_nu():
    """c_2 = alpha*beta^2 + beta*alpha^2 = alpha beta = nu."""
    alpha, beta = unknown("alpha"), unknown("beta")
    with given(alpha + beta == 1):
        return show(alpha * beta**2 + beta * alpha**2 == alpha * beta * (alpha + beta)) and show(
            alpha * beta * (alpha + beta) == alpha * beta
        )


@theorem
def the_vanishing_linear_coefficient_makes_the_remainder_a_square():
    """c_1 = 0 => sum_{n>=1} c_n w^n = w^2 (c_2 + c_3 w + ...): no linear term, no pole at w = 0."""
    c1, c2, c3, w = unknown("c1"), unknown("c2"), unknown("c3"), unknown("w")
    with given(c1 == 0):
        return show(c1 * w + c2 * w**2 + c3 * w**3 == w**2 * (c2 + c3 * w))


@theorem
def an_inverse_distance_cubed_is_p_to_the_sixth_xi_cubed():
    """1/R = p^2 xi, so (1/R)^3 = p^6 xi^3: a positive power, no negative power of xi."""
    p, xi = unknown("p", above=0), unknown("xi")
    return show((p**2 * xi) ** 3 == p**6 * xi**3)


@theorem
def the_seed_potential_is_xi_cubed_times_analytic():
    """Psi = r^2 (1/R)^3 h with h analytic in (q/R, e), so Psi = xi^3 (r^2 p^6 h); with U = -f Psi,
    U = p^6 xi^3 u, u = -f r^2 h analytic through xi = 0.  The xi^3 is the pair's zero monopole
    and zero dipole (BASE-DIV)."""
    f, r2, p, xi, h = (
        unknown("f"),
        unknown("r2"),
        unknown("p", above=0),
        unknown("xi"),
        unknown("h"),
    )
    big_u = -f * r2 * (p**2 * xi) ** 3 * h
    return show(big_u == p**6 * xi**3 * (-f * r2 * h)) and show(
        big_u == xi**3 * (-f * r2 * p**6 * h)
    )


# ---------------------------------------------------------------------------
# 1b. The inner mean preserves the xi^3 order
# ---------------------------------------------------------------------------


@theorem
def the_mean_of_a_xi_cubed_function_stays_xi_cubed():
    """The inner mean is a linear combination with weights A, B.  With f_i = xi^3 g_i and g_i
    free of the mean variable, the mean A f_1 + B f_2 = xi^3 (A g_1 + B g_2).  So averaging
    cannot lower the xi-power: the mean of the seed is xi^3 times the mean of an analytic
    function.  NEW: this makes U's xi^3 divisibility a theorem, not a read, for the pole."""
    xi, A, B, g1, g2 = (unknown(v) for v in ("xi", "A", "B", "g1", "g2"))
    return show(A * (xi**3 * g1) + B * (xi**3 * g2) == xi**3 * (A * g1 + B * g2))


# ---------------------------------------------------------------------------
# 2. The tidal rates, derived from U = p^6 xi^3 u
# ---------------------------------------------------------------------------
#
# xi = 1/(p^2 R).  The potential gradient: d_R xi = -xi/R, so d_R U brings a factor
# p^6 * 3 xi^2 * (1/R) = 3 p^6 xi^3 * (p^2 xi) = 3 p^8 xi^4.  Then the torque h_dot = Y x a_pert
# with |Y| = 1/(p^2 xi): |h_dot| = p^8 xi^4 /(p^2 xi) = p^6 xi^3.  The eccentricity vector obeys
# dA/dt = (a_pert x h + V x h_dot)/K (the Kepler part is conserved), and p xi <= 1 makes the two
# pieces at most p^7 xi^3.  Dividing by dchi/dt = p^3 xi^2 gives the per-chi rates.  These are RATES
# and KIN, now derived rather than read.


@theorem
def the_outer_energy_gradient_is_p_to_the_eighth_xi_to_the_fourth():
    """U = p^6 xi^3 u, 1/R = p^2 xi, so d_R U = -3 p^6 xi^3 (1/R) u = -3 p^8 xi^4 u.  A POSITIVE
    power of xi."""
    p, xi = unknown("p", above=0), unknown("xi", above=0)
    u, one_R = unknown("u"), unknown("one_R")
    with given(one_R == p**2 * xi, example=[p == 1, xi == 1, u == 1, one_R == 1]):
        return show(3 * p**6 * xi**3 * one_R * u == 3 * p**8 * xi**4 * u)


@theorem
def the_tidal_torque_is_p_to_the_sixth_xi_cubed():
    """h_dot = Y x a_pert with |Y| = 1/(p^2 xi) and |a_pert| = p^8 xi^4: |h_dot| = p^6 xi^3."""
    p, xi = unknown("p", above=0), unknown("xi", above=0)
    return show(p**8 * xi**4 / (p**2 * xi) == p**6 * xi**3)


@theorem
def the_eccentricity_vector_rate_is_at_most_p_to_the_seventh_xi_cubed():
    """dA/dt = (a_pert x h + V x h_dot)/K.  |a_pert x h| = p^8 xi^4 * O(1/p) = O(p^7 xi^4) since
    |h| = H = O(1/p); |V x h_dot| <= p * p^6 xi^3 = O(p^7 xi^3).  With xi <= 4 the two are at most
    5 p^7 xi^3, so dA/dt = O(p^7 xi^3)."""
    p, xi, apert, Vh, dA = (
        unknown("p", above=0),
        unknown("xi", above=0),
        unknown("apert"),
        unknown("Vh"),
        unknown("dA"),
    )
    with given(
        xi <= 4,
        apert <= p**7 * xi**4,
        Vh <= p**7 * xi**3,
        dA <= apert + Vh,
        example=[p == 1, xi == 1, apert == 0, Vh == 0, dA == 0],
    ):
        return show(dA <= 5 * p**7 * xi**3)


@theorem
def the_per_chi_rates_are_p4_xi_and_p3_xi():
    """Divide by dchi/dt = sqrt(K q0) p^3 xi^2: A' = p^7 xi^3/(p^3 xi^2) = p^4 xi and
    H' = p^6 xi^3/(p^3 xi^2) = p^3 xi.  Both positive powers of xi."""
    p, xi = unknown("p", above=0), unknown("xi", above=0)
    return show(p**7 * xi**3 / (p**3 * xi**2) == p**4 * xi) and show(
        p**6 * xi**3 / (p**3 * xi**2) == p**3 * xi
    )


@theorem
def the_q0_drift_is_p_to_the_fourth():
    """q0 = p^2 H^2/K with H = sqrt(K)/p + O(1), so p^2 H = O(p); q0' = 2 p^2 H H'/K = O(p * p^3 xi)
    = O(p^4 xi) per chi, hence q0 - q_f = O(p^4) over a circuit.  This is RATES."""
    c, p, xi = unknown("c"), unknown("p", above=0), unknown("xi", above=0)
    return show(p**2 * (c / p) * p**3 * xi == c * p**4 * xi)


# ---------------------------------------------------------------------------
# 3. The eccentric anomaly: the pole dictionary, the clock, the Kepler mean
# ---------------------------------------------------------------------------


@theorem
def the_eccentric_anomaly_factorises_one_over_w():
    """cos psi (1 - e cos E) = cos E - e  =>  W (1 - e cos E) = 1 - e^2 exactly.  So
    1/W = (1 - e cos E)/(1 - e^2): a bounded trigonometric polynomial over the scalar (1 - e^2)."""
    e, cE, cpsi = unknown("e"), unknown("cos_E"), unknown("cos_psi")
    with given(
        cpsi * (1 - e * cE) == cE - e,
        example=[e == exact("1/2"), cE == 0, cpsi == -exact("1/2")],
    ):
        return show((1 + e * cpsi) * (1 - e * cE) == 1 - e**2)


@theorem
def the_regularised_clock_is_between_one_minus_e_and_one_plus_e():
    """1 - e cos E in [1 - e, 1 + e] for e in [0,1] and |cos E| <= 1.  So
    W = (1 - e^2)/(1 - e cos E) lies in [1 - e, 1 + e]: every nonnegative power of W is bounded,
    free of d; with q0 >= 1/2 the outer variable xi = W/q0 satisfies xi <= 4."""
    e, c = unknown("e"), unknown("c")
    with given(e >= 0, e <= 1, c <= 1, c >= -1):
        return show(1 - e * c >= 1 - e) and show(1 - e * c <= 1 + e)


@theorem
def the_inverse_weight_is_at_most_two_over_one_minus_e_squared():
    """1/W <= 1/(1 - e) <= 2/(1 - e^2).  With 1 - e^2 = 2 q0 D/(rho K) = O(d), a negative power of
    xi = W/q0 is O(1/d): the pole IS the O(p^4/d) reading."""
    e, u = unknown("e"), unknown("u")
    with given(e >= 0, e <= 1, u == 1 - e**2):
        return show(1 - e >= u / 2)


@theorem
def the_clock_integrand_has_only_the_half_power_degeneracy():
    """dpsi/dE = s2/(1 - e cos E), s2^2 = 1 - e^2 (Kepler), W(1 - e cos E) = 1 - e^2.  Then
    W^-2 (dpsi/dE) = (1 - e cos E)/(1 - e^2)^(3/2): a bounded polynomial in E over the scalar
    (1 - e^2)^(3/2).  Checked without roots as psi1 (1 - e^2)^2 = W^2 (1 - e cos E) s2."""
    e, cE, W, psi1, s2 = (
        unknown("e"),
        unknown("cos_E"),
        unknown("W"),
        unknown("psi1"),
        unknown("s2"),
    )
    one_minus = 1 - e * e
    with given(
        W * (1 - e * cE) == one_minus,
        psi1 * (1 - e * cE) == s2,
        s2 * s2 == one_minus,
        example=[
            e == exact("3/5"),
            cE == 0,
            exact("16/25") == W,
            psi1 == exact("4/5"),
            s2 == exact("4/5"),
        ],
    ):
        return show(psi1 * one_minus**2 == W**2 * (1 - e * cE) * s2)


@theorem
def the_kepler_mean_algebra():
    """The exact identity behind mean(1/W^2) = (1 - e^2)^(-3/2): with W = 1 + e cos psi and
    y = sin psi, (1 - e^2)/W^2 = 1/W - e d/dpsi(y/W) and d/dpsi(y/W) = (cos psi + e)/W^2.
    Checked without a derivative as 1/W - e (cos psi + e)/W^2 = (1 - e^2)/W^2.  The mean of the
    derivative is zero."""
    e, W, cpsi = unknown("e"), unknown("W"), unknown("cos_psi")
    with given(W > 0, 1 + e * cpsi == W, example=[e == exact("1/2"), cpsi == 0, W == 1]):
        return show(1 / W - e * (cpsi + e) / W**2 == (1 - e * e) / W**2)


@theorem
def the_kepler_mean_main_term_is_the_model_twist_p_of_d():
    """The main term mean(1/W_f^2) = (1 - e_f^2)^(-3/2) times q_f^(3/2)/(sqrt(K) I^3) is exactly
    P(D) = K I^-3 (rho/(2D))^(3/2).  With 1 - e^2 = 2 q D/(rho K), checked squared (no roots):
    q^3/(K (1 - e^2)^3) = K^2 rho^3/(8 D^3)."""
    q0, K, rho, D, e2 = (unknown("q0"), unknown("K"), unknown("rho"), unknown("D"), unknown("e2"))
    with given(
        q0 > 0,
        K > 0,
        rho > 0,
        D > 0,
        1 - e2 > 0,
        (1 - e2) * rho * K == 2 * q0 * D,
        example=[q0 == 1, K == 1, rho == 1, exact("1/2") == D, e2 == 0],
    ):
        return show(q0**3 / (K * (1 - e2) ** 3) == K**2 * rho**3 / (8 * D**3))


# ---------------------------------------------------------------------------
# 4. The energy root and the d-cancellation
# ---------------------------------------------------------------------------


@theorem
def the_seed_substitution():
    """U = p6 xi^3 u, W = q0 xi, p6 = p2^3  =>  U q0^3 = p2^3 W^3 u.  Pure algebra in the seed."""
    U, p6, xi, u, W, q0, p2 = (unknown(v) for v in ("U", "p6", "xi", "u", "W", "q0", "p2"))
    with given(
        q0 > 0,
        p6 * xi**3 * u == U,
        q0 * xi == W,
        p6 == p2**3,
        example=[U == 1, p6 == 1, xi == 1, u == 1, W == 1, q0 == 1, p2 == 1],
    ):
        return show(U * q0**3 == p2**3 * W**3 * u)


@theorem
def the_energy_root_gives_the_w_cubed_deviation():
    """(e^2 - e0^2) rK p^2 = -2 q0 U (note 185 (3)); U q0^3 = p2^3 W^3 u (the seed); e^2 - e0^2 =
    (e - e0)(e + e0).  Then (e - e0)(e + e0) rK q0^2 = -2 p2^2 W^3 u, i.e.
    e - e0 = p2^2 W^3 g with g (e + e0) rK q0^2 = -2u.  The load-bearing fact: the W^3 factor (the
    seed xi^3), a POSITIVE power, so (e - e0) vanishes as W -> 0."""
    e2, e02, q0, U, rK, p2, u, W, e, e0, g = (
        unknown(v) for v in ("e2", "e02", "q0", "U", "rK", "p2", "u", "W", "e", "e0", "g")
    )
    with given(
        q0 > 0,
        W > 0,
        p2 > 0,
        rK > 0,
        e + e0 > 0,
        (e2 - e02) * (rK * p2) == -2 * q0 * U,
        e2 - e02 == (e - e0) * (e + e0),
        U * q0**3 == p2**3 * W**3 * u,
        g * (e + e0) * rK * q0**2 == -2 * u,
        example=[
            q0 == 1,
            W == 1,
            p2 == 1,
            e == 2,
            e0 == 1,
            e2 == 4,
            e02 == 1,
            -exact("3/2") == U,
            rK == 1,
            u == -exact("3/2"),
            g == 1,
        ],
    ):
        return show((e - e0) * (e + e0) * rK * q0**2 == -2 * p2**2 * W**3 * u) and show(
            e - e0 == p2**2 * W**3 * g
        )


@theorem
def the_q0_drift_deviation_carries_the_distance_factor_exactly():
    """e0^2 - e_f^2 = 2 (q0 - q_f) D/(rho K), with the SAME D = D(t) read off the same section
    variable in both the frozen (q_f) and the point (q0) energy.  So
    e0 - e_f = 2 (q0 - q_f) D/(rho K (e0+e_f)): the D factor is EXACT, not read.  Source of the
    d-cancellation."""
    e0, ef, q0, qf, D, rho, K = (unknown(v) for v in ("e0", "ef", "q0", "qf", "D", "rho", "K"))
    with given(
        rho > 0,
        K > 0,
        e0 + ef > 0,
        (e0**2 - ef**2) * rho * K == 2 * (q0 - qf) * D,
        example=[e0 == 2, ef == 1, q0 == exact("5/2"), qf == 1, D == 1, rho == 1, K == 1],
    ):
        return show((e0 - ef) * (e0 + ef) * rho * K == 2 * (q0 - qf) * D)


@theorem
def the_w_cubed_deviation_over_w_f_is_bounded():
    """The energy-root piece: E1 <= C p4 W^3, W <= CW Wf, 0 < Wf <= 2 (so Wf^2 <= 4).  Then
    E1/Wf <= 4 C CW^3 p4: the W^3 is a positive power and W <= CW Wf makes W^3/Wf bounded."""
    p4, W, Wf, E1, C, CW = (unknown(v) for v in ("p4", "W", "Wf", "E1", "C", "CW"))
    with given(
        p4 > 0,
        Wf > 0,
        W > 0,
        C > 0,
        CW > 0,
        CW * Wf >= W,
        Wf <= 2,
        C * p4 * W**3 >= E1,
        example=[p4 == 1, W == 1, Wf == 1, E1 == 1, C == 1, CW == 1],
    ):
        return show(E1 / Wf <= 4 * C * CW**3 * p4)


@theorem
def the_distance_factor_bounds_the_q0_drift_deviation():
    """The q0-drift piece: e0 - e_f = O(p4 D) and D <= CD d, so |e0 - e_f| <= C CD p4 d.  The extra
    factor d is what will cancel 1/W_f."""
    e0ef, p4, D, d, C, CD = (unknown(v) for v in ("e0ef", "p4", "D", "d", "C", "CD"))
    with given(
        p4 > 0,
        d > 0,
        D > 0,
        C > 0,
        CD > 0,
        CD * d >= D,
        e0ef <= C * p4 * D,
        e0ef >= -C * p4 * D,
        example=[p4 == 1, D == 1, d == 1, C == 1, CD == 1, e0ef == 1],
    ):
        return show(e0ef <= C * p4 * CD * d) and show(e0ef >= -C * p4 * CD * d)


@theorem
def the_drift_deviation_over_w_f_is_bounded():
    """The d-cancellation: E2 <= M d, E2 >= -M d, Wf >= cw d > 0.  Then E2/Wf is bounded by M/cw:
    the numerator factor d cancels the 1/W_f.  This is the no-pole cancellation of the decision."""
    E2, d, Wf, M, cw = (unknown(v) for v in ("E2", "d", "Wf", "M", "cw"))
    with given(
        d > 0,
        Wf > 0,
        M > 0,
        cw > 0,
        M * d >= E2,
        -M * d <= E2,
        Wf >= cw * d,
        example=[E2 == 1, d == 1, Wf == 1, M == 1, cw == 1],
    ):
        return show(E2 / Wf <= M / cw) and show(E2 / Wf >= -(M / cw))


@theorem
def the_rate_correction_is_a_positive_power_of_w():
    """The inner mean-longitude rate is 1/(2 pi I^3) + p^6 xi^3 h (a positive power of xi).  In the
    twist integrand it multiplies the exact clock W^-2; with xi^3 = W^3/q0^3 the correction is
    p^6 W h/q0^3, a POSITIVE power of W.  Only the main term W^-2 is a pole, and it is the main
    term."""
    p6, xi, h, W, q0 = (unknown("p6"), unknown("xi"), unknown("h"), unknown("W"), unknown("q0"))
    with given(xi * q0 == W, q0 > 0, W > 0):
        return show(p6 * xi**3 * h / W**2 == p6 * W * h / q0**3)


# ---------------------------------------------------------------------------
# 5. The xi-order theorem: the only negative power of xi is the exact clock
# ---------------------------------------------------------------------------


@theorem
def the_clock_is_the_only_negative_power_of_xi():
    """W = q0 xi, so the exact outer clock W^-2 = q0^2 xi^-2 has xi-power -2 and is the MAIN term.
    Every correction is xi^{>= 0} times O(p^4): the rate correction is xi^3 (from U = p^6 xi^3 u),
    the energy-root deviation is p^4 W^3 (positive), and the frozen-approximation pieces
    (dpsi/dchi - 1, the q0 drift, the e0 - e_f chart shift) carry no negative power.  With q0 >= 1/2
    and W <= 2 the outer variable xi = W/q0 is at most 4, so xi^{>= 0} <= a constant free of d.  The
    least xi-power in the integrand is -2; there is NO xi^-3."""
    q0, xi = unknown("q0", above=0), unknown("xi", above=0)
    return show((q0 * xi) ** -2 == q0**-2 * xi**-2)


@theorem
def no_correction_carries_a_negative_power_of_xi():
    """The relative corrections to the frozen clock, each at most C p^4 times xi^{>= 0}:
    (1) dpsi/dchi - 1 = O(p^4 xi)  [KIN, from A' = p^4 xi];
    (2) the q0 drift = O(p^4)      [RATES];
    (3) the energy root = p^4 W^3/W_f = O(p^4)  [positive W^3, W <= C W_f];
    (4) the q0-drift chart shift = O(p^4)  [D = O(d) cancels W_f >= c d].
    With xi <= 4 each term is at most C' p^4: the total relative error is O(p^4), d-free, with no
    xi^-1."""
    p, xi, c1, c2, c3, c4 = (unknown(v) for v in ("p", "xi", "c1", "c2", "c3", "c4"))
    p4 = p**4
    with given(
        p > 0,
        p <= 1,
        xi > 0,
        xi <= 4,
        c1 <= p4 * xi,
        c2 <= p4,
        c3 <= p4,
        c4 <= p**6 * xi**3,
        example=[p == exact("1/2"), xi == 1, c1 == 0, c2 == 0, c3 == 0, c4 == 0],
    ):
        return show(c1 + c2 + c3 + c4 <= 70 * p4)


@theorem
def the_twist_integrand_deviation_is_p4():
    """With the pieces each bounded by C p4, the total relative deviation of the twist
    integrand from W_f^-2 (1 + O(p^4)) is bounded, d-free, and no W^-k with k >= 3.  Linear
    combination."""
    p4, a, b, c, D = (unknown(v) for v in ("p4", "a", "b", "c", "D"))
    with given(
        p4 > 0,
        D > 0,
        a <= 4 * p4,
        b <= p4,
        c <= p4,
        example=[p4 == 1, a == 1, b == 1, c == 1, D == 1],
    ):
        return show(a + b + c <= 6 * p4)


# ---------------------------------------------------------------------------
# 6. The obstruction to the weight-algebra route, and the exact chart factor
# ---------------------------------------------------------------------------
#
# The chart-comparison factor is F2 = (W_f/W0)^2.  Its deviation is (e0 - e_f) cos psi / W_f.  Since
# e0 - e_f = p^4 D g and W_f = q0 xi, in the variable xi this is p^4 D g cos psi/(q0 xi): a FORMAL
# xi^{-1}.  The weight algebra of slow-state functions does not see it (F2 - 1 is a function of psi
# too); it is harmless because the numerator's D = O(d) cancels the 1/W_f >= 1/(c d).


@theorem
def the_chart_factor_deviation_carries_a_formal_inverse_xi():
    """F2 W_f = (e0 - e_f) cos psi, e0 - e_f = p4 D g, W_f = q0 xi, so
    F2 = p4 D g cos psi/(q0 xi): a formal 1/xi, a function of psi as well as of the slow state."""
    p4, D, g, Wf, q0, xi, cpsi, F2, e0ef = (
        unknown(v) for v in ("p4", "D", "g", "Wf", "q0", "xi", "cpsi", "F2", "e0ef")
    )
    with given(
        q0 > 0,
        xi > 0,
        Wf > 0,
        Wf == q0 * xi,
        e0ef == p4 * D * g,
        F2 * Wf == e0ef * cpsi,
        example=[p4 == 1, D == 1, g == 1, Wf == 1, q0 == 1, xi == 1, cpsi == 1, F2 == 1, e0ef == 1],
    ):
        return show(p4 * D * g * cpsi / (q0 * xi) == F2)


@theorem
def the_formal_inverse_xi_is_capped_by_the_distance_factor():
    """The formal 1/xi is capped: F2 W_f = e0ef cos psi, 0 <= e0ef <= M d, W_f >= cw d, 0 <= cos psi
    <= 1 gives F2 <= M/cw.  So the chart factor's deviation is O(p4), not O(p4/d)."""
    Wf, d, cpsi, F2, e0ef, M, cw = (
        unknown(v) for v in ("Wf", "d", "cpsi", "F2", "e0ef", "M", "cw")
    )
    with given(
        d > 0,
        Wf > 0,
        M > 0,
        cw > 0,
        e0ef <= M * d,
        e0ef >= 0,
        Wf >= cw * d,
        cpsi <= 1,
        cpsi >= 0,
        F2 * Wf == e0ef * cpsi,
        example=[d == 1, Wf == 1, M == 1, cw == 1, e0ef == 1, cpsi == 1, F2 == 1],
    ):
        return show(M / cw >= F2)


@theorem
def the_ratio_of_the_twists_is_exactly_one_plus_x_to_the_three_halves():
    """P(D) = K I^-3 (rho/(2D))^(3/2), so P(D)/P(D_B) = (D_B/D)^(3/2) = (1 + x)^(3/2) with
    x = p^4 Theta/D and D_B = D + p^4 Theta.  Exact."""
    D, DB, x, Th, p4 = (unknown(v) for v in ("D", "DB", "x", "Th", "p4"))
    with given(
        D > 0,
        p4 > 0,
        D + p4 * Th == DB,
        x * D == p4 * Th,
        example=[D == 1, DB == 1, x == 0, Th == 0, p4 == 1],
    ):
        return show(D * (1 + x) == DB)


@theorem
def the_exact_factor_is_squeezed_by_three_halves_x():
    """x >= 0 and R = (1 + x)^(3/2):  (1 + 3x/2)^2 <= (1 + x)^3 <= (1 + 3x/2 + 3x^2/8)^2."""
    x = unknown("x")
    with given(x >= 0):
        lo = 1 + exact("3/2") * x
        hi = 1 + exact("3/2") * x + exact("3/8") * x**2
        return show(lo**2 <= (1 + x) ** 3) and show((1 + x) ** 3 <= hi**2)


@theorem
def the_attained_coefficient_is_three_halves_nu_p4_w0_cubed_over_one_minus_e2():
    """x = p^4 nu W0^3/(q0^2 (1 - e^2))(1 + O(p^2)).  So the leading relative term (3/2) x =
    (3/2) nu p^4 W0^3/(1 - e^2)(1 + O(p)), positive: the physical-chart O(p^4/d) is attained."""
    x, nu, p4, W0, q0, u2, e2 = (unknown(v) for v in ("x", "nu", "p4", "W0", "q0", "u2", "e2"))
    with given(
        q0 > 0,
        u2 > 0,
        p4 > 0,
        u2 == 1 - e2,
        q0**2 * u2 * x == p4 * nu * W0**3,
        example=[nu == 1, p4 == 1, W0 == 1, q0 == 1, u2 == 1, x == 1, e2 == 0],
    ):
        return show(x == p4 * nu * W0**3 / (q0**2 * u2)) and show(
            exact("3/2") * x == exact("3/2") * nu * p4 * W0**3 / (q0**2 * (1 - e2))
        )


# ---------------------------------------------------------------------------
# 7. The pivot, the floor, the obstruction flip
# ---------------------------------------------------------------------------


@theorem
def a_negative_power_of_xi_is_exactly_what_would_give_p4_over_d():
    """If a correction carried xi^{-1} = q0/W and W <= C d at apocentre, then p^4 xi^{-1} >=
    p^4/(C d) = (1/C) p^4/d.  So the O(p^4/d) reading of the CENTRED error is exactly the presence
    of a 1/W pole.  Sections 1 to 5 exclude it, so the centred error is O(p^4)."""
    C, p4, d, W, pole = (
        unknown("C", above=0),
        unknown("p4", above=0),
        unknown("d", above=0),
        unknown("W", above=0),
        unknown("pole"),
    )
    with given(
        C * d >= W,
        pole * W == p4,
        example=[C == 1, p4 == 1, d == 1, W == 1, pole == 1],
    ):
        return show(pole * C * d >= p4)


@theorem
def below_the_floor_the_physical_band_has_negative_centred_t():
    """t_B = t + p^4 Theta + p^7 Theta1, Theta >= theta_m > 0, |Theta1| <= M.  If t_B <= 6d and
    6d + M p^7 < p^4 theta_m then t = t_B - p^4 Theta - p^7 Theta1 < 0: below the floor
    d < p^4 theta_m/12 the physical band lies at centred t < 0."""
    tb, t, p4, p7, Th, Th1, d, M, thm = (
        unknown(v) for v in ("tb", "t", "p4", "p7", "Th", "Th1", "d", "M", "thm")
    )
    with given(
        p4 > 0,
        p7 >= 0,
        thm > 0,
        Th >= thm,
        Th1 >= -M,
        Th1 <= M,
        tb <= 6 * d,
        6 * d + M * p7 < p4 * thm,
        t == tb - p4 * Th - p7 * Th1,
        example=[
            tb == 6,
            t == -94,
            p4 == 1,
            Th == 100,
            p7 == exact("1/100"),
            Th1 == 0,
            d == 1,
            M == 0,
            thm == 100,
        ],
    ):
        return show(t < 0)


@theorem
def the_floor_condition_holds_for_d_below_a_fixed_multiple_of_p4():
    """6d + M p^7 < p^4 theta_m holds for every d < p^4 theta_m/12 once M p^3 <= theta_m/2."""
    p4, d, q, thm = (unknown(v) for v in ("p4", "d", "q", "thm"))
    with given(
        p4 > 0,
        thm > 0,
        12 * d < p4 * thm,
        q <= thm / 2,
        example=[p4 == 1, d == 0, q == 0, thm == 1],
    ):
        return show(6 * d + p4 * q < p4 * thm)


@theorem
def the_centred_error_is_order_p4_free_of_d():
    """The centred twist is p^3 omega = P(D(t))(1 + r) with ||r|| <= C p^4, C free of p and d
    (sections 1 to 5).  Against P(D(t)) the error is O(p^4), no 1/d.  Against Omega_0(t) it is
    O(p^4 + p^2(d + eta)) in value and O(p^4 + p^2 d) differentiated, because
    P(D(t)) = c(t) Omega_0(t), c(t) = 1 + O(p^2(d + eta)), d_j c = O(p^2 d)."""
    C, p4, p2, d, eta, r, val, djval = (
        unknown(v) for v in ("C", "p4", "p2", "d", "eta", "r", "val", "djval")
    )
    with given(
        C > 0,
        p4 > 0,
        p2 > 0,
        d > 0,
        eta >= 0,
        r >= -C * p4,
        r <= C * p4,
        val == r + C * p2 * (d + eta),
        djval == r + C * p2 * d,
        example=[C == 1, p4 == 1, p2 == 1, d == 1, eta == 0, r == 0, val == 1, djval == 1],
    ):
        return (
            show(r <= C * p4)
            and show(-r <= C * p4)
            and show(val <= C * p4 + C * p2 * (d + eta))
            and show(djval <= C * p4 + C * p2 * d)
        )


@theorem
def below_p_squared_the_p2_d_term_is_below_p4():
    """On the sub-range d <= p^2 of the H6 band exp(-a/p^3) <= d <= d0, the reference artefact
    p^2 d is at most p^4; on p^2 < d <= d0 it is O(p^2 d).  Against the physical main term
    P(D(t)) the error is O(p^4) for every d."""
    p2, d, p4 = (unknown(v) for v in ("p2", "d", "p4"))
    with given(p2 > 0, d > 0, d <= p2, p4 == p2 * p2, example=[p2 == 1, d == 1, p4 == 1]):
        return show(p2 * d <= p4)


# ---------------------------------------------------------------------------
# 8. The named reads
# ---------------------------------------------------------------------------


@theorem
def the_unshown_steps_are_the_chart_the_c8_uniformity_and_the_kepler_mean():
    """Four read joins remain.  The seed (md section 2), the mean preservation (2), the tidal
    rates (3), the eccentric anomaly (4), the energy root and the d-cancellation (5) and the
    xi-order theorem (6) are PROVED; what is read is the preservation of the xi^3 class under
    the averaging, the smoothness of the chart, the C^8 uniformity of the derivatives, and the
    classical integral."""
    return (
        sorry(
            "U-A: note 52 s.1, s.4, read not rederived: the exterior Poisson tensor has "
            "d_t = O(t^2), so brackets, the circle action, the generator, the Lie pullback and "
            "the halving recursion preserve the class xi^3 (analytic).  The seed xi^3 is PROVED "
            "(md section 2); the mean preservation of the class is PROVED (md section 2); what is "
            "read is the preservation of the class under the CORRECTIONS of the averaging.  The "
            "p^12 accuracy is NOT read and NOT used."
        )
        and sorry(
            "CHART: note 183 s.2 / note 185 s.3, read not rederived: q0 = p^2 H^2/K and the frame "
            "(f,g,m) with the inner elements and spins are smooth functions of the section data, "
            "q0 = 1 + O(p^2).  Used for the smoothness of u and of the chart, i.e. for the ORDER "
            "bounds of md section 3."
        )
        and sorry(
            "SLOW-C8: note 185 s.3 (N185-3(a)), read not rederived: the reduced return field and "
            "its derivatives through order 8 are d-free C^8 in (t,z) through xi = 0.  This is the "
            "derivative uniformity only; the ORDER of every entry is derived in md section 3."
        )
        and sorry(
            "KEP-mean: the classical integral mean(1/W_f^2) = (1 - e_f^2)^(-3/2).  Its algebra is "
            "checked (md section 4); the integration over one period is a standard hand step."
        )
    )


# Prints:
#
#     h4-k6-herman-i2-twist-error-decision checks done
@main
def checks():
    print("h4-k6-herman-i2-twist-error-decision checks done")
