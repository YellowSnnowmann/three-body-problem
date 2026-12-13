"""Scalar steps of lemma h4-k3-twist-parent-rebasing, third attempt (see the .md beside this file).

This file checks arithmetic, algebra and order counts only.  It proves no dynamics and makes no
float run.

The advance of this third attempt is the PIVOT of H-ROUND3: can a (j,z)-derivative of a correction
factor manufacture a 1/W = xi^-1 pole, making the centred error O(p^4/d)?  Section 3 proves it
cannot, from one structural fact.  What is checked here:
  * section 2: the exact identity P(D_B)(1+x)^{3/2} = P(D), so the centred O(p^4) and the physical
    O(p^4/d) are the SAME statement in two benchmarks, not two competing bounds;
  * section 3: the no-pole lemma.  The frozen eccentricity e_f = sqrt(1-2 q_f D/(rho K)) has
    d e_f = -[D dq_f + q_f dD]/(rho K e_f).  Here D = O(d) with derivatives O(d^k), and q_f = 1 + l
    has bounded derivatives, so EVERY (j,z)-derivative of e_f is O(d); hence every (j,z)-derivative
    of W_f = 1 + e_f cos psi is O(d), and with W_f >= c d the log-derivative (dW_f)/W_f is bounded.
    Each Faa-di-Bruno term of d^k(1/W_f^2) is then a CONSTANT multiple of 1/W_f^2: no power of d.
  * section 4: the eccentric-anomaly route.  The exact (osculating two-body) density is
    p^3 dt/dE = K (rho/(2D_B))^{3/2} (1 - e cos E); (1 - e cos E) is a bounded numerator with no
    denominator, so the unperturbed 1/W^2 of the psi-density is a parametrisation artefact.  The
    perturbed size is the same xi-estimate;
  * section 5: the four factors F1..F4 of the time integrand, their cancellation of d, the endpoint;
  * section 6: h41 (B) bound-orbit, the p-only condition, the radius bound, the drift;
  * section 7: REM_C8 exponent count 8 + 3/2 = 19/2;
  * section 8: the exact centred scalars c(t), d_T(t), the value/derivative bounds, the p^2 d
    cancellation of the constant energy offset (which refutes the earlier `d >= c_1 p^2`
    sub-band, in the value and in the value derivative, and forces the fixed floor `d >= C eta`),
    and the p^4 obstruction SHARP-P4;
  * section 9: note 185's single width condition implies the twist-scale one;
  * section 10: the U-A decomposition.

Named sorries (`--sorries` lists exactly these):
  U-A, U-A-SIZE, RATES-FLOW, CS2-exact, B-kepler, F-drift, H41-rest, N185-4-ROOT, CHART, G6,
  SHARP-P4, PARENT-WRITE, SECOND-READ.
"""

from chemlean import *

# ------------------------------------- section 2: one identity, two charts


@theorem
def the_two_charts_are_one_identity():
    """Section 2.  The twist is p^3 omega = P(D(t)) (1 + r), and, with D_B = D(1 + x), the
    physical reading is p^3 omega = P(D_B) (1 + x)^{3/2} (1 + r).  Since P(D)^2 D^3 = C0^2 and
    P(D_B)^2 D_B^3 = C0^2, the factor (1 + x)^{3/2} cancels EXACTLY: P(D_B)^2 (1+x)^3 = P(D)^2.
    So the two charts carry the same r; the p^4/d is a change of benchmark, not a second bound."""
    D, DB, x, C0sq, PD2, PDB2 = (unknown(v) for v in ("D", "DB", "x", "C0sq", "PD2", "PDB2"))
    with given(
        D > 0,
        DB > 0,
        1 + x > 0,
        D * (1 + x) == DB,
        C0sq == PD2 * D**3,
        C0sq == PDB2 * DB**3,
        example=[D == 1, DB == 1, x == 0, C0sq == 1, PD2 == 1, PDB2 == 1],
    ):
        return show(PDB2 * (1 + x) ** 3 == PD2)


@theorem
def the_benchmark_change_is_a_relative_shift_of_size_x():
    """Section 2.  Reading the same increment against P(D_B) instead of P(D) multiplies it by
    (1 + x)^{3/2} = 1 + (3/2) x + O(x^2).  The excess (1+x)^{3/2} - 1 >= (3/2) x is positive and
    comparable to x = p^4 Theta/D ~ p^4/d; so the physical benchmark sees the larger error.  The
    squeeze is checked here; the sign is Theta >= 0 at the section."""
    x = unknown("x")
    with given(x >= 0, example=[x == 0]):
        return show((1 + exact("3/2") * x) ** 2 <= (1 + x) ** 3)


@theorem
def the_physical_benchmark_error_dominates_the_centred_one():
    """Section 2.  For 0 < d <= 1 the physical reading p^4/d is at least the centred reading p^4:
    p^4 <= p^4/d.  So the t_B chart is the CRUDER statement, and the centred chart is the sharper
    one; both are the same r of section 2."""
    p, d = (unknown(v, above=0) for v in ("p", "d"))
    with given(d <= 1, example=[p == 1, d == 1]):
        return show(p**4 <= p**4 / d) and show(p**4 / d == p**4 * d ** (-1))


