"""The order-ten single-tide row on U_b (leaf r3-k9-uc-ub-order-ten-row-J5), third pass.

Joins by reading (no program here checks them; the markdown beside this file lists them with sources):
  J1  Note 129 sec 2 to 4 (read): the budget (2), the Neumann series chi = delta^-1 [(1-M) H1 + {Z0, chi}],
      that each bracket with f B acts by -B0 and each exceptional division is by sigma i p, the ideal
      rule of sec 3, and the weight-saturation shapes of sec 4 and sec 7.
  J2  Note 187 sec 2 and 4 (read): the chart Y(u) = (1-u^2) N + 2u P, R = 1+u^2, Y3 = n(1-u^2) + 2 l u,
      a T = u + u^3/3, and the weights A = (N1 - i N2)/2, C = (N1 + i N2)/2 (phase convention unchecked).
  J3  The tide of multipole L is -c M_L |q|^L P_L(Y.q/(|q| R)) / R^(L+1) up to a factor common to all L.
      Checked only against D = 3 c M_(p+2)/4 of note 129 (theorem below); not re-derived from note 74.
  J4  The inner Poisson structure at the reference circle (hand, markdown sec 5): the inner slow
      variables are Lambda, lambda, the eccentricity vector and the plane normal n; the only pairs with
      a nonzero bracket there are (Lambda, lambda), (e, e), (n, n) and (n, lambda).
  J5  A remaining tide of multipole l costs 2l + 2 in the budget (2), as the quadrupole costs 6 there.
      This is my reading of the order count of 129 sec 2; 129 itself only needs l = 2.
What the program checks: finite congruences, polynomial identities (one by interpolation on a grid),
finite enumerations of rows, and one exact Laurent computation over Q(i, sqrt 7). No float run.
"""

from fractions import Fraction as Frac

from chemlean import *

Frac = __import__("fractions").Fraction

# ---- 1. Legendre mod p, Lucas for P_(p+4), the Frobenius step (finite checks, evidence) ----


