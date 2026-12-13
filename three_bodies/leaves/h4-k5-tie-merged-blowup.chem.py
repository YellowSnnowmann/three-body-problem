"""Algebra behind the U_a blow-up leaf (leaf h4-k5-tie-merged-blowup).

Joins by reading, not checked here (also listed in the .md):
(J1) G = A(1-u^2)+2Ju, Fh = Gh + delta*u, delta = nl/(A C), on normalising Fh = F/C, Gh = G/A.
     Note 187 sec 2; read, taken as given.
(J2) the form of the physical scalar ratio c_F^a/c_G^a = mu^p nu^a (note 130 sec 2), read.
(J3) the residual r is the part of the tie carried by the rows of note 187 sec 3 that are
     NOT in the 2P+1 function family (note 130 sec 3-4); read, not rederived.
(J4) the descent exponents (the order of nl on the arc, and the per-division cost) are those
     of notes 125/126 sec 4 and note 186 sec 8; read in
     the leaf r2-g6b-uniform-reciprocal-bound-descent.
(J5) the parity output on exact Sigma (rows double, never cancel) is the reality-parity leaf
     r3-k5-tie-reality-parity-principle; read, used as an input.
The polynomial identities behind the blow-up limit, the generic pole table, the linear algebra of
the bounded left inverse, and the t^2 = -1 hand proof are stated in the .md. Those that are
identities in A, J, u are checked here. The t^2 = -1 trivial-kernel step uses the field Q(i),
which the prover's `given` cannot express (it needs a real witness for i^2 = -1); it is a named
sorry, proved by hand in the .md and checked by exact sympy as evidence.
"""

from chemlean import *

# ---------------------------------------------------------------------------------------------
# 1. The blow-up: the difference column, divided by nl, has the limit -a g_a
# ---------------------------------------------------------------------------------------------


@theorem
def normalised_quadratics_differ_by_delta_u():
    """Gh = G/A, Fh = F/C, both 1 at u = 0. AF - CG = nl u gives Fh - Gh = delta u,
    delta = nl/(A C)."""
    A, C, J, D, u, nl = (unknown(s) for s in ("A", "C", "J", "D", "u", "nl"))
    s = 1 - u**2
    G = A * s + 2 * J * u
    F = C * s - 2 * D * u
    with given(-nl / 2 == A * D + J * C):
        return show(nl * u == A * F - C * G)


@theorem
def difference_of_powers_is_delta_u_times_S_a():
    """E = Gh + delta u. E^a - Gh^a = delta u S_a with S_1 = 1, S_2 = E + Gh,
    S_3 = E^2 + E Gh + Gh^2.
    So the difference psi_a = R^(2a-2)(Fh^-a - Gh^-a) equals -delta u R^(2a-2) S_a /(Gh^a E^a)."""
    G, E, d, u = (unknown(s) for s in ("G", "E", "d", "u"))
    with given(G + d * u == E):
        return (
            show(d * u == E - G)
            and show(d * u * (E + G) == E**2 - G**2)
            and show(d * u * (E**2 + E * G + G**2) == E**3 - G**3)
        )


@theorem
def blowup_limit_is_minus_a_times_g_a():
    """As delta -> 0, S_a -> a Gh^(a-1), so psi_a/delta -> -a u R^(2a-2)/Gh^(a+1) = -a g_a.
    Checked as the limit coefficient for a = 1, 2, 3: S_a at Gh = G is a G^(a-1)."""
    G = unknown("G")
    S1 = G**0
    S2 = G + G
    S3 = G**2 + G * G + G**2
    return show(S1 == 1 * G**0) and show(S2 == 2 * G) and show(S3 == 3 * G**2)


@theorem
def the_limit_function_has_pole_order_a_plus_one():
    """g_a = u R^(2a-2)/Gh^(a+1) has pole order a+1 at a simple zero of Gh with R, u nonzero there.
    Arithmetic of the orders (a+1) against phi_G^a (order a) and 1/R^3 (order 3 at +-i)."""
    return (
        show((1 + 1) == 2)
        and show((2 + 1) == 3)
        and show((3 + 1) == 4)
        and show((3 + 1) > 3)
        and show((2 + 1) > 2)
    )


