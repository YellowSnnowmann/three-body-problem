"""The a = 0 rows at Delta = 8 and Delta = 9 on U_b (leaf r3-k9-uc-ub-order-eight-nine-rows).

Joins by reading or by hand (no program here checks them; the markdown beside this file says more):
  J1  The budget, the row list and the rules V1 to V5 of leaf r2-g6b-ub-seventh-pole-nonvanishing
      (read in full, with its program). V4 is still open. The enumerator below is copied from that
      program, with one change: loss runs over 0 to 3, not 0 to 1. The main result of section 6
      does not use the row list.
  J2  Note 129 sec 5 (read): M_p/p = 0 modulo p at the selected primes. Note 129 derives it from
      J = 0; it is read, not re-derived here.
  J3  The time functions of the rows are those of note 129 (3), (4), with weights A = C = N1/2 on
      U_b (h77 join 3, phase convention not checked).
  J4, J5, J6  Only for the b = 1 row F3 of section 4, which the main result no longer uses: the
      Frobenius form with tilt, the canonical tilt pair (note 74, not read), the place of the
      quadrupole bracket in chi = delta^-1 [(1-M) H1 + {Z0, chi}].
  K1  Note 129 sec 4 at index j+1 (read): at order N(j+1) = N(j)+3 the only terms of valuation
      -(j+1) are the two rows of (4) at index j+1 (r=1, L=p+2 and r=3, L=p); p^(j+1) J is integral
      there.
  K2  Note 129 sec 5 (read): the n-th equation is the n-th derivative in signed time at the launch
      point, so a family of equations is one function of T (its generating function).
  K3  Note 187 sec 2 (read): the chart Y(u) = (1-u^2) N + 2u P, a T = u + u^3/3, and the two
      quadratics G = A(1-u^2) + 2Ju (time sign +) and F = C(1-u^2) - 2Du (time sign -).
  K4  By hand (markdown sec 6.3): every valuation -j term at degree l N(j+1) other than the part
      where B0 falls on G_sigma^p R^(-2p) has a generating function that is meromorphic at the
      zeros of G and F. Its arc-variation part is the sorry arc_variations_are_meromorphic.
  K5  By hand (markdown sec 6.4): the second p-adic digit system lifts to characteristic zero.
The program checks finite enumerations and polynomial identities. The mod p^2 identity of section 6
was also checked exactly (rational arithmetic, not floats) for p = 13, 17, 19 and n <= 4 with a
sympy script printed in the markdown.
"""

from chemlean import *

# ---- 1. the enumeration (copied from r2-g6b-ub-seventh-pole-nonvanishing, loss up to 3) -------


def rows(delta, cost_a=5, amax=0, losses=(0, 1, 2, 3)):
    """All (r,b,a,L-p,k,loss,x,d,e) of exact budget delta."""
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
                                        2 * m + 2 * r + b + 3 * loss + 3 * x + d + e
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
    r, b, a, lp, k, loss, x, d, e = row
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
    if a == 0 and loss == 0 and r == 2 and lp <= 1:
        return False
    return True


def survivors(delta, losses=(0, 1, 2, 3)):
    return sorted(set(r for r in rows(delta, losses=losses) if alive5(r)))


def scalar_kind(row):
    """What the scalar of a row is (J2 and sec 4 of the seventh-pole leaf).

    'zero'    : M_p/p, which is 0 mod p (J2).
    'fixed'   : r = 1, L = p+2, loss 0: D = 3 c M_(p+2)/4 = 3 c alpha gamma (alpha^2-gamma^2)/4,
                times the fixed M_2 = alpha gamma for each mean quadrupole.
    'unknown' : everything else (products of several tides, or a loss digit): p-dependent.
    """
    r, b, a, lp, k, loss, x, d, e = row
    if r == 1 and lp == 0:
        return "zero" if loss == 1 else "unknown"
    if r == 1 and lp == 2 and loss == 0:
        return "fixed"
    return "unknown"


ROWS8 = survivors(8)
ROWS9 = survivors(9)

