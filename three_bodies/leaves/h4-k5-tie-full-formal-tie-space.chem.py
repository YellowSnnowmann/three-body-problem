"""h4-k5-tie-full-formal-tie-space: the formal tie space of the apsidal descent.

Defines the space F of algebraic apsidal arcs over a number field, the two finite-energy
tie equations, the apsidal identity w = 0 and (on Sigma) the Sigma identities, and checks
the finite and polynomial facts the definition and the exactness theorem rest on. The row
tables of notes 129/130 are NOT used in the definition (markdown Theorem D).

Joins made by reading (no program here checks them; the .md lists each with its source):
  J1  Normal form scheme H_i + Z0 + H1 below the cutoff 7p/6
      (notes 126 s.1, 129 s.2, 74 s.2,4).
  J2  Order rules: tide 2l+2, inner bracket +0, outer +1, f B +3, Taylor a costs 5a
      (or (2+lam)a), k <= b+a, frequency <= angular degree + k
      (notes 74, 129 s.2, 130 s.1).
  J3  Apsidal identity w = e.z = 0 imposed as an identity (note 187 s.2).
  J4  The two finite-energy series (physical 74/129 and clock 122/181) satisfy (4) of
      note 186 s.3.
  J5  Sigma equations r.rdot = Y.rdot = V.r = Y.V = 0 as identities
      (Sigma leaf s.2; note 187 s.2).
  J6  The descent gives an algebraic arc s = t^a over one number field
      (notes 124 s.4, 125 s.2-6, 74 s.6).
  J7  The radial scalar is kappa_p e_1(t^p) mod p
      (leaf r3-k5-tie-radial-scalar-frobenius-join).
  J8  Order table and pole orders (notes 130 s.1,3; 129 s.3; 187 s.3,4).
  J9  No A_a below difference 7 (leaf r3-k5-tie-a-a-b1-leading-scalars s.2-5).
  J10 U_b is outside note 187; max(|P+|,|P-|) >= m^2/2
      (leaf r3-k5-tie-ub-excluded-by-hypothesis-and-order-ten).
  J11 U_c is outside the formal-algebra model
      (leaves h77-degenerate-apsidal-cases s.4, r2-g6b-low-spin-plunge-Uc).
  J12 Transfer of the pole comparison to F_p
      (notes 187 s.3,4 and 181 s.5; leaf r3-k5-tie-pole-comparison-on-G-eq-F).

Run results: uv run chemlean -> not finished (14 theorems; resting 1 on sorry, 8 on
assumptions); uv run chemlean --sorries lists exactly the four named sorries below.
Complex numbers are carried as (re, im) pairs of exact rationals. No float is used.
"""

from chemlean import *

# --------------------------------------------------------------- helpers


def cm(x, y):
    """Product of two Gaussian pairs (re, im)."""
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


# --- 1. structural identities of the launch


@theorem
def the_two_quadratics_differ_by_nl_u():
    """With G = A(1-u^2) + 2 J u and F = C(1-u^2) - 2 D u, the identity
    A F - C G = -2 u (A D + C J) holds as a polynomial identity in u, A, C, J, D. The descent
    supplies A D + C J = -n l / 2 (read), whence A F - C G = n l u."""
    u, A, C, J, D = (unknown(s) for s in ("u", "A", "C", "J", "D"))
    G = A * (1 - u**2) + 2 * J * u
    F = C * (1 - u**2) - 2 * D * u
    return show(-2 * u * (A * D + C * J) == A * F - C * G)


@theorem
def when_nl_vanishes_the_quadratics_are_proportional():
    """A F - C G = n l u. If n l = 0 then A F = C G, i.e. F = (C/A) G on the Zariski closure:
    the two signed branches have the SAME zero set (h77 s.3). This is the U_a degeneracy."""
    u, A, C, J, D, nl = (unknown(s) for s in ("u", "A", "C", "J", "D", "nl"))
    G = A * (1 - u**2) + 2 * J * u
    F = C * (1 - u**2) - 2 * D * u
    with given(nl * u == A * F - C * G, nl == 0):
        return show(A * F == C * G)


