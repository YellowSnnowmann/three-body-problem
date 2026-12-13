"""Exact U_b algebra and the monodromy obstruction (leaf h4-k9-uc-ub-monodromy-nonzero).

Joins by reading or by hand (the markdown beside this file lists them in full):
  J1  Note 187 sec 2 (read): the chart Y(u) = (1-u^2) N + 2u P, R = 1+u^2,
      a T = u+u^3/3, the two time signs u and -u, and the two quadratics
      G = A(1-u^2)+2Ju (plus sign) and F = C(1-u^2)-2Du (minus sign), with
      A=N.g_+, C=N.g_-, J=P.g_+, D=P.g_- and g_+=(1,-i,0)/2, g_-=(1,i,0)/2.
      The plus signed-time derivative is +a/R d/du and the minus one is its
      negative, so the minus branch is the function of u obtained by u -> -u,
      whose quadratic is F(u) (the s = -1 case of G_s(sT)).  See the markdown
      Section 2 for why the minus logarithm is log F(u), not log F(-u).
  J2  Note 187 sec 2 (read): at an exact apsis N.P = 0; the descent adjoins
      the reciprocal of the squared projection onto the binary plane, which on
      U_b is N1^2+N2^2 = 1-n^2, so N1 != 0.
  J3  Note 129 sec 4 (read): Dbar = 3 c alpha gamma (alpha^2-gamma^2)/4, and
      alpha != gamma with positive masses gives Dbar != 0.
  J4  K1, K2 of r3-k9-uc-ub-order-eight-nine-rows (read): the leading rows at
      order N(j+1) are B0^n of G_sigma^p R^(-2p) H_sigma with
      H_sigma = C_sigma R^-3 + Dbar Y3^2 R^-5, and the family over n is one
      generating function L_sigma(T) = g (ell_sigma(sigma T) - ell_sigma(0))
      H_sigma(sigma T) of the signed time T, ell_sigma = log(G_sigma/R^2).
  J5  K5 (read, named sorry S1 below): the second p-adic digit lifts to
      characteristic zero and its generating sum is a polynomial in T of
      degree at most one near T = 0.
  J6  K4 (read, named sorry S2 below): the term classification of the
      second-digit equation (rational functions, the two leading logarithms,
      single time-convolutions, arc variations polynomial in u and T).
  J7  Note 128 sec 3 (read): T'(u) = R(u)/a != 0 away from u = +-i, so T is a
      local coordinate at every u != +-i.
  J8  K3 of the r3 leaf (read): on U_b, A = C = N1/2; the launch phase of the
      weights (h77 join 3) was not checked.

The program checks exact polynomial identities over the U_b relations and the
nonvanishing of fixed scalars. It says nothing about the analytic monodromy;
that is the markdown's Sections 2 and 3, resting on the named sorries S1, S2.
"""

from chemlean import *

# ---- 1. the fixed u-coefficient of the numerator ---------------------------------------------


@theorem
def u_coefficient_of_y3_squared_plus_c_r_squared():
    """The odd part of Y3^2 + c R^2 is 4 n l (u - u^3), for every c.

    Y3 = n(1-u^2)+2lu and R = 1+u^2.  The u-coefficient of Y3^2 is 4nl; R^2 is even.
    """
    n, l, u, c = unknown("n"), unknown("l"), unknown("u"), unknown("c")
    R = 1 + u**2
    Y3 = n * (1 - u**2) + 2 * l * u
    Fp = Y3**2 + c * R**2
    Rm = 1 + (-u) ** 2
    Y3m = n * (1 - (-u) ** 2) + 2 * l * (-u)
    Fm = Y3m**2 + c * Rm**2
    return show((Fp - Fm) / 2 == 4 * n * l * (u - u**3))


@theorem
def u_coefficient_of_numerator_is_fixed():
    """The odd part of N_+ = C_+ R^2 + Dbar Y3^2 is 4 n l Dbar (u - u^3).

    The u-coefficient 4 n l Dbar is independent of the unknown C_+.
    """
    Cp, Dbar, n, l, u = (unknown(s) for s in ("Cp", "Dbar", "n", "l", "u"))
    R = 1 + u**2
    Y3 = n * (1 - u**2) + 2 * l * u
    Np = Cp * R**2 + Dbar * Y3**2
    Rm = 1 + (-u) ** 2
    Y3m = n * (1 - (-u) ** 2) + 2 * l * (-u)
    Nm = Cp * Rm**2 + Dbar * Y3m**2
    return show((Np - Nm) / 2 == 4 * n * l * Dbar * (u - u**3))


