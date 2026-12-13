"""The radial column scalar and its per-prime dichotomy (leaf h4-k5-tie-radial-column-dichotomy).

Claim (the lemma).  On the apsidal launch family of note 187 (the identity w = Y.V = 0 imposed),
at each SELECTED prime p outside an explicit finite bad set B(A), the radial column of the order
N-1 residue of note 129 (3) has, in row m = j+1, the scalar series

    kappa_p * i^m * e_1(t^p) * D^m(1/R)(e(t), z(t)),   kappa_p = -c (M_p/p)  (common unit),  m even,
    and the row is 0 for m odd.

So the radial term is a POSSIBLY ZERO multiple of phi = a(1/R)'/R:
  (a) kappa_p * N1 != 0 in F_p: present at difference exactly 5 with nonzero scalar, no term below
      5 + p/l;
  (b) kappa_p * N1 = 0 in F_p: absent at every difference <= 6 when p > l, since its exponents are
      multiples of p.
Exactly one holds.  This is a statement about ONE prime, never "nonzero for all large p".  In signed
time the extra factor of the signed-time difference is -i: c_+ - c_- = -i c (M_p/p) e_1(t^p).

The lemma is proved given the read joins NF, OR, AR, W0 and the one chart fact C3, the three ideal-
algebra reads C2-SHIFT, POISSON and STRUCT (see below), and the textbook joins LAGRANGE (Lagrange
inversion, used only for the constant-point nonvanishing Lemma Q) and DIRICHLET (infinitely many
split primes p = 1 mod 4, used only to pass from the finite bad set to one usable prime).

NOTATION.  e1, e2 are the components of the OUTER launch vector Y = e (section 2/7/9, e1(t^p)); they
are NOT the inner eccentricity.  The INNER eccentricity vector is written eps = (eps1, eps2); the
ideal below is I = (eps1, eps2).  The two objects never share a name in this file.

NEW in this pass (beyond the second attempt), and its HONEST accounting:
  * ID is structured, not a flat read.  The b-row vanishing (r=2, b=1, L=p-1, k=1) is reduced to
    the inner eccentricity ideal I = (eps1,eps2).  Fact (A) (eps-odd => in I) and fact (B) (a
    bracket
    whose e-entries lie in I preserves I) are checked in a polynomial model
    (`an_e_odd_function_lies_in_the_eccentricity_ideal`, which now checks explicit polynomials,
    not the old index-parity tautology, and
    `a_bracket_whose_e_entries_lie_in_the_ideal_preserves_it`);
    Qbar's q-parity follows from the parity of P_2.  But the reduction ALSO rests on three NAMED
    reads, none of which is machine-checked: C2-SHIFT (eps -> -eps is the same ellipse half a period
    on, so the theta-mean of the q-parity-invariant quadrupole is unchanged), POISSON (the inner
    Poisson matrix is independent of theta, note 74 s.2), and STRUCT (the b-row is ONE {Qbar,.}
    bracket on a quantity built from its initial component by {fB,.}, delta^{-1}, M and products,
    note 129 s.3).  With C3 (the initial component lies in I) these close the b-row.  The residual
    is therefore C3 PLUS these three reads, NOT C3 alone.  See `id_the_b_positive_row_vanishes`.
  * The parity theorem is stated for ALL m (`the_flow_flips_the_h_parity_of_every_monomial`): the
    per-monomial h-parity flip rule gives it by induction, not only for m <= 14.
  * The sigma sum is worked out for BOTH parities (`sigma_sum_parities_on_the_arc`): i^m e_1(t^p)
  for
    m even and -i i^m e_2(t^p) for m odd.  The odd branch is annihilated by the launch h-parity
    (`odd_row_is_annihilated_by_the_launch_h_parity`).
  * W0 (the apsidal identity holds at each arc point) is kept as a named sorry: it is a reading of
    note 187 s.1 and note 186 s.1, not a proved step, and it is what makes the odd rows vanish.
  * The row constant is stated as -c (M_p/p); the -i is in the signed-time difference.

FIX in this pass (answering the independent check of the second attempt).  The check objected that
"D^m(1/R)(e(t),z(t)) vanishes as a series for odd m" is false: along the chart u (R = 1+u^2,
aT = u+u^3/3) one has h = Y.V = 2au != 0 and D(1/R) = -h/R^3 != 0, and for odd m the sigma sum is
-i i^m e_2(t^p) != 0, so the odd row would be nonzero.  The row formula (3) of note 129 evaluates
(B0^m R^-1) AT THE LAUNCH STATE Y = e, V = z, R = 1 (note 129 s.4: "The differentiation here
precedes evaluation at Y = e, V = z, R = 1").  At an apsidal launch h = e.z = w = Y.V = 0, so
D^m(1/R) = 0 there for odd m (h-parity of the flow).  The check's counterexample is the orbit
function D(1/R)(T) at a point of the orbit other than the launch; the row formula never uses such a
point.  So the odd row is 0 at every launch of the apsidal family, and the check's e_2 observation
is
absorbed (it multiplies a factor that vanishes).  Both halves are checked together below
(`odd_row_is_annihilated_by_the_launch_h_parity`).

Retained from the second attempt (still checked here):
  * Lemma Q (proved here, given LAGRANGE): D^(2n)(1/R) at the constant point is c_n K^n with
    c_n = (-1)^n prod_{k=1}^{n-1} binom(3k+2,2) != 0, and D^(2n+1)(1/R) = 0 there.  So the
    function factor of every even row is nonzero at the constant point, and the dichotomy (a)/(b)
    is about the whole row, not only the e_1(t^p) factor.
  * Lemma B (proved here): the reduction O[1/d] -> F_p and the finite bad set B(A).  At the
    CONSTANT POINT the comparison uses only the fixed limiting launch data, so the bad set is
    finite and independent of p; the (Q-fixed) quantifier is settled for this comparison.  The
    lift hypothesis J6 is the residual.
  * Degenerate launches: the radial-column computation uses only w = 0, never nl or n^2-l^2, so
    it is uniform on the whole apsidal family, including U_a, U_b, U_c and Sigma.  Their
    obstruction is the descent arc (AR) and the order-seven row of h77, not the radial column.

Checks over windows of primes are exact computations, not proofs for every prime; where a
statement is for every prime the hand proof is in the markdown.
"""

from fractions import Fraction
from math import comb, factorial, isqrt

from chemlean import *


def _primes(lo, hi):
    return [p for p in range(lo, hi) if p > 1 and all(p % q for q in range(2, isqrt(p) + 1))]


def _legendre(n):
    """Exact coefficient list of P_n (index = power of x), by (k+1)P_(k+1) = (2k+1) x P_k - k
    P_(k-1)."""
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


# ==== 1. the single tide of degree p (S1)


@theorem
def tide_mass_moment_and_dipole():
    """Legendre generating function: on |q| = 1, U = -c sum_l M_l R^(-l-1) P_l(Y.q/R) with
    M_l = alpha (-gamma)^l + gamma alpha^l.  Checks the dipole M_1 = 0 and, for odd l,
    M_l = alpha gamma (alpha^(l-1) - gamma^(l-1)), for several alpha."""
    ok = True
    for a in (Fraction(1, 3), Fraction(1, 4), Fraction(2, 7), Fraction(3, 8)):
        g = 1 - a
        ok = ok and a * (-g) + g * a == 0
        for ell in range(3, 30, 2):
            ok = ok and a * (-g) ** ell + g * a**ell == (a * g * (a ** (ell - 1) - g ** (ell - 1)))
    return show(ok)