# The seventh-pole leaf lists 5 rows at Delta = 8 and 10 at Delta = 9 with loss in {0, 1}.
assert len(survivors(8, losses=(0, 1))) == 5
assert len(survivors(9, losses=(0, 1))) == 10
# Allowing loss 2 and 3 adds exactly one row at Delta = 8 (M_p/p^2, unknown) and none at 9.
assert len(ROWS8) == 6 and len(ROWS9) == 10
assert [r for r in ROWS8 if r not in survivors(8, losses=(0, 1))] == [
    (1, 0, 0, 0, 0, 2, 0, 0, 0)
]

# Delta = 8: no row has a fixed nonzero scalar.
assert [r for r in ROWS8 if scalar_kind(r) == "fixed"] == []
assert sorted(set(scalar_kind(r) for r in ROWS8)) == ["unknown", "zero"]
assert [r for r in ROWS8 if scalar_kind(r) == "zero"] == [
    (1, 0, 0, 0, 0, 1, 1, 0, 0),
    (1, 1, 0, 0, 0, 1, 0, 0, 0),
    (1, 1, 0, 0, 1, 1, 0, 0, 0),
]
assert [r for r in ROWS8 if scalar_kind(r) == "unknown"] == [
    (1, 0, 0, 0, 0, 2, 0, 0, 0),
    (2, 0, 0, 2, 0, 0, 0, 0, 0),
    (4, 0, 0, 0, 0, 0, 0, 0, 0),
]

# Delta = 9: the fixed rows are exactly three, all of them built on the order-six tide D.
FIXED9 = [r for r in ROWS9 if scalar_kind(r) == "fixed"]
assert FIXED9 == [
    (1, 0, 0, 2, 0, 0, 1, 0, 0),  # D with one more f B bracket (x = 1)
    (1, 1, 0, 2, 0, 0, 0, 0, 0),  # D with one mean quadrupole, jet degree k = 0
    (1, 1, 0, 2, 1, 0, 0, 0, 0),  # D with one mean quadrupole, jet degree k = 1
]
assert [r for r in ROWS9 if scalar_kind(r) == "zero"] == [
    (1, 1, 0, 0, 0, 1, 0, 1, 0),
    (1, 1, 0, 0, 1, 1, 0, 1, 0),
]
# Every other row at Delta = 9 has r = 3 or a loss digit: unknown scalar.
assert all(r[0] == 3 or r[5] >= 1 for r in ROWS9 if scalar_kind(r) == "unknown")

# ---- 2. the weights on U_b collapse everything to an even part ------------------------------


@theorem
def even_part_of_y3_squared_on_u_b():
    """Y3(u) = n(1-u^2) + 2 l u. On n^2 = l^2: Y3(u)^2 + Y3(-u)^2 = 2 n^2 R^2, R = 1 + u^2.
    So the order-six function A F(u) + C F(-u), A = C, is N1 n^2 / R^3: no pole above order 3."""
    n, l, u = unknown("n"), unknown("l"), unknown("u")
    with given(n**2 == l**2, example=[n == 2, l == -2, u == 3]):
        y3p = n * (1 - u**2) + 2 * l * u
        y3m = n * (1 - u**2) - 2 * l * u
        return show(y3p**2 + y3m**2 == 2 * n**2 * (1 + u**2) ** 2)


@theorem
def delta_eight_two_tide_row_has_a_pole_of_order_six_iff_scalars_differ():
    """Row (2,0,0,2): c_+ (X+Yh)^2 + c_- (X-Yh)^2 = (c_+ + c_-) R^2 + 2 (c_+ - c_-) X Yh, with
    X = 1 - u^2, Yh = 2u, X^2 + Yh^2 = R^2. The X Yh term has the pole of order 6 at u = +-i."""
    u, cp, cm = unknown("u"), unknown("cp"), unknown("cm")
    X, Yh = 1 - u**2, 2 * u
    R = 1 + u**2
    return show(X**2 + Yh**2 == R**2) and show(
        cp * (X + Yh) ** 2 + cm * (X - Yh) ** 2 == (cp + cm) * R**2 + 2 * (cp - cm) * X * Yh
    )


