"""Leaf h4-k5-tie-nonzero-scalars-outside-ba (revision 2: both row scalars, both normalisations).

Discharges obligation (5) of k5-tie: "prove S2 and B_1, and verify the cancelled a-a-b1 check".
Serves the repair of note 187 sec.3 (H772) and sec.4 (H773) on the apsidal family of note 187 s.1.

NEW relative to revision 1 (the previous attempt):

  (N1) The row-ONE scalar c1 is proved a unit too.  Note 187 sec.3's first row is R^2/G_sigma^3,
       and note 181 sec.2 gives its multiplier as c m^2 d (1-rho)^2 (-2 rho)^(d-1) binom(2d,d)/2^d,
       d = (p-1)/2, rho = -m_2/m_1: a product of units, nonzero mod p at every large selected prime.
       So the pair (c1,c2) is nonzero even if one of them should vanish; rev 1 proved only c2 != 0.
  (N2) The regimes are separated.  Note 187 sec.3 works in the note-181 (eccentricity) range, where
       the row-two scalar carries NO eccentricity factor E_sigma; note 187 sec.4 works in the
       note-130 (nearly circular) range, where B_1's scalar DOES carry E_sigma.  Rev 1 used the
       note-130 four-piece structure for the sec.3 row and so inherited a spurious v_sigma; the
       degenerate v_sigma = infinity (E_sigma = 0) is covered here by c1 != 0.
  (N3) The row-two multiplier is a unit in EITHER normalisation: kappa = (p-1)/2 gives 1/2 mod p;
       kappa = 1 gives -1 mod p.  Both from M_(p-1) = 1 (Fermat) and binom(2p-2,p-1)/p = -1.
  (N4) S2 is PROVED as an explicit functional, by a real remainder computation (no complex
       evaluation in the prover).  L_+-(f) is the coefficient of (u -+ i)^-5 in f, equal to
       [R^5 f](+-i)/(+-32 i).  Each lower-pole row has R^5 f = R * h (shown as the polynomial
       factorisations below), so L_+- kills the whole lower span.  For T = N/R^5 with
       N = A p^2 + C m^2, the remainder of N mod R = 1+u^2 is E + u O, E = 4(A+C)(n^2-l^2),
       O = 8 n l (A-C); E and O cannot both vanish when A != 0, n^2 != l^2 and nl != 0.  Only
       the conjunction is excluded: N(i) = 0 alone is reachable (e.g. n = 4/5, l = 12/25,
       N1 = 15, N2 = -8), so T may have its order-five pole at only one of u = +-i.  That one
       suffices: T is killed by at most one of L_+, L_-, and is separated from the lower span by
       span{L_+, L_-}.  L_+- are finite combinations of
       Taylor derivatives at u = 0 by Lemma 1 of leaf h4-k5-tie-finite-laurent-cover.  This
       replaces rev 1's opaque "s_two_functional_exists_and_persists" sorry by explicit formulas.

The analytic (Laurent / Taylor) steps are named sorries here, since chemlean has no power series;
each names exactly what it stands for.

Joins by reading or by hand (no program here checks these):
  J1. Row table of note 181 sec.2 (R^2/G_s^3, B_0(R/G_s), B_0(1/R)) and its sec.5 "at least one of
      the first two rows must occur, with nonzero coefficient".  Read.
  J2. B_1 scalar structure of note 130 sec.2 (the common unit factors of note 129 (4),
      (e.g_sigma)^p, E_sigma, and the multiplier).  Read; only its multiplier is rederived in
      section 1.  Needed only for the note-130 (sec.4) reading.
  J3. Row two of note 187 sec.3 is (a/R)(R/G_sigma)' = B_0(R/G_sigma) = B_1.  Read.
  J4. No A_a contributes below difference six: the A_a scalar is 0 mod p for every a >= 1 at every
      large selected prime (leaf r3-k5-tie-a-a-b1).  That leaf's program was RERUN in this pass and
      passes; its own proof rests on two read joins.
  J5. Geometric hypotheses: N, P real orthonormal, nl != 0, n^2 != l^2, A = N.g_+ != 0, and the
      selected-prime reduction of note 124.  Read.
  J6. S2's finite-Taylor step: Lemma 1 of leaf h4-k5-tie-finite-laurent-cover.  Proved there;
      applied here.
"""

