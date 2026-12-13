"""The fixed second p-adic digit at order N(j+1) (leaf h4-k9-uc-second-digit-fixed-part).

This is the sublemma of k9-uc that isolates the fixed valuation -j part of the second
p-adic digit of the order N(j+1) equation. The markdown beside this file carries the proof.

Joins made by reading or by hand (no program here checks them; the markdown says more):
  R1  Note 129 sec 4 (read): at order N(n), n = j+1, the leading rows are
      (-1/(sigma i))^n B0^n [G_sigma^p R^(-2p) H_sigma] at the launch, with
      H_sigma = C_sigma R^-3 + Dbar Y3^2 R^-5; at order N(n)-1 the (3) row carries M_p/p.
  R2  Note 129 sec 5 (read, re-derived in markdown sec 2): at the constant point the
      degree l(N-1) equations are (3); j = 1, 2 force M_p/p = 0 mod p.
  R3  K2 (read): the n-th equation is the n-th derivative in signed time at the launch.
  R4  Note 187 sec 2 (read): chart Y(u) = (1-u^2) N + 2u P, R = 1+u^2, a T = u + u^3/3,
      G = A(1-u^2) + 2Ju, F = C(1-u^2) - 2Du, A = N.g+, C = N.g-, J = P.g+, D = P.g-.
  R5  Note 129 sec 5 (read): the first-digit equations at index n are consistent over the
      number field K with a common C_+, C_- (finite linear systems solvable at infinitely
      many primes, then compactness).
  H1  Markdown sec 5 (named sorry first_digit_recursion_stays_rational_at_a_zero): at a = 0
      every valuation -j term other than the p-parts of the leading rows lies in the class C
      (rational in u with poles only at R = 0, plus logs at u = +-i). The closure of C under
      B0, the outer/tilt brackets, the inner mean M, the inner delta^-1 (a constant) and the
      outer delta^-1 (the zero-energy Kepler time integral, critical points u = +-i) is
      written as six closure lemmas; the bookkeeping induction over the recursion
      chi = delta^-1[(1-M)H1 + {Z0,chi}] is not.
  H2  By hand (markdown sec 6): the monodromy of log G about a simple zero u0 of G is 2 pi i,
      and u0 is not a zero of F nor of R.
The program checks polynomial identities, the sign sums of note 129 (3), the Bell identities
for m = 1, 2, 3, 4 and the induction step, the generating-function coefficients for small n,
the row enumeration, and the nonvanishing of the log coefficient. Exact rationals only.
"""

from chemlean import *

# ---- 0. the chart of note 187 sec 2 (R4) ---------------------------------------------------

u, A, J, C, D = (unknown(name) for name in ("u", "A", "J", "C", "D"))


def chart_R(x):
    return 1 + x**2


def chart_G(x):
    return A * (1 - x**2) + 2 * J * x


def chart_F(x):
    return C * (1 - x**2) - 2 * D * x


@theorem
def the_two_quadratics_share_no_zero():
    """C G - A F = 2u (CJ + AD). A common zero has u = 0 (then G(0) = A != 0) or
    CJ + AD = 0. On U_b, AD + JC = -nl/2 != 0 (R4, R5)."""
    return show(C * chart_G(u) - A * chart_F(u) == 2 * u * (C * J + A * D))


@theorem
def discriminant_of_g_is_four_a_squared_plus_j_squared():
    """G is a quadratic; its discriminant is (2J)^2 - 4(-A)(A) = 4(A^2 + J^2). So its two
    zeros are simple when A^2 + J^2 != 0, which holds since |A^2+J^2| = (n^2+l^2)/4."""
    return show((2 * J) ** 2 - 4 * (-A) * A == 4 * (A**2 + J**2))