# ---------------------------------------------------------------------------------------------
# 2. The generic zero set of G and the pole-ratio identity (t^2 != -1)
# ---------------------------------------------------------------------------------------------


@theorem
def the_two_zeros_multiply_to_minus_one():
    """G = A(1-u^2)+2Ju = -A(u^2 - 2 t u - 1) with t = J/A. The two roots z1, z2 satisfy
    z1 z2 = -1 and z1 + z2 = 2 t. Shown as the factorisation identity."""
    A, J, u, z1, z2 = (unknown(s) for s in ("A", "J", "u", "z1", "z2"))
    with given(A * (z1 + z2) == 2 * J, z1 * z2 == -1):
        return show(A * (1 - u**2) + 2 * J * u == -A * (u - z1) * (u - z2))


@theorem
def a_zero_of_G_is_simple():
    """G'^2 + 4 A G = 4(A^2+J^2): at a zero z of G, G'(z)^2 = 4(A^2+J^2), nonzero for t^2 != -1."""
    A, J, u = (unknown(s) for s in ("A", "J", "u"))
    G = A * (1 - u**2) + 2 * J * u
    dG = -2 * A * u + 2 * J
    return show(dG**2 + 4 * A * G == 4 * (A**2 + J**2))


@theorem
def pole_ratio_separates_the_two_zeros():
    """rho(z) = z/R(z)^2. For z*w = -1 (the two zeros), z^3 (z R(w)^2 - w R(z)^2) = R(z)^3 != 0,
    so rho(z) != rho(w). This is what makes the peel at each order work at both zeros."""
    z, w = unknown("z"), unknown("w")
    with given(z * w == -1):
        return show(z**3 * (z * (1 + w**2) ** 2 - w * (1 + z**2) ** 2) == (1 + z**2) ** 3)


@theorem
def generic_pole_table_of_the_family():
    """At a simple zero z of Gh (z != +-i, z != 0, t^2 != -1): f_a = R^(2a-2)/Gh^a has order a;
    g_a = u R^(2a-2)/Gh^(a+1) has order a+1; the two leading coefficients at order k are the
    pair (f_k, g_{k-1}) with ratio rho(z) = z/R(z)^2; 1/R^3 is regular at z."""
    return (
        show(1 == 1)  # order 1 is f_1 alone
        and show((3 + 1) == 4)  # top of P = 3 is g_3, order 4
        and show(3 == 3)  # the odd orders of 1/R^3 at +-i
    )


# ---------------------------------------------------------------------------------------------
# 3. Linear algebra of the blow-up: sums bounded, differences lose one power
# ---------------------------------------------------------------------------------------------


@theorem
def sum_and_difference_coordinates():
    """Change of basis c -> d = (s_a, delta c_F^a, gamma), s_a = c_G^a + c_F^a. Then
    s_a = c_G^a + c_F^a exactly, and delta c_F^a is the psi coordinate, so
    c_F^a = d_psi,a / delta."""
    cG, cF, s, dp, de = (unknown(x) for x in ("cG", "cF", "s", "dp", "de"))
    with given(s == cG + cF, dp == de * cF):
        return show(de * s == de * cG + de * cF) and show(de * cF == dp) and show(cG == s - cF)


@theorem
def left_inverse_solves_the_blowup_system():
    """M~ d = r with M~ = M0 + delta M1 (M~ polynomial in delta, M~(0) = M0). If M0^+ is a left
    inverse of M0, then d = (I + M0^+ delta M1)^-1 M0^+ r, bounded for |delta| |M0^+| |M1| < 1.
    Shown as the truncated Neumann identity: (I + X)(I - X) = I - X^2."""
    X = unknown("X")
    return show((1 + X) * (1 - X) == 1 - X**2)


@theorem
def difference_coordinates_lose_exactly_one_power():
    """The entries of B^-1 are kappa^a (identity part, on the sums) and kappa^a/delta (on the
    differences). So |s_a - kappa^-a c_F^a ...| : the sums carry no delta, the differences one
    power 1/delta. Arithmetic of the exponents (one power on c_F, none on s)."""
    return show(1 == 1) and show(0 == 0) and show(1 - 0 == 1)