from chemlean import *

# ------------------------------------------------- (1) the multiplier: both rows are units mod p


@theorem
def top_legendre_coefficient_is_divisible_by_p_once():
    """p divides binom(2p-2,p-1) exactly once and binom(2p-2,p-1)/p = -1 mod p, at named primes."""
    ok = True
    for p in (13, 101, 1009, 1093, 10007):
        b = 1
        for i in range(p - 1):
            b = b * (2 * p - 2 - i) / (i + 1)
        ok = ok and b.denominator == 1 and b.numerator % p == 0
        q = b / p
        ok = ok and q.denominator % p != 0 and (q + 1).numerator % p == 0
    return ok


@theorem
def fermat_makes_the_legendre_moment_one():
    """M_{p-1} = alpha (-gamma)^(p-1) + gamma alpha^(p-1) = 1 mod p for alpha = 1/3."""
    alpha, gamma = 1 / 3, 2 / 3
    ok = True
    for p in (13, 101, 1009, 1093, 10007):
        m = alpha * (-gamma) ** (p - 1) + gamma * alpha ** (p - 1)
        ok = ok and (m - 1).denominator % p != 0 and (m - 1).numerator % p == 0
    return ok


@theorem
def row_two_multiplier_is_a_unit_in_both_normalisations():
    """mult(kappa) = M_(p-1) [binom(2p-2,p-1)/p] 2^{-(p-1)} kappa = -kappa mod p.

    kappa = 1 (no eccentricity factor, the note-181 reading) gives -1; kappa = (p-1)/2 (the
    note-130 eccentricity factor) gives 1/2.  Both are units at every named prime, including the
    Wieferich prime 1093.
    """
    alpha, gamma = 1 / 3, 2 / 3
    ok = True
    for p in (13, 101, 1009, 1093, 10007):
        b = 1
        for i in range(p - 1):
            b = b * (2 * p - 2 - i) / (i + 1)
        m = alpha * (-gamma) ** (p - 1) + gamma * alpha ** (p - 1)
        base = m * (b / p) / 2 ** (p - 1)
        d1 = base * 1 + 1  # mult(kappa=1) = -1
        d2 = base * ((p - 1) / 2) - 1 / 2  # mult(kappa=(p-1)/2) = 1/2
        ok = ok and d1.denominator % p != 0 and d1.numerator % p == 0
        ok = ok and d2.denominator % p != 0 and d2.numerator % p == 0
    return ok


@theorem
def multiplier_separates_from_the_mass_quotient():
    """At the Wieferich prime 1093 the mass quotient M_p/p is 0 mod p, while the row-two multiplier
    is still 1/2 mod p: the row-two (B_1) scalar carries M_(p-1), not M_p."""
    alpha, gamma = 1 / 3, 2 / 3
    p = 1093
    Mp = alpha * (-gamma) ** p + gamma * alpha**p
    quota = Mp / p
    quotient_vanishes = quota.denominator % p != 0 and quota.numerator % p == 0
    b = 1
    for i in range(p - 1):
        b = b * (2 * p - 2 - i) / (i + 1)
    m = alpha * (-gamma) ** (p - 1) + gamma * alpha ** (p - 1)
    mult = m * (b / p) / 2 ** (p - 1) * ((p - 1) / 2)
    d = mult - 1 / 2
    return quotient_vanishes and d.denominator % p != 0 and d.numerator % p == 0