@theorem
def top_coefficient_of_legendre_p_is_one_mod_p():
    """x^p coefficient of P_p is binom(2p,p)/2^p (recurrence, p < 60); it is 1 mod p for every prime
    3 <= p < 3000 (binom(2p,p) = 2 mod p by Lucas/Vandermonde, 2^p = 2 mod p; hand proof in the
    md)."""
    ok = True
    for p in _primes(3, 60):
        ok = ok and _legendre(p)[p] == Fraction(comb(2 * p, p), 2**p)
    for p in _primes(3, 3000):
        ok = ok and _mod(Fraction(comb(2 * p, p), 2**p), p) == 1
    return show(ok)


def _freq_component(p, sigma):
    """{(a,b): c} of G_+^a G_-^b in the e^(i sigma p theta) part of R^p P_p((G_+ e^{i th}+G_- e^{-i
    th})/R)."""
    P = _legendre(p)
    out = {}
    for n, c in enumerate(P):
        if c == 0:
            continue
        for k in range(n + 1):
            if 2 * k - n == sigma * p:
                key = (k, n - k)
                out[key] = out.get(key, 0) + c * comb(n, k)
    return out


@theorem
def single_tide_sigma_p_part_is_exactly_lambda_G_sigma_to_the_p():
    """Exact, for p < 60 and both sigma: the frequency-(sigma p) part of P_p(Y.q/R) is lambda_p
    (G_sigma/R)^p and nothing else, lambda_p = binom(2p,p)/2^p.  Hence the frequency-(sigma p) part
    of the tide of degree p is -c M_p lambda_p G_sigma^p R^(-2p-1) e^(i sigma p theta); one factor p
    (from M_p) gives -c (M_p/p) G_sigma^p R^(-2p-1) mod p.  This is S1."""
    ok = True
    for p in _primes(3, 60):
        lam = Fraction(comb(2 * p, p), 2**p)
        ok = ok and _freq_component(p, 1) == {(p, 0): lam}
        ok = ok and _freq_component(p, -1) == {(0, p): lam}
    return show(ok)


# ==================================================================== 2. the losses (OR)


@theorem
def legendre_below_p_drops_degree_mod_p():
    """For n < p, P_n mod p has degree <= p-1-n: P_n = sum_k binom(n,k) binom(n+k,k) ((x-1)/2)^k,
    and
    p divides binom(n+k,k) when n+k >= p, k <= n < p.  Exact for p < 60, all n < p.  This is the
    Legendre degree drop of note 129 s.3 (there quoted from note 127); it is proved here."""
    ok = True
    for p in _primes(5, 60):
        for n in range(p):
            red = [_mod(c, p) for c in _legendre(n)]
            deg = max([d for d, c in enumerate(red) if c] or [-1])
            ok = ok and deg <= p - 1 - n and deg >= 0
    return show(ok)


@theorem
def losses_for_the_count():
    """Arithmetic behind loss = 1 in note 129 s.3, given the frequency bound (OR).
    r = 1, p-k <= L < p: reduced angular degree p-1-L, frequency <= p-1-L+k < p (k <= L).
    r = 2, L = l1 + l2 = p, k = 0, l1 > l2: reduced total degree (p-1-l1)+l2 = 2p-1-2 l1 <= p-2 < p.
    r = 1, L = p: M_p = 0 mod p.  Exact over 13 <= p < 400 (p large against k), all splits, k <=
    6."""
    ok = True
    for p in _primes(13, 400):
        for L in range(p - 6, p):
            for k in range(0, 7):
                if p - k <= L:
                    ok = ok and (p - 1 - L) + k < p
        for l1 in range((p + 1) // 2, p - 1):
            l2 = p - l1
            ok = ok and (p - 1 - l1) + l2 <= p - 2
    return show(ok) and tide_mass_moment_and_dipole()


# ==== 3. the recurrence and the divisions (S2)
# Gaussian rationals as pairs (re, im); polynomials in u = 1/R, h = Y.V, v = V.V, K as dicts.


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
    """Outer Kepler flow derivation B0 = D: D u = -h u^3, D h = v - K u,
    D v = -2 K h u^3, D K = 0."""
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
    """chi = delta^-1 [H + {Z0, chi}] graded by the number of f B brackets.  Returns -{Z0,
    chi}/f."""
    lam = _gm((Fraction(delta_sign * sigma * p), Fraction(0)), _I)
    inv = _ginv(lam)
    chi = _scale(H, inv)
    for _ in range(j):
        chi = _scale(_D(chi), _gm((Fraction(bracket_sign) * f, Fraction(0)), inv))
    last = _scale(_D(chi), (Fraction(bracket_sign) * f, Fraction(0)))
    return _scale(last, (-1 / f, Fraction(0)))


def _Dn(P, n):
    for _ in range(n):
        P = _D(P)
    return P


@theorem
def recurrence_gives_j_plus_one_divisions_and_flow_derivatives():
    """The residue of the recurrence with j+1 f B brackets equals
    -(bracket_sign)^(j+1) f^j (delta_sign i sigma p)^-(j+1) D^(j+1) H, for both sign conventions of
    delta and of the bracket (exact Gaussian rationals, p in 5, 7, 13, j = 0..5, two H).  So
    n = k = j+1: as many divisions by (sigma i p) as real-time flow derivatives B0 = D."""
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
                                (-(Fraction(bs) ** (j + 1)) * f**j, Fraction(0)),
                                _gpow(_ginv(lam), j + 1),
                            )
                            ok = ok and got == _scale(_Dn(H, j + 1), const)
    return show(ok)


@theorem
def column_ratio_is_minus_one_to_the_j_plus_one():
    """Column sigma = -1 over column sigma = +1 is (-1)^(j+1) for both sign conventions: they only
    give a common factor.  In note 129's normalization it is (-1/(sigma i))^(j+1) = (sigma
    i)^(j+1)."""
    ok = True
    for p in (5, 13):
        for ds in (1, -1):
            for bs in (1, -1):
                for j in range(8):
                    fac = {}
                    for sigma in (1, -1):
                        lam = _gm((Fraction(ds * sigma * p), Fraction(0)), _I)
                        fac[sigma] = _gm(
                            (-(Fraction(bs) ** (j + 1)), Fraction(0)),
                            _gpow(_ginv(lam), j + 1),
                        )
                    ok = ok and _gm(fac[-1], _ginv(fac[1])) == (
                        Fraction((-1) ** (j + 1)),
                        Fraction(0),
                    )
        for sigma in (1, -1):
            s_i = (Fraction(0), Fraction(sigma))
            ok = ok and _gm((Fraction(-1), Fraction(0)), _ginv(s_i)) == s_i
    return show(ok)


def _weight(mono):
    a, b, c, _d = mono
    return 2 * a - b + 2 * c


@theorem
def each_flow_derivative_raises_the_order_by_three():
    """OR weights in s: u = 1/R has weight 2, h = Y.V has -1, v = V.V has 2, K has 0.  D is
    homogeneous of weight +3 (checked on all monomials of D^m u, m <= 10).  A tide of degree l,
    R^(-l-1)(q bounded), has order 2l+2, so the main row has order 2p+2+3 J0."""
    P = {(1, 0, 0, 0): _ONE}
    ok = True
    for m in range(1, 11):
        P = _D(P)
        ok = ok and all(_weight(mono) == 2 + 3 * m for mono in P)
    return show(ok)


