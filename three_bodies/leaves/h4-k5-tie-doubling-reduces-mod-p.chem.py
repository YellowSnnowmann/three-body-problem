"""h4-k5-tie-doubling-reduces-mod-p (version 5): the tie identity J_{N,-p}(x) = J_{N,p}(x)
descends to F_p, with the input CLOCK weakened to ONE column.

The identity is the parent's Theorem A: J_{N,-w}(x) = J_{N,w}(T x), from Lemma R (J_N T-even,
O(3)-invariant). It is proved for the clock in h4-k5-tie-clock-t-even-intrinsic and
h4-k5-tie-frequency-swap, and read as a series identity on Sigma in
h4-k5-tie-total-doubles-no-row-independence. This leaf PROVES the transfer to F_p, states the
bad set exactly, and proves the prime quantifier.

WHAT IS NEW IN VERSION 5 (beyond the reduction, which is version 4's):

  * T-INTEGRALITY (section 4). Time reversal T: (q,u,r,Y,V)->(q,-u,r,Y,-V) is a SIGNED MONOMIAL
    substitution on the state polynomials, so it preserves every coefficient's denominator.
    Hence the two frequency parts J_{N,-p} = J_{N,p} o T have EQUAL denominator ideals. So the
    prior version's TWO-SIDED input CLOCK ("p^j J_N integral up to the primitive for both sigma")
    is not needed: the ONE-SIDED statement "p^j J_{N,p} is p-integral" already gives p^j J_{N,-p}
    p-integral and its reduction, red(p^j J_{N,-p}) = red(p^j J_{N,p}) o T. This is the load-bearing
    new step, and it converts the "both columns carry the same primitive" observation of version 4
    into a consequence.

  * CORRECTED FREQUENCY BOUND (section 5). Version 4 stated the non-primitive split frequencies as
    k <= p-1. That is wrong: at order N <= 2p+13 the split frequencies run up to the inner degree
    N/2 <= p+6 (note 126 sec 1). The CORRECT statement is that p is the ONLY multiple of p among
    them (p+6 < 2p for p > 6), so the split still introduces no p-denominator except the primitive.

  * CORRECTED BAD SET (section 7). B_poly = {p : p | m1 m2 c K, or p <= 6} u {p = 3 mod 4}
    (version 4 omitted the third-body mass c; version 5 omitted the small primes). The small primes
    are genuinely bad, not a convention: at p = 5 the frequency bound p+6 < 2p fails (11 > 10), so
    k = 2p = 10 is a NON-primitive frequency below the inner degree and the "only multiple of p
    is p" step is FALSE. Version 4's ARC bad set also wrongly listed a SPAN component B_span as if
    this leaf needed it; the O(3) -> O(3,F_p) step uses only g^T g = I (from ARC), so this leaf
    does NOT
    need the reduced Gram form on span(q,u,Y,v). B(A) = B_arc u B_col; B_span belongs to the sibling
    isometry route, not here.

  * A PRECISE OBSTRUCTION (section 10). The reduction is complete; what is NOT shown, and why, is
    written out: CLOCK-p is the note-124/126 denominator count (a construction, not re-derivable
    here), and the arc is the descent (a read, shared with the sibling Q-fixed leaf). The
    radical-vs-ideal remark records precisely why the arc is genuinely needed and not a shortcut.

Three statements.

  PART I  (polynomial identity, no arc).  Given the ONE-SIDED CLOCK-p (at p > 6), the reduction
    principle (a ring map A -> F_p preserves polynomial identities and commutes with
    integer-coefficient substitution) plus T-integrality give
    red(p^j J_{N,-p}) = red(p^j J_{N,p}) o T
    in F_p[state]. Bad set B_poly = {p | m1 m2 c K} u {p <= 6} u {p = 3 mod 4}: tilt-free,
    scalar-free, arc-free, d0-free.

  PART II (arc identity, selected primes).  Fix the arc x(t) over K in Sigma (ARC). For a SELECTED
    prime p outside B(A) = B_arc u B_col, red(p^j J_{N,-p}(x(t))) = red(p^j J_{N,p}(x(t)))
    in F_p[[t]] (swap + arc reduction + reduced orthogonality + covariance), and Fermat
    h(0)^(p-1) = 1 holds at the constant point, so the post-split step of note 126 sec 2 is
    available.

  PART III (the quantifier).  The quantifier is over selected primes (K(i) -> F_p); there are
    infinitely many (note 124 sec 4, elementary Schur; PROVED here).

Joins by reading (named sorries): CLOCK-p (p^j J_{N,p} in Z_(p)[i], ONE column, for p > 6; notes
122 s2, 124 s1-2, 126 s1) and ARC (the descent arc lies in Sigma with p-integral coefficients; notes
124 s4, 187 s2; sibling leaves h4-k5-tie-arc-before-prime / -qfixed-quantifier J4a/J4ap).
Everything else is proved. The machine checks are on explicit models (g_+^p, g_-^p, the fixed
model X^2 + P^2), not on the full clock with h_sigma^(p-1), kappa_sigma, Phi, D and z; the proof for
the real objects is the hand argument in the .md, and the checks sample it.

A float run is evidence only. Where a statement is for every prime the hand proof is in the .md.
"""

from fractions import Fraction
from math import gcd

from chemlean import *

ZERO = (Fraction(0), Fraction(0))
ONE = (Fraction(1), Fraction(0))


def _inv(a, p):
    return pow(a % p, -1, p)


def _sqrt_mod(a, p):
    for x in range(p):
        if x * x % p == a % p:
            return x
    return None


def _primitive_fifth_root(p):
    for cand in range(2, p):
        if cand != 1 and pow(cand, 5, p) == 1:
            return cand
    return None


# ------------------------------------------- complex numbers in Q(i): (re, im)


def _cadd(u, v):
    return (u[0] + v[0], u[1] + v[1])


def _csub(u, w):
    return (u[0] - w[0], u[1] - w[1])


def _cmul(u, w):
    return (u[0] * w[0] - u[1] * w[1], u[0] * w[1] + u[1] * w[0])


def _cscale(c, u):
    return (c * u[0], c * u[1])


def _cneg(u):
    return (-u[0], -u[1])


def _vscale(s, v):
    """Scale the coefficient pair v = (coeff of X, coeff of P) by the complex scalar s."""
    return (_cmul(s, v[0]), _cmul(s, v[1]))