def legendre_mod(n, p):
    """P_n modulo p as {degree: coefficient}, from 2^n P_n = sum (-1)^k C(n,k) C(2n-2k,n) x^(n-2k)."""
    from math import comb

    inv = pow(2, -n, p)
    out = {}
    for k in range(n // 2 + 1):
        v = ((-1) ** k * comb(n, k) * comb(2 * n - 2 * k, n) * inv) % p
        if v:
            out[n - 2 * k] = v
    return out


SMALL_PRIMES = (11, 13, 17, 19, 23)


@theorem
def lucas_p_plus_four_small_primes():
    """P_(p+4) = X^p P_4 modulo p, for every prime 11 <= p <= 23 (finite check). The proof for all
    p is by hand in the markdown (generating function), so this is only a test of it."""
    return show(
        all(
            legendre_mod(p + 4, p) == {d + p: v for d, v in legendre_mod(4, p).items()}
            for p in SMALL_PRIMES
        )
    )


def padd(f, g, p):
    h = dict(f)
    for k, v in g.items():
        h[k] = (h.get(k, 0) + v) % p
    return {k: v for k, v in h.items() if v}


def pmul(f, g, p):
    h = {}
    for (a1, b1, c1), v1 in f.items():
        for (a2, b2, c2), v2 in g.items():
            k = (a1 + a2, b1 + b2, c1 + c2)
            h[k] = (h.get(k, 0) + v1 * v2) % p
    return {k: v for k, v in h.items() if v}


def frobenius_step_holds(p):
    """Over F_p, in Laurent polynomials in z with coefficients in F_p[g1, g2] (keys (z, g1, g2)):
    the z^p coefficient of X^p P_4(X), X = g1 z + g2/z, equals g1^p (9 - 90 c2 + 105 c2^2)/64 with
    c2 = 1 - 4 g1 g2 (that is Y3^2/R^2 when R = 1, g1 g2 = (R^2 - Y3^2)/4)."""
    X = {(1, 1, 0): 1, (-1, 0, 1): 1}
    one = {(0, 0, 0): 1}
    pw = {0: one}
    for k in range(1, p + 1):
        pw[k] = pmul(pw[k - 1], X, p)
    inv8, inv64 = pow(8, -1, p), pow(64, -1, p)
    p4 = {}
    for coef, k in ((35, 4), (-30, 2), (3, 0)):
        p4 = padd(p4, {kk: (v * coef * inv8) % p for kk, v in pw[k].items()}, p)
    prod = pmul(pw[p], p4, p)
    got = {(b, c): v for (a, b, c), v in prod.items() if a == p}
    q = {(1, 1): 1}  # g1 g2
    c2 = padd({(0, 0): 1}, {k: (-4 * v) % p for k, v in q.items()}, p)
    c2sq = {}
    for k1, v1 in c2.items():
        for k2, v2 in c2.items():
            k = (k1[0] + k2[0], k1[1] + k2[1])
            c2sq[k] = (c2sq.get(k, 0) + v1 * v2) % p
    t = {}
    for coef, f in ((9, {(0, 0): 1}), (-90, c2), (105, c2sq)):
        for k, v in f.items():
            t[k] = (t.get(k, 0) + coef * v * inv64) % p
    want = {(k[0] + p, k[1]): v for k, v in t.items() if v}
    return got == {k: v for k, v in want.items() if v}


@theorem
def frobenius_step_and_circle_mean_small_primes():
    """The sigma = +1 part of the frequency-p component of X^p P_4(X) mod p is
    g1^p (9 - 90 Y3^2/R^2 + 105 Y3^4/R^4)/64, for p = 11, 13, 17 (finite check of the hand step)."""
    return show(all(frobenius_step_holds(p) for p in (11, 13, 17)))


# ---- 2. the mean of P_4 over a circle, the mass moment, the excluded primes ---------------


@theorem
def mean_of_p4_over_the_circle():
    """With X = g1 z + g2/z on |z| = 1 and q = g1 g2 = (1 - c^2)/4 (c = Y3/R, R = 1): the mean of X^2 is
    2q, the mean of X^4 is 6 q^2 (constant terms of the binomial expansions), and the mean of
    P_4(X) = (35 X^4 - 30 X^2 + 3)/8 is (9 - 90 c^2 + 105 c^4)/64."""
    c = unknown("c")
    q = (1 - c**2) / 4
    mean4 = (35 * (6 * q**2) - 30 * (2 * q) + 3) / 8
    return show(mean4 == (9 - 90 * c**2 + 105 * c**4) / 64)


@theorem
def circle_moments_by_binomial_constant_term():
    """The constant term of (g1 z + g2/z)^k is C(k,k/2) (g1 g2)^(k/2) for even k: 2 and 6 for k = 2, 4."""
    from math import comb

    return show(comb(2, 1) == 2) and show(comb(4, 2) == 6)


@theorem
def mean_of_p4_is_p4_of_zero_times_p4_of_c():
    """The addition-theorem form: P_4(0) P_4(c) = (9 - 90 c^2 + 105 c^4)/64, with P_4(0) = 3/8."""
    c = unknown("c")
    p4 = (35 * c**4 - 30 * c**2 + 3) / 8
    return show(exact("3/8") * p4 == (9 - 90 * c**2 + 105 * c**4) / 64)


@theorem
def mass_moment_reduces_to_a_fixed_scalar():
    """Fermat gives x^p = x, so with p odd M_(p+4) = alpha (-gamma)^(p+4) + gamma alpha^(p+4)
    = -alpha gamma^5 + gamma alpha^5 = alpha gamma (alpha^2 - gamma^2)(alpha^2 + gamma^2)."""
    al, ga = unknown("alpha"), unknown("gamma")
    return show(
        -al * ga**5 + ga * al**5 == al * ga * (al**2 - ga**2) * (al**2 + ga**2)
    )


@theorem
def reduced_scalar_in_integers():
    """alpha = a/m, gamma = g/m with a + g = m: alpha gamma (alpha^2 - gamma^2)(alpha^2 + gamma^2)
    = a g (a - g)(a^2 + g^2) / m^5. So it is nonzero modulo p exactly when p does not divide
    m a g (a - g)(a^2 + g^2)."""
    a, g, m = unknown("a"), unknown("g"), unknown("m", above=0)
    with given(
        a + g == m, example=[a == 1, g == 2, m == 3]
    ):
        lhs = (a * g * (a**2 - g**2) * (a**2 + g**2)) / m**6
        return show(lhs == a * g * (a - g) * (a**2 + g**2) / m**5)


def mass_moment_mod_p(a, g, p):
    """M_(p+4) mod p for alpha = a/m, gamma = g/m (m = a + g), computed directly from the definition."""
    m = a + g
    al, ga = Frac(a, m), Frac(g, m)
    val = al * (-ga) ** (p + 4) + ga * al ** (p + 4)
    return (val.numerator * pow(val.denominator, -1, p)) % p


def reduced_formula_mod_p(a, g, p):
    m = a + g
    val = Frac(a * g * (a - g) * (a * a + g * g), m**5)
    return (val.numerator * pow(val.denominator, -1, p)) % p


def primes_below(n):
    return [k for k in range(2, n) if all(k % d for d in range(2, k))]


@theorem
def mass_moment_formula_and_excluded_primes_small_case():
    """alpha = 1/3, gamma = 2/3 (a, g, m = 1, 2, 3): a g (a - g)(a^2 + g^2) = -10 and m = 3. For every
    prime 11 <= p < 200 the direct value of M_(p+4) equals the reduced formula modulo p and is nonzero.
    At the excluded prime p = 5 (which divides a^2 + g^2 = 5) the value is 0 (checked there only to
    show the exclusion is real; p = 5 is also below the cut p >= 11)."""
    a, g = 1, 2
    ps = [p for p in primes_below(200) if p >= 11]
    return (
        show(all(mass_moment_mod_p(a, g, p) == reduced_formula_mod_p(a, g, p) for p in ps))
        and show(all(mass_moment_mod_p(a, g, p) != 0 for p in ps))
        and show(mass_moment_mod_p(a, g, 5) == 0)
        and show(a * g * (a - g) * (a * a + g * g) == -10)
    )


@theorem
def another_mass_pair_has_a_second_excluded_prime():
    """alpha = 2/5, gamma = 3/5 (a, g, m = 2, 3, 5): a^2 + g^2 = 13, so p = 13 is excluded and
    M_(p+4) = 0 mod 13 there, while it is nonzero at the other primes 11 <= p < 200 with p != 13."""
    a, g = 2, 3
    ps = [p for p in primes_below(200) if p >= 11 and p not in (13, 5)]
    return (
        show(mass_moment_mod_p(a, g, 13) == 0)
        and show(all(mass_moment_mod_p(a, g, p) != 0 for p in ps))
    )


# ---- 3. the pole pair at u = +-i and its value on U_b --------------------------------------


@theorem
def leading_numerator_at_the_collision():
    """F10 = [9 R^4 - 90 Y3^2 R^2 + 105 Y3^4] / (64 R^9). With R = 0 and Y3(u) = 2 w at u = +i,
    Y3(-u) = 2 wbar there, the R^-9 coefficient of A F10(u) + C F10(-u) is (105/64)(16 A w^4 +
    16 C wbar^4) = (105/4)(A w^4 + C wbar^4). Here shown as: 105 * 16 / 64 = 105 / 4."""
    return show(exact("105") * 16 / 64 == exact("105/4"))


@theorem
def pole_pair_real_form():
    """With w = n + i l, A = (N1 - i N2)/2, C = (N1 + i N2)/2 (J2):
    A w^4 + C wbar^4 = N1 Re w^4 + N2 Im w^4 and A wbar^4 + C w^4 = N1 Re w^4 - N2 Im w^4."""
    N1, N2, n, l = (unknown(s) for s in ("N1", "N2", "n", "l"))

    def mul(z1, z2):
        return (z1[0] * z2[0] - z1[1] * z2[1], z1[0] * z2[1] + z1[1] * z2[0])

    def add(z1, z2):
        return (z1[0] + z2[0], z1[1] + z2[1])

    def fourth(z):
        z2 = mul(z, z)
        return mul(z2, z2)

    A, C = (N1 / 2, -N2 / 2), (N1 / 2, N2 / 2)
    w, wb = (n, l), (n, -l)
    re4 = n**4 - 6 * n**2 * l**2 + l**4
    im4 = 4 * n**3 * l - 4 * n * l**3
    plus = add(mul(A, fourth(w)), mul(C, fourth(wb)))
    minus = add(mul(A, fourth(wb)), mul(C, fourth(w)))
    return (
        show(fourth(w)[0] == re4)
        and show(fourth(w)[1] == im4)
        and show(plus[0] == N1 * re4 + N2 * im4)
        and show(plus[1] == 0)
        and show(minus[0] == N1 * re4 - N2 * im4)
        and show(minus[1] == 0)
    )


@theorem
def pole_pair_on_u_b():
    """On U_b (n^2 = l^2, N2 = 0): Q10+ = Q10- = N1 Re w^4 = -4 n^4 N1."""
    n, l, N1 = unknown("n"), unknown("l"), unknown("N1")
    re4 = n**4 - 6 * n**2 * l**2 + l**4
    with given(n**2 == l**2, example=[n == 1, l == 1, N1 == 1]):
        return show(N1 * re4 == -4 * n**4 * N1)


@theorem
def row_coefficient_on_u_b_is_a_fixed_nonzero_scalar_times_n4_N1():
    """The R^-9 coefficient of the order-ten row on U_b is s10 (105/4) Q10, with s10 = -c M_(p+4)
    (J3), that is 105 c M_(p+4) n^4 N1. With M = alpha gamma (alpha^2-gamma^2)(alpha^2+gamma^2) it is
    zero only if c = 0 or n = 0 or N1 = 0 or M = 0 mod p, or p divides 105 (so p >= 11)."""
    c, M, n, N1 = unknown("c"), unknown("M"), unknown("n"), unknown("N1")
    s10 = -c * M
    return show(s10 * (exact("105/4")) * (-4 * n**4 * N1) == 105 * c * M * n**4 * N1)


@theorem
def n1_and_n_are_nonzero_on_u_b():
    """On U_b: |n l| >= mu with n^2 = l^2 gives n^2 >= mu > 0, and N1^2 = 1 - n^2 >= l^2 = n^2 > 0
    (the chart of J2: N1^2 + N2^2 + n^2 = 1, N2 = 0, and N, P orthonormal give N1^2 >= l^2)."""
    n2, N1sq, mu = unknown("n2"), unknown("N1sq"), unknown("mu", above=0)
    with given(n2 >= mu, N1sq >= n2):
        return show(n2 > 0) and show(N1sq > 0)


# ---- 3b. the row in the series (J5 of the parent leaf): the hand derivation's checkable parts --


@theorem
def the_single_tide_row_sits_at_order_n_plus_four_which_is_n_of_j_plus_one_plus_one():
    """The term r = 1, L = p+4, J0 = j (every f B bracket after an exceptional division) costs
    2L + 2r + 3 J0 = N(j) + 4, with N(j) = 2p + 6 + 3j. The same order is N(j+1) + 1, so at that order
    the terms with j+1 net divisions (Delta 7 relative to j+1) sit one power of p higher (markdown sec 3)."""
    p, j = unknown("p", above=0), unknown("j", above=0)
    cost = 2 * (p + 4) + 2 * 1 + 3 * j
    return show(cost == (2 * p + 6 + 3 * j) + 4) and show(cost == (2 * p + 6 + 3 * (j + 1)) + 1)


@theorem
def the_tide_normalisation_gives_d_of_note_129():
    """J3 checked against (4) of note 129: -c M_(p+2) times the circle mean of P_2, which is
    1/4 - 3 x^2/4 with x = Y3/R, equals C + D x^2 with D = 3 c M_(p+2)/4 and C = -c M_(p+2)/4."""
    c, M, x = unknown("c"), unknown("M"), unknown("x")
    return show(-c * M * (exact("1/4") - 3 * x**2 / 4) == -c * M / 4 + (3 * c * M / 4) * x**2)


@theorem
def the_order_ten_function_in_the_same_normalisation():
    """With the same normalisation the L = p+4 tide gives -c M_(p+4) times P_4(0) P_4(x) (sec 2), that
    is -c M_(p+4) (9 - 90 x^2 + 105 x^4)/64; after the radial factor R^-5 this is F10 of section 4."""
    c, M, x = unknown("c"), unknown("M"), unknown("x")
    p4 = (35 * x**4 - 30 * x**2 + 3) / 8
    return show(-c * M * exact("3/8") * p4 == -c * M * (9 - 90 * x**2 + 105 * x**4) / 64)


def pth_power_is_frozen(p, coeffs):
    """(g0 + g1 T + g2 T^2 + ...)^p over F_p has no terms of degree 1 .. p-1 in T, and constant g0^p."""
    poly = [1]
    for _ in range(p):
        new = [0] * (len(poly) + len(coeffs) - 1)
        for a, va in enumerate(poly):
            for b, vb in enumerate(coeffs):
                new[a + b] = (new[a + b] + va * vb) % p
        poly = new
    return all(v == 0 for v in poly[1:p]) and poly[0] == pow(coeffs[0], p, p)


@theorem
def a_pth_power_is_constant_in_time_below_degree_p():
    """Why B0 'kills' G^p R^-2p: along the flow, (G R^-2)(T)^p = (G R^-2)(0)^p modulo p and T^p
    (Frobenius is a ring map in characteristic p; checked here for p = 5, 7, 11 and two series).
    So every row is, up to T^p, the constant (e.g_sigma)^p times its stripped time function."""
    return show(
        all(
            pth_power_is_frozen(p, cs)
            for p in (5, 7, 11)
            for cs in ([3, 1, 4, 1, 5], [2, 7, 1, 8, 2, 8])
        )
    )


# ---- 4. the rows at Delta = 10 and their pole orders at u = +-i ----------------------------


def rows(delta, cost_a=5, amax=0):
    """All (r,b,a,L-p,k,loss,x,d,e) with budget exactly delta (same enumeration as the parent leaf).
    e is the surcharge of the remaining tides above quadrupoles (2 for one octupole, J5)."""
    out = []
    for r in range(1, delta // 2 + 1):
        for b in range(0, delta + 1):
            for a in range(0, amax + 1):
                for m in range(0, delta + 1):
                    for loss in (0, 1):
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


def alive(row):
    """V1, V3, V4 of the order-seven leaf; V2 is the CORRECTED one: r = 2, L = p, k = 0 dies only
    with loss = 0 (with loss = 1 it is the live row R7c of leaf r2-g6b-order-seven-row).
    V1 (L < p dies at a = 0) needs every remaining tide EVEN in the eccentricity: true for Z2, false
    for the mean octupole Z3. The octupole rows are therefore enumerated apart (octupole_rows)."""
    r, b, a, lp, k, loss, x, d, e = row
    if a == 0 and lp < 0:
        return False
    if r == 2 and lp == 0 and k == 0 and loss == 0:
        return False
    if r == 1 and lp <= 0 and loss == 0:
        return False
    if d > 0 and b == 0 and x == 0:
        return False
    return True


def alive_a0(row):
    """a = 0 rules for rows whose remaining tides are even: V5a (parity), V5b (Legendre drop), and V6:
    k >= 1 dies. V6 is right for these rows, by the reason of markdown sec 5 (an eccentricity jet is
    never differentiated, since Z2 is even in e; a tilt jet is differentiated only by the tilt part of
    a Z2 bracket, which vanishes mod p at L = p and needs Delta <= 9 at L = p+2)."""
    r, b, a, lp, k, loss, x, d, e = row
    if not alive(row):
        return False
    if lp % 2 == 1:
        return False
    if loss == 0 and r == 2 and lp <= 1:
        return False
    if k != 0:
        return False
    return True


def survivors(delta):
    return sorted(set(r for r in rows(delta) if alive_a0(r)))


R7C = (2, 0, 0, 0, 0, 1, 0, 0, 0)
assert survivors(7) == [R7C]
TEN = [
    (1, 0, 0, 4, 0, 0, 0, 0, 0),  # the single tide L = p+4: Q10
    (1, 1, 0, 0, 0, 1, 0, 0, 2),  # L = p, loss 1, the remaining tide an octupole, k = 0: dead
    (1, 1, 0, 2, 0, 0, 0, 1, 0),  # L = p+2, one mean quadrupole, its outer part (b=1, d=1)
    (2, 0, 0, 0, 0, 1, 1, 0, 0),  # R7c with one more f B bracket
    (2, 1, 0, 0, 0, 1, 0, 0, 0),  # R7c with the inner part of a mean quadrupole: dead
    (3, 0, 0, 0, 0, 0, 1, 1, 0),  # three tides L = p, an f B and an outer bracket inside H1
    (3, 0, 0, 2, 0, 0, 0, 0, 0),  # three tides L = p+2
    (3, 1, 0, 0, 0, 0, 0, 1, 0),  # three tides L = p, outer part of a mean quadrupole
    (5, 0, 0, 0, 0, 0, 0, 0, 0),  # five tides L = p
]
assert survivors(10) == TEN


def octupole_rows(delta):
    """a = 0 rows whose one remaining tide is the mean octupole Z3 (surcharge 2, J5). Z3 vanishes on
    e = 0 for every Y, Lambda and plane, so only its eccentricity derivative survives there, and that
    must meet an eccentricity jet of degree k_e = 1 of the initial component. Tuple (r, L-p, loss, x, d).
    Rules: L + 1 = p mod 2 (parity with k_e = 1) and L >= p - 1; r = 1, L = p - 1 needs loss 1
    (P_(p-1) = P_0 mod p, frequency at most 1); r = 2, L = p - 1 keeps loss 0 (split (p-1)/2 twice has
    no Legendre drop); an outer bracket inside H1 needs an f B inside it (d <= x, V4); d <= r - 1.
    Cost by (2): 2r + 3b + 2(L-p) + 3 loss + d + 3x with b = 1, plus the surcharge 2."""
    out = []
    for r in range(1, 6):
        for lp in (-1, 1, 3):
            for loss in (0, 1):
                for x in range(0, 3):
                    for d in range(0, r):
                        if d > x:
                            continue
                        if r == 1 and lp == -1 and loss == 0:
                            continue
                        cost = 2 * r + 3 + 2 + 2 * lp + 3 * loss + d + 3 * x
                        if cost == delta:
                            out.append((r, lp, loss, x, d))
    return sorted(out)


O7 = (2, -1, 0, 0, 0)
assert octupole_rows(4) == [] and octupole_rows(5) == [] and octupole_rows(6) == []
assert octupole_rows(7) == [O7]
assert octupole_rows(8) == [(1, -1, 1, 0, 0)]
assert octupole_rows(9) == [(1, 1, 0, 0, 0), (3, -1, 0, 0, 0)]
OCT10 = [(2, -1, 0, 1, 0), (2, -1, 1, 0, 0)]
assert octupole_rows(10) == OCT10


@theorem
def the_level_above_has_exactly_two_rows():
    """At order N(j)+4 the terms with j+2 net divisions would be Delta 4 rows relative to j+2: there are
    none. Those with j+1 net divisions are the Delta 7 rows relative to j+1: R7c and the octupole row O7
    (two tides of multipole (p-1)/2 each, eccentricity degree one, one mean-octupole bracket). O7 was
    missed by the parent leaf and by leaf r2-g6b-order-seven-row: V1 and V5a assume even remaining tides."""
    return (
        show(survivors(4) == [] and octupole_rows(4) == [])
        and show(survivors(7) == [R7C])
        and show(octupole_rows(7) == [O7])
    )


# The mean octupole is odd in the eccentricity. Kepler ellipse to first order in e: q = (cos E - e, sin E)
# (the sqrt(1-e^2) is 1 + O(e^2)), dM = (1 - e cos E) dE. Y = (A, B, Y3) in the inner frame, A along the
# periapsis. f(q) = |q|^3 R^3 P_3(Y.q/(|q| R)) = (5 (Y.q)^3 - 3 (Y.q) |q|^2 R^2)/2.
# d/de of the mean of f at e = 0 is the mean of [-df/dq1 - f cos E] at e = 0.


def _tmul(a, b):
    c = {}
    for k1, (r1, i1) in a.items():
        for k2, (r2, i2) in b.items():
            k = k1 + k2
            r, i = c.get(k, (Frac(0), Frac(0)))
            c[k] = (r + r1 * r2 - i1 * i2, i + r1 * i2 + i1 * r2)
    return c


def _tadd(*xs):
    c = {}
    for a in xs:
        for k, (r, i) in a.items():
            rr, ii = c.get(k, (Frac(0), Frac(0)))
            c[k] = (rr + r, ii + i)
    return c


def _tsc(s, a):
    return {k: (s * r, s * i) for k, (r, i) in a.items()}


_COS = {1: (Frac(1, 2), Frac(0)), -1: (Frac(1, 2), Frac(0))}
_SIN = {1: (Frac(0), Frac(-1, 2)), -1: (Frac(0), Frac(1, 2))}
_ONE = {0: (Frac(1), Frac(0))}


def octupole_e_derivative_matches(A, B, Y3):
    R2 = A * A + B * B + Y3 * Y3
    X = _tadd(_tsc(A, _COS), _tsc(B, _SIN))
    f = _tsc(Frac(1, 2), _tadd(_tsc(5, _tmul(_tmul(X, X), X)), _tsc(-3 * R2, X)))
    dfdq1 = _tsc(
        Frac(1, 2),
        _tadd(_tsc(15 * A, _tmul(X, X)), _tsc(-3 * A * R2, _ONE), _tsc(-6 * R2, _tmul(X, _COS))),
    )
    d = _tadd(_tsc(-1, dfdq1), _tsc(-1, _tmul(f, _COS)))
    got = d.get(0, (Frac(0), Frac(0)))
    return got == (Frac(15, 16) * A * (5 * Y3 * Y3 - R2), Frac(0))


@theorem
def the_mean_octupole_is_odd_in_the_eccentricity():
    """d/de at e = 0 of the mean of |q|^3 R^3 P_3 over the Kepler ellipse is (15/16) A (5 Y3^2 - R^2),
    A = Y . (periapsis direction). Both sides are polynomials of degree at most 3 in each of A, B, Y3,
    so agreement on the grid {0,1,2,3}^3 proves the identity (interpolation, hand step). It is not zero,
    so Z3 = -c M_3 (this) e / R^7 + O(e^3) breaks the ideal rule that V1 and V5a rest on."""
    grid = range(4)
    return show(
        all(octupole_e_derivative_matches(Frac(a), Frac(b), Frac(y)) for a in grid for b in grid for y in grid)
    ) and show(Frac(15, 16) * 1 * (5 * 1 - 2) != 0)  # value at A = Y3 = 1, B = 0


@theorem
def the_tilt_bracket_of_two_functions_of_y_dot_n_vanishes():
    """J4, tilt part: for f = phi(Y.n), g = psi(Y.n) the bracket on the sphere of normals is
    L.(grad_n f x grad_n g)/|L|^2 with both gradients parallel to the projection of Y, so it is zero:
    (s Y) x (t Y) = 0. After one B0 the function also depends on V.n, and n.(Y x V) need not vanish
    (example), so this kills only tilt rows whose tilt jet is taken before any B0."""
    Y1, Y2, Y3, s, t = (unknown(v) for v in ("Y1", "Y2", "Y3", "s", "t"))
    a, b = [s * Y1, s * Y2, s * Y3], [t * Y1, t * Y2, t * Y3]
    cross = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    Y, V = (1, 0, 0), (0, 1, 0)
    n_dot_y_cross_v = Y[0] * V[1] - Y[1] * V[0]
    return show(cross[0] == 0) and show(cross[1] == 0) and show(cross[2] == 0) and show(n_dot_y_cross_v == 1)


@theorem
def three_tides_with_an_inner_f_b_and_an_outer_bracket_have_shape_r_minus_five():
    """Row (3,0,0,0,0,0,1,1,0). Homogeneity in Y: three tides give -(p+3); the inner B0 lowers the Y-degree
    by one and adds one V; the outer bracket lowers the Y-degree by one and removes that V. So the
    frequency-sigma p part is static of degree -(p+5). By weight saturation (L = p) its numerator is
    G_sigma^p times a power of R^2 (markdown sec 6), so it is c G_sigma^p R^-(2p+5): stripped R^-5."""
    p = unknown("p", above=0)
    return show(-(p + 3) - 1 - 1 == p - (2 * p + 5))


# Pole order at u = +-i (order in R, or in u - i) of each a = 0 row at Delta = 10 relative to j, at the
# level p^j, and how it is obtained (all by hand except the 'v' rows, which are computed in section 5).
BOUND = {
    (1, 0, 0, 4, 0, 0, 0, 0, 0): (9, "exact; fixed scalar -c M_(p+4); sections 1-4"),
    (1, 1, 0, 0, 0, 1, 0, 0, 2): (None, "dead: Z3 and its non-e derivatives vanish on e = 0, and k = 0"),
    (1, 1, 0, 2, 0, 0, 0, 1, 0): (8, "v: exact Laurent at two points (sorry for all points)"),
    (2, 0, 0, 0, 0, 1, 1, 0, 0): (6, "level j+1 reading: next digit d^2/dT^2 R^-2; inner reading <= 6"),
    (2, 1, 0, 0, 0, 1, 0, 0, 0): (None, "dead: inner part at k = 0 is (Lambda, lambda), carries sigma i p"),
    (3, 0, 0, 0, 0, 0, 1, 1, 0): (5, "exact shape R^-5 (weight and homogeneity)"),
    (3, 0, 0, 2, 0, 0, 0, 0, 0): (7, "exact shape (G+G-) R^-7 and R^-5"),
    (3, 1, 0, 0, 0, 0, 0, 1, 0): (6, "v: exact Laurent at two points (sorry for all points)"),
    (5, 0, 0, 0, 0, 0, 0, 0, 0): (5, "exact shape R^-5"),
}
OCT_BOUND = {
    (2, -1, 0, 1, 0): (7, "inner reading: h has pole 2, the octupole integral pole 5; exceptional reading is O7 at level j+1"),
    (2, -1, 1, 0, 0): (7, "next digit of O7: d/dT of (1/G) * integral of W, 5 + 2"),
}


def shape_pole(r, lp, x=0):
    """Pole order of the top shape (G+G-)^m R^-(2m+L-p+r) after the factor G^p R^-2p is removed:
    2m + (L-p) + r, largest at m = (L-p)/2, plus 2 per d/dT."""
    return 2 * (lp // 2) + lp + r + 2 * x


@theorem
def rows_without_brackets_have_exact_shape_bounds():
    """For the rows with b = d = x = 0 the pole order is 2(L-p)+r: 9 for the single tide, 7 for three
    tides at L = p+2, 5 for five tides at L = p. R7c's function d/dT R^-2 has pole 4, its next digit 6."""
    return (
        show(shape_pole(1, 4) == 9)
        and show(shape_pole(3, 2) == 7)
        and show(shape_pole(5, 0) == 5)
        and show(shape_pole(2, 0, 1) == 4)
        and show(shape_pole(2, 0, 2) == 6)
    )


@theorem
def the_octupole_integral_has_pole_five():
    """O7 by Duhamel (markdown sec 7): its time function is (1/G_sigma)(T) times the integral over [0, T] of
    W_sigma = G_sigma (5 Y3^2 - R^2) R^-7 (times its scalar). With dT = R du, the integrand W R du has pole
    6 at u = +-i, so the integral has pole 5; 1/G_sigma is regular and nonzero there (G+ G- = -Y3^2/4)."""
    return show(7 - 1 - 1 == 5) and show(5 + 2 == 7) and show(2 + 5 == 7)


@theorem
def only_the_single_tide_reaches_order_nine():
    """Every other a = 0 row at Delta = 10 (relative to j, level p^j), with the octupole rows added, has a
    pole bound of at most 8. So the R^-9 coefficient of that equation is the single tide's alone, given the
    sorries below (the level j+1 must vanish first, the two 'v' bounds hold at every point, a > 0 rows and
    arc variations add no pole 9)."""
    others = [v[0] for row, v in BOUND.items() if row != TEN[0] and v[0] is not None]
    others += [v[0] for v in OCT_BOUND.values()]
    return (
        show(max(others) <= 8)
        and show(BOUND[TEN[0]][0] == 9)
        and show(sorted(BOUND) == sorted(TEN))
        and show(sorted(OCT_BOUND) == OCT10)
    )


# ---- 5. exact Laurent computation: the first-order variation under the mean quadrupole -----
#
# Parabolic chart (J2) with a = 1, K = 2: Y(u) = (1-u^2) N + 2 u P, d/dT = (1/R) d/du, R = 1 + u^2,
# Y'' = -2 Y / R^3.  Perturb the potential by eps g(Y), g = R^-3 (1/4 - 3 Y3^2 / (4 R^2)) (the mean
# quadrupole, the same function as the L = p+2 tide).  The variation y of the orbit solves
#     y'' + 2 [ y / R^3 - 3 Y (Y.y) / R^5 ] = - grad g(Y).
# We solve it as a formal Laurent series in x = u - i, exactly over Q(i, sqrt 7), and read off the
# singular part of the variation of g, namely grad g . y (and of R^-3, namely -3 R^-5 Y.y).


class Gq:
    __slots__ = ("re", "im")

    def __init__(s, re=0, im=0):
        s.re, s.im = Frac(re), Frac(im)

    def __add__(a, b):
        return Gq(a.re + b.re, a.im + b.im)

    def __sub__(a, b):
        return Gq(a.re - b.re, a.im - b.im)

    def __neg__(a):
        return Gq(-a.re, -a.im)

    def __mul__(a, b):
        return Gq(a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re)

    def inv(a):
        n = a.re * a.re + a.im * a.im
        return Gq(a.re / n, -a.im / n)

    def z(a):
        return a.re == 0 and a.im == 0


class Ex:
    """a + b sqrt(7), a and b Gaussian rationals."""

    __slots__ = ("a", "b")

    def __init__(s, a=None, b=None):
        s.a = a if a is not None else Gq()
        s.b = b if b is not None else Gq()

    def __add__(x, y):
        return Ex(x.a + y.a, x.b + y.b)

    def __sub__(x, y):
        return Ex(x.a - y.a, x.b - y.b)

    def __neg__(x):
        return Ex(-x.a, -x.b)

    def __mul__(x, y):
        return Ex(x.a * y.a + Gq(7) * (x.b * y.b), x.a * y.b + x.b * y.a)

    def inv(x):
        n = (x.a * x.a - Gq(7) * (x.b * x.b)).inv()
        return Ex(x.a * n, -(x.b * n))

    def z(x):
        return x.a.z() and x.b.z()


def ex(re=0, im=0):
    return Ex(Gq(re, im), Gq())


def rat(n, d):
    return Ex(Gq(Frac(n, d)), Gq())


ZERO, ONE, IMAG = ex(), ex(1), ex(0, 1)
SQRT7 = Ex(Gq(), Gq(1))


class Ser:
    """Laurent series in x, known modulo x^top."""

    def __init__(s, c, top):
        s.c = {e: v for e, v in c.items() if e < top and not v.z()}
        s.top = top

    def lo(s):
        return min(s.c) if s.c else s.top

    def __add__(a, b):
        c = dict(a.c)
        for e, v in b.c.items():
            c[e] = c[e] + v if e in c else v
        return Ser(c, min(a.top, b.top))

    def __neg__(a):
        return Ser({e: -v for e, v in a.c.items()}, a.top)

    def __sub__(a, b):
        return a + (-b)

    def __mul__(a, b):
        if isinstance(b, Ex):
            return Ser({e: v * b for e, v in a.c.items()}, a.top)
        t = min(a.top + b.lo(), b.top + a.lo())
        c = {}
        for e1, v1 in a.c.items():
            for e2, v2 in b.c.items():
                e = e1 + e2
                if e < t:
                    c[e] = c[e] + v1 * v2 if e in c else v1 * v2
        return Ser(c, t)

    def deriv(a):
        return Ser({e - 1: v * ex(e) for e, v in a.c.items() if e != 0}, a.top - 1)

    def coef(a, e):
        assert e < a.top, (e, a.top)
        return a.c.get(e, ZERO)


BIG = 60


def poly(c):
    return Ser(c, BIG)


def const(v):
    return poly({0: v})


def ser_pow(a, n):
    r = const(ONE)
    for _ in range(n):
        r = r * a
    return r


def ex_pow(a, n):
    r = ONE
    for _ in range(n):
        r = r * a
    return r


def gauss_jordan(rows_, ncol):
    A = [r[:] for r in rows_]
    piv, r0 = [], 0
    for c in range(ncol + 1):
        p = next((r for r in range(r0, len(A)) if not A[r][c].z()), None)
        if p is None:
            continue
        A[r0], A[p] = A[p], A[r0]
        iv = A[r0][c].inv()
        A[r0] = [v * iv for v in A[r0]]
        for r in range(len(A)):
            if r != r0 and not A[r][c].z():
                f = A[r][c]
                A[r] = [A[r][k] - f * A[r0][k] for k in range(ncol + 1)]
        piv.append(c)
        r0 += 1
    return piv, A


def variation(N, P, mmin=-5, mmax=2, emax=-5):
    """Solve the forced Jacobi equation at the collision u = i + x. Returns a dict with: whether the
    equations at orders <= emax are consistent (a log term first needs order -4), the pole order of y,
    the lowest exponent of any solution of the HOMOGENEOUS truncated system (so a bound for the Jacobi
    fields), and the coefficients of x^-12 .. x^-7 of grad g . y and of -3 R^-5 (Y.y)."""
    xx = poly({1: ONE})
    u = const(IMAG) + xx
    Rr = const(ONE) + u * u
    inv2i = (IMAG * ex(2)).inv()
    m1 = -inv2i
    Rinv = poly({-1 + k: inv2i * ex_pow(m1, k) for k in range(0, BIG - 2)})
    Y = [(const(ONE) - u * u) * N[i] + u * (P[i] * ex(2)) for i in range(3)]
    R3, R5, R7 = ser_pow(Rinv, 3), ser_pow(Rinv, 5), ser_pow(Rinv, 7)
    Y3 = Y[2]

    def dot(A, B):
        r = poly({})
        for i in range(3):
            r = r + A[i] * B[i]
        return r

    e3 = [poly({}), poly({}), const(ONE)]
    G = [
        Y[i] * R5 * rat(-3, 4) + e3[i] * Y3 * R5 * rat(-3, 2) + Y3 * Y3 * Y[i] * R7 * rat(15, 4)
        for i in range(3)
    ]

    def Dop(f):
        return Rinv * f.deriv()

    def op(y):
        Yy = dot(Y, y)
        return [
            Dop(Dop(y[i])) + (y[i] * R3 - Y[i] * Yy * R5 * ex(3)) * ex(2) for i in range(3)
        ]

    unk = [(m, j) for m in range(mmin, mmax + 1) for j in range(3)]
    orders = list(range(-14, emax + 1))
    cols = []
    for m, j in unk:
        y = [poly({}) for _ in range(3)]
        y[j] = poly({m: ONE})
        out = op(y)
        cols.append([out[i].coef(e) for i in range(3) for e in orders])
    rhs = [-G[i].coef(e) for i in range(3) for e in orders]
    nrow, ncol = len(rhs), len(unk)
    rows_ = [[cols[c][r] for c in range(ncol)] + [rhs[r]] for r in range(nrow)]
    piv, A = gauss_jordan(rows_, ncol)
    consistent = ncol not in piv
    sol = {unk[pc]: A[r][ncol] for r, pc in enumerate(piv) if pc < ncol}
    piv0, A0 = gauss_jordan([r[:-1] + [ZERO] for r in rows_], ncol)
    hom_lo = 0
    for f in range(ncol):
        if f in piv0:
            continue
        supp = [unk[f][0]] + [unk[pc][0] for r, pc in enumerate(piv0) if pc < ncol and not A0[r][f].z()]
        hom_lo = min(hom_lo, min(supp))
    y = [poly({}) for _ in range(3)]
    for (m, j), v in sol.items():
        y[j] = y[j] + poly({m: v})
    dg = dot(G, y)
    dR3 = dot(Y, y) * R5 * rat(-3, 1)
    return {
        "consistent": consistent,
        "ypole": -min(m for (m, j), v in sol.items() if not v.z()),
        "hom_lowest": hom_lo,
        "dg": {e: dg.coef(e) for e in range(-12, -6)},
        "dR3": {e: dR3.coef(e) for e in range(-12, -6)},
    }


def is_zero(v):
    return v.z()


# U_b point: n = l = 3/5, N = (4/5, 0, 3/5), P = (-9/20, sqrt7/4, 3/5); generic point: P = (-3/13, 12/13, 4/13).
N_UB = [rat(4, 5), ZERO, rat(3, 5)]
P_UB = [rat(-9, 20), Ex(Gq(), Gq(Frac(1, 4))), rat(3, 5)]
N_GEN = [rat(4, 5), ZERO, rat(3, 5)]
P_GEN = [rat(-3, 13), rat(12, 13), rat(4, 13)]


def dot3(A, B):
    t = ZERO
    for i in range(3):
        t = t + A[i] * B[i]
    return t


@theorem
def the_two_test_points_are_orthonormal_frames():
    """N.N = P.P = 1 and N.P = 0 at both points; the first has n = l = 3/5 and N2 = 0, so it is on U_b."""
    ok = True
    for N, P in ((N_UB, P_UB), (N_GEN, P_GEN)):
        ok = ok and dot3(N, N).a.re == 1 and dot3(P, P).a.re == 1
        ok = ok and dot3(N, P).z() and dot3(N, N).b.z() and dot3(P, P).b.z()
    return show(ok) and show(N_UB[2].a.re == P_UB[2].a.re == Frac(3, 5)) and show(N_UB[1].z())


RESULTS = {}


def results():
    if not RESULTS:
        RESULTS["ub"] = variation(N_UB, P_UB)
        RESULTS["gen"] = variation(N_GEN, P_GEN)
    return RESULTS


@theorem
def variation_under_the_mean_quadrupole_has_pole_at_most_eight():
    """At both points: the forced Jacobi system is consistent through order x^-5 (the first possible log
    term comes at x^-4, a regular homogeneous solution times log x); the orbit variation y has pole 3;
    every homogeneous Laurent solution has pole at most 1; and grad g . y has NO terms at x^-12 .. x^-9.
    The homogeneous part adds at most grad g . (pole 1) = pole 8 (grad g has pole 7). So the first-order
    variation of the L = p+2 tide function g under the mean quadrupole (row b=1, d=1, L=p+2) has pole
    at most 8 at u = +-i, below the 9 of the single tide at L = p+4."""
    ok = True
    for key in ("ub", "gen"):
        r = results()[key]
        ok = ok and r["consistent"] and r["ypole"] == 3 and r["hom_lowest"] == -1
        ok = ok and all(is_zero(r["dg"][e]) for e in (-12, -11, -10, -9))
        ok = ok and not is_zero(r["dg"][-8])
    return show(ok)


@theorem
def variation_of_the_radial_function_has_pole_at_most_six():
    """Same system, the function R^-3 (the stripped shape of three tides at L = p): its variation
    -3 R^-5 (Y.y) has no terms at x^-12 .. x^-7 (the Y.y cancellation lowers pole 5+3 = 8 to at most 6
    for the forced part; the homogeneous part adds at most pole 5+1 = 6)."""
    ok = True
    for key in ("ub", "gen"):
        r = results()[key]
        ok = ok and all(is_zero(r["dR3"][e]) for e in range(-12, -6))
    return show(ok)


# ---- 6. what is not shown ------------------------------------------------------------------


@theorem
def the_level_j_plus_one_vanishes_first():
    """At t-degree l(N(j)+4) the integral equation is the one for p^(j+1), which is the Delta 7 equation
    for j+1: rows R7c (pole 4) and O7 (pole 5), plus arc variations of the order N(j+1) rows. Q10 lives in
    the next equation (p^j) and that one exists only once every Delta 7 scalar is 0 mod p individually."""
    return sorry(
        "the p^(j+1) equation at order N(j)+4 forces the scalars of R7c and of the octupole row O7 to vanish "
        "mod p one by one (needs their time functions independent of each other and of the arc terms on U_b)"
    )


@theorem
def the_variation_rows_cancel_at_every_point():
    """Section 5 shows the two orders of cancellation (x^-10, x^-9 for the L = p+2 row; x^-8, x^-7 for the
    R^-3 row) at two points only, one on U_b and one generic. The reason is Y.Y = R^2, but no proof for
    every point is given."""
    return sorry(
        "for every point of U_b, the b = 1, d = 1 rows (1,1,0,2,0,0,0,1,0) and (3,1,0,0,0,0,0,1,0) have pole "
        "order at most 8 at u = +-i (exact Laurent computation done at two points only)"
    )


@theorem
def rows_with_a_positive_are_not_treated():
    """Rows with Taylor degree a > 0 in the launch perturbation (cost 5 a, or 3 a in the wide band)."""
    return sorry(
        "poles at u = +-i of the a > 0 rows at Delta = 10 (cost_a = 5 or 3) are at most 8; the a = 1 rows "
        "of note 129 sec 7 have pole at most 3, but none of the Delta = 10 ones are computed"
    )


@theorem
def arc_variations_of_lower_rows_add_no_pole_nine():
    """Gap G2 of the order-seven leaf: lower rows at their own t-orders, compared in the moving chart, and
    the assembly of all rows into one analytic identity in (t, T) (join 6 there, itself a sorry). Among the
    lower rows is a Delta 9 row with a FIXED scalar, (1, Z2 tilt, L = p+2, k = 1), which section 5 does not
    kill, and the Delta 9 octupole row (1, Z3, L = p+1) with the fixed scalar M_(p+1) = alpha gamma."""
    return sorry(
        "the arc variations of the rows of Delta <= 9, compared in the moving chart, give no x^-9 term at the "
        "order-ten t-degree; the assembly of all rows into one analytic identity in (t, T)"
    )


# Prints:
#
#     Delta = 7 rows: R7c (2, 0, 0, 0, 0, 1, 0, 0, 0) and octupole (2, -1, 0, 0, 0)
#     Delta = 10 rows: 9 even, 2 octupole
#     pole bounds of the other live rows: [8, 6, 5, 7, 6, 5, 7, 7]
#     variation of g under the mean quadrupole: x^-10, x^-9 coefficients 0; x^-8 coefficient at the U_b point: -729/160000
#
@main
def report():
    print("Delta = 7 rows: R7c", R7C, "and octupole", O7)
    print("Delta = 10 rows:", len(survivors(10)), "even,", len(octupole_rows(10)), "octupole")
    others = [v[0] for r, v in BOUND.items() if r != TEN[0] and v[0] is not None]
    others += [v[0] for v in OCT_BOUND.values()]
    print("pole bounds of the other live rows:", others)
    r = results()["ub"]
    c8 = r["dg"][-8]
    print(
        "variation of g under the mean quadrupole: x^-10, x^-9 coefficients 0; "
        "x^-8 coefficient at the U_b point:",
        c8.a.re,
    )
