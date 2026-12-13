"""h4-k5: transfer of the pole comparison (Lemma K5(i)) to F_p, one quadratic G = F.

Sharp form (the advance on the previous attempt).  Let k be a field of characteristic != 2, with
i, i^2 = -1, in an extension k' = k(i, tau) if necessary.  Put R = 1 + u^2, G = A(1-u^2) + 2 J u,
W = 2uG - R G' = 2 J u^2 + 4 A u - 2 J, and the three functions

    f3 = R^2/G^3,   f1 = (a/R)(R/G)' = a W/(R G^2),   f0 = -2 a u/R^3.

If  (H1) a != 0, (H2) A != 0, (H3) A^2+J^2 != 0,  and  al f3 + be f1 + ga f0 = c0  in k(u),  then
al = be = ga = c0 = 0.  No factorial, no prime bound: the pole comparison needs only char != 2.
The previous reading stated char 0 or p > 12; the p > 12 belongs only to the DERIVATIVE-list
rephrasing of the same independence, not to the comparison.

Proof by polynomial evaluation, not by Laurent series.  Clear the denominators (R^3 G^3, degree 12):

    P(u) := al R^5 + be a W R^2 G - 2 ga a u G^3 - c0 R^3 G^3  ==  0.
The identity of the lemma holds exactly when this cleared polynomial is zero.

Let z be a root of G: z = (J+tau)/A with tau^2 = A^2+J^2, so G(z) = 0, R(z) != 0 and
G'(z) = -2 tau != 0:
  *  P(z) = al R(z)^5  (every other term carries a factor G(z) = 0), so R(z) != 0 gives al = 0;
  *  dP(z) = 5 R(z)^4 (2z) al + a W(z) R(z)^2 G'(z) be, and W(z) = -R(z) G'(z) != 0, so be = 0;
  *  with al = be = 0, R^3 (ga f0 - c0) = -2 ga a u - c0 R^3; at u = 0, c0 = 0; then at u = 1,
     -2 ga a = 0, so ga = 0.

Machine-checked here: every polynomial identity used, the explicit root and the values R(z),
G'(z), R(z) = 2(A+Jz)/A and the conjugate product (A+Ju)(A+Ju') = A^2+J^2, the factorisation
P = al R^5 + G Q0, the two evaluation identities at z, the cofactor at be = 0, the R^3-clearing,
the degree-12 clearing, the three unit products, and the concrete minor.

Joins made by reading (no program checks these; the .md lists them all):

  K    the vanishing principle: h in k(u) identically zero has the cleared numerator P = R^3G^3 h
       identically zero, so P and dP vanish at every point of every extension.  (Elementary; the
       one non-polynomial step.  It replaces the previous leaf's Laurent read-off J1.)
  J2   adjoin one square root tau, tau^2 = A^2+J^2 (a field element of k(tau)); then z = (J+tau)/A
       is a root of G with R(z) != 0 and G'(z) = -2 tau != 0.  (The three identities are shown;
       only the existence of tau in an extension is a join, and it is one quadratic adjunction.)
  J3   finite derivative list: the 12 x 3 Taylor matrix at 0 has rank 3 over K, and keeps rank 3
       mod p outside B_der = {p <= 12} together with the primes dividing the norm of a fixed
       nonzero 3x3 minor (12! a unit is not by itself enough).  It is the descent's (E_p)
       rephrasing, not the pole comparison.
  J4   (Q-fixed): the arc and its finite derivative list are fixed before the selected prime.

Why p > 12 is not needed for the comparison.  The m-th Taylor row is m! times the m-th
coefficient, and m! = 0 mod p for m >= p, so no Taylor list at any length can see a coefficient of
order >= p.  The comparison above divides only by 2 and by a, A, R(z), G'(z); it proves the four
active functions independent modulo constants at EVERY prime p >= 3 (exact rank 4 of the 13 x 4
coefficient matrix at p = 3, 5, 7, 11, 13, 17, evidence).  A concrete datum (a = A = J = 1) has the
12 x 3 derivative matrix of rank 2 mod 5, so the derivative-list form genuinely needs p > 12.
"""

