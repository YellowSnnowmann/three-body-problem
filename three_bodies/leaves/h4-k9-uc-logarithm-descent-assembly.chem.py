"""Exact identities for the U_b log-descent assembly (leaf h4-k9-uc-logarithm-descent-assembly).

Joins by reading or by hand (the .md lists them in full):
  J1  Note 125 sec 1 (read): F = sum s^j J_j with J_j polynomials of degree O(j+1) in the
      bounded coordinates, and the identity set (3).  The descent's no-arc claim is
      note 125 sec 3 (Claim, read).
  J2  Note 126 sec 4 (read): the height descent with subpower coordinates; the
      rescaling-invariance of the exponent product eps*kappa (note 126 sec 4).
  J3  Notes 186 sec 4 and 187 secs 1-4 (read): the apsidal arc, the chart
      Y(u) = (1-u^2)N + 2uP, R = 1+u^2, aT = u+u^3/3, Y3 = n(1-u^2)+2lu, and the
      adjoined reciprocals of nl, n^2-l^2, the squared projection and the tilt numerator.
  J4  Note 129 secs 4, 5, 7 (quoted only; read in full by the leaves cited): the leading
      rows at order N(j+1), the second p-adic digit, and the a > 0 rows A_a, B_1, A_2.
  J5  Leaves h4-k9-uc-ub-monodromy-nonzero and h4-k9-uc-second-digit-fixed-part (read):
      the exact U_b algebra, the nonzero monodromy of the distinguished logarithm, and the
      order-nine second-digit obstruction at a = 0.  Their named sorries S1 to S3 are
      inherited here and named again below.
  J6  Leaf r2-g6b-uniform-reciprocal-bound-descent (read): delta, gamma, Statement R, the
      toy of its sec 4, and Proposition 1 (rescale invariance).
  J7  Leaf h4-k9-uc-selected-prime-transfer (read): the arc-before-prime quantifier
      (Q-fixed), its J4, and the finite bad set B(A).

The program checks exact polynomial identities, the nonzero constant terms at the
constant point, and the exponent arithmetic.  It says nothing about monodromy,
power series, or integrals: those are the markdown's sections 2 to 4 and the named
sorries below.  No float appears anywhere.
"""

from chemlean import *

# ---- 1. the fixed units at the constant point of an exact U_b arc -----------------------------


@theorem
def nl_is_plus_or_minus_n_squared():
    """On U_b (l^2 = n^2) one has nl = +-n^2, so (nl)^2 = n^4 and n != 0 when nl != 0."""
    n, lpar = unknown("n"), unknown("l")
    with given(lpar**2 == n**2, example=[n == 1, lpar == 1]):
        return show((n * lpar) ** 2 == n**4)


@theorem
def nl_nonzero_gives_n_nonzero():
    """l^2 = n^2 and nl != 0 force n^2 != 0, hence n != 0."""
    n, lpar = unknown("n"), unknown("l")
    with given(lpar**2 == n**2, n * lpar != 0, example=[n == 1, lpar == 1]):
        return show(n**2 != 0)


@theorem
def squared_projection_is_at_least_one_half():
    """N1^2 + n^2 = 1 and n^2 <= 1/2 give N1^2 >= 1/2 > 0, so N1 != 0."""
    N1, n = unknown("N1"), unknown("n")
    with given(N1**2 + n**2 == 1, n**2 <= 1 / 2, example=[N1 == 1, n == 0]):
        return show(N1**2 >= 1 / 2)


@theorem
def first_component_of_p_is_minus_nl_over_n1():
    """N1 P1 + nl = 0 with N1 != 0 gives P1 = -nl/N1."""
    N1, P1, nl = unknown("N1"), unknown("P1"), unknown("nl")
    with given(N1 * P1 + nl == 0, N1 != 0, example=[N1 == 1, P1 == -1, nl == 1]):
        return show(P1 + nl / N1 == 0)


@theorem
def first_component_of_p_is_nonzero():
    """N1 P1 = -nl with N1 != 0 and nl != 0 gives P1^2 > 0, hence P1 != 0."""
    N1, P1, nl = unknown("N1"), unknown("P1"), unknown("nl")
    with given(N1 * P1 + nl == 0, N1 != 0, nl != 0, example=[N1 == 1, P1 == 1, nl == -1]):
        return show(P1**2 > 0, using=[N1**2 * P1**2 - nl**2 == 0])


