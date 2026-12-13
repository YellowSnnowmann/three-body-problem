"""Radial scalar is a Frobenius image of the first component (leaf r3-k5-tie-radial-scalar-frobenius-join).

Claim. Modulo a selected prime p, on the apsidal arc (w = Y.V = 0 identically), the radial column of
the order N-1 residue of note 129 has, in row m = j+1, the scalar series

    kappa_p * i^m * e_1(t^p),     kappa_p = -c (M_p/p)  (up to a common unit),   m even,
    and the row is 0 for m odd.

So in 187's signed time c_+ - c_- = -i c (M_p/p) e_1(t^p), and the first nonzero term of the radial
scalar is at t-degree 0 (difference exactly 5) or at t-degree >= p (difference >= 5 + p/l > 6).

This round rederives formula (3) of note 129 from the normal form recurrence:
  * the exact frequency-(sigma p) part of the single tide of degree p (no "mod p" needed for its shape),
  * the closed form of the linear recurrence chi = delta^-1[(1-M) H1 + {Z0, chi}] and the last bracket,
    which gives j+1 divisions by (sigma i p) and j+1 flow derivatives B0 = D (n = k),
  * the order count (2) of note 129 and the full list of rows at order <= N-1,
  * the Legendre degree drop that gives the losses used in that count,
  * the selected-prime reduction (the argument of note 124 section 4, reproduced).
Joins by reading that remain are named sorries (see the markdown, which lists them at its top):
  NF  the normal form scheme and its integrality below the cutoff (notes 74 s.2, 126 s.1, 129 s.2)
  OR  the order rules and the rotation frequency bound (2) of note 74 sections 1 and 3
  ID  the vanishing of the one b > 0 row at order N-1 (mean quadrupole ideal, note 129 s.3)
  AR  the descent arc is an algebraic series over a number field with i (notes 124 s.4, 186, 187)
  W0  w = Y.V = 0 identically on the apsidal arc (note 187 s.2)
Checks over windows of primes are exact computations, not proofs for every prime; where a statement
is for every prime, the hand proof is in the markdown.
"""

from fractions import Fraction
from math import comb, isqrt

from chemlean import *


def _primes(lo, hi):
    return [p for p in range(lo, hi) if p > 1 and all(p % q for q in range(2, isqrt(p) + 1))]


def _legendre(n):
    """Exact coefficient list of P_n (index = power of x), from (k+1)P_(k+1) = (2k+1) x P_k - k P_(k-1)."""
    prev, cur = [Fraction(1)], [Fraction(0), Fraction(1)]
    if n == 0:
        return prev
    for k in range(1, n):
        nxt = [Fraction(0)] * (k + 2)
        for a, c in enumerate(cur):
            nxt[a + 1] += Fraction(2 * k + 1, k + 1) * c
        for a, c in enumerate(prev):
            nxt[a] -= Fraction(k, k + 1) * c
        prev, cur = cur, nxt
    return cur


def _mod(x, p):
    x = Fraction(x)
    return x.numerator * pow(x.denominator, -1, p) % p


# ---------------------------------------------------------------- 1. the single tide of degree p (S1)


@theorem
def tide_mass_moment_and_dipole():
    """U = -c [alpha/|Y + gamma q| + gamma/|Y - alpha q| - 1/R] = -c sum_l M_l R^(-l-1) P_l(Y.q/R) on |q| = 1,
    M_l = alpha (-gamma)^l + gamma alpha^l (Legendre generating function, textbook). Checked: the
    dipole M_1 = 0 and, for odd l, M_l = alpha gamma (alpha^(l-1) - gamma^(l-1)), for several alpha."""
    ok = True
    for a in (Fraction(1, 3), Fraction(1, 4), Fraction(2, 7), Fraction(3, 8)):
        g = 1 - a
        ok = ok and a * (-g) + g * a == 0
        for l in range(3, 30, 2):
            ok = ok and a * (-g) ** l + g * a**l == a * g * (a ** (l - 1) - g ** (l - 1))
    return show(ok)


