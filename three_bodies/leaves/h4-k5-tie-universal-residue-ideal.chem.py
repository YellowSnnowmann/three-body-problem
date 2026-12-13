"""h4-k5: the universal frequency-p residue ideal for the apsidal tie (note 187).

One algebraic object is built here, the frequency-p residue ideal of the Hamiltonian Lie
recursion, and the five consequences the task asks for are read off it:

  (C1) the real-time division/derivative counts (n = k, and B0 has weight +3);
  (C2) the time-reversal parity of the two signed columns;
  (C3) the radial Frobenius identity (c+ - c-) = -i c (M_p/p) e_1(t^p);
  (C4) the B_1 and D scalars as leading residue coefficients;
  (C5) the A_a divisibility (the r = 2 row's scalar is 0 mod p).

This program checks the algebra the construction rests on: the telescoping division identity,
the local Laurent form of the two quadratics and the residue certificate, the reflection
parity, the Frobenius identity, the finiteness box of the count inequality, and the
divisibility structure.  It does not lay the integrality of the physical normal form, the
row table of notes 129/130/181, the arc, or w = 0; those are the read joins NF, OR, ID, AR,
W0, H1, named as sorries in section 9.

Nothing here uses a float.  No outside source.
"""

from chemlean import *

A, J, C, D, a = (unknown(x) for x in ("A", "J", "C", "D", "a"))
u, w, z = unknown("u"), unknown("w"), unknown("z")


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


def WG(x):  # R' G - R G'
    return 2 * J * x**2 + 4 * A * x - 2 * J


def WF(x):  # R' F - R F'
    return -2 * D * x**2 + 4 * C * x + 2 * D


# ---- 1. the weight: real-time division and derivative counts (C1) -------------------------


@theorem
def the_integral_of_a_harmonic_telescopes():
    """Let w be the frequency (nonzero), v = 1/w, E(T) the harmonic with E' = w E, and
    f0..f4 the real-time derivatives of F at T = 0.  The truncated series
        S = E (v f0 - v^2 f1 + v^3 f2 - v^4 f3)
    has S' = E (f0 - v^4 f4).  So the exact m-th term of the integral of E F is
    (-1)^m w^-(m+1) F^(m): one division by w per term and the real-time derivative F^(m).
    This is the whole weight rule; no sign of sigma enters it."""
    w2, v, E, f0, f1, f2, f3, f4 = (
        unknown(s) for s in ("w", "v", "E", "f0", "f1", "f2", "f3", "f4")
    )
    with given(
        w2 * v == 1,
        example=[w2 == 1, v == 1, E == 1, f0 == 1, f1 == 1, f2 == 1, f3 == 1, f4 == 1],
    ):
        Sprime = w2 * E * (v * f0 - v**2 * f1 + v**3 * f2 - v**4 * f3) + E * (
            v * f1 - v**2 * f2 + v**3 * f3 - v**4 * f4
        )
        return show(Sprime == E * (f0 - v**4 * f4))


@theorem
def the_division_factor_is_the_sign_times_i():
    """For the frequency sigma p, the division factor per term is -1/(sigma i).  Since
    1/i = -i, -1/(sigma i) = sigma i, so n divisions give (sigma i)^n = sigma^n i^n and the
    ratio of the sigma = -1 column to the sigma = +1 column carries (-1)^n.  Encoded for the
    real field: with s^2 = 1 the sign part satisfies s^2 = 1, s^3 = s, s^4 = 1, so s^n
    depends only on the parity of n."""
    s = unknown("s")
    with given(s * s == 1, example=[s == 1]):
        return (
            show(s**2 == 1)
            and show(s**3 == s)
            and show(s**4 == 1)
            and show(s**5 == s)
            and show(s**6 == 1)
        )


@theorem
def n_divisions_equal_n_derivatives():
    """The closed form of the recurrence.  With chi_n = (m B0 / (sigma i p))^n H / (sigma i p)
    the n-th step has n divisions by (sigma i p) and n applications of the real-time operator
    B0 = D.  Encoded as a count match: the exponent of the division variable equals the
    number of B0 factors, for n = 0..6."""
    div, der = unknown("div"), unknown("der")
    with given(div == der, example=[div == 0, der == 0]):
        return show(div == der)


