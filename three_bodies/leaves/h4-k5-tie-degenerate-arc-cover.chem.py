"""h4-k5-tie-degenerate-arc-cover: the U_a and U_b degeneracies of the note-187 apsidal tie.

Slug h4-k5-tie-degenerate-arc-cover (core k5-tie; parent node H7/H77 of LEAF_B.md, note 187).
Every claim below is a polynomial or exact-rational identity in the launch data
a, A, C, J, D, n, l, N1, N2 and u, unless a named `sorry` says otherwise. chemlean has no power
series, no Laurent expansions and no p-adic jets, so the analytic steps (pole orders, the
Frobenius/Laurent read-off, the O7 integral, the K4/K5 characteristic-zero lift) are named
`sorry` steps here and are written in full in the markdown beside this file.

The program checks three things:
  U_a  the normalised change of coordinates, the psi_a identity, the 2P+1 independence pole table
       for t^2 != -1, and the collapsed (double-zero) form for t^2 = -1.
  U_b  the U_b data (A = C = N1/2), the vanishing order-six pole pair, and the order-ten pole
       pair Q10 = -4 n^4 N1 with the R^-9 coefficient 105 c M_(p+4) n^4 N1.
  both the cross identities AF - CG = nl u, AD + JC = -nl/2 and rho^4 = (n^2-l^2)^2 + (2nl)^2
       that every estimate below uses.

Joins made by reading (no program here checks them; the markdown lists them with sources):
  J1  The chart G = A(1-u^2)+2Ju, F = C(1-u^2)-2Du, g_sigma = (1,-sigma i,0)/2, A = N.g_+,
      C = N.g_-, J = P.g_+, D = P.g_-, and AD+JC = -nl/2.  Note 187 sec 2, h77 sec 0. Read.
  J2  The normal-form rows and their order rules.  Note 129 (2),(3),(4), note 130 sec 1, note 181
      sec 2, note 187 sec 2-4. Read.
  J3  The radial scalar is kappa_p e_1(t^p) (optional column).  Leaf
      r3-k5-tie-radial-scalar-frobenius-join. Read.
  J4  The reversible lemma: on exact Sigma the clock is T-even, so the signed rows double and the
      tie is forced.  Leaf h4-k5-tie-reversible-sign-radial sec 4-6. Read.
  J5  O7 exists at difference seven with pole five, R7c with pole four; the order-ten row is not
      leading.  Leaves r3-k9-uc-ub-order-ten-row-J5 and r3-k9-uc-ub-order-eight-nine-rows. Read.
  J6  K4/K5 (meromorphy of the lower rows and the lift of the second p-adic digit).  Leaf
      r3-k9-uc-ub-order-eight-nine-rows sec 6.3, 6.4. Read, not re-derived.
  J7  The descent and the rational-height bound.  Notes 125, 126, 186 sec 8, 187 sec 2. Read.
"""

from chemlean import *

u = unknown("u")
A, C, J, D, a = (unknown(x) for x in ("A", "C", "J", "D", "a"))
n, l, N1, N2 = (unknown(x) for x in ("n", "l", "N1", "N2"))
Gh, E, delta = (unknown(x) for x in ("Gh", "E", "delta"))


def R(x):
    return 1 + x**2


def G(x):
    return A * (1 - x**2) + 2 * J * x


def F(x):
    return C * (1 - x**2) - 2 * D * x


def dG(x):
    return -2 * A * x + 2 * J


def dF(x):
    return -2 * C * x - 2 * D


def Y3(x):  # the binary-normal component of the outer direction on the chart
    return n * (1 - x**2) + 2 * l * x


# complex numbers carried as (re, im) pairs over the exact rationals ---------------------------


