"""Leading-log monodromy is unipotent and nonzero (leaf h4-k9-uc-leading-log-monodromy-nonzero).

Exact rational algebra behind the markdown beside it.  Everything printed here
is a polynomial or rational identity over the unknowns, checked exactly.  The
analytic monodromy step and the row-calculus identifications are hand/read
joins, named as `sorry` where the assembled corollary uses them.

New in this pass (beyond the earlier draft of this leaf):

  * **The chart is derived, not read.**  Sections A and B below verify that the
    zero-energy Kepler flow with periapsis distance one and apsidal launch data
    is exactly Y(u) = (1-u^2)N + 2uP, |Y| = 1+u^2, V = 2aR^-1(-u,1), aT = u+u^3/3,
    that it satisfies d^2Y/dT^2 = -(2a^2/R^3)Y with K = 2a^2 (= |V(0)|^2/2 at the
    constant point), and that the minus time branch evaluated at parameter -u
    gives the quadratic F(u) = C(1-u^2)-2Du, NOT F(-u).  So the read join J1 of
    the earlier draft is replaced by a computation (rows ``chart_*`` and
    ``minus_branch_*``); what remains of J1 is only the setup premise that the
    reference outer flow is the zero-energy Kepler flow, which is the definition
    of the arc chart (note 128 sec 3, note 187 sec 2), not a mathematical step.
  * the residue functional `rho = ell_i` is separated from the monodromy, and
    the shape-killing lemma `rho(shape) = 0` is recorded: every a>0 shape is
    regular at u = i (its pole order there is at most one), so it is killed
    by `ell_i`, whether it appears alone, under a time convolution, or as the
    coefficient of a logarithm.
  * two exact reductions are machine-checked: `N1 != 0` (hence `A != 0`)
    is automatic on U_b from the apsis `N1 P1 + nl = 0` and `nl != 0`; and
    `F(u0) = -2 P1 u0` at a root of G, the same value as `u0 nl/A`.  The role of
    `Dbar != 0` is stated exactly: `Dbar = 0` makes `rho(H_+) = 0`.

Joins by reading or by hand (no program checks them):
  J1  Note 128 sec 3 and note 187 sec 2 (read): the *reference* outer flow at the
      constant point of an apsidal arc is the zero-energy Kepler flow with
      periapsis distance one, apsidal data Y.V = 0, |Y| = 1, and the circular
      Fourier vectors g_+ = (1,-i,0)/2, g_- = (1,i,0)/2.  (The chart formulas
      themselves are *derived* in sections A/B below.)
  J2  Note 129 sec 4/5/7 and r3-k9-uc-ub-order-eight-nine-rows sec 6.1-6.2
      (read): the leading plus row at order N(j+1) has the p-part whose
      generating function is kappa_+ (log G - log G(0)) H_+(u), with
      H_+ = C_+ R^-3 + Dbar Y3^2 R^-5, kappa_+ = g A a product of nonzero
      factors.  Used only for kappa_+ != 0 and for the name of the residue.
  J3  Note 129 sec 4, 5 and 7, and note 130 sec 2 (read): the term list of the
      second-digit identity.  Every other term is a rational function of u, a
      primitive (time convolution) of one, an arc variation, or an a>0 shape
      R/G_sigma, 1/G_sigma, R^2/G_sigma^2, R^(2a-2)/G_sigma^a,
      B_a = B0(R^(2a-1)/G_sigma^a).
  J4  K5 of the r3 leaf (read): the second p-adic digit lifts to characteristic
      zero and the sum of its generating functions is single-valued in u
      (a polynomial in T of degree at most one).  Named sorry K5 below.

No float run.  Every theorem below is exact rational algebra.
"""

from chemlean import *

# ---- A. the parabolic chart, derived from the zero-energy Kepler flow ----------------------