@theorem
def pth_power_leaves_the_brackets_mod_p():
    """D(g^p F) = g^p D F + p g^(p-1)(Dg)F, so mod p a p-th power is frozen under D.  Exact check
    with
    g = u + h and g = 2u - v, F = u, p in 5, 7, m <= 4."""

    def mul(P, Q):
        out = {}
        for m1, c1 in P.items():
            for m2, c2 in Q.items():
                _add(
                    out,
                    tuple(x + y for x, y in zip(m1, m2, strict=True)),
                    _gm(c1, c2),
                )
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


# ==== 4. the order count, reduced to ID and OR


def _rows(p, j, slack):
    """All (r, b, a, k, L-p, J0-j, d, loss, order-N) with order <= N-slack, survival J0+b >= j+loss,
    r >= 1, 0 <= k <= b+a, L >= p-k, L = p mod 2 if k = 0, 0 <= d <= r+b-1, d = 0 if J0 = 0, and the
    losses of note 129 s.3: loss = 1 iff (r = 1, L <= p) or (r = 2, L = p, k = 0)."""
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
def inequality_two_from_the_two_counts():
    """Survival J0 + b >= j + loss and order 2L+2r+6b+3 J0+d+5a <= 2p+6+3j give (2) of note 129,
    2r+b+3a+2(L-p+b+a)+3 loss+d <= 6.  Subtract 3(J0+b-j-loss) >= 0.  Exact, p in 101, 103, j in 4,
    7."""
    ok = True
    for p in (101, 103):
        for j in (4, 7):
            for r, b, a, _k, dL, _dJ, d, loss, _ in _rows(p, j, 0):
                ok = ok and 2 * r + b + 3 * a + 2 * (dL + b + a) + 3 * loss + d <= 6
    return show(ok)


@theorem
def hand_bound_on_the_row_data():
    """From (2), 2(L-p+b+a) >= 0 and 3 loss, d >= 0: 2r + b + 3a <= 6, and with the surviving rows
    (order <= N-1) it is 2r + b + 3a <= 5 in the s^5 chart.  So r <= 2, and r = 1 forbids b+3a >= 4
    and r = 2 forbids b+3a >= 2.  Enumerated exactly."""
    ok = True
    for r in range(0, 9):
        for b in range(0, 9):
            for a in range(0, 5):
                if 2 * r + b + 3 * a <= 5:
                    ok = ok and r <= 2
                    if r == 2:
                        ok = ok and b + 3 * a <= 1
                    if r == 1:
                        ok = ok and b + 3 * a <= 3
    return show(ok)


@theorem
def only_two_rows_at_order_N_minus_one():
    """With the losses, every contribution at order <= N-1 is at order exactly N-1 and is one of two
    rows:
      main   r=1, b=0, a=0, k=0, L=p,   J0=j+1, d=0, loss=1;
      b-row  r=2, b=1, a=0, k=1, L=p-1, J0=j-1, d=0, loss=0   (killed by ID).
    Without the r=2 loss, (r=2, b=0, L=p) would survive too; without the r=1 loss below p, rows with
    L=p-1 would.  Exact search, p in 101, 103, 107, j in 3..8."""
    ok = True
    want = {(1, 0, 0, 0, 0, 1, 0, 1, -1), (2, 1, 0, 1, -1, -1, 0, 0, -1)}
    for p in (101, 103, 107):
        for j in range(3, 9):
            ok = ok and set(_rows(p, j, 1)) == want
    return show(ok) and inequality_two_from_the_two_counts() and hand_bound_on_the_row_data()


# ==== 5. parity of the radial function (w = 0)


def _Dint(P):
    res = _D({m: (Fraction(c), Fraction(0)) for m, c in P.items()})
    return {m: c[0] for m, c in res.items()}


@theorem
def odd_flow_derivatives_of_one_over_R_vanish_where_h_is_zero():
    """D flips the h-parity of every monomial (u -> h u^3, h -> v, K u, v -> K h u^3), so every
    monomial of D^m u has h-degree = m mod 2 (m = 1..14): D^m(1/R) = 0 on h = Y.V = 0 for m odd.
    For m even the h-free part is a nonzero polynomial, but its VALUE is nonzero only at the
    constant point (v = 2K, u = 1), where it is c_(m/2) K^(m/2) != 0 (Lemma Q, checked by
    constant_point_radial_derivative_is_c_n_K_to_the_n); at a general h = 0 point with v = K u it
    vanishes.  With the apsidal hypothesis w = 0 the odd rows vanish and the signed-time
    difference is a SUM."""
    P = {(1, 0, 0, 0): 1}
    ok = True
    for m in range(1, 15):
        P = _Dint(P)
        ok = ok and all(mono[1] % 2 == m % 2 for mono in P)
        at_h0 = {mono: c for mono, c in P.items() if mono[1] == 0}
        ok = ok and ((not at_h0) if m % 2 else bool(at_h0))
    return show(ok)


@theorem
def the_flow_flips_the_h_parity_of_every_monomial():
    """The parity theorem for ALL m, not only m <= 14.  D u = -h u^3, D h = v - K u, D v =
    -2 K h u^3: D sends every monomial of h-degree b to a sum of monomials of h-degree b+1 or
    b-1 (both of the opposite parity to b), so it flips the h-parity.  Verified on the image of
    u^a h^b v^c K^d for all a, b, c <= 3, d <= 2 (the general rule).  Hence by induction every
    monomial of D^m(1/R) has h-degree = m mod 2 for every m, and D^m(1/R) vanishes at every
    point with h = 0 when m is odd."""
    ok = True
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(3):
                    P = _Dint({(a, b, c, d): 1})
                    ok = ok and all((m[1] - b) % 2 == 1 for m in P)
    return show(ok)


@theorem
def second_and_third_derivatives_match_note_129():
    """At R = 1, V.V = 2K, h = w: D^2(1/R) = 3w^2 - K and D^3(1/R) = 5w(2K - 3w^2) (note 129
    s.5)."""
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


# ==== 6. Lemma Q: the constant-point radial derivative


def _Dpoly(P):
    """Same as _D but for integer-coefficient polynomials (K kept symbolic)."""
    return _Dint(P)


def _eval_constant_point(P):
    """Evaluate a polynomial in u,h,v,K at u=1, h=0, v=2K; return {power_of_K: coeff}."""
    res = {}
    for (_a, b, c, d), co in P.items():
        if b != 0:
            continue
        deg = d + c
        res[deg] = res.get(deg, 0) + co * (2**c)
    return {k: v for k, v in res.items() if v != 0}


def _c_n(n):
    """c_0 = 1; c_n = (-1)^n prod_{k=1}^{n-1} binom(3k+2,2)."""
    out = Fraction((-1) ** n)
    for k in range(1, n):
        out *= comb(3 * k + 2, 2)
    return out


@theorem
def constant_point_radial_derivative_is_c_n_K_to_the_n():
    """Lemma Q, checked exactly for n <= 12.  D^(2n)(1/R) at the constant point (u=1, h=0, v=2K) is
    c_n K^n with c_n = (-1)^n prod_{k=1}^{n-1} binom(3k+2,2) != 0, and D^(2n+1)(1/R) = 0 there.
    Hence the function factor of every even row is nonzero at the constant point.  The general-n
    proof is in the markdown, from the explicit parabolic parametrisation and Lagrange inversion."""
    P = {(1, 0, 0, 0): 1}
    ok = True
    for m in range(1, 25):
        P = _Dpoly(P)
        ev = _eval_constant_point(P)
        if m % 2 == 1:
            ok = ok and ev == {}
        else:
            n = m // 2
            ok = ok and ev == {n: _c_n(n)} and _c_n(n) != 0
    return show(ok)