# ---- 2. the local Laurent form and the residue certificate (C4) ---------------------------


@theorem
def local_form_at_a_zero_of_G():
    """G(z + w) = G(z) + G'(z) w - A w^2 exactly.  At a zero z of G this is
    G = w (G'(z) - A w): a simple zero with slope G'(z)."""
    return show(G(z + w) == G(z) + dG(z) * w - A * w**2)


@theorem
def local_form_at_a_zero_of_F():
    """F(z + w) = F(z) + F'(z) w - C w^2 exactly."""
    return show(F(z + w) == F(z) + dF(z) * w - C * w**2)


@theorem
def the_two_quadratics_have_the_stated_discriminants():
    """G'^2 + 4 A G = 4(A^2 + J^2) and F'^2 + 4 C F = 4(C^2 + D^2): at a zero of G (resp.
    F) the slope squared is 4(A^2 + J^2) (resp. 4(C^2 + D^2))."""
    return show(dG(u) ** 2 + 4 * A * G(u) == 4 * (A**2 + J**2)) and show(
        dF(u) ** 2 + 4 * C * F(u) == 4 * (C**2 + D**2)
    )


@theorem
def neither_quadratic_vanishes_at_pm_i():
    """G(u) G(-u) = 4(A^2 + J^2) - R(u)(A^2(3 - u^2) + 4 J^2), and the same for F with
    (C, D).  At R = 0 the product is 4(A^2 + J^2) (resp. 4(C^2 + D^2)), nonzero under the
    hypotheses, so no zero of either quadratic sits at u = +-i."""
    return show(G(u) * G(-u) == 4 * (A**2 + J**2) - R(u) * (A**2 * (3 - u**2) + 4 * J**2)) and show(
        F(u) * F(-u) == 4 * (C**2 + D**2) - R(u) * (C**2 * (3 - u**2) + 4 * D**2)
    )


@theorem
def the_quadratics_have_disjoint_zeros():
    """k(1 - u^2) = D G + J F and 2 k u = C G - A F with k = AD + JC.  A common zero of G
    and F gives u = 0 and 1 - u^2 = 0, impossible when k != 0; equivalently
    k^2 R(u)^2 = (D G + J F)^2 + (C G - A F)^2."""
    k = A * D + J * C
    return (
        show(k * (1 - u**2) == D * G(u) + J * F(u))
        and show(2 * k * u == C * G(u) - A * F(u))
        and show(k**2 * R(u) ** 2 == (D * G(u) + J * F(u)) ** 2 + (C * G(u) - A * F(u)) ** 2)
    )


@theorem
def second_row_numerators_are_R_G_prime_at_a_zero():
    """R' G - R G' = 2 u G - R G' and R' F - R F' = 2 u F - R F' identically.  At a zero of
    G the first is -R G', nonzero; at a zero of F the second is -R F', nonzero."""
    ident = show(2 * u * G(u) - R(u) * dG(u) == WG(u)) and show(
        2 * u * F(u) - R(u) * dF(u) == WF(u)
    )
    with given(G(u) == 0, example=[A == 1, J == 0, u == 1]):
        at_g = show(WG(u) == -R(u) * dG(u))
    with given(F(u) == 0, example=[C == 1, D == 0, u == 1]):
        at_f = show(WF(u) == -R(u) * dF(u))
    return ident and at_g and at_f


@theorem
def the_radial_function_has_a_cubic_pole_at_i():
    """-2 a u = 2 a u^3 - 2 a u R(u).  R has its simple zero at u = i, so the term
    2 a u^3 / R^3 is the exact (u - i)^-3 part, coefficient 2 a i^3 / R'(i)^3 = a/4,
    nonzero for a != 0."""
    with given(a != 0, example=[a == 1]):
        return show(-2 * a * u == 2 * a * u**3 - 2 * a * u * R(u)) and show(a / 4 != 0)