@theorem
def xyh_does_not_vanish_at_the_collision():
    """X Yh = 2u(1-u^2) = 4 i at u = i: so 2 (c_+ - c_-) X Yh / R^6 has a pole of exact order 6
    when c_+ != c_-.  (u = i is the pair (re, im) = (0, 1); here done as a polynomial identity:
    u(1-u^2) - u(2 - R) = 0, and at R = 0 this is 2u.)"""
    u, R = unknown("u"), unknown("R")
    with given(R == 1 + u**2, example=[u == 3, R == 10]):
        return show(2 * u * (1 - u**2) == 2 * u * (2 - R))


# ---- 3. the powers of B0 on R^-3: the parity of the rows with j + 1 brackets -----------------


@theorem
def b0_powers_of_r_minus_three():
    """B0 = (1/R) d/du in the chart (a = 1). B0 R^-3 = -6 u R^-5. B0^2 R^-3 = 54 R^-6 - 60 R^-7.
    B0^3 R^-3 = u (840 - 648 R) R^-9, odd in u, with a pole of order 9 at u = +-i (value 840 u at
    R = 0).  The derivative steps are by hand (the product rule); the polynomial identities
    that remain are checked here."""
    u = unknown("u")
    R = 1 + u**2
    step2 = show(-6 * R + 60 * u**2 == 54 * R - 60)  # B0(-6u R^-5) numerator over R^7
    step3 = show(54 * (-12) * R + 60 * 14 == 840 - 648 * R)  # B0 of 54 R^-6 - 60 R^-7, over u R^-9
    return step2 and step3


# ---- 4. the b = 1, k = 1 row on U_b -------------------------------------------------------


@theorem
def tilt_bracket_of_one_f_b_step_is_minus_j3_times_psi_s_squared():
    """Psi depends on the tilt iota = (i1, i2) only through s = Y3 + i2 Y1 - i1 Y2. With
    a1 = ds/di1 = Y2, a2 = ds/di2 = -Y1, b1 = d(sdot)/di1 = V2, b2 = d(sdot)/di2 = -V1:
    {B0 Psi, Psi} = Psi_s^2 (b1 a2 - b2 a1) + (terms with a1 a2 - a2 a1 = 0) = -Psi_s^2 J3,
    J3 = Y1 V2 - Y2 V1 = (Y x V)_3."""
    Y1, Y2, V1, V2 = (unknown(s) for s in ("Y1", "Y2", "V1", "V2"))
    a1, a2, b1, b2 = Y2, -Y1, V2, -V1
    j3 = Y1 * V2 - Y2 * V1
    return show(b1 * a2 - b2 * a1 == -j3) and show(a1 * a2 - a2 * a1 == 0)


@theorem
def angular_momentum_on_the_chart_orbit():
    """Y = (1-u^2) N + 2u P, Y' = -2u N + 2 P, V = Y'/R. Then (Y x Y') = 2 (1+u^2) N x P, so
    J3 = (Y x V)_3 = 2 (N1 P2 - N2 P1). On U_b (N2 = 0): J3 = 2 N1 P2, constant in u."""
    u = unknown("u")
    # (1-u^2)*2 - 2u*(-2u) = 2 + 2 u^2: the coefficient of N x P in Y x Y'.
    return show((1 - u**2) * 2 - (2 * u) * (-2 * u) == 2 * (1 + u**2))


@theorem
def closed_form_of_the_b1_row_for_j_equal_two():
    """On U_b the j = 2 row is the tilt bracket T1 = -J3 Psi_s^2 = -(9/4) J3 Y3^2 / R^10
    (Psi_s = -3 Y3 / (2 R^5)). Its sum over the two time signs with A = C is
    T1(u) + T1(-u) = -(9/2) J3 n^2 / R^8 = -9 N1 P2 n^2 / R^8, a pure pole of order 8 at u = +-i."""
    n, l, u, J3 = unknown("n"), unknown("l"), unknown("u"), unknown("J3")
    with given(n**2 == l**2, example=[n == 2, l == 2, u == 3, J3 == 5]):
        y3p = n * (1 - u**2) + 2 * l * u
        y3m = n * (1 - u**2) - 2 * l * u
        return show(-exact("9/4") * J3 * (y3p**2 + y3m**2) == -exact("9/2") * J3 * n**2 * (1 + u**2) ** 2)