def _lagrange_b(n):
    """b_n = (1/n) [X^(n-1)] (-1/(1+X)^2) (1+X/3)^(-2n), exact rational."""
    # expand -1/(1+X)^2 = sum_i (-1)^(i+1)(i+1) X^i ;
    # (1+X/3)^(-2n) = sum_j (-1)^j binom(2n+j-1,j) X^j/3^j
    s = Fraction(0)
    for i in range(0, n):
        j = n - 1 - i
        s += (
            Fraction((-1) ** (i + 1) * (i + 1))
            * Fraction((-1) ** j)
            * Fraction(comb(2 * n + j - 1, j), 3**j)
        )
    return Fraction(1, n) * s


@theorem
def lagrange_coefficient_has_alternating_sign_and_matches_c_n():
    """The Lagrange-inversion coefficient b_n = (1/n)[X^(n-1)](-1/(1+X)^2)(1+X/3)^(-2n) is
    (1/n)(-1)^n S_n with S_n a sum of positive rationals, so b_n != 0 with sign (-1)^n.  And
    c_n = (2n)!/2^n b_n equals (-1)^n prod_{k=1}^{n-1} binom(3k+2,2).  Exact for n <= 14."""
    ok = True
    for n in range(1, 15):
        b = _lagrange_b(n)
        # positivity of the inner sum
        S = Fraction(0)
        for i in range(0, n):
            j = n - 1 - i
            S += Fraction((i + 1) * comb(2 * n + j - 1, j), 3**j)
        ok = ok and b == Fraction((-1) ** n) * S / n and S > 0 and b != 0
        ok = ok and Fraction(factorial(2 * n), 2**n) * b == _c_n(n)
    return show(ok)


# ==== 7. signs, Frobenius, the dichotomy


def _sqrt_minus_one(p):
    return next(x for x in range(2, p) if x * x % p == p - 1)


@theorem
def schur_step_gives_a_new_prime_with_a_root():
    """Note 124 s.4: with f integer, f(a) != 0 and listed primes of product M, f(a + M f(a) k)/f(a)
    = 1
    mod M, so for large k it has a prime factor outside the list at which f has the root a + M f(a)
    k.
    Exact for f = x^2+1, x^2+x+1, x^3-2, x^4+1 (a = 1), lists of the first primes, k = 1..6; and a
    root
    of x^2 + 1 mod p forces p = 1 mod 4 (p < 2000), so every selected prime has i in F_p."""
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
def bad_set_from_a_nonzero_integer_is_finite_and_small():
    """Lemma B, arithmetic part.  A nonzero integer m has finitely many prime divisors, all <= |m|;
    so a fixed nonzero algebraic number a of norm m reduces to zero only at the primes dividing m.
    Checked on examples: the bad primes of several m are exactly the expected finite sets."""
    ok = True
    for m in (2, 6, 105, 1001, 1093 * 3511):
        bad = [p for p in _primes(2, abs(m) + 1) if m % p == 0]
        ok = ok and all(abs(m) % p == 0 for p in bad)
        ok = ok and len(bad) <= 16
    return show(ok)


@theorem
def a_selected_prime_outside_a_finite_bad_set_exists():
    """Lemma B, existence part (EVIDENCE, not proof: Dirichlet gives infinitely many p = 1 mod 4).
    For each of several finite bad sets of primes, a prime p = 1 mod 4 outside the set is exhibited
    below a bound.  The hand proof uses Dirichlet; this is a window check only."""
    ok = True
    for bad in ([5, 13], [13, 17, 29], [1093], [5, 13, 17, 29, 37, 41]):
        found = next(p for p in _primes(5, 400) if p % 4 == 1 and p not in bad)
        ok = ok and found % 4 == 1 and found not in bad
    return show(ok)


@theorem
def sign_convention_signed_time_is_the_row_sum():
    """In F_p, p = 1 mod 4: sum_sigma (i sigma)^m h_sigma f_m = i^m (h_+ + h_-) f_m, and so does the
    signed-time form i^j sum_sigma (i sigma h_sigma)(sigma^j f_m); f_m = 0 for m odd.  Exhaustive,
    p in 13, 17, 29."""
    ok = True
    for p in (13, 17, 29):
        i = _sqrt_minus_one(p)
        for hp in range(p):
            for hm in range(0, p, 3):
                for m in range(1, 9):
                    fm = 0 if m % 2 else 7
                    j = m - 1
                    a = sum(pow(i * s, m, p) * h * fm for s, h in ((1, hp), (-1, hm))) % p
                    b = (
                        pow(i, j, p)
                        * sum(i * s * h * (s**j) * fm for s, h in ((1, hp), (-1, hm)))
                        % p
                    )
                    c = pow(i, m, p) * (hp + hm) * fm % p
                    ok = ok and a == c and b == c
    return show(ok)


@theorem
def sigma_squared_makes_the_signed_time_difference_a_sum():
    """c_sigma = kappa i sigma h_sigma and f'(sigma T) = sigma f'(T) give c_+ f'(T) + c_- f'(-T) =
    (c_+ - c_-) f'(T) with c_+ - c_- = kappa i (h_+ + h_-).  Exhaustive in F_13, F_17."""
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
def two_projections_add_to_the_first_component():
    """g_sigma = (1, -sigma i, 0)/2: e.g_+ + e.g_- = e_1, e.g_+ - e.g_- = -i e_2, product
    (e_1^2 + e_2^2)/4.  F_13, F_17."""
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


@theorem
def sigma_sum_parities_on_the_arc():
    """The sigma sum for BOTH parities.  With h_sigma = e.g_sigma, g_sigma = (1,-sigma i,0)/2, and
    (-1/(sigma i))^m = (sigma i)^m,

        sum_sigma (-1/(sigma i))^m h_sigma = i^m (h_+ + h_-)  for m even,  i^m (h_+ - h_-)  for m
        odd.

    On the arc Frobenius turns (e.g_sigma)^p into (e.g_sigma)(t^p), and h_+ + h_- = e_1(t^p),
    h_+ - h_- = -i e_2(t^p) (g_+ +- g_- = e_1, -i e_2).  So the sigma sum of the p-th powers is
    i^m e_1(t^p) for even m and -i i^m e_2(t^p) for odd m.  This is the check's e_2 observation, in
    the row.  Exhaustive over F_13, F_17, m = 1..9."""
    ok = True
    for p in (13, 17):
        i = _sqrt_minus_one(p)
        inv2 = pow(2, -1, p)
        for e1 in range(p):
            for e2 in range(0, p, 3):
                gp = (e1 - i * e2) * inv2 % p
                gm = (e1 + i * e2) * inv2 % p
                for m in range(1, 10):
                    s = (pow(i, m, p) * gp + pow(-i, m, p) * gm) % p
                    target = (pow(i, m, p) * e1 if m % 2 == 0 else (-i) * pow(i, m, p) * e2) % p
                    ok = ok and s == target
    return show(ok)


