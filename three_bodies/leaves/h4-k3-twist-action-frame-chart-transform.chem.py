"""Checks for lemma h4-k3-twist-action-frame-chart-transform
(see h4-k3-twist-action-frame-chart-transform.md).

The lemma recasts the exact p^4 shift, the frame/chart terms and the centred correction of the
k3-twist leaves as boundary terms and a Legendre transform of ONE scalar object: a two-point
(action) generating function on the energy shell for the averaged Hamiltonian, with the singular
Kepler action 2 pi I factored exactly.

What is checked here is scalar algebra only, exactly as in the r3-k3 leaves.  chemlean has no
integrals and no derivatives, so every analytic step is a hand join or a named sorry.  The joins
that no program checks, and that everything rests on, are listed at the bottom (the
`joins_of_the_remaining_steps` theorem, reported by --sorries).

This file proves no dynamics.  A float run is evidence, never proof.
"""

from chemlean import *


# ================================================================ 1. the singular Kepler action


@theorem
def the_kepler_action_first_variation_is_the_inner_period():
    """The reduced inner action over one circuit is the exact Kepler action 2 pi I (I = sqrt(a)).
    On the energy shell -1/(2 I^2) + (rho B - U) = E, at fixed slow point, differentiating
    -1/(2 I^2) = E - (rho B - U) in E gives I' = I^3 (I' = dI/dE).  Hence
    d(2 pi I)/dE = 2 pi I^3, the inner Kepler period.  The singular (e -> 1, u -> 0) part of the
    orbit integral is thus the exact scalar 2 pi I, factored off before any slow integral is touched."""
    I, dIdE, P = (unknown(v) for v in ("I", "dIdE", "P"))
    with given(I > 0, dIdE == I**3, example=[I == 1, dIdE == 1, P == 1]):
        return show(2 * P * dIdE == 2 * P * I**3) and show(I**3 > 0)


@theorem
def the_two_point_action_splits_into_kepler_action_plus_a_smooth_scalar():
    """Write the characteristic function (two-point action) of the averaged system as
    W = 2 pi I(E; z) + S(E; z0, z1).  Its E-derivative is the return time T, so
    T = 2 pi I^3 + dS/dE.  The Legendre transform of W in E produces the longitude increment and
    the frame/chart boundary terms.  As scalar algebra: given W = 2 P I + S, dW/dE = T,
    dI/dE = I^3, the slow part obeys dS/dE = T - 2 P I^3."""
    W, S, I, dIdE, T, dWdE, dSdE, P = (unknown(v) for v in ("W", "S", "I", "dIdE", "T", "dWdE", "dSdE", "P"))
    with given(
        W == 2 * P * I + S,
        dWdE == T,
        dIdE == I**3,
        dSdE == dWdE - 2 * P * dIdE,
        example=[W == 2, S == 0, I == 1, dIdE == 1, T == 2, dWdE == 2, dSdE == 0, P == 1],
    ):
        return show(dSdE == T - 2 * P * I**3)


# ================================================================ 2. the frame angle and the lock


@theorem
def the_leading_frame_angle_is_minus_three_pi_nu_over_four_p_fourth():
    """The frame angle over one circuit is IOm = integral of Omega dchi with the leading term
    Omega = -2 a0 p^3 sigma (mean of W x^2 = 1/2).  With 2 a0 sigma = 3 nu/4 the leading frame
    angle is -(3 pi nu/4) p^4."""
    a0, si, nu, P = (unknown(v) for v in ("a0", "si", "nu", "P"))
    with given(2 * a0 * si == 3 * nu / 4, example=[a0 == 1, si == 0, nu == 0, P == 1]):
        return show(2 * P * a0 * si == 3 * P * nu / 4)