# ----------------- section 3: the pivot -- no correction carries a 1/W pole


@theorem
def the_frozen_energy_numerator_is_order_d():
    """Section 3, the structural fact.  With D_B-free e_f = sqrt(1 - 2 q_f D/(rho K)),
    e_f d e_f = -[D dq_f + q_f dD]/(rho K).  D = O(d) so D dq_f = O(d) (dq_f bounded, q_f = 1+l),
    and q_f = O(1) so q_f dD = O(d) (dD = O(d)).  So the numerator is O(d): D dq_f <= C Q d, and
    q_f dD <= C1 d, each a product of two given bounds."""
    D, dq, q, dD, C, Q, C1, d = (unknown(v) for v in ("D", "dq", "q", "dD", "C", "Q", "C1", "d"))
    with given(
        d > 0,
        C > 0,
        Q > 0,
        C1 > 0,
        D >= 0,
        dq >= 0,
        q >= 0,
        C * d >= D,
        dq <= Q,
        q <= 1,
        dD <= C1 * d,
        dD >= -C1 * d,
        q >= -1,
        dq >= -Q,
        example=[D == 1, dq == 1, q == 1, dD == 1, C == 1, Q == 1, C1 == 1, d == 1],
    ):
        return show(D * dq <= C * Q * d) and show(q * dD <= C1 * d) and show(q * -dD <= C1 * d)


@theorem
def the_frozen_eccentricity_derivative_is_order_d():
    """Section 3.  d e_f = -(numerator)/(rho K e_f) with numerator <= M d (the previous theorem) and
    e_f >= c > 0 a constant.  Then |d e_f| <= M d/(rho K c) = G d: the first (j,z)-derivative of the
    frozen eccentricity is O(d), NOT O(1).  This is what stops a derivative from costing a 1/d."""
    num, ef, rhoK, M, c, d, G = (unknown(v) for v in ("num", "ef", "rhoK", "M", "c", "d", "G"))
    with given(
        rhoK > 0,
        ef > 0,
        c > 0,
        M > 0,
        d > 0,
        ef >= c,
        num <= M * d,
        num >= -M * d,
        example=[num == 1, ef == 1, rhoK == 1, M == 1, c == 1, d == 1, G == 1],
    ):
        return show(num / (rhoK * ef) <= M * d / (rhoK * c)) and show(
            num / (rhoK * ef) >= -M * d / (rhoK * c)
        )


@theorem
def the_log_derivative_of_every_frozen_factor_is_bounded():
    """Section 3, the pivot.  w = W_f = 1 + e_f cos psi, with every (j,z)-derivative d^k w = O(d)
    (from the frozen-eccentricity theorem, since cos psi is the integration variable and is not
    differentiated) and w >= c d (W_f is smallest at apocentre, W_f >= 1 - e_f >= c d).  Then the
    log-derivative dw/w <= G/c is BOUNDED: one (j,z)-derivative of a frozen factor costs the
    constant factor G/c, never a power of d.  This is the answer to H-ROUND3's pivot.  (Same form as
    the F2 estimate: the d cancels against w >= c d.)"""
    w, dw, c, G, d = (unknown(v) for v in ("w", "dw", "c", "G", "d"))
    with given(
        c > 0,
        G > 0,
        d > 0,
        w > 0,
        c * d <= w,
        dw <= G * d,
        dw >= -G * d,
        example=[w == 1, dw == 0, c == 1, G == 1, d == 1],
    ):
        return show(dw / w <= G / c) and show(dw / w >= -G / c)


@theorem
def the_faa_di_bruno_chain_term_has_no_negative_d_power():
    """Section 3.  The leading term of d^k(1/w^2) is -2 w^(-3) d^k w with |d^k w| <= G d, w >= c d:
    |term| = 2 w^(-3) G d <= (2G/c) w^(-2).  Checked as G d / w^3 <= (G/c) / w^2, i.e. c d <= w."""
    w, G, c, d = (unknown(v) for v in ("w", "G", "c", "d"))
    with given(
        c > 0,
        G > 0,
        d > 0,
        w > 0,
        c * d <= w,
        example=[w == 1, G == 1, c == 1, d == 1],
    ):
        return show(G * d / w**3 <= (G / c) / w**2)


@theorem
def the_faa_di_bruno_square_term_has_no_negative_d_power():
    """Section 3.  The next Faa-di-Bruno term of d^k(1/w^2) is 6 w^(-4) (d^i w)^2 with |d^i w| <= Gd
    and w >= c d: |term| = 6 w^(-4) G^2 d^2 <= (6 G^2/c^2) w^(-2).  Checked as
    (G d)^2 / w^4 <= (G/c)^2 / w^2."""
    w, G, c, d = (unknown(v) for v in ("w", "G", "c", "d"))
    with given(
        c > 0,
        G > 0,
        d > 0,
        w > 0,
        c * d <= w,
        example=[w == 1, G == 1, c == 1, d == 1],
    ):
        return show((G * d) ** 2 / w**4 <= (G / c) ** 2 / w**2)