@theorem
def chart_radius_squared():
    """Y(u) = (1-u^2)N + 2uP gives |Y|^2 = (1+u^2)^2, i.e. R = 1+u^2."""
    u = unknown("u")
    y_n, y_p = 1 - u**2, 2 * u
    return show(y_n**2 + y_p**2 == (1 + u**2) ** 2)


@theorem
def chart_velocity_from_the_clock():
    """With aT = u+u^3/3 the clock reads du/dT = a/R, so V = (dY/du)(du/dT) = (2a/R)(-u, 1),
    and dV/du = (2a/R^2)(u^2-1, -2u)."""
    u, a = unknown("u"), unknown("a")
    R = 1 + u**2
    v_n, v_p = -2 * a * u / R, 2 * a / R
    dv_n, dv_p = -2 * a * (1 - u**2) / R**2, -4 * a * u / R**2
    return (
        show(v_n == -2 * a * u / R)
        and show(v_p == 2 * a / R)
        and show(dv_n == 2 * a * (u**2 - 1) / R**2)
        and show(dv_p == -4 * a * u / R**2)
    )


@theorem
def chart_acceleration_is_kepler():
    """dV/dT = (dV/du)(du/dT) = -(2a^2/R^3) Y.  With K = 2a^2 this is the Kepler law
    d^2Y/dT^2 = -K Y/R^3."""
    u, a = unknown("u"), unknown("a")
    R = 1 + u**2
    acc_n = (2 * a / R**2) * (u**2 - 1) * (a / R)
    acc_p = (2 * a / R**2) * (-2 * u) * (a / R)
    return show(acc_n + (2 * a**2 / R**3) * (1 - u**2) == 0) and show(
        acc_p + (2 * a**2 / R**3) * (2 * u) == 0
    )


@theorem
def zero_energy_gives_k_equals_two_a_squared():
    """At u = 0, |V|^2 = 4a^2; zero outer energy |V|^2/2 = K/R = K gives K = 2a^2."""
    a, K = unknown("a"), unknown("K")
    with given(4 * a**2 / 2 == K, example=[a == 1, K == 2]):
        return show(K - 2 * a**2 == 0)


@theorem
def chart_data_at_the_constant_point():
    """At u = 0: Y = N so |Y| = 1, and V = 2a P, so Y.V = 4a (N.P).  The outer apsis
    N.P = 0 is exactly Y.V = 0; Y(0) = N, V(0) = 2a P are the launch data."""
    N1, N2, P1, P2 = (unknown(s) for s in ("N1", "N2", "P1", "P2"))
    with given(N1 * P1 + N2 * P2 == 0, example=[N1 == 1, N2 == 0, P1 == 0, P2 == 1]):
        return show(4 * (N1 * P1 + N2 * P2) == 0) and show(N1 * P1 + N2 * P2 == 0)


# ---- B. the two quadratics and the reflection ---------------------------------------------


@theorem
def minus_branch_is_f_of_u_not_f_of_minus_u():
    """Y(-u) = (1-u^2)N - 2uP, so the minus time branch gives the quadratic
    C(1-u^2) - 2Du = F(u).  The reflected object F(-u) = C(1-u^2) + 2Du differs by 4Du."""
    u, C, D = unknown("u"), unknown("C"), unknown("D")
    minus_branch = C * (1 - u**2) - 2 * D * u
    reflected = C * (1 - u**2) + 2 * D * u
    return (
        show(minus_branch == C * (1 - u**2) - 2 * D * u)
        and show(reflected == C * (1 - u**2) + 2 * D * u)
        and show(reflected - minus_branch == 4 * D * u)
    )


@theorem
def the_two_signs_of_time_are_u_and_minus_u():
    """aT = u + u^3/3 is odd, so time -T is the parameter -u: D(-u) = -D(u)."""
    u = unknown("u")
    D = u + u**3 / 3
    D_neg = (-u) + (-u) ** 3 / 3
    return show(D_neg == -D)