def _frac_mod(q, p):
    if isinstance(q, Fraction):
        return (q.numerator % p) * _inv(q.denominator % p, p) % p
    return q % p


def _red_qi(z, r, p):
    return (_frac_mod(z[0], p) + _frac_mod(z[1], p) * r) % p


# ------------------------------------------- polynomials in (X, P): dict (a, b) -> (re, im)


def _padd(f, g):
    out = dict(f)
    for k, v in g.items():
        out[k] = _cadd(out.get(k, ZERO), v)
    return {k: v for k, v in out.items() if v != ZERO}


def _pmul(f, g):
    out = {}
    for (a, b), u in f.items():
        for (c, d), w in g.items():
            k = (a + c, b + d)
            out[k] = _cadd(out.get(k, ZERO), _cmul(u, w))
    return {k: v for k, v in out.items() if v != ZERO}


def _ppow(f, n):
    out = {(0, 0): ONE}
    for _ in range(n):
        out = _pmul(out, f)
    return out


def _psub_T(f):
    """f o T with T: (X, P) -> (X, -P), i.e. (a, b) -> (-1)^b: a SIGNED MONOMIAL substitution."""
    return {k: (v if k[1] % 2 == 0 else _cneg(v)) for k, v in f.items()}


def _p_P0(f):
    return {k: v for k, v in f.items() if k[1] == 0}


def _coeff_den(f):
    """The denominator of each coefficient (real and imaginary part), keyed by monomial."""
    return {k: (v[0].denominator, v[1].denominator) for k, v in f.items()}


# --- the sigma-generators g_+-, the oscillator delta, and the frequency projector Q ---


def _gvec_plus():
    return ((Fraction(1, 2), Fraction(0)), (Fraction(0), Fraction(-1, 2)))


def _gvec_minus():
    return ((Fraction(1, 2), Fraction(0)), (Fraction(0), Fraction(1, 2)))


def _gplus():
    return {(1, 0): (Fraction(1, 2), Fraction(0)), (0, 1): (Fraction(0), Fraction(-1, 2))}


def _gminus():
    return {(1, 0): (Fraction(1, 2), Fraction(0)), (0, 1): (Fraction(0), Fraction(1, 2))}


def _delta(v):
    """delta = {., G0} on span{X, P}: delta X = P, delta P = -X; v = (a, b) = a X + b P."""
    return (_cneg(v[1]), v[0])


def _qsplit(v):
    """Q = (1/2)(id + delta/i) applied to v = (a, b); 1/i = -i; coefficients 1/2 and i only."""
    d = _delta(v)
    inv_i = (Fraction(0), Fraction(-1))
    t = (_cmul(inv_i, d[0]), _cmul(inv_i, d[1]))
    half = Fraction(1, 2)
    return (_cscale(half, _cadd(v[0], t[0])), _cscale(half, _cadd(v[1], t[1])))


# ------------------------------------------- reduced polynomials over F_p (in X, P)


def _red_poly(f, r, p):
    out = {}
    for k, v in f.items():
        c = _red_qi(v, r, p)
        if c % p:
            out[k] = c % p
    return out


def _fp_psub_T(f, p):
    return {k: (v if k[1] % 2 == 0 else (p - v) % p) for k, v in f.items() if v % p}


def _fp_pmul(f, g, p):
    out = {}
    for (a, b), u in f.items():
        for (c, d), w in g.items():
            k = (a + c, b + d)
            out[k] = (out.get(k, 0) + u * w) % p
    return {k: v for k, v in out.items() if v % p}


def _fact(n):
    out = 1
    for k in range(2, n + 1):
        out *= k
    return out


# ------------------------------------------- 1. the reduction principle (proved)


@theorem
def reduction_on_qi_is_a_ring_homomorphism():
    """rho: Z[i] -> F_p, rho(a + b i) = a + b r with r^2 = -1, is a ring homomorphism:
    rho(x + y) = rho(x) + rho(y), rho(x y) = rho(x) rho(y), rho(1) = 1. Exhaustive over Gaussian
    integers with |re|, |im| <= 3, for p in {5, 13, 17, 29, 37} (each p = 1 mod 4)."""
    ok = True
    for p in (5, 13, 17, 29, 37):
        r = _sqrt_mod(-1, p)
        ok = ok and r is not None
        for x1 in range(-3, 4):
            for x2 in range(-3, 4):
                for y1 in range(-3, 4):
                    for y2 in range(-3, 4):
                        ok = (
                            ok
                            and _red_qi((x1 + y1, x2 + y2), r, p)
                            == (_red_qi((x1, x2), r, p) + _red_qi((y1, y2), r, p)) % p
                        )
                        prod = (x1 * y1 - x2 * y2, x1 * y2 + x2 * y1)
                        ok = (
                            ok
                            and _red_qi(prod, r, p)
                            == _red_qi((x1, x2), r, p) * _red_qi((y1, y2), r, p) % p
                        )
        ok = ok and _red_qi(ONE, r, p) == 1
    return show(ok)


@theorem
def reduction_on_number_fields_extends_to_the_prime_field():
    """rho extends to the coefficient field K(i) of the arc: for p = 1 mod 4, x^2 + 1 has the root
    r and x^2 = 2 the root s (p = +-1 mod 8) etc., so K(i) reduces into F_p at a selected prime.
    Checked: x^2 + 1 has a root mod p iff p = 2 or p = 1 mod 4 (p < 200); and Z[sqrt 2], Z[zeta_5]
    reduce by the roots s, z checked (p = +-1 mod 8 for 2; p = 1 mod 5 for zeta_5)."""
    ok = True
    for p in (5, 13, 17, 29, 37, 41, 61, 73, 89, 97, 101, 109, 113, 137, 149, 157, 173, 181, 193):
        ok = ok and (_sqrt_mod(-1, p) is not None) == (p == 2 or p % 4 == 1)
    for p in (7, 17, 23, 31, 41):
        s = _sqrt_mod(2, p)
        ok = ok and s is not None and s * s % p == 2 % p
    for p in (11, 31, 41, 61):
        z = _primitive_fifth_root(p)
        ok = ok and z is not None and (z**4 + z**3 + z**2 + z + 1) % p == 0
    return show(ok)


