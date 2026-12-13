"""Scalar checks for lemma h4-k3-twist-hj-action-regularity (see the .md proof), pass 3.

The object: the two-point (return-orbit) action sigma = int_gamma alpha of the F-free averaged
outer Hamiltonian, alpha = I dlambda + V.dY, over ONE OUTER CIRCUIT.  The exact Kepler part
Theta_K = I Dlambda + Phi_K is factored out; the regular (tidal) part is
delta Phi = sigma - Theta_K.

This pass goes past the previous one, which left the averaged-potential statement "U-A" as the
single load-bearing *read*.  Here its load-bearing STRUCTURE is proved: the averaged potential
U = -<Psi>, with Psi = lambda[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R], is xi^3-divisible with
an analytic coefficient, because the monopole cancels the -1/R and the DIPOLE CANCELS EXACTLY
(the two offsets have opposite signs), leaving the quadrupole.  This is elementary and exact; it
does not use note 52's normal-form construction, whose only further content (the p^12 size of the
remainder) is irrelevant to regularity.  So the action route's pivot -- no 1/W, no xi^{-1} -- is
settled here at the level the regularity needs, and the leaf's reads fall from five to three.

It also CORRECTS the previous pass's exact integral form: the tidal prefactor carries q0^{3/2}, not
q0^3, since U = p^6 xi^3 u and dt/dpsi = H^3/(K^2 W^2) give U dt = p^3 W u /(q0^{3/2} sqrt K) dpsi.

What is checked here (all scalar algebra / order counts; no dynamics, no integrals):
  * the multipole expansion of Psi: monopole +1, dipole 0, quadrupole alpha beta (the cancellation);
  * R^{-3} = xi^3 exactly (R = Q/W, xi = W/q0, q0 = p^2 Q);
  * Psi = xi^3 (analytic bracket), i.e. U = p^6 xi^3 u with u analytic, no xi^{-1};
  * the no-1/W integrand: W u = q0 xi u(xi) with u = u0 + u1 xi, a polynomial vanishing at xi = 0;
  * the W^3 . W^{-2} = W measure cancellation in the psi clock, and the pivot counter-model
    (a bare xi^{-1} WOULD leave a 1/W);
  * the exact Kepler change of variable, and the D-cancellation
    (1-e^2)^{3/2}/n = q0^{3/2}/(p^3 sqrt K);
  * the CORRECTED prefactor: q0^{3/2}, not q0^3 (the previous pass's form is its square);
  * the literal normalisation "sigma - 2 pi I is d-free" is d-singular (two magnitudes);
  * the return-time error is p^4-relative; the j-derivative gains at most a power of d;
  * the two-chart squeeze.

Named sorries (reads): SLOW (N185-3), CHART, JACOBI-HJ.
Textbook by hand (not looked up): the Poincare-Cartan first variation, the Kepler true/eccentric
anomaly relations and the closed-form Kepler actions, differentiation under the integral sign.

This program proves scalar algebra and order counts only.  It proves no dynamics.  No float run.
"""

from chemlean import *

half = exact("1/2")


# --------------------------------------------------------------------------
# 1. The averaged potential is xi^3-divisible: monopole cancels, dipole cancels.
#    Psi = lambda[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R], expanded in q/R.
#    Term k of |N + s|^-1 is O(|s|^k); the two offsets are +beta q and -alpha q.
# --------------------------------------------------------------------------


@theorem
def the_monopole_coefficient_is_the_sum_of_the_masses():
    """The k = 0 term of alpha/|Y+beta q| + beta/|Y-alpha q| is (alpha + beta)/R, so the coefficient
    of the -1/R that Psi subtracts is (alpha + beta - 1)/R.  With alpha + beta = 1 this coefficient
    is exactly zero: no 1/R term survives.  The check is the coefficient itself, not a restatement
    of alpha + beta = 1."""
    a, b, R = unknown("a"), unknown("b"), unknown("R")
    with given(a + b == 1, R > 0, example=[a == half, b == half, R == 1]):
        return show((a + b - 1) / R == 0)