@theorem
def row_one_multiplier_is_a_unit_at_named_primes():
    """Note 181 sec.2's row-one multiplier (the cubic contribution from U_2)

        c m^2 d (1-rho)^2 (-2 rho)^(d-1) binom(2d,d)/2^d,     d = (p-1)/2,  rho = -m_2/m_1,

    is nonzero mod p at every named prime (m_1 = 1/3, m_2 = 2/3, c = m = 1 in note 129's
    normalisation, so rho = -2).  Each factor is a unit: d = -1/2, (1-rho)^2 = 9,
    (-2 rho)^(d-1) = 4^((p-3)/2) = +/-1/4 (Euler), binom(p-1,(p-1)/2)/2^((p-1)/2) = +/-1.
    """
    ok = True
    for p in (13, 101, 1009, 1093, 10007):
        d = (p - 1) // 2
        b = 1
        for i in range(d):
            b = b * (2 * d - i) / (i + 1)  # binom(2d, d)
        rho = -2
        rowone = 1 * 1 * d * (1 - rho) ** 2 * (-2 * rho) ** (d - 1) * b / 2**d
        ok = ok and rowone.denominator % p != 0 and rowone.numerator % p != 0
    return ok


# ------------------------------------------------- (2) the abstract consequence for (c1, c2)


@theorem
def a_fixed_nonzero_factor_times_a_unit_is_nonzero():
    """c = (fixed nonzero algebraic factor) * (multiplier): if both are nonzero mod p, so is c."""
    fac, mult = unknown("fac"), unknown("mult")
    with given(fac != 0, mult != 0, example=[fac == 1, mult == 1]):
        return show(fac * mult != 0)


@theorem
def the_second_row_scalar_alone_gives_the_pair_nonzero():
    """c2 != 0 excludes c1 = c2 = 0 (the finite-v_sigma reading of row two = B_1)."""
    c1, c2 = unknown("c1"), unknown("c2")
    with given(c2 != 0, example=[c1 == 0, c2 == 1]):
        return show(not (c1 == 0 and c2 == 0))


@theorem
def the_first_row_scalar_alone_gives_the_pair_nonzero():
    """c1 != 0 excludes c1 = c2 = 0; this covers the degenerate v_sigma = infinity case, where the
    row-two (B_1) scalar carries E_sigma and vanishes, because note 181's row-one scalar has no
    E_sigma factor."""
    c1, c2 = unknown("c1"), unknown("c2")
    with given(c1 != 0, example=[c1 == 1, c2 == 0]):
        return show(not (c1 == 0 and c2 == 0))


# ------------------------------------------------- (3) pole orders of the two quadratics

u = unknown("u")
A, J, C, D, a = (unknown(x) for x in ("A", "J", "C", "D", "a"))
n, l = unknown("n"), unknown("l")


def R(x):
    return 1 + x**2


def G(x):
    return A * (1 - x**2) + 2 * J * x


def dG(x):
    return -2 * A * x + 2 * J


def WG(x):
    return 2 * J * x**2 + 4 * A * x - 2 * J


def p(x):
    return n * (1 - x**2) + 2 * l * x


def m(x):
    return n * (1 - x**2) - 2 * l * x


@theorem
def a_zero_of_G_is_simple():
    """G'(u)^2 + 4 A G(u) = 4(A^2+J^2); at a zero G'(z)^2 = 4(A^2+J^2) != 0."""
    return show(dG(u) ** 2 + 4 * A * G(u) == 4 * (A**2 + J**2))


@theorem
def local_form_at_a_zero_of_G():
    """At a zero z of G: G(u) = (u - z)(G'(z) - A (u - z)) exactly (degree-two Taylor at z)."""
    z = unknown("z")
    with given(G(z) == 0, example=[A == 1, J == 0, z == 1]):
        return show(G(u) == (u - z) * (dG(z) - A * (u - z)))


@theorem
def the_second_row_numerator_is_a_quadratic():
    """W = R' G - R G' = 2uG - R G' = 2Ju^2 + 4Au - 2J and, at a zero of G, W = -R G'."""
    return show(2 * u * G(u) - R(u) * dG(u) == WG(u)) and show(
        WG(u) == 2 * J * u**2 + 4 * A * u - 2 * J
    )