@theorem
def cross_term_is_minus_n_l_over_two():
    """4 (A D + J C) = (N1 - i N2)(P1 + i P2) + (P1 - i P2)(N1 + i N2); its real part is
    2 (N1 P1 + N2 P2) = -2 n l and its imaginary part is 0. So A D + J C = -nl/2."""
    N1, N2, P1, P2, n, el = (unknown(s) for s in ("N1", "N2", "P1", "P2", "n", "l"))
    given_case = [N1 == 1, N2 == 0, P1 == 0, P2 == 1, n == 0, el == 0]
    with given(N1 * P1 + N2 * P2 + n * el == 0, example=given_case):
        real_part = (N1 * P1 + N2 * P2) + (P1 * N1 + P2 * N2)
        imag_part = (N1 * P2 - N2 * P1) + (P1 * N2 - P2 * N1)
        return show(real_part == -2 * n * el) and show(imag_part == 0)


@theorem
def zeros_of_g_avoid_the_collision_on_u_b():
    """On U_b (N2 = 0): 2A + 2iJ = N1 + i(P1 - i P2) = (N1 + P2) + i P1, and
    2A - 2iJ = (N1 - P2) - i P1. Both are nonzero because P1 = -nl/N1 != 0 (N1 != 0 and
    nl = +-n^2 != 0). Checked as the product: (N1+P2)^2 + P1^2 = N1^2 + P1^2 + P2^2 + 2N1P2,
    and N1 P1 = -n l gives P1^2 = n^4 / N1^2."""
    N1, P1, P2, n, el = (unknown(s) for s in ("N1", "P1", "P2", "n", "l"))
    given_case = [N1 == 1, P1 == 0, P2 == 1, n == 0, el == 0]
    with given(N1 * P1 + n * el == 0, n**2 == el**2, example=given_case):
        return show(n**4 == (N1 * P1) ** 2)


# ---- 1. the Fermat quotient M_p / p --------------------------------------------------------

# alpha = 1/3, gamma = 2/3: M_p * 3^5 = (-2)^p + 2, so M_p/p = 0 mod p iff p^2 | 2 - 2^p.
PRIMES = (5, 7, 11, 13, 23, 101, 1009, 1093, 3511)
WIEFERICH = (1093, 3511)
assert all((((-2) ** p + 2) % (p * p) == 0) == (p in WIEFERICH) for p in PRIMES)
# p = 5 is a counterexample to "M_p/p = 0 mod p" as an identity.
assert ((-2) ** 5 + 2) % 25 != 0


@theorem
def m_p_over_p_counterexample_at_five():
    """alpha = 1/3, gamma = 2/3: M_5 * 3^5 = -10, so M_5/5 = -2/3^5 and
    (M_5/5) * 3^5 = -2, which is not 0 mod 5. So M_p/p = 0 mod p is not an identity;
    it holds only at the Wieferich primes of the mass ratio (1093, 3511 here)."""
    q = 1 / 3
    M = q * (-(2 / 3)) ** 5 + (2 / 3) * q**5
    return show(M * 3**5 == -10) and show((M / 5) * 3**5 == -2)


@theorem
def sign_sums_are_e1_and_e2():
    """With g_sigma = (1, -sigma i, 0)/2 and e = (e1, e2, e3), the sum in note 129 (3),
    sum_sigma (-1/(sigma i))^m (e.g_sigma), is -e1 for m = 2 and -e2 for m = 3. The map is
    real-linear in (e1, e2), so the two basis values pin it."""
    i = turn(1 / 4)

    def s(m, e1, e2):
        gp = (e1 - i * e2) / 2
        gm = (e1 + i * e2) / 2
        return (-1 / i) ** m * gp + (-1 / (-i)) ** m * gm

    return (
        show(s(2, 1, 0) == -1)
        and show(s(2, 0, 1) == 0)
        and show(s(3, 1, 0) == 0)
        and show(s(3, 0, 1) == -1)
    )