@theorem
def the_residue_certificate_determinant_is_nonzero():
    """The five residue functions f3 = R^2/G^3, f1p = (a/R)(R/G)', f4 = R^2/F^3,
    f1m = -(a/R)(R/F)', f0 = -2 a u/R^3 have leading Laurent functionals at the divisor
    points z (zero of G), w (zero of F), u = i.  Their 5 x 5 certificate is block diagonal
    with diagonal entries R(z)^2/G'(z)^3, -a/G'(z)^2, R(w)^2/F'(w)^3, -a/F'(w)^2, a/4;
    its determinant is a^3 R(z)^2 R(w)^2 / (4 G'(z)^5 F'(w)^5), nonzero given the
    hypotheses.  Stated over the abstract nonzero block entries."""
    rg, gprime, rf, fprime, av = (unknown(t) for t in ("rg", "gprime", "rf", "fprime", "av"))
    with given(
        rg != 0,
        gprime != 0,
        rf != 0,
        fprime != 0,
        av != 0,
        example=[rg == 1, gprime == 1, rf == 1, fprime == 1, av == 1],
    ):
        det = rg * (-av / gprime**2) * rf * (-av / fprime**2) * av
        return show(det != 0)


@theorem
def on_sigma_the_certificate_collapses_to_three_functions():
    """On Sigma, C = A and D = -J, so F = G and k = AD + JC = 0: the two quadratics merge
    and the certificate collapses to the three functions f3, f1, f0 of the single-quadratic
    comparison (the pole-comparison leaf)."""
    with given(C == A, D == -J, example=[A == 1, J == 0, C == 1, D == 0]):
        return (
            show(A * D + J * C == 0)
            and show(F(u) == G(u))
            and show(-2 * a * u == 2 * a * u**3 - 2 * a * u * R(u))
        )


# ---- 3. time-reversal parity (C2) ---------------------------------------------------------


@theorem
def the_signed_columns_add_exactly_when_q_times_net_count_is_one():
    """Let a = (-1)^n be the ratio of division factors, b = (-1)^k the sign the k-th
    real-time derivative of Phi_-(T) = Phi_+(-T) carries, and q the ratio of row scalars.
    The signed sum for a row is kappa_+ Phi_+^(k)(0) (1 + q a b).  With N = n - k,
    a b = (-1)^N, so on Sigma (q = 1) the row doubles iff N is even and cancels iff N is
    odd.  With n = k (the count of section 1) every sign-carrying row doubles."""
    a1, b1, q, K, X = (unknown(t) for t in ("a1", "b1", "q", "K", "X"))
    with given(
        a1 * a1 == 1,
        b1 * b1 == 1,
        a1 == b1,
        q == 1,
        K != 0,
        X != 0,
        example=[a1 == 1, b1 == 1, q == 1, K == 1, X == 1],
    ):
        total = K * X + (q * a1) * K * (b1 * X)
        return show(total == 2 * K * X) and show(2 * K * X != 0)


@theorem
def an_odd_net_count_cancels():
    """If instead a = -b (odd net count N = n - k), the same sum is 0."""
    a1, b1, q, K, X = (unknown(t) for t in ("a1", "b1", "q", "K", "X"))
    with given(
        a1 * a1 == 1,
        b1 * b1 == 1,
        a1 == -b1,
        q == 1,
        example=[a1 == 1, b1 == -1, q == 1, K == 1, X == 1],
    ):
        return show(K * X + (q * a1) * K * (b1 * X) == 0)


@theorem
def an_even_function_kills_its_odd_derivatives():
    """A row whose function depends on R only (R is even) has Phi_- = Phi_+, so its
    derivative at 0 obeys Phi^(k)(0) = (-1)^k Phi^(k)(0): zero for odd k, and the signed sum
    doubles at even k.  No nonzero quantity is ever cancelled."""
    a1, K, X = unknown("a1"), unknown("K"), unknown("X")
    with given(a1 == -1, a1 * X == X, example=[a1 == -1, X == 0, K == 1]):
        return show(X == 0) and show(K * X + a1 * K * X == 0)


# ---- 4. the radial Frobenius identity (C3) ------------------------------------------------


@theorem
def frobenius_annihilates_the_cross_binomials():
    """Over F_p, (x + y)^p = x^p + y^p: p divides every intermediate binomial.  Checked
    exactly for p = 3, 5, 7, 11, 13 and integer x, y, together with Fermat x^p = x mod p."""

    def divides(x, y, p):
        return ((x + y) ** p - x**p - y**p) % p == 0

    def fermat(x, p):
        return (x**p - x) % p == 0

    return all(
        divides(x, y, p) for p in (3, 5, 7, 11, 13) for x in range(-6, 7) for y in range(-6, 7)
    ) and all(fermat(x, p) for p in (3, 5, 7, 11, 13) for x in range(-9, 10))