@theorem
def p2_squared_is_one_minus_two_n_squared_over_n1_squared():
    """On U_b, with Q = P2^2, one has N1^2 Q = 1 - 2 n^2, so Q > 0 exactly when n^2 < 1/2."""
    N1, P1, Q, n = (unknown(s) for s in ("N1", "P1", "Q", "n"))
    with given(
        N1**2 + n**2 == 1,
        P1**2 + Q + n**2 == 1,
        N1 * P1 + n**2 == 0,
        example=[N1 == 4 / 5, P1 == -9 / 20, Q == 7 / 16, n == 3 / 5],
    ):
        return show(N1**2 * Q + 2 * n**2 == 1)


@theorem
def p2_squared_nonzero_below_the_boundary():
    """n^2 < 1/2 and N1^2 Q = 1 - 2 n^2 with N1 != 0 give Q > 0, so P2 != 0."""
    N1, Q, n = unknown("N1"), unknown("Q"), unknown("n")
    with given(
        N1**2 * Q + 2 * n**2 == 1,
        N1 != 0,
        n**2 < 1 / 2,
        example=[N1 == 4 / 5, Q == 7 / 16, n == 3 / 5],
    ):
        return show(Q > 0)


# ---- 2. the separating coefficient is independent of the unknown scalar -----------------------


@theorem
def u_coefficient_of_the_numerator_is_fixed():
    """N_+ = C_+ R^2 + Dbar Y3^2 has odd part 4 nl Dbar (u - u^3): its u-coefficient is 4 nl Dbar.

    It is independent of the unknown C_+.  Y3 = n(1-u^2) + 2 l u and R = 1 + u^2.
    """
    Cp, Dbar, n, lpar, u = (unknown(s) for s in ("Cp", "Dbar", "n", "l", "u"))
    R = 1 + u**2
    Y3 = n * (1 - u**2) + 2 * lpar * u
    Np = Cp * R**2 + Dbar * Y3**2
    Nm = Cp * (1 + (-u) ** 2) ** 2 + Dbar * (n * (1 - (-u) ** 2) + 2 * lpar * (-u)) ** 2
    return show((Np - Nm) / 2 == 4 * n * lpar * Dbar * (u - u**3))


@theorem
def square_of_n_plus_li_has_vanishing_real_part():
    """On U_b (l^2 = n^2) the real part n^2 - l^2 of (n+l i)^2 vanishes, so it is 2 n l i."""
    n, lpar = unknown("n"), unknown("l")
    with given(lpar**2 == n**2, example=[n == 1, lpar == 1]):
        return show(n**2 - lpar**2 == 0)


@theorem
def separating_functional_of_the_tide_is_fixed():
    """N_+(i) = 4 Dbar (n+l i)^2 = 8 Dbar n l i on U_b, so N_+(i)/(2i)^5 = Dbar n l / 4.

    The factor i cancels: 4 Dbar (2 n l i) / (32 i) = Dbar n l / 4.
    """
    Dbar, n, lpar = unknown("Dbar"), unknown("n"), unknown("l")
    with given(lpar**2 == n**2, example=[n == 1, lpar == 1]):
        return show(4 * Dbar * (2 * n * lpar) / 32 == Dbar * n * lpar / 4)


@theorem
def monodromy_value_is_nonzero():
    """kappa != 0, Dbar != 0 and nl != 0 give kappa Dbar nl/4 != 0: the monodromy is nonzero."""
    kappa, Dbar, nl = unknown("kappa"), unknown("Dbar"), unknown("nl")
    with given(kappa != 0, Dbar != 0, nl != 0, example=[kappa == 1, Dbar == 1, nl == 1]):
        return show(kappa * Dbar * nl / 4 != 0)


# ---- 3. what the reciprocal costs, and why U_b does not need it --------------------------------