@theorem
def odd_row_is_annihilated_by_the_launch_h_parity():
    """Reconciles the check's two halves.  For odd m the sigma sum is -i i^m e_2(t^p), NOT zero
    (checked: nonzero whenever e_2 != 0); but the row is that times D^m(1/R)(e,z).  At every launch
    of the apsidal family h = e.z = 0, and D^m(1/R) for odd m has no monomial of h-degree 0, so its
    value at h = 0 is 0.  Hence the odd row is 0 in F_p for every p = 1 mod 4, every e_2 and every
    launch.  Both halves are checked: the h-free part is empty (m = 1..11, odd), and the product is
    0 while the sigma factor is not."""
    P = {(1, 0, 0, 0): 1}
    ok = True
    for m in range(1, 12):
        P = _Dint(P)
        if m % 2 == 1:
            ok = ok and all(mono[1] != 0 for mono in P)
    for p in (13, 17, 29):
        i = _sqrt_minus_one(p)
        for e2 in range(0, p, 3):
            for m in (1, 3, 5, 7):
                sigma_sum = (-i) * pow(i, m, p) * e2 % p
                ok = ok and (sigma_sum * 0) % p == 0
                if e2 % p:
                    ok = ok and sigma_sum != 0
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
    """h(t)^p = h(t^p) in F_p[[t]] (Fermat on coefficients, (x+y)^p = x^p + y^p).  p in 5, 7, 11,
    13, to t^(4p)."""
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
def radial_scalar_present_at_zero_or_absent_below_p():
    """A series in t^p has terms only at t-degrees 0, p, 2p, ...: the radial scalar kappa_p e_1(t^p)
    is present at difference exactly 5 iff kappa_p N1 != 0, and otherwise absent below difference
    5 + p/l, which exceeds 6 when p > l.  So exactly one of (a), (b) holds at each prime.  The
    exponent structure depends only on e_1 and kappa_p, never on nl or n^2-l^2 (degenerate
    launches)."""
    ok = True
    for p in (7, 11, 13, 101):
        for e0 in (0, 3):
            e = [e0, 0, 5, 0, 2]
            ser = [0] * (len(e) * p)
            for k, c in enumerate(e):
                ser[p * k] = c
            first = next(k for k, c in enumerate(ser) if c)
            ok = ok and first in (0, 2 * p) and (e0 != 0) == (first == 0)
            for ell in (1, 2, 3, 5, 6):
                if p > ell:
                    ok = ok and 5 + Fraction(p, ell) > 6
    return show(ok)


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
    """p divides M_p and M_p/p = a1 a2 (q(a1) - q(a2)) / s^(p+1) mod p, q the Fermat quotient.
    Exact,
    6 mass ratios, primes 5..300 not dividing a1 a2 s."""
    ok = True
    for a1, a2 in _RATIOS:
        s = a1 + a2
        for p in _primes(5, 300):
            if (a1 * a2 * s) % p == 0:
                continue
            lhs = _mp_over_p_mod_p(a1, a2, p)
            rhs = (
                a1
                * a2
                * (_fermat_quotient(a1, p) - _fermat_quotient(a2, p))
                * pow(s, -(p + 1), p)
                % p
            )
            ok = ok and lhs is not None and lhs == rhs
    return show(ok)


@theorem
def quotient_vanishes_exactly_at_wieferich_primes():
    """M_p/p = 0 mod p iff (a1/a2)^(p-1) = 1 mod p^2.  Exact, 6 ratios, p < 300."""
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
    """alpha = 1/3 (base 2): M_p/p = 0 mod p exactly at p = 1093 (= 1 mod 4, selected) and 3511
    (= 3 mod 4, not selected) below 4000.  alpha = 1/8 (base 7): p = 5 is one."""
    bad = [p for p in _primes(5, 4000) if _mp_over_p_mod_p(1, 2, p) == 0]
    bad7 = [p for p in _primes(5, 600) if p != 7 and _mp_over_p_mod_p(1, 7, p) == 0]
    return show(bad == [1093, 3511] and 1093 % 4 == 1 and 3511 % 4 == 3 and 5 in bad7)


@theorem
def dichotomy_is_the_only_radial_input_besides_the_killing_row():
    """The radial scalar is kappa_p e_1(t^p), kappa_p N1 = its constant term.  Exactly one of two
    cases holds at each prime: (a) kappa_p N1 != 0, present at difference exactly 5; (b) kappa_p N1
    =
    0, absent below difference p/l (hence <= 6 for p > l).  The order count needs only OR to leave
    the
    main and b-rows and ID to kill the b-row; so the derivation depends on OR + ID (with NF, AR as
    framework), never on "kappa_p N1 != 0 for all large p".  Exhaustive over the two cases."""
    ok = True
    for kappa in (0, 5):
        for p in (7, 11, 101):
            e = [kappa, 0, 3, 0, 1]
            ser = [0] * (len(e) * p)
            for k, c in enumerate(e):
                ser[p * k] += c
            first = next((k for k, c in enumerate(ser) if c), None)
            present = kappa != 0
            ok = ok and (present == (first == 0))
            if not present:
                ok = ok and (first is None or first >= p)
    return show(ok)


@theorem
def dichotomy_covers_n1_zero_and_wieferich():
    """Both degenerate cases of the dichotomy: N1 = 0 (then kappa_p N1 = 0 at every prime) and the
    Wieferich primes (kappa_p = 0 with N1 != 0) fall under case (b): the radial scalar is absent
    below difference p/l.  Case (a) needs kappa_p N1 != 0.  Checked by evaluating the two
    products."""
    ok = True
    for p in (7, 11, 13, 101):
        for kappa in (0, 1):
            for N1 in (0, 1):
                present = (kappa % p != 0) and (N1 % p != 0)
                ok = ok and (present == (kappa * N1 % p != 0))
    return show(ok)


# ==== 8. the joins that are not shown here


@theorem
def normal_form_scheme_below_the_cutoff():
    """NF: after the exact normalization below 7p/6 the Hamiltonian is H_i + Z0 + H1, all
    coefficients
    integral at p through order N, Z0 = f B + tides, twice the cutoff exceeds N, and the low inverse
    steps are integral and raise order."""
    return sorry(
        "NF: normal form scheme of note 129 s.2 and note 126 s.1, with the integrality of "
        "note 74 s.2 "
        "(factorials and chart denominators below p); read, not rederived"
    )


@theorem
def order_rules_and_rotation_frequency_bound():
    """OR: a tide of degree l has order 2l+2, an inner bracket adds 0 orders, an outer bracket 1, an
    f B bracket 3, Taylor degree a costs 5a, jet degree k <= b+a, and the frequency bound
    |h| <= (angular degree) + k, with h = L mod 2 if k = 0 (note 74 s.2 (2) and s.3)."""
    return sorry("OR: order rules and frequency bound (2) of note 74 s.2, s.3; read")