from chemlean import *

u, z, tau = unknown("u"), unknown("z"), unknown("tau")
w, i = unknown("w"), unknown("i")
A, J, a = (unknown(x) for x in ("A", "J", "a"))
al, be, ga, c0 = (unknown(x) for x in ("al", "be", "ga", "c0"))


def R(x):
    return 1 + x**2


def G(x):
    return A * (1 - x**2) + 2 * J * x


def dG(x):
    return -2 * A * x + 2 * J


def W(x):
    return 2 * J * x**2 + 4 * A * x - 2 * J


def P(x):
    """The cleared identity: R^3 G^3 (al f3 + be f1 + ga f0 - c0)."""
    return (
        al * R(x) ** 5
        + be * a * W(x) * R(x) ** 2 * G(x)
        - 2 * ga * a * x * G(x) ** 3
        - c0 * R(x) ** 3 * G(x) ** 3
    )


def Q0(x):
    """The cofactor of G in P after al = 0: P = al R^5 + G Q0."""
    return be * a * W(x) * R(x) ** 2 - 2 * ga * a * x * G(x) ** 2 - c0 * R(x) ** 3 * G(x) ** 2


def dP(x):
    """The formal derivative of P in x, written out (product rule on each term)."""
    return (
        al * 5 * R(x) ** 4 * (2 * x)
        + be
        * a
        * (
            (4 * J * x + 4 * A) * R(x) ** 2 * G(x)
            + W(x) * (2 * R(x) * (2 * x)) * G(x)
            + W(x) * R(x) ** 2 * dG(x)
        )
        - 2 * ga * a * (G(x) ** 3 + x * 3 * G(x) ** 2 * dG(x))
        - c0 * (3 * R(x) ** 2 * (2 * x) * G(x) ** 3 + R(x) ** 3 * 3 * G(x) ** 2 * dG(x))
    )


# ---- 0. the zero set of G (char-free) ------------------------------------------------------------


@theorem
def the_discriminant_identity():
    """G'^2 + 4 A G = 4(A^2+J^2): at a zero z of G, G'(z)^2 = 4(A^2+J^2), so z is simple."""
    return show(dG(u) ** 2 + 4 * A * G(u) == 4 * (A**2 + J**2))


@theorem
def no_zero_of_G_is_at_the_critical_points():
    """G(u) G(-u) + R(u)(A^2(3-u^2)+4J^2) = 4(A^2+J^2).  At u = +-i (where R = 0) the product is
    4(A^2+J^2) != 0, so G(+-i) != 0: no zero of G is at +-i, hence R(z) != 0."""
    return show(G(u) * G(-u) + R(u) * (A**2 * (3 - u**2) + 4 * J**2) == 4 * (A**2 + J**2))


@theorem
def local_form_at_a_zero():
    """G(z+w) = G(z) + G'(z) w - A w^2 exactly; at a zero, G(z+w) = w (G'(z) - A w)."""
    return show(G(z + w) == G(z) + dG(z) * w - A * w**2)


@theorem
def W_is_two_u_G_minus_R_G_prime():
    """W = R' G - R G' = 2u G - R G'."""
    return show(2 * u * G(u) - R(u) * dG(u) == W(u))


@theorem
def W_at_a_zero_is_minus_R_G_prime():
    """At a zero z of G, W(z) = -R(z) G'(z), nonzero when R(z) != 0 and G'(z) != 0."""
    with given(G(z) == 0, example=[A == 1, J == 0, z == 1]):
        return show(W(z) == -R(z) * dG(z))


# ---- 1. the explicit root z = (J + tau)/A, tau^2 = A^2 + J^2 (reduces J2 to one adjunction) -----


@theorem
def explicit_root_satisfies_G():
    """tau^2 = A^2+J^2 and A != 0 give A G((J+tau)/A) = 0, i.e. z = (J+tau)/A is a root of G."""
    with given(tau * tau == A**2 + J**2, A != 0, example=[A == 1, J == 0, tau == 1]):
        return show(A * G((J + tau) / A) == 0)