@theorem
def product_of_signed_forms_is_e1_squared_plus_e2_squared_over_four():
    """(e.g+)(e.g-) = ((e1 - i e2)/2)((e1 + i e2)/2) = (e1^2 + e2^2)/4. Checked at three
    points; the expansion is the hand step (i^2 = -1)."""
    i = turn(1 / 4)
    ok = True
    for e1, e2 in ((1, 0), (0, 1), (3 / 5, 4 / 5)):
        gp = (e1 - i * e2) / 2
        gm = (e1 + i * e2) / 2
        ok = ok and show(gp * gm == (e1 * e1 + e2 * e2) / 4)
    return ok


@theorem
def note_129_equation_three_at_the_constant_point():
    """R1, R2 (read): at the constant point the degree l(N-1) equations are (3),
    -c (M_p/p) sum_sigma (-1/(sigma i))^(j+1) (e.g_sigma)^p (B0^(j+1) R^-1)(e,z) = 0.
    The two derivatives are 3w^2 - K and 5w(2K - 3w^2), nonzero by the hypotheses of
    note 129 sec 5. Read, not re-derived."""
    return sorry(
        "note 129 sec 4-5: the degree l(N-1) equation is (3) at the constant point, and "
        "B0^2 R^-1 = 3w^2 - K, B0^3 R^-1 = 5w(2K - 3w^2) are nonzero under (1) and "
        "w(3w^2-K)(2K-3w^2)(3K-w^2) != 0. Read from note 129, not re-derived here."
    )


@theorem
def m_p_over_p_vanishes_under_J_zero():
    """J = 0 forces M_p/p = 0 mod p (R1, R2, re-derived in markdown sec 2). The equations
    for j = 1 and j = 2 give M_p/p times -e1 and -e2, and (e1, e2) != 0 by (1). So not both
    can vanish unless M_p/p = 0. This is not an identity: see m_p_over_p_counterexample_at_five."""
    return (
        note_129_equation_three_at_the_constant_point()
        and sign_sums_are_e1_and_e2()
        and product_of_signed_forms_is_e1_squared_plus_e2_squared_over_four()
    )


# ---- 2. the Bell identity for every m >= 1 -------------------------------------------------


@theorem
def bell_m_one_is_exact():
    """The chain rule B0(G^p) = p G^p B0(log G) is exact for g = G^p (the R^-2p factor is a
    separate unit). It is the definition of d log G/dT = G1/G, so it needs no algebra; the
    representative literal case m = 1, exponent 3 is checked to display the clearing."""
    G, G1 = (unknown(s) for s in ("G", "G1"))
    return show(G * (3 * G**2 * G1) == 3 * G**3 * G1)


@theorem
def bell_step_m_two_is_p_log_derivative_mod_p_squared():
    """B0^2 G^p = p(p-1) G^(p-2) G1^2 + p G^(p-1) G2, and p G^p (log G)'' =
    p G^(p-2) (G G2 - G1^2). Difference over G^(p-2): p^2 G1^2."""
    p, G, G1, G2 = (unknown(s) for s in ("p", "G", "G1", "G2"))
    exact_form = p * (p - 1) * G1**2 + p * G * G2
    log_form = p * (G * G2 - G1**2)
    return show(exact_form - log_form == p**2 * G1**2)


@theorem
def bell_step_m_three_is_p_log_derivative_mod_p_squared():
    """B0^3 G^p over G^(p-3) is p(p-1)(p-2) G1^3 + 3p(p-1) G G1 G2 + p G^2 G3;
    p G^p (log G)''' over G^(p-3) is p (G^2 G3 - 3 G G1 G2 + 2 G1^3).
    Difference: p^2 ((p-3) G1^3 + 3 G G1 G2)."""
    p, G, G1, G2, G3 = (unknown(s) for s in ("p", "G", "G1", "G2", "G3"))
    exact_form = p * (p - 1) * (p - 2) * G1**3 + 3 * p * (p - 1) * G * G1 * G2 + p * G**2 * G3
    log_form = p * (G**2 * G3 - 3 * G * G1 * G2 + 2 * G1**3)
    return show(exact_form - log_form == p**2 * ((p - 3) * G1**3 + 3 * G * G1 * G2))