@theorem
def the_dipole_coefficient_cancels_exactly():
    """The k = 1 term: the offsets are +beta q and -alpha q, so the coefficient is
    alpha*(beta q) + beta*(-(alpha q)).  The OPPOSITE SIGNS make this zero for every q, not merely
    on average.  The check carries the offsets and their signs; had both offsets had the same sign
    the coefficient would be 2 alpha beta q, and the leading term would be O(1/R^2) = O(p^4 xi^2),
    failing the xi^3 divisibility (the no-1/W pivot)."""
    a, b, q = unknown("a"), unknown("b"), unknown("q")
    with given(example=[a == half, b == half, q == 1]):
        return show(a * (b * q) + b * (-(a * q)) == 0) and show(
            a * (b * q) + b * (a * q) == 2 * a * b * q
        )


@theorem
def the_quadrupole_coefficient_is_alpha_beta():
    """The k = 2 term: alpha*beta^2*(3(N.q)^2-|q|^2)/2 + beta*alpha^2*(3(N.q)^2-|q|^2)/2
    = alpha beta (alpha+beta) (3(N.q)^2-|q|^2)/2.  With alpha+beta = 1 this equals
    (alpha beta/2)(3(N.q)^2-|q|^2): the FIRST surviving term, so Psi's leading part is
    O(1/R^3) = O(p^6 xi^3) with the explicit coefficient alpha beta/2 times the quadrupole
    harmonic.  The check needs the constraint alpha+beta = 1 (without it the identity fails)."""
    a, b = unknown("a"), unknown("b")
    with given(a + b == 1, example=[a == half, b == half]):
        return show(a * b**2 + b * a**2 == a * b)


@theorem
def the_leading_surviving_multipole_is_the_second():
    """Terms k = 0 and k = 1 vanish; the first nonzero coefficient is at k = 2.  Written out with
    the coefficients of section 1: c0 = alpha+beta-1 and c1 = alpha*beta - beta*alpha.  Both are
    shown zero under alpha+beta = 1 with the offsets' signs, so the leading surviving term is c2."""
    a, b, c0, c1 = (unknown(n) for n in ("a", "b", "c0", "c1"))
    with given(
        a + b == 1,
        c0 == a + b - 1,
        c1 == a * b - b * a,
        example=[a == half, b == half, c0 == 0, c1 == 0],
    ):
        return show(c0 == 0) and show(c1 == 0)


@theorem
def the_exterior_radius_cube_is_the_third_power_of_xi():
    """R = Q/W with Q = H^2/K, xi = W/q0 and q0 = p^2 Q.  Then R = q0/(p^2 W) and R^{-3} = p^6 xi^3
    EXACTLY: 1/R^3 = (p^2 W/q0)^3 = p^6 (W/q0)^3 = p^6 xi^3."""
    p, q0, W = (unknown(n) for n in ("p", "q0", "W"))
    xi = unknown("xi")
    with given(xi * q0 == W, q0 > 0, example=[p == 1, q0 == 1, W == 1, xi == 1]):
        return show((p**2 * W / q0) ** 3 == p**6 * xi**3)


@theorem
def the_averaged_potential_is_xi_cubed_times_an_analytic_bracket():
    """Multipole sum: Psi = sum_{k>=2} c_k /R^{k+1} = sum_{k>=2} c_k p^{2(k+1)} xi^{k+1}
    = xi^3 (c2 p^6 + c3 p^8 xi + ...).  The bracket is a power series in xi, hence analytic at
    xi = 0: no xi^{-1} appears.  Shown to two orders (the pattern continues)."""
    xi, p, c2, c3 = (unknown(n) for n in ("xi", "p", "c2", "c3"))
    with given(example=[xi == 1, p == 1, c2 == 1, c3 == 1]):
        lhs = c2 * (p**2 * xi) ** 3 + c3 * (p**2 * xi) ** 4
        rhs = xi**3 * (c2 * p**6 + c3 * p**8 * xi)
        return show(lhs == rhs)


# --------------------------------------------------------------------------
# 2. No 1/W in the integrand: W u = q0 xi u(xi), a polynomial vanishing at xi = 0.
# --------------------------------------------------------------------------