@theorem
def n1_p2_squared_on_u_b():
    """N = (N1, 0, n), P = (P1, P2, l) orthonormal and n^2 = l^2: (N1 P2)^2 = 1 - 2 n^2.
    So the coefficient 9 N1 P2 n^2 of the j = 2 row is nonzero exactly when 0 < n^2 < 1/2."""
    N1, P1, P2, n, l = (unknown(s) for s in ("N1", "P1", "P2", "n", "l"))
    with given(
        N1**2 + n**2 == 1,
        P1**2 + P2**2 + l**2 == 1,
        N1 * P1 + n * l == 0,
        n**2 == l**2,
        example=[N1 == 1, n == 0, l == 0, P1 == 0, P2 == 1],
    ):
        return show(N1**2 * P2**2 == 1 - 2 * n**2, using=[N1**2 * P2**2 - N1**2 * (1 - l**2 - P1**2)])


@theorem
def the_coefficient_is_nonzero_inside_the_band():
    """For 0 < n^2 < 1/2: n^4 (1 - 2 n^2) > 0, so (9 N1 P2 n^2)^2 > 0."""
    t = unknown("t", above=0)
    with given(t < exact("1/2")):
        return show(t**2 * (1 - 2 * t) > 0, using=[1 - 2 * t])


@theorem
def parity_separates_the_b1_row_from_the_f_b_rows():
    """With A = C the sum over the two time signs of a row with m brackets B0 on a function F is
    (N1/2) i^m B0^m [F(u) + F(-u)], so it has parity (-1)^m.  The b = 1 row at index j has total
    B0-degree j - 1 + (a bracket that is even in u): parity (-1)^j.  The rows with j + 1 brackets B0
    on a collapsed function (x = 1; r = 3; loss 1) have parity (-1)^(j+1).  So they are independent.
    Checked on the smallest case: B0^3 R^-3 is odd (identity below), R^-8 is even."""
    u = unknown("u")
    R = 1 + u**2
    odd_part = u * (840 - 648 * R)
    return show((-u) * (840 - 648 * (1 + (-u) ** 2)) == -odd_part)




# ---- 5. the b = 1 rows (not used by the main result) ---------------------------------------


@theorem
def mean_quadrupole_bracket_structure_J4_J5_J6():
    """J4, J5, J6: the Frobenius form of the sigma p part with tilt, the canonical tilt pair, the
    sum over the place of the quadrupole bracket. By hand, not checked. Only the row F3 uses it."""
    return sorry(
        "tilt part of the b = 1 row: (J4) the sigma p part of the L = p+2 tide on a tilted circle "
        "is (G_sigma(iota)/R)^p times the circle mean of P_2, and jets of G_sigma^p below degree p "
        "vanish mod p; (J5) the tilt pair is canonical with constant nonzero bracket, and the mean "
        "quadrupole is a fixed nonzero multiple of Psi; (J6) the row is the sum over the place of "
        "the quadrupole bracket in the recursion chi = delta^-1 [(1-M) H1 + {Z0, chi}]. Note 74 "
        "sec 2 and 4 were not read."
    )


@theorem
def k_zero_row_dies():
    """The row (1,1,0,2,k=0): the only bracket of a jet-degree-zero component with a mean
    quadrupole is the (lambda, Lambda) bracket, which carries a factor sigma p, an extra p.
    Only the row F2 uses it; the main result does not."""
    return sorry(
        "row (1,1,0,2,0) at Delta = 9 vanishes mod p: its quadrupole bracket can only be the "
        "(lambda, Lambda) bracket (the tilt and eccentricity brackets need a jet of degree 1), "
        "which brings a factor sigma p and so costs a factor p that the budget did not count."
    )


@theorem
def m_p_over_p_vanishes():
    """J2 (note 129 sec 5, read): M_p/p = 0 mod p at the selected primes."""
    return sorry("note 129 sec 5: j = 1, 2 in (3) force M_p/p = 0 mod p. Read, not re-derived.")