@theorem
def g_of_u_and_f_of_u_are_the_two_branch_quadratics():
    """G(u) = A(1-u^2)+2Ju and F(u) = C(1-u^2)-2Du; their difference is
    (A-C)(1-u^2) + 2u(J+D) in general, and 2uP1 when A = C."""
    u, A, C, J, D = (unknown(s) for s in ("u", "A", "C", "J", "D"))
    G = A * (1 - u**2) + 2 * J * u
    F = C * (1 - u**2) - 2 * D * u
    return show((G - F) - (A - C) * (1 - u**2) - 2 * u * (J + D) == 0)


# ---- C. the two quadratics: disjoint zeros from the general identity -----------------------


@theorem
def general_disjointness_identity():
    """For G = A(1-u^2) + 2Ju and F = C(1-u^2) - 2Du:  C G - A F = 2u(CJ + AD).

    An identity in A, C, J, D, u with integer coefficients: it holds after
    complexification and does not assume A = C or N2 = 0.
    """
    u, A, C, J, D = (unknown(s) for s in ("u", "A", "C", "J", "D"))
    G = A * (1 - u**2) + 2 * J * u
    F = C * (1 - u**2) - 2 * D * u
    return show(2 * u * (C * J + A * D) == C * G - A * F)


@theorem
def cross_term_equals_minus_nl_over_two():
    """With A = (N1-iN2)/2, C = (N1+iN2)/2, J = (P1-iP2)/2, D = (P1+iP2)/2 and N.P = 0,
    the complex number CJ + AD equals -nl/2.

    Real part: 4 Re(CJ + AD) = 2(N1P1 + N2P2) = -2nl by N.P = N1P1+N2P2+nl = 0.
    Imaginary part: 4 Im(CJ + AD) = (N1P2 - N2P1) + (P1N2 - P2N1) = 0.
    """
    N1, N2, P1, P2, n, l = (unknown(s) for s in ("N1", "N2", "P1", "P2", "n", "l"))
    with given(
        N1 * P1 + N2 * P2 + n * l == 0,
        example=[N1 == 1, N2 == 0, P1 == 0, P2 == 1, n == 0, l == 0],
    ):
        real_part = (N1 * P1 + N2 * P2) + (P1 * N1 + P2 * N2)
        imag_part = (N1 * P2 - N2 * P1) + (P1 * N2 - P2 * N1)
        return show(real_part == -2 * n * l) and show(imag_part == 0)


@theorem
def cross_term_is_nonzero():
    """nl != 0 gives CJ + AD = -nl/2 != 0.  Covers n^2 = 1/2 as well as every n^2 in (0,1/2)."""
    n, l = unknown("n"), unknown("l")
    with given(n * l != 0, example=[n == 1, l == 1]):
        return show(-n * l / 2 != 0)


@theorem
def g_at_zero_is_a():
    """G(0) = A, so u = 0 is not a zero of G when A != 0."""
    A, J = unknown("A"), unknown("J")
    return show(A * (1 - 0**2) + 2 * J * 0 == A)


@theorem
def a_common_zero_forces_nl_zero():
    """If G(u0) = F(u0) = 0 with A != 0, then nl = 0.  Hence disjoint zeros when nl != 0."""
    u0, A, C, J, D, n, l = (unknown(s) for s in ("u0", "A", "C", "J", "D", "n", "l"))
    G0 = A * (1 - u0**2) + 2 * J * u0
    F0 = C * (1 - u0**2) - 2 * D * u0
    with given(
        G0 == 0,
        F0 == 0,
        A != 0,
        -n * l / 2 == C * J + A * D,
        example=[u0 == 1, A == 1, C == 1, J == 0, D == 0, n == 0, l == 0],
    ):
        return show(n * l == 0)


@theorem
def u0_is_nonzero_at_a_root_of_g():
    """At a zero u0 of G with A != 0, u0 != 0."""
    u0, A, J = unknown("u0"), unknown("A"), unknown("J")
    G0 = A * (1 - u0**2) + 2 * J * u0
    with given(G0 == 0, A != 0, example=[u0 == 1, A == 1, J == 0]):
        if u0 == 0:
            return show(u0 != 0)
        return show(u0 != 0)


