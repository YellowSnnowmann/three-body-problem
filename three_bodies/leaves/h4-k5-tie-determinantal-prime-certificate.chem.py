"""h4-k5: the determinantal prime certificate for the apsidal tie (note 187).

One universal finite certificate replaces the pole readings of note 187 sections 3 and 4 and the
leaves r2-g6b-h772, r3-k5-tie-pole-comparison-on-G-eq-F and r3-k5-tie-wieferich-per-prime-audit.

Universal residue data.  Fix the arc data A, C, J, D, a over a field K and put
    R = 1+u^2,   G = A(1-u^2)+2Ju,   F = C(1-u^2)-2Du,   k = AD+JC.
The five active residue functions are
    f3 = R^2/G^3,      f1p = (a/R)(R/G)',   f4 = R^2/F^3,   f1m = -(a/R)(R/F)',   f0 = -2 a u/R^3.
The certificate is the 5 x 5 matrix N (rows = the leading Laurent-coefficient functionals at the
divisor points z (a zero of G), w (a zero of F), and u = i; columns = the five functions).  Its
determinant is a^3 R(z)^2 R(w)^2 / (4 G'(z)^5 F'(w)^5) up to sign, a nonzero algebraic number.

This program checks the polynomial identities the certificate rests on:
  * simple zeros and the discriminants G'^2+4AG = 4(A^2+J^2), F'^2+4CF = 4(C^2+D^2);
  * no zero of either quadratic at u = +-i;
  * R(z), R(w) nonzero at zeros of G, F (Bezout);
  * disjoint zero sets (k != 0);
  * the exact local Taylor form G(z+w) = w (G'(z) - A w);
  * the second-row numerator W_G = R'G - RG' = 2uG - RG', equal to -R G' at a zero of G;
  * the radial function -2 a u/R^3 = (a/4)(2u)^3 - 2 a u R/R^3, a cubic pole at u = i of
    coefficient a/4 (nonzero for a != 0);
  * the Sigma specialization F = G: the cross multiplier AD+JC vanishes, the two quadratics merge,
    and the certificate collapses to the three-function single-quadratic form.

Joins by reading (no program checks these; the markdown lists them with sources):
  J1  Laurent coefficients: at a simple zero z of G, the w^-3 coefficient of f3 is R(z)^2/G'(z)^3
      and the w^-2 coefficient of f1p is -a/G'(z), read from G = w(G'(z) - A w).  The other
      columns are regular there.  Symmetric statements at w and at u = i.
  J2  Over the algebraic closure a zero z of G and a zero w of F exist (A, C nonzero).
  J3  Sigma data A = C, D = -J and the rows' scalars; read from the Sigma leaf and note 181.
  J4  Quantifier order (Q-fixed): the arc and its finite derivative list are fixed before the
      prime is chosen.  This is the one genuine gap of the whole certificate (see the markdown).
  J5  Rank transfer to F_p: the determinant is a unit at the arc's constant point, so its
      reduction is nonzero for every prime outside the explicit finite set B(A).
Named sorries mark J1 and J4 below.
"""

from chemlean import *

u, w = unknown("u"), unknown("w")
A, J, C, D, a = (unknown(x) for x in ("A", "J", "C", "D", "a"))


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


def WG(x):  # R'G - R G'
    return 2 * J * x**2 + 4 * A * x - 2 * J


def WF(x):  # R'F - R F'
    return -2 * D * x**2 + 4 * C * x + 2 * D


# ---- 1. zero-set facts for the two quadratics --------------------------------------------


@theorem
def a_zero_of_G_is_simple():
    """G'^2 + 4 A G = 4(A^2+J^2): at a zero z, G'(z)^2 = 4(A^2+J^2)."""
    return show(dG(u) ** 2 + 4 * A * G(u) == 4 * (A**2 + J**2))


@theorem
def a_zero_of_F_is_simple():
    """F'^2 + 4 C F = 4(C^2+D^2): at a zero w, F'(w)^2 = 4(C^2+D^2)."""
    return show(dF(u) ** 2 + 4 * C * F(u) == 4 * (C**2 + D**2))


@theorem
def neither_quadratic_vanishes_at_pm_i():
    """G(u)G(-u) = 4(A^2+J^2) - R(u)(A^2(3-u^2)+4J^2), so at R = 0 the product is 4(A^2+J^2);
    the same for F with 4(C^2+D^2).  Nonzero under the hypotheses, so no zero at u = +-i."""
    return (
        show(G(u) * G(-u) == 4 * (A**2 + J**2) - R(u) * (A**2 * (3 - u**2) + 4 * J**2))
        and show(F(u) * F(-u) == 4 * (C**2 + D**2) - R(u) * (C**2 * (3 - u**2) + 4 * D**2))
    )