@theorem
def fixed_u_coefficient_is_nonzero():
    """Given nl != 0 and Dbar != 0, the fixed coefficient 4 nl Dbar is not zero.

    This is the coefficient that makes H_+ a nonzero function, whatever C_+ is.
    """
    nl, Dbar = unknown("nl"), unknown("Dbar")
    with given(nl != 0, Dbar != 0):
        return show(4 * nl * Dbar != 0)


@theorem
def separating_functional_value_is_nonzero():
    """The coefficient of (u-i)^-5 in H_+ is Dbar nl/4, not zero.

    ell(phi) = lim_{u->i} (u-i)^5 phi(u) and ell(H_+) = Dbar nl/4.
    """
    nl, Dbar = unknown("nl"), unknown("Dbar")
    with given(nl != 0, Dbar != 0):
        return show(Dbar * nl / 4 != 0)


# ---- 2. the discriminants of G and F ----------------------------------------------------------


@theorem
def discriminant_real_part_identity():
    """N1^2 - P2^2 = P1^2 on U_b (the real part of A^2+J^2)."""
    N1, P1, P2, n, l = (unknown(s) for s in ("N1", "P1", "P2", "n", "l"))
    with given(
        N1**2 + n**2 == 1,
        P1**2 + P2**2 + l**2 == 1,
        l**2 == n**2,
        example=[N1 == 1, P1 == 0, P2 == 1, n == 0, l == 0],
    ):
        return show(N1**2 - P2**2 - P1**2 == 0)


@theorem
def discriminant_equals_p1_times_j():
    """A^2+J^2 = P1 J as a pair of real identities, with A=N1/2, J=(P1-iP2)/2.

    Real part: N1^2/4 + P1^2/4 - P2^2/4 = P1^2/2.  Imaginary part:
    2 (P1/2)(-P2/2) = P1 (-P2/2).  The same with C=N1/2, D=(P1+iP2)/2 gives
    C^2+D^2 = P1 D.
    """
    N1, P1, P2, n, l = (unknown(s) for s in ("N1", "P1", "P2", "n", "l"))
    with given(
        N1**2 + n**2 == 1,
        P1**2 + P2**2 + l**2 == 1,
        l**2 == n**2,
        example=[N1 == 1, P1 == 0, P2 == 1, n == 0, l == 0],
    ):
        return show(N1**2 / 4 + P1**2 / 4 - P2**2 / 4 == P1**2 / 2) and show(
            2 * (P1 / 2) * (-P2 / 2) == P1 * (-P2 / 2)
        )


@theorem
def discriminant_is_nonzero_given_p1():
    """P1 != 0 gives P1^2/2 > 0, so the discriminants 4(A^2+J^2) = 4 P1 J and
    4(C^2+D^2) = 4 P1 D are not zero (J and D have first component P1/2 != 0)."""
    P1 = unknown("P1")
    with given(P1 != 0, example=[P1 == 1]):
        return show(P1**2 / 2 > 0)


@theorem
def G_at_i_imaginary_part_is_nonzero():
    """A+iJ = ((N1+P2) + i P1)/2 has imaginary part P1/2 != 0, so G(i) != 0.

    G(-i) = 2(A-Ji) is the conjugate computation.
    """
    P1 = unknown("P1")
    with given(P1 != 0, example=[P1 == 1]):
        return show(P1 / 2 != 0)


@theorem
def F_at_i_imaginary_part_is_nonzero():
    """C-iD = ((N1+P2) - i P1)/2 has imaginary part -P1/2 != 0, so F(i) != 0.

    F(-i) = 2(C+Di) is the conjugate computation.  Thus no zero of G or F is
    at u = +-i, and R(u0) != 0, T'(u0) != 0 at every zero.
    """
    P1 = unknown("P1")
    with given(P1 != 0, example=[P1 == 1]):
        return show(-P1 / 2 != 0)


@theorem
def G_minus_F_is_two_u_p1():
    """On U_b (A = C): G - F = 2 u (J+D) = 2 u P1, so G and F have no common zero.

    A common zero would need u = 0 (as P1 != 0), and G(0) = A != 0.
    """
    A, C, J, D, P1, u = (unknown(s) for s in ("A", "C", "J", "D", "P1", "u"))
    G = A * (1 - u**2) + 2 * J * u
    F = C * (1 - u**2) - 2 * D * u
    with given(A == C, J + D == P1, example=[A == 1, C == 1, J == 2, D == 3, P1 == 5, u == 0]):
        return show(G - F == 2 * u * P1)


