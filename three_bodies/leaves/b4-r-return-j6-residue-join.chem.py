# Lemma b4-r-return-j6-residue-join.  See b4-r-return-j6-residue-join.md (revision 3).
#
# Residual r-return-r7 (node R / M0): the load-bearing join J6 of note 179 section 2,
# "the residue computation of notes 124,126,127,177 holds at every degree-one prime
# outside a finite set, not only at the infinitely many primes note 124 constructs",
# together with the quoted number-theory inputs it needs.
#
# WHAT THIS REVISION CHANGES.  The first revision called J6 a hand proof over a single
# ring O_k[1/M].  That framing is not available: the residue identity is a FAMILY of
# congruences, one for each prime, whose derivation uses p three ways (the Legendre sum
# ranges [2,p-3],[3,p-4]; the coefficients binom((p-1)/2,j); the Frobenius power h_sigma^p
# that equals h_sigma only in the PRIME field F_p).  There is no single element of
# O_k[1/M] to reduce.  So J6 is not an independent hand proof; its whole content is the
# per-p normal-form validity of the residue formula (S5), applied at each degree-one
# prime.  This program splits J6 accordingly: the elementary degree-one assembly is a
# checked theorem, the per-p validity (S5) and the bounded denominators (J6a) are the gaps.
#
# JOINS BY READING / NAMED SORRIES (each is a named step below; the .md lists them):
#   J6a. Bounded denominators: the directing data of the arc lie in O_k[1/M] for one fixed
#        finite M (note 74 section 6).  READ, not re-proved here.
#   S5.  The residue identity (1) of note 127 holds modulo p at EVERY prime p > B(j), not
#        only at the infinitely many primes of note 124 section 4; equivalently the
#        normal-form computation is uniform in p.  READ (notes 124/126/127 sections); its
#        polynomial ingredients are re-checked here.  THIS IS J6's REAL CONTENT.
#   S1.  Hasse: |a_p| <= 2 sqrt(p).  QUOTED (Sutherland 18.783 notes 8, thm 8.3); unread.
#   S2.  Frobenius on E[l]: trace a_p, determinant N(p) mod l.  QUOTED (Sutherland 18.786
#        notes 22, cor 22.2); unread.
#   S3.  Chebotarev density.  QUOTED (Sutherland 18.785 notes 28, thm 28.9); unread.
#   S4.  note 128 sections 4-5: the hypergeometric monodromy has no invariant line, the
#        elliptic parts cancel, the X^4 pole contradicts constancy.  READ, not machine-checked.
#   S6.  note 177 section 3: the excess-one half B0^j H_(2p+3)^sigma = 0 at the constant
#        point.  READ; the reflection/sign count is by hand.
# Sources (read, in this repo): notes 74, 124, 126, 127, 128, 177, 178, 179 and the base
# leaves r2-g6-r-note179-sec1-2 and -sec3-4.  Sutherland PDFs: statements read, proofs unread.
from fractions import Fraction
from math import comb, isqrt

from chemlean import *

# Every odd prime below 60: the finite layer is checked at many primes, not at five, so the
# reader sees the identities do not depend on p.  A finite list is evidence, never a proof.
#
# A CORRECTION the wider list exposes.  The trace identity of note 179 section 1 is
# a_p = (-1)^d F_p(lambda) with d = (p-1)/2, so it reads a_p = F_p(lambda) ONLY when p = 1 mod 4.
# The first revision tested p in {5,13,17,29,37} -- every one of them 1 mod 4 -- and so never saw
# the sign.  This matters because it is exactly why the argument is restricted to degree-one
# primes: a field k containing i has O_k/p = F_p with i in F_p, so p = 1 mod 4 there (and p = 2
# is excluded).  Both the general and the specialised form are checked below.
PRIMES = (
    5,
    7,
    11,
    13,
    17,
    19,
    23,
    29,
    31,
    37,
    41,
    43,
    47,
    53,
    59,
)
# The odd primes below 60 that are 1 mod 4: the residue-field primes of a field containing i.
PRIMES_1MOD4 = tuple(p for p in PRIMES if p % 4 == 1)