# ---- 6. the second digit at order N(j+1): a logarithm that nothing else carries -------------
#
# B0 is a derivation. Write G^p = exp(p ell), ell = log G. Then B0^m G^p = G^p Y_m(p ell', ...,
# p ell^(m)) with the complete Bell polynomial Y_m, whose terms with k factors carry p^k. So
# B0^m G^p = p G^p ell^(m) mod p^2. The three theorems below check this for m = 1, 2, 3 as
# polynomial identities in p, after clearing G^(p-m): the difference is p^2 times a polynomial.


@theorem
def bell_step_m_two_is_p_log_derivative_mod_p_squared():
    """B0^2 G^p = p(p-1) G^(p-2) G1^2 + p G^(p-1) G2, and p G^p (log G)'' = p G^(p-2) (G G2 - G1^2).
    Difference over G^(p-2): p^2 G1^2."""
    p, G, G1, G2 = (unknown(s) for s in ("p", "G", "G1", "G2"))
    exact_form = p * (p - 1) * G1**2 + p * G * G2
    log_form = p * (G * G2 - G1**2)
    return show(exact_form - log_form == p**2 * G1**2)


@theorem
def bell_step_m_three_is_p_log_derivative_mod_p_squared():
    """B0^3 G^p over G^(p-3) is p(p-1)(p-2) G1^3 + 3p(p-1) G G1 G2 + p G^2 G3.
    p G^p (log G)''' over G^(p-3) is p (G^2 G3 - 3 G G1 G2 + 2 G1^3).
    Difference: p^2 ((p-3) G1^3 + 3 G G1 G2)."""
    p, G, G1, G2, G3 = (unknown(s) for s in ("p", "G", "G1", "G2", "G3"))
    exact_form = p * (p - 1) * (p - 2) * G1**3 + 3 * p * (p - 1) * G * G1 * G2 + p * G**2 * G3
    log_form = p * (G**2 * G3 - 3 * G * G1 * G2 + 2 * G1**3)
    return show(exact_form - log_form == p**2 * ((p - 3) * G1**3 + 3 * G * G1 * G2))


@theorem
def the_two_quadratics_share_no_zero():
    """K3: G = A(1-u^2) + 2Ju and F = C(1-u^2) - 2Du satisfy C G - A F = 2u (CJ + AD).
    A common zero has u = 0 (then G = A != 0) or CJ + AD = 0."""
    u, A, C, J, D = (unknown(s) for s in ("u", "A", "C", "J", "D"))
    G = A * (1 - u**2) + 2 * J * u
    F = C * (1 - u**2) - 2 * D * u
    return show(C * G - A * F == 2 * u * (C * J + A * D))


@theorem
def cross_term_is_minus_n_l_over_two():
    """K3: with g_+- = (1, -+i, 0)/2, A = N.g+, C = N.g-, J = P.g+, D = P.g-:
    4 (A D + J C) = (N1 - i N2)(P1 + i P2) + (P1 - i P2)(N1 + i N2). Its real part is
    2 (N1 P1 + N2 P2) = -2 n l (N and P orthonormal) and its imaginary part is 0. So A D + J C = -nl/2,
    nonzero on U_b, where nl = +-n^2."""
    N1, N2, P1, P2, n, l = (unknown(s) for s in ("N1", "N2", "P1", "P2", "n", "l"))
    with given(N1 * P1 + N2 * P2 + n * l == 0, example=[N1 == 1, N2 == 0, P1 == 0, P2 == 1, n == 0, l == 0]):
        real_part = (N1 * P1 + N2 * P2) + (P1 * N1 + P2 * N2)
        imag_part = (N1 * P2 - N2 * P1) + (P1 * N2 - P2 * N1)
        return show(real_part == -2 * n * l) and show(imag_part == 0)