@theorem
def the_rate_correction_is_below_p4_relative_to_the_twist():
    """Section 3e.  The turns-time rate correction is A = O(p^6) absolute (ETA_SMOOTH), against the
    main term 2 pi Omega~ >= c d^{-3/2}, so A/main = O(p^6 d^{3/2}).  Writing e = d^{3/2} <= 1 for
    the d-power, and p <= 1, this is at most O(p^6) <= O(p^4): the turns inherit the centred O(p^4)
    with no power of d."""
    p, De = (unknown(v, above=0) for v in ("p", "e"))
    with given(p <= 1, De <= 1, example=[p == 1, De == 1]):
        return show(p**6 * De <= p**4)


@theorem
def the_general_faa_di_bruno_term_has_no_negative_d_power():
    """Section 3.  A general Faa-di-Bruno term of d^k(1/w^2) is a partition into m blocks,
    w^(-2-m) times a product of m factors d^{b_j} w with b_j >= 1, so |term| <= w^(-2-m) (G d)^m
    = w^(-2) (G d / w)^m <= w^(-2) (G/c)^m, since w >= c d.  So every term is a constant multiple of
    w^(-2): the power of d is 0.  Checked as the exponent count (2 + m) - m = 2: no
    residual d."""
    mm = unknown("m")
    with given(mm >= 0, example=[mm == 1]):
        return show(1 + mm + 1 - mm == 2)


# -------------------------------------------- section 4: the eccentric anomaly


@theorem
def the_e_density_prefactor_is_Omega_zero_of_D_B():
    """Section 4.  The exact outer-Kepler E-density is p^3 dt/dE = (p^2 a)^{3/2}(1-e cos E)/sqrt(K),
    and the outer Kepler ratios a K G = H^2, q0 K = p^2 H^2, G rho K = 2 q0 D_B (G = 1-e^2,
    D_B = -rho B_phys/p^2) give p^2 a = q0/G = rho K/(2 D_B).  So the prefactor is
    (rho K/(2 D_B))^{3/2}/sqrt(K) = K (rho/(2 D_B))^{3/2} = Omega_0(D_B), the PHYSICAL main term
    exactly.  Scalar identity, squared to keep the powers integral."""
    DB, rho, K, lhs2, rhs2 = (unknown(v) for v in ("DB", "rho", "K", "lhs2", "rhs2"))
    with given(
        DB > 0,
        rho > 0,
        K > 0,
        lhs2 * (2 * DB) ** 3 * K == (rho * K) ** 3,
        rhs2 * (2 * DB) ** 3 == K * K * rho**3,
        example=[DB == 1, rho == 1, K == 1, lhs2 == exact("1/8"), rhs2 == exact("1/8")],
    ):
        return show(lhs2 == rhs2)


@theorem
def the_e_density_numerator_has_no_denominator():
    """Section 4.  0 <= 1 - e <= 1 - e cos E <= 1 + e < 2 for 0 <= e <= 1, -1 <= cos E <= 1: the
    E-factor of the exact density lives in the NUMERATOR between 1-e and 1+e.  There is no 1/W, no
    1/(1 - e cos E): the unperturbed pole question is answered by the geometry of the ellipse."""
    e, cE, lo, hi = (unknown(v) for v in ("e", "cE", "lo", "hi"))
    with given(
        e >= 0,
        e <= 1,
        cE >= -1,
        cE <= 1,
        lo == 1 - e,
        hi == 1 + e,
        example=[e == exact("1/2"), cE == 0, lo == exact("1/2"), hi == exact("3/2")],
    ):
        return show(1 - e * cE >= lo) and show(1 - e * cE <= hi) and show(lo >= 0) and show(hi <= 2)


# -------------------------------------- section 5: the no-pole lemma (REG)


@theorem
def the_frozen_eccentricity_shift_is_order_p4_d():
    """Section 5.  e_f - e0 = (e_f^2 - e0^2)/(e_f + e0) = -2(q_f - q0) D/(rho K (e_f + e0)).
    D is FROZEN in z at fixed j (t = d j), and e_f + e0 >= 1: |e_f - e0| <= 2 Q C_D p4 d/(rho K).
    The d is a factor of the SMALL shift, not a denominator."""
    qf, q0, D, rhoK, ef, e0, p4, Q, CD, d, shift = (
        unknown(v) for v in ("qf", "q0", "D", "rhoK", "ef", "e0", "p4", "Q", "CD", "d", "shift")
    )
    with given(
        rhoK > 0,
        p4 > 0,
        Q > 0,
        CD > 0,
        d > 0,
        D > 0,
        CD * d >= D,
        qf - q0 <= Q * p4,
        q0 - qf <= Q * p4,
        ef + e0 >= 1,
        shift * rhoK * (ef + e0) == -2 * (qf - q0) * D,
        example=[
            qf == 1,
            q0 == 1,
            D == 1,
            rhoK == 1,
            ef == 1,
            e0 == 1,
            p4 == 1,
            Q == 1,
            CD == 1,
            d == 1,
            shift == 0,
        ],
    ):
        return show(shift * rhoK <= 2 * Q * CD * p4 * d) and show(
            shift * rhoK >= -2 * Q * CD * p4 * d
        )