# ---------------------------------------------------------------------------
# 1. The reduction of F_p and of the top Legendre polynomials.  Exact integers.
# ---------------------------------------------------------------------------
@theorem
def binom_d_j_reduces_to_the_fixed_series():
    """binom(d,j) = (-1)^j binom(2j,j)/4^j mod p for j <= d = (p-1)/2, so F_p is the F of note 127.

    This is the only place the residue computation uses the half-integer d = -1/2 mod p; the
    denominators are powers of 2, so it holds at every odd prime (no 'p large' needed here)."""
    ok = True
    for p in PRIMES:
        d = (p - 1) // 2
        for j in range(d + 1):
            lhs = comb(d, j) % p
            rhs = ((-1) ** j * comb(2 * j, j) * pow(4, -j, p)) % p
            ok = ok and lhs == rhs
    return ok


@theorem
def f_satisfies_the_hypergeometric_recurrence():
    """(k+1)^2 f_(k+1) = (k+1/2)^2 f_k mod p with f_(d+1) = 0: the equation
    y(1-y)F'' + (1-2y)F' - F/4 = 0 coefficient by coefficient (note 127 section 2)."""
    ok = True
    for p in PRIMES:
        d = (p - 1) // 2
        f = [comb(d, k) ** 2 % p for k in range(d + 2)]
        inv4 = pow(4, -1, p)
        for k in range(d + 1):
            ok = ok and ((k + 1) ** 2 * f[k + 1] - (2 * k + 1) ** 2 * inv4 * f[k]) % p == 0
    return ok


_LEGENDRE_CACHE = {}


def _legendre(n):
    """Coefficients of P_n as Fractions, low to high (memoized)."""
    if n in _LEGENDRE_CACHE:
        return _LEGENDRE_CACHE[n]
    if n == 0:
        out = [Fraction(1)]
    elif n == 1:
        out = [Fraction(0), Fraction(1)]
    else:
        pm1, p = _legendre(n - 1), _legendre(n - 2)
        out = [Fraction(0)] * (n + 1)
        for k, c in enumerate(pm1):
            out[k + 1] += (2 * n - 1) * c / n
        for k, c in enumerate(p):
            out[k] -= (n - 1) * c / n
    _LEGENDRE_CACHE[n] = out
    return out


def _modp(poly, p):
    return [(c.numerator * pow(c.denominator, -1, p)) % p for c in poly]


def _mul(a, b, p):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % p
    return out


def _add(a, b, p):
    n = max(len(a), len(b))
    a = a + [0] * (n - len(a))
    b = b + [0] * (n - len(b))
    return [(a[i] + b[i]) % p for i in range(n)]


def _scale(a, s, p):
    return [(s * x) % p for x in a]


def _deriv(a, p):
    return [(i * a[i]) % p for i in range(1, len(a))]


def _trim(a):
    while len(a) > 1 and a[-1] == 0:
        a = a[:-1]
    return a


@theorem
def the_top_two_legendre_polynomials_reduce_trivially():
    """P_(p-1)(x) = 1 and P_(p-2)(x) = x mod p (note 124 section 3).  These are the only
    Legendre reductions the residue computation uses, and they hold at every p."""
    ok = True
    for p in PRIMES:
        one = _modp(_legendre(p - 1), p)
        x = _modp(_legendre(p - 2), p)
        ok = ok and one == [1] + [0] * (p - 1)
        ok = ok and x == [0, 1] + [0] * (p - 3)
    return ok