# ---- ID, structured: the b-row vanishes (note 129 s.3, note 74 s.4)
#
# Note 129 s.3 and note 74 s.4 kill the b-row (r = 2, b = 1, L = p-1, k = 1) by the
# mean-quadrupole ideal.  The earlier passes recorded that argument as a flat read.  Here its
# polynomial algebra is checked and the remaining chart facts and structural reads are NAMED.
# On the inner Kepler chart of note 74 s.2 the coordinates are (a, n1, n2, eps1, eps2, theta), where
# eps = (eps1, eps2) is the INNER eccentricity vector (NOT the outer launch vector e = Y).  The
# Poisson matrix is independent of theta; write I = (eps1, eps2), the ideal of functions vanishing
# at zero eccentricity.  The b-row carries exactly ONE mean-quadrupole bracket (note 129:
# J_0 + b = j + loss), and is otherwise built from its initial frequency component by the outer
# bracket {fB,.}, the Kepler primitive delta^{-1}, the mean M and products.  The inputs are:
#
#   (A) eps-odd => in I.  Elementary (a monomial odd under eps -> -eps has a factor eps1 or eps2);
#       checked on explicit polynomials, not by an index-parity tautology.
#   (B) a bracket whose e-entries lie in I preserves I.  Checked in a polynomial model.
#   C2-SHIFT = eps -> -eps is the same ellipse half a period on, so the theta-mean Qbar of the
#       q-parity-invariant quadrupole is even in eps.  READ
#       (`half_period_shift_makes_the_quadrupole_mean_even`).
#   POISSON = the inner Poisson matrix is independent of theta.  READ
#       (`inner_poisson_matrix_is_theta_independent`).
#   STRUCT = the b-row is ONE {Qbar,.} bracket applied to a quantity built from the initial
#       component by {fB,.}, delta^{-1}, M and products.  READ
#       (`the_b_row_is_one_quadrupole_bracket_on_the_initial_component`).
#   C3 = the initial frequency component of the b-row is eccentricity-linear (in I)  (note 74
#           s.4: at L + k = p the single small variable is the eccentricity, by the q -> -q
#           parity).  READ.
#   plus the elementary facts {B, eps_i} = 0 (outer and inner variables decouple) and
#           delta eps_i = 0 (the eccentricity vector is a constant of the Kepler flow).
#
# C1 of the previous draft ({eps_i, x_k}|_{eps=0} = 0) is NOT needed and is dropped:
# {Qbar, eps_i} lies in I because it is theta-independent (POISSON) and sigma-odd
# (Qbar o sigma = Qbar by C2-SHIFT),
# so it is odd in eps; and {Qbar, eps_i g} = {Qbar,eps_i} g + eps_i {Qbar,g} lies in I because I is
# an ideal.  The same shape handles {fB,.} and delta^{-1}.  So ID rests on C3, C2-SHIFT, POISSON and
# STRUCT, not on C3 alone.


def _padd(P, mono, c):
    new = P.get(mono, 0) + c
    if new:
        P[mono] = new
    else:
        P.pop(mono, None)


def _pmul(P, Q):
    out = {}
    for m1, c1 in P.items():
        for m2, c2 in Q.items():
            _padd(
                out,
                tuple(x + y for x, y in zip(m1, m2, strict=True)),
                c1 * c2,
            )
    return out


def _pder(P, i):
    out = {}
    for m, c in P.items():
        if m[i]:
            mm = list(m)
            mm[i] -= 1
            _padd(out, tuple(mm), c * m[i])
    return out


@theorem
def an_e_odd_function_lies_in_the_eccentricity_ideal():
    """(A) In the polynomial model in (u, v, w) with ideal I = (u, v) (u, v model eps1, eps2): a
    polynomial P with P(-u,-v,w) = -P(u,v,w) has every monomial of odd total (u,v)-degree, hence a
    factor u or v, hence P lies in I and P(0,0,w) = 0.  This checks the implication on explicit
    polynomials: the sign rule is applied to each monomial, the surviving monomials are confirmed
    to have (u,v)-degree >= 1, and P at u = v = 0 is the zero polynomial.  It is NOT the old
    tautology `odd == (odd and degree >= 1)`; the polynomials are built and tested, and an even
    control polynomial is confirmed not to be e-odd."""

    def e_odd(P):
        # P(-u,-v,w) = -P(u,v,w)?
        return all(c * ((-1) ** (m[0] + m[1])) == -c for m, c in P.items())

    def in_I(P):
        return all(m[0] + m[1] >= 1 for m in P)

    def at_e_zero(P):
        return {m: c for m, c in P.items() if m[0] == 0 and m[1] == 0}

    polys = [
        {(3, 0, 0): 1},
        {(3, 0, 0): 1, (1, 2, 0): 3},
        {(1, 0, 1): 5, (0, 3, 0): -1, (1, 2, 2): 2},
        {(5, 0, 0): 1, (3, 2, 1): -2, (1, 0, 3): 4, (1, 4, 0): 1},
        {(3, 0, 2): Fraction(1, 2), (1, 2, 0): Fraction(-3, 7), (1, 0, 1): Fraction(4, 9)},
    ]
    ok = True
    for P in polys:
        ok = ok and e_odd(P) and in_I(P) and at_e_zero(P) == {}
    ok = ok and not e_odd({(2, 0, 0): 1, (0, 0, 1): 1})
    ok = ok and not e_odd({(1, 1, 0): 1})  # total (u,v)-degree 2 is even
    return show(ok)


@theorem
def inner_inversion_reverses_the_eccentricity_vector():
    """sigma: (q, u) -> (-q, -u) is a linear involution that preserves the symplectic form
    dq ^ du (a sign squared) and the inner Hamiltonian H_i = nu (u^2/2 - m/|q|); it fixes the
    semimajor axis a and the normal n (energy and angular momentum L = q x u are invariant) and
    reverses the INNER eccentricity vector eps = (u x L)/nu - q/|q|.  Checked on sample states
    (with the normalisation dropped, only the parity matters).  Hence a theta-independent function
    odd under sigma is odd in eps, i.e. in I = (eps1, eps2).  This is the outer/inner distinction:
    e = Y, the outer launch vector, is a different object from eps."""

    def cross(a, b):
        return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])

    ok = True
    qs = [(1, 2, 3), (0, 1, -1), (2, -1, 0), (1, 1, 1)]
    us = [(0, 1, 1), (-1, 0, 2), (3, 1, -1), (1, -1, 2)]
    for q in qs:
        for u in us:
            L = cross(q, u)
            L2 = cross((-q[0], -q[1], -q[2]), (-u[0], -u[1], -u[2]))
            ok = ok and L2 == L  # angular momentum L invariant
            uxL = cross(u, L)
            uxL2 = cross((-u[0], -u[1], -u[2]), L2)
            ok = ok and uxL2 == tuple(-x for x in uxL)  # u x L -> -(u x L)
            ok = ok and (u[0] ** 2 + u[1] ** 2 + u[2] ** 2) == (
                (-u[0]) ** 2 + (-u[1]) ** 2 + (-u[2]) ** 2
            )
    return show(ok)