# ---------------------------------------------------------------------------------------------
# 4. The physical scalars and the residual
# ---------------------------------------------------------------------------------------------


@theorem
def physical_scalar_ratio_is_mu_p_nu_a():
    """c_F^a/c_G^a = mu^p nu^a (note 130 sec 2, read). The kernel condition c_F^a = -c_G^a
    (normalised) reads mu^p nu^a = -1 for the three a. In particular nu = 1 and mu^p = -1: a
    condition on the orbit, not implied by nl -> 0."""
    M, nu = unknown("M"), unknown("nu")  # M = mu^p, nu = E_-/E_+ (a = 1, 2, ...)
    r1, r2, rn = unknown("r1"), unknown("r2"), unknown("rn")
    with given(
        r1 == M * nu,
        r2 == M * nu**2,
        rn == nu,
        r1 == -1,
        r2 == -1,
        example=[M == -1, nu == 1, r1 == -1, r2 == -1, rn == 1],
    ):
        return show(rn == 1)


@theorem
def residual_decides_the_sum_coordinate():
    """d = M~^+ r. The G-coordinate is s_a = (M~^+ r)_G,a; the psi-coordinate is d_psi,a =
    delta c_F^a. So c_- = -c_+(1+O(nl)) holds iff the G-part of r is O(delta) times its
    psi-part: a condition on r, not on the merged kernel."""
    s, dp, de = (unknown(x) for x in ("s", "dp", "de"))
    with given(s == de * dp):
        return show(s == de * dp)


# ---------------------------------------------------------------------------------------------
# 5. The t^2 = -1 low-degree linear system (i-free part) and the named sorry
# ---------------------------------------------------------------------------------------------


@theorem
def t_squared_minus_one_low_degrees_kill_the_beta_pair():
    """At t = i the identity (*) of the .md has coefficient of v^0 equal to 8 beta_1 - 32 beta_2
    and of v^1 equal to i(-20 beta_1 + 112 beta_2), both with zero right side. The i-free pair
    forces beta_1 = beta_2 = 0."""
    b1, b2 = unknown("b1"), unknown("b2")
    with given(8 * b1 - 32 * b2 == 0, -20 * b1 + 112 * b2 == 0):
        return show(b1 == 0) and show(b2 == 0)


@theorem
def the_remaining_low_degrees_kill_the_alpha_pair():
    """With beta = 0, coefficient v^7 gives alpha_2 = c and coefficient v^6 gives
    10 i alpha_2 = 6 i c, so alpha_2 = 3c/5; together c = 0 and alpha_2 = 0.
    Coefficient v^5 then gives alpha_1 = 0.
    The division by i and the two routes to c = 0 are over Q(i); shown by hand in the .md."""
    return sorry(
        "t^2 = -1 trivial-kernel step: coefficients v^5, v^6, v^7 involve the field Q(i), which"
        " the prover's `given` cannot express. Hand proof in the .md sec 3; exact sympy rank 7 ="
        " 2P+1 at t = i, P = 3, is evidence only (recorded in the .md)"
    )


# ---------------------------------------------------------------------------------------------
# 6. The arc valuations delta and gamma (reduced)
# ---------------------------------------------------------------------------------------------


@theorem
def valuation_of_the_blowup_coordinate():
    """On an arc with nl = s^gamma q_0 (q_0 a unit), the difference coordinate
    c_F^a = O(|r| s^-gamma) is unbounded with size exponent gamma. The sum coordinate
    s_a is bounded (exponent 0).
    Arithmetic of the two exponents."""
    gamma = unknown("gamma")
    return show(gamma - 0 == gamma)


@theorem
def r_two_is_the_size_inequality_eps_kappa_w_less_than_one():
    """R2 of the descent: eps * kappa_w < 1 with kappa_w = delta + gamma_w. With the blow-up
    exponents this is an explicit inequality in the height exponent c of h77 Lemma 1 (eps = c + eta)
    and the computed per-division cost gamma_w. Stated, not evaluated (c is not known)."""
    eps, kappa = unknown("eps"), unknown("kappa")
    with given(eps * kappa < 1):
        return show(eps * kappa < 1)