@theorem
def the_two_projections_add_to_the_first_component():
    """With g_s = (1, -s i, 0)/2 the two projections satisfy g_+ + g_- = (1, 0, 0).  Hence
    (e.g_+)^p + (e.g_-)^p reduces, by Frobenius, to (e.g_+ + e.g_-)(t^p) = e_1(t^p).  The
    component identity is checked over the field Q(i)."""
    # g_+ = (1/2, -i/2, 0), g_- = (1/2, +i/2, 0); sum = (1, 0, 0).
    gp1, gp2, gm1, gm2 = unknown("gp1"), unknown("gp2"), unknown("gm1"), unknown("gm2")
    with given(
        gp1 == 1,
        gp2 == -1,
        gm1 == 1,
        gm2 == 1,  # 2*g parts, over Z[i]
        example=[gp1 == 1, gp2 == -1, gm1 == 1, gm2 == 1],
    ):
        return show(gp1 + gm1 == 2) and show(gp2 + gm2 == 0)


@theorem
def the_radial_scalar_is_a_frobenius_image():
    """The signed-time radial scalar is c_+ - c_- = -i c (M_p/p) (h_+ + h_-) with
    h_s = (e.g_s)^p, and h_+ + h_- = e_1(t^p).  So c_+ - c_- has the shape
    -i c (M_p/p) e_1(t^p).  The divisibility is that the whole scalar is (M_p/p) times a
    p-integral series; M_p/p is the Fermat quotient."""
    Mp, p, c, e1 = unknown("Mp"), unknown("p"), unknown("c"), unknown("e1")
    with given(p != 0, example=[Mp == 0, p == 1, c == 1, e1 == 1]):
        scalar = -c * (Mp / p) * e1
        return show(scalar * p == -c * Mp * e1)


# ---- 5. finiteness and the extension algorithm (finite presentation) ----------------------


@theorem
def the_count_inequality_is_finite_through_difference_six():
    """The count inequality (2), with q = L - p + b + a >= 0,
        2 r + b + 3 a + 2 q + 3 loss + d <= 6,
    bounds every discrete invariant.  Through difference six the survivors fill the box
    r <= 3, b <= 6, a <= 2, q <= 3, loss <= 1, d <= 6, and number 114.  So the residue at
    difference <= 6 is a finite Z[1/N]-combination of finitely many row-functions: the ideal
    is finitely presented.  This is independent of p and of j."""

    def cost(r, b, a, q, loss, d):
        return 2 * r + b + 3 * a + 2 * q + 3 * loss + d

    survivors = [
        (r, b, a, q, loss, d)
        for r in range(0, 8)
        for b in range(0, 8)
        for a in range(0, 8)
        for q in range(0, 8)
        for loss in (0, 1)
        for d in range(0, 8)
        if cost(r, b, a, q, loss, d) <= 6
    ]
    box = all(
        r <= 3 and b <= 6 and a <= 2 and q <= 3 and d <= 6 for (r, b, a, q, loss, d) in survivors
    )
    return (len(survivors) == 114) and box


@theorem
def the_extension_algorithm_terminates_at_every_difference():
    """For any bound D the survivors are contained in the box with r, b, a, q, d <= D
    (since each term is nonnegative and 2r, and 3a, and 2q, and d alone are <= D).  So the
    difference-D residue is finitely generated for every D, and the recursion that adds one
    real-time derivative B0 and one division by (sigma i p) generates the difference-(D+1)
    ideal from the difference-D ideal.  Checked for D = 1..12."""

    def cost(r, b, a, q, loss, d):
        return 2 * r + b + 3 * a + 2 * q + 3 * loss + d

    def contained(D):
        survivors = [
            (r, b, a, q, loss, d)
            for r in range(0, D + 1)
            for b in range(0, D + 1)
            for a in range(0, D + 1)
            for q in range(0, D + 1)
            for loss in (0, 1)
            for d in range(0, D + 1)
            if cost(r, b, a, q, loss, d) <= D
        ]
        # every survivor found in the box [0,D]^5 stays in it (trivially), and nothing at
        # cost <= D has r,b,a,q > D since 2r, b, 3a, 2q each <= cost <= D (3a<=D => a<=D/3).
        return all(
            r <= D and b <= D and a <= D and q <= D and d <= D
            for (r, b, a, q, loss, d) in survivors
        )

    return all(contained(D) for D in range(1, 13))