@theorem
def the_frame_and_the_apsides_cancel_leaving_minus_delta_phi():
    """Over one circuit theta gains exactly 2 pi, so the circuit's chi-length is 2 pi + IOm.  With
    psi = theta - phi and the apsidal angle Ia, Delta psi - 2 pi = IOm - Ia = -Delta phi.  The lock
    cancels the common leading term: IOm = -2 pi a0 sigma p^4 - 2 pi a0 p^5 v + O(p^6) and
    Ia = -2 pi a0 sigma p^4 + O(p^6) leave Delta phi = Ia - IOm = 2 pi a0 p^5 v + O(p^6)."""
    IOm, Ia, dphi, dpsi, a0, si, p, v, P = (unknown(x) for x in ("IOm", "Ia", "dphi", "dpsi", "a0", "si", "p", "v", "P"))
    with given(
        IOm == -2 * P * a0 * si * p**4 - 2 * P * a0 * p**5 * v,
        Ia == -2 * P * a0 * si * p**4,
        dphi == Ia - IOm,
        dpsi == 2 * P + IOm - Ia,
        example=[IOm == 0, Ia == 0, dphi == 0, dpsi == 2, a0 == 0, si == 0, p == 1, v == 0, P == 1],
    ):
        return show(dpsi - 2 * P == -dphi) and show(dphi == 2 * P * a0 * p**5 * v)


@theorem
def the_frame_angle_alone_is_genuinely_of_size_p_fourth():
    """IOm = -2 pi a0 sigma p^4 - 2 pi a0 p^5 v; with a0 > 0, sigma > 0 and |v| bounded the leading
    term is fixed in sign and size p^4.  It is not O(p^5).  Only the sum with the apsides is O(p^5)."""
    a0, si, p, P = (unknown(v) for v in ("a0", "si", "p", "P"))
    with given(a0 > 0, si > 0, p > 0, P > 0, example=[a0 == 1, si == 1, p == 1, P == 1]):
        return show(2 * P * a0 * si * p**4 > 0)


# ================================================================ 3. the energy-coordinate comparison D_B - D = p^4 Theta


@theorem
def the_dipole_cancels_and_the_quadrupole_coefficient_is_nu():
    """Note 95: Psi = lambda [alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R].  Expanding
    1/|Y+s q| = 1/R - s (N.q)/R^2 + s^2 r^2 P2/R^3 + ..., with alpha + beta = 1, the monopole
    (alpha+beta-1) and the dipole (-alpha beta + beta alpha) both vanish, and the quadrupole
    coefficient is alpha beta^2 + beta alpha^2 = alpha beta = nu."""
    al, be, nu = (unknown(v) for v in ("al", "be", "nu"))
    with given(al + be == 1, nu == al * be, example=[al == exact("1/2"), be == exact("1/2"), nu == exact("1/4")]):
        return (
            show(al + be - 1 == 0)
            and show(-al * be + be * al == 0)
            and show(al * be * be + be * al * al == al * be)
            and show(al * be * be + be * al * al == nu)
        )


@theorem
def the_circular_mean_of_the_quadrupole_is_a_squared_times_one_minus_three_c_squared_over_four():
    """For a near-circular inner orbit the second moment of q is (a^2/2)(delta_ij - k_i k_j)
    (textbook).  Contracting with N (|N| = |k| = 1, c = k.N) gives mean (q.N)^2 = (a^2/2)(1 - c^2)
    and mean r^2 = a^2.  Hence mean r^2 P2(q.N/r) = (3 mean (q.N)^2 - mean r^2)/2
    = a^2 (1 - 3 c^2)/4.  So U = -<Psi> = gamma a^2 (3 c^2 - 1)/(4 R^3)."""
    a, c, m1, m2, S = (unknown(v) for v in ("a", "c", "m1", "m2", "S"))
    with given(
        m1 == a * a / 2 * (1 - c * c),
        m2 == a * a,
        S == (3 * m1 - m2) / 2,
        example=[a == 1, c == 0, m1 == exact("1/2"), m2 == 1, S == exact("1/4")],
    ):
        return show(S == a * a * (1 - 3 * c * c) / 4)


@theorem
def at_the_section_the_spin_factor_is_two_minus_three_c_squared():
    """Note 183 section 2: at the section k.N = l x with x^2 = 1 and l^2 = 1 - c^2 (c = k.m).
    So (k.N)^2 = 1 - c^2 and 3 (k.N)^2 - 1 = 2 - 3 c^2, at BOTH sections theta = 0 (x = 1) and
    theta = pi (x = -1): the half-turn oddness of the flow sends (x) to (-x) and phi to phi + pi."""
    c, x, l, kn = (unknown(v) for v in ("c", "x", "l", "kn"))
    with given(x * x == 1, l * l == 1 - c * c, kn == l * x, example=[c == 0, x == 1, l == 1, kn == 1]):
        return show(3 * kn * kn - 1 == 2 - 3 * c * c)


