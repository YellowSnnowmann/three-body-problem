"""Scalar and geometric checks for lemma h4-k3-twist-kepler-factoring (see the .md next to it).

The lemma is the scalar core of the S2 route (Hamilton-Jacobi two-point return action): the
circuit action factors its exact Kepler part out, the inner angle increment is the circuit time
over I^3 plus the tidal part, the mean of (1 + e_f cos psi)^(-2) is exactly (1 - e_f^2)^(-3/2),
and hence the leading term is 2 pi Omega_0(t) for the return time T and (K/I^3)(rho/(2D))^(3/2)
for the turns omega, with the O(p^4) error a *scalar* correction and no derivative of 1/W.

Two corrections of the task's wording are carried and checked here:

  C1  The circuit action does NOT split into "2 pi I plus a remainder R_K = O(p^4) relative".
      The inner part is the winding I Dlam = T/I^2 + I dlam (order T ~ p^-3 d^-3/2), not the
      O(1) quantity 2 pi I; the outer Kepler action 2 pi J = Phi_K is a third, d-singular term.
      The exact split is W = I Dlam + Phi_K + dPhi; Wred = dPhi = p^3 s is O(p^4) relative to
      the FULL Kepler action, not to 2 pi I.  (Refutation: the_literal_kepler_split_is_false.)
  C2  The return-time prefactor has no I^3: p^3 T = 2 pi K (rho/(2D))^(3/2).  A literal
      p^3 T = 2 pi (K/I^3)(rho/(2D))^(3/2) is false (the I^3 cancels).

This pass derives (rather than reads) the xi^3 divisibility of the averaged potential, so the
previous pass's blanket read U-A is split: its *divisibility* half is proved in section 5 of the
.md (the dipole cancellation of the note-95 potential) and here by
the_monopole_and_dipole_of_the_two_offsets_cancel, the_quadrupole_coefficient_is_nu and
the_coupling_is_xi_cubed.  What remains a read is only the *C^9 quotient bound* on the tidal
coefficient (the normal-form remainder), carried by the named sorry U-CK below.

This file checks scalar, polynomial and geometric-power content only: the inner Kepler
action/period, the exact angle-increment identity, the outer Kepler action and its period, the
monopole/dipole cancellation and the quadrupole coefficient, the xi^3 power of the coupling, the
total-derivative and Kepler-anomaly routes to the Kepler mean, the exact prefactor assembly, the
cancellation of I^3 in T, the exact three-term split, the refutation scale, the W^3 W^-2 = W
cancellation, the 1/W counter-model ratio, the psi-clock factoring, the pole-free eccentricity
ratio, the reciprocal-power bound, the frozen-denominator floor, the multiplicative-correction
scale, the d-scaling of j-derivatives and the physical-chart squeeze.  It proves no dynamics and
no integral.

Joins made by reading (no program checks them); each is a named sorry at the foot:

  U-CK     note 52 sections 3 and 4 (through the weight-class sibling): the tidal quotient
           u = U/(p^6 xi^3) of the F-free averaged potential has |D^alpha u| <= C_alpha for
           |alpha| <= 9 in the section data (t, z), with C_alpha free of p and d, and U is free
           of the inner longitude.  The DIVISIBILITY (U = p^6 xi^3 u) is proved in the .md §5
           and by the coupling theorems here; only the quotient C^9 bound is a read.
  CHART    note 185 section 3: q0 = p^2 H^2/K and the frame (f,g,m) smooth in the slow state for
           |c| <= 1/2; q0 = 1 + O(p), q0 >= 1/2.
  N185-3   note 185 section 3 (reduced by r3-k3-twist-N185-3): the F-free slow flow at fixed psi
           is smooth in the section data (t,z) with p- and d-free bounds through xi = 0;
           the apsides move by O(p^4) per circuit, so the circuit's psi-range differs from
           2 pi by ||Delta phi||_{C^8} <= C p^4.
  KEPLER-CLOSED  textbook/quoted (hj-action-regularity): Phi = int_gamma V.dY = 2 pi L + dPhi,
           L = K (-2 eps)^(-1/2), Phi_K = 2 pi L; d Phi_K/d eps = 2 pi K (-2 eps)^(-3/2) = T_K.
  JACOBI-HJ      standard HJ, hand (hj-action-regularity): T = d Phi/d eps; the first-order tidal
           shift is dPhi = - int_0^T U dtime; the apsidal fold is repaired in Delaunay variables.
  FORCED   note 185 (6), quoted: restoring F changes the action, T, omega and the map in C^8 by
           C eps^(-B) exp(-b0/p^3); on the H6 range with a (B - 3/2) < b0 this is below O(p^4).

No float is used.  Only scalar and polynomial identities and bounds are checked here.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# 1. (K1) and (K2): the inner Kepler action, its period, the angle increment
# ---------------------------------------------------------------------------


@theorem
def the_inner_kepler_action_is_exact_and_gives_the_inner_period():
    """Pure inner Kepler, H = -1/(2 I^2).  The abbreviated action over one revolution of lambda
    is W = 2 pi I (tp = 2 pi): linear in I with I-derivative the constant tp, so the singular
    factor is exact and nondegenerate.  dI/dE = I^3, so the chain rule gives the inner period
    T = dW/dE = tp I^3 (Kepler's third law for the inner pair)."""
    Ia, dW, dI, T, tp = (unknown(v) for v in ("Ia", "dW", "dI", "T", "tp"))
    with given(
        tp > 0,
        Ia > 0,
        dW == tp,
        dI == Ia**3,
        dW * dI == T,
        example=[tp == 6, Ia == 1, dW == 6, dI == 1, T == 6],
    ):
        return show(tp * Ia**3 == T) and show(T > 0) and show(dW == tp)


@theorem
def the_angle_increment_is_the_circuit_time_over_the_action_cube_plus_the_tidal_part():
    """On the F-free shell I is constant (U has no inner longitude), so
    dlambda/dt = dE/dI = 1/I^3 + dU/dI.  Integrating over the circuit of time T:
    Dlam = T/I^3 + dlam, dlam = int (dU/dI) dt.  With Dlam = tp omega this is
    T = tp I^3 omega - I^3 dlam exactly: the I^3 belongs to the turns, not to the time."""
    Dlam, T, Ia, dlam, om, tp = (unknown(v) for v in ("Dlam", "T", "Ia", "dlam", "om", "tp"))
    with given(
        Ia > 0,
        tp > 0,
        Dlam * Ia**3 == T + dlam * Ia**3,
        Dlam == tp * om,
        example=[Ia == 1, T == 6, Dlam == 6, dlam == 0, om == 1, tp == 6],
    ):
        return show(tp * Ia**3 * om - Ia**3 * dlam == T) and show(T + dlam * Ia**3 == Dlam * Ia**3)


@theorem
def the_tidal_angle_part_is_p4_relative():
    """By U-A |dU/dI| <= C p^4, so |dlam| <= C p^4 T and the relative size
    |dlam|/(T/I^3) = |dlam| I^3/T <= C p^4 I^3 <= 8 C p^4 (I = 1 + O(p^2), I <= 2)."""
    Cp4, Ia, dlam, T = (unknown(v, above=0) for v in ("Cp4", "Ia", "dlam", "T"))
    with given(
        Ia <= 2,
        Cp4 > 0,
        T > 0,
        dlam <= Cp4 * T,
        example=[Cp4 == 1, Ia == 1, dlam == 1, T == 1],
    ):
        return show(dlam * Ia**3 <= 8 * Cp4 * T) and show(dlam * Ia**3 / T <= 8 * Cp4)


# ---------------------------------------------------------------------------
# 2. (K4): the outer Kepler action and the return time
# ---------------------------------------------------------------------------


@theorem
def the_outer_kepler_action_is_exact_and_gives_the_return_time():
    """Outer Kepler at energy eps < 0, parameter K.  Action variable L = K (-2 eps)^(-1/2),
    abbreviated action Phi_K = tp L, so the return time is T_K = d Phi_K/d eps =
    tp K (-2 eps)^(-3/2) (Kepler's third law).  With u = (-2 eps)^(-1/2), u^2 (-2 eps) = 1 and
    T_K = tp K u^3, hence T_K^2 (-2 eps)^3 = (tp K)^2."""
    eps, K, T, tp, u = (unknown(v) for v in ("eps", "K", "T", "tp", "u"))
    with given(
        K > 0,
        eps < 0,
        tp > 0,
        u > 0,
        u * u * (-2 * eps) == 1,
        tp * K * u**3 == T,
        example=[K == 1, -exact("1/2") == eps, tp == 6, u == 1, T == 6],
    ):
        return show((tp * K) ** 2 == T * T * (-2 * eps) ** 3) and show(T > 0)


@theorem
def the_outer_kepler_period_matches_the_twist_prefactor():
    """With F = U = 0, H_out = -p^2 D, so -2 eps = 2 p^2 D / rho.  Then the outer Kepler period
    gives p^3 T_K = tp K (rho/(2D))^(3/2): squared, (p^3 T_K)^2 (2D/rho)^3 = (tp K)^2.  The same
    (rho/(2D))^(3/2) is the exact prefactor of the turns."""
    p, rho, D, K, T, tp, u = (unknown(v, above=0) for v in ("p", "rho", "D", "K", "T", "tp", "u"))
    with given(
        p > 0,
        rho > 0,
        D > 0,
        u * u * (2 * p * p * D / rho) == 1,
        tp * K * u**3 == T,
        example=[p == 1, rho == 2, D == 1, K == 1, T == 6, tp == 6, u == 1],
    ):
        return show((tp * K) ** 2 == T * T * (2 * p * p * D / rho) ** 3) and show(
            (tp * K) ** 2 == (p**3 * T) ** 2 * (2 * D / rho) ** 3
        )


# ---------------------------------------------------------------------------
# 3. (K3): the exact Kepler mean, three routes
# ---------------------------------------------------------------------------


@theorem
def the_half_angle_reduction_gives_the_base_mean():
    """With t = tan(psi/2), 1 + e cos psi = ((1+e) + (1-e) t^2)/(1 + t^2).  The circle integral of
    1/W is 2 int_R dt/((1+e) + (1-e) t^2) = 2 pi/(a b) with a^2 = 1+e, b^2 = 1-e, ab = sqrt(1-e^2).
    Hence mean(1/W) = (1 - e^2)^(-1/2): squared, mean(1/W)^2 (1 - e^2) = 1.  (The arctan integral
    int_R dt/(a^2 + b^2 t^2) = pi/(a b) is standard calculus, shown by hand in the md.)"""
    e = unknown("e")
    a, b, m1, tp = (unknown(v, above=0) for v in ("a", "b", "m1", "tp"))
    with given(
        e >= 0,
        e < 1,
        a * a == 1 + e,
        b * b == 1 - e,
        tp > 0,
        m1 * a * b == tp,
        example=[e == 0, a == 1, b == 1, m1 == 1, tp == 1],
    ):
        return show(a * a * b * b == 1 - e * e) and show(m1 * m1 * (1 - e * e) == tp * tp)


@theorem
def the_total_derivative_identity_for_the_kepler_mean():
    """W = 1 + e x (x = cos psi, y = sin psi).  Then (1 - e^2)/W^2 = 1/W - e (y/W)'.  The content
    is the polynomial identity (1 - e^2) = W - e (e + x), since W^2 (y/W)' = e + x.  (The total
    derivative e (y/W) integrates to zero around the circle.)"""
    e, x = unknown("e"), unknown("x")
    with given(example=[e == 0, x == 0]):
        w = 1 + e * x
        return show(w - e * (e + x) == 1 - e * e)


@theorem
def the_kepler_mean_of_w_inverse_square_is_exact():
    """Let m1 = mean(1/W_f), m2 = mean(1/W_f^2).  The total-derivative identity gives
    (1 - e^2) m2 = m1, and the half-angle reduction gives m1^2 (1 - e^2) = 1.  Then
    m2^2 (1 - e^2)^3 = 1, i.e. mean(1/W_f^2) = (1 - e_f^2)^(-3/2) exactly."""
    e, m1, m2 = unknown("e"), unknown("m1", above=0), unknown("m2", above=0)
    with given(
        e >= 0,
        e < 1,
        (1 - e * e) * m2 == m1,
        m1 * m1 * (1 - e * e) == 1,
        example=[e == 0, m1 == 1, m2 == 1],
    ):
        return show(m2 * m2 * (1 - e * e) ** 3 == 1) and show(m1 == (1 - e * e) * m2)


@theorem
def the_kepler_anomaly_substitution_gives_the_mean():
    """Second route to (K3), by the eccentric anomaly as the note says ("by the Kepler period").
    Kepler: W = 1 + e cos psi = (1-e^2)/(1 - e cos E), and dE/dpsi = (1-e^2)^(1/2)/W.  Hence
    dpsi/W^2 = dE (1 - e cos E)/(1-e^2)^(3/2); integrating E over [0, 2 pi] (the cos E term has
    mean zero) gives mean(1/W^2) = (1-e^2)^(-3/2).  The algebraic content of the substitution is
    the identity checked here."""
    e, ec, w = unknown("e"), unknown("ec"), unknown("w", above=0)
    with given(w * (1 - e * ec) == 1 - e * e, example=[e == 0, ec == 1, w == 1]):
        return show(w * w * (1 - e * ec) == (1 - e * e) * w) and show((1 - e * e) / w == 1 - e * ec)


# ---------------------------------------------------------------------------
# 4. (D1): the exact geometric xi^3 divisibility of the coupling (derived)
# ---------------------------------------------------------------------------


@theorem
def the_monopole_and_dipole_of_the_two_offsets_cancel():
    """With Y = R N, z = q/R, |N| = 1, the note-95 potential reads
    Psi = lam p^2 xi [ alpha/|N+beta z| + beta/|N-alpha z| - 1 ].
    Legendre: 1/|N+w| = 1 - N.w + (3(N.w)^2 - |w|^2)/2 + O(|w|^3).  Monopole: alpha+beta-1 = 0.
    Dipole: -alpha beta + beta alpha = 0 (a ring identity).  This is what makes the leading term
    O(p^6 xi^3) rather than O(p^4 xi^2): had the dipole not cancelled the xi^3 divisibility would
    fail (the k3 pivot)."""
    al, be = unknown("al"), unknown("be")
    with given(al + be == 1, example=[al == exact("1/2"), be == exact("1/2")]):
        return show(al + be - 1 == 0) and show(-al * be + be * al == 0)


@theorem
def the_quadrupole_coefficient_is_nu():
    """The quadratic Legendre terms sum to nu r^2 P2(N.qhat)/R^2, coefficient nu = alpha beta:
    alpha beta^2 + beta alpha^2 = alpha beta (alpha + beta) = nu.  This is the leading surviving
    term of Psi, the one U-A / the twist is built on."""
    al, be = unknown("al"), unknown("be")
    with given(al + be == 1, example=[al == exact("1/3"), be == exact("2/3")]):
        return show(al * be * be + be * al * al == al * be)


@theorem
def the_coupling_is_xi_cubed():
    """|z| = r/R = r p^2 xi, so the leading term p^2 xi |z|^2 = r^2 p^6 xi^3 is exactly xi^3 times
    a bounded coefficient, and the next term p^2 xi |z|^3 = r^3 p^8 xi^4 = xi^3 (r^3 p^8 xi) is
    xi^3 times an extra positive power of xi.  Hence Psi = p^6 xi^3 (lam nu r^2 P2 + O(p^2 xi)):
    xi^3 is divisible exactly, no xi^-1 appears, and the division is by xi^3 not by W."""
    xi, r, p = (unknown(v, above=0) for v in ("xi", "r", "p"))
    with given(example=[xi == 1, r == 1, p == 1]):
        z = r * p**2 * xi
        return show(p**2 * xi * z**2 == r**2 * p**6 * xi**3) and show(
            p**2 * xi * z**3 == r**3 * p**8 * xi**4
        )


# ---------------------------------------------------------------------------
# 5. (K5): the exact split of the circuit action, and the refutation of "2 pi I + R_K"
# ---------------------------------------------------------------------------


@theorem
def the_circuit_action_split():
    """The circuit action is exactly W = I Dlam + Phi_K + dPhi, with Dlam = tp omega the inner
    winding and Phi_K the outer Kepler action.  The inner part is the WINDING I Dlam = tp I omega,
    not tp I: I Dlam - tp I = tp I (omega - 1)."""
    W, Ia, Dlam, PhiK, dPhi, tp, om = (
        unknown(v) for v in ("W", "Ia", "Dlam", "PhiK", "dPhi", "tp", "om")
    )
    with given(
        Ia * Dlam + PhiK + dPhi == W,
        Dlam == tp * om,
        Ia > 0,
        tp > 0,
        example=[W == 5, Ia == 1, Dlam == 2, PhiK == 1, dPhi == 2, tp == 2, om == 1],
    ):
        return show(W - Ia * Dlam - PhiK - dPhi == 0) and show(
            Ia * Dlam - tp * Ia == Ia * tp * (om - 1)
        )


@theorem
def the_literal_kepler_split_is_false():
    """The literal "W - tp I = O(p^4)" is false.  The inner winding I Dlam is O(T) with
    T ~ p^-3 d^-3/2, while tp I = O(1); the difference is O(T), not O(p^4).  Scale check with
    r = sqrt(d): T = p^-3 r^-3, and for p < 1, r < 1, T > 1 and T > p^4, so a p^4 relative bound
    of an O(1) quantity cannot hold."""
    p, r, T = unknown("p", above=0), unknown("r", above=0), unknown("T", above=0)
    with given(
        p < 1,
        r < 1,
        p ** (-3) * r ** (-3) == T,
        example=[p == exact("1/2"), r == exact("1/2"), T == 64],
    ):
        return show(T > 1) and show(p**4 < T)


@theorem
def the_tidal_remainder_is_p4_relative_to_the_full_kepler_action():
    """Wred = dPhi = p^3 s with s = O(1) absolute, while the full Kepler action I Dlam + Phi_K is
    O(T) ~ p^-3 d^-3/2.  So Wred/(Kepler) = O(p^6 d^(3/2)) <= O(p^4): the tidal remainder IS
    O(p^4) relative -- but relative to the full Kepler action, not to tp I.  Order count:
    p^6 d^(3/2) <= p^4 for p <= 1, d <= 1."""
    p, d, Wred, Kep = (unknown(v, above=0) for v in ("p", "d", "Wred", "Kep"))
    with given(
        p <= 1,
        d <= 1,
        Wred <= p**6 * Kep,
        example=[p == 1, d == 1, Wred == 1, Kep == 1],
    ):
        return show(Wred <= p**4 * Kep)


@theorem
def the_w_cubed_measure_cancellation():
    """The action integrand U dtime = (p^3/sqrt K) W u/q0^(3/2) d psi: the xi^3 = (W/q0)^3 meets
    the outer clock 1/W^2, and W^3 / W^2 = W, one POSITIVE power of W.  No 1/W survives."""
    W = unknown("W")
    with given(W > 0, example=[W == 1]):
        return show(W**3 * W ** (-2) == W) and show(W**3 * W ** (-2) > 0)


@theorem
def a_one_over_w_correction_would_cost_the_inverse_width():
    """The failure mode of the pivot, exactly.  mean(1/W^n) = c_n (1-e^2)^(1/2-n).  If the tidal
    coefficient carried a xi^-1 = q0/W (u = g/W) the psi-integrand would carry a single 1/W^3 in
    place of the bounded W u/W^2, and the relative error would be mean(1/W^3)/mean(1/W^2) =
    (c_3/c_2)(1-e^2)^(-1) = O(1/d) (c_1 = c_2 = 1, c_3 = 1+e^2/2).  Exponent:
    (1/2 - 3) - (1/2 - 2) = -1.  This is why the derived
    divisibility (no xi^-1) is what makes the centred error O(p^4) rather than O(p^4/d)."""
    return (
        show((exact("1/2") - 3) - (exact("1/2") - 2) == -1)
        and show(exact("1/2") - 3 == -exact("5/2"))
        and show(exact("1/2") - 2 == -exact("3/2"))
    )


# ---------------------------------------------------------------------------
# 6. (K6): the prefactor assembly and the psi-clock factoring
# ---------------------------------------------------------------------------


@theorem
def the_exact_prefactor_of_the_twist():
    """1 - e_f^2 = 2 q_f D/(rho K), and mean(1/W_f^2) = (1 - e_f^2)^(-3/2).  Then
    q_f^(3/2) mean(1/W_f^2) = (rho K/(2D))^(3/2): squared, q_f^3 m2^2 = (rho K/(2D))^3.  Divided
    by I^3 sqrt(K) this is (K/I^3)(rho/(2D))^(3/2), the exact prefactor of p^3 omega."""
    q, rho, K, D, m2 = (unknown(v, above=0) for v in ("q", "rho", "K", "D", "m2"))
    with given(
        1 - exact("2") * q * D / (rho * K) > 0,
        m2 * m2 * (exact("2") * q * D / (rho * K)) ** 3 == 1,
        example=[q == 1, rho == 1, K == 8, D == 1, m2 == 8],
    ):
        return show(q**3 * m2 * m2 == (rho * K / (2 * D)) ** 3)


@theorem
def the_return_time_prefactor_has_no_action_cube():
    """p^3 omega = (K/I^3) M with M = (rho/(2D))^(3/2), and T = tp I^3 omega.  Then p^3 T =
    tp K M: the I^3 cancels.  A literal K/I^3 in T would be wrong once t is large against p^2."""
    Ia, K, M, om, T, tp = (unknown(v) for v in ("Ia", "K", "M", "om", "T", "tp"))
    with given(
        Ia > 0,
        K > 0,
        M > 0,
        tp > 0,
        om * Ia**3 == K * M,
        tp * Ia**3 * om == T,
        example=[Ia == 1, K == 1, M == 1, om == 1, T == 6, tp == 6],
    ):
        return show(tp * K * M == T)


@theorem
def the_chart_ratio_t_over_D_is_one_plus_order_p_squared():
    """I = I_inf + x (x = p^2 t), D = t (I + I_inf)/(2 I^2 I_inf^2), so
    t/D = 2 I^2 I_inf^2/(I + I_inf).  Exactly
    t/D - I_inf^3 = I_inf^2 x (3 I_inf + 2 x)/(2 I_inf + x).
    With I_inf >= 1/2 this is at most (3/2) I_inf^2 x + I_inf x^2, so
    t/D = I_inf^3 (1 + O(p^2 t))."""
    Iinf, x = unknown("Iinf", above=0), unknown("x", above=0)
    with given(
        Iinf >= exact("1/2"),
        x > 0,
        example=[Iinf == 1, x == 1],
    ):
        Ii = Iinf + x
        t_over_D = 2 * Ii * Ii * Iinf * Iinf / (Ii + Iinf)
        return show(
            t_over_D - Iinf**3 == Iinf * Iinf * x * (3 * Iinf + 2 * x) / (2 * Iinf + x)
        ) and show(t_over_D - Iinf**3 <= exact("3/2") * Iinf * Iinf * x + Iinf * x * x)


@theorem
def the_time_integrand_factors_through_the_frozen_denominator():
    """EXACT_CHI gives dtime/dchi = q0^(3/2)/(sqrt(K) p^3 W^2) exactly (xi = W/q0).  In the psi
    clock, p^3 dT/dpsi = (q_f^(3/2)/sqrt K) W_f^(-2) F1 F2 F3 F4 with F1 = (q0/q_f)^(3/2),
    F2 = (W_f/W0)^2, F3 = (W0/W)^2, F4 = dchi/dpsi.  The only singular factor is the exact
    W_f^(-2); the algebra is the exact rearrangement, checked here in integer powers (squared)."""
    q, qf, w, wf = (unknown(v, above=0) for v in ("q", "qf", "w", "wf"))
    w0 = unknown("w0", above=0)
    with given(example=[q == 1, qf == 1, w == 1, wf == 1, w0 == 1]):
        return (
            show((q / qf) ** 3 * qf**3 == q**3)
            and show((wf / w0) ** 2 * (w0 / w) ** 2 == (wf / w) ** 2)
            and show(q**3 * wf**4 == qf**3 * (q / qf) ** 3 * (wf / w) ** 4 * w**4)
            and show((wf / w) ** 2 * w**2 == wf**2)
        )


@theorem
def the_frozen_weight_difference_factors_through_the_eccentricity_shift():
    """W0 = 1 + e0 x, W_f = 1 + e_f x (x = cos psi).  Then exactly
    W0^2 - W_f^2 = (e0 - e_f) x (2 + (e0 + e_f) x).  Hence (W_f - W0)/W0 = -(e0 - e_f) x / W0,
    the pole-free form: the division is by W0, not by W_f, and W0 >= W_f >= c d."""
    e0, ef, x = unknown("e0"), unknown("ef"), unknown("x")
    with given(example=[e0 == 0, ef == 0, x == 0]):
        w0 = 1 + e0 * x
        wf = 1 + ef * x
        return show(w0 * w0 - wf * wf == (e0 - ef) * x * (2 + (e0 + ef) * x)) and show(
            (wf - w0) == -(e0 - ef) * x
        )


@theorem
def the_eccentricity_ratio_over_the_frozen_weight_is_relative_p4():
    """|e0 - e_f| <= Cp4 d (from q0 - q_f = O(p^4) and D = O(d)), W0 >= c d (the floor), so
    |(W_f - W0)/W0| = |e0 - e_f| |x| / W0 <= Cp4 d/(c d) = Cp4/c.  The d cancels: the eccentricity
    shift is RELATIVE p^4, with no 1/d."""
    Cp4, c, dd, e0, ef, x, w0 = (
        unknown(v, above=0) for v in ("Cp4", "c", "dd", "e0", "ef", "x", "w0")
    )
    with given(
        e0 - ef <= Cp4 * dd,
        ef - e0 <= Cp4 * dd,
        w0 >= c * dd,
        x >= -1,
        x <= 1,
        example=[Cp4 == 1, c == 1, dd == 1, e0 == 1, ef == 1, x == 1, w0 == 1],
    ):
        top = (ef - e0) * x
        return (
            show(top <= Cp4 * dd)
            and show(-Cp4 * dd <= top)
            and show(top / w0 <= Cp4 / c)
            and show(-Cp4 / c <= top / w0)
        )


@theorem
def the_relative_derivative_of_the_frozen_reciprocal_power_stays_bounded():
    """W_f >= c d > 0 and |W_f'| <= k W_f (a bounded relative rate, from e_f' = O(d), W_f >= c d),
    so the s-derivative of W_f^(-1) is -W_f'/W_f^2, bounded by k/W_f, and that of W_f^(-2) is
    -2 W_f'/W_f^3, bounded by 2 k/W_f^2: differentiating the frozen reciprocal power keeps the
    SAME power of W_f.  No 1/W pole is created."""
    wf = unknown("wf", above=0)
    dwf, k = unknown("dwf"), unknown("k", above=0)
    with given(
        dwf <= k * wf,
        -k * wf <= dwf,
        example=[wf == 1, dwf == 0, k == 1],
    ):
        d1 = -dwf / wf**2
        d2 = -2 * dwf / wf**3
        return (
            show(d1 <= k / wf)
            and show(-k / wf <= d1)
            and show(d2 <= 2 * k / wf**2)
            and show(-2 * k / wf**2 <= d2)
        )


@theorem
def the_frozen_denominator_floor():
    """W_f = 1 + e_f cos psi with 0 <= e_f < 1.  Then W_f >= 1 - e_f, and
    1 - e_f^2 = (1 - e_f)(1 + e_f) <= 2 (1 - e_f), so W_f >= (1 - e_f^2)/2.  Since
    1 - e_f^2 = 2 q_f D/(rho K) is comparable to d, W_f >= c d.  This floor keeps every quotient
    by W_f bounded."""
    e, x = unknown("e"), unknown("x")
    with given(e >= 0, e < 1, x >= -1, x <= 1, example=[e == 0, x == 0]):
        w = 1 + e * x
        return show(1 - e * e <= 2 * w) and show(1 - e * e <= 2 * (1 - e))


@theorem
def the_multiplicative_correction_keeps_the_mean_scale():
    """A correction that enters as W_f^(-2) (1 + h) with |h| <= C p^4 perturbs the mean by at most
    C p^4 times the mean itself: |mean(W_f^(-2) h)| <= C p^4 mean(W_f^(-2)).  So the O(p^4) error
    is a scalar multiplicative correction, bounded by the same scale, with no extra negative power
    of W_f."""
    wf2, h, c, p4 = (unknown(v) for v in ("wf2", "h", "c", "p4"))
    with given(
        wf2 > 0,
        c > 0,
        p4 > 0,
        h <= c * p4,
        h >= -c * p4,
        example=[wf2 == 1, h == 0, c == 1, p4 == 1],
    ):
        return show(wf2 * h <= c * p4 * wf2) and show(-c * p4 * wf2 <= wf2 * h)


# ---------------------------------------------------------------------------
# 7. d-scaling and the physical chart
# ---------------------------------------------------------------------------


@theorem
def the_j_derivative_gains_at_most_a_power_of_d():
    """t = d j with 0 < d <= 1, so d_j = d d_t; on a nonnegative component |d_j f| = d |d_t f| <=
    |d_t f|.  A d-free C^k bound in t is a d-free C^k bound in j."""
    d, df, djf = (unknown(v, above=0) for v in ("d", "df", "djf"))
    with given(d <= 1, d > 0, djf == d * df, example=[d == 1, df == 1, djf == 1]):
        return show(djf <= df) and show(djf >= 0)


@theorem
def the_physical_chart_shift_is_relative_p4_over_d():
    """x = p^4 Theta/D with Theta = O(1) and D = O(d) comparable to d, so x is comparable to
    p^4/d.  The twist ratio is (1 + x)^(3/2), squeezed: (1 + 3x/2)^2 <= (1+x)^3 <=
    (1 + 3x/2 + 3x^2/8)^2.  This is the O(p^4/d) physical-chart form of the same error."""
    x = unknown("x")
    with given(x >= 0, example=[x == 0]):
        lo = 1 + exact("3/2") * x
        hi = 1 + exact("3/2") * x + exact("3/8") * x**2
        return show(lo**2 <= (1 + x) ** 3) and show((1 + x) ** 3 <= hi**2)


# ---------------------------------------------------------------------------
# 8. The reads that carry the analytic content
# ---------------------------------------------------------------------------


@theorem
def joins_of_the_remaining_steps():
    """Steps not shown here, named so --sorries lists them.  All are reads of the tree's hand
    notes, or standard Hamilton-Jacobi analysis made uniform; the FORCED exponential is note 185
    (6) quoted.  The xi^3 DIVISIBILITY is NOT here: it is derived in section 5 of the md and by
    the coupling theorems above; only the quotient C^9 bound U-CK is a read."""
    return (
        sorry(
            "U-CK (read; note 52 sections 3-4, through h4-k3-twist-ext-poisson-weight-class): "
            "the tidal quotient u = U/(p^6 xi^3) of the F-free averaged potential has "
            "|D^alpha u| <= C_alpha for |alpha| <= 9 in (t, z), with C_alpha free of p and d, and "
            "U is free of the inner longitude; equivalently |dU/dI| <= C p^4"
        )
        and sorry(
            "CHART (read; note 185 section 3): q0 = p^2 H^2/K and the frame (f, g, m) smooth in "
            "the slow state for |c| <= 1/2; q0 = 1 + O(p), q0 >= 1/2"
        )
        and sorry(
            "N185-3 (read; note 185 section 3, reduced by r3-k3-twist-N185-3-smooth-slow-flow): "
            "the F-free slow flow at fixed psi is smooth in the section data (t, z) with p- and "
            "d-free bounds through xi = 0; the apsides move by O(p^4) per circuit, so the "
            "circuit's psi-range differs from 2 pi by ||Delta phi||_{C^8} <= C p^4"
        )
        and sorry(
            "KEPLER-CLOSED (textbook/quoted; hj-action-regularity): Phi = int_gamma V.dY = "
            "2 pi L + dPhi, L = K (-2 eps)^(-1/2), Phi_K = 2 pi L; d Phi_K/d eps = "
            "2 pi K (-2 eps)^(-3/2) = T_K"
        )
        and sorry(
            "JACOBI-HJ (standard HJ, hand; hj-action-regularity): T = d Phi/d eps; the "
            "first-order tidal shift is dPhi = - int_0^T U dtime; the apsidal fold of the "
            "two-point problem is repaired in Delaunay variables"
        )
        and sorry(
            "FORCED (read, quoted; note 185 (6)): restoring F changes the circuit action, the "
            "return time, the turns and the lifted section map in C^8 by C eps^(-B) exp(-b0/p^3); "
            "on the H6 range d >= exp(-a/p^3) with a (B - 3/2) < b0 this is below the O(p^4) "
            "relative error"
        )
    )


# Prints, on
#   uv run chemlean three_bodies/leaves/h4-k3-twist-kepler-factoring.chem.py
#
#     not finished (29 theorems; resting 1 on sorry, 23 on assumptions)
#
# and `--sorries` lists exactly U-CK, CHART, N185-3, KEPLER-CLOSED, JACOBI-HJ, FORCED.