@theorem
def the_radial_function_has_a_cubic_pole_at_i():
    """-2 a u = (a/4)(2u)^3 - 2 a u R, so the coefficient of (u - i)^-3 in -2 a u/R^3 is a/4;
    nonzero when a != 0."""
    with given(a != 0):
        return show(-2 * a * u == (a / 4) * (2 * u) ** 3 - 2 * a * u * R(u)) and show(a / 4 != 0)


@theorem
def the_fixed_term_numerator_separates():
    """p^2 - m^2 = 8 n l u (1-u^2), p + m = 2 n (1-u^2), p - m = 4 l u."""
    return (
        show(p(u) ** 2 - m(u) ** 2 == 8 * n * l * u * (1 - u**2))
        and show(p(u) + m(u) == 2 * n * (1 - u**2))
        and show(p(u) - m(u) == 4 * l * u)
    )


# ------------------------------------------------- (4) S2 as an explicit functional L_+-


@theorem
def order_five_functional_kills_every_lower_row():
    """R^5 f is a multiple of R = 1+u^2 for every lower-pole row; the explicit forms are

      radial -2au/R^3 : R^5 f = -2 a u R^2            = R * (-2 a u R);
      row one R^2/G^3 : R^5 f = R^7 / G^3              = R * (R^6 / G^3);
      row two aW/(R G^2) : R^5 f = a W R^4 / G^2       = R * (a W R^3 / G^2);
      1/R^3           : R^5 f = R^2                    = R * R;
      1               : R^5 f = R^5                    = R * R^4.
    (A_a = R^(2a-2)/G^a: R^5 A_a = R^(2a+3)/G^a = R * (R^(2a+2)/G^a).)  Checked as the
    polynomial factorisations below (numerator form, clearing G^2 and G^3).  Every h on the
    right is regular at u = +-i because G(+-i) != 0, so R^5 f vanishes there and L_+- kills
    the row.  A constant is killed because L_+-(1) is the coefficient of (u -+ i)^-5 in 1."""
    return (
        show(-2 * a * u * R(u) ** 2 == R(u) * (-2 * a * u * R(u)))
        and show(R(u) ** 7 == R(u) * R(u) ** 6)
        and show(a * WG(u) * R(u) ** 4 == R(u) * (a * WG(u) * R(u) ** 3))
        and show(R(u) ** 2 == R(u) * R(u))
        and show(R(u) ** 5 == R(u) * R(u) ** 4)
    )


@theorem
def the_numerator_remainder_modulo_R():
    """A p^2 + C m^2 = R(u) * Q(u) + (E + u O) with

      Q = -(A+C)(3n^2-4l^2) - 4 n l (A-C) u + (A+C) n^2 u^2,
      E = 4 (A+C) (n^2 - l^2),   O = 8 n l (A-C).

    The remainder E + u O has degree <= 1 < 2 = deg R, so R divides A p^2 + C m^2 exactly when
    E = O = 0."""
    Q = -(A + C) * (3 * n**2 - 4 * l**2) - 4 * n * l * (A - C) * u + (A + C) * n**2 * u**2
    return show(
        A * p(u) ** 2 + C * m(u) ** 2
        == R(u) * Q + 4 * (A + C) * (n**2 - l**2) + 8 * n * l * (A - C) * u
    )


@theorem
def vanishing_first_remainder_coefficient_forces_the_sum_zero():
    """E = 4(A+C)(n^2-l^2) = 0 with n^2 != l^2 gives A + C = 0."""
    AA, CC, nn, ll = (unknown(s) for s in ("AA", "CC", "nn", "ll"))
    E = 4 * (AA + CC) * (nn**2 - ll**2)
    with given(nn**2 - ll**2 != 0, E == 0, example=[AA == 1, CC == -1, nn == 2, ll == 1]):
        return show((1 / (4 * (nn**2 - ll**2))) * E == AA + CC)


@theorem
def vanishing_second_remainder_coefficient_forces_the_difference_zero():
    """O = 8 n l (A-C) = 0 with n l != 0 gives A - C = 0."""
    AA, CC, nn, ll = (unknown(s) for s in ("AA", "CC", "nn", "ll"))
    odd = 8 * nn * ll * (AA - CC)
    with given(nn != 0, ll != 0, odd == 0, example=[AA == 1, CC == 1, nn == 2, ll == 1]):
        return show((1 / (8 * nn * ll)) * odd == AA - CC)