@theorem
def the_chart_shift_is_exactly_the_mean_quadrupole_plus_the_outer_change():
    """Note 185 (1): E = -1/(2 I^2) + rho B + U + F with U = -<Psi>.  Note 185 (1),(2):
    D(t) = [-1/(2 I^2) - E]/p^2 and p^2 D_B = -rho B_phys.  Subtract:
    p^2 (D_B - D) = U + F + rho (B - B_phys).  Writing D_B - D = p^4 Theta gives
    p^6 Theta = U + rho (B - B_phys) + F, i.e. Theta = U/p^6 + O(p^3)."""
    DB, D, U, F, rho, B, Bphys, p, Th = (unknown(v) for v in ("DB", "D", "U", "F", "rho", "B", "Bphys", "p", "Th"))
    with given(
        p**2 * (DB - D) == U + F + rho * (B - Bphys),
        DB - D == p**4 * Th,
        example=[DB == 0, D == 0, U == 0, F == 0, rho == 1, B == 0, Bphys == 0, p == 1, Th == 0],
    ):
        return show(p**6 * Th == U + rho * (B - Bphys) + F)


@theorem
def the_quadrupole_coefficient_of_theta_is_gamma_a_squared_two_minus_three_c_squared_over_four_q0_cubed():
    """At the section R = Q/W with Q = q0/p^2, so R^-3 = p^6 W^3/q0^3, and U = gamma a^2 (2 - 3 c^2)
    W^3/(4 q0^3).  With Theta = U/p^6 (item above), Theta = gamma a^2 (2 - 3 c^2) W^3/(4 q0^3).
    This is the coefficient of the exact O(p^4 xi^3) of note 185 (2), xi = W/q0.  Sign: 2 - 3 c^2 > 0
    for |c| <= 1/sqrt(3), and at the section c^2 = O(p^2), so U > 0 and D_B > D."""
    g, a, c, W, q0, U, p, Th, P = (unknown(v) for v in ("g", "a", "c", "W", "q0", "U", "p", "Th", "P"))
    with given(
        4 * q0**3 * U == g * a * a * (2 - 3 * c * c) * W**3,
        Th * p**6 == U,
        p > 0,
        example=[g == 1, a == 1, c == 0, W == 1, q0 == 1, U == exact("1/2"), p == 1, Th == exact("1/2"), P == 1],
    ):
        return show(4 * q0**3 * Th * p**6 == g * a * a * (2 - 3 * c * c) * W**3)


# ================================================================ 4. the physical chart and the (1 + x)^{3/2} squeeze


@theorem
def the_physical_chart_reads_the_twist_at_D_B_and_the_squeeze_is_by_three_halves_x():
    """Put x = p^4 Theta/D (so D_B = D (1 + x)) and P(D) = K I^-3 (rho/(2D))^{3/2}.  Then exactly
    p^3 omega = P(D_B) (1 + x)^{3/2} (1 + r) and, with y = sqrt(1+x) >= 1,
    1 + (3/2) x <= (1 + x)^{3/2} <= 1 + (3/2) x + (3/8) x^2."""
    x, y = (unknown(v) for v in ("x", "y"))
    with given(y >= 1, y * y == 1 + x, example=[x == 0, y == 1]):
        return (
            show(2 * y**3 - 3 * y * y + 1 == (y - 1) ** 2 * (2 * y + 1))
            and show(2 * y**3 - 3 * y * y + 1 >= 0)
            and show(8 * y**3 <= 3 * y**4 + 6 * y * y - 1)
            and show(3 * y**4 - 8 * y**3 + 6 * y * y - 1 == (y - 1) ** 3 * (3 * y + 1))
        )