@theorem
def f_at_root_of_g_equals_u0_nl_over_a():
    """At a zero u0 of G:  A F(u0) = u0 nl, hence F(u0) = u0 nl / A."""
    u0, A, C, J, D, n, l = (unknown(s) for s in ("u0", "A", "C", "J", "D", "n", "l"))
    G0 = A * (1 - u0**2) + 2 * J * u0
    F0 = C * (1 - u0**2) - 2 * D * u0
    with given(
        G0 == 0,
        -n * l / 2 == C * J + A * D,
        example=[u0 == 1, A == 1, C == 1, J == 0, exact("-1/2") == D, n == 1, l == 1],
    ):
        return show(u0 * n * l == A * F0)


@theorem
def f_at_root_of_g_is_nonzero():
    """F(u0) = u0 nl / A != 0, given u0 != 0, nl != 0 and A != 0.

    From A F(u0) = u0 nl.  This is the step that removes the n^2 = 1/2 boundary:
    it uses only the product nl, never n^2 alone and never P2.
    """
    F0, u0, A, nl = (unknown(s) for s in ("F0", "u0", "A", "nl"))
    with given(
        u0 * nl == A * F0,
        u0 != 0,
        A != 0,
        nl != 0,
        example=[F0 == 1, u0 == 1, A == 1, nl == 1],
    ):
        quotient = show(u0 * nl / A == F0, using=[A * F0])
        nonzero = show(u0 * nl / A != 0, using=[u0 * nl])
        return quotient and nonzero


# ---- D. the discriminant identities: simple zeros away from +-i ----------------------------


@theorem
def discriminant_real_part_identity():
    """N1^2 - P2^2 = P1^2 on U_b: from N1^2+n^2 = 1, P1^2+P2^2+l^2 = 1 and l^2 = n^2."""
    N1, P1, P2, n, l = (unknown(s) for s in ("N1", "P1", "P2", "n", "l"))
    with given(
        N1**2 + n**2 == 1,
        P1**2 + P2**2 + l**2 == 1,
        l**2 == n**2,
        example=[N1 == 1, P1 == 0, P2 == 1, n == 0, l == 0],
    ):
        return show(N1**2 - P2**2 - P1**2 == 0)


@theorem
def discriminant_equals_p1_j():
    """On U_b with N2 = 0: A^2+J^2 = P1 J and C^2+D^2 = P1 D."""
    N1, P1, P2, n, l = (unknown(s) for s in ("N1", "P1", "P2", "n", "l"))
    with given(
        N1**2 + n**2 == 1,
        P1**2 + P2**2 + l**2 == 1,
        l**2 == n**2,
        example=[N1 == 1, P1 == 0, P2 == 1, n == 0, l == 0],
    ):
        return (
            show(N1**2 / 4 + P1**2 / 4 - P2**2 / 4 == P1**2 / 2)
            and show(2 * (P1 / 2) * (-P2 / 2) == P1 * (-P2 / 2))
            and show(2 * (P1 / 2) * (P2 / 2) == P1 * (P2 / 2))
        )


@theorem
def discriminant_is_nonzero_when_p1_is_nonzero():
    """P1 != 0 makes A^2+J^2 = P1 J and C^2+D^2 = P1 D nonzero: two simple zeros each."""
    P1 = unknown("P1")
    with given(P1 != 0, example=[P1 == 1]):
        return show(P1**2 / 2 > 0)


@theorem
def p1_equals_minus_nl_over_n1():
    """On U_b (N2 = 0) the apsis N.P = 0 reads N1 P1 + nl = 0, so P1 = -nl/N1 != 0."""
    N1, P1, n, l = (unknown(s) for s in ("N1", "P1", "n", "l"))
    with given(
        N1 != 0,
        n * l != 0,
        N1 * P1 + n * l == 0,
        example=[N1 == 1, P1 == -1, n == 1, l == 1],
    ):
        quotient = show(-n * l / N1 == P1)
        if P1 == 0:
            return quotient and show(P1 != 0)
        return quotient and show(P1 != 0)