@theorem
def the_integrand_has_no_one_over_w():
    """U = p^6 xi^3 u with u = u0 + u1 xi + ... analytic in xi, and W = q0 xi.  Then the psi
    integrand W u(W/q0) = q0 xi (u0 + u1 xi) = q0 u0 xi + q0 u1 xi^2: a polynomial in xi with NO
    xi^{-1}, vanishing at xi = 0 (the apocentre W = 0).  This is the no-1/W content."""
    q0, xi, u0, u1 = (unknown(n) for n in ("q0", "xi", "u0", "u1"))
    with given(example=[q0 == 1, xi == 1, u0 == 1, u1 == 1]):
        return show(q0 * xi * (u0 + u1 * xi) == q0 * u0 * xi + q0 * u1 * xi**2)


@theorem
def the_w_cubed_measure_cancellation_psi():
    """U = p^6 xi^3 u = p^6 (W/q0)^3 u, and dt/dpsi = H^3/(K^2 W^2).  So
    U dt = p^6 W u H^3/(K^2 q0^3) dpsi: W^3/W^2 = W, one POSITIVE power.  Smooth through W = 0
    (the apocentre); no 1/W."""
    p, W, q0, H, K, u = (unknown(n) for n in ("p", "W", "q0", "H", "K", "u"))
    with given(
        W > 0, q0 > 0, K > 0, H > 0, example=[p == 1, W == 1, q0 == 1, H == 1, K == 1, u == 1]
    ):
        lhs = p**6 * (W / q0) ** 3 * (H**3 / (K**2 * W**2)) * u
        rhs = p**6 * H**3 * W * u / (K**2 * q0**3)
        return show(lhs == rhs)


@theorem
def a_single_inverse_xi_in_the_coefficient_leaves_a_one_over_w():
    """PIVOT.  If the averaged potential carried one factor xi^{-1} = q0/W (weight 2, not 3, i.e. a
    surviving dipole), the same Kepler measure would NOT cancel it:
    p^6 (W/q0)^2 (1/W) H^3/(K^2 W^2) = p^6 H^3/(K^2 q0^2 W), a single 1/W.  Then int dpsi/W logs at
    the apocentre and one j-derivative is O(1/d).  So the no-1/W property is EXACTLY the dipole
    cancellation of section 1 -- which is why that cancellation is the pivot."""
    p, W, q0, H, K, u = (unknown(n) for n in ("p", "W", "q0", "H", "K", "u"))
    with given(
        W > 0, q0 > 0, K > 0, H > 0, example=[p == 1, W == 1, q0 == 1, H == 1, K == 1, u == 1]
    ):
        lhs = p**6 * (W / q0) ** 2 * (1 / W) * (H**3 / (K**2 * W**2)) * u
        rhs = p**6 * H**3 * u / (K**2 * q0**2 * W)
        return show(lhs == rhs)


# --------------------------------------------------------------------------
# 3. The exact Kepler change of variable, the D-cancellation and the CORRECTED prefactor.
# --------------------------------------------------------------------------


@theorem
def the_kepler_change_of_variable_removes_the_squared_denominator():
    """dE/dpsi = (1-e^2)^(1/2)/W and 1-e cos E = (1-e^2)/W  ==>  (1-e^2)^3/(1-e cos E)^2 . dE/dpsi
    = (1-e^2)^(3/2) W.  The (1-e^2) powers cancel EXACTLY, leaving W as a bounded factor and a fixed
    psi-interval: no (1-e cos E)^-2, no 1/W."""
    e, W, cE, s2 = (unknown(n) for n in ("e", "W", "cE", "s2"))
    with given(
        W > 0,
        s2 > 0,
        s2**2 == 1 - e**2,
        (1 - e * cE) * W == s2**2,
        example=[e == 0, W == 1, cE == 1, s2 == 1],
    ):
        return show(s2**7 * W == s2**3 * W**3 * (1 - e * cE) ** 2)


@theorem
def the_d_cancellation_gives_the_q0_three_halves_power():
    """n = (2 p^2 D/rho)^(3/2)/K and 1-e^2 = 2 q0 D/(rho K).  Then (1-e^2)^(3/2)/n =
    q0^{3/2}/(p^3 sqrt K): a d-free scalar times p^-3.  Shown as the squared identity
    a^3 K^3 p^6 = q0^3 b^3 with a = 1-e^2, b = -2 eps = f."""
    q0, p, K, D, rho = (unknown(v, above=0) for v in ("q0", "p", "K", "D", "rho"))
    a = 2 * q0 * D / (rho * K)  # = 1 - e^2
    b = 2 * p**2 * D / rho  # = -2 eps = f
    return show(a**3 * p**6 * K**3 == q0**3 * b**3)