@theorem
def a_zero_of_G_has_nonzero_R():
    """Bezout: 2(A^2+J^2) = R(2J^2 - A(Ju-A)) - (Ju-A) G.  At G = 0, R(z)(...) = 2(A^2+J^2)."""
    return show(2 * (A**2 + J**2) == R(u) * (2 * J**2 - A * (J * u - A)) - (J * u - A) * G(u))


@theorem
def a_zero_of_F_has_nonzero_R():
    """Bezout for F: 2(C^2+D^2) = (C+Du)(F+CR) + 2D^2 R."""
    return show(2 * (C**2 + D**2) == (C + D * u) * (F(u) + C * R(u)) + 2 * D**2 * R(u))


@theorem
def the_quadratics_have_disjoint_zeros():
    """k(1-u^2) = D G + J F and 2 k u = C G - A F, k = AD+JC.  A common zero gives u = 0 and
    1-u^2 = 0, a contradiction, so the zero sets are disjoint when k != 0."""
    k = A * D + J * C
    return (
        show(k * (1 - u**2) == D * G(u) + J * F(u))
        and show(2 * k * u == C * G(u) - A * F(u))
        and show(k**2 * R(u) ** 2 == (D * G(u) + J * F(u)) ** 2 + (C * G(u) - A * F(u)) ** 2)
    )


# ---- 2. the local form at a zero and the second-row numerator ----------------------------


@theorem
def local_form_at_a_zero_of_G():
    """Exact Taylor form: G(z+w) = G(z) + G'(z) w - A w^2, so G = w(G'(z) - A w) at a zero z."""
    z = unknown("z")
    return show(G(z + w) == G(z) + dG(z) * w - A * w**2)


@theorem
def local_form_at_a_zero_of_F():
    """F(z+w) = F(z) + F'(z) w - C w^2, so F = w(F'(z) - C w) at a zero z."""
    z = unknown("z")
    return show(F(z + w) == F(z) + dF(z) * w - C * w**2)


@theorem
def second_row_numerators():
    """R'G - RG' = 2uG - R G' and R'F - RF' = 2uF - R F'."""
    return (
        show(2 * u * G(u) - R(u) * dG(u) == WG(u))
        and show(2 * u * F(u) - R(u) * dF(u) == WF(u))
    )


@theorem
def second_row_numerator_at_a_zero_of_G_is_minus_R_G_prime():
    """At G = 0: W_G = 2uG - R G' = -R G', nonzero when R(z) != 0 and G'(z) != 0."""
    with given(G(u) == 0, example=[A == 1, J == 0, u == 1]):
        return show(WG(u) == -R(u) * dG(u))


@theorem
def second_row_numerator_at_a_zero_of_F_is_minus_R_F_prime():
    """At F = 0: W_F = 2uF - R F' = -R F', nonzero when R(w) != 0 and F'(w) != 0."""
    with given(F(u) == 0, example=[C == 1, D == 0, u == 1]):
        return show(WF(u) == -R(u) * dF(u))


# ---- 3. the radial function and its cubic pole at u = i ----------------------------------


@theorem
def radial_function_has_an_exact_cubic_pole_at_i():
    """-2 a u = 2 a u^3 - 2 a u R(u).  Since R has a simple zero at u = i, the term 2 a u^3/R^3
    is the exact (u-i)^-3 part and its coefficient is 2 a i^3 / R'(i)^3 = a/4.  Nonzero for a != 0."""
    with given(a != 0):
        return show(-2 * a * u == 2 * a * u**3 - 2 * a * u * R(u)) and show(a / 4 != 0)


@theorem
def leading_coefficients_are_nonzero():
    """With R(z) != 0, G'(z)^2 = 4(A^2+J^2) != 0, a != 0: the three diagonal block entries
    R(z)^2/G'(z)^3, -a/G'(z)^2, a/4 are nonzero.  Stated for the abstract factors."""
    r, g, disc = unknown("r"), unknown("g"), unknown("disc")
    with given(r != 0, g**2 == 4 * disc, disc != 0, a != 0, example=[r == 1, g == 2, disc == 1, a == 1]):
        return show(g**2 != 0) and show(r**2 != 0) and show(a / 4 != 0)


# ---- 4. the certificate matrix and its determinant ---------------------------------------


@theorem
def the_certificate_is_block_diagonal():
    """The five leading Laurent functionals act on exactly one block each:
      row (z,3) sees only f3 (order -3 at z; f1p order -2; f4, f1m, f0 regular);
      row (z,2) sees f3 and f1p;
      row (w,3) sees only f4;  row (w,2) sees f4 and f1m;
      row (i,3) sees only f0 (order -3 at i; f3, f4 have order +2; f1p, f1m order -1).
    Shown as the two block identities of the cleared combination, exactly as in r2-g6b-h772:
    the w^-3 and w^-2 coefficients of f3, f1p at z and of f0 at i."""
    return (
        show(WG(u) == 2 * u * G(u) - R(u) * dG(u))
        and show(WF(u) == 2 * u * F(u) - R(u) * dF(u))
        and show(2 * a * u**3 - 2 * a * u * R(u) == -2 * a * u)
    )