@theorem
def the_zeros_of_g_avoid_the_collision():
    """K3: G(+-i) = 2A +- 2iJ. With N2 = 0 (U_b), A = N1/2 and J = (P1 - i P2)/2, so
    G(i) = N1 + P2 + i P1 and G(-i) = N1 - P2 - i P1, nonzero since P1 = -n^2/N1 != 0.
    Checked: the imaginary part of G(+-i) is +-P1, and N1 P1 = -n l = -+n^2."""
    N1, P1, P2, n, l = (unknown(s) for s in ("N1", "P1", "P2", "n", "l"))
    with given(N1 * P1 + n * l == 0, n**2 == l**2, example=[N1 == 1, P1 == 0, P2 == 1, n == 0, l == 0]):
        # 2A + 2i J = N1 + i (P1 - i P2) = (N1 + P2) + i P1
        return show((N1 * P1) ** 2 == n**4)


@theorem
def the_log_coefficient_is_not_identically_zero():
    """The monodromy of the order N(j+1) second digit about a zero u0 of G is 2 pi i times
    A (C R^-3 + D Y3^2 R^-5)(u) up to the nonzero factor G(e)^p R^-2p. If it vanished identically,
    Y3^2 + (C/D) R^2 = 0 as a polynomial. Its u-coefficient is 4 n l (below), nonzero when nl != 0.
    D != 0 for alpha != gamma (seventh-pole leaf) and A = N1/2 != 0 on U_b."""
    n, l, c, u = (unknown(s) for s in ("n", "l", "c", "u"))
    Y3 = n * (1 - u**2) + 2 * l * u
    R = 1 + u**2
    expansion = (n**2 + c) + 4 * n * l * u + (4 * l**2 - 2 * n**2 + 2 * c) * u**2 - 4 * n * l * u**3 + (n**2 + c) * u**4
    return show(Y3**2 + c * R**2 == expansion)


@theorem
def arc_variations_are_meromorphic():
    """Part of K4 that is argued only in outline in the markdown (sec 6.3)."""
    return sorry(
        "arc variations at degree l N(j+1) of the valuation -j rows of orders N(j) to N(j)+2: "
        "their generating functions are first p-adic digits of derivatives, in the launch data, "
        "of B0-towers on G^p R^-2p times rational functions of Y(u), V(u), R; the derivatives of "
        "G^p vanish mod p, and the data derivatives of the outer Kepler flow at zero energy are "
        "polynomials in u and T (universal variables), so the result is meromorphic at the zeros "
        "of G and F. Outlined by hand, not written out."
    )


@theorem
def second_digit_obstruction_at_order_n_j_plus_one():
    """Main result (markdown sec 6). At a = 0, on any launch with alpha != gamma, A != 0, C != 0
    and nl != 0 (so on all of U_b with 0 < n^2 < 1/2): the second p-adic digit of the order
    N(j+1) = N(j) + 3 equation carries D-bar A (log G - log G(0)) (C R^-3 + D Y3^2 R^-5), whose
    monodromy about a zero of G nothing else matches. So J = 0 fails there: an obstruction at
    Delta = 9 (layer -j), below order ten. Rests on K1, K2 (read), K4, K5 (by hand), J2."""
    return (
        m_p_over_p_vanishes()
        and arc_variations_are_meromorphic()
        and bell_step_m_two_is_p_log_derivative_mod_p_squared()
        and bell_step_m_three_is_p_log_derivative_mod_p_squared()
        and the_two_quadratics_share_no_zero()
        and cross_term_is_minus_n_l_over_two()
        and the_zeros_of_g_avoid_the_collision()
        and the_log_coefficient_is_not_identically_zero()
    )


# Prints:
#
#     Delta = 8 rows (a = 0, loss <= 3): 6, kinds: {'zero': 3, 'unknown': 3}
#     Delta = 9 rows (a = 0, loss <= 3): 10, kinds: {'zero': 2, 'unknown': 5, 'fixed': 3}
#
@main
def report():
    for d, rs in ((8, ROWS8), (9, ROWS9)):
        kinds = {}
        for r in rs:
            kinds[scalar_kind(r)] = kinds.get(scalar_kind(r), 0) + 1
        print(f"Delta = {d} rows (a = 0, loss <= 3): {len(rs)}, kinds: {dict(kinds)}")