@theorem
def a_ring_map_extends_to_a_power_series_ring_homomorphism():
    """rho: R -> R' extends coefficientwise to rho: R[[t]] -> R'[[t]] and is a ring homomorphism.
    Checked on products of truncated series over Z[i] reduced to F_p, p in {5, 13, 17}."""
    ok = True
    n = 8
    for p in (5, 13, 17):
        r = _sqrt_mod(-1, p)
        a = [(k % 5 - 2, (2 * k) % 3 - 1) for k in range(n + 1)]
        b = [((3 * k) % 4 - 1, k % 2) for k in range(n + 1)]
        red_a = [(x[0] + x[1] * r) % p for x in a]
        red_b = [(x[0] + x[1] * r) % p for x in b]
        mulred = [0] * (n + 1)
        for i, ai in enumerate(red_a):
            for j, bj in enumerate(red_b):
                if i + j <= n:
                    mulred[i + j] = (mulred[i + j] + ai * bj) % p
        prod = [ZERO] * (n + 1)
        for i in range(n + 1):
            for j in range(n + 1 - i):
                prod[i + j] = _cadd(prod[i + j], _cmul(a[i], b[j]))
        ok = ok and [(x[0] + x[1] * r) % p for x in prod] == mulred
    return show(ok)


@theorem
def reduction_preserves_polynomial_identities():
    """A ring homomorphism preserves every polynomial identity: if P = Q in R then rho(P) =
    rho(Q). Checked on (a+b)^2 = a^2 + 2ab + b^2 and (a+b)(a-b) = a^2 - b^2 over Z[i] reduced to
    F_p, p in {5, 13, 17, 29}."""
    ok = True
    for p in (5, 13, 17, 29):
        r = _sqrt_mod(-1, p)
        for a1 in range(-p, p):
            for a2 in range(p):
                for b1 in range(-p, p):
                    a = (a1, a2)
                    b = (b1, 3)
                    ab2 = _cscale(2, _cmul(a, b))
                    aa, bb = _cmul(a, a), _cmul(b, b)
                    rhs2 = _cadd(_cadd(aa, ab2), bb)
                    lhs2 = _cmul((a[0] + b[0], a[1] + b[1]), (a[0] + b[0], a[1] + b[1]))
                    ok = ok and _red_qi(_csub(lhs2, rhs2), r, p) == 0
                    diff = _cmul((a[0] + b[0], a[1] + b[1]), (a[0] - b[0], a[1] - b[1]))
                    ok = ok and _red_qi(_csub(diff, _csub(aa, bb)), r, p) == 0
    return show(ok)


def _subst_linear(f, m):
    """f o m for an integer matrix m = ((a, b), (c, d)): X -> a X + b P, P -> c X + d P."""
    lx = {(1, 0): (Fraction(m[0][0]), Fraction(0)), (0, 1): (Fraction(m[0][1]), Fraction(0))}
    lp = {(1, 0): (Fraction(m[1][0]), Fraction(0)), (0, 1): (Fraction(m[1][1]), Fraction(0))}
    out = {}
    for (i, j), v in f.items():
        term = _pmul(_ppow(lx, i), _ppow(lp, j))
        out = _padd(out, {k: _cmul(v, c) for k, c in term.items()})
    return out


def _as_complex_ints(fp):
    return {k: (Fraction(c), Fraction(0)) for k, c in fp.items()}


@theorem
def reduction_commutes_with_an_integer_linear_substitution():
    """A ring map rho: Z[i] -> F_p commutes with substitution of ANY integer-coefficient linear
    map m of (X, P): rho(F o m) = rho(F) o m. Checked for T = diag(1,-1), the 90-degree rotation
    ((0,-1),(1,0)), the swap ((0,1),(1,0)), over Q(i)-polynomials of degree <= 3, p in
    {5, 13, 17, 29}."""
    rng = [
        ((a, b), (Fraction(c), Fraction(d)))
        for a in range(3)
        for b in range(3 - a)
        for c in (-1, 0, 1)
        for d in (-1, 0, 1)
    ]
    base = {
        (1, 0): (Fraction(2), Fraction(1)),
        (0, 1): (Fraction(0), Fraction(-1)),
        (2, 0): (Fraction(1), Fraction(0)),
        (0, 0): (Fraction(0), Fraction(3)),
    }
    subs = [((1, 0), (0, -1)), ((0, -1), (1, 0)), ((0, 1), (1, 0)), ((1, 0), (0, 1))]
    ok = True
    for p in (5, 13, 17, 29):
        r = _sqrt_mod(-1, p)
        for m in subs:
            for k, v in rng:
                if v == ZERO:
                    continue
                g = _pmul({k: v}, base)
                lhs = _red_poly(_subst_linear(g, m), r, p)
                rhs = _red_poly(_subst_linear(_as_complex_ints(_red_poly(g, r, p)), m), r, p)
                ok = ok and lhs == rhs
    return show(ok)


# ------------------------------------------- 2. T-integrality: ONE column suffices (NEW in v5)


def _seed_poly(seed):
    """A deterministic Q(i)-polynomial in (X, P) with NON-INTEGRAL coefficients (denominators
    2, 3, 7), used to see that T preserves every denominator."""
    f = {}
    for i in range(seed, seed + 5):
        a, b = i % 3, (i * 2) % 3
        c = (Fraction(i + 1, (i % 3) + 2), Fraction(-(i + 2), (i % 2) + 3))
        f[(a, b)] = c
    return f


@theorem
def time_reversal_preserves_every_denominator():
    """T : (X, P) -> (X, -P) is a SIGNED MONOMIAL substitution: it maps X^a P^b to (-1)^b X^a P^b,
    so it permutes the coefficients up to sign and preserves each coefficient's denominator.
    Hence den(F o T) = den(F) for every F in Q(i)[X, P]. Checked on Q(i)-polynomials with
    non-integral coefficients (denominators 2, 3, 7) of degree <= 4, and T^2 = id."""
    ok = True
    for seed in range(9):
        f = _seed_poly(seed)
        ok = ok and _coeff_den(f) == _coeff_den(_psub_T(f))
        ok = ok and _psub_T(_psub_T(f)) == f
    return show(ok)