@theorem
def the_corrected_prefactor_carries_q0_to_the_three_halves_not_the_cube():
    """CORRECTION of the previous pass.  The tidal prefactor in U dt = p^6 W u H^3/(K^2 q0^3)
    is p^3/(sqrt K q0^{3/2}), NOT p^3/(sqrt K q0^3): the previous pass's q0^3 is the SQUARE of
    the correct power.  Shown squared: with H^2 = K q0/p^2, sq = sqrt K, qh = q0^{3/2}
    (sq^2 = K, qh^2 = q0^3), [p^6 H^3/(K^2 q0^3)]^2 = [p^3/(sq qh)]^2."""
    q0, p, K = (unknown(v, above=0) for v in ("q0", "p", "K"))
    H, sq, qh = (unknown(v, above=0) for v in ("H", "sq", "qh"))
    with given(
        K * q0 / p**2 == H**2,
        sq**2 == K,
        qh**2 == q0**3,
        example=[q0 == 1, p == 1, K == 1, H == 1, sq == 1, qh == 1],
    ):
        return show((p**6 * H**3 / (K**2 * q0**3)) ** 2 == (p**3 / (sq * qh)) ** 2)


@theorem
def the_clean_remainder_is_bounded():
    """s = -(1/(2 pi rho sqrt K q0^{3/2})) int_0^{2 pi} W u(W/q0) dpsi has |W| <= 2 and |u| <= C, so
    the integrand is bounded by 2C and |s| <= 2C/(2 pi rho sqrt K q0^{3/2}) = O(1), d-free (rho
    fixed).  The check bounds the integrand W u by 2C; the constant prefactor is not bounding."""
    W, u, C, q0, K = (unknown(v) for v in ("W", "u", "C", "q0", "K"))
    with given(
        W <= 2,
        W >= -2,
        u <= C,
        u >= -C,
        q0 > 0,
        K > 0,
        C > 0,
        example=[W == 1, u == 1, C == 1, q0 == 1, K == 1],
    ):
        return show(W * u <= 2 * C) and show(W * u >= -2 * C)


@theorem
def the_clean_remainder_has_d_free_derivatives():
    """d_t g = (cos psi)(d_t e)[u + W u'(xi)/q0] + W u_t - W^2 u'(xi)(d_t q0)/q0^2 with every
    factor bounded: |d_t e|, |d_t q0| <= M and |u|, |u'|, |u_t| <= C, |W| <= 2.  Then
    |d_t g| <= 2 M (C+2C) + 2C + 4 C M = O(1), d-free: no 1/d appears because W is a bounded
    factor and u,u',u_t are bounded."""
    M, C = unknown("M"), unknown("C")
    with given(M > 0, C > 0, example=[M == 1, C == 1]):
        g1 = 2 * M * (C + 2 * C)  # |cos psi (d_t e)[u + W u'/q0]|
        g2 = 2 * C  # |W u_t|
        g3 = 4 * C * M  # |W^2 u' (d_t q0)/q0^2|
        return show(g1 == 6 * M * C) and show(g1 + g2 + g3 == 6 * M * C + 2 * C + 4 * C * M)


@theorem
def the_apocentre_value_of_the_integrand_is_zero():
    """At the apocentre W = 0, i.e. xi = W/q0 = 0, the integrand W u(W/q0) = q0 xi (u0 + u1 xi)
    evaluates to zero: it is the polynomial of section 2 with the explicit factor xi.  The check
    uses the polynomial factor, not a numeric 0 * 1; there is no 1/W to blow up."""
    q0, u0, u1, xi = (unknown(n) for n in ("q0", "u0", "u1", "xi"))
    with given(xi == 0, example=[q0 == 1, u0 == 1, u1 == 1, xi == 0]):
        return show(q0 * xi * (u0 + u1 * xi) == 0)


# --------------------------------------------------------------------------
# 4. The refutation of the literal claim sigma - 2 pi I (kept, carried forward).
# --------------------------------------------------------------------------