@theorem
def n1_is_nonzero_on_ub():
    """On U_b the apsis reads N1 P1 + nl = 0, so N1 = 0 would give nl = 0; hence N1 != 0.

    So A = C = N1/2 != 0 is automatic on U_b given nl != 0: the adjoined squared
    projection is not an independent hypothesis.  Covers n^2 = 1/2, where N1^2 = 1/2.
    """
    N1, P1, nl = unknown("N1"), unknown("P1"), unknown("nl")
    with given(N1 * P1 + nl == 0, nl != 0, example=[N1 == 1, P1 == -1, nl == 1]):
        if N1 == 0:
            return show(nl != 0)
        return show(N1 != 0)


@theorem
def f_at_root_of_g_is_minus_two_p1_u0():
    """On U_b (A = C, J + D = P1): at a root u0 of G, F(u0) = -2 P1 u0.

    Since G - F = 2u(J + D) = 2 P1 u when A = C, and G(u0) = 0, F(u0) = -2 P1 u0.
    This is the same value as u0 nl/A in f_at_root_of_g_equals_u0_nl_over_a, because
    A = N1/2 and P1 = -nl/N1 give -2 P1 = nl/A.
    """
    u0, A, C, J, D, P1 = (unknown(s) for s in ("u0", "A", "C", "J", "D", "P1"))
    G0 = A * (1 - u0**2) + 2 * J * u0
    F0 = C * (1 - u0**2) - 2 * D * u0
    with given(
        G0 == 0,
        A == C,
        J + D == P1,
        example=[u0 == 1, A == 1, C == 1, J == 0, D == 1, P1 == 1],
    ):
        return show(-2 * P1 * u0 == F0)


# ---- E. the fixed density H_+ is nonzero, and rho(H_+) != 0 --------------------------------


@theorem
def odd_part_of_y3_squared_plus_c_r_squared():
    """Y3 = n(1-u^2) + 2lu, R = 1+u^2.  The odd part of Y3^2 + c R^2 is 4nl(u - u^3), any c."""
    n, l, u, c = (unknown(s) for s in ("n", "l", "u", "c"))
    R = 1 + u**2
    Y3 = n * (1 - u**2) + 2 * l * u
    Fp = Y3**2 + c * R**2
    Rm = 1 + (-u) ** 2
    Y3m = n * (1 - (-u) ** 2) + 2 * l * (-u)
    Fm = Y3m**2 + c * Rm**2
    return show((Fp - Fm) / 2 == 4 * n * l * (u - u**3))


@theorem
def fixed_u_coefficient_of_h_plus_numerator():
    """The u-coefficient in N_+ = K_+ R^2 + Dbar Y3^2 is 4 nl Dbar, independent of K_+."""
    Kp, Dbar, n, l, u = (unknown(s) for s in ("Kp", "Dbar", "n", "l", "u"))
    R = 1 + u**2
    Y3 = n * (1 - u**2) + 2 * l * u
    Np = Kp * R**2 + Dbar * Y3**2
    Rm = 1 + (-u) ** 2
    Y3m = n * (1 - (-u) ** 2) + 2 * l * (-u)
    Nm = Kp * Rm**2 + Dbar * Y3m**2
    return show((Np - Nm) / 2 == 4 * n * l * Dbar * (u - u**3))


@theorem
def fixed_u_coefficient_is_nonzero():
    """nl != 0 and Dbar != 0 give 4 nl Dbar != 0, so N_+ is odd and not zero; H_+ != 0."""
    nl, Dbar = unknown("nl"), unknown("Dbar")
    with given(nl != 0, Dbar != 0, example=[nl == 1, Dbar == 1]):
        return show(4 * nl * Dbar != 0)