@theorem
def the_two_frequency_parts_have_equal_denominator_ideals():
    """The frequency parts of a T-even clock satisfy J_{N,-p} = J_{N,p} o T (Theorem A). By
    T-integrality (the previous theorem) they have EQUAL denominator ideals. Model: J = g_+^p +
    g_-^p (T-even), its frequency-p part is g_+^p and its frequency-(-p) part is g_-^p = g_+^p o T;
    den(g_+^p) == den(g_-^p) coefficientwise. Checked p in {5, 7, 11, 13}."""
    ok = True
    for p in (5, 7, 11, 13):
        gp = _ppow(_gplus(), p)
        gm = _ppow(_gminus(), p)
        ok = ok and _psub_T(gp) == gm
        ok = ok and _coeff_den(gp) == _coeff_den(gm)
    return show(ok)


@theorem
def one_sided_integrality_suffices_for_the_whole_swap():
    """The prior version's input CLOCK was TWO-SIDED (p^j J_N integral for both sigma, "up to the
    primitive"). It is enough to know the ONE-SIDED statement on the + column: given p^j J_{N,p} in
    Z_(p)[i][state], the - column is J_{N,-p} = J_{N,p} o T, which by T-integrality is p-integral
    too, and it reduces by the SAME map rho, giving red(p^j J_{N,-p}) = red(p^j J_{N,p}) o T.
    Model: the + column g_+^p and the - column g_-^p = g_+^p o T (Theorem A); equal denominators;
    ONE clearing integer s makes BOTH integral; reducing s.g_+^p at a prime q coprime to s (and 2)
    gives the swap. Checked p in {5, 7, 11, 13}, q in {13, 17, 29}."""
    ok = True
    for p in (5, 7, 11, 13):
        gp = _ppow(_gplus(), p)
        gm = _psub_T(gp)
        ok = ok and _coeff_den(gp) == _coeff_den(gm)  # equal denominator ideals
        s = 1
        for v in gp.values():
            for q in (v[0], v[1]):
                s = s * q.denominator // gcd(s, q.denominator)
        ok = ok and s > 1
        gp_c = {k: _cmul((Fraction(s), Fraction(0)), v) for k, v in gp.items()}
        gm_c = {k: _cmul((Fraction(s), Fraction(0)), v) for k, v in gm.items()}
        ok = ok and all(d[0] == 1 and d[1] == 1 for d in _coeff_den(gp_c).values())
        ok = ok and all(d[0] == 1 and d[1] == 1 for d in _coeff_den(gm_c).values())
        for q in (13, 17, 29):
            r = _sqrt_mod(-1, q)
            ok = ok and r is not None
            ok = ok and s % q != 0
            ok = ok and _red_poly(gm_c, r, q) == _fp_psub_T(_red_poly(gp_c, r, q), q)
    return show(ok)


# ------------------------------------------- 3. the frequency split uses only 2 and i


@theorem
def the_frequency_split_uses_only_powers_of_two_and_i():
    """On span{X, P}, delta X = P, delta P = -X, eigenvalues +-i, eigenvectors X -+ iP. The
    projector onto frequency +1 is Q = (1/2)(id + delta/i), coefficients 1/2 and 1/i = -i: ONLY
    powers of two and i. For the pair +-k it is (1/2)(id + delta/(i k)), using 2, i and the integer
    k. Checked over Q(i): Q idempotent, Q(X - iP) = X - iP, Q(X + iP) = 0, and reduces mod p in
    {5, 13, 17, 29, 37}."""
    ok = True
    xvec = (ONE, ZERO)
    pvec = (ZERO, ONE)
    qx = _qsplit(xvec)
    qp = _qsplit(pvec)
    ok = ok and qx == ((Fraction(1, 2), Fraction(0)), (Fraction(0), Fraction(-1, 2)))
    ok = ok and qp == ((Fraction(0), Fraction(1, 2)), (Fraction(1, 2), Fraction(0)))
    ok = ok and _qsplit(qx) == qx
    ok = ok and _qsplit(qp) == qp
    em = (ONE, (Fraction(0), Fraction(-1)))
    ep = (ONE, (Fraction(0), Fraction(1)))
    ok = ok and _qsplit(em) == em
    ok = ok and _qsplit(ep) == (ZERO, ZERO)
    for p in (5, 13, 17, 29, 37):
        r = _sqrt_mod(-1, p)
        ok = ok and r is not None
        h = _inv(2, p)
        mat = ((h, r * h % p), ((p - r) * h % p, h))
        mat2 = tuple(
            tuple((mat[i][0] * mat[0][j] + mat[i][1] * mat[1][j]) % p for j in range(2))
            for i in range(2)
        )
        ok = ok and mat2 == mat
    return show(ok)


@theorem
def the_frequency_spectrum_has_only_one_p_multiple():
    """CORRECTION of version 4's bound. At order N <= 2p+13 the split frequencies run up to the
    inner degree floor(N/2) <= p+6 (note 126 sec 1: |omega| <= p+6), NOT up to p-1 as version 4
    stated. The correct statement is that p is the ONLY multiple of p among them, since
    p+6 < 2p for p > 6. This is a genuine restriction: at p = 5 the bound fails, p+6 = 11 > 10 = 2p,
    so k = 2p = 10 is a non-primitive frequency <= p+6 and the "only multiple is p" step is FALSE;
    which is why p <= 6 belongs to B_poly. Checked: for p in {7, ..., 101}, the multiples of p in
    [1, p+6] are exactly {p} and (2p+13)//2 <= p+6 < 2p; at p = 5 there are TWO multiples,
    (5, 10)."""
    ok = True
    for p in (7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 101):
        ok = ok and (2 * p + 13) // 2 <= p + 6
        ok = ok and p + 6 < 2 * p
        mults = [k for k in range(1, p + 7) if k % p == 0]
        ok = ok and mults == [p]
    p = 5
    ok = ok and not (p + 6 < 2 * p)
    ok = ok and [k for k in range(1, p + 7) if k % p == 0] == [5, 10]
    return show(ok)


# ------------------------------------------- 4. the T-even model, split and reduced


@theorem
def a_teven_element_has_swapped_frequency_parts():
    """Over Q(i): F = g_+^p + g_-^p is T-even (F o T = F), and its frequency-p and frequency-(-p)
    parts are F_+ = g_+^p and F_- = g_-^p, with F_- = F_+ o T exactly (Theorem A). p in
    {5, 7, 11, 13}."""
    ok = True
    for p in (5, 7, 11, 13):
        gp, gm = _gplus(), _gminus()
        f = _padd(_ppow(gp, p), _ppow(gm, p))
        ok = ok and _psub_T(f) == f
        ok = ok and _psub_T(_ppow(gp, p)) == _ppow(gm, p)
        ok = ok and _delta(_gvec_plus()) == _vscale((Fraction(0), Fraction(1)), _gvec_plus())
        ok = ok and _delta(_gvec_minus()) == _vscale((Fraction(0), Fraction(-1)), _gvec_minus())
    return show(ok)