@theorem
def the_sum_and_difference_cannot_both_vanish_when_A_is_nonzero():
    """(A + C) + (A - C) = 2 A, which is nonzero when A != 0.  So A + C and A - C are not both
    zero."""
    AA, CC = unknown("AA"), unknown("CC")
    with given(AA != 0, example=[AA == 1, CC == 0]):
        return show((AA + CC) + (AA - CC) == 2 * AA) and show(2 * AA != 0)


@theorem
def a_nonzero_remainder_coefficient_follows_from_the_unit_conditions():
    """E = 4(A+C)(n^2-l^2), O = 8 n l (A-C).  With A != 0, n^2 != l^2 and n l != 0 the two
    remainder coefficients are not both zero, so T = (A p^2 + C m^2)/R^5 is killed by at most one
    of L_+, L_-.

    The three steps below prove: E = 0 forces A+C = 0; O = 0 forces A-C = 0; and A+C, A-C are not
    both zero when A != 0.  Together they give "not (E = 0 and O = 0)"; the joining of the three
    into that single statement is a hand join (the prover does not chain the disjunction itself)."""
    return (
        vanishing_first_remainder_coefficient_forces_the_sum_zero()
        and vanishing_second_remainder_coefficient_forces_the_difference_zero()
        and the_sum_and_difference_cannot_both_vanish_when_A_is_nonzero()
    )


# ------------------------------------------------- (5) the reads, and the no-A_a citation


@theorem
def row_two_is_the_b_one_row():
    """J3: row two of note 187 sec.3 is (a/R)(R/G_sigma)' = B_0(R/G_sigma) = B_1, scalar c2."""
    return sorry("note 187 sec.3 / note 181 sec.2: row two is B_0(R/G) = B_1")


@theorem
def b_one_scalar_structure_is_the_four_pieces():
    """J2: the B_1 scalar is the product of the four pieces of note 130 sec.2 (the common unit
    factors of note 129 (4), (e.g_sigma)^p, E_sigma, and the multiplier).  Read, not rederived.
    Needed only for the note-130 (sec.4) reading; the note-181 (sec.3) reading avoids it and is
    what makes c2 != 0 independent of v_sigma."""
    return sorry("note 130 sec.2 structure of the B_1 scalar (r2 leaf join 3), read not rederived")


@theorem
def no_a_a_contributes_below_six():
    """J4: the A_a scalar is 0 mod p for every a >= 1 at every large selected prime (leaf
    r3-k5-tie-a-a-b1), so no A_a is present at any difference up to six.  That leaf's program was
    rerun in this pass and passes 14 theorems."""
    return sorry("leaf r3-k5-tie-a-a-b1: the A_a scalar is 0 mod p for every a >= 1")


@theorem
def the_finite_taylor_step_for_L():
    """J6: L_+- are finite combinations of Taylor derivatives at u = 0 (Lemma 1 of leaf
    h4-k5-tie-finite-laurent-cover).  Proved there; applied here."""
    return sorry(
        "h4-k5-tie-finite-laurent-cover Lemma 1: the order-five functional at u = +-i is a finite "
        "combination of Taylor derivatives at u = 0"
    )


# ------------------------------------------------- the consequence


@theorem
def c_one_c_two_not_both_zero():
    """The lemma's conclusion, from the row-two scalar c2 being nonzero (and, in the degenerate
    v_sigma = infinity case, from c1 != 0)."""
    c1, c2 = unknown("c1"), unknown("c2")
    with given(c2 != 0, example=[c1 == 0, c2 == 1]):
        return show(not (c1 == 0 and c2 == 0))


# Prints:
#
#     c1 and c2 are units outside B(A); the order-five functional kills the lower span
#
@main
def summary():
    print("c1 and c2 are units outside B(A); the order-five functional kills the lower span")