@theorem
def bell_step_m_four_is_p_log_derivative_mod_p_squared():
    """B0^4 G^p over G^(p-4) is p(p-1)(p-2)(p-3) G1^4 + 6p(p-1)(p-2) G G1^2 G2
    + 3p(p-1) G^2 G2^2 + 4p(p-1) G^2 G1 G3 + p G^3 G4; p G^p (log G)'''' over G^(p-4) is
    p (G^3 G4 - 4 G^2 G1 G3 - 3 G^2 G2^2 + 12 G G1^2 G2 - 6 G1^4).
    Difference: p^2 ((p^2-6p+11) G1^4 + 6(p-3) G G1^2 G2 + 3 G^2 G2^2 + 4 G^2 G1 G3)."""
    p, G, G1, G2, G3, G4 = (unknown(s) for s in ("p", "G", "G1", "G2", "G3", "G4"))
    exact_form = (
        p * (p - 1) * (p - 2) * (p - 3) * G1**4
        + 6 * p * (p - 1) * (p - 2) * G * G1**2 * G2
        + 3 * p * (p - 1) * G**2 * G2**2
        + 4 * p * (p - 1) * G**2 * G1 * G3
        + p * G**3 * G4
    )
    log_form = p * (
        G**3 * G4 - 4 * G**2 * G1 * G3 - 3 * G**2 * G2**2 + 12 * G * G1**2 * G2 - 6 * G1**4
    )
    correction = (
        (p**2 - 6 * p + 11) * G1**4
        + 6 * (p - 3) * G * G1**2 * G2
        + 3 * G**2 * G2**2
        + 4 * G**2 * G1 * G3
    )
    return show(exact_form - log_form == p**2 * correction)


@theorem
def bell_induction_step_keeps_the_form():
    """If B0^m g = p g a + p^2 b (a = B0^m log G) and B0 g = p g ell1, then
    B0^(m+1) g = p g (B0 a) + p^2 (g ell1 a + B0 b). So the form propagates with a -> B0 a
    and b -> g ell1 a + B0 b, which is the explicit recursion for the correction terms."""
    p, g, a, _b, ell1, B0a, B0b = (unknown(s) for s in ("p", "g", "a", "b", "ell1", "B0a", "B0b"))
    lhs = p * (p * g * ell1) * a + p * g * B0a + p * p * B0b
    rhs = p * g * B0a + p * p * (g * ell1 * a + B0b)
    return show(lhs == rhs)


@theorem
def bell_identity_for_every_m():
    """B0^m (G^p R^(-2p)) = p G^p R^(-2p) B0^m(log(G/R^2)) mod p^2 for every m >= 1.
    Base m = 1 is exact; the induction step is bell_induction_step_keeps_the_form; the
    explicit cases m = 2, 3, 4 are the three polynomial identities above. The R^-2p factor
    is a unit whose B0-derivatives are p times its log-derivatives by the same step."""
    return (
        bell_m_one_is_exact()
        and bell_induction_step_keeps_the_form()
        and bell_step_m_two_is_p_log_derivative_mod_p_squared()
        and bell_step_m_three_is_p_log_derivative_mod_p_squared()
        and bell_step_m_four_is_p_log_derivative_mod_p_squared()
    )


# ---- 3. Leibniz and the fixed part over all n ---------------------------------------------