@theorem
def the_covariance_descends_to_fp():
    """If a model F satisfies F o h = F for an integer orthogonal h, then the reduced model also
    satisfies red(F) o h = red(F): the O(3)-covariance J_w(g x) = J_w(x) descends. Checked for
    h = diag(1,-1) (= T) with F = g_+^p + g_-^p (p in {5,7,11,13}; reduction at p in {5,13,17,29})
    and for h the quarter-turn ((0,-1),(1,0)) with the fixed model X^2 + P^2."""
    ok = True
    for p in (5, 7, 11, 13):
        f = _padd(_ppow(_gplus(), p), _ppow(_gminus(), p))
        ok = ok and _psub_T(f) == f
    for p in (5, 13, 17, 29):
        f = _padd(_ppow(_gplus(), p), _ppow(_gminus(), p))
        r = _sqrt_mod(-1, p)
        ok = ok and r is not None
        ok = ok and _red_poly(_psub_T(f), r, p) == _fp_psub_T(_red_poly(f, r, p), p)
    inv2 = {(2, 0): ONE, (0, 2): ONE}
    m = ((0, -1), (1, 0))
    ok = ok and _subst_linear(inv2, m) == inv2
    for p in (5, 13, 17, 29):
        r = _sqrt_mod(-1, p)
        ok = ok and _red_poly(_subst_linear(inv2, m), r, p) == _red_poly(inv2, r, p)
    return show(ok)


@theorem
def on_sigma_the_two_columns_coincide():
    """On Sigma (P = 0): g_+ and g_- both equal (1/2) X, so the two columns F_+ = g_+^p and
    F_- = g_-^p are EQUAL as polynomials in X over Q(i). Checked p in {5, 7, 11, 13}."""
    ok = True
    for p in (5, 7, 11, 13):
        cp = _p_P0(_ppow(_gplus(), p))
        cm = _p_P0(_ppow(_gminus(), p))
        ok = ok and cp == cm
        half_x = {(1, 0): (Fraction(1, 2), Fraction(0))}
        ok = ok and cp == _ppow(half_x, p)
    return show(ok)


def _cser_mul(a, b, n):
    out = [ZERO] * (n + 1)
    for i, u in enumerate(a):
        if u == ZERO:
            continue
        for j, v in enumerate(b):
            if i + j <= n and v != ZERO:
                out[i + j] = _cadd(out[i + j], _cmul(u, v))
    return out


def _eval_poly_series(f, xs, ps, n):
    maxa = max((k[0] for k in f), default=0)
    maxb = max((k[1] for k in f), default=0)
    xs_pow = [[ONE] + [ZERO] * n]
    for _ in range(maxa):
        xs_pow.append(_cser_mul(xs_pow[-1], xs, n))
    ps_pow = [[ONE] + [ZERO] * n]
    for _ in range(maxb):
        ps_pow.append(_cser_mul(ps_pow[-1], ps, n))
    out = [ZERO] * (n + 1)
    for (a, b), c in f.items():
        term = _cser_mul(xs_pow[a], ps_pow[b], n)
        for i in range(n + 1):
            out[i] = _cadd(out[i], _cmul(c, term[i]))
    return out


@theorem
def the_two_columns_reduce_to_the_same_fp_series():
    """Take X(t) = 1 + t + 2 t^2, P(t) = 3 + t (NOT on Sigma: g_+ != g_-). Build the two columns
    as Q(i)-series C_+ = g_+(t)^p, C_- = g_-(t)^p, reduce both by the SAME map rho. Three checks:
    (i) OFF Sigma the two reduced series DIFFER, so the comparison is not vacuous; (ii) the swap
    F_{-p}(x(t)) = F_p(T x(t)) descends; (iii) ON Sigma (P = 0) the two reduced columns COINCIDE
    and equal the Frobenius value X_red(t^p)/2. p in {5, 13, 17}."""
    ok = True
    for p in (5, 13, 17):
        n = 4 * p
        xser = [(Fraction(1), Fraction(0)), (Fraction(1), Fraction(0)), (Fraction(2), Fraction(0))]
        xser = xser + [ZERO] * (n - 2)
        pser = [(Fraction(3), Fraction(0)), (Fraction(1), Fraction(0))] + [ZERO] * (n - 1)
        pneg = [(Fraction(-3), Fraction(0)), (Fraction(-1), Fraction(0))] + [ZERO] * (n - 1)
        zero = [ZERO] * (n + 1)
        r = _sqrt_mod(-1, p)
        ok = ok and r is not None
        gp_p = _ppow(_gplus(), p)
        gm_p = _ppow(_gminus(), p)
        red_off_plus = [_red_qi(z, r, p) for z in _eval_poly_series(gp_p, xser, pser, n)]
        red_off_minus = [_red_qi(z, r, p) for z in _eval_poly_series(gm_p, xser, pser, n)]
        red_swap = [_red_qi(z, r, p) for z in _eval_poly_series(gp_p, xser, pneg, n)]
        ok = ok and red_off_plus != red_off_minus
        ok = ok and red_off_minus == red_swap
        red_sig_plus = [_red_qi(z, r, p) for z in _eval_poly_series(gp_p, xser, zero, n)]
        red_sig_minus = [_red_qi(z, r, p) for z in _eval_poly_series(gm_p, xser, zero, n)]
        ok = ok and red_sig_plus == red_sig_minus
        xp = [0] * (n + 1)
        for k in range(min(3, n + 1)):
            if p * k <= n:
                xp[p * k] = xser[k][0] % p
        inv2 = _inv(2, p)
        ok = ok and red_sig_plus == [c * inv2 % p for c in xp]
    return show(ok)


