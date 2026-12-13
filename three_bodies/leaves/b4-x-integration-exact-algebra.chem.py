"""Leaf b4-x-integration-exact-algebra: the exact-algebra spine of F1/a1-a7.

Covers inventory residuals x-integration-r18 (a1), r19 (a2-a4), r20 (a5), r21 (a6).

What this program checks, exactly (no float, no Decimal):
  1. the multiquadratic sign-character matrices H_m (m <= 4) satisfy H H^T = 2^m I,
     i.e. the characters chi_d(g) = (-1)^{popcount(d & g)} are orthonormal up to 2^m
     (this is the machine check of the independence proof of b4-x-integration-exact-algebra.md
     section 3 for the rank k <= 3 case F1 actually needs);
  2. the rank-three reduction on the three pair distances: the monomial classes are the
     squarefree divisors, distinct exactly when the classes are independent;
  3. a self-contained exact merge/zero/sign for sums of rational multiples of square roots,
     with the stopping bound of section 2 instantiated;
  4. the eps >= 0 Kepler branch decision in the no-squaring rational form;
  5. the CAD projection degree recurrence (section 6) on small instances.

Named sorries (hand joins; chemlean cannot express them):
  * multiquadratic_independence_general (section 3): independence for every m, by the
    character orthogonality induction.  The finite orthogonality is checked here; the
    induction over m is the sorry.
  * tower_induction_general (section 3): a4 section 4, induction over the tower levels.
  * v_star_is_a_computable_real (section 5): the H16 two-outcome flow; the brackets are a
    computable real, equality is not decided by any finite interval test.
  * effective_cad_qe_general (section 6): the multi-block effective QE (quoted, not read).

JOINS BY READING (no program here checks them):
  J1. The character orthogonality identity sum_g chi_d(g) chi_e(g) = 2^m delta_{de} is
      checked for m = 1..4; that it holds for every m is the induction of section 3.
  J2. The rational-arithmetic layer (Fraction, math.isqrt) is standard; read.
  J3. The Kepler facts (eps = |u|^2/2 - K/r; apsides as roots of the radial equation) are
      textbook; the no-squaring form is checked here, the facts are not re-derived.
  J4. The sources named in section 6 (Collins 1975; Basu-Pollack-Roy; Tarski 1951) are
      quoted, NOT read.  Nothing here rests on their wording.
"""

import random
from fractions import Fraction as Q
from math import isqrt

from chemlean import *

# ---------------------------------------------------------------- 1. sign characters


def popcount(x):
    return bin(x).count("1")


def character(d, g):
    """chi_d(g) = (-1)^{popcount(d & g)}, d, g bitmasks in {0,...,2^m-1}."""
    return -1 if popcount(d & g) % 2 else 1


def hadamard(m):
    """The 2^m x 2^m matrix H[d][g] = chi_d(g), the m-th tensor power of [[1,1],[1,-1]]."""
    n = 1 << m
    return [[character(d, g) for g in range(n)] for d in range(n)]


def matmul_t(H, m):
    """H H^T."""
    n = 1 << m
    return [[sum(H[a][k] * H[b][k] for k in range(n)) for b in range(n)] for a in range(n)]


@theorem
def character_matrices_are_orthogonal_up_to_2_to_the_m():
    """H_m H_m^T = 2^m I for m = 1..4: the characters are orthonormal up to the group order.

    This is the finite identity that the independence proof (section 3) inverts. It is
    checked exactly, for every pair (d, e), for m up to 4 (F1 needs only m <= 3).
    """
    for m in range(1, 5):
        n = 1 << m
        P = matmul_t(hadamard(m), m)
        for a in range(n):
            for b in range(n):
                want = (1 << m) if a == b else 0
                if P[a][b] != want:
                    return False
    return True