@theorem
def leibniz_p_part_is_the_taylor_coefficient():
    """With B0^k g = p g a_k + p^2 b_k (k >= 1), Leibniz gives
    B0^n (g H) = g B0^n H + p g sum_{k=1}^n C(n,k) a_k B0^(n-k) H mod p^2.
    The p-part is g times the n-th Taylor coefficient at T = 0 of (ell - ell(0)) H, because
    the n-th derivative of (ell - ell(0)) H is sum_{k=0}^n C(n,k) B0^k(ell) B0^(n-k) H minus
    ell(0) B0^n H, i.e. sum_{k=1}^n C(n,k) a_k B0^(n-k) H. Checked for n = 1, 2, 3."""
    a0, a1, a2, a3, b0, b1, b2, b3 = (
        unknown(s) for s in ("a0", "a1", "a2", "a3", "b0", "b1", "b2", "b3")
    )
    n1 = show(1 * a1 * b0 == (a0 * b1 + 1 * a1 * b0) - a0 * b1)
    n2 = show(2 * a1 * b1 + 1 * a2 * b0 == (a0 * b2 + 2 * a1 * b1 + 1 * a2 * b0) - a0 * b2)
    n3 = show(
        3 * a1 * b2 + 3 * a2 * b1 + 1 * a3 * b0
        == (a0 * b3 + 3 * a1 * b2 + 3 * a2 * b1 + 1 * a3 * b0) - a0 * b3
    )
    return n1 and n2 and n3


@theorem
def fixed_part_generating_function_is_log_times_h():
    """Over n >= 1 the p-part of the leading rows at order N(n) has exponential generating
    function g_sigma(0) (ell_sigma(u(rho_sigma T)) - ell_sigma(0)) H_sigma(u(rho_sigma T)),
    rho_sigma = -1/(sigma i) a unit. This is the Taylor-series identity of
    leibniz_p_part_is_the_taylor_coefficient; the unit rho_sigma does not change the
    monodromy in u. The R^-2p factor is included in g_sigma(0) = G_sigma(0)^p."""
    return leibniz_p_part_is_the_taylor_coefficient()


# ---- 4. the log coefficient at a zero of G -------------------------------------------------


@theorem
def u_coefficient_of_h_plus_numerator_is_four_n_l_dbar():
    """H_+ R^5 = C_+ R^2 + Dbar Y3^2, Y3 = n(1-u^2) + 2 l u. Expanding in u,
    C_+ R^2 + Dbar Y3^2 = (C_+ + Dbar n^2) + 4 Dbar n l u + O(u^2). So the u-coefficient is
    4 Dbar n l, independent of C_+."""
    n, el, uu, Cp, Dbar = (unknown(s) for s in ("n", "l", "u", "Cp", "Dbar"))
    Y3 = n * (1 - uu**2) + 2 * el * uu
    R = 1 + uu**2
    num = Cp * R**2 + Dbar * Y3**2
    rest = (
        (2 * Cp + 4 * Dbar * el**2 - 2 * Dbar * n**2)
        - 4 * Dbar * n * el * uu
        + (Cp + Dbar * n**2) * uu**2
    )
    return show(num - (Cp + Dbar * n**2) - 4 * Dbar * n * el * uu == uu**2 * rest)


@theorem
def h_plus_is_not_identically_zero():
    """The u-coefficient 4 Dbar n l of H_+ R^5 is nonzero when Dbar != 0 and n l != 0
    (alpha != gamma and nl = +-n^2 != 0 on U_b). So H_+ is not the zero function for any
    value of the unknown first digit C_+."""
    return u_coefficient_of_h_plus_numerator_is_four_n_l_dbar()


@theorem
def first_digit_recursion_stays_rational_at_a_zero():
    """H1 of the markdown: at a = 0 every valuation -j term other than the p-parts of the
    leading rows lies in the class C (rational in u with poles only at R = 0, plus logs at
    u = +-i). The closure of C under B0, the outer/tilt brackets, the inner mean M, the inner
    delta^-1 (a constant) and the outer delta^-1 (the zero-energy Kepler time integral, whose
    critical points are u = +-i) is written as six closure lemmas in the markdown. The
    bookkeeping induction over the recursion chi = delta^-1 [(1-M) H1 + {Z0, chi}] is not."""
    return sorry(
        "H1: the induction over chi = delta^-1 [(1-M) H1 + {Z0, chi}] that every first-digit "
        "term at a = 0 is rational in u with poles only at R = 0 (plus logs at u = +-i). "
        "Case analysis written; formal induction over the recursion not written."
    )