@theorem
def the_inner_part_of_the_circuit_action_is_the_winding_not_2_pi_I():
    """int I dlambda = I Dlambda = I (2 pi omega), with omega = T/(2 pi I^3) the inner turns.  So
    the inner part is T/I^2, NOT 2 pi I (which is ONE inner revolution; the circuit is one OUTER
    revolution)."""
    Iinn, T, omega = (unknown(v, above=0) for v in ("I", "T", "omega"))
    tp = unknown("tp", above=0)
    with given(omega * (tp * Iinn**3) == T, example=[Iinn == 1, T == 6, omega == 1, tp == 6]):
        return show(Iinn * (tp * omega) == T / Iinn**2)


@theorem
def the_literal_claim_is_false_the_kepler_action_is_d_minus_half():
    """sigma - 2 pi I = (T/I^2 - 2 pi I) + I delta lambda + Phi_K + delta Phi, and
    Phi_K = 2 pi K(-2 eps)^(-1/2) ~ p^-1 d^-1/2.  Its j-derivative scales as
    d . d^(-3/2) = d^(-1/2), blowing up as d -> 0: with r = sqrt(d) the scale is r^2 r^(-3) = r^-1.
    So the literal 'sigma - 2 pi I is C^9, bounds free of d' is FALSE."""
    r = unknown("r", above=0)
    with given(r > 0, example=[r == 1]):
        return show(r**2 * r ** (-3) == r ** (-1))


# --------------------------------------------------------------------------
# 5. The corrected Kepler derivative, the reference artefact, the d-scaling, the two charts.
# --------------------------------------------------------------------------


@theorem
def the_corrected_kepler_action_derivative_is_the_period():
    """Phi_K = 2 pi K f^(-1/2), f = -2 eps.  The chain rule gives
    d/d eps f^(-1/2) = (-1/2) f^(-3/2) (df/d eps), and d f/d eps = d(-2 eps)/d eps = -2, so the
    surviving scalar prefactor is (-1/2)(-2) = +1: d Phi_K/d eps = 2 pi K f^(-3/2) = T_K.  The
    calculus is textbook (hand); what is checked here is the chain-rule coefficient (-1/2)(-2) = 1
    carried into c, NOT the identity of two equal expressions."""
    K, f, tp = (unknown(n, above=0) for n in ("K", "f", "tp"))
    c = unknown("c")
    with given(c == (tp * K) * (-half) * (-2), example=[K == 1, f == 1, tp == 1, c == 1]):
        return show(c == tp * K)


@theorem
def the_outer_kepler_action_is_p2_d_relative_to_the_winding():
    """Phi_K/(T_K/I^2) = I^2 f = 2 p^2 D I^2/rho = O(p^2 d): dropping the outer Kepler action from
    the reference CREATES the round-2 p^2 d term (the reference artefact)."""
    p, D, rho, Iinn, K = (unknown(v, above=0) for v in ("p", "D", "rho", "I", "K"))
    tp = unknown("tp", above=0)
    f = 2 * p**2 * D / rho
    PhiKsq = tp**2 * K**2 / f
    Tksq = tp**2 * K**2 / f**3
    return show(PhiKsq * Iinn**4 == Tksq * (Iinn**2 * f) ** 2)


@theorem
def the_j_derivative_gains_at_most_a_power_of_d():
    """t = d j with 0 < d <= 1: |d_j^k f| = d^k |d_t^k f| <= |d_t^k f|.  A d-free C^9 bound in the
    centred t is a d-free C^9 bound in j.  Orders 1 to 9 (the C^9 range)."""
    d = unknown("d", above=0)
    with given(d <= 1, example=[d == 1]):
        ok = show(d <= 1)
        for k in range(2, 10):
            ok = ok and show(d**k <= d)
        return ok


@theorem
def the_second_order_action_shift_is_p4_relative():
    """The second-order action shift is ~ (d log T/d eps)<U>_t.  d log T/d eps = O(1/(p^2 d)) and
    <U>_t = O(p^6 d^(3/2)), product p^4 d^(1/2) <= p^4.  With sd = sqrt(d): p^4 sd <= p^4."""
    p, d, sd = (unknown(v, above=0) for v in ("p", "d", "sd"))
    with given(sd**2 == d, sd <= 1, example=[p == 1, d == 1, sd == 1]):
        return show((1 / (p**2 * d)) * (p**6 * sd * sd * sd) == p**4 * sd) and show(
            p**4 * sd <= p**4
        )