@theorem
def character_matrix_is_invertible():
    """det H_m = +- 2^{m 2^{m-1}} != 0, so the transform c -> (sum_d c_d chi_d(g))_g is
    invertible. Checked by the integer determinant (fraction-free Gaussian elimination)."""
    for m in range(0, 5):
        n = 1 << m
        H = [[Q(x) for x in row] for row in hadamard(m)]
        det = Q(1)
        for col in range(n):
            piv = next((r for r in range(col, n) if H[r][col] != 0), None)
            if piv is None:
                return False
            if piv != col:
                H[col], H[piv] = H[piv], H[col]
                det = -det
            det *= H[col][col]
            inv = 1 / H[col][col]
            for r in range(col + 1, n):
                f = H[r][col] * inv
                for c in range(col, n):
                    H[r][c] -= f * H[col][c]
        if det == 0:
            return False
        # |det| = 2^{m 2^{m-1}}
        want = (1 << (m * (1 << (m - 1)))) if m >= 1 else 1
        if abs(det) != want:
            return False
    return True


# ---------------------------------------------------------------- 2. square classes


def squarefree_part_int(n):
    s, p = 1, 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e % 2 == 1:
            s *= p
        p += 1
    return s * n


def square_class(q):
    """For a positive rational q = num/den, the squarefree integer s with q/s a rational square."""
    n, d = q.numerator, q.denominator
    return squarefree_part_int(n * d)