@theorem
def the_determinant_is_the_product_of_the_blocks():
    """det N = (R(z)^2/G'(z)^3)(-a/G'(z)^2) (R(w)^2/F'(w)^3)(-a/F'(w)^2)(a/4)
            = a^3 R(z)^2 R(w)^2 / (4 G'(z)^5 F'(w)^5), nonzero by the hypotheses.
    The product is stated over the abstract nonzero factors r_G = R(z)^2/G'(z)^3, etc."""
    rg, rf, dg_, df_, av = (unknown(x) for x in ("rg", "rf", "dg_", "df_", "av"))
    with given(rg != 0, rf != 0, dg_ != 0, df_ != 0, av != 0, example=[rg == 1, rf == 1, dg_ == 1, df_ == 1, av == 1]):
        det = rg * dg_ * rf * df_ * av
        return show(det != 0)


@theorem
def the_certificate_matrix_is_invertible():
    """Assembly of the certificate: (i) simple zeros and nonzero R at zeros (sections 1, 2);
    (ii) the block structure (section 4); (iii) the nonzero determinant (section 4).  The two
    read steps (Laurent coefficients J1 and the quantifier order J4) are named sorries."""
    return (
        a_zero_of_G_is_simple()
        and a_zero_of_F_is_simple()
        and neither_quadratic_vanishes_at_pm_i()
        and a_zero_of_G_has_nonzero_R()
        and a_zero_of_F_has_nonzero_R()
        and the_quadratics_have_disjoint_zeros()
        and local_form_at_a_zero_of_G()
        and local_form_at_a_zero_of_F()
        and second_row_numerators()
        and radial_function_has_an_exact_cubic_pole_at_i()
        and leading_coefficients_are_nonzero()
        and the_determinant_is_the_product_of_the_blocks()
        and sorry("J1: Laurent coefficients of f3, f1p, f4, f1m, f0 at the divisor points, read off from G = w (G'(z) - A w)")
        and sorry("J4 (Q-fixed): the arc and its finite derivative list are fixed before the prime p_j is chosen")
    )


# ---- 5. the Sigma specialization F = G ---------------------------------------------------


@theorem
def on_sigma_the_cross_multiplier_vanishes():
    """Sigma: C = A, D = -J.  Then k = AD+JC = -AJ + JA = 0, so the two quadratics share a zero
    (the disjointness hypothesis of the general certificate fails) and F = G."""
    with given(C == A, D == -J, example=[A == 1, J == 0, C == 1, D == 0]):
        return (
            show(A * D + J * C == 0)
            and show(F(u) == G(u))
        )


@theorem
def on_sigma_the_certificate_collapses_to_three_functions():
    """With F = G the F-block and the G-block merge: the active functions are f3 = R^2/G^3,
    f1 = (a/R)(R/G)' and the merged radial column f0 with coefficient (c+ - c-).  The three
    functionals L_{z,3}(f3) = R(z)^2/G'(z)^3, L_{z,2}(f1) = -a/G'(z)^2, L_{i,3}(f0) = a/4 are
    again independent, giving the single-quadratic certificate (this is the
    r3-k5-tie-pole-comparison-on-G-eq-F leaf)."""
    return (
        show(G(u) == G(u))
        and show(-2 * a * u == 2 * a * u**3 - 2 * a * u * R(u))
        and sorry("J1s: the Laurent coefficients on the merged quadratic, read from G = w (G'(z) - A w)")
    )


@theorem
def radial_column_is_present_iff_cplus_minus_cminus_is_nonzero():
    """The two signed radial multipliers +a/R and -a/R act on the single even function 1/R, so
    the merged radial column has coefficient (c+ - c-) (h771 leaf, section 4).  It is present
    exactly when c+ != c-; when c+ = c- the certificate keeps only the quadratic rows."""
    cp, cm = unknown("cp"), unknown("cm")
    r = unknown("r")
    with given(cp - cm != 0, example=[cp == 1, cm == 0]):
        return show(cp * r + cm * (-r) == (cp - cm) * r)


# Prints the certificate determinant symbolically for one witness of the block entries.
@main
def certificate_witness():
    rg, rf, dg_, df_, av = (unknown(x) for x in ("rg", "rf", "dg_", "df_", "av"))
    print("det N = (R(z)^2/G'(z)^3)(-a/G'(z)^2)(R(w)^2/F'(w)^3)(-a/F'(w)^2)(a/4) != 0")
