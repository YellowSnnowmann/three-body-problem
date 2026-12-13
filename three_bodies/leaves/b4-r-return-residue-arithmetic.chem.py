from chemlean import *

# Lemma b4-r-return-residue-arithmetic.  See b4-r-return-residue-arithmetic.md.
#
# This file checks the ARITHMETIC and POLYNOMIAL layer of the residue theorem of notes
# 124, 126, 127, 177, 179, and proves the load-bearing join J6 by hand in the .md.
#
# JOINS BY READING / NAMED SORRIES (no program here checks them; the .md lists them in full):
#   S1. Hasse bound |a_p| <= 2 sqrt(p) (Sutherland 18.783 notes 8, thm 8.3).  QUOTED, proof unread.
#   S2. Frobenius acts on E[l] with trace a_p and determinant p mod l (Sutherland 18.786 notes 22,
#       cor 22.2).  QUOTED, proof unread.
#   S3. Chebotarev density (Sutherland 18.785 notes 28, thm 28.9).  QUOTED, proof unread.
#   S4. note 128 sections 4-5: the hypergeometric monodromy has no invariant line, so the elliptic
#       parts of the sum vanish, and the uncancelled X^4 pole contradicts constancy.  READ, not
#       machine-checked.
#   S5. note 127 sections 1-5: the general-p residue formula (1) at an arbitrary point.  READ, the
#       polynomial identities it rests on are re-checked here; the normal-form derivation is not.
#   S6. note 177 section 3: the excess-one half (B0^j H_(2p+3)^sigma = 0 at the constant point).
#       READ; the reflection/sign count is by hand.
#   J6. The residue computation holds at EVERY degree-one prime outside a finite set, not only at
#       the infinitely many primes note 124 constructs.  Proved by hand in the .md section 3
#       (reduction O_k[1/M] -> F_p exists at every degree-one prime p not dividing M).  No program
#       checks this finite-presentation step.  It is the load-bearing join; see the .md.
# Sources: notes 124, 126, 127, 128, 177, 178, 179 (read, in this repo).  Sutherland PDFs fetched:
# Hasse (thm 8.3), cor 22.2, thm 28.9; statements read, proofs unread.

from fractions import Fraction
from math import comb, isqrt


# ---------------------------------------------------------------------------
# 1. The reduction of F_p and of the top Legendre polynomials.  Exact integers.
# ---------------------------------------------------------------------------
PRIMES = (5, 13, 17, 29, 37)