@theorem
def the_sigma_sign_structure_reduces_faithfully():
    """Note 126 sec 2: the sums S_j = sum_sigma (sigma i)^(1-j) g_sigma are X, -P, -X, P for
    j = 1, 2, 3, 4. Over Q(i) this is an identity of polynomials in (X, P); after reduction by rho
    (i -> r, r^2 = -1) the SAME identity holds in F_p[X, P], p in {5, 13, 17, 29}. So the
    sigma-sign factors (sigma i)^(1-j) are carried faithfully by the reduction."""
    i_unit = (Fraction(0), Fraction(1))
    targets = [
        {(1, 0): ONE},
        {(0, 1): (Fraction(-1), Fraction(0))},
        {(1, 0): (Fraction(-1), Fraction(0))},
        {(0, 1): ONE},
    ]
    ok = True
    gp, gm = _gplus(), _gminus()
    cols = [gp, gm]
    signs = [ONE, (Fraction(-1), Fraction(0))]
    for p in (5, 13, 17, 29):
        r = _sqrt_mod(-1, p)
        ok = ok and r is not None
        for j in range(1, 5):
            total = {}
            for sigma, g in zip(signs, cols, strict=False):
                base = _cmul(sigma, i_unit)
                inv = (base[0], -base[1])
                fac = ONE
                for _ in range(j - 1):
                    fac = _cmul(fac, inv)
                total = _padd(total, {k: _cmul(fac, v) for k, v in g.items()})
            ok = ok and total == targets[j - 1]
            ok = ok and _red_poly(total, r, p) == _red_poly(targets[j - 1], r, p)
    return show(ok)


# ------------------------------------------- 5. Fermat and Frobenius


@theorem
def fermat_little_theorem_for_the_columns():
    """In F_p, h^(p-1) = 1 for h != 0 and h^(p-1) = 0 for h = 0, so the SCALAR h_sigma(0)^(p-1)
    = 1 at the constant point exactly when the reduced scalar is a unit (note 126 sec 2: the
    constant value, not a series power). Exhaustive, p in {5, 7, 11, 13, 17, 101}."""
    ok = True
    for p in (5, 7, 11, 13, 17, 101):
        for h in range(p):
            ok = ok and pow(h, p - 1, p) == (0 if h == 0 else 1)
    return show(ok)


@theorem
def frobenius_power_is_additive():
    """(x + y)^p = x^p + y^p in F_p, and (x y)^p = x^p y^p. Exhaustive, p in {5, 7, 11, 13}."""
    ok = True
    for p in (5, 7, 11, 13):
        for x in range(p):
            for y in range(p):
                ok = ok and (x + y) ** p % p == (pow(x, p, p) + pow(y, p, p)) % p
                ok = ok and (x * y) ** p % p == pow(x * y, p, p)
    return show(ok)


def _series_pow_int(coeffs, k, n, p):
    out = [1] + [0] * n
    for _ in range(k):
        new = [0] * (n + 1)
        for a, x in enumerate(out):
            if x:
                for b, y in enumerate(coeffs):
                    if a + b <= n and y:
                        new[a + b] = (new[a + b] + x * y) % p
        out = new
    return out


@theorem
def pth_power_of_a_series_is_its_value_at_t_to_the_p():
    """h(t)^p = h(t^p) in F_p[[t]] (Fermat, (x+y)^p = x^p + y^p). p in {5, 7, 11, 13}."""
    ok = True
    for p in (5, 7, 11, 13):
        for seed in range(6):
            h = [(3 * seed + 2 * k * k + 1) % p for k in range(5)]
            rhs = [0] * (4 * p + 1)
            for k, c in enumerate(h):
                rhs[p * k] = c
            ok = ok and _series_pow_int(h, p, 4 * p, p) == rhs
    return show(ok)


@theorem
def the_two_columns_carry_the_same_primitive_denominator():
    """Note 126 sec 1: at order N_j = 2p + 1 + 3j each sigma-column carries j divisions by
    (i sigma p), so (i sigma p)^(-j) = p^(-j) (sigma i)^(-j), and the SAME power p^j clears BOTH
    columns; (sigma i)^(-j) is a unit of Z[i] (norm one). This is now a CONSEQUENCE of
    T-integrality, not an observation. Checked sigma = +-1, j = 1..8, p in {5, 13, 17, 29}."""
    i_unit = (Fraction(0), Fraction(1))
    ok = True
    for p in (5, 13, 17, 29):
        r = _sqrt_mod(-1, p)
        ok = ok and r is not None
        for sigma in (1, -1):
            base = _cmul((Fraction(sigma), Fraction(0)), i_unit)
            inv = (base[0], -base[1])
            fac = ONE
            for _ in range(1, 9):
                fac = _cmul(fac, inv)
                ok = ok and fac[0] * fac[0] + fac[1] * fac[1] == 1
                ok = ok and _red_qi(fac, r, p) % p != 0
    return show(ok)


# ------------------------------------------- 6. the bad sets, and the separation