@theorem
def monodromy_coefficient_is_fixed_and_nonzero():
    """About a simple zero u0 of G (not a zero of F and not +-i), only the plus-branch
    fixed part L_+ has a logarithm. Its monodromy is 2 pi i g_+(0) H_+(u), with
    g_+(0) = A^p = A mod p and H_+ not identically zero. So the second-digit equation forces
    H_+ = 0, a contradiction. The classification of the other valuation -j terms as
    single-valued at u0 is H1."""
    return (
        first_digit_recursion_stays_rational_at_a_zero()
        and the_two_quadratics_share_no_zero()
        and discriminant_of_g_is_four_a_squared_plus_j_squared()
        and h_plus_is_not_identically_zero()
    )


# ---- 5. the row enumeration at Delta = 9 (fixed part) --------------------------------------


def rows(delta, cost_a=5, amax=0, losses=(0, 1, 2, 3)):
    """All (r,b,a,L-p,k,loss,x,d,e) of exact budget delta (copied from the parent leaf)."""
    out = []
    for r in range(1, delta // 2 + 1):
        for b in range(0, delta + 1):
            for a in range(0, amax + 1):
                for m in range(0, delta + 1):
                    for loss in losses:
                        for x in range(0, 4):
                            for d in range(0, r + b):
                                for e in range(0, delta + 1, 2):
                                    if b == 0 and e > 0:
                                        continue
                                    cost = (
                                        2 * m
                                        + 2 * r
                                        + b
                                        + 3 * loss
                                        + 3 * x
                                        + d
                                        + e
                                        + (cost_a - 2) * a
                                    )
                                    if cost != delta:
                                        continue
                                    lp = m - b - a
                                    for k in range(max(0, b + a - m), b + a + 1):
                                        if k == 0 and lp % 2:
                                            continue
                                        out.append((r, b, a, lp, k, loss, x, d, e))
    return out


def alive5(row):
    """V1 to V5 of the seventh-pole leaf."""
    r, b, a, lp, k, loss, x, d, _e = row
    if a == 0 and lp < 0:
        return False
    if r == 2 and lp == 0 and k == 0:
        return False
    if r == 1 and lp <= 0 and loss == 0:
        return False
    if d > 0 and b == 0 and x == 0:
        return False
    if a == 0 and lp % 2 == 1:
        return False
    return not (a == 0 and loss == 0 and r == 2 and lp <= 1)


def survivors(delta, losses=(0, 1, 2, 3)):
    return sorted(set(r for r in rows(delta, losses=losses) if alive5(r)))


def scalar_kind(row):
    """What the scalar of a row is (J2 and sec 4 of the seventh-pole leaf)."""
    r, _b, _a, lp, _k, loss, _x, _d, _e = row
    if r == 1 and lp == 0:
        return "zero" if loss == 1 else "unknown"
    if r == 1 and lp == 2 and loss == 0:
        return "fixed"
    return "unknown"


ROWS9 = survivors(9)
FIXED9 = [r for r in ROWS9 if scalar_kind(r) == "fixed"]
# The fixed rows at Delta = 9 are exactly F1 (leading row, x = 1), F2 and F3 (b = 1).
assert FIXED9 == [
    (1, 0, 0, 2, 0, 0, 1, 0, 0),  # F1: Dbar with one more f B bracket (the leading row)
    (1, 1, 0, 2, 0, 0, 0, 0, 0),  # F2: Dbar with one mean quadrupole, jet degree 0
    (1, 1, 0, 2, 1, 0, 0, 0, 0),  # F3: the same with jet degree 1
]
assert [r for r in ROWS9 if scalar_kind(r) == "zero"] == [
    (1, 1, 0, 0, 0, 1, 0, 1, 0),
    (1, 1, 0, 0, 1, 1, 0, 1, 0),
]


@theorem
def the_fixed_part_at_delta_nine_is_f1_f2_f3():
    """The entire fixed valuation -j part at order N(j+1) is F1 (the Dbar part of the
    leading row, whose p-part is L_sigma), F2 (dies mod p by an uncounted factor sigma p)
    and F3 (a time convolution, meromorphic at u0). Only F1 branches at u0. The enumeration
    is the program's; the vanishing of F2 and the convolution form of F3 are hand steps
    (the parent leaf's k_zero_row_dies and sec 4)."""
    return (
        len(FIXED9) == 3
        and FIXED9[0] == (1, 0, 0, 2, 0, 0, 1, 0, 0)
        and FIXED9[1] == (1, 1, 0, 2, 0, 0, 0, 0, 0)
        and FIXED9[2] == (1, 1, 0, 2, 1, 0, 0, 0, 0)
    )


# ---- 6. the second-digit linear system and the a > 0 case ----------------------------------


@theorem
def second_digit_system_lifts_over_all_n():
    """R5 and markdown sec 7: the first-digit equations at index n are linear in the
    n-independent unknowns C_+, C_- and the fixed row scalars; consistent at infinitely many
    primes, hence over K, and a decreasing chain of affine solution sets in finite dimension
    stabilises, so one solution serves every n. Subtracting it makes the carry of the leading
    equations zero; the second-digit equation is then linear in the n-independent second
    digits, with coefficients the reductions of fixed elements of K. The Bell recursion of
    sec 2 gives every coefficient. Hand join; no program checks it."""
    return sorry(
        "the lift over all n: finite-dimensional linear algebra plus the descending chain of "
        "affine solution sets, using R5 (note 129 sec 5) and the n-independence of the "
        "unknowns. Hand join, not checked here."
    )


@theorem
def positive_taylor_degree_is_open():
    """For a > 0 (note 129 sec 7) the rows carry R/G_sigma, 1/G_sigma, R^2/G_sigma^2. A time
    convolution of a function with a simple pole at u0 contributes log(u - u0), whose
    coefficient is the residue times an unknown row scalar. So at a > 0 the monodromy module
    at u0 contains unknown-coefficient logarithms and the fixed L_sigma is no longer
    isolated. This case is not decided here."""
    return sorry(
        "a > 0: the 1/G_sigma rows of note 129 sec 7 branch at u0 with unknown-coefficient "
        "logarithms; whether they cancel the fixed L_sigma is not decided. Open."
    )


# ---- 7. the obstruction at a = 0 -----------------------------------------------------------


@theorem
def order_nine_obstruction_at_a_zero():
    """At a = 0, on any launch with alpha != gamma, A != 0, C != 0 and nl != 0 (so on all of
    U_b with 0 < n^2 < 1/2): the second p-adic digit of the order N(j+1) equation carries the
    fixed logarithm L_+ with nonzero monodromy at a zero u0 of G, and no other valuation -j
    term branches there. So J = 0 fails at order N(j+1): an obstruction at Delta = 9, below
    order ten. Rests on R1 to R5 (read), H1, H2 (hand) and the a = 0 restriction."""
    return (
        m_p_over_p_vanishes_under_J_zero()
        and bell_identity_for_every_m()
        and fixed_part_generating_function_is_log_times_h()
        and monodromy_coefficient_is_fixed_and_nonzero()
        and the_fixed_part_at_delta_nine_is_f1_f2_f3()
        and second_digit_system_lifts_over_all_n()
    )


# Prints:
#
#     Delta = 9 rows: 10, fixed: 3, zero: 2
#     M_p/p at p=5: nonzero; at p=1093,3511: zero
#
@main
def report():
    kinds = {}
    for r in ROWS9:
        kinds[scalar_kind(r)] = kinds.get(scalar_kind(r), 0) + 1
    fixed, zeroed = kinds.get("fixed", 0), kinds.get("zero", 0)
    print(f"Delta = 9 rows: {len(ROWS9)}, fixed: {fixed}, zero: {zeroed}")
    print("M_p/p at p=5: nonzero; at p=1093,3511: zero")