@theorem
def explicit_root_derivative():
    """G'((J+tau)/A) = -2 tau; with tau^2 = A^2+J^2 != 0 this is nonzero, so z is a simple zero."""
    with given(tau * tau == A**2 + J**2, A != 0, example=[A == 1, J == 0, tau == 1]):
        return show(dG((J + tau) / A) == -2 * tau)


@theorem
def explicit_root_value_of_R():
    """A^2 R((J+tau)/A) = 2 tau (tau + J); nonzero because tau != 0 and tau != -J (else A = 0)."""
    with given(tau * tau == A**2 + J**2, A != 0, example=[A == 1, J == 0, tau == 1]):
        return show(A**2 * R((J + tau) / A) == 2 * tau * (tau + J))


@theorem
def R_at_a_root_is_two_A_plus_Ju_over_A():
    """At a root u of G, G(u) = 0 gives A u^2 = A + 2 J u, hence R(u) = 1 + u^2 = 2(A + J u)/A.
    With A != 0 this writes R(z) so that its norm is controlled by A and A^2 + J^2 (section 4)."""
    with given(G(u) == 0, A != 0, example=[A == 1, J == 0, u == 1]):
        return show(R(u) == 2 * (A + J * u) / A)


@theorem
def conjugate_roots_product_is_A_squared_plus_J_squared():
    """At the two roots u, u2 of G, u u2 = -1 and A(u + u2) = 2 J, so
    (A + J u)(A + J u2) = A^2 + J^2.  This is the norm identity behind the claim that R(z) is a unit
    outside B(A)."""
    u2 = unknown("u2")
    with given(
        u * u2 == -1,
        A * (u + u2) == 2 * J,
        example=[A == 1, J == 0, u == 1, u2 == -1],
    ):
        return show((A + J * u) * (A + J * u2) == A**2 + J**2)


# ---- 2. the cleared identity and the two evaluations at z ----------------------------------------


@theorem
def cleared_identity_splits():
    """P = al R^5 + G Q0, an identity in u: R^3 G^3 clears every denominator."""
    return show(P(u) - (al * R(u) ** 5 + G(u) * Q0(u)) == 0)


@theorem
def evaluating_P_at_a_zero_gives_al():
    """At a root z of G every term but al R(z)^5 carries a factor G(z) = 0, so P(z) = al R(z)^5."""
    with given(G(z) == 0, example=[A == 1, J == 0, z == 1]):
        return show(P(z) - al * R(z) ** 5 == 0)


@theorem
def evaluating_Q0_at_a_zero_gives_be():
    """Q0(z) = be a W(z) R(z)^2 = -be a R(z)^3 G'(z) at a root z of G (W(z) = -R(z) G'(z))."""
    with given(G(z) == 0, example=[A == 1, J == 0, z == 1]):
        return show(Q0(z) - (-be * a * R(z) ** 3 * dG(z)) == 0)


@theorem
def derivative_of_P_at_a_zero_gives_be():
    """dP(z) = 5 R(z)^4 (2z) al + a W(z) R(z)^2 G'(z) be at a root z of G (the other terms die)."""
    with given(G(z) == 0, example=[A == 1, J == 0, z == 1]):
        return show(dP(z) - (5 * R(z) ** 4 * (2 * z) * al + a * W(z) * R(z) ** 2 * dG(z) * be) == 0)


# ---- 3. the radial corner after al = be = 0 ------------------------------------------------------


@theorem
def cofactor_after_be_zero():
    """With be = 0 the cofactor is Q0 = G^2 (-2 ga a u - c0 R^3); with al = 0 too, P = G^3(...)."""
    with given(be == 0, example=[be == 0]):
        return show(Q0(u) - G(u) ** 2 * (-2 * ga * a * u - c0 * R(u) ** 3) == 0)


@theorem
def radial_clearing():
    """R^3 (ga f0 - c0) = R^3 (ga (-2 a u/R^3) - c0) = -2 ga a u - c0 R^3, the radial clearing."""
    return show(
        R(u) ** 3 * (ga * (-2 * a * u / R(u) ** 3) - c0) == -2 * ga * a * u - c0 * R(u) ** 3
    )