@theorem
def rescaling_the_parameter_leaves_the_growth_ratio_unchanged():
    """s = sigma^m: size exponent eps becomes m eps and degree growth kappa becomes kappa/m."""
    eps, kappa, m = (unknown(x) for x in ("eps", "kappa", "m"))
    with given(m != 0, example=[eps == 1, kappa == 1, m == 1]):
        return show((m * eps) * (kappa / m) == eps * kappa)


@theorem
def literal_height_exponent_gives_the_borderline():
    """With w = 1/q of size eps = E and division cost gamma, E gamma = 1, so
    E(delta+gamma) = 1 + E delta >= 1.

    So Statement R's condition eps*(delta+gamma) < 1 fails for every delta >= 0 at the literal
    height exponent E, and by rescaling invariance no bounded rescaling repairs it.
    """
    E, delta, gamma = unknown("E"), unknown("delta"), unknown("gamma")
    with given(E * gamma == 1, E > 0, delta >= 0, example=[E == 1, gamma == 1, delta == 0]):
        return show(E * (delta + gamma) == E * delta + 1) and show(E * (delta + gamma) >= 1)


@theorem
def dropping_the_reciprocal_makes_the_loss_zero():
    """With no adjoined reciprocal the size exponent is eps = 0, so eps*(delta+gamma) = 0 < 1."""
    delta, gamma = unknown("delta"), unknown("gamma")
    return show(0 * (delta + gamma) == 0) and show(0 * (delta + gamma) < 1)


@theorem
def a_bounded_coordinate_costs_no_power_of_s():
    """A coordinate bounded by a fixed constant has size exponent 0: its loss factor is s^0 = 1."""
    s = unknown("s")
    with given(s != 0, example=[s == 1 / 2]):
        return show(s**0 == 1)


# ---- 4. the assembly: exact U_b and the nonzero monodromy constant term ------------------------


@theorem
def ub_assembly():
    """The U_b assembly, with every analytic step named.

    Shown here: the fixed units (nl = +-n^2 != 0, N1^2 >= 1/2, P1 = -nl/N1 != 0,
    P2 != 0 for n^2 < 1/2), the C_+-independent u-coefficient 4 nl Dbar of N_+, and the
    nonzero monodromy value kappa Dbar nl/4.  The reciprocal bookkeeping is sections 3
    of the markdown: with no 1/(n^2-l^2) and no 1/N2 adjoined, eps = 0 and the loss is 0.

    Missing: the lift K5, the term classification, and the minus-branch unit.  These are
    the named sorries S1 to S3 below.
    """
    return (
        nl_is_plus_or_minus_n_squared()
        and nl_nonzero_gives_n_nonzero()
        and squared_projection_is_at_least_one_half()
        and first_component_of_p_is_minus_nl_over_n1()
        and first_component_of_p_is_nonzero()
        and p2_squared_is_one_minus_two_n_squared_over_n1_squared()
        and p2_squared_nonzero_below_the_boundary()
        and u_coefficient_of_the_numerator_is_fixed()
        and square_of_n_plus_li_has_vanishing_real_part()
        and separating_functional_of_the_tide_is_fixed()
        and monodromy_value_is_nonzero()
        and dropping_the_reciprocal_makes_the_loss_zero()
        and sorry(
            "S1 (K5): the second p-adic digit lifts to characteristic zero and its generating "
            "sum is a polynomial in T of degree at most one (r3-k9-uc-ub-order-eight-nine-rows "
            "sec 6.4, read not written)"
        )
        and sorry(
            "S2 (module): every term of the second-digit generating identity is rational in u, "
            "the leading plus logarithm, the minus logarithm, or a single time-convolution of a "
            "rational function; the convolution monodromy is a scalar residue in u, and the "
            "only u-dependent log coefficient is kappa_+ H_+ (note 129 secs 4 and 7, quoted)"
        )
        and sorry(
            "S3 (minus branch unit): for 0 < n^2 < 1/2 the identity N1^2 P2^2 = 1-2n^2 makes "
            "P2 != 0, so F(-u0) != 0 and log F is analytic at u0 (checked above at t = 0, "
            "then by continuity on the arc)"
        )
    )


# Prints:
#
#     The program checks the exact U_b units and the exponent arithmetic.
#     Every analytic step is a named sorry; see the markdown.
#
@main
def report():
    print("exact U_b units, fixed u-coefficient and exponent bookkeeping checked")