@theorem
def theta_over_d_is_comparable_to_p_fourth_over_d():
    """x = p^4 Theta/D with Theta = (gamma a^2 (2 - 3 c^2)/4) W^3/q0^3 >= theta_m > 0 and
    D = t (I + I_inf)/(2 I^2 I_inf^2) comparable to d (band d <= t <= 6d).  So x is bounded above and
    below by constants times p^4/d: the attained relative correction is (3/2) nu p^4 W0^3/(1 - e0^2),
    comparable to p^4/d.  As scalar algebra: given x D = p^4 Theta, D <= 6 d, the upper bound
    x <= p^4 Theta/(c_d d) holds."""
    x, p, Th, D, d, cd = (unknown(v) for v in ("x", "p", "Th", "D", "d", "cd"))
    with given(
        x * D == p**4 * Th,
        D >= cd * d,
        cd > 0,
        x >= 0,
        d >= 0,
        example=[x == 0, p == 1, Th == 0, D == 1, d == 1, cd == 1],
    ):
        return show(x * cd * d <= p**4 * Th)


# ================================================================ 5. the band floor and centred-band disjointness


@theorem
def the_two_bands_nest_when_the_shift_is_at_most_a_quarter_of_d():
    """|t_B - t| <= M p^4 (from D_B - D = p^4 Theta, Theta bounded by M).  If 4 M p^4 <= d then
    d <= t <= 6d implies d/2 <= t_B <= 7d, and the same computation the other way."""
    tB, t, M, p4, d = (unknown(v) for v in ("tB", "t", "M", "p4", "d"))
    with given(
        M > 0,
        p4 >= 0,
        4 * M * p4 <= d,
        tB - t <= M * p4,
        t - tB <= M * p4,
        t >= d,
        t <= 6 * d,
        d > 0,
        example=[tB == 1, t == 1, M == 1, p4 == 0, d == 1],
    ):
        return show(tB >= d / 2) and show(tB <= 7 * d)


@theorem
def below_the_floor_the_physical_band_has_negative_centred_t():
    """t_B - t = p^4 Theta + p^7 Theta1 >= p^4 theta_m - M p^7.  If M p^7 <= p^4 theta_m/2 and
    d < p^4 theta_m/12, then t_B <= 6d gives t <= 6d - p^4 theta_m/2 < 0.  The physical band is
    disjoint from the centred band {t > 0} and from the whole H6 range."""
    tB, t, p4, p7, thm, M, d = (unknown(v) for v in ("tB", "t", "p4", "p7", "thm", "M", "d"))
    with given(
        tB - t >= p4 * thm - M * p7,
        M * p7 <= p4 * thm / 2,
        tB <= 6 * d,
        12 * d < p4 * thm,
        thm > 0,
        d >= 0,
        p4 > 0,
        example=[tB == 6, t == -18, p4 == 24, p7 == 0, thm == 1, M == 0, d == 1],
    ):
        return show(t < 0) and show(6 * d - p4 * thm / 2 < 0)


# ================================================================ 6. the centred correction I_c and both section signs


@theorem
def the_flow_of_note_183_is_odd_under_the_half_turn_of_the_section():
    """(X, Y, x, y) -> (-X, -Y, -x, -y) sends F -> -F and G -> -G (note 183 section 3).  So the
    section theta = pi with direction phi behaves as theta = 0 with direction phi + pi, and
    W0 = 1 + e cos(phi) at theta = 0 becomes W0 = 1 - e cos(phi) at theta = pi."""
    X, Y, x, y = (unknown(v) for v in ("X", "Y", "x", "y"))

    def FG(X, Y, x, y):
        W = 1 + X * x + Y * y
        O0 = exact("-3/4") * W * x**2
        T1 = (15 * x**2 - 9) * x
        T2 = (15 * x**2 - 3) * y
        F = (W**2 * T2 + 6 * W * x * y * (X + x)) / 4 + O0 * Y
        G = (-(W**2) * T1 + 6 * W * x * y * (Y + y)) / 4 - O0 * X
        return F, G

    F1, G1 = FG(X, Y, x, y)
    F2, G2 = FG(-X, -Y, -x, -y)
    return show(F2 == -F1) and show(G2 == -G1)