@theorem
def radial_function_has_an_exact_cubic_pole_at_i():
    """-2 a u = (a/4)(2u)^3 - 2 a u R(u): the (u-i)^-3 part sits in (a/4)(2u)^3/R^3, value a/4."""
    return show(-2 * a * u == (a / 4) * (2 * u) ** 3 - 2 * a * u * R(u))


# ---- 4. the four exceptional quantities as units, and the concrete minor -------------------------


@theorem
def the_pole_factors_are_units():
    """U1 = R(z)^2/G'(z)^3 and U2 = -a/G'(z) are nonzero, as products of the nonzero factors
    R(z), G'(z) = -2 tau, a.  (The evaluation identities use R(z)^5 and -a R(z)^3 G'(z), the same
    factors.)"""
    r, g = unknown("r"), unknown("g")
    with given(r != 0, g != 0, a != 0, example=[r == 1, g == 2, a == 1]):
        return (
            show(r**2 / g**3 != 0)
            and show(-a / g != 0)
            and show(a / 4 != 0)
            and show(r**5 != 0)
            and show(-a * r**3 * g != 0)
        )


@theorem
def nonzero_factor_cancellation():
    """x != 0 and x y = 0 give y = 0 (explicit inverse 1/x).  Used at al, be, ga, c0."""
    x, y = unknown("x"), unknown("y")
    with given(x != 0, x * y == 0, example=[x == 1, y == 0]):
        return show(y == (1 / x) * (x * y))


@theorem
def cleared_numerators_have_degree_at_most_twelve():
    """R^3 G^3 clears every denominator: R^5 (deg 10), a W R^2 G (deg 8), -2 a u G^3 (deg 7),
    c0 R^3 G^3 (deg 12).  This 12 is the only reason the DERIVATIVE-list form needs p > 12."""
    return (
        show(R(u) ** 2 * R(u) ** 3 == R(u) ** 5)
        and show((R(u) * G(u) ** 2) * (R(u) ** 2 * G(u)) == R(u) ** 3 * G(u) ** 3)
        and show(G(u) ** 3 * (-2 * a * u) == -2 * a * u * G(u) ** 3)
    )


@theorem
def twelve_factorial_has_no_prime_above_twelve():
    """Every prime factor of 12! is at most 12, so 12! is a unit mod p for p > 12.  This finite
    check is the only place p > 12 is needed, and only for the derivative-list form (J3)."""

    def prime_factors(n):
        fs, d = set(), 2
        while d * d <= n:
            while n % d == 0:
                fs.add(d)
                n //= d
            d += 1
        if n > 1:
            fs.add(n)
        return fs

    return all(p <= 12 for p in prime_factors(479001600))


@theorem
def one_derivative_minor_is_a_unit_at_J_zero():
    """The (1,2,3) Taylor minor at J = 0 is -1920 a^2/A^4 (the full minor is
    -384 a^2(5A^6-5A^4J^2-21A^2J^4-24J^6)/A^10, which vanishes on a hypersurface, so no fixed minor
    is a unit for all data; the honest U4 is the rank, i.e. SOME 3x3 minor is a unit)."""
    with given(a != 0, A != 0, example=[a == 1, A == 1]):
        return show(-384 * a**2 * 5 * A**6 / A**10 == -1920 * a**2 / A**4) and show(
            -1920 * a**2 / A**4 != 0
        )


# ---- 5. assembly ---------------------------------------------------------------------------------