@theorem
def nondegeneracy_radial_identity():
    """rho^4 = (n^2 - l^2)^2 + (2 n l)^2. Hence |n l| and |n^2 - l^2| cannot both be small
    unless rho is small: the ordinary region and the U_a, U_b regions are separated by a power
    of rho."""
    n, l = unknown("n"), unknown("l")
    return show((n**2 - l**2) ** 2 + (2 * n * l) ** 2 == (n**2 + l**2) ** 2)


# --- 2. the partition into disjoint substrata


@theorem
def the_two_nl_regions_are_complementary():
    """|n l| < m_y and |n l| >= m_y are complementary: the ordinary-plus-U_b region and the U_a
    region are disjoint. Hence F_ord, F_a, F_b are pairwise disjoint (F_b is the part of
    |n l| >= m_y outside F_ord)."""
    nl, my = unknown("nl"), unknown("my")
    return show(not (nl < my and nl >= my))


@theorem
def the_three_regions_cover():
    """Every arc with rho^2 >= mu lies in F_ord, F_a or F_b: the union of the two |n l| regions,
    split further by |n^2 - l^2|, is everything. Checked by the separating comparison."""
    nl, my = unknown("nl"), unknown("my")
    with given(my > 0):
        return show(nl < my or nl >= my)


# --- 3. the N1 = 0 stratum


@theorem
def n1_zero_gives_C_equal_minus_A():
    """A = (N1 - i N2)/2, C = (N1 + i N2)/2. With N1 = 0, C = -A, and A is nonzero iff N2 != 0:
    |A|^2 = N2^2/4 = (1 - n^2)/4, positive because l != 0 and n^2 + l^2 <= 1 give n^2 < 1."""
    N2, n, l = unknown("N2"), unknown("n"), unknown("l")
    A, C = (0, -N2 / 2), (0, N2 / 2)
    with given(
        N2**2 + n**2 == 1, l != 0, n**2 + l**2 <= 1, example=[N2 == 3 / 5, n == 4 / 5, l == 1 / 5]
    ):
        return (
            show(cm((-1, 0), A) == C)
            and show(A[1] ** 2 == (1 - n**2) / 4)
            and show(1 - n**2 >= l**2)
            and show(1 - n**2 > 0)
        )


@theorem
def n1_zero_fixed_term_factorization():
    """With C = -A: A p^2 + C m^2 = A (p^2 - m^2) = 8 n l A u (1-u^2), p = n(1-u^2) + 2 l u,
    m = n(1-u^2) - 2 l u. The order-six fixed function of note 129 (4) therefore survives on
    the N1 = 0 stratum without the tie sign."""
    u, n, l, A = (unknown(s) for s in ("u", "n", "l", "A"))
    p = n * (1 - u**2) + 2 * l * u
    m = n * (1 - u**2) - 2 * l * u
    return show(A * p**2 + (-A) * m**2 == 8 * n * l * A * u * (1 - u**2))


# --- 4. the order count (S) and (2)


@theorem
def order_count_forces_bounded_rows():
    """The survival inequality (S) rewritten is (2):
    2 r + b + c a + 2 (L - p + b + a) + 3 loss + d <= 6, c > 0 (c = 3 for the physical series,
    c = lam in (0,1] for the near-circle clock series). With loss >= 0, d >= 0, L - p + b + a >= 0,
    this forces c a <= 6 and 2 r + b <= 6: finitely many rows (r, b, a) for each fixed arc. No row
    table is used, only the count."""
    r, b, a, c, L, p, loss, d = (unknown(s) for s in ("r", "b", "a", "c", "L", "p", "loss", "d"))
    with given(
        c > 0,
        r >= 1,
        b >= 0,
        a >= 0,
        loss >= 0,
        d >= 0,
        L - p + b + a >= 0,
        2 * r + b + c * a + 2 * (L - p + b + a) + 3 * loss + d <= 6,
    ):
        return show(c * a <= 6) and show(2 * r + b <= 6) and show(a <= 6 / c)


@theorem
def the_two_series_share_the_count_shape():
    """The physical series (coefficient 3) and the clock series (coefficient lam, 0 < lam <= 1)
    have the same count (2) with the Taylor cost 3 a or lam a; hence both bound a the same way."""
    a, lam = unknown("a"), unknown("lam")
    with given(lam > 0, lam <= 1, a >= 0, 3 * a <= 6):
        return show(lam * a <= 3 * a) and show(lam * a <= 6)


# --- 5. the radial scalar and the Wieferich case