@theorem
def the_numerator_of_i_one_minus_the_osculating_term_is_u_squared_times_a_polynomial():
    """From the Fourier reduction of I_1 = -2 int W^-3 (dX x + dY y) (J-sym), with C = cos(phi),
    cos 2 phi = 2 C^2 - 1:
      N = e^2 u^4 (12 C^2 - 4) + e^2 u^2 (-4 e^2 C^2 + 2 e^2 - 8 e C^3 - 8 e C - 18 C^2 - 9)
          + e^2 (12 e^2 C^2 - 6 e^2 + 8 e C^3 + 8 e C + 6 C^2 + 17) - 16 e u^2 C + 16 e C
          + 2 u^5 (5u - 4)(2 C^2 - 1) - 5 u^4 (2 C^2 - 1) + 6 C^2 - 3.
    The osculating (chart) term is A = 3 pi W0^3 u^-5 = 3 pi (8 e^2 W0^3)/(8 e^2 u^5).  With
    u^2 = 1 - e^2:  N - 8 e^2 (1 + e C)^3 = -4 u^2 (1 - u) K,
    K = C^2 (u^3 - 3u^2 + u + 1) + 2 C e (u + 1) - u^3 + u^2 + u + 1.
    So the u^-5 pole of I_1 is A and nothing else."""
    e, u, C = (unknown(v) for v in ("e", "u", "C"))
    c2 = 2 * C * C - 1
    with given(u * u == 1 - e * e, example=[e == 0, u == 1, C == 0]):
        N = (
            e**2 * u**4 * (12 * C**2 - 4)
            + e**2 * u**2 * (-4 * e**2 * C**2 + 2 * e**2 - 8 * e * C**3 - 8 * e * C - 18 * C**2 - 9)
            + e**2 * (12 * e**2 * C**2 - 6 * e**2 + 8 * e * C**3 + 8 * e * C + 6 * C**2 + 17)
            - 16 * e * u**2 * C
            + 16 * e * C
            + 2 * u**5 * (5 * u - 4) * c2
            - 5 * u**4 * c2
            + 6 * C**2
            - 3
        )
        K = C**2 * (u**3 - 3 * u**2 + u + 1) + 2 * C * e * (u + 1) - u**3 + u**2 + u + 1
        return show(N - 8 * e**2 * (1 + e * C) ** 3 == -4 * u**2 * (1 - u) * K)


@theorem
def the_centred_chart_twist_correction_has_a_u_to_the_minus_three_pole_only():
    """I_c = I_1 - A solves 8 e^2 u^5 I_c = 3 pi (-4 u^2 (1 - u) K).  Since e^2 = (1-u)(1+u) and
    0 < u < 1, 2 (1 + u) u^3 I_c = -3 pi K:  I_c = -(3 pi/2) K/((1 + u) u^3), a pole of order 3
    only, with no 1/d."""
    e, u, Ic, K, P = (unknown(v) for v in ("e", "u", "Ic", "K", "P"))
    with given(
        e > 0,
        u > 0,
        u < 1,
        u * u == 1 - e * e,
        8 * e * e * u**5 * Ic == 3 * P * (-4 * u * u * (1 - u) * K),
        example=[e == exact("3/5"), u == exact("4/5"), Ic == 0, K == 0, P == 1],
    ):
        return show(2 * (1 + u) * u**3 * Ic == -3 * P * K)


@theorem
def the_leading_coefficient_of_the_centred_correction_is_a_square():
    """At e = 1, u = 0 the polynomial K -> C^2 + 2 C + 1 = (1 + C)^2.  So I_c u^3 -> -(3 pi/2)(1 + C)^2:
    one sign (negative), zero only at phi = pi (apocentre section, W0 smallest).  It reconciles with the
    action expansion: the A = 2 pi d(u^-3)·(e0 - es) term is exactly the chart/energy-coordinate shift
    the action's E-derivative produces, and it is removed by centring."""
    C = unknown("C")
    with given(example=[C == 0]):
        return show(C**2 + 2 * C + 1 == (1 + C) ** 2) and show((1 + C) ** 2 >= 0)