@theorem
def the_eccentricity_shift_over_the_frozen_denominator_is_relative_p4():
    """Section 5.  (e_f - e0) cos psi / W_f with |e_f - e0| <= A d and W_f >= c d is at most A/c:
    the d CANCELS.  This is the whole point of the no-pole claim, and it is the same cancellation as
    the log-derivative theorem of section 3."""
    A, c, d, W, shift = (unknown(v) for v in ("A", "c", "d", "W", "shift"))
    with given(
        A > 0,
        c > 0,
        d > 0,
        W > 0,
        c * d <= W,
        shift <= A * d,
        shift >= -A * d,
        example=[A == 1, c == 1, d == 1, W == 1, shift == 0],
    ):
        return show(shift * c <= A * W) and show(shift * c >= -A * W)


@theorem
def the_energy_root_form_has_no_W_in_its_denominator():
    """Section 5, N185-4.  W = W0 (1 + p4 W0^2 k).  So (W0/W)^2 = (1 + p4 W0^2 k)^(-2), a function
    of W0 and k alone, with no division by W."""
    W, W0, p4, k = (unknown(v) for v in ("W", "W0", "p4", "k"))
    with given(
        W0 * (1 + p4 * W0**2 * k) == W, W0 != 0, W != 0, example=[W == 1, W0 == 1, p4 == 0, k == 0]
    ):
        return show((1 + p4 * W0**2 * k) ** (-2) == (W0 / W) ** 2)


@theorem
def the_endpoint_interval_carries_no_one_over_d():
    """Section 5.  The endpoint integral is over a length delta with ||delta||_{C^8} <= C p4 of a
    function bounded by C/W_f^2 <= C (both ends near periapsis, W_f >= 1/2).  So it is O(p4):
    weight zero, no 1/d.  Scalar: delta * M <= C p4 for M <= 1."""
    delta, M, C, p4 = (unknown(v) for v in ("delta", "M", "C", "p4"))
    with given(
        C > 0,
        p4 > 0,
        M <= 1,
        delta <= C * p4,
        delta >= -C * p4,
        M >= 0,
        example=[delta == 1, M == 1, C == 1, p4 == 1],
    ):
        return show(delta * M <= C * p4) and show(delta * M >= -C * p4)


@theorem
def the_four_relative_corrections_are_below_p4():
    """Section 5, the product.  F1 = 1 + X1, ..., F4 = 1 + X4 with |X_i| <= K p4, p4 <= (1/2)(1/K).
    Then prod (1 + X_i) = 1 + eps with |eps| <= C p4.  Scalar: the product of two bounds."""
    a, b, K, p4 = (unknown(v) for v in ("a", "b", "K", "p4"))
    with given(
        K > 0,
        p4 > 0,
        a <= K * p4,
        a >= -K * p4,
        b <= K * p4,
        b >= -K * p4,
        example=[a == 1, b == 1, K == 1, p4 == 1],
    ):
        return show((1 + a) * (1 + b) <= 1 + 2 * K * p4 + K * K * p4 * p4)


# ------------------------------------------ section 6: h41(B) bound orbit


@theorem
def the_bound_orbit_scaling_forces_y_at_least_one():
    """Section 6, step 4.  With x = y x*, x* = p^2 D/(2 rho K), the bound
    rho K x + C_U x^3 >= p^2 D becomes y/2 + k y^3 >= 1, k = C_U (p^2 D)^2/(8 (rho K)^3),
    y >= 0.  If k <= 1/2 then y >= 1."""
    y, k = (unknown(v) for v in ("y", "k"))
    with given(
        k >= 0,
        y >= 0,
        k <= exact("1/2"),
        y / 2 + k * y**3 >= 1,
        example=[y == 1, k == exact("1/2")],
    ):
        return show(y >= 1)


@theorem
def the_condition_on_k_is_free_of_d_on_the_band():
    """Section 6, step 5.  k = C_U p^4 D^2/(8 (rho K)^3) <= 1/2 reads C_U p^4 D^2 <= 4 (rho K)^3.
    On the band D <= 7, so 49 C_U p^4 <= 4 (rho K)^3 suffices: a condition on p alone, no d."""
    CU, p, D, rho, K, k = (unknown(v) for v in ("CU", "p", "D", "rho", "K", "k"))
    with given(
        rho > 0,
        K > 0,
        p > 0,
        CU >= 0,
        D >= 0,
        D <= 7,
        k >= 0,
        49 * CU * p**4 <= 4 * (rho * K) ** 3,
        8 * (rho * K) ** 3 * k == CU * p**4 * D**2,
        example=[exact("1/49") == CU, p == 1, D == 1, rho == 1, K == 1, k == exact("1/392")],
    ):
        return show(k <= exact("1/2"))