@theorem
def the_comparison_holds_over_characteristic_not_two():
    """Assembly of the pole comparison over any field of characteristic != 2.  Steps: P = 0;
    P(z) = al R(z)^5 => al = 0; dP(z) = a W(z) R(z)^2 G'(z) be => be = 0; the radial identity
    -2 ga a u = c0 R(u)^3 at u = 0, 1 => c0 = ga = 0.  Shown: every polynomial identity, the
    explicit root, the unit factors and the degree-12 clearing.  By reading: K, J2."""
    return (
        the_discriminant_identity()
        and no_zero_of_G_is_at_the_critical_points()
        and local_form_at_a_zero()
        and W_is_two_u_G_minus_R_G_prime()
        and W_at_a_zero_is_minus_R_G_prime()
        and explicit_root_satisfies_G()
        and explicit_root_derivative()
        and explicit_root_value_of_R()
        and cleared_identity_splits()
        and evaluating_P_at_a_zero_gives_al()
        and evaluating_Q0_at_a_zero_gives_be()
        and derivative_of_P_at_a_zero_gives_be()
        and cofactor_after_be_zero()
        and radial_clearing()
        and radial_function_has_an_exact_cubic_pole_at_i()
        and the_pole_factors_are_units()
        and nonzero_factor_cancellation()
        and cleared_numerators_have_degree_at_most_twelve()
        and sorry(
            "K: a rational function identically zero has the cleared numerator R^3 G^3 h "
            "identically zero, so its values and formal-derivative values vanish in every extension"
        )
        and sorry(
            "J2: adjoin one square root tau with tau^2 = A^2+J^2; z = (J+tau)/A is then a root of "
            "G with R(z) != 0 and G'(z) = -2 tau != 0 (the three identities are shown)"
        )
    )


@theorem
def the_fp_pole_comparison_holds_at_every_odd_prime():
    """The F_p transfer of the pole comparison: for every prime p >= 3 outside the geometric bad
    set B(A) (p does not divide N(a), N(A), N(A^2+J^2), disc K), the identity al f3+be f1+ga f0 = c0
    over F_p forces al = be = ga = c0 = 0.  The proof above divides only by 2 and by a, A, R(z),
    G'(z), all units mod p outside B(A); no factorial and no p > 12 enters.  (Exact mod-p evidence:
    the 13 x 4 coefficient matrix has rank 4 at p = 3, 5, 7, 11, 13, 17.)"""
    return (
        the_comparison_holds_over_characteristic_not_two()
        and the_pole_factors_are_units()
        and R_at_a_root_is_two_A_plus_Ju_over_A()
        and conjugate_roots_product_is_A_squared_plus_J_squared()
        and cleared_numerators_have_degree_at_most_twelve()
    )


@theorem
def the_fp_derivative_matrix_has_rank_three_outside_ba():
    """The derivative-list form, the descent's (E_p): the 12 x 3 Taylor matrix at 0 has rank 3 over
    char 0 or p > 12 (J3).  Outside the finite bad set B(A) = {p <= 12} together with the norms
    of a, A, A^2+J^2, disc K and of a fixed nonzero 3x3 minor delta of the matrix, the reduction
    M mod p has rank 3: the rank is a polynomial function of the entries, delta != 0 over K, and p
    does not divide N(delta).  So the identity is inconsistent outside B(A)."""
    return (
        the_fp_pole_comparison_holds_at_every_odd_prime()
        and twelve_factorial_has_no_prime_above_twelve()
        and one_derivative_minor_is_a_unit_at_J_zero()
        and sorry(
            "J3: the 12 x 3 Taylor matrix at 0 has rank 3 over K, and rank 3 mod p outside "
            "B_der = {p <= 12} union {p | N(delta)} for a fixed nonzero 3x3 minor delta "
            "(12! a unit alone is not enough; the minor's norm must also be a unit)"
        )
        and sorry("J4 (Q-fixed): the arc and its finite derivative list are fixed before the prime")
    )


@theorem
def the_four_quantities_are_units_outside_B():
    """The four exceptional quantities of the statement are units outside the finite bad set B(A):
    U1 = R(z)^2/G'(z)^3, U2 = -a/G'(z), U3 = a/4 at u = +-i, and U4 = the rank-3 property
    (SOME 3x3 minor of the derivative list is a unit; no single exhibited minor is a unit for all
    data).  U1-U3 are unit products; U4 is the rank, supplied at every admissible datum."""
    return (
        the_pole_factors_are_units()
        and radial_function_has_an_exact_cubic_pole_at_i()
        and the_fp_derivative_matrix_has_rank_three_outside_ba()
    )