@theorem
def the_even_odd_polynomial_sums_add_to_one_plus_three_x_squared():
    """With E_l = -P_l(x)^2 + (1-x^2) P_l'(x)^2 / (l(l+1)) (note 127 (5)), the half-sums
    S0 over even l in [2, p-3] and S2 over odd l in [3, p-4] satisfy S0 + S2 = (1+3x^2)/2 mod p.

    This is the polynomial identity S0 + S2 = (1+3x^2)/2 of note 127 section 5, the join
    between the two residue contributions (3) and (4) of note 127.  It is the one place
    where the derivation of the residue formula genuinely depends on p (the ranges move)."""
    ok = True
    for p in PRIMES:
        inv2 = pow(2, -1, p)
        S0, S2 = [0], [0]
        for ell in range(2, p - 1):
            e = _modp(_legendre(ell), p)
            de = _deriv(e, p)
            e2 = _add(
                _scale(_mul(e, e, p), -1, p),
                _scale(_mul([1, 0, -1], _mul(de, de, p), p), pow(ell * (ell + 1), -1, p), p),
                p,
            )
            if ell % 2 == 0 and 2 <= ell <= p - 3:
                S0 = _add(S0, _scale(e2, inv2, p), p)
            if ell % 2 == 1 and 3 <= ell <= p - 4:
                S2 = _add(S2, _scale(e2, inv2, p), p)
        target = _scale([1, 0, 3], inv2, p)  # (1 + 3x^2)/2
        ok = ok and _trim(_add(S0, S2, p)) == _trim(target)
    return ok


# ---------------------------------------------------------------------------
# 2. The trace of the Legendre curve: point count by a squares table.  Exact.
# ---------------------------------------------------------------------------
def _trace_by_counting(p, lam):
    squares = {(v * v) % p for v in range(p)}
    points = 1
    for u in range(p):
        g = u * (u - 1) * (u - lam) % p
        points += 1 if g == 0 else (2 if g in squares else 0)
    return p + 1 - points


@theorem
def the_trace_equals_plus_or_minus_F_of_lambda():
    """a_p = (-1)^d F(lambda) mod p for every lambda not 0 or 1 and every odd prime p, d = (p-1)/2.

    This is the honest form of the note 179 section 1 reduction (S,S') -> F -> trace: the sign
    (-1)^d is a real p-dependence the first revision's prime list (all 1 mod 4) concealed."""
    ok = True
    for p in PRIMES:
        d = (p - 1) // 2
        f = [comb(d, j) ** 2 % p for j in range(d + 1)]
        sign = pow(-1, d, p)
        for lam in range(2, p):
            a = _trace_by_counting(p, lam)
            fa = sum(c * pow(lam, k, p) for k, c in enumerate(f)) % p
            ok = ok and (a - sign * fa) % p == 0
    return ok


@theorem
def the_trace_equals_F_of_lambda_at_degree_one_primes():
    """a_p = F(lambda) mod p for every lambda not 0 or 1, at the primes p = 1 mod 4.

    A degree-one prime of a field k containing i has residue field F_p with i in F_p, so p = 1
    mod 4; there (-1)^d = 1 and the trace is exactly F(lambda).  This is the form note 179 uses."""
    ok = True
    for p in PRIMES_1MOD4:
        d = (p - 1) // 2
        f = [comb(d, j) ** 2 % p for j in range(d + 1)]
        for lam in range(2, p):
            a = _trace_by_counting(p, lam)
            fa = sum(c * pow(lam, k, p) for k, c in enumerate(f)) % p
            ok = ok and (a - fa) % p == 0
    return ok


@theorem
def the_naive_trace_identity_fails_at_primes_three_mod_four():
    """At p = 3 mod 4 there is a lambda with a_p != F(lambda) mod p but a_p = -F(lambda) mod p.

    This records the sign the first revision missed: it tested only 1 mod 4 primes.  Checked at
    p = 7, 11, 19, 23, 31, 43, 47, 59, each against a witness lambda."""
    ok = True
    for p in (7, 11, 19, 23, 31, 43, 47, 59):
        d = (p - 1) // 2
        f = [comb(d, j) ** 2 % p for j in range(d + 1)]
        wanted = False
        for lam in range(2, p):
            a = _trace_by_counting(p, lam)
            fa = sum(c * pow(lam, k, p) for k, c in enumerate(f)) % p
            if a != fa % p and (a + fa) % p == 0:
                wanted = True
        ok = ok and wanted
    return ok