@theorem
def the_centred_radius_bound_is_four_rho_k_over_p2d():
    """Section 6, step 4.  R <= 2 rho K/(p^2 D) and D >= d/2 give R <= 4 rho K/(p^2 d).  The d is
    in the bound, not in the condition."""
    R, rho, K, p2, D, d = (unknown(v) for v in ("R", "rho", "K", "p2", "D", "d"))
    with given(
        rho > 0,
        K > 0,
        p2 > 0,
        d > 0,
        D > 0,
        d / 2 <= D,
        R * p2 * D <= 2 * rho * K,
        example=[R == 1, rho == 1, K == 1, p2 == 1, D == 1, d == 1],
    ):
        return show(R * p2 * d <= 4 * rho * K)


@theorem
def the_centred_drift_is_below_half_d():
    """Section 6, step 6.  Let Ea = exp(-a u), Eb = exp(-b0 u), Em = exp(-(b0 - a) u) = Eb/Ea,
    u = 1/p^3.  If d >= Ea and p^{-5} Em <= 1/(2C) then the per-circuit drift C p^{-5} Eb <= d/2.
    The hypothesis p^{-5} exp(-(b0 - a)/p^3) <= 1/(2C) holds for small p (exponential beats
    polynomial, u^{5/3} e^{-(b0-a)u} -> 0)."""
    C, p5, Ea, Eb, Em, d = (unknown(v) for v in ("C", "p5", "Ea", "Eb", "Em", "d"))
    with given(
        C > 0,
        p5 >= 1,
        Ea >= 0,
        Em >= 0,
        d > 0,
        d >= Ea,
        Eb == Ea * Em,
        2 * C * p5 * Em <= 1,
        example=[C == 1, p5 == 1, Ea == 1, Em == exact("1/4"), Eb == exact("1/4"), d == 1],
    ):
        return show(C * Eb / p5 <= d / 2)


# ----------------------------------------------- section 7: REM_C8 exponent


@theorem
def the_c8_t_derivative_loses_one_d_per_derivative():
    """Section 7.  Rem = 2 pi Omega~ R, Omega~^{(k)}_t = O(d^{-3/2-k}), R^{(k)}_t = O(p^4 d^{-k}),
    so every Leibniz term is O(p^4 d^{-3/2-k}); at k = 8 this is d^{-19/2}.  Exponent count only."""
    return show(exact("3/2") + 8 == exact("19/2"))


# ------------------------------------- section 8: centred TWIST-ERR and sharpness


@theorem
def the_centred_twist_scalar_is_exact():
    """Section 8a.  With I = I_inf + p^2 t and D = t(I + I_inf)/(2 I^2 I_inf^2), the exact scalar
    is c = I_inf^{3/2} (1 + p^2 t/(2 I_inf))^{-3/2} = I^{-3} (t/D)^{3/2}.  Squared to keep the
    powers integral: c^2 = I_inf^3 (1 + p^2 t/(2 I_inf))^{-3} = (t/D)^3 / I^6."""
    Iact, Iinf, t, p2, D, c2 = (unknown(v) for v in ("Iact", "Iinf", "t", "p2", "D", "c2"))
    with given(
        Iinf > 0,
        Iact > 0,
        D > 0,
        Iinf + p2 * t == Iact,
        2 * D * Iact**2 * Iinf**2 == t * (Iact + Iinf),
        c2 * (2 * Iinf + p2 * t) ** 3 == 8 * Iinf**6,
        example=[Iact == 1, Iinf == 1, t == 1, p2 == 0, D == 1, c2 == 1],
    ):
        return show(c2 * D**3 * Iact**6 == t**3)


@theorem
def the_return_time_scalar_sees_the_energy_offset():
    """Section 8a.  At t = 0, I = I_inf and c = I_inf^{3/2}, so d_T(0) = c I^3 = I_inf^{9/2}.
    Hence d_T - 1 = O(eta p^2) + O(p^2 d) = O(p^2(d + eta)): the return-time scalar DOES see
    the energy offset I_inf, so the parent form is C(p + p^4) with the eta included.  Squared:
    d_T^2 = I_inf^9."""
    Iinf, Iact, c, dT, dT2 = (unknown(v) for v in ("Iinf", "Iact", "c", "dT", "dT2"))
    with given(
        Iinf > 0,
        Iact == Iinf,
        c**2 == Iinf**3,
        dT == c * Iact**3,
        dT2 == dT**2,
        example=[Iinf == 1, Iact == 1, c == 1, dT == 1, dT2 == 1],
    ):
        return show(dT2 == Iinf**9)


@theorem
def the_constant_eta_offset_survives_the_derivative():
    """Section 8b.  The value error against Omega_0(t) is p4 + p2(d + eta); its eta part is the
    CONSTANT I_inf^{3/2} - 1 = O(eta p2) (turns) or I_inf^{9/2} - 1 (return time).  Being a
    constant MULTIPLE of Omega_0, it contributes to the value and, through Omega_0', to the first
    t-derivative too -- it is NOT killed by the derivative."""
    c_line, c_const, t = (unknown(v) for v in ("c_line", "c_const", "t"))
    with given(example=[c_line == 1, c_const == 1, t == 1]):
        return show((c_line * t + c_const) - c_const == c_line * t)