@theorem
def top_coefficient_of_legendre_p_is_one_mod_p():
    """The x^p coefficient of P_p is lambda_p = binom(2p,p)/2^p (recurrence, p < 60), and lambda_p = 1 mod p
    for every prime 3 <= p < 3000 (binom(2p,p) = 2 mod p by Lucas, 2^p = 2 mod p; hand proof in markdown)."""
    ok = True
    for p in _primes(3, 60):
        ok = ok and _legendre(p)[p] == Fraction(comb(2 * p, p), 2**p)
    for p in _primes(3, 3000):
        ok = ok and _mod(Fraction(comb(2 * p, p), 2**p), p) == 1
    return show(ok)


def _freq_component(p, sigma):
    """Coefficient dict {(a,b): c} of G_+^a G_-^b in the e^(i sigma p theta) part of R^p P_p(x),
    x = (G_+ e^(i th) + G_- e^(-i th))/R, computed exactly (powers of R cancel monomial by monomial
    after multiplying by R^p: the monomial x^n carries R^(p-n), which does not affect the frequency)."""
    P = _legendre(p)
    out = {}
    for n, c in enumerate(P):
        if c == 0:
            continue
        for k in range(n + 1):  # k factors G_+ e^(i th), n-k factors G_- e^(-i th)
            if 2 * k - n == sigma * p:
                key = (k, n - k)
                out[key] = out.get(key, 0) + c * comb(n, k)
    return out


@theorem
def single_tide_sigma_p_part_is_exactly_lambda_G_sigma_to_the_p():
    """Exact, for p < 60 and both sigma: the frequency-(sigma p) part of P_p(Y.q/R) is
    lambda_p (G_sigma/R)^p, nothing else. So the frequency-(sigma p) part of the tide of degree p is
    -c M_p lambda_p G_sigma^p R^(-2p-1) e^(i sigma p theta), and after one factor p (from M_p) it is
    -c (M_p/p) G_sigma^p R^(-2p-1) mod p. This is S1 of the earlier round, now shown."""
    ok = True
    for p in _primes(3, 60):
        lam = Fraction(comb(2 * p, p), 2**p)
        ok = ok and _freq_component(p, 1) == {(p, 0): lam}
        ok = ok and _freq_component(p, -1) == {(0, p): lam}
    return show(ok)


@theorem
def legendre_below_p_drops_degree_mod_p():
    """For n < p, P_n mod p has degree <= p-1-n (hand proof: P_n = sum_k binom(n,k) binom(n+k,k) ((x-1)/2)^k and
    p divides binom(n+k,k) when n+k >= p, k <= n < p). Exact check for p < 60, all n < p. This is the
    angular degree drop of note 129 section 3 (there quoted from note 127)."""
    ok = True
    for p in _primes(5, 60):
        for n in range(p):
            red = [_mod(c, p) for c in _legendre(n)]
            deg = max([d for d, c in enumerate(red) if c] or [-1])
            ok = ok and deg <= p - 1 - n and deg >= 0
    return show(ok)