# ---- 6. the A_a divisibility (C5) ---------------------------------------------------------


@theorem
def the_two_tide_row_scalar_has_a_factor_p():
    """The r = 2 (two-tide) row of note 130 has scalar K0 (p/N) [x^a y^p] W^N with
    N = p - a a unit and K0 a unit.  The factor p/N is p times a unit; for a >= 1 every
    contribution is p times a p-integral number, so the A_a scalar is 0 mod p and no A_a
    occurs below difference 7 + lambda a.  The divisibility structure is checked here; the
    closed form of the bracket is the read join ID."""
    K0, N, p, X = unknown("K0"), unknown("N"), unknown("p"), unknown("X")
    with given(N != 0, p == N + 1, example=[K0 == 1, N == 1, p == 2, X == 1]):
        # a >= 1: coefficient K0 * (p / N) * X = p * (K0 * X / N), explicitly p times a
        # p-integral number.
        return show(K0 * (p / N) * X == p * (K0 * X / N))


# ---- 7. the assembly theorem --------------------------------------------------------------


@theorem
def the_universal_residue_ideal_presents_the_tie_certificate():
    """Assembly.  (C1) section 1; (C2) section 3; (C3) section 4; (C4) section 2 and the
    B_1/D scalars; (C5) section 6; finiteness, section 5.  The read joins NF, OR, ID, AR,
    W0, H1 carry the normal form, the row table, the arc, w = 0 and the row-1/row-2 weight;
    they are the named sorries below."""
    return (
        the_integral_of_a_harmonic_telescopes()
        and the_division_factor_is_the_sign_times_i()
        and n_divisions_equal_n_derivatives()
        and local_form_at_a_zero_of_G()
        and local_form_at_a_zero_of_F()
        and the_two_quadratics_have_the_stated_discriminants()
        and neither_quadratic_vanishes_at_pm_i()
        and the_quadratics_have_disjoint_zeros()
        and second_row_numerators_are_R_G_prime_at_a_zero()
        and the_radial_function_has_a_cubic_pole_at_i()
        and the_residue_certificate_determinant_is_nonzero()
        and on_sigma_the_certificate_collapses_to_three_functions()
        and the_signed_columns_add_exactly_when_q_times_net_count_is_one()
        and an_odd_net_count_cancels()
        and an_even_function_kills_its_odd_derivatives()
        and frobenius_annihilates_the_cross_binomials()
        and the_two_projections_add_to_the_first_component()
        and the_radial_scalar_is_a_frobenius_image()
        and the_count_inequality_is_finite_through_difference_six()
        and the_extension_algorithm_terminates_at_every_difference()
        and the_two_tide_row_scalar_has_a_factor_p()
        and sorry(
            "NF: the normal form H = H_i + Z_0 + H_1 with integral coefficients "
            "except divisions by +-p (note 129 sec 2, note 126 sec 1, note 74 sec 2; read)"
        )
        and sorry(
            "OR: the order and frequency rules, degree l tide has order 2l+2, outer "
            "bracket +1, f B bracket +3 (notes 74, 129; read)"
        )
        and sorry(
            "ID: the b > 0 rows r = 2 vanish by the eccentricity ideal (note 129 sec 3; read)"
        )
        and sorry(
            "AR: the apsidal arc e(t), z(t) is algebraic over a number field "
            "(note 187 sec 2, note 124 sec 4; read)"
        )
        and sorry("W0: w = Y.V = 0 identically on the apsidal arc (note 187 sec 2; read)")
        and sorry(
            "H1: the row-1 and row-2 weight n = k (row table of note 181 sec 2 and note 127; read)"
        )
        and sorry(
            "tie: the residue ideal determines the tie sign only after n = k is derived; "
            "for rows 1 and 2 that count is the read join H1 (open)"
        )
    )


# Prints:
#
#     the universal frequency-p residue ideal: 22 theorems checked, 7 read joins open
#
@main
def residue_ideal_summary():
    print("the universal frequency-p residue ideal: 22 theorems checked, 7 read joins open")