@theorem
def the_binomial_lower_bound_for_the_chart_scalar():
    """Section 8c.  A standalone true inequality, kept but no longer the sharpness route (the
    constant-offset cancellation of `the_constant_energy_offset_cancels_the_growth` is).  c - 1 =
    I_inf^{3/2}[(1+u)^{-3/2} - 1] with u = p^2 t/(2 I_inf), so the EXCESS is 1 - (1+u)^{-3/2}.  On
    [0, 1/2], 1 - (1+u)^{-3/2} >= (3/4) u; clearing the positive square root this is
    (1 - (3/4)u)^2 (1+u)^3 >= 1 -- the polynomial inequality checked here.  (The first attempt cited
    (1+u)^{-3/2} >= 1 - 2u, which bounds the excess ABOVE by 2u, the wrong direction.)"""
    u = unknown("u")
    with given(u >= 0, u <= exact("1/2"), example=[u == exact("1/10")]):
        return show((1 - exact("3/4") * u) ** 2 * (1 + u) ** 3 >= 1)


@theorem
def the_centred_value_sharpness_on_the_high_band():
    """Section 8c, corrected.  The value error is Phi = (d_T-1)(1+R)+R, and d_T-1 = L + off, where L
    is the LINEAR growth part (L >= c1 p^2 d on the band) and off is the CONSTANT energy offset
    I_inf^{9/2}-1 with |off| <= (1/2) c1 p^2 d once d >= C_eta (a fixed constant floor).  Then
    the error is at least (1/2) c1 p^2 d: the p^2 d growth is attained on the high band
    d >= C_eta.  This REPLACES the earlier sub-band d >= c_1 p^2, which was false (next theorem).
    Scalar: c1 p^2 d <= L
    and -L/2 <= off <= L/2 give L + off >= L/2."""
    L, off, c1, p2, d = (unknown(v) for v in ("L", "off", "c1", "p2", "d"))
    with given(
        c1 > 0,
        p2 > 0,
        d > 0,
        c1 * p2 * d <= L,
        off >= -(c1 * p2 * d) / 2,
        off <= (c1 * p2 * d) / 2,
        example=[L == 1, off == 0, c1 == 1, p2 == 1, d == 1],
    ):
        return show(L + off >= (c1 * p2 * d) / 2)


@theorem
def the_constant_energy_offset_cancels_the_growth():
    """Section 8c, the refutation of the earlier sub-band.  With the constant energy offset
    off = -kappa*tc and the linear growth +kappa*t, at t = tc the two cancel: d_T-1 = 0.  So |Phi|
    is O(p^4) there, BELOW c1 p^2 d for any c1, p2, d > 0.  This is why the sub-band `d >= c_1 p^2`
    never gives the value lower bound: the crossing sits at d ~ eta, on that sub-band for small p.
    Scalar: off + kappa*tc == 0 < c1 p2 d.  The DERIVATIVE (8.4a) is unaffected, d/dt kills off."""
    kappa, tc, off, c1, p2, d = (unknown(v) for v in ("kappa", "tc", "off", "c1", "p2", "d"))
    with given(
        kappa > 0,
        tc > 0,
        c1 > 0,
        p2 > 0,
        d > 0,
        off == -kappa * tc,
        example=[kappa == 1, tc == 1, off == -1, c1 == 1, p2 == 1, d == 1],
    ):
        return show(off + kappa * tc == 0) and show(off + kappa * tc < c1 * p2 * d)


@theorem
def the_constant_energy_offset_also_cancels_the_value_derivative():
    """Section 8c, the derivative correction.  The value V = 2 pi Omega_0 (d_T - 1) has, at leading
    order, V/(2 pi c0) = p^2 (9/4) t^(-3/2) (t + 2 delta_0), so V'/(2 pi Omega_0) =
    -(9/8) p^2 - (27/4) delta_0 p^2/t.  The bracket -t/2 - 3 delta_0 vanishes at t = -6 delta_0,
    on the band when delta_0 < 0 (e.g. d = -delta_0, t = 6d).  The constant energy offset is NOT
    killed by d/dt: it multiplies the t-dependent Omega_0, so the Omega_0' phi_c term cancels the
    leading growth.  Hence |V'| >= c p^2 Omega_0 needs the floor d >= C eta (C > 6), not every d.
    Only d/dt(d_T-1) itself is positive and eta-free."""
    t, d0 = (unknown(v) for v in ("t", "d0"))
    with given(d0 < 0, t == -6 * d0, example=[t == 6, d0 == -1]):
        return show(-t / 2 - 3 * d0 == 0) and show(t > 0)


@theorem
def the_derived_centred_error_implies_the_parent_twist_err():
    """Section 8d.  p^4 + p^2 (d + eta) <= p + p^4 for 0 < p <= 1/2, 0 < d <= 1, 0 < eta <= 1:
    the derived centred bound implies the parent's centred TWIST-ERR C(p + p^4)."""
    p, d, eta = (unknown(v, above=0) for v in ("p", "d", "eta"))
    with given(p <= exact("1/2"), d <= 1, eta <= 1, example=[p == exact("1/2"), d == 1, eta == 1]):
        return show(p**2 * (d + eta) <= p) and show(p**4 + p**2 * (d + eta) <= p + p**4)