@theorem
def losses_for_one_tide_below_p_and_two_tides_summing_to_p():
    """Arithmetic behind loss = 1 in note 129 s.3, given the frequency bound (OR).
    r = 1, p-k <= L < p: reduced angular degree p-1-L, frequency <= p-1-L+k < p (since k <= L).
    r = 2, L = l1 + l2 = p, k = 0, l1 > l2: reduced total degree (p-1-l1) + l2 = 2p-1-2 l1 <= p-2 < p.
    r = 1, L = p: M_p = 0 mod p. Checked over 13 <= p < 400 (p large against k), all splits, k <= 6."""
    ok = True
    for p in _primes(13, 400):
        for L in range(p - 6, p):
            for k in range(0, 7):
                if L >= p - k:
                    ok = ok and (p - 1 - L) + k < p
        for l1 in range((p + 1) // 2, p - 1):
            l2 = p - l1
            ok = ok and (p - 1 - l1) + l2 <= p - 2
    return show(ok) and tide_mass_moment_and_dipole()


# ---------------------------------------------------------------- 2. the recurrence and the divisions (S2)
# Gaussian rationals as pairs (re, im). Polynomials in u = 1/R, h = Y.V, v = V.V, K as dicts.


def _gm(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def _ginv(x):
    n = x[0] * x[0] + x[1] * x[1]
    return (x[0] / n, -x[1] / n)


def _gpow(x, n):
    out = (Fraction(1), Fraction(0))
    for _ in range(n):
        out = _gm(out, x)
    return out


def _add(P, mono, c):
    old = P.get(mono, (Fraction(0), Fraction(0)))
    new = (old[0] + c[0], old[1] + c[1])
    if new == (0, 0):
        P.pop(mono, None)
    else:
        P[mono] = new


def _scale(P, c):
    out = {}
    for mono, x in P.items():
        _add(out, mono, _gm(x, c))
    return out


def _D(P):
    """The outer Kepler flow derivation B0 = D: D u = -h u^3, D h = v - K u, D v = -2 K h u^3, D K = 0."""
    out = {}
    for (a, b, c, d), co in P.items():
        if a:
            _add(out, (a + 2, b + 1, c, d), _gm(co, (Fraction(-a), Fraction(0))))
        if b:
            _add(out, (a, b - 1, c + 1, d), _gm(co, (Fraction(b), Fraction(0))))
            _add(out, (a + 1, b - 1, c, d + 1), _gm(co, (Fraction(-b), Fraction(0))))
        if c:
            _add(out, (a + 3, b + 1, c - 1, d + 1), _gm(co, (Fraction(-2 * c), Fraction(0))))
    return out


_ONE = (Fraction(1), Fraction(0))
_I = (Fraction(0), Fraction(1))


def _residue_by_recurrence(H, p, sigma, j, f, delta_sign, bracket_sign):
    """Solve chi = delta^-1 [H + {Z0, chi}] graded by the number of brackets, with
    delta on e^(i sigma p th) = delta_sign * i sigma p, {f B, F} = bracket_sign * f * D F.
    Return the part of -{Z0, chi}/f with exactly j+1 brackets with f B."""
    lam = _gm((Fraction(delta_sign * sigma * p), Fraction(0)), _I)
    inv = _ginv(lam)
    chi = _scale(H, inv)  # chi_0
    for _ in range(j):
        chi = _scale(_D(chi), _gm((Fraction(bracket_sign) * f, Fraction(0)), inv))
    last = _scale(_D(chi), (Fraction(bracket_sign) * f, Fraction(0)))
    return _scale(last, (-1 / f, Fraction(0)))


def _Dn(P, n):
    for _ in range(n):
        P = _D(P)
    return P


@theorem
def recurrence_gives_j_plus_one_divisions_and_j_plus_one_flow_derivatives():
    """The residue of the recurrence with j+1 brackets equals
        -(bracket_sign)^(j+1) f^j (delta_sign i sigma p)^-(j+1) D^(j+1) H,
    for every choice of the two sign conventions (exact, Gaussian rationals, p in 5, 7, 13, j = 0..5,
    H = 1/R and H = h u^2 + u). So n = k = j+1: as many divisions as flow derivatives."""
    ok = True
    f = Fraction(3, 7)
    for H in ({(1, 0, 0, 0): _ONE}, {(2, 1, 0, 0): _ONE, (1, 0, 0, 0): (Fraction(2), Fraction(0))}):
        for p in (5, 7, 13):
            for sigma in (1, -1):
                for ds in (1, -1):
                    for bs in (1, -1):
                        for j in range(6):
                            got = _residue_by_recurrence(H, p, sigma, j, f, ds, bs)
                            lam = _gm((Fraction(ds * sigma * p), Fraction(0)), _I)
                            const = _gm(
                                (-Fraction(bs) ** (j + 1) * f**j, Fraction(0)),
                                _gpow(_ginv(lam), j + 1),
                            )
                            ok = ok and got == _scale(_Dn(H, j + 1), const)
    return show(ok)


@theorem
def column_ratio_is_minus_one_to_the_j_plus_one_whatever_the_conventions():
    """The factor of column sigma = -1 over that of sigma = +1 is (-1)^(j+1), for both sign conventions
    of delta and of the bracket: the conventions only give a common factor. With note 129's
    normalization the factor is (-1/(sigma i))^(j+1) = (sigma i)^(j+1)."""
    ok = True
    for p in (5, 13):
        for ds in (1, -1):
            for bs in (1, -1):
                for j in range(8):
                    fac = {}
                    for sigma in (1, -1):
                        lam = _gm((Fraction(ds * sigma * p), Fraction(0)), _I)
                        fac[sigma] = _gm((-Fraction(bs) ** (j + 1), Fraction(0)), _gpow(_ginv(lam), j + 1))
                    ratio = _gm(fac[-1], _ginv(fac[1]))
                    ok = ok and ratio == (Fraction((-1) ** (j + 1)), Fraction(0))
        # -1/(sigma i) = sigma i
        for sigma in (1, -1):
            s_i = (Fraction(0), Fraction(sigma))
            ok = ok and _gm((Fraction(-1), Fraction(0)), _ginv(s_i)) == s_i
    return show(ok)


def _weight(mono):
    a, b, c, d = mono
    return 2 * a - b + 2 * c


@theorem
def each_flow_derivative_raises_the_order_by_three():
    """Order weights in s: u = 1/R has 2 (R = s^-2 R'), h = Y.V has -2+1 = -1, v = V.V has 2, K has 0.
    D is homogeneous of weight +3 (checked on all monomials of D^m u, m <= 10). The tide of degree l,
    R^(-l-1) (q bounded), has order 2l+2. So the main row has order 2p+2+3 J0."""
    P = {(1, 0, 0, 0): _ONE}
    ok = True
    for m in range(1, 11):
        P = _D(P)
        ok = ok and all(_weight(mono) == 2 + 3 * m for mono in P)
    return show(ok)


@theorem
def pth_power_leaves_the_flow_brackets_mod_p():
    """D (g^p F) = g^p D F + p g^(p-1) (D g) F, so mod p a p-th power is a constant for D, and
    D^m (g^p F) = g^p D^m F mod p. Exact check with g = u + h, g = 2u - v, F = u, p in 5, 7, m <= 4."""

    def mul(P, Q):
        out = {}
        for m1, c1 in P.items():
            for m2, c2 in Q.items():
                _add(out, tuple(x + y for x, y in zip(m1, m2)), _gm(c1, c2))
        return out

    def red(P, p):
        out = {}
        for mono, (re, im) in P.items():
            r, s = _mod(re, p), _mod(im, p)
            if r or s:
                out[mono] = (r, s)
        return out

    ok = True
    F = {(1, 0, 0, 0): _ONE}
    for g in (
        {(1, 0, 0, 0): _ONE, (0, 1, 0, 0): _ONE},
        {(1, 0, 0, 0): (Fraction(2), Fraction(0)), (0, 0, 1, 0): (Fraction(-1), Fraction(0))},
    ):
        for p in (5, 7):
            gp = {(0, 0, 0, 0): _ONE}
            for _ in range(p):
                gp = mul(gp, g)
            for m in range(1, 5):
                ok = ok and red(_Dn(mul(gp, F), m), p) == red(mul(gp, _Dn(F, m)), p)
    return show(ok)


# ---------------------------------------------------------------- 3. the order count (S3)


def _rows(p, j, slack):
    """All (r, b, a, k, L-p, J0, d, loss) with order 2L+2r+6b+3J0+d+5a <= 2p+6+3j - slack and survival
    J0 + b >= j + loss, under: r >= 1, k <= b+a, L >= p-k, L = p mod 2 if k = 0, 0 <= d <= r+b-1,
    d = 0 if J0 = 0, and the losses of note 129 s.3: loss = 1 iff (r = 1, L <= p) or (r = 2, L = p, k = 0)."""
    N = 2 * p + 6 + 3 * j
    out = []
    for r in range(1, 7):
        for b in range(0, 7):
            for a in range(0, 4):
                for k in range(0, b + a + 1):
                    for dL in range(-k, 7):
                        if k == 0 and dL % 2:
                            continue
                        L = p + dL
                        loss = 1 if (r == 1 and dL <= 0) or (r == 2 and dL == 0 and k == 0) else 0
                        for J0 in range(max(0, j + loss - b), j + 4):
                            for d in range(0, r + b):
                                if J0 == 0 and d:
                                    continue
                                order = 2 * L + 2 * r + 6 * b + 3 * J0 + d + 5 * a
                                if order <= N - slack:
                                    out.append((r, b, a, k, dL, J0 - j, d, loss, order - N))
    return out


@theorem
def inequality_two_of_note_129_follows_from_the_two_counts():
    """From J0 + b >= j + loss and 2L+2r+6b+3J0+d+5a <= 2p+6+3j: 2r+3b+5a+2(L-p)+3 loss+d <= 6, which is
    (2) of note 129 (there written 2r+b+3a+2(L-p+b+a)+3 loss+d <= 6). Hand proof: subtract 3(J0+b-j-loss) >= 0.
    Checked: every row found by the search satisfies (2), p in 101, 103, j in 4, 7."""
    ok = True
    for p in (101, 103):
        for j in (4, 7):
            for r, b, a, k, dL, dJ, d, loss, _ in _rows(p, j, 0):
                ok = ok and 2 * r + b + 3 * a + 2 * (dL + b + a) + 3 * loss + d <= 6
    return show(ok)


@theorem
def rows_at_order_N_minus_one_and_below():
    """With the losses, every contribution at order <= N-1 is at order exactly N-1 and is one of two rows:
      main row  r = 1, b = 0, a = 0, k = 0, L = p, J0 = j+1, d = 0, loss = 1;
      b-row     r = 2, b = 1, a = 0, k = 1, L = p-1, J0 = j-1, d = 0, loss = 0  (killed by ID).
    Without the r = 2 loss the row (2, 0, 0, 0, L = p) would survive too; without the r = 1 loss
    below p, rows with L = p-1 would. Exact search, p in 101, 103, 107, j in 3..8."""
    ok = True
    want = {(1, 0, 0, 0, 0, 1, 0, 1, -1), (2, 1, 0, 1, -1, -1, 0, 0, -1)}
    for p in (101, 103, 107):
        for j in range(3, 9):
            ok = ok and set(_rows(p, j, 1)) == want
    return show(ok) and inequality_two_of_note_129_follows_from_the_two_counts()


# ---------------------------------------------------------------- 4. parity of the radial function


def _Dint(P):
    out = {}
    for mono, c in P.items():
        out[mono] = (Fraction(c), Fraction(0))
    res = _D(out)
    return {m: c[0] for m, c in res.items()}


@theorem
def odd_flow_derivatives_of_one_over_R_vanish_where_h_is_zero():
    """D flips the h-parity of every monomial (u -> h u^3, h -> v, K u, v -> K h u^3). So every monomial of D^m u
    has h-degree = m mod 2 (m = 1..12): D^m(1/R) = 0 on h = Y.V = 0 for m odd, and nonzero there for m even."""
    P = {(1, 0, 0, 0): 1}
    ok = True
    for m in range(1, 13):
        P = _Dint(P)
        ok = ok and all(mono[1] % 2 == m % 2 for mono in P)
        at_h0 = {mono: c for mono, c in P.items() if mono[1] == 0}
        ok = ok and ((not at_h0) if m % 2 else bool(at_h0))
    return show(ok)


@theorem
def second_and_third_derivatives_match_note_129():
    """At R = 1, V.V = 2K, h = w: D^2(1/R) = 3w^2 - K, D^3(1/R) = 5w(2K - 3w^2) (note 129 s.5). 20 points."""
    u = {(1, 0, 0, 0): 1}
    d2, d3 = _Dint(_Dint(u)), _Dint(_Dint(_Dint(u)))

    def ev(P, K, w):
        return sum(c * (w**b) * ((2 * K) ** cc) * (K**d) for (a, b, cc, d), c in P.items())

    ok = True
    for K in range(1, 5):
        for w in range(-2, 3):
            ok = ok and ev(d2, K, w) == 3 * w * w - K
            ok = ok and ev(d3, K, w) == 5 * w * (2 * K - 3 * w * w)
    return show(ok)


# ---------------------------------------------------------------- 5. selected primes, signs, Frobenius


def _sqrt_minus_one(p):
    return next(x for x in range(2, p) if x * x % p == p - 1)


@theorem
def schur_step_gives_a_new_prime_with_a_root():
    """Note 124 s.4: for f integer, f(a) != 0 and listed primes with product M, f(a + M f(a) k)/f(a) = 1 mod M,
    so for large k it has a prime factor outside the list, at which f has the root a + M f(a) k.
    Checked for f = x^2 + 1, x^2 + x + 1, x^3 - 2, x^4 + 1 (a = 1), lists of the first primes, k = 1..6;
    and a root of x^2 + 1 mod p forces p = 1 mod 4 (p < 2000): every selected prime has i in F_p."""
    ok = True
    polys = [lambda x: x * x + 1, lambda x: x * x + x + 1, lambda x: x**3 - 2, lambda x: x**4 + 1]
    for f in polys:
        a = 1
        fa = f(a)
        for M in (2, 6, 30, 210):
            for k in range(1, 7):
                x = a + M * fa * k
                ok = ok and f(x) % fa == 0
                q = f(x) // fa
                ok = ok and all(q % pr == 1 % pr for pr in (2, 3, 5, 7) if M % pr == 0)
    for p in _primes(3, 2000):
        has = any((x * x + 1) % p == 0 for x in range(p))
        ok = ok and has == (p % 4 == 1)
    return show(ok)


@theorem
def sign_convention_signed_time_equals_row_sum_for_even_rows():
    """In F_p, p = 1 mod 4: sum_sigma (i sigma)^m h_sigma f_m equals i^m (h_+ + h_-) f_m, and so does the
    signed-time form i^j sum_sigma (i sigma h_sigma)(sigma^j f_m); f_m = 0 for m odd. Exhaustive, p in 13, 17, 29."""
    ok = True
    for p in (13, 17, 29):
        i = _sqrt_minus_one(p)
        for hp in range(p):
            for hm in range(0, p, 3):
                for m in range(1, 9):
                    fm = 0 if m % 2 else 7
                    j = m - 1
                    a = sum(pow(i * s, m, p) * h * fm for s, h in ((1, hp), (-1, hm))) % p
                    b = pow(i, j, p) * sum(i * s * h * (s**j) * fm for s, h in ((1, hp), (-1, hm))) % p
                    c = pow(i, m, p) * (hp + hm) * fm % p
                    ok = ok and a == c and b == c
    return show(ok)


@theorem
def sigma_squared_makes_the_signed_time_difference_a_sum():
    """c_sigma = kappa i sigma h_sigma and f'(sigma T) = sigma f'(T) give c_+ f'(T) + c_- f'(-T) = (c_+ - c_-) f'(T)
    with c_+ - c_- = kappa i (h_+ + h_-). Exhaustive in F_13, F_17."""
    ok = True
    for p in (13, 17):
        i = _sqrt_minus_one(p)
        for kappa in range(1, p):
            for hp in range(p):
                for hm in range(0, p, 4):
                    cp, cm = kappa * i * hp % p, -kappa * i * hm % p
                    ok = ok and (cp - cm) % p == kappa * i * (hp + hm) % p
    return show(ok)


@theorem
def the_two_projections_add_to_the_first_component():
    """g_sigma = (1, -sigma i, 0)/2: e.g_+ + e.g_- = e_1, e.g_+ - e.g_- = -i e_2, product (e_1^2 + e_2^2)/4. F_13, F_17."""
    ok = True
    for p in (13, 17):
        i = _sqrt_minus_one(p)
        inv2 = pow(2, -1, p)
        for e1 in range(p):
            for e2 in range(0, p, 2):
                gp = (e1 - i * e2) * inv2 % p
                gm = (e1 + i * e2) * inv2 % p
                ok = ok and (gp + gm) % p == e1 and (gp - gm) % p == (-i * e2) % p
                ok = ok and gp * gm % p == (e1 * e1 + e2 * e2) * pow(4, -1, p) % p
    return show(ok)


def _series_pow(coeffs, p, n):
    out = [1] + [0] * n
    for _ in range(p):
        new = [0] * (n + 1)
        for a, x in enumerate(out):
            if x:
                for b, y in enumerate(coeffs):
                    if a + b <= n and y:
                        new[a + b] = (new[a + b] + x * y) % p
        out = new
    return out


@theorem
def pth_power_of_a_prime_field_series_is_its_value_at_t_to_the_p():
    """h(t)^p = h(t^p) in F_p[[t]] (Fermat on coefficients, (x+y)^p = x^p + y^p). p in 5, 7, 11, 13, to t^(4p)."""
    ok = True
    for p in (5, 7, 11, 13):
        for seed in range(6):
            h = [(3 * seed + 2 * k * k + 1) % p for k in range(5)]
            rhs = [0] * (4 * p + 1)
            for k, c in enumerate(h):
                rhs[p * k] = c
            ok = ok and _series_pow(h, p, 4 * p) == rhs
    return show(ok)


@theorem
def radial_scalar_series_is_present_at_zero_or_absent_below_p():
    """A series in t^p has terms only at t-degrees 0, p, 2p, ...: first term at difference 5, or none below
    difference 5 + p/l, which exceeds 6 for p > l."""
    ok = True
    for p in (7, 11, 13, 101):
        for e0 in (0, 3):
            e = [e0, 0, 5, 0, 2]
            ser = [0] * (len(e) * p)
            for k, c in enumerate(e):
                ser[p * k] = c
            first = next(k for k, c in enumerate(ser) if c)
            ok = ok and first in (0, 2 * p) and (e0 != 0) == (first == 0)
            for l in (1, 2, 3, 5, 6):
                if p > l:
                    ok = ok and 5 + Fraction(p, l) > 6
    return show(ok)


# ---------------------------------------------------------------- 6. the mass quotient and Wieferich primes


def _mp_over_p_mod_p(a1, a2, p):
    s = a1 + a2
    mp = Fraction(a1, s) * Fraction(-a2, s) ** p + Fraction(a2, s) * Fraction(a1, s) ** p
    if mp.numerator % p:
        return None
    return (mp.numerator // p) * pow(mp.denominator, -1, p) % p


def _fermat_quotient(a, p):
    return ((pow(a, p - 1, p * p) - 1) // p) % p


_RATIOS = [(1, 2), (1, 3), (2, 3), (1, 7), (3, 5), (5, 7)]


@theorem
def mass_quotient_is_a1_a2_times_difference_of_fermat_quotients():
    """p divides M_p, and M_p/p = a1 a2 (q(a1) - q(a2)) / s^(p+1) mod p, q the Fermat quotient (a^(p-1) = 1 + p q(a)).
    Exact, 6 mass ratios, primes 5..300 not dividing a1 a2 s."""
    ok = True
    for a1, a2 in _RATIOS:
        s = a1 + a2
        for p in _primes(5, 300):
            if (a1 * a2 * s) % p == 0:
                continue
            lhs = _mp_over_p_mod_p(a1, a2, p)
            rhs = a1 * a2 * (_fermat_quotient(a1, p) - _fermat_quotient(a2, p)) * pow(s, -(p + 1), p) % p
            ok = ok and lhs is not None and lhs == rhs
    return show(ok)


@theorem
def quotient_vanishes_exactly_at_wieferich_primes_to_base_a1_over_a2():
    """M_p/p = 0 mod p iff (a1/a2)^(p-1) = 1 mod p^2. Exact, 6 ratios, p < 300."""
    ok = True
    for a1, a2 in _RATIOS:
        s = a1 + a2
        for p in _primes(5, 300):
            if (a1 * a2 * s) % p == 0:
                continue
            wief = (pow(a1, p - 1, p * p) - pow(a2, p - 1, p * p)) % (p * p) == 0
            ok = ok and ((_mp_over_p_mod_p(a1, a2, p) == 0) == wief)
    return show(ok)


@theorem
def named_wieferich_cases():
    """alpha = 1/3 (base 2): M_p/p = 0 mod p exactly at p = 1093 (= 1 mod 4, selected) and 3511 (= 3 mod 4, not
    selected) below 4000. alpha = 1/8 (base 7): p = 5 is one."""
    bad = [p for p in _primes(5, 4000) if _mp_over_p_mod_p(1, 2, p) == 0]
    bad7 = [p for p in _primes(5, 600) if p != 7 and _mp_over_p_mod_p(1, 7, p) == 0]
    return show(bad == [1093, 3511] and 1093 % 4 == 1 and 3511 % 4 == 3 and 5 in bad7)


# ---------------------------------------------------------------- 7. the joins that are not shown here


@theorem
def normal_form_scheme_and_integrality_below_the_cutoff():
    """NF: after the exact normalization below 7p/6 the Hamiltonian is H_i + Z0 + H1, all coefficients
    integral at p through order N, Z0 = f B + terms with tides, the high generators do not interact
    (twice the cutoff exceeds N), and the low inverse steps are integral and raise order."""
    return sorry(
        "NF: normal form scheme of note 129 s.2 and note 126 s.1, with the integrality of note 74 s.2 "
        "(factorials and chart denominators below p); read, not rederived"
    )


@theorem
def order_rules_and_rotation_frequency_bound():
    """OR: tide l has order 2l+2, an inner bracket adds 0 orders, an outer bracket 1, an f B bracket 3,
    Taylor degree a costs 5a, jet degree k <= b + a, and the frequency bound |h| <= (angular degree) + k
    of note 74 (2), valid after reduction mod p since brackets are rotation equivariant."""
    return sorry("OR: order rules of note 74 s.1 and 129 s.2, frequency bound (2) of note 74 s.3; read")


@theorem
def mean_quadrupole_ideal_kills_the_b_positive_row():
    """ID: the row r = 2, b = 1, L = p-1, k = 1 vanishes on evaluation at the circle (the mean quadrupole
    preserves the ideal of functions vanishing at zero eccentricity; the initial component lies in it)."""
    return sorry("ID: note 129 s.3, last paragraph (and note 74 s.4); read, not rederived")


@theorem
def descent_arc_is_algebraic_over_a_number_field_with_i():
    """AR: the arc e(t), z(t) of the descent is an algebraic power series over a number field containing i,
    with finitely many denominator primes (note 124 s.4 and note 74 s.6 give the series step, read; that
    the descent of notes 186/187 produces such an arc is read in 187 s.2, the descent itself not reread)."""
    return sorry("AR: descent arc algebraic over a number field with i (notes 124 s.4, 187 s.2)")


@theorem
def w_is_zero_on_the_whole_apsidal_arc():
    """W0: the apsidal family imposes Y.V = 0 as an identity in t (note 187 s.2, 'impose the identity w = 0')."""
    return sorry("W0: identity w = 0 on the descent arc, note 187 s.2, read")


# ---------------------------------------------------------------- 8. assembly


@theorem
def formula_3_of_note_129_from_the_recurrence():
    """At order N-1, p^j J = (common unit) * (-c)(M_p/p) sum_sigma (-1/(sigma i))^(j+1) (e.g_sigma)^p (B0^(j+1) R^-1)(e,z)
    mod p: the main row is the only one (section 3, given ID and OR), its initial component is exact
    (section 1), the recurrence gives j+1 divisions and j+1 flow derivatives (section 2), the p-th power
    leaves the brackets mod p. Given NF."""
    return (
        single_tide_sigma_p_part_is_exactly_lambda_G_sigma_to_the_p()
        and top_coefficient_of_legendre_p_is_one_mod_p()
        and tide_mass_moment_and_dipole()
        and legendre_below_p_drops_degree_mod_p()
        and losses_for_one_tide_below_p_and_two_tides_summing_to_p()
        and recurrence_gives_j_plus_one_divisions_and_j_plus_one_flow_derivatives()
        and column_ratio_is_minus_one_to_the_j_plus_one_whatever_the_conventions()
        and each_flow_derivative_raises_the_order_by_three()
        and pth_power_leaves_the_flow_brackets_mod_p()
        and rows_at_order_N_minus_one_and_below()
        and normal_form_scheme_and_integrality_below_the_cutoff()
        and order_rules_and_rotation_frequency_bound()
        and mean_quadrupole_ideal_kills_the_b_positive_row()
    )


@theorem
def radial_scalar_is_frobenius_of_first_component():
    """Discharges the sorry radial_scalar_is_frobenius_of_first_component of leaf r2-g6b-cplus-minus-nonzero-A-a-B1,
    down to NF, OR, ID, AR, W0. On the apsidal arc, modulo a selected prime p, row m = j+1 of the radial term is
    -c (M_p/p) i^m e_1(t^p) D^m(1/R) for m even and 0 for m odd; c_+ - c_- = -i c (M_p/p) e_1(t^p); the first
    term is at difference exactly 5 or there is none below 5 + p/l."""
    return (
        formula_3_of_note_129_from_the_recurrence()
        and descent_arc_is_algebraic_over_a_number_field_with_i()
        and schur_step_gives_a_new_prime_with_a_root()
        and w_is_zero_on_the_whole_apsidal_arc()
        and odd_flow_derivatives_of_one_over_R_vanish_where_h_is_zero()
        and second_and_third_derivatives_match_note_129()
        and sign_convention_signed_time_equals_row_sum_for_even_rows()
        and sigma_squared_makes_the_signed_time_difference_a_sum()
        and the_two_projections_add_to_the_first_component()
        and pth_power_of_a_prime_field_series_is_its_value_at_t_to_the_p()
        and radial_scalar_series_is_present_at_zero_or_absent_below_p()
        and mass_quotient_is_a1_a2_times_difference_of_fermat_quotients()
        and quotient_vanishes_exactly_at_wieferich_primes_to_base_a1_over_a2()
        and named_wieferich_cases()
    )