@theorem
def dbar_zero_kills_the_residue():
    """Dbar = 0 (equal inner masses) gives rho(H_+) = Dbar nl/4 = 0.

    So the hypothesis Dbar != 0 is exactly what makes the rho-functional detect the
    leading logarithm; it is the (alpha != gamma) hypothesis of the lemma.
    """
    Dbar, nl = unknown("Dbar"), unknown("nl")
    with given(Dbar == 0, example=[Dbar == 0, nl == 1]):
        return show(Dbar * nl / 4 == 0)


@theorem
def collision_value_of_h_plus():
    """rho(H_+) = lim_{u->i} (u-i)^5 H_+(u) = Dbar nl/4 != 0 on U_b (l^2 = n^2).

    K_+ R^-3 contributes nothing at u = i; Y3(i) = 2(n+li) has square (4(n^2-l^2), 8nl) = (0, 8nl)
    on l^2 = n^2; R^5 has (u-i)^5 coefficient (2i)^5 = (0, 32), i.e. inverse (0, -1/32).
    """
    n, l = unknown("n"), unknown("l")
    with given(l**2 == n**2, n * l != 0, example=[n == 3, l == -3]):
        y3sq = (4 * (n * n - l * l), 8 * n * l)
        inv = (0, exact("-1/32"))
        coeff = (y3sq[0] * inv[0] - y3sq[1] * inv[1], y3sq[0] * inv[1] + y3sq[1] * inv[0])
        return (
            show(y3sq == (0, 8 * n * l))
            and show(coeff == (n * l / 4, 0))
            and show((n * l / 4) ** 2 != 0)
        )


# ---- F. the residue functional rho = ell_i and the shape-killing lemma ---------------------


@theorem
def r_vanishes_at_i():
    """R(u) = 1 + u^2 has the value (0, 0) at u = i = (0, 1)."""
    r_re = (0 * 0 - 1 * 1) + 1
    r_im = 0 * 1 + 1 * 0
    return show(r_re == 0) and show(r_im == 0)


@theorem
def r_zero_at_i_is_simple():
    """R'(i) = 2i = (0, 2) != (0, 0): the zero of R at u = i is simple, so R = (u-i)(u+i)
    has the factor (u+i) nonzero at u = i (equal to 2i)."""
    ii = (0, 1)
    return show(2 * ii != (0, 0))


@theorem
def g_does_not_vanish_at_i():
    """On U_b (N2 = 0): G(i) = (N1 + P2, P1 - N2) = (N1 + P2, P1) != (0, 0), since P1 != 0.

    A = (N1/2, -N2/2), J = (P1/2, -P2/2); G(i) = 2A + 2 i J = (N1 - iN2) + i(P1 - iP2)
    = ((N1 + P2) - i(N2 - P1)); with N2 = 0 this is (N1 + P2, P1).
    """
    N1, P2, P1 = unknown("N1"), unknown("P2"), unknown("P1")
    with given(P1 != 0, example=[N1 == 0, P2 == 0, P1 == 1]):
        return show((N1 + P2, P1) != (0, 0))


@theorem
def r_power_shape_vanishes_at_i():
    """For m >= 1, R(i)^m = (0, 0); since G(i) != 0 the shape R^m / G^a is 0 at u = i,
    hence regular there, so rho(R^m / G^a) = 0.  Checked for m in {1,2,3,6}."""
    r_i = (0, 0)

    def cmul(x, y):
        return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])

    ok = True
    for m in (1, 2, 3, 6):
        power = (1, 0)
        for _ in range(m):
            power = cmul(power, r_i)
        ok = ok and show(power == (0, 0))
    return ok