@theorem
def the_two_centred_smallness_conditions_are_free_of_d():
    """Section 8e.  (i) is p-only (section 6).  (ii-b): |Rem'| <= 4 Q e4 and
    m_d = (3/2) Q 6^{-5/2} >= (3/2) Q/89, so |Rem'| <= m_d/4 once e4 := C_R p^4 <= 3/2848,
    again p-only."""
    Q, e4 = (unknown(v, above=0) for v in ("Q", "e4"))
    with given(e4 <= exact("3/2848"), example=[Q == 1, e4 == exact("1/1000")]):
        return show(4 * Q * e4 <= (exact("3/2") * Q / 89) / 4)


# ---------------------------------------------------- section 9: H64 width


@theorem
def a_times_b_minus_three_halves_is_implied_by_note185s_condition():
    """Section 9.  Note 185's a(B + J + 10) < b0 with J >= 0 and a > 0 implies a(B - 3/2) < b0:
    a(B + J + 10) - a(B - 3/2) = a(J + 23/2) > 0."""
    a, B, J, b0 = (unknown(v) for v in ("a", "B", "J", "b0"))
    with given(a > 0, J >= 0, a * (B + J + 10) < b0, example=[a == 1, B == 0, J == 0, b0 == 11]):
        return show(a * (B - exact("3/2")) < b0)


# ----------------------------------------------- section 10: the U-A decomposition


@theorem
def the_quadrupole_size_bound_is_a_ratio_bound():
    """Section 10.  Psi = lambda[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R] with alpha+beta = 1.
    Each |Y + s q| >= R(1 - |q|/R) and |q|/R = O(p^2), so |Psi| <= C r^2/R^3 (monopole and dipole
    cancel).  Scalar: 1/(R(1-t)) <= 2/R for 0 <= t <= 1/2.  So |U| = |<Psi>| <= C_U/R^3 with C_U
    free of p and d: the SIZE half of U-A is a ratio bound, not an averaging."""
    R, tq, C = (unknown(v) for v in ("R", "tq", "C"))
    with given(
        R > 0,
        tq >= 0,
        tq <= exact("1/2"),
        C == 2,
        example=[R == 1, tq == exact("1/2"), C == 2],
    ):
        return show(C >= 1) and show(1 / (R * (1 - tq)) <= C / R)


@theorem
def the_u_a_size_bound_follows_from_the_ratio_bound():
    """Section 10.  U = -<Psi> + rem with |<Psi>| <= M/R^3 (the quadrupole ratio bound) and
    |rem| <= C p^12 xi^3 = C p^6/R^3 <= M'/R^3 for p small.  Then |U| <= (M+M')/R^3 = C_U/R^3 with
    C_U = M + M' free of p, d.  So the SIZE half of U-A follows from the ratio bound; only the
    O(p^12 xi^3) mean-removal remains a read (U-A)."""
    bigpsi, rem, R, M, Mp, U, CU = (
        unknown(v) for v in ("bigpsi", "rem", "R", "M", "Mp", "U", "CU")
    )
    with given(
        R > 0,
        M > 0,
        Mp > 0,
        M + Mp == CU,
        bigpsi * R**3 <= M,
        bigpsi * R**3 >= -M,
        rem * R**3 <= Mp,
        rem * R**3 >= -Mp,
        bigpsi + rem == U,
        example=[bigpsi == 0, rem == 0, R == 1, M == 1, Mp == 1, U == 0, CU == 2],
    ):
        return show(U * R**3 <= CU) and show(U * R**3 >= -CU)


# ---------------------------------------------------------- named inputs (sorries)


@theorem
def input_u_a_the_mean_removal_is_order_p12_xi_cubed():
    """U-A (the irreducible half).  U = -<Psi> + O(p^12 xi^3): the non-averaged part of the
    potential, after the single halving of note 185 section 2, is O(p^12 xi^3), with C^8 control
    after extracting xi^3 (note 185 (1), note 52 sections 1, 3, 4).  This is note 52's averaging
    estimate; no leaf rederives it.  Used in sections 3, 5, 6, 10."""
    return sorry(
        "U-A: U = -<Psi> + O(p^12 xi^3), the mean removal, read from note 185 (1), note 52 sec 3,4"
    )


@theorem
def input_u_a_size_the_averaged_quadrupole_is_bounded_by_CU_over_R3():
    """U-A-SIZE.  |U| <= C_U p^6 xi^3 = C_U/R^3 with C_U free of p, d.  Note 185 (1) gives
    U = -<Psi> + O(p^12 xi^3), and the quadrupole ratio bound gives |<Psi>| <= M/R^3 = M p^6 xi^3
    (since xi = 1/(p^2 R)).  The leaf reduces this to the ratio bound of section 10; kept a read
    because the expansion coefficients are not rederived here."""
    return sorry(
        "U-A-SIZE: |U| <= C_U p^6 xi^3 = C_U/R^3, C_U free of p, d, read from note 185 (1)"
    )