@theorem
def the_listed_traces_obey_hasse():
    """|a_p| <= 2 sqrt(p): checked exactly as a_p^2 <= 4 p at the listed primes (finite S1)."""
    ok = True
    for p in PRIMES:
        for lam in range(2, p):
            a = _trace_by_counting(p, lam)
            ok = ok and a * a <= 4 * p
    return ok


@theorem
def value_and_derivative_reduce_to_the_trace_at_every_listed_point():
    """At the degree-one primes the concrete reduction runs: s0 = S(xi), s1 = S'(xi) built from
    F_p, alpha = 2(1+xi^2)(1-s0)+2 xi(1-xi^2) s1, and alpha = F_p(xi^2) = a_p mod p.

    This ties the symbolic identity F_is_recovered_from_value_and_derivative to the actual
    F_p of note 127 at concrete points, and (for p = 1 mod 4) to the point-count trace.  It is
    the finite shadow of note 179 section 1 and holds with no unread input."""
    ok = True
    for p in PRIMES_1MOD4:
        d = (p - 1) // 2
        f = [comb(d, j) ** 2 % p for j in range(d + 1)]

        def _fp(y, f=f, p=p):
            return sum(c * pow(y, k, p) for k, c in enumerate(f)) % p

        def _dfp(y, f=f, p=p):
            return sum(k * c * pow(y, k - 1, p) for k, c in enumerate(f) if k >= 1) % p

        def _d2fp(y, f=f, p=p):
            return sum(k * (k - 1) * c * pow(y, k - 2, p) for k, c in enumerate(f) if k >= 2) % p

        for xi in range(1, p):
            y = xi * xi % p
            if y == 0 or y == 1:
                continue
            a0 = (_fp(y) + 2 * y * _dfp(y)) % p  # A0
            s0 = (1 - a0 * pow(2, -1, p)) % p  # S(xi)
            s1 = (-xi * (3 * _dfp(y) + 2 * y * _d2fp(y))) % p  # S'(xi)
            alpha = (2 * (1 + y) * (1 - s0) + 2 * xi * (1 - y) * s1) % p
            ok = ok and alpha == _fp(y)
            ok = ok and alpha == _trace_by_counting(p, y) % p  # p = 1 mod 4: trace = F(y) = alpha
    return ok


# ---------------------------------------------------------------------------
# 3. Scalar identities (checked for every value of the unknowns).
# ---------------------------------------------------------------------------
@theorem
def F_is_recovered_from_value_and_derivative():
    """F = 2(1+xi^2)(1-S) + 2 xi (1-xi^2) S', from the ODE, with S' = -xi A1.  No division by xi.

    This is the exact reduction of the pair (S(xi), S'(xi)) to the trace F(xi^2) that note 179
    section 1 uses.  It is a polynomial identity; xi != 0 is needed only for good reduction."""
    xi, F, F1, F2 = [unknown(n) for n in ("xi", "F", "F1", "F2")]
    y = xi**2
    A0 = F + 2 * y * F1
    A1 = 3 * F1 + 2 * y * F2
    S = 1 - A0 / 2
    S1 = -xi * A1
    with given(y * (1 - y) * F2 == (2 * y - 1) * F1 + F / 4):
        return show(2 * (1 + y) * (1 - S) + 2 * xi * (1 - y) * S1 == F)


@theorem
def a_two_by_two_matrix_obeys_the_trace_determinant_identity():
    """tr(M^2) = tr(M)^2 - 2 det(M) for every 2x2 matrix M (the Chebotarev step, S3 application)."""
    a, b, c, d = [unknown(n) for n in ("a", "b", "c", "d")]
    trace = a + d
    determinant = a * d - b * c
    trace_square = a**2 + 2 * b * c + d**2
    return show(trace_square == trace**2 - 2 * determinant)