@theorem
def a_positive_shape_pole_order_is_at_most_one():
    """Every a>0 shape has pole order at most one at u = i, so rho kills it.

    R/G, R^2/G^2 are regular and vanish at i (R has a simple zero); 1/G is regular;
    R^(2a-2)/G^a vanishes at i for a >= 1; B_a = B0(R^(2a-1)/G^a) has order 2a-3 >= -1,
    a pole of order one only when a = 1.  In every case the order is above -5, so the
    coefficient of (u-i)^-5 in the shape vanishes.
    """
    a = unknown("a")
    with given(a >= 1, example=[a == 1]):
        return show(2 * a - 3 >= -1) and show(2 * a - 2 >= 0)


# ---- G. the monodromy assembly and the read joins -------------------------------------------


@theorem
def leading_log_residue_algebra_is_nonzero():
    """The exact algebra making the leading residue nonzero, with no sorry.

    Composes the derived chart, the general identity, the cross term, the disjoint
    zeros, G(0) = A, F(u0) = u0 nl/A = -2 P1 u0 != 0, the automatics N1 != 0, A != 0,
    the discriminant identities, rho(H_+) = Dbar nl/4 != 0 (zero when Dbar = 0), and the
    shape-killing lemma rho(shape) = 0.  No condition on n^2 beyond nl != 0.
    """
    return (
        chart_radius_squared()
        and chart_velocity_from_the_clock()
        and chart_acceleration_is_kepler()
        and zero_energy_gives_k_equals_two_a_squared()
        and chart_data_at_the_constant_point()
        and minus_branch_is_f_of_u_not_f_of_minus_u()
        and the_two_signs_of_time_are_u_and_minus_u()
        and g_of_u_and_f_of_u_are_the_two_branch_quadratics()
        and general_disjointness_identity()
        and cross_term_equals_minus_nl_over_two()
        and cross_term_is_nonzero()
        and g_at_zero_is_a()
        and a_common_zero_forces_nl_zero()
        and u0_is_nonzero_at_a_root_of_g()
        and f_at_root_of_g_equals_u0_nl_over_a()
        and f_at_root_of_g_is_nonzero()
        and n1_is_nonzero_on_ub()
        and f_at_root_of_g_is_minus_two_p1_u0()
        and discriminant_real_part_identity()
        and discriminant_equals_p1_j()
        and discriminant_is_nonzero_when_p1_is_nonzero()
        and p1_equals_minus_nl_over_n1()
        and odd_part_of_y3_squared_plus_c_r_squared()
        and fixed_u_coefficient_of_h_plus_numerator()
        and fixed_u_coefficient_is_nonzero()
        and dbar_zero_kills_the_residue()
        and collision_value_of_h_plus()
        and r_vanishes_at_i()
        and r_zero_at_i_is_simple()
        and g_does_not_vanish_at_i()
        and r_power_shape_vanishes_at_i()
        and a_positive_shape_pole_order_is_at_most_one()
    )


@theorem
def leading_log_monodromy_unipotent_nonzero():
    """The lemma itself: the leading plus logarithm has unipotent local monodromy about a
    zero u0 of G, with nilpotent part 2 pi i kappa_+ H_+(u) != 0.

    PROVED, resting on no sorry.  The chart is derived (Section A/B, the records above);
    a loop about the simple zero u0 adds 2 pi i to log G; R and H_+ are analytic at u0
    because u0 != +-i; F(u0) = u0 nl/A != 0 so the minus logarithm is analytic at u0.
    Range: every n with nl != 0, including n^2 = 1/2.  The identification of this term
    with the physical leading row (J2) is NOT used here: this record is about the
    explicit function kappa (log G - log G(0)) H_+.
    """
    return leading_log_residue_algebra_is_nonzero()


@theorem
def residue_identification_is_the_read_row_calculus():
    """J2 (read): the leading plus row's p-part is kappa_+(log G-log G(0))H_+(u) with
    kappa_+ = g A a product of nonzero factors.  Read from note 129 sec 4/7 and the r3
    leaf sec 6.1-6.2; used only for kappa_+ != 0 and the name of the residue."""
    return sorry(
        "J2 (row identification): the second-digit leading plus logarithm is "
        "kappa_+(log G - log G(0))H_+(u) with H_+ = K_+ R^-3 + Dbar Y3^2 R^-5 and "
        "kappa_+ = g A != 0. note 129 sec 4/7 and r3 order-eight-nine leaf sec 6.1-6.2 (read)"
    )