@theorem
def input_rates_flow_the_slow_rows_and_their_c8_bounds():
    """RATES-FLOW.  The slow flow in the psi-clock: q0' = p^4 g_q (so q0 - q_f = O(p^4) over a
    circuit), q_f = 1 + O(p) with bounded (j,z)-derivatives, the frame and apsidal rates are
    p^4-times C^9 functions, dpsi/dchi = 1 + O(p^4), and every row difference from its entry value
    has C^8(j,z) norm <= C p^4 (h62 RATES, h22 KIN, N185-3 FLOW)."""
    return sorry("RATES-FLOW: the slow rows q0,phi,frame and their C^8(j,z) bounds, read")


@theorem
def input_cs2_exact_t_and_D_are_constant_with_F_omitted():
    """CS2-exact.  With F omitted, dI/dt = -dU/dlambda = 0, so I, t and D are exactly constant on
    the arc (C8-centred section 2, CANON, note 185 (1)).  This is what makes D = O(d) with
    derivatives O(d^k) in section 3, and the eccentric-anomaly prefactor constant in section 4."""
    return sorry("CS2-exact: with F omitted I, t, D are exactly constant, read")


@theorem
def input_b_kepler_the_binding_is_at_least_minus_k_over_r():
    """B-kepler.  B = |V|^2/2 - K/R >= -K/R in the changed coordinates (note 185 section 2)."""
    return sorry("B-kepler: B >= -K/R in the changed coordinates, read")


@theorem
def input_f_drift_one_circuit_moves_t_by_an_exponential():
    """F-drift.  One circuit moves t by at most C p^{-5} exp(-b0/p^3) (note 185 section 3)."""
    return sorry("F-drift: one circuit moves t by <= C p^{-5} exp(-b0/p^3), read")


@theorem
def input_h41_rest_the_mass_only_part_of_h41_b():
    """H41-rest.  The inner drifts O(p^3), the transverse return and the chi-window of h41
    section 3 are mass-only; that they take the same form in the changed coordinates is a read."""
    return sorry("H41-rest: the mass-only part of h41 (B) in the changed coordinates, read")


@theorem
def input_n185_4_root_and_chart():
    """N185-4-ROOT, CHART.  The energy root W = W0(1 + p^4 W0^2 k), e - e0 = p^4 W^3 g, solved
    without dividing by W0 (N185-4); q0 = 1 + O(p), the frame analytic for |c| <= 1/2 (CHART)."""
    return sorry(
        "N185-4-ROOT: W = W0(1 + p^4 W0^2 k), e - e0 = p^4 W^3 g, no division by W0, read"
    ) and sorry("CHART: q0 = 1 + O(p), frame analytic for |c| <= 1/2, read")


@theorem
def input_g6_the_f_restoration_has_a_fixed_exponent():
    """G6.  Note 185 (6): the map with F and the map without differ in C^8 by
    C eps^{-B} exp(-b0/p^3) with B a fixed integer.  Read."""
    return sorry("G6: note 185 (6), the F-restoration with fixed B, read")


@theorem
def input_sharp_p4_the_centred_error_is_not_below_p4_against_the_exact_prefactor():
    """SHARP-P4.  Whether |p^3 T - 2 pi Omega~(t)| >= c p^4 for a fixed c > 0 in the centred chart
    is NOT proved here.  The circuit mean of eps_T = F1F2F3F4 - 1 is O(p^4) (sections 3, 5), but
    its leading (p^4) coefficient is a definite integral of the explicit slow-flow coefficients
    (RATES-FLOW, U-A); no leaf computes it, and it does not follow from the size bounds.  This is a
    PRECISE obstruction, not an error of the map: it is the sharpness of the O(p^4) upper bound
    against the exact prefactor, and no parent needs it (they need the upper bound).  The p^2 d
    lower bound against Omega_0 (section 8c) is proved; the p^4 lower bound is recorded here."""
    return sorry(
        "SHARP-P4: the centred error is >= c p^4 against the exact prefactor; needs the leading "
        "coefficient of the circuit mean of eps_T, not computed"
    )


@theorem
def join_parent_write_the_inserts_are_not_applied():
    """PARENT-WRITE.  Section 11 of the .md gives the exact insert text for
    h41-section-chart-uniform, r2-g2-corrected-interface-contract,
    r2-g2-p0-ledger-h41-h43 and r2-g6c-h64-width-exponent-choice.  This leaf owns only its own two
    files and may not edit round-1/2/3 leaves, so the inserts are not applied.  Bookkeeping."""
    return sorry(
        "PARENT-WRITE: the section 11 parent inserts are not applied (ownership restriction)"
    )


@theorem
def join_second_read():
    """SECOND-READ.  No independent second-agent check of the assembled argument; no H node is
    strictly closed (H-ROUND3)."""
    return sorry("SECOND-READ: no independent second-agent check of the assembled argument")