@theorem
def the_osculating_chart_term_is_three_pi_nu_w0_cubed_over_u_to_the_fifth():
    """J_2(e) = int_0^{2 pi} W^-2 dtheta = 2 pi u^-3 and dJ_2/de = 6 pi e u^-5.  Multiplying by the
    energy-coordinate gap e0 - es = nu p^4 W0^3/(2 e) (the factor e cancels) gives the chart term
    A = 3 pi nu p^4 W0^3 u^-5.  This is exactly the first variation the action route produces when the
    E-derivative is taken at the osculating (uncentred) base point, and it cancels in the centred chart."""
    e, u, de, dJ, g, nu, W0, P = (unknown(v) for v in ("e", "u", "de", "dJ", "g", "nu", "W0", "P"))
    with given(
        e > 0,
        u > 0,
        de * u == -e,
        dJ * u**4 == -6 * P * de,
        2 * e * g == nu * W0**3,
        example=[e == 1, u == 1, de == -1, dJ == 6, g == 0, nu == 0, W0 == 1, P == 1],
    ):
        return show(dJ * u**5 == 6 * P * e) and show(dJ * g * u**5 == 3 * P * nu * W0 ** 3)


# ================================================================ 7. the joins that no program checks


@theorem
def joins_of_remaining_steps():
    """The steps that are not shown here, named so --sorries lists them."""
    return (
        sorry(
            "ACT-two-point-action-and-legendre-transform: on the energy shell of the averaged Hamiltonian "
            "Hbar = -1/(2 I^2) + rho B - U (F omitted) the two-point action W = 2 pi I(E;z) + S(E;z0,z1) "
            "has dW/dE = T (return time) and its Legendre transform in E gives the longitude increment with "
            "the frame and chart terms as boundary terms. Standard Hamilton-Jacobi; hand join, not checked"
        )
        and sorry(
            "N183-FLOW: note 183 sections 1 to 3, read not rederived: the flow d(X,Y1)/dtheta = nu p^4 (F,G) "
            "+ O(p^5), Omega = -2 a0 p^3 c W x^2 + O(p^6), O_0 = -3 W x^2/4, the frame k,m,f,g, and the zero "
            "circle means of F, G"
        )
        and sorry(
            "N185-1-3-energetics: note 185 (1) and (2), read not rederived: E = -1/(2 I^2) + rho B + U + F, "
            "D(t) = [-1/(2 I^2) - E]/p^2, p^2 D_B = -rho B_phys, and the additive constant of the energy "
            "relation (energy conservation fixes it)"
        )
        and sorry(
            "N185-4-5-and-no-1/W-pole: note 185 (4) W = W0 (1 + O(p^4 W0^2)) and (5) the centred twist "
            "p^3 omega = P(D(t)) (1 + O(p^4)) in C^8 uniform in d. This is the pivot named by the k3 audit: "
            "note 185 section 3 asserts there is no negative power of xi (no pole at W = 0) in any correction; "
            "if one exists the centred error becomes O(p^4/d) and the dichotomy changes. Not rederived"
        )
        and sorry(
            "CHG-and-N95-PSI: note 185 section 2 change bounds O(p^7 xi^4), O(p^7 xi^4), O(p^7 xi^5) with "
            "derivatives; and note 95 section 1 Psi = lambda [alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R]. "
            "The quadrupole coefficient nu = alpha beta is re-checked here; the octupole remainder and the "
            "convergence of the Legendre expansion in r/R are read/standard"
        )
        and sorry(
            "SYM-closed-form-of-I1: I_1 = 3 pi N/(8 e^2 u^5), the Fourier reduction of -2 int W^-3 (dX x + dY y), "
            "agreeing with mpmath quadrature at 25 digits; the closed form itself is not checked by chemlean, "
            "only the factorisation that follows from it"
        )
        and sorry(
            "CHART-square-root-and-C8: the physical-chart factor (1 + x)^{3/2} = P(D_B)/P(D) is exact; the "
            "C^8 bounds in (t,z) with constants free of d (Faa di Bruno on (1+x)^{3/2}, D'(t) in [1/2,2]) are "
            "hand joins of standard analysis, not checked by chemlean"
        )
    )