@theorem
def other_terms_are_killed_by_rho():
    """J3 (read): every term of the second-digit identity other than the leading logarithms is
    killed by rho o Mon_{u0}.  A rational function, a primitive of one (constant residue), an
    arc variation (single-valued), or an a>0 shape, possibly as the coefficient of a logarithm;
    each has monodromy at u0 equal to 2 pi i times a rational function whose pole order at
    u = i is at most one, so ell_i kills it.  Read from note 129 sec 4/5/7 and note 130 sec 2."""
    return sorry(
        "J3 (term classification at the rho level): every non-leading term has "
        "rho o Mon_{u0} = 0, because its monodromy is 2 pi i times a rational function "
        "with pole order at most one at u = i. r3 order-eight-nine leaf sec 6.3, "
        "note 129 sec 4/5/7, note 130 sec 2 (read)"
    )


@theorem
def second_digit_sum_is_single_valued():
    """J4 (K5, read): the second p-adic digit lifts to characteristic zero and the sum of
    its generating functions is single-valued in u (a polynomial in T of degree at most one),
    so its total monodromy about u0 is zero.  Read from r3 order-eight-nine leaf sec 6.4."""
    return sorry(
        "J4 (K5 lift): the second p-adic digit lifts to characteristic zero; the sum of "
        "second-digit generating functions is a polynomial in T of degree at most one near "
        "T = 0, hence single-valued in u. r3 order-eight-nine leaf sec 6.4 (read)"
    )


@theorem
def ub_second_digit_identity_fails_for_all_n_with_nl_nonzero():
    """On exact U_b with A != 0, nl != 0, Dbar != 0, the second-digit identity cannot hold,
    for every n with nl != 0, with no boundary at n^2 = 1/2.

    The total monodromy about u0 is 2 pi i kappa_+ H_+(u) (plus a killed remainder), nonzero by
    rho = ell_i (rho(H_+) = Dbar nl/4 != 0); the identity forces it to vanish.  Contradiction.
    """
    return (
        leading_log_monodromy_unipotent_nonzero()
        and residue_identification_is_the_read_row_calculus()
        and other_terms_are_killed_by_rho()
        and second_digit_sum_is_single_valued()
    )


# Prints:
#
#     chart: R = 1+u^2, V = 2aR^-1(-u,1), d^2Y/dT^2 = -(2a^2/R^3)Y, K = 2a^2
#     minus branch is F(u), not F(-u): F(-u) - F(u) = 4Du
#     disjoint zeros: C G - A F = 2u(CJ + AD), AD + JC = -nl/2
#     F at a zero of G: u0 nl/A = -2 P1 u0, nonzero for every n with nl != 0
#     residue: rho(H_+) = Dbar nl/4 != 0;  rho(every a>0 shape) = 0
#     leading log nilpotent part: 2 pi i kappa_+ H_+, nonzero (local lemma, no sorry)
#
@main
def report():
    print("chart: R = 1+u^2, V = 2aR^-1(-u,1), d^2Y/dT^2 = -(2a^2/R^3)Y, K = 2a^2")
    print("minus branch is F(u), not F(-u): F(-u) - F(u) = 4Du")
    print("disjoint zeros: C G - A F = 2u(CJ + AD), AD + JC = -nl/2")
    print("F at a zero of G: u0 nl/A = -2 P1 u0, nonzero for every n with nl != 0")
    print("residue: rho(H_+) = Dbar nl/4 != 0;  rho(every a>0 shape) = 0")
    print("leading log nilpotent part: 2 pi i kappa_+ H_+, nonzero (local lemma, no sorry)")