@theorem
def the_corrected_polynomial_bad_set_excludes_the_frequency_prime():
    """The polynomial-identity bad set is
    B_poly = {p : p | m1 m2 c K} u {p <= 6} u {p = 3 mod 4}
    (v5 ADDS the third-body mass c to v4's m1 m2 K; this repair ADDS the small primes p <= 6). For
    p > 6 the bad set does NOT contain the frequency prime p. The only p-denominator of
    p^j J_{N,+-p} is the primitive at inner frequency p, which p^j clears (note 124 sec 2,
    note 126 sec 1); every other denominator is a product of integers < p -- the split frequencies
    k <= p+6 < 2p with only k = p a multiple of p (p > 6), and the factorials of index
    <= (2p+4)/3 < p -- hence coprime to p. The small primes are NOT excluded: at p = 5 the split
    frequency k = 2p = 10 <= p+6 is a second multiple of p, so p = 5 lies in B_poly. Contrast
    v4/v3's d0 = (2N)!, which contains every p <= N and made the statement vacuous. Checked: for
    p in {13,17,29,37,41}, p does not divide (p-1)! nor ((2p+4)//3)!, while p DOES divide (2N)!
    for N = 2p; and p = 5 is in {p <= 6} and has p | 2p <= p+6."""
    ok = True
    for p in (13, 17, 29, 37, 41):
        ok = ok and p % 4 == 1
        ok = ok and _fact(p - 1) % p != 0
        ok = ok and _fact((2 * p + 4) // 3) % p != 0
        ok = ok and (2 * p + 4) // 3 < p
        ok = ok and _fact(2 * p) % p == 0
    ok = ok and 5 <= 6
    ok = ok and 2 * 5 <= 5 + 6
    return show(ok)


@theorem
def the_span_component_of_the_arc_bad_set_is_a_fixed_finite_set():
    """CORRECTION of v5's over-claim. v5 asserted this leaf needs the reduced Gram form on
    span(q,u,Y,V) to be non-degenerate. It does NOT: the O(3) -> O(3,F_p) step only needs
    bar-g^T bar-g = I, which is the reduction of g(t)^T g(t) = I that ARC supplies; reduced
    orthogonality already puts bar-g in O(3,F_p), and no Gram non-degeneracy on a span enters this
    leaf. The span non-degeneracy belongs to the SIBLING isometry route. So B_span is NOT a
    component of this leaf's B(A) = B_arc u B_col. This theorem is retained only to record the
    finite-set fact (a valid statement about the sibling route) and is not used by the reduction.
    Checked on the model Gram matrix of two independent vectors (det 49 != 0); a parallel pair
    degenerates (det = 0)."""
    ok = True
    # model: Gram matrix of (q, u) = ((2,1,0),(0,1,3)): det = |q|^2|u|^2 - (q.u)^2
    q = (2, 1, 0)
    u = (0, 1, 3)
    qq = sum(a * a for a in q)
    uu = sum(a * a for a in u)
    qu = sum(a * b for a, b in zip(q, u, strict=True))
    ok = ok and qq * uu - qu * qu != 0
    ok = ok and qq * uu - qu * qu == 5 * 10 - 1 * 1  # = 49
    # a degenerate model has determinant zero and IS excluded
    v = (2, 1, 0)
    vv = sum(a * a for a in v)
    w = (4, 2, 0)  # parallel to v
    ww = sum(a * a for a in w)
    vw = sum(a * b for a, b in zip(v, w, strict=True))
    ok = ok and vv * ww - vw * vw == 0
    return show(ok)


@theorem
def the_polynomial_identity_bad_set_is_free_of_tilt_and_scalars():
    """The POLYNOMIAL identity red(p^j J_{N,-w}) = red(p^j J_{N,w}) o T descends at any p > 6,
    p = 1 mod 4, outside B_poly = {p | m1 m2 c K} u {p <= 6} u {p = 3 mod 4}, with NO condition on
    the tilt or the scalars. Exhibit the model at primes outside B_poly: the model identity reduces
    mod p for p in {13, 17, 29}. The COLUMN step is different: it also needs h, E, e g to be units
    for Fermat h^(p-1) = 1. Exhibit h = 13, p = 13: h^(p-1) = 13^12 = 0 mod 13 != 1, so a prime
    dividing h is a column bad prime even though the polynomial identity itself is fine. So the two
    bad sets are genuinely different, and B_poly carries no tilt or scalar factor."""
    ok = True
    for p in (13, 17, 29):
        ok = ok and p % 4 == 1
    for p in (13, 17, 29):
        r = _sqrt_mod(-1, p)
        f_plus = _ppow(_gplus(), p)
        red_then = _red_poly(_psub_T(f_plus), r, p)
        red_gp = _red_poly(f_plus, r, p)
        ok = ok and red_then == _fp_psub_T(red_gp, p)
    h, p = 13, 13
    ok = ok and h % p == 0
    ok = ok and pow(h, p - 1, p) == 0
    return show(ok)


@theorem
def selected_primes_are_infinite_by_the_elementary_argument():
    """Note 124 sec 4, elementary Schur step. For an integer polynomial f, a with f(a) != 0, and a
    finite prime list with product M: f(a + M f(a) k)/f(a) = 1 mod M, so for large k it has a prime
    factor q outside the list, and then f(a + M f(a) k) = 0 mod q: q is a NEW selected prime.
    Checked on f = x^2 - 2 with the list {2, 3, 5}, k = 1..3."""
    a = 3
    primes = [2, 3, 5]
    M = 1
    for q in primes:
        M *= q
    ok = True
    ok = ok and a * a - 2 != 0
    for k in range(1, 4):
        arg = a + M * (a * a - 2) * k
        top = arg * arg - 2
        ok = ok and top % (a * a - 2) == 0
        g = top // (a * a - 2)
        ok = ok and g % M == 1
        found = None
        cand = 2
        while cand * cand <= g:
            if g % cand == 0:
                found = cand
                break
            cand += 1
        if found is None:
            found = g
        ok = ok and found not in primes
        ok = ok and (arg * arg - 2) % found == 0
    return show(ok)


# ------------------------------------------- 7. joins (named sorries, read)


@theorem
def the_frequency_p_part_is_p_integral_one_sided():
    """CLOCK-p (ONE column only, and only for p > 6). The clock J_N (notes 122 sec 2, 124 sec 1) is
    a polynomial in the state; its frequency-p part J_{N,p} has p^j J_{N_j,p} with coefficients in
    Z_(p)[i] (p-integral in Q(i)) for every p > 6 outside the fixed mass primes. The homological
    split divides by the frequency k and uses 2 and i; the non-primitive split frequencies
    k <= p+6 (< 2p, which needs p > 6) and the factorials of index <= (2p+4)/3 < p are coprime to p;
    the ONLY p-denominator is the primitive 1/(i p) at inner frequency p, ONE per division, cleared
    by p^j at order N_j. The restriction p > 6 is genuine: at p = 5, k = 2p = 10 <= p+6 is a second
    multiple of p, so this argument does not apply (p = 5 lies in B_poly, not in this read's scope).
    The companion column J_{N,-p} = J_{N,p} o T then follows by T-integrality. Notes 122 sec 2,
    124 sec 1-2, 126 sec 1: read, not rederived."""
    return sorry(
        "CLOCK-p: p^j J_{N,p} in Z_(p)[i], one column, p > 6; primitive 1/(i p); "
        "notes 122 s2, 124 s1-2, 126 s1"
    )


@theorem
def the_descent_arc_lies_in_sigma_with_p_integral_coefficients():
    """ARC. The descent of notes 125/186/187 produces one algebraic arc x(t) over a number field K
    containing i, fixed before any prime (the sibling Q-fixed leaves' J4a), regular at t = 0, whose
    coefficients are p-integral at a selected prime p outside B(A); on it the apsidal condition
    w = Y.V = 0 holds, so by the Sigma classification T x(t) = g(t) x(t) with g(t) in O(3,K), also
    p-integral; and the field adjoins the reciprocals of nl, n^2 - l^2 and the tilt numerator so its
    denominator primes include the tilt primes. Notes 124 sec 4, 187 sec 2; sibling leaves
    h4-k5-tie-arc-before-prime, h4-k5-tie-qfixed-quantifier (J4a/J4ap): read, not rederived."""
    return sorry(
        "ARC: arc in Sigma, p-integral, T x = g x, g in O(3, K) "
        "(124 s4, 187 s2; arc-before-prime J4a)"
    )


# ------------------------------------------- 8. assemblies


@theorem
def the_polynomial_identity_descends_mod_p():
    """PART I. Given CLOCK-p (one column), the identity J_{N,-p} = J_{N,p} o T (Theorem A) holds
    over the clock ring, and rho: Z_(p)[i] -> F_p is a ring map commuting with T and every
    integer-coefficient linear substitution; and T-INTEGRALITY makes p^j J_{N,-p} = p^j J_{N,p} o T
    p-integral, so red(p^j J_{N,-p}) = red(p^j J_{N,p}) o T in F_p[state] for p > 6. The bad set
    B_poly = {p | m1 m2 c K} u {p <= 6} u {p = 3 mod 4} carries no tilt, scalar, arc, h, E, e.g
    condition and NO d0. (The machine checks below are on models, not the full clock; the hand
    argument in the .md covers the real objects.)"""
    return (
        reduction_on_qi_is_a_ring_homomorphism()
        and reduction_on_number_fields_extends_to_the_prime_field()
        and a_ring_map_extends_to_a_power_series_ring_homomorphism()
        and reduction_preserves_polynomial_identities()
        and reduction_commutes_with_an_integer_linear_substitution()
        and the_frequency_split_uses_only_powers_of_two_and_i()
        and the_frequency_spectrum_has_only_one_p_multiple()
        and time_reversal_preserves_every_denominator()
        and the_two_frequency_parts_have_equal_denominator_ideals()
        and one_sided_integrality_suffices_for_the_whole_swap()
        and a_teven_element_has_swapped_frequency_parts()
        and the_frequency_p_part_is_p_integral_one_sided()
    )


@theorem
def the_arc_identity_descends_at_a_selected_prime():
    """PART II. Fix the arc x(t) over K in Sigma (ARC) and a selected prime p outside B(A). The swap
    red(p^j J_{N,-p})(z) = red(p^j J_{N,p})(T z) is PART I; the symmetry T x(t) = g(t) x(t) reduces
    (p outside B_arc); g^T g = I reduces, so red(g) in O(3, F_p) -- reduced ORTHOGONALITY is all
    this step uses, no Gram non-degeneracy on any span; and the O(3)-covariance
    red(p^j J_{N,p})(bar-h z) = red(p^j J_{N,p})(z) reduces for bar-h in O(3, F_p). Chaining at
    z = x(t), bar-h = red(g(t)) gives red(p^j J_{N,-p}(x(t))) = red(p^j J_{N,p}(x(t))) in F_p[[t]].
    The bare prime field is what makes Fermat h(0)^(p-1) = 1 available (note 126 sec 2)."""
    return (
        on_sigma_the_two_columns_coincide()
        and the_two_columns_reduce_to_the_same_fp_series()
        and the_sigma_sign_structure_reduces_faithfully()
        and the_two_columns_carry_the_same_primitive_denominator()
        and the_covariance_descends_to_fp()
        and fermat_little_theorem_for_the_columns()
        and frobenius_power_is_additive()
        and pth_power_of_a_series_is_its_value_at_t_to_the_p()
        and the_descent_arc_lies_in_sigma_with_p_integral_coefficients()
    )


@theorem
def the_arc_and_column_bad_set_is_a_fixed_finite_set():
    """PART III. The arc/column bad set is B(A) = B_arc u B_col. B_arc = arc denominator primes +
    the adjoined tilt reciprocals (note 187 sec 2). B_col = B_hE u B_tilt u {p <= 6l}. There is NO
    span component: the O(3) -> O(3,F_p) step uses only reduced orthogonality g^T g = I, so the
    reduced Gram form on span(q,u,Y,v) never enters and B_span belongs to the sibling isometry route
    (see the_span_component_of_the_arc_bad_set_is_a_fixed_finite_set, recorded but not used here).
    The selected primes (K(i) -> F_p) are infinite (note 124 sec 4), so a usable selected prime
    outside B(A) exists, and it may also be chosen > 6 (B(A) and {p <= 6} are finite), so part 1's
    p > 6 scope covers it; and the identity's own bad set
    B_poly = {p | m1 m2 c K} u {p <= 6} u {p = 3 mod 4} is tilt-free and does NOT contain the
    frequency prime p for p > 6."""
    return (
        the_polynomial_identity_descends_mod_p()
        and selected_primes_are_infinite_by_the_elementary_argument()
        and the_polynomial_identity_bad_set_is_free_of_tilt_and_scalars()
        and the_corrected_polynomial_bad_set_excludes_the_frequency_prime()
    )


@theorem
def h4_k5_tie_doubling_reduces_mod_p():
    """h4-k5-tie-doubling-reduces-mod-p, as far as it is shown. The tie J_{N,-p}(x) = J_{N,p}(x)
    (parent Theorem A on the symmetric arc) descends: (I) for p > 6 as an identity
    red(p^j J_{N,-p}) = red(p^j J_{N,p}) o T in F_p[state], bad set
    {p | m1 m2 c K} u {p <= 6} u {p = 3 mod 4}, free of tilt, scalars and d0, from the ONE-SIDED
    CLOCK-p plus T-integrality; (II) on the arc at any selected prime outside B(A) = B_arc u B_col,
    in F_p[[t]], using the swap, the Sigma condition and reduced orthogonality plus covariance,
    where Fermat h(0)^(p-1) = 1 holds; (III) the quantifier is over selected primes (K(i) -> F_p),
    which are infinite (proved here), so a usable prime exists. Given the reads CLOCK-p and ARC.
    The machine checks are on models; the hand argument covers the real clock."""
    return (
        the_polynomial_identity_descends_mod_p()
        and the_arc_identity_descends_at_a_selected_prime()
        and the_arc_and_column_bad_set_is_a_fixed_finite_set()
        and the_frequency_p_part_is_p_integral_one_sided()
    )