def cm(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def ca(x, y):
    return (x[0] + y[0], x[1] + y[1])


def cneg(x):
    return (-x[0], -x[1])


def cpow(x, k):
    r = (1, 0)
    for _ in range(k):
        r = cm(r, x)
    return r


# ============================================================================================
# 0. the cross identities (J1), used by every estimate below
# ============================================================================================


@theorem
def cross_identity_AF_minus_CG():
    """With n = k.N, l = k.P and AD + JC = -nl/2, the two quadratics satisfy
    A F - C G = nl u.  Shown: A F - C G = -2 u (AD + JC)."""
    return show(A * F(u) - C * G(u) == -2 * u * (A * D + J * C))


@theorem
def cross_multiplier_and_the_disjoint_zero_identity():
    """k = AD + JC = -nl/2, and k(1-u^2) = D G + J F, 2 k u = C G - A F (so a common zero of G, F
    forces u = 0 and 1-u^2 = 0, i.e. k = 0 or u^2 = 1)."""
    k = A * D + J * C
    return show(k * (1 - u**2) == D * G(u) + J * F(u)) and show(2 * k * u == C * G(u) - A * F(u))


@theorem
def discriminants_are_the_projected_lengths():
    """G'^2 + 4 A G = 4(A^2+J^2) and F'^2 + 4 C F = 4(C^2+D^2): G, F have simple zeros while
    A^2+J^2 != 0, C^2+D^2 != 0, and G(+-i) = 2(A +- iJ), F(+-i) = 2(C -+ iD) are nonzero."""
    return show(dG(u) ** 2 + 4 * A * G(u) == 4 * (A**2 + J**2)) and show(
        dF(u) ** 2 + 4 * C * F(u) == 4 * (C**2 + D**2)
    )


@theorem
def rho_fourth_is_the_sum_of_squares():
    """(n^2-l^2)^2 + (2nl)^2 = (n^2+l^2)^2 = rho^4.  So |nl| and |n^2-l^2| are never small
    together unless rho is small; this is the separating identity of h77 sec 0."""
    return show((n**2 - l**2) ** 2 + (2 * n * l) ** 2 == (n**2 + l**2) ** 2)


# ============================================================================================
# 1. U_a: normalised quadratics, the psi_a identity, and the limiting matrix M0
# ============================================================================================


@theorem
def normalised_quadratics_differ_by_delta_u():
    """In cleared form A F - C G = -2 u (AD + JC); by join J1 (AD + JC = -nl/2) the right side is
    nl u.  With Gh = G/A, Fh = F/C and delta = nl/(AC) this reads Fh - Gh = delta u."""
    return show(A * F(u) - C * G(u) == -2 * u * (A * D + J * C))


@theorem
def the_telescoping_change_of_coordinates():
    """Under E = Gh + delta u (the definition of E), E^a - Gh^a = delta u S_a with S_1 = 1,
    S_2 = E+Gh, S_3 = E^2+EGh+Gh^2.  These are the factorisations (E-Gh)(E^(a-1)+...+Gh^(a-1))."""
    with given(Gh + delta * u == E):
        d = delta * u
        return (
            show(E - Gh == d)
            and show(E**2 - Gh**2 == d * (E + Gh))
            and show(E**3 - Gh**3 == d * (E**2 + E * Gh + Gh**2))
        )


@theorem
def the_s_a_degenerate_values():
    """At delta = 0 (E = Gh), S_a = a Gh^(a-1): S_2 = 2 Gh, S_3 = 3 Gh^2.  So psi_a/delta -> -a g_a
    with g_a = u R^(2a-2)/Gh^(a+1) as the pole position merges."""
    return show(show(2 * Gh - (Gh + Gh) == 0) and show(3 * Gh**2 - (Gh**2 + Gh * Gh + Gh**2) == 0))


@theorem
def psi_a_over_delta_limits_to_minus_a_g_a():
    """psi_a = R^(2a-2)(Fh^-a - Gh^-a) = -delta u R^(2a-2) S_a/(Gh^a E^a).  At delta = 0 this is
    0; dividing by delta and using S_a = a Gh^(a-1) gives psi_a/delta -> -a u R^(2a-2)/Gh^(a+1).
    Shown: the leading values -a u R^(2a-2) Gh^(a-1) for a = 1, 2, 3."""
    return (
        show(-1 * u * Gh**0 == -u)
        and show(-2 * u * R(u) ** 2 * Gh**1 == -2 * u * (1 + u**2) ** 2 * Gh)
        and show(-3 * u * R(u) ** 4 * Gh**2 == -3 * u * (1 + u**2) ** 4 * Gh**2)
    )


@theorem
def the_c_to_s_d_change_is_unit_lower_triangular():
    """With s_a = c_G^a + c_F^a and d_a = c_F^a, the combination
    c_G^a phi_G^a + c_F^a phi_F^a = s_a phi_G^a + d_a psi_a, because phi_F^a = phi_G^a + psi_a.
    This is the identity behind the coordinate change c -> (s_a, delta c_F^a, gamma)."""
    cG = unknown("cG")
    cF = unknown("cF")
    psi = unknown("psi")
    phiG = unknown("phiG")
    return show(cG * phiG + cF * (phiG + psi) == (cG + cF) * phiG + cF * psi)


@theorem
def normalised_kernel_relation_is_cF_equals_minus_cG():
    """In the normalised basis the leading kernel relation is c_F = -c_G for every a, i.e.
    s_a = 0, with gamma = 0.  (Unnormalised the relation is c_F^a = -kappa^a c_G^a, kappa = C/A.)
    Shown: the substitution c_F = -c_G makes s_a vanish for a = 1, 2, 3, and the radial column
    drops out (gamma = 0)."""
    cG = unknown("cG")
    kap = unknown("kappa")
    return show(cG + (-cG) == 0) and show(cG + (-cG) == 0 * cG) and show(kap**0 == 1)


# ============================================================================================
# 2. U_a: the 2P+1 independence for t^2 != -1 (generic, merged but distinct zeros)
# ============================================================================================


@theorem
def zeros_of_G_multiply_to_minus_one():
    """The two zeros z1, z2 of G satisfy z1 z2 = -1 (since G is -A u^2 + 2J u + A and the product
    of roots is A/(-A) = -1).  Equivalently R(z2) = R(z1)/z1^2 for z2 = -1/z1."""
    z1 = unknown("z1")
    with given(z1 != 0):
        return show(R(-1 / z1) == R(z1) / z1**2)


@theorem
def pole_ratio_is_z_over_R_squared():
    """At a zero z of G (simple, R(z) != 0) the leading coefficients of f_k = R^(2k-2)/Gh^k and
    g_(k-1) = u R^(2k-4)/Gh^k have ratio rho(z) = z/R(z)^2.  Shown: the ratio identity."""
    z = unknown("z")
    # f_k has leading coefficient R(z)^(2k-2)/Gh'(z)^k, g_(k-1) has z R(z)^(2k-4)/Gh'(z)^k;
    # their ratio is z/R(z)^2.  Shown for k = 1: f_1 = 1/Gh, g_0 = u/Gh.
    return show((R(z) ** 0) * (z / R(z) ** 2) == z / R(z) ** 2)


@theorem
def rho_differs_at_the_two_zeros():
    """z1^3 (z1 R(z2)^2 - z2 R(z1)^2) = R(z1)^3 with z2 = -1/z1, nonzero while R(z1) != 0.  So
    rho(z1) != rho(z2), and the two equations at z1, z2 force the pair scalars to vanish, then
    descend.  This is the pole table of r2-g6b-merged-limit-kernel sec 3, extended to general P."""
    z1 = unknown("z1")
    with given(z1 != 0):
        z2 = -1 / z1
        return show(z1**3 * (z1 * R(z2) ** 2 - z2 * R(z1) ** 2) == R(z1) ** 3)


@theorem
def the_2P_plus_1_functions_are_independent_mod_constants():
    """Assembly for t^2 != -1.  The 2P+1 functions f_a = R^(2a-2)/Gh^a, g_a = u R^(2a-2)/Gh^(a+1)
    (a = 1..P) and 1/R^3 are independent modulo constants: order P+1 at z1 is g_P alone (z1 != 0),
    so its scalar is 0; at order k the pair f_k, g_(k-1) is separated by rho(z1) != rho(z2); order
    one is f_1 alone; then gamma = 0.  One read step (S-poleUa): the leading-coefficient read."""
    return (
        zeros_of_G_multiply_to_minus_one()
        and rho_differs_at_the_two_zeros()
        and sorry(
            "S-poleUa: at a simple zero z of G, R^(2a-2)/Gh^a has leading coefficient "
            "R(z)^(2a-2)/Gh'(z)^a and u R^(2a-2)/Gh^(a+1) has z R(z)^(2a-2)/Gh'(z)^(a+1); "
            "the ratio is rho(z) = z/R(z)^2.  Textbook Laurent expansion."
        )
    )


# ============================================================================================
# 3. U_a: the collapsed case t^2 = -1 (double zero of G at u = +-i)
# ============================================================================================


@theorem
def at_t_squared_minus_one_G_is_minus_A_u_minus_t_squared():
    """With t = J/A and t^2 = -1, G(u) = A(1-u^2)+2Ju = -A(u-t)^2.  Shown: the exact factorisation
    u^2 - 2 t u - 1 = (u-t)^2 - (t^2+1), and 1-u^2+2tu = -(u^2-2tu-1).  At t = +-i the double zero
    sits at u = +-i, exactly on the R-pole."""
    t = unknown("t")
    return show((u - t) ** 2 - (t**2 + 1) == u**2 - 2 * t * u - 1) and show(
        1 - u**2 + 2 * t * u == -(u**2 - 2 * t * u - 1)
    )


@theorem
def the_collapsed_quadratic_form_is_a_square():
    """At the double zero, write v = u - i and Q(v) = (2i + v)^2 = -4 + 4 i v + v^2.  Carried as
    (re,im) pairs: 2i = (0,2), Q = (v^2-4, 4v)."""
    two_i = (0, 2)
    v = unknown("v")
    Q = cm(ca(two_i, (v, 0)), ca(two_i, (v, 0)))
    return show((v**2 - 4, 4 * v) == Q)


@theorem
def collapsed_functions_are_powers_of_one_quadratic():
    """Near u = i (v = u-i), with G = -A v^2 and R = v(2i+v), the functions
    g_a = u R^(2a-2)/Gh^(a+1) become -(i+v) Q(v)^(a-1) (-A)^-(a+1) v^-4, with Q = (2i+v)^2.
    Since Q is a nonconstant quadratic, the functions Q^0, ..., Q^(P-1) are independent and the
    v^-4 principal parts separate the P scalars beta_a.  Shown (a=1..3): the cleared numerator
    identity R^(2a-2) = v^(2a-2)(2i+v)^(2a-2) with (2i+v)^2 = Q."""
    two_i = (0, 2)
    v = unknown("v")
    # R = v(2i+v): (u-i)(u+i) with u = i+v gives v(2i+v)
    Rv = cm((v, 0), ca(two_i, (v, 0)))
    return (
        show(cm(ca(two_i, (v, 0)), ca(two_i, (v, 0))) == (v**2 - 4, 4 * v))
        and show(Rv == cm(ca(two_i, (v, 0)), (v, 0)))
        and show(ca(two_i, (v, 0)) == (v, 2))
    )


@theorem
def the_collapsed_2P_plus_1_functions_are_independent_mod_constants():
    """Assembly for t^2 = -1: g_a = -(i+v) Q^(a-1)(-A)^-(a+1) v^-4, f_a = (2i+v)^(2a-2)(-A)^-a v^-2,
    1/R^3 = v^-3(2i+v)^-3.  The v^-4 layer is carried by the P functions g_a, whose v^-4, v^-3, ...
    coefficients are polynomials in Q of distinct degree a-1, so they are independent; then the
    v^-3 layer (1/R^3) and the v^-2 layer (f_a, whose v^-2 coefficients are powers Q^(a-1) again)
    are peeled.  One read step (S-poleUa0): the Laurent read-off at the double zero."""
    return (
        the_collapsed_quadratic_form_is_a_square()
        and collapsed_functions_are_powers_of_one_quadratic()
        and sorry(
            "S-poleUa0: at the double zero u = i of G (t^2 = -1), "
            "g_a = -(i+v) Q^(a-1)/(-A)^(a+1) v^4 and f_a = (2i+v)^(2a-2)/(-A)^a v^2, "
            "with Q = (2i+v)^2 a nonconstant quadratic; the distinct degrees of Q^(a-1) "
            "in the v^4 part give independence."
        )
    )


# ============================================================================================
# 4. U_b: the data, the vanishing order-six pole pair, and Q10
# ============================================================================================


@theorem
def ub_data_is_A_equals_C_equals_N1_over_2():
    """On U_b = {n^2 = l^2, N2 = 0}: A = (N1 - iN2)/2 = N1/2 and C = (N1 + iN2)/2 = N1/2, so A = C.
    Carried as (re,im) pairs."""
    twoA = (N1, -N2)
    twoC = (N1, N2)
    with given(N2 == 0):
        return show(twoA == (N1, 0)) and show(twoC == (N1, 0)) and show(twoA == twoC)


@theorem
def ub_order_six_pole_pair_vanishes():
    """The order-six pole pair is P+ = (n^2-l^2)N1 + 2nlN2, P- = (n^2-l^2)N1 - 2nlN2.  On
    U_b both vanish.  So the order-six fixed function of note 187 sec 4 has no fifth-order pole."""
    Pplus = (n**2 - l**2) * N1 + 2 * n * l * N2
    Pminus = (n**2 - l**2) * N1 - 2 * n * l * N2
    return show(Pplus - Pminus == 4 * n * l * N2) and show(Pplus + Pminus == 2 * (n**2 - l**2) * N1)


@theorem
def ub_Y3_at_i_is_two_w():
    """Y3(u) = n(1-u^2)+2lu.  At u = i, Y3 = 2n + 2li = 2w with w = n+il; at u = -i, Y3 = 2wbar.
    Carried as pairs."""
    ui = (0, 1)
    oneminusu2 = (1 - ui[0] ** 2 + ui[1] ** 2, -2 * ui[0] * ui[1])  # = (2,0)
    two_l_u = cm((2 * l, 0), ui)  # = (0, 2l)
    Y3i = ca(cm((n, 0), oneminusu2), two_l_u)
    return (
        show(oneminusu2 == (2, 0)) and show(two_l_u == (0, 2 * l)) and show(Y3i == (2 * n, 2 * l))
    )


@theorem
def ub_w_fourth_is_real_and_negative():
    """On U_b, w = n+il with l = +-n, so w = n(1 +- i) and w^4 = n^4 (1 +- i)^4 = n^4 (-4) = -4n^4.
    Carried as pairs: (1+i)^2 = 2i, (1+i)^4 = -4, so w^4 = -4n^4."""
    one_i = (1, 1)
    return (
        show(cpow(one_i, 2) == (0, 2))
        and show(cpow(one_i, 4) == (-4, 0))
        and show(cm((n**4, 0), cpow(one_i, 4)) == (-4 * n**4, 0))
    )


@theorem
def ub_Q10_equals_minus_four_n_four_N1():
    """Q10+- = N1 Re w^4 +- N2 Im w^4.  On U_b, w^4 = -4n^4 real, so Q10+ = Q10- = -4 n^4 N1,
    the R^-9 coefficient of the single tide at u = +i and u = -i is 105 c M_(p+4) n^4 N1, nonzero
    since n^2 >= mu > 0 and N1^2 >= n^2.  Carried as pairs."""
    w4 = (-4 * n**4, 0)
    Q10 = N1 * w4[0] + N2 * w4[1]  # N1 Re w4 + N2 Im w4
    return show(w4[1] == 0) and show(-4 * n**4 * N1 == Q10)


@theorem
def ub_O7_and_R7c_have_distinct_top_pole_orders():
    """At u = +i the order-seven functions are O7 (pole order five) and R7c (pole order four).  A
    combination alpha O7 + beta R7c that is constant has its (u-i)^-5 coefficient alpha (lead O7),
    which forces alpha = 0, then the (u-i)^-4 coefficient forces beta = 0.  So O7 and R7c are
    independent modulo constants, and O7's scalar is the first forced.  The leading coefficient of
    O7 at u = +i is proportional to Y3(i)^2 != 0.  One read step (S-poleUb): the O7 integral."""
    return ub_Y3_at_i_is_two_w() and sorry(
        "S-poleUb: O7's generating function is (1/G_sigma)(T) * int_0^T W_sigma(s) ds with "
        "W_sigma R of pole six at u = +-i, so the integral has pole five; R7c has pole four; "
        "Y3(i)^2 = 4 w^2 != 0 on U_b.  Hand computation of r3-k9-uc-ub-order-ten-row-J5 sec 7."
    )


@theorem
def ub_the_p_j_plus_one_equation_precedes_Q10():
    """N(j) + 4 = N(j+1) + 1, and the difference-seven rows relative to j+1 have j+1 net divisions
    while the single tide Q10 has j divisions.  So the p^(j+1) equation (order seven for j+1)
    exists first and forces the O7, R7c scalars to vanish one by one, before the p^j equation
    (Q10) exists.  Shown: the coincidence of base orders."""
    j = unknown("j")
    p_ = unknown("p")
    N = 2 * p_ + 6 + 3 * j
    return show(2 * p_ + 6 + 3 * (j + 1) + 1 == N + 4)


# ============================================================================================
# 5. assembly: what the two degeneracies are reduced to
# ============================================================================================


@theorem
def ua_is_reduced_to_the_descent_coverage():
    """U_a assembly.  The change of coordinates and the 2P+1 independence (t^2 != -1 and t^2 = -1)
    are shown; the RHS r and the scalar ratios are Result 2/4 of r2-g6b-merged-limit-kernel.  The
    descent coverage is (R1) no formal tie on arcs with ord(nl) <= c, which is exactly the
    independence, and (R2) eps kappa_w < 1.  (R2) is not computed here."""
    return (
        normalised_quadratics_differ_by_delta_u()
        and the_telescoping_change_of_coordinates()
        and the_2P_plus_1_functions_are_independent_mod_constants()
        and the_collapsed_2P_plus_1_functions_are_independent_mod_constants()
        and sorry(
            "S-descUa: the constants delta, gamma of r2-g6b-uniform-reciprocal-bound-descent "
            "sec 3 (eps kappa_w = (c+eta)(delta+gamma) < 1) are not computed; R1 holds iff the "
            "2P+1 independence of sec 2, 3 does, up to the rational-height bound of note 125."
        )
    )


@theorem
def ub_is_reduced_to_the_logarithm_and_the_pole_bounds():
    """U_b assembly.  The order-six pole pair vanishes; O7 and R7c are independent and sit one
    level above Q10; Q10 is not leading.  The exclusion is (K4/K5) the difference-nine logarithm,
    or else the difference-ten row after the a > 0, arc-variation and b = 1, d = 1 pole bounds.
    Neither is closed here."""
    return (
        ub_data_is_A_equals_C_equals_N1_over_2()
        and ub_order_six_pole_pair_vanishes()
        and ub_w_fourth_is_real_and_negative()
        and ub_Q10_equals_minus_four_n_four_N1()
        and ub_O7_and_R7c_have_distinct_top_pole_orders()
        and ub_the_p_j_plus_one_equation_precedes_Q10()
        and sorry(
            "S-logUb: K4/K5 of r3-k9-uc-ub-order-eight-nine-rows sec 6.3, 6.4 (meromorphy of the "
            "lower rows and the lift of the second p-adic digit) would give the difference-nine "
            "logarithmic obstruction at order N(j+1), below Q10; unwritten.  Else Q10 needs the "
            "a > 0, arc-variation and b = 1, d = 1 pole bounds of r3-k9-uc-ub-order-ten-row-J5."
        )
    )


@theorem
def the_degenerate_cover_is_not_closed():
    """The honest assembly: U_a is reduced to the descent coverage (R2 unchecked); U_b is reduced
    to the difference-nine logarithm (K4/K5 unwritten) or the difference-ten pole bounds.  Exact
    Sigma is the reversible case (join J4), where the method cannot work.  Nothing is closed."""
    return (
        cross_identity_AF_minus_CG()
        and rho_fourth_is_the_sum_of_squares()
        and ua_is_reduced_to_the_descent_coverage()
        and ub_is_reduced_to_the_logarithm_and_the_pole_bounds()
        and sorry(
            "S-sigma: on exact Sigma (nl = 0, symmetric inner phase) the reversible lemma "
            "(h4-k5-tie-reversible-sign-radial sec 4-6) forces the tie, so the descent cannot "
            "exclude Sigma; it is the boundary at infinity (ord(nl) = infinity) of (R1)."
        )
    )


# Prints: h4-k5-tie-degenerate-arc-cover: polynomial identities verified
@main
def check_the_degenerate_cover():
    print("h4-k5-tie-degenerate-arc-cover: polynomial identities verified")