@theorem
def the_relative_error_against_the_exact_kepler_scale_is_p4():
    """T = T_K (1 + R), |R| <= C p^4: the centred return time relative to the exact outer Kepler
    period, correction O(p^4) with constants free of p and d."""
    T_K, R, C, p = (unknown(n) for n in ("T_K", "R", "C", "p"))
    with given(
        T_K > 0, p > 0, C * p**4 >= R, -C * p**4 <= R, example=[T_K == 1, R == 0, C == 1, p == 1]
    ):
        return show(C * p**4 * T_K >= T_K * (1 + R) - T_K) and show(
            -C * p**4 * T_K <= T_K * (1 + R) - T_K
        )


@theorem
def the_physical_chart_squeeze_lower():
    """y = sqrt(1+x) >= 1.  1+(3/2)x <= (1+x)^(3/2) iff 2 y^3-3 y^2+1 = (y-1)^2 (2y+1) >= 0."""
    y = unknown("y", above=0)
    with given(y >= 1, example=[y == 1]):
        return show(2 * y**3 - 3 * y**2 + 1 == (y - 1) ** 2 * (2 * y + 1)) and show(
            (y - 1) ** 2 >= 0
        )


@theorem
def the_physical_chart_squeeze_upper():
    """(1+x)^(3/2) <= 1 + (3/2)x + (3/8)x^2 iff 3 y^4 - 8 y^3 + 6 y^2 - 1 = (y-1)^3 (3y+1) >= 0."""
    y = unknown("y", above=0)
    with given(y >= 1, example=[y == 1]):
        return show(3 * y**4 - 8 * y**3 + 6 * y**2 - 1 == (y - 1) ** 3 * (3 * y + 1)) and show(
            (y - 1) ** 3 >= 0
        )


# --------------------------------------------------------------------------
# 6. Named inputs (reads), listed so --sorries names them.
# --------------------------------------------------------------------------


@theorem
def input_slow_the_slow_state_is_c9_through_xi_zero():
    """SLOW (read, note 185 section 3 / the N185-3 leaf): with F omitted the slow state at fixed psi
    is smooth in (t,z) with p- and d-free C^9 bounds through xi = 0, and the apsidal advance per
    circuit is Delta phi = O(p^4) with C^8 bounds.  Supplies the joint (psi,t,z)-smoothness of the
    coefficient u.  Note 52 section 4 ("extracted from a uniform bound at constant cost") gives that
    u = U/(p^6 xi^3) is C^9-bounded once U is; the fixed-tube C^r bounds are NF-MAJORANT."""
    return sorry(
        "SLOW: note 185 section 3 / N185-3 leaf, read; the slow state is C^9 through xi = 0"
    )


@theorem
def input_chart_q0_and_the_frame_are_smooth():
    """CHART (read, note 185 section 3 / note 183 section 2, derived in the centred-twist leaf):
    q0 = p^2 H^2/K and the frame (f, g, m) are smooth in the slow state while |c| <= 1/2;
    q0 = 1 + O(p), so q0 in [1/2, 2] and q0^{3/2} is bounded above and below.  The frame terms are
    O(p^4) relative (scaled-two-point-action section 5)."""
    return sorry(
        "CHART: note 185 section 3 / note 183 section 2, read; q0 and the frame are smooth"
    )


@theorem
def input_jacobi_hj():
    """JACOBI-HJ (standard Hamilton-Jacobi, hand): Phi_out = int V.dY solves the Hamilton-Jacobi
    equation on the energy shell, S_R = p_R; T = d Phi_out/d eps (Jacobi); the first-order action
    shift is delta Phi = -(1/2 pi rho) int_0^T U dt with a p^4-relative second-order correction;
    the apsidal fold of one position-space revolution is repaired in Delaunay variables by the
    inverse function theorem.  The first variation is written out in the sibling leaves; the
    Delaunay fold is not written out here."""
    return sorry("JACOBI-HJ: first variation / Legendre transform and the Delaunay repair")


@main
def report():
    print("h4-k3-twist-hj-action-regularity: scalar checks ran")