@theorem
def wieferich_dichotomy_at_named_primes():
    """The radial scalar kappa_p e_1(t^p) is present at difference 5 iff kappa_p e_1(0) != 0.
    With unequal masses alpha != gamma, kappa_p = 0 iff p is a Wieferich prime to base alpha/gamma,
    i.e. (alpha/gamma)^(p-1) = 1 mod p^2. For alpha = 1/3 (base 2) the Wieferich primes below
    4000 are 1093 and 3511 (Williamson/known); the others tested are not. No infinitude is used."""
    ok = True
    for p in (1093, 3511):
        ok = ok and show(pow(2, p - 1, p * p) == 1)
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        ok = ok and show(pow(2, p - 1, p * p) != 1)
    # base 7 at p = 5 (alpha = 1/8, gamma = 7/8): a second Wieferich case, for the cross-check.
    ok = ok and show(pow(7, 4, 25) == 1)
    return ok


@theorem
def selected_prime_is_one_mod_four_when_i_reduces():
    """Every selected prime carries a root of x^2 + 1 (since i is in the number field), so
    p = 1 mod 4. 1093 = 1 mod 4; 3511 = 3 mod 4 is therefore not selected. Checked."""
    return show(1093 % 4 == 1) and show(3511 % 4 == 3) and show(pow(2, 1092, 1093 * 1093) == 1)


# --- 6. the U_b stratum


@theorem
def u_b_order_six_pair_vanishes():
    """On U_b = {n^2 = l^2, N2 = 0} the order-six pole pair is P+ = (n^2 - l^2) N1 + 2 n l N2,
    P- = (n^2 - l^2) N1 - 2 n l N2. With n^2 = l^2 and N2 = 0, P+ = P- = 0: the order-six
    coefficient dies and the next order is needed (h77 s.2, ub leaf s.2)."""
    N1, N2, x, y = (unknown(s) for s in ("N1", "N2", "x", "y"))
    Pplus = x * N1 + 2 * y * N2
    Pminus = x * N1 - 2 * y * N2
    with given(x == 0, N2 == 0):
        return show(Pplus == 0) and show(Pminus == 0)


@theorem
def u_b_is_outside_note_187():
    """U_b has |n^2 - l^2| = 0, so the hypothesis |n^2 - l^2| >= m_x > 0 of note 187 fails:
    U_b is disjoint from F_ord. On the family with |n l| >= t and N2 = 0, P+ = P- = x N1, whose
    modulus is bounded by |x| N1; the weakest exclusion 187 needs is its own hypotheses."""
    x, mx = unknown("x"), unknown("mx")
    with given(mx > 0, x == 0):
        return show(not (x >= mx)) and show(not (x <= -mx))


# --- 7. assembly


@theorem
def the_formal_tie_space_is_exact():
    """Assembly of the checked facts: the structural identities (1), the disjoint partition (2),
    the N1 = 0 reductions (3), the order-count bound (4), the radial/Wieferich dichotomy (5),
    and the U_b vanishing (6). The read joins J1 to J12 and the open `sorry`s stand for the rest."""
    return (
        the_two_quadratics_differ_by_nl_u()
        and when_nl_vanishes_the_quadratics_are_proportional()
        and nondegeneracy_radial_identity()
        and the_two_nl_regions_are_complementary()
        and the_three_regions_cover()
        and n1_zero_gives_C_equal_minus_A()
        and n1_zero_fixed_term_factorization()
        and order_count_forces_bounded_rows()
        and the_two_series_share_the_count_shape()
        and wieferich_dichotomy_at_named_primes()
        and selected_prime_is_one_mod_four_when_i_reduces()
        and u_b_order_six_pair_vanishes()
        and u_b_is_outside_note_187()
        and sorry(
            "J12: transfer of the pole comparison to F_p and c1, c2 not both zero "
            "(notes 187 s.3,4 and 181 s.5), read"
        )
        and sorry(
            "J10 b3: whether the order-ten row is a genuine pole obstruction on a "
            "neighbourhood of U_b, open"
        )
        and sorry(
            "U_a: the quantitative independence (A') of h77 s.3 for two near-coincident "
            "quadratics, unproved"
        )
        and sorry(
            "effectivity: no effective threshold or bad-prime bound is obtained in any source"
        )
    )