@theorem
def rank_three_monomials_are_the_squarefree_divisors():
    """For the three pair distances with independent square classes s12, s13, s23, the eight
    monomials 1, r12, r13, r23, r12r13, r12r23, r13r23, r12r13r23 have the eight distinct
    squarefree classes 1, s12, s13, s23, s12*s13, s12*s23, s13*s23, s12*s13*s23 (times square
    factors), i.e. D = <s12,s13,s23> has order 8. Checked on the rank-three example 2,3,5."""
    s = [Q(2), Q(3), Q(5)]
    # group product d * e = d e / gcd(d,e)^2 on squarefree reps
    from math import gcd

    def mul(d, e):
        g = gcd(d, e)
        return (d // g) * (e // g)

    base = [square_class(x) for x in s]
    D = {1}
    for b in base:
        D |= {mul(d, b) for d in list(D)}
    return {1, 2, 3, 5, 6, 10, 15, 30} == D


@theorem
def rank_two_monomials_collapse():
    """If s12 = s13 (example r12^2 = 2, r13^2 = 8), the eight monomials are dependent: the
    class group has order 4, not 8. So the 'eight monomials are a basis' claim is false for
    rank < 3 (a3 section 1)."""
    from math import gcd

    def mul(d, e):
        g = gcd(d, e)
        return (d // g) * (e // g)

    base = [square_class(Q(2)), square_class(Q(8)), square_class(Q(18))]  # 2, 2, 2
    D = {1}
    for b in base:
        D |= {mul(d, b) for d in list(D)}
    return {1, 2} == D and len(D) == 2


# ---------------------------------------------------------------- 3. exact merge / zero / sign


def merge(terms):
    """terms: list of (a, num, den) meaning a * sqrt(num/den). Returns {s: coefficient}."""
    out = {}
    for a, num, den in terms:
        s = square_class(Q(num, den))
        # q = s * m^2 with m = isqrt(num*den / s) / den
        k = isqrt((num * den) // s)
        m = Q(k, den)
        out[s] = out.get(s, 0) + Q(a) * m
    return {s: c for s, c in out.items() if c != 0}


def is_zero(terms):
    return not merge(terms)


def radical_sign(terms, max_b=200):
    """Sign of sum a_i sqrt(x_i) by the a2 stopping rule, with the section 2 bit bound.

    Returns (sign, b_used). Halts for every input with a nonzero value: after the merge the
    representatives are pairwise not in rational square ratio, so by independence the value is
    nonzero, and the bracket width D = sum|a| is beaten at b = O(2^k B).
    """
    m = merge(terms)
    if not m:
        return 0, 0
    items = sorted(m.items())
    D = sum(abs(c) for _, c in items)
    b = 0
    while b <= max_b:
        S = 0
        for s, c in items:
            # isqrt(floor(s * 4^b))
            S += c * isqrt(s << (2 * b))
        if abs(S) > D:
            return (1 if S > 0 else -1), b
        b += 1
    raise RuntimeError("bound exceeded")  # never reached for the inputs below


@theorem
def merge_and_zero_test_cases():
    """sqrt 8 - 2 sqrt 2 = 0; sqrt(1/2) - (1/2) sqrt 2 = 0; sqrt 2 + sqrt 8 - 3 sqrt 2 = 0."""
    return (
        is_zero([(1, 8, 1), (-2, 2, 1)])
        and is_zero([(1, 1, 2), (Q(-1, 2), 2, 1)])
        and is_zero([(1, 2, 1), (1, 8, 1), (-3, 2, 1)])
        and not is_zero([(1, 2, 1), (1, 3, 1), (-1, 5, 1)])
    )


@theorem
def sign_halts_with_a_bound_on_cases():
    """The stopping rule returns the true sign and a finite b for a spread of inputs, including
    the close calls 99 sqrt 2 vs 140 (b small) and 70 sqrt 2 vs 99."""
    cases = [
        ([(3, 1, 1), (1, 5, 1), (-5, 1, 1)], 1),  # sqrt 5 - 2 > 0
        ([(3, 2, 1), (2, 3, 1), (-1, 30, 1)], 1),  # 3sqrt2+2sqrt3-sqrt30 > 0
        ([(99, 2, 1), (-140, 1, 1)], 1),  # 99 sqrt2 - 140 > 0
        ([(70, 2, 1), (-99, 1, 1)], -1),  # 70 sqrt2 - 99 < 0
        ([(-3, 2, 1), (-2, 3, 1), (1, 30, 1)], -1),
    ]
    for terms, want in cases:
        got, _ = radical_sign(terms)
        if got != want:
            return False
    return True


@theorem
def independent_case_terminates():
    """sqrt(2) + sqrt(3) + sqrt(5) + sqrt(7) + sqrt(11) > 3 (all positive): the rule fires."""
    terms = [(1, p, 1) for p in (2, 3, 5, 7, 11)] + [(-3, 1, 1)]
    got, b = radical_sign(terms)
    return got == 1 and b <= 8


# ---------------------------------------------------------------- 4. Kepler eps >= 0 branch


def eps_sign_no_squaring(uu, s, K):
    """eps = uu/2 - K/sqrt(s) with uu = |u|^2 >= 0, s = r^2 > 0, K > 0.

    eps >= 0 iff uu * r >= 2K iff (uu)^2 * s >= 4 K^2 (both sides >= 0; r > 0).
    Returns -1, 0, +1 exactly, no radicals.
    """
    lhs = Q(uu) * Q(uu) * Q(s)
    rhs = 4 * Q(K) * Q(K)
    return (lhs > rhs) - (lhs < rhs)


@theorem
def eps_sign_no_squaring_matches_radical_sign():
    """The rational no-squaring eps test agrees with the radical_sign test of uu/2 - K/sqrt(s)."""
    rng = random.Random(3)
    for _ in range(400):
        uu = Q(rng.randint(0, 40), rng.randint(1, 5))
        s = Q(rng.randint(1, 30))
        K = Q(rng.randint(1, 9), rng.randint(1, 4))
        fast = eps_sign_no_squaring(uu, s, K)
        # radical_sign of uu/2 - K sqrt(s)/s
        exact_sign, _ = radical_sign([(uu / 2, 1, 1), (-K / s, s, 1)])
        if fast != exact_sign:
            return False
    return True


@theorem
def eps_zero_and_branches_are_exact():
    """eps = 0 exactly at uu^2 s = 4K^2 (e.g. uu = 2, s = 4, K = 2); eps > 0 above, < 0 below."""
    zero = eps_sign_no_squaring(2, 4, 2) == 0
    pos = eps_sign_no_squaring(2, 9, 2) > 0
    neg = eps_sign_no_squaring(2, 1, 2) < 0
    return zero and pos and neg


# ---------------------------------------------------------------- 5. v* computable real (structure)


def vstar_bracket(centre, halfwidth, n):
    """A rational bracket [centre - halfwidth, centre + halfwidth] refined to width halfwidth/2^n.

    For n >= 1 the width is halfwidth / 2^n. This is the shape of the H16 trisection bracket;
    the real content (that trisection produces such brackets for v*) is the named sorry below.
    """
    w = Q(halfwidth, 1 << n)
    return Q(centre) - w, Q(centre) + w


@theorem
def vstar_brackets_nest_and_are_sound():
    """The bracket sequence is nested (width -> 0) and every bracket contains its centre: the
    soundness shape of a computable-real representation. rdot >= v* is certified when
    rdot > hi_n; rdot <= v* when rdot < lo_n; equality is never a finite test."""
    lo0, hi0 = vstar_bracket(Q(3, 2), Q(1), 1)  # width 1/2
    lo1, hi1 = vstar_bracket(Q(3, 2), Q(1), 2)  # width 1/4
    nested = lo0 <= lo1 <= hi1 <= hi0 and hi1 - lo1 < hi0 - lo0
    # a certified strict comparison: rdot = 2 > 7/4 (29/16 = 1.8125) is above any bracket
    above = Q(2) > hi1
    # 1.4 < lo1 = 1.25? no; pick a value below
    below = Q(1) < lo1
    return nested and above and below


# ------------------------------------------------------- 6. CAD projection degree recurrence


def proj_degree(d, steps):
    """Bound on the degree in the remaining variables of the projection after `steps` blocks.

    One elimination step forms resultants/discriminants of polynomials of degree d: a resultant
    has degree <= d^2 and a discriminant degree <= 2 d^2 - 1 < 2 d^2, so deg_{j+1} <= 2 deg_j^2.
    """
    for _ in range(steps):
        d = 2 * d * d
    return d


@theorem
def projection_degree_recurrence_doubles_the_exponent():
    """proj_degree(d, steps) = 2^{2^steps - 1} d^{2^steps}: the output-degree bound of section 6.
    Checked on small instances against the closed form."""
    for d0 in (1, 2, 3):
        for steps in range(0, 4):
            got = proj_degree(d0, steps)
            want = (1 << ((1 << steps) - 1)) * d0 ** (1 << steps)
            if got != want:
                return False
    return True


# ---------------------------------------------------------------- named sorries (hand joins)


@theorem
def multiquadratic_independence_general():
    """distinct squarefree s_1..s_n have Q-independent sqrt(s_i), for every n, by the character
    orthogonality induction (b4-x-integration-exact-algebra.md section 3)."""
    return sorry(
        "section 3: characters chi_d(g) are orthonormal up to 2^m (checked here for m<=4); "
        "the induction over m and the flip to sqrt-independence is the hand proof"
    )


@theorem
def tower_induction_general():
    """a4 section 4: Tower.sign terminates and returns the true sign at every level, by
    induction on the level (hand proof; the table is machine-checked in a4 / r2-g10)."""
    return sorry("section 3: induction over the tower levels; hand proof, not machine-checkable")


@theorem
def v_star_is_a_computable_real():
    """v*(d) is the limit of the H16 trisection, hence a computable real; the brackets are sound
    (section 5). Equality Rdot = v* is not decided by any finite interval test."""
    return sorry(
        "section 5: H16 two-outcome flow produces the brackets; computability and soundness of "
        "the strict comparisons are the hand proof, equality is undecidable (Z_Q is Sigma^0_2)"
    )


@theorem
def effective_cad_qe_general():
    """Every polynomial formula over Q has an effective QE with the complexity and output-degree
    bounds of section 6 (Collins/BPR, quoted not read)."""
    return sorry(
        "section 6: Collins CAD / Basu-Pollack-Roy; the one-quantifier case is proved, the "
        "multi-block case is quoted"
    )


# Prints:
#
#     character-matrix check (m<=4): True
#     independent-case sign and b: (1, 1)
#
@main
def show_spine():
    ok = all(
        all(
            matmul_t(hadamard(m), m)[a][b] == ((1 << m) if a == b else 0)
            for a in range(1 << m)
            for b in range(1 << m)
        )
        for m in range(1, 5)
    )
    print("character-matrix check (m<=4):", ok)
    terms = [(1, p, 1) for p in (2, 3, 5, 7, 11)] + [(-3, 1, 1)]
    print("independent-case sign and b:", radical_sign(terms))