# ---- 3. the minus branch is analytic at a zero of G (program-checked) --------------------------


@theorem
def f_at_root_of_g_is_minus_two_p1_u0():
    """At a zero u0 of G, on U_b (A = C): F(u0) = -2 P1 u0.

    Since G - F = 2 u P1 and G(u0) = 0, F(u0) = -2 P1 u0.  This is the exact
    statement that replaces the draft's F(-u0); the minus-branch quadratic is
    F(u), not F(-u).
    """
    A, C, J, D, P1, u0 = (unknown(s) for s in ("A", "C", "J", "D", "P1", "u0"))
    G0 = A * (1 - u0**2) + 2 * J * u0
    F0 = C * (1 - u0**2) - 2 * D * u0
    with given(
        G0 == 0,
        A == C,
        J + D == P1,
        example=[u0 == 1, A == 1, C == 1, J == 0, D == 0, P1 == 0],
    ):
        return show(F0 == -2 * P1 * u0)


@theorem
def f_at_root_of_g_is_nonzero():
    """P1 != 0 and u0 != 0 give F(u0) = -2 P1 u0 != 0.

    u0 != 0 because G(0) = A != 0, so 0 is not a zero of G; this is the input
    from (Ub3) that the adjoined squared projection supplies.  Hence the
    minus-branch logarithm log F(u) is analytic at every zero u0 of G, with no
    restriction on n^2.
    """
    P1, u0 = unknown("P1"), unknown("u0")
    with given(P1 != 0, u0 != 0, example=[P1 == 1, u0 == 1]):
        return show(-2 * P1 * u0 != 0)


# ---- 4. the conditional obstruction -----------------------------------------------------------


@theorem
def ub_monodromy_obstruction():
    """On exact U_b the lifted generating identity is not a polynomial in T of degree <= 1.

    The shown part: the numerator N_+ = C_+ R^2 + Dbar Y3^2 has the fixed
    u-coefficient 4 nl Dbar != 0 for every unknown C_+, so H_+ = N_+/R^5 is a
    nonzero function and ell(H_+) = Dbar nl/4 != 0; the discriminants
    A^2+J^2 = P1 J, C^2+D^2 = P1 D are nonzero, so the zeros of G and F are
    simple, disjoint and away from u = +-i, so T is a local coordinate at them;
    and the minus-branch quadratic is F(u), so F(u0) = -2 P1 u0 != 0 and the
    minus logarithm is analytic at a zero u0 of G.  The monodromy of the
    distinguished plus term is therefore 2 pi i kappa_+ H_+(u), a nonzero germ.

    The missing part: the lift K5 (S1) turns the family of equations into the
    single identity "sum of generating functions = polynomial in T"; the
    classification K4 (S2) shows every other term's monodromy at u0 is zero or
    a constant, so it cannot cancel the function direction H_+.  These are the
    named sorries below.
    """
    return (
        u_coefficient_of_numerator_is_fixed()
        and fixed_u_coefficient_is_nonzero()
        and separating_functional_value_is_nonzero()
        and discriminant_real_part_identity()
        and discriminant_equals_p1_times_j()
        and discriminant_is_nonzero_given_p1()
        and G_at_i_imaginary_part_is_nonzero()
        and F_at_i_imaginary_part_is_nonzero()
        and G_minus_F_is_two_u_p1()
        and f_at_root_of_g_is_minus_two_p1_u0()
        and f_at_root_of_g_is_nonzero()
        and sorry(
            "S1 (K5): the second p-adic digit lifts to characteristic zero and its "
            "generating sum is a polynomial in T of degree at most one near T = 0 "
            "(r3-k9-uc-ub-order-eight-nine-rows sec 6.4, read not written)"
        )
        and sorry(
            "S2 (K4 module): every other term of the second-digit generating identity is "
            "rational in u, a single time-convolution, or a data-derivative polynomial in u "
            "and T, so its monodromy at a zero u0 of G is zero or a constant; the a>0 rows "
            "have poles in 1/G_sigma but their time integrals have constant residues "
            "(note 129 sec 4 and sec 7, read)"
        )
    )