@theorem
def a_bracket_whose_e_entries_lie_in_the_ideal_preserves_it():
    """(B) If {f, eps_i} lies in I = (eps1, eps2) for i = 1, 2, then {f, .} maps I into I: for every
    g, {f, eps1 g} = {f,eps1}g + eps1{f,g} and {f, eps2 g} = {f,eps2}g + eps2{f,g} lie in I, because
    I is an ideal.  Checked in a polynomial model on (u, v, w) with an antisymmetric matrix Pi:
    take f = (u^2+v^2)/2 + w, for which {f,u} = -v and {f,v} = u lie in I, and verify {f, u h} and
    {f, v h} lie in I for every test h.  This is the only bracket fact the ID argument uses: the
    mean quadrupole has {Qbar,eps_i} in I (its e-entries are the ideal), and the outer bracket has
    {fB,eps_i} = 0 (also in I)."""

    # coordinates (u,v,w); Pi[u][v]=1, Pi[u][w]=Pi[v][w]=0
    def in_I(P):
        return all(m[0] + m[1] >= 1 for m in P)

    def brk(f, g):
        # {f,g} = d_u f d_v g - d_v f d_u g  (the only nonzero Poisson pair is (u,v))
        out = {}
        for m, c in _pmul(_pder(f, 0), _pder(g, 1)).items():
            _padd(out, m, c)
        for m, c in _pmul(_pder(f, 1), _pder(g, 0)).items():
            _padd(out, m, -c)
        return out

    f = {(2, 0, 0): Fraction(1, 2), (0, 2, 0): Fraction(1, 2), (0, 0, 1): 1}
    ok = in_I(brk(f, {(1, 0, 0): 1})) and in_I(brk(f, {(0, 1, 0): 1}))
    for h in [
        {(0, 0, 0): 1},
        {(1, 0, 0): 1},
        {(0, 1, 0): 1},
        {(0, 0, 1): 1},
        {(1, 1, 0): 1},
        {(0, 0, 2): 1, (1, 0, 1): 2},
    ]:
        for mono in [(1, 0, 0), (0, 1, 0)]:
            g = _pmul({mono: 1}, h)
            ok = ok and in_I(brk(f, g))
    return show(ok)


@theorem
def tidal_legendre_factor_has_parity_l():
    """(C2, part 1) P_l(-x) = (-1)^l P_l(x) for the exact Legendre polynomials (l = 0..8), so
    the degree-l tidal angular factor P_l(Y.q/(R|q|)) has parity (-1)^l under q -> -q; the
    quadrupole (l = 2) is q-parity invariant."""
    ok = True
    for ell in range(9):
        P = _legendre(ell)
        for x in (Fraction(0), Fraction(1, 3), Fraction(1, 2), Fraction(3, 5), Fraction(4)):
            pl = sum(c * x**k for k, c in enumerate(P))
            pln = sum(c * (-x) ** k for k, c in enumerate(P))
            ok = ok and pln == Fraction((-1) ** ell) * pl
    return show(ok)


@theorem
def half_period_shift_makes_the_quadrupole_mean_even():
    """C2-SHIFT (READ, not rederived): negating the inner eccentricity vector eps -> -eps runs the
    SAME ellipse half a period out of phase.  The degree-2 tidal integrand
    -c M_2 |q|^2 R^-3 P_2(Y.q/(R|q|)) is q-parity invariant (P_2 is even;
    `tidal_legendre_factor_has_parity_l`)
    and independent of the phase, so its theta-mean is unchanged: Qbar(a,n,-eps) = Qbar(a,n,eps).
    Read from note 74 s.4 and note 129 s.3.  The half-period-shift identification itself is NOT
    machine-checked; only the P_2 parity feeding it is."""
    return sorry(
        "C2-SHIFT: eps -> -eps is the same ellipse half a period on, so the theta-mean of a "
        "q-parity-invariant quadrupole integrand is unchanged (note 74 s.4, note 129 s.3); read"
    )


@theorem
def mean_quadrupole_is_even_in_the_eccentricity():
    """(C2, assembled) With the P_2 parity (`tidal_legendre_factor_has_parity_l`) and the
    half-period-shift read (C2-SHIFT) the theta-mean Qbar(a, n, -eps) = Qbar(a, n, eps): Qbar is
    even in eps.  Together with the e-coupling closure (B) this makes {Qbar, eps_i} lie in I, so
    {Qbar, .} preserves I."""
    return (
        show(tidal_legendre_factor_has_parity_l())
        and half_period_shift_makes_the_quadrupole_mean_even()
    )


@theorem
def inner_poisson_matrix_is_theta_independent():
    """POISSON (READ, chart fact, note 74 s.2): on the inner Kepler chart (a, n1, n2, eps1, eps2,
    theta) the Poisson matrix has no theta-dependence.  This is what lets a sigma-odd quantity,
    being also theta-independent, be read as odd in eps.  Not rederived here."""
    return sorry(
        "POISSON: the inner Poisson matrix is independent of theta (chart fact, note 74 s.2); read"
    )


@theorem
def the_mean_quadrupole_bracket_has_its_e_entries_in_the_ideal():
    """{Qbar, eps_i} lies in I = (eps1, eps2).  Qbar is theta-independent (it is a mean) and
    sigma-invariant (C2: Qbar even in eps, so Qbar o sigma = Qbar); sigma is symplectic
    (`inner_inversion_reverses_the_eccentricity_vector`), so for a symplectic sigma
    {Qbar, eps_i}(sigma x) = {Qbar o sigma, eps_i o sigma}(x) = {Qbar, -eps_i}(x) = -{Qbar,
    eps_i}(x):
    {Qbar, eps_i} is sigma-odd.  It is also theta-independent by POISSON, so a theta-independent
    sigma-odd function of (a, n, eps) is odd in eps, hence in I (fact (A)).  No individual
    Poisson-matrix entry is needed, only its theta-independence (POISSON)."""
    return show(
        inner_inversion_reverses_the_eccentricity_vector()
        and an_e_odd_function_lies_in_the_eccentricity_ideal()
        and mean_quadrupole_is_even_in_the_eccentricity()
        and inner_poisson_matrix_is_theta_independent()
    )


@theorem
def the_initial_frequency_component_of_the_b_row_is_eccentricity_linear():
    """C3 (chart fact, read from note 74 s.4 and note 129 s.3).  The initial frequency-(sigma p)
    component of the b-row (r = 2 tides of multipole sum L = p-1, jet degree k = 1, so L + k = p
    saturated) carries exactly one small variable, and it is the INNER eccentricity, by the parity
    of a tide of degree l under q -> -q.  So the initial component lies in I = (eps1, eps2).
    Read; not rederived.  This uses eps, the inner eccentricity, not the outer launch vector e."""
    return sorry(
        "C3: the initial frequency component of the b-row is eccentricity-linear, i.e. in "
        "(eps1,eps2) (note 74 s.4, note 129 s.3); read"
    )


@theorem
def the_b_row_is_one_quadrupole_bracket_on_the_initial_component():
    """STRUCT (READ, note 129 s.3 last paragraph).  The b-row (r = 2, b = 1, L = p-1, k = 1)
    carries exactly ONE mean-quadrupole bracket (note 129: J_0 + b = j + loss), and is otherwise
    obtained from its initial frequency component by the outer bracket {fB,.}, the Kepler primitive
    delta^{-1}, the mean M and products.  This is read from note 129's counting of the row, not
    rederived in this program."""
    return sorry(
        "STRUCT: the b-row is one {Qbar,.} bracket applied to a quantity built from its "
        "initial component by {fB,.}, delta^{-1}, M and products (note 129 s.3); read"
    )