@theorem
def binom_d_j_reduces_to_the_fixed_series():
    """binom(d,j) = (-1)^j binom(2j,j)/4^j mod p for j <= d = (p-1)/2, so F_p is the F of note 127."""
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
    """(k+1)^2 f_(k+1) = (k+1/2)^2 f_k mod p, with f_(d+1) = 0: the equation
    y(1-y)F'' + (1-2y)F' - F/4 = 0 coefficient by coefficient."""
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
    """P_(p-1)(x) = 1 and P_(p-2)(x) = x mod p (note 124 section 3)."""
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

    This is the polynomial identity S0 + S2 = (1+3x^2)/2 of note 127 section 5."""
    ok = True
    for p in PRIMES:
        inv2 = pow(2, -1, p)
        zero = [0]
        S0, S2 = zero, zero
        for l in range(2, p - 1):
            e = _modp(_legendre(l), p)
            de = _deriv(e, p)
            e2 = _add(_scale(_mul(e, e, p), -1, p),
                      _scale(_mul(_add([1, 0, -1], [], p), _mul(de, de, p), p), pow(l * (l + 1), -1, p), p),
                      p)
            if l % 2 == 0 and 2 <= l <= p - 3:
                S0 = _add(S0, _scale(e2, inv2, p), p)
            if l % 2 == 1 and 3 <= l <= p - 4:
                S2 = _add(S2, _scale(e2, inv2, p), p)
        target = _scale([1, 0, 3], inv2, p)  # (1 + 3x^2)/2
        ok = ok and _trim(_add(S0, S2, p)) == _trim(target)
    return ok


# ---------------------------------------------------------------------------
# 2. The trace of the Legendre curve.  Point count by squares table; Hasse finite.
# ---------------------------------------------------------------------------
def _trace_by_counting(p, lam):
    squares = {(v * v) % p for v in range(p)}
    points = 1
    for u in range(p):
        g = u * (u - 1) * (u - lam) % p
        points += 1 if g == 0 else (2 if g in squares else 0)
    return p + 1 - points


@theorem
def the_trace_equals_F_of_lambda():
    """a_p = F(lambda) mod p for every lambda not 0 or 1, at the listed primes."""
    ok = True
    for p in PRIMES:
        d = (p - 1) // 2
        f = [comb(d, j) ** 2 % p for j in range(d + 1)]
        for lam in range(2, p):
            a = _trace_by_counting(p, lam)
            fa = sum(c * pow(lam, k, p) for k, c in enumerate(f)) % p
            ok = ok and (a - fa) % p == 0
    return ok


@theorem
def the_listed_traces_obey_hasse():
    """|a_p| <= 2 sqrt(p), checked exactly as a_p^2 <= 4 p at the listed primes (S1 general)."""
    ok = True
    for p in PRIMES:
        for lam in range(2, p):
            a = _trace_by_counting(p, lam)
            ok = ok and a * a <= 4 * p
    return ok


# ---------------------------------------------------------------------------
# 3. Scalar identities (checked for every value of the unknowns).
# ---------------------------------------------------------------------------
@theorem
def F_is_recovered_from_value_and_derivative():
    """F = 2(1+xi^2)(1-S) + 2 xi (1-xi^2) S', from the ODE, with S' = -xi A1.  No division by xi."""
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
    """tr(M^2) = tr(M)^2 - 2 det(M) for every 2x2 matrix M (used in the Chebotarev step)."""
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
    take l the least prime above N.  Then N != 1 mod l."""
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
    in (2^(n-1), 2^n] contribute at most n 2^(-(n-1)/2) to the sum of 1/N(p).  Bounding
    2^(n/2) >= 2^(floor(n/2)) gives the rational majorant sum_{n>=1} n / 2^(floor(n/2)), whose
    partial sums up to n = 200 are below 11 (exact arithmetic; the convergence is a hand argument)."""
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
    """Rows j = 1,3,5 of the three powers k = 1,2,3: determinant -44640 != 0."""
    rows = tuple(tuple(_entry(k, j) for k in (1, 2, 3)) for j in (1, 3, 5))
    return show(_det3(rows) == -44640) and show(-44640 != 0)


@theorem
def the_even_extreme_rows_have_nonzero_determinant():
    """Rows j = 2,4,6 of the three powers k = 1,2,3: determinant 14549760 != 0."""
    rows = tuple(tuple(_entry(k, j) for k in (1, 2, 3)) for j in (2, 4, 6))
    return show(_det3(rows) == 14549760) and show(14549760 != 0)


# ---------------------------------------------------------------------------
# 6. The external theorems and the read-only analytic steps (named sorries).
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
    """Frob_p on E[l] has characteristic polynomial T^2 - a_p T + p mod l (Sutherland 18.786 notes
    22, cor 22.2): QUOTED, proof unread."""
    return sorry(
        "Frob_p in GL2(Z/l) has trace a_p and determinant N(p) = p mod l (Sutherland 18.786 notes "
        "22, cor 22.2; statement read, proof unread)"
    )


@theorem
def chebotarev_density_for_the_torsion_field():
    """Chebotarev for K_l = k(E[l]) over k (Sutherland 18.785 notes 28, thm 28.9, Dirichlet
    density #C/#G): QUOTED, proof unread."""
    return sorry(
        "Chebotarev: every conjugacy class of Gal(K_l/k) has Dirichlet density #C/#G > 0 "
        "(Sutherland 18.785 notes 28, thm 28.9; statement read, proof unread)"
    )


@theorem
def the_chebotarev_application_forces_det_one():
    """Given the three quoted theorems: all Frobenius traces equal a0 outside a density-zero set,
    hence (Chebotarev) every element of G has trace a0; the identity gives a0 = 2 mod l, and M, M^2
    in G give det M = 1 mod l.  This is the logical step, checked here only through the matrix
    identities; Chebotarev itself is S3."""
    return (
        a_two_by_two_matrix_obeys_the_trace_determinant_identity()
        and two_traces_equal_two_force_the_determinant_one()
        and a_norm_cannot_be_one_mod_every_odd_prime()
        and chebotarev_density_for_the_torsion_field()
    )


@theorem
def no_two_residues_can_both_be_prescribed():
    """Note 179 section 1: S(xi), S'(xi) cannot be the reductions of two fixed elements of k at all
    degree-one primes outside a finite set, for xi in k with xi^2 not 0 or 1.

    Shown here: the exact reduction from (S, S') to the trace (F_recovered...), the finite checks,
    the matrix and norm steps.  Rests on S1 (Hasse) and S3 (Chebotarev) and S2 (Frobenius)."""
    return (
        binom_d_j_reduces_to_the_fixed_series()
        and f_satisfies_the_hypergeometric_recurrence()
        and the_trace_equals_F_of_lambda()
        and F_is_recovered_from_value_and_derivative()
        and the_exceptional_reciprocal_norm_sum_converges()
        and hasse_bound_for_the_legendre_curve()
        and frobenius_acts_on_torsion_with_trace_a_and_determinant_p()
        and the_chebotarev_application_forces_det_one()
    )


@theorem
def the_reduction_holds_at_every_degree_one_prime():
    """J6, the load-bearing join (proved by hand in the .md section 3).  Note 124 constructs
    infinitely many primes; the residue computation is a finite-presentation identity over
    O_k[1/M], so it reduces at every degree-one prime p not dividing M."""
    return sorry(
        "J6: the residue identity is an identity in O_k[1/M] for a fixed finite M (finitely many "
        "coefficients), and O_k[1/M] -> F_p is defined at every degree-one prime p not dividing M. "
        "Hence 'all degree-one primes outside a finite set'.  Hand proof, .md section 3; no program "
        "checks it."
    )


@theorem
def the_isotropic_case_at_zero_uses_note_128_sections_4_and_5():
    """d0 != 0 with d0^2 = 0 gives a contradiction: some B_sigma != 0, note 128 sections 4-5 remove
    the elliptic parts and the X^4 term blows up on one branch (read, not machine-checked)."""
    return sorry(
        "note 128 sections 4-5 for the arguments xi + 2 B (1-X)/W: the hypergeometric monodromy has "
        "no invariant line, so the elliptic parts cancel, and the X^4 pole contradicts constancy "
        "(read, argued in the .md, not machine-checked)"
    )


@theorem
def the_residue_formula_holds_at_an_arbitrary_point_for_all_large_p():
    """Note 127 (1): p^j J_N = -4cm (-A)^j/(fm) sum_sigma h_sigma^p (sigma i)^(-j) (B0^j Q_sigma)(e,z)
    for all sufficiently large p.  The polynomial identities it rests on are checked here; the
    normal-form derivation is read (note 127)."""
    return (
        the_top_two_legendre_polynomials_reduce_trivially()
        and the_even_odd_polynomial_sums_add_to_one_plus_three_x_squared()
        and the_odd_extreme_rows_have_nonzero_determinant()
        and the_even_extreme_rows_have_nonzero_determinant()
        and sorry(
            "note 127 sections 1-5: the general-p normal-form computation of the residue at N_j "
            "(read; the Legendre reductions and the S0+S2 identity it uses are re-checked here, the "
            "derivation itself is not machine-checked)"
        )
    )


@theorem
def b4_r_return_residue_arithmetic():
    """The residue theorem: the arithmetic non-incidence (no two residues can both be prescribed)
    plus the residue formula at an arbitrary point, at every degree-one prime outside the explicit
    finite set Z of the .md.  Conditional on S1, S2, S3 (quoted) and S4, S5, S6, J6 (read/hand)."""
    return (
        no_two_residues_can_both_be_prescribed()
        and the_reduction_holds_at_every_degree_one_prime()
        and the_isotropic_case_at_zero_uses_note_128_sections_4_and_5()
        and the_residue_formula_holds_at_an_arbitrary_point_for_all_large_p()
    )