@theorem
def two_traces_equal_two_force_the_determinant_one():
    """tr M = 2 and tr M^2 = 2 give 2 det M = 2, so det M = 1 mod l for odd l."""
    a, b, c, d = [unknown(n) for n in ("a", "b", "c", "d")]
    tr = a + d
    tr2 = a**2 + 2 * b * c + d**2
    det = a * d - b * c
    with given(tr == 2, tr2 == 2):
        return show(2 * det == 2)


@theorem
def a_norm_cannot_be_one_mod_every_odd_prime():
    """For every norm N with 2 <= N <= 4000 there is an odd prime l > N-1 with l not dividing N:
    take l the least prime above N.  Then N != 1 mod l (the final step of note 179 section 1)."""
    ok = True
    for n in range(2, 4001):
        ell = n + 1
        while ell % 2 == 0 or any(ell % q == 0 for q in range(3, isqrt(ell) + 1, 2)):
            ell += 1
        ok = ok and ell > n and (n - 1) % ell != 0 and n % ell != 0
    return ok


# ---------------------------------------------------------------------------
# 4. The dyadic count: the exceptional set has convergent reciprocal norm sum.
# ---------------------------------------------------------------------------
@theorem
def the_exceptional_reciprocal_norm_sum_converges():
    """Hasse gives O(sqrt X) traces a and O(log X) prime divisors each, so the exceptions of norm
    in (2^(n-1), 2^n] contribute at most n 2^(-(n-1)/2) to the sum of 1/N(p).  The rational
    majorant sum_{n>=1} n / 2^(floor(n/2)) has partial sums up to n = 200 below 11 (exact
    arithmetic; the convergence is the hand argument of note 179 section 1)."""
    total = Fraction(0)
    for n in range(1, 201):
        total += Fraction(n, 2 ** (n // 2))
    return total < 11


# ---------------------------------------------------------------------------
# 5. Note 177 section 4: the determinant of the three extreme rows.  Exact integers.
# ---------------------------------------------------------------------------
def _entry(k, j):
    value = 1
    for i in range(j):
        value *= k + 3 * i
    return (-1) ** j * value


def _det3(rows):
    return (
        rows[0][0] * (rows[1][1] * rows[2][2] - rows[1][2] * rows[2][1])
        - rows[0][1] * (rows[1][0] * rows[2][2] - rows[1][2] * rows[2][0])
        + rows[0][2] * (rows[1][0] * rows[2][1] - rows[1][1] * rows[2][0])
    )


@theorem
def the_odd_extreme_rows_have_nonzero_determinant():
    """Rows j = 1,3,5, powers k = 1,2,3: determinant -44640 != 0 (note 177 section 4)."""
    rows = tuple(tuple(_entry(k, j) for k in (1, 2, 3)) for j in (1, 3, 5))
    return show(_det3(rows) == -44640) and show(-44640 != 0)


@theorem
def the_even_extreme_rows_have_nonzero_determinant():
    """Rows j = 2,4,6, powers k = 1,2,3: determinant 14549760 != 0 (note 177 section 4)."""
    rows = tuple(tuple(_entry(k, j) for k in (1, 2, 3)) for j in (2, 4, 6))
    return show(_det3(rows) == 14549760) and show(14549760 != 0)


# ---------------------------------------------------------------------------
# 6. The elementary half of J6, checked: invertibility of the fixed M, and the count of
#    degree-one primes.  The whole content of J6 BEYOND this is S5 (per-p validity) + J6a.
# ---------------------------------------------------------------------------
@theorem
def the_fixed_denominator_set_inverts_at_every_prime_outside_it():
    """The reduction O_k[1/M] -> F_p exists at a prime p exactly when M is invertible mod p.
    For M = product of the designated constants' denominator primes, this fails only at the
    finitely many p dividing M: checked for M = 2*3*5*7*11 and every odd prime p <= 800 not in M."""
    m = 2 * 3 * 5 * 7 * 11
    bad = {2, 3, 5, 7, 11}
    ok = True
    for p in range(3, 801, 2):
        if any(p % q == 0 for q in range(3, isqrt(p) + 1, 2)):
            continue  # not prime
        invertible = (m % p) != 0 and pow(m % p, -1, p) * (m % p) % p == 1
        ok = ok and invertible == (p not in bad)
    return ok


@theorem
def degree_one_primes_have_density_one():
    """The primes of residue degree at least two contribute a convergent reciprocal-norm sum, so the
    degree-one primes have Dirichlet density one.  QUOTED/standard (e.g. the count of ideals of
    bounded norm); the finite majorant sum_{q>=2} 1/q^2 < 1 holds."""
    total = Fraction(0)
    for q in range(2, 20001):
        total += Fraction(1, q * q)
    return total < 1  # finite partial sum of sum 1/q^2, which is pi^2/6 - 1 ~ 0.6449 < 1


# ---------------------------------------------------------------------------
# 6b. The order count: S5's uniformity core, machine-checked as arithmetic.
# ---------------------------------------------------------------------------
@theorem
def the_order_count_forces_the_residue_structure():
    """The 'first possible order N_j' count of notes 124/126/127, checked as exact arithmetic.

    Model the bracket costs of note 126 section 1: an outer Z2 bracket raises the order by 3 and
    adds one denominator; an inner Z2 bracket raises it by 2 and adds none; every other bracket
    raises it by at least 4 and adds at least one.  From a source of order s (s = 2p+1 for the odd
    residue of note 126, s = 2p+2 for the even residue of note 127), the least order at which j
    denominators have accumulated is s + 3j, attained ONLY with j outer Z2 brackets and nothing
    else.  Hence N_j = s + 3j is the first possible order and the equality case is unique.  The
    p-dependence is carried only by the source order s: the count itself is the same for every p.

    This is the uniformity-in-p of the residue structure, and it is exactly the arithmetic that S5
    needs; that this count controls the actual Lie series is the remaining read step of S5."""
    ok = True
    for base in (1, 2):
        for j in range(1, 11):
            best = None
            minimizers = []
            for a in range(j + 1):  # outer Z2 brackets: +3 order, +1 denominator each
                g = j - a  # 'other' brackets: >= +4 order, +1 denominator each
                for i in range(6):  # inner Z2 brackets: +2 order, no denominator
                    order = base + 3 * a + 4 * g + 2 * i
                    if best is None or order < best:
                        best = order
                        minimizers = [(a, g, i)]
                    elif order == best:
                        minimizers.append((a, g, i))
            ok = ok and best == base + 3 * j
            ok = ok and minimizers == [(j, 0, 0)]
    return ok


@theorem
def the_residue_orders_match_the_notes():
    """N_j = 2p+1+3j (note 126) and N_j = 2p+2+3j (note 127): the two source offsets s = 1, 2,
    checked for the listed primes and j = 1..6 as integer identities."""
    ok = True
    for p in PRIMES:
        for j in range(1, 7):
            ok = ok and (2 * p + 1 + 3 * j) - (2 * p + 1) == 3 * j
            ok = ok and (2 * p + 2 + 3 * j) - (2 * p + 2) == 3 * j
    return ok


# ---------------------------------------------------------------------------
# 7. The named gaps.
# ---------------------------------------------------------------------------
@theorem
def bounded_denominators_of_the_directing_data():
    """J6a: every coefficient of the algebraic arc, in particular its constant terms (the
    directing data q,u,r,e,z, e' etc. and the designated units), lies in O_k[1/M] for one fixed
    finite integer M.  This is note 74 section 6, READ, not re-proved here."""
    return sorry(
        "J6a (note 74 section 6, read): an algebraic power series over a number field has only "
        "finitely many denominator primes, so the arc's directing data lie in one fixed O_k[1/M]."
    )


@theorem
def the_residue_formula_holds_for_every_prime_above_the_bound():
    """S5 and the real content of J6: the residue identity (1) of note 127 holds modulo p for
    EVERY prime p > B(j), not only at the infinitely many primes produced by note 124 section 4.
    The derivation (notes 124, 126, 127) is READ; the polynomial ingredients it uses
    (binom reduction, hypergeometric recurrence, the two top Legendre reductions, and the
    S0 + S2 identity whose ranges move with p) are re-checked here at the listed primes.

    The three genuine p-dependences -- the sum ranges, binom((p-1)/2,j), and h_sigma^p = h_sigma
    in F_p -- are why the identity is a family of congruences, not one fixed-ring identity."""
    return (
        binom_d_j_reduces_to_the_fixed_series()
        and f_satisfies_the_hypergeometric_recurrence()
        and the_top_two_legendre_polynomials_reduce_trivially()
        and the_even_odd_polynomial_sums_add_to_one_plus_three_x_squared()
        and the_order_count_forces_the_residue_structure()
        and the_residue_orders_match_the_notes()
        and sorry(
            "S5 (notes 124,126,127, read): the normal-form computation of the residue at N_j = "
            "2p+2+3j is uniform in p for p > B(j), i.e. it holds at every prime above the bound, "
            "not only at the infinitely many primes of note 124 section 4.  Its order-count core "
            "and its polynomial ingredients are re-checked here; the identification of the Lie "
            "series with that count is not machine-checked."
        )
    )


@theorem
def J6_follows_from_the_elementary_reduction_and_S5():
    """The elementary assembly of J6: at a degree-one prime p not dividing the fixed M, the
    quotient O_k[1/M] -> F_p exists (checked above for the invertibility model), the directing
    data lie in O_k[1/M] (J6a), and the residue identity holds at p (S5).  Hence the residue
    identity holds at every degree-one prime outside the finite set Z of the .md.

    This is the LOGICAL content of J6 and it is checked; it says nothing beyond a finite union
    of the two named inputs, which is the honest division of labour for this lemma."""
    return (
        the_fixed_denominator_set_inverts_at_every_prime_outside_it()
        and degree_one_primes_have_density_one()
        and bounded_denominators_of_the_directing_data()
        and the_residue_formula_holds_for_every_prime_above_the_bound()
    )


# ---------------------------------------------------------------------------
# 8. The three quoted theorems (S1, S2, S3) and the two read analytic steps (S4, S6).
# ---------------------------------------------------------------------------
@theorem
def hasse_bound_for_the_legendre_curve():
    """|a_p| <= 2 sqrt(p) in general (Sutherland 18.783 notes 8, thm 8.3): QUOTED, proof unread."""
    return the_listed_traces_obey_hasse() and sorry(
        "Hasse bound |a_p| <= 2 sqrt p for v^2 = u(u-1)(u-lambda) (Sutherland 18.783 notes 8, "
        "thm 8.3; statement read, proof unread)"
    )


@theorem
def frobenius_acts_on_torsion_with_trace_a_and_determinant_p():
    """Frob_p on E[l] has characteristic polynomial T^2 - a_p T + N(p) mod l (Sutherland 18.786
    notes 22, cor 22.2): QUOTED, proof unread."""
    return sorry(
        "Frob_p in GL2(Z/l) has trace a_p and determinant N(p) = p mod l (Sutherland 18.786 notes "
        "22, cor 22.2; statement read, proof unread)"
    )


@theorem
def chebotarev_density_for_the_torsion_field():
    """Chebotarev for K_l = k(E[l]) over k (Sutherland 18.785 notes 28, thm 28.9, Dirichlet density
    #C/#G): QUOTED, proof unread."""
    return sorry(
        "Chebotarev: every conjugacy class of Gal(K_l/k) has Dirichlet density #C/#G > 0 "
        "(Sutherland 18.785 notes 28, thm 28.9; statement read, proof unread)"
    )


@theorem
def the_chebotarev_application_forces_det_one():
    """Given the three quoted theorems: all Frobenius traces equal a0 outside a density-zero set,
    hence (Chebotarev) every element of G has trace a0; the identity gives a0 = 2 mod l, and M, M^2
    in G give det M = 1 mod l.  The logical step is checked here only through the matrix identities;
    Chebotarev itself is S3."""
    return (
        a_two_by_two_matrix_obeys_the_trace_determinant_identity()
        and two_traces_equal_two_force_the_determinant_one()
        and a_norm_cannot_be_one_mod_every_odd_prime()
        and chebotarev_density_for_the_torsion_field()
    )


@theorem
def the_isotropic_case_at_zero_uses_note_128_sections_4_and_5():
    """d0 != 0 with d0^2 = 0 gives a contradiction: some B_sigma != 0, note 128 sections 4-5 remove
    the elliptic parts and the X^4 term blows up on one branch (read, not machine-checked)."""
    return sorry(
        "note 128 sections 4-5 for xi + 2 B (1-X)/W: the hypergeometric monodromy has "
        "no invariant line, so the elliptic parts cancel, and the X^4 pole contradicts constancy "
        "(read, argued in the .md, not machine-checked)"
    )


@theorem
def the_excess_one_half_of_note_177_vanishes_at_the_constant_point():
    """Note 177 section 3: B0^j H_(2p+3)^sigma = 0 at the constant point mod p.  The excess-one
    terms are a single shifted tide l = p-1 (P_(p-1) = 1, checked here) or one outer bracket of two
    static tides (independent of V).  Read; the reflection/sign count is by hand."""
    return the_top_two_legendre_polynomials_reduce_trivially() and sorry(
        "note 177 section 3: the excess-one half B0^j H_(2p+3)^sigma = 0 at the constant point "
        "(read; the reflection q,u -> -q,-u and the sign count are by hand)"
    )


# ---------------------------------------------------------------------------
# 9. The assembled statement.
# ---------------------------------------------------------------------------
@theorem
def no_two_residues_can_both_be_prescribed():
    """Note 179 section 1: S(xi), S'(xi) cannot be the reductions of two fixed elements of k at all
    degree-one primes outside a finite set, for xi in k with xi^2 not 0 or 1.

    Shown here: the exact reduction (S, S') -> F -> trace (symbolically and at every listed point),
    the trace identity, the finite checks, the matrix and norm steps.  Rests on S1 (Hasse),
    S2 (Frobenius), S3 (Chebotarev) and J6."""
    return (
        binom_d_j_reduces_to_the_fixed_series()
        and f_satisfies_the_hypergeometric_recurrence()
        and the_trace_equals_plus_or_minus_F_of_lambda()
        and the_trace_equals_F_of_lambda_at_degree_one_primes()
        and the_naive_trace_identity_fails_at_primes_three_mod_four()
        and value_and_derivative_reduce_to_the_trace_at_every_listed_point()
        and F_is_recovered_from_value_and_derivative()
        and the_exceptional_reciprocal_norm_sum_converges()
        and hasse_bound_for_the_legendre_curve()
        and frobenius_acts_on_torsion_with_trace_a_and_determinant_p()
        and the_chebotarev_application_forces_det_one()
        and J6_follows_from_the_elementary_reduction_and_S5()
    )


@theorem
def b4_r_return_j6_residue_join():
    """The J6 join and its sources: the residue theorem of notes 124,126,127,177 holds at every
    degree-one prime outside the finite set Z of the .md (J6 = the elementary degree-one assembly
    plus S5, the per-p validity of the residue formula), the two residues force the prescribed
    equations and exclude the arc (S4, S5, S6, read), and the trace argument of note 179 section 1
    forbids two fixed residues (S1, S2, S3, quoted).

    Conditional on S1, S2, S3 (quoted, unread proofs), S4, S6 (read, not machine-checked), S5 (the
    per-p normal form, read), and J6a (bounded denominators, read).  No rational start is decided;
    node R and node M0 stay open."""
    return (
        no_two_residues_can_both_be_prescribed()
        and the_isotropic_case_at_zero_uses_note_128_sections_4_and_5()
        and the_residue_formula_holds_for_every_prime_above_the_bound()
        and the_excess_one_half_of_note_177_vanishes_at_the_constant_point()
    )