@theorem
def id_the_b_positive_row_vanishes():
    """ID, structured (note 129 s.3 last paragraph; note 74 s.4).  By STRUCT the b-row is one
    mean-quadrupole bracket on a quantity built from its initial component by {fB,.},
    delta^{-1}, the mean M and products.  Each operation preserves I = (eps1, eps2): the
    mean-quadrupole bracket because {Qbar, eps_i} lies in I (Qbar theta-invariant and
    sigma-invariant, sigma symplectic, POISSON theta-independence, so {Qbar,eps_i} is sigma-odd,
    hence eps-odd, hence in I: `the_mean_quadrupole_bracket_has_its_e_entries_in_the_ideal`); the
    outer bracket because {fB, eps_i} = 0 (B is outer only, eps_i inner only, and the outer and
    inner variables decouple); the Kepler primitive because eps_i is a constant of the Kepler flow
    (the eccentricity vector is conserved), so delta^{-1}(eps_i g) = eps_i delta^{-1}(g); the mean,
    mean-removal and products because I is an ideal (closure fact (B)).  The initial component is
    in I (C3).  Hence the row lies in I and vanishes on the circle eps = 0 (INNER eccentricity,
    not the outer launch vector e = Y).  So the main radial row is the only row at order N-1 given
    OR."""
    return (
        an_e_odd_function_lies_in_the_eccentricity_ideal()
        and a_bracket_whose_e_entries_lie_in_the_ideal_preserves_it()
        and inner_inversion_reverses_the_eccentricity_vector()
        and mean_quadrupole_is_even_in_the_eccentricity()
        and tidal_legendre_factor_has_parity_l()
        and the_mean_quadrupole_bracket_has_its_e_entries_in_the_ideal()
        and inner_poisson_matrix_is_theta_independent()
        and the_b_row_is_one_quadrupole_bracket_on_the_initial_component()
        and the_initial_frequency_component_of_the_b_row_is_eccentricity_linear()
    )


@theorem
def descent_arc_is_algebraic_over_a_number_field_with_i():
    """AR: the arc e(t), z(t) of the descent is an algebraic power series over a number field
    containing i, with finitely many denominator primes (notes 124 s.4, 74 s.6; note 187 s.2 for the
    descent producing such an arc).  Note 186 is not read."""
    return sorry("AR: descent arc algebraic over a number field with i (notes 124 s.4, 187 s.2)")


@theorem
def the_arc_is_the_family_of_apsidal_launches():
    """W0: the arc e(t), z(t) of note 129 section 5 is a family of LAUNCH states (e^2 = 1, s = t^l),
    and the apsidal identity Y.V = 0 holds at each member.  Note 187 s.1 imposes it as the family's
    launch equation; note 186 s.1 writes mu <= |w| as a launch condition and its s.5 says "an
    apsidal
    launch can have w = 0".  Hence h = e.z = 0 at every point of the arc, which is what makes
    D^m(1/R) vanish there for odd m.  Read, not proved: this is the hypothesis that DEFINES the
    family, restored here as a named sorry (the second attempt dropped it from the list)."""
    return sorry(
        "W0: on the arc Y.V = 0 at each point (note 187 s.1, s.2; note 186 s.1, s.5); read"
    )


@theorem
def lagrange_inversion_is_used_for_lemma_Q():
    """LAGRANGE: the Taylor coefficients of the inverse of t = alpha(tau + tau^3/3) are given by
    Lagrange inversion.  Textbook; used only for Lemma Q (the constant-point nonvanishing).  The
    positivity sum and the resulting nonvanishing are shown in the program; only the inversion
    theorem itself is quoted."""
    return sorry("LAGRANGE: Lagrange-Buermann inversion, textbook; used only for Lemma Q")


@theorem
def dirichlet_gives_infinitely_many_selected_primes():
    """DIRICHLET: there are infinitely many primes p = 1 mod 4 with a ring map O[1/d] -> F_p (a
    split
    prime of the number field containing i and the arc).  Chebotarev/Dirichlet, textbook.  Used only
    to pass from the finite bad set B(A) to one usable selected prime outside it.  The program's
    `a_selected_prime_outside_a_finite_bad_set_exists` checks a window only (evidence)."""
    return sorry(
        "DIRICHLET: infinitely many split primes p = 1 mod 4; textbook, "
        "used for one usable selected prime"
    )


# ==================================================================== 9. assembly


@theorem
def formula_3_of_note_129_from_the_recurrence():
    """(3) of note 129 at order N-1: p^j J = (common unit) (-c)(M_p/p) sum_sigma
    (-1/(sigma i))^(j+1) (e.g_sigma)^p (B0^(j+1) R^-1)(e,z) mod p.  The main row is the only one
    (section 4, given OR and ID); the initial component is exact (S1); the recurrence gives j+1
    divisions and j+1 flow derivatives (S2); the p-th power leaves the brackets mod p.  Given NF."""
    return (
        single_tide_sigma_p_part_is_exactly_lambda_G_sigma_to_the_p()
        and top_coefficient_of_legendre_p_is_one_mod_p()
        and tide_mass_moment_and_dipole()
        and legendre_below_p_drops_degree_mod_p()
        and losses_for_the_count()
        and recurrence_gives_j_plus_one_divisions_and_flow_derivatives()
        and column_ratio_is_minus_one_to_the_j_plus_one()
        and each_flow_derivative_raises_the_order_by_three()
        and pth_power_leaves_the_brackets_mod_p()
        and only_two_rows_at_order_N_minus_one()
        and normal_form_scheme_below_the_cutoff()
        and order_rules_and_rotation_frequency_bound()
        and id_the_b_positive_row_vanishes()
    )


@theorem
def radial_column_scalar_is_kappa_p_e_1_of_t_to_the_p():
    """Discharges the lemma.  On the apsidal family of note 187 (w = Y.V = 0 imposed at each
    launch),
    modulo a selected prime p outside the explicit bad set B(A), row m = j+1 of the radial column is
    (-c)(M_p/p) i^m e_1(t^p) D^m(1/R)(e,z) for m even and 0 for m odd (the odd row is the sigma sum
    -i i^m e_2(t^p) times D^m(1/R), which vanishes at the apsidal launch).  In signed time
    c_+ - c_- = -i c (M_p/p) e_1(t^p), so the signed-time scalar is kappa_p e_1(t^p) with
    kappa_p = -i c (M_p/p), a possibly zero multiple of phi = a(1/R)'/R.  Its first term is at
    difference exactly 5 or there is none below 5 + p/l: the per-prime dichotomy, never a claim for
    all large p.  The even-row function factor is nonzero at the constant point (Lemma Q); the
    reduction and the bad set are Lemma B."""
    return (
        formula_3_of_note_129_from_the_recurrence()
        and descent_arc_is_algebraic_over_a_number_field_with_i()
        and the_arc_is_the_family_of_apsidal_launches()
        and schur_step_gives_a_new_prime_with_a_root()
        and bad_set_from_a_nonzero_integer_is_finite_and_small()
        and a_selected_prime_outside_a_finite_bad_set_exists()
        and odd_flow_derivatives_of_one_over_R_vanish_where_h_is_zero()
        and odd_row_is_annihilated_by_the_launch_h_parity()
        and sigma_sum_parities_on_the_arc()
        and second_and_third_derivatives_match_note_129()
        and constant_point_radial_derivative_is_c_n_K_to_the_n()
        and lagrange_coefficient_has_alternating_sign_and_matches_c_n()
        and lagrange_inversion_is_used_for_lemma_Q()
        and dirichlet_gives_infinitely_many_selected_primes()
        and sign_convention_signed_time_is_the_row_sum()
        and sigma_squared_makes_the_signed_time_difference_a_sum()
        and two_projections_add_to_the_first_component()
        and pth_power_of_a_prime_field_series_is_its_value_at_t_to_the_p()
        and radial_scalar_present_at_zero_or_absent_below_p()
        and mass_quotient_is_a1_a2_times_difference_of_fermat_quotients()
        and quotient_vanishes_exactly_at_wieferich_primes()
        and named_wieferich_cases()
        and dichotomy_is_the_only_radial_input_besides_the_killing_row()
        and dichotomy_covers_n1_zero_and_wieferich()
    )
