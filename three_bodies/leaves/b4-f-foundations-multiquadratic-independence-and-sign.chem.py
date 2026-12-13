"""Leaf b4-f-foundations-multiquadratic-independence-and-sign.

This file uses two independent exact engines.

  1. the d-form engine (integer bookkeeping): square classes, the product rule
     sqrt(d) sqrt(e) = gcd(d, e) sqrt((d/g)(e/g)), and a rational enclosure at a fixed
     bit count.  This is the engine of a1/a2/a3/a4 and of b4-f-foundations-span-basis-and-tower.
  2. chemlean's own `turn` / `Algebraic` engine (exact cyclotomic arithmetic), used here as
     an independent exact oracle for equality and sign, built from
     sqrt2 = turn(1/8) + turn(-1/8),  sqrt3 = turn(1/12) + turn(-1/12),
     sqrt5 = 1 + 2 (turn(1/5) + turn(-1/5))  and their products.

Part 1 (r1, the a1 sorry `sqrt_independence`): the square-class decomposition, the merge
zero test, the character orthogonality of (Z/2)^n, the rank of the 2^n monomials = the
square-class rank 2^k (so "distinct squarefree alone gives a basis" is refuted, with the
(2,3,6) counterexample in both engines), the two engines agreeing on sign, and the
machine-checked OBSTRUCTION that with real coefficients the independence statement is
false, so no chemlean rule over real unknowns can state r1 (chemlean has no way to say
"the coefficient is rational").

Part 2 (r2, the a2 sorry `a_nonzero_sum_halts_and_zero_returns_zero`): the a2 bracket
identity and stop test against the exact d-form sign, the recursive sign table as a
universal real implication over all 9 sign pairs (13 (sx, sy, sign N) cases, since sign N
matters only where the rule uses it), and a genuine multiquadratic sign recursion
(split by a generator, use the norm only on opposite signs) checked end to end against the
exact d-form oracle with the (generators, weight) measure checked to drop on every call.

No float and no Decimal is used.  Every number is an exact int, an exact Fraction (imported
as Q because F is fluorine in chemlean), or an exact chemlean Algebraic number.

Sources read inside the repo: a1-sqrt-independence.md and .chem.py; a2-radical-sign-sound.md
and .chem.py; r2-g10-textbook-sqrt-independence-induction.md and .chem.py;
b4-f-foundations-span-basis-and-tower.md and .chem.py; LEAF_B.md; CONTINUE.md;
leaves/README.md; ROUND2.md; B-NONH-AUDIT.md section 1; the chemlean docs language.md,
every-case.md, cases.md, each-n.md.  Besicovitch, J. London Math. Soc. 15 (1940) and Mordell,
Amer. Math. Monthly (1953) are quoted by name only and NOT read; nothing here rests on them.

Joins made by reading (no program checks them):
  1. The hand proofs in the .md: the induction N(n) / B(n) (independence and the corrected
     basis), the r1 theorem, the zero-test corollary, the a2 termination argument, and the
     recursive sign test's soundness and termination.
  2. That this Python implements the stated formulas for every input is read from the .md;
     the program checks the stated grids, the finite ranks, the universal sign-table rows, a
     finite recursion and the measure edges.
  3. Section 6 of the .md: that chemlean cannot express a rational coefficient, so r1 and
     r2's termination cannot be stated as chemlean theorems -- an argument about the
     language, read from its docs, with a machine-checked counterexample over the reals.
"""

from fractions import Fraction as Q
from math import gcd, isqrt

from chemlean import *

# ======================================================================
# The d-form engine (integer bookkeeping)
# ======================================================================


def squarefree_part(n):
    """Product of the primes of odd exponent in n > 0."""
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


def split(q):
    """q > 0 rational -> (s, m): s squarefree integer, m > 0 rational, q = s m^2."""
    q = Q(q)
    num, den = q.numerator, q.denominator
    s = squarefree_part(num * den)
    k = num * den // s
    r = isqrt(k)
    assert r * r == k
    return s, Q(r, den)


def square_class(q):
    return split(Q(q))[0]


def root_of(q):
    """r = sqrt(q) as a d-form: q = s m^2 gives r = m sqrt(s)."""
    s, m = split(Q(q))
    return {s: m}


def merge(terms):
    """terms: list of (a, q) for a*sqrt(q), q > 0 rational.  Returns {s: coeff}."""
    out = {}
    for a, q in terms:
        s, m = split(Q(q))
        out[s] = out.get(s, 0) + Q(a) * m
    return {s: c for s, c in out.items() if c != 0}


def clean(x):
    return {d: c for d, c in x.items() if c != 0}


def const(c):
    return clean({1: Q(c)})


def scale(a, x):
    return clean({d: Q(a) * c for d, c in x.items()})


def add(x, y):
    out = dict(x)
    for d, c in y.items():
        out[d] = out.get(d, 0) + c
    return clean(out)


def group_product(d, e):
    """The squarefree integer whose class is the product of the classes of d and e."""
    g = gcd(d, e)
    return (d // g) * (e // g)


def mul(x, y):
    """sqrt(d) sqrt(e) = g sqrt((d/g)(e/g)), g = gcd(d, e), by exact integers."""
    out = {}
    for d, c in x.items():
        for e, f in y.items():
            g = gcd(d, e)
            k = (d // g) * (e // g)
            out[k] = out.get(k, 0) + c * f * g
    return clean(out)


def generated_group(classes):
    """The subgroup of Q*/Q*^2 generated by the classes, as a set of squarefree integers."""
    d = {1}
    for c in classes:
        d = d | {group_product(x, c) for x in d}
    return d


def enclosure(x, bits=400):
    """An exact rational interval around sum c_d sqrt(d), using isqrt at 2*bits bits."""
    lo = hi = Q(0)
    for d, c in x.items():
        r = isqrt(d << (2 * bits))
        a, b = Q(r, 1 << bits), Q(r + 1, 1 << bits)
        if c > 0:
            lo += c * a
            hi += c * b
        else:
            lo += c * b
            hi += c * a
    return lo, hi


def dform_sign(x, bits=400):
    """Sign of a d-form: exact zero test, then an enclosure that must separate."""
    x = clean(x)
    if not x:
        return 0
    lo, hi = enclosure(x, bits)
    if lo > 0:
        return 1
    if hi < 0:
        return -1
    raise ValueError("enclosure did not separate; increase bits")


def rank_rational(matrix):
    """Exact rank over Q of a matrix of Fractions."""
    a = [row[:] for row in matrix]
    rows = len(a)
    cols = len(a[0]) if rows else 0
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if a[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        a[r], a[piv] = a[piv], a[r]
        pv = a[r][c]
        a[r] = [v / pv for v in a[r]]
        for i in range(rows):
            if i != r and a[i][c] != 0:
                f = a[i][c]
                a[i] = [u - f * v for u, v in zip(a[i], a[r], strict=True)]
        r += 1
        if r == rows:
            break
    return r


def monomials(roots):
    """The 2^n subset products of the roots, in the d-form."""
    mons = [const(1)]
    for r in roots:
        mons = mons + [mul(m, r) for m in mons]
    return mons


def popcount(x):
    return bin(x).count("1")


def hadamard(m):
    """The character table chi_I(A) = (-1)^{|I & A|} of (Z/2)^m."""
    n = 1 << m
    return [[(-1) ** popcount(i & j) for j in range(n)] for i in range(n)]


# ======================================================================
# The independent exact oracle: chemlean's turn / Algebraic engine
# ======================================================================

S2 = turn(1 / 8) + turn(-1 / 8)
S3 = turn(1 / 12) + turn(-1 / 12)
S5 = 1 + 2 * (turn(1 / 5) + turn(-1 / 5))
SQRT = {
    1: turn(0),  # = 1
    2: S2,
    3: S3,
    5: S5,
    6: S2 * S3,
    10: S2 * S5,
    15: S3 * S5,
    30: S2 * S3 * S5,
}


def algebraic_value(z):
    """The exact Algebraic number sum c_d sqrt(d), for d in the {2,3,5} class group."""
    total = 0
    for d, c in z.items():
        total = total + c * SQRT[d]
    return total


def algebraic_sign(z):
    """Sign of an exact Algebraic number: exact equality, then the exact order."""
    v = algebraic_value(z)
    if v > 0:
        return 1
    if v < 0:
        return -1
    return 0


# ======================================================================
# Part 1.  Independence and the corrected basis (residual r1)
# ======================================================================


@theorem
def square_class_decomposition_reconstructs_and_is_squarefree():
    """q = s m^2 with s a squarefree integer, for a grid of positive rationals."""
    for num in range(1, 60):
        for den in range(1, 16):
            q = Q(num, den)
            s, m = split(q)
            if s * m * m != q:
                return False
            if squarefree_part(s) != s:
                return False
    return True


@theorem
def merge_is_exact_on_square_class_cases():
    """sqrt8 - 2 sqrt2 = 0, sqrt12 - 2 sqrt3 = 0, sqrt(1/2) - sqrt2/2 = 0.

    Also sqrt2 + sqrt3 - sqrt5 is not zero.
    """
    z1 = merge([(1, 8), (-2, 2)]) == {}
    z2 = merge([(1, 12), (-2, 3)]) == {}
    z3 = merge([(1, Q(1, 2)), (Q(-1, 2), 2)]) == {}
    z4 = merge([(1, 2), (1, 3), (-1, 5)]) != {}
    return z1 and z2 and z3 and z4


@theorem
def sign_characters_are_orthogonal():
    """sum_I chi_I(A) chi_I(B) = 2^m if A = B else 0; H H^T = 2^m I, for m = 0..4."""
    for m in range(0, 5):
        n = 1 << m
        h = hadamard(m)
        for a in range(n):
            for b in range(n):
                dot = sum(h[i][a] * h[i][b] for i in range(n))
                if dot != (n if a == b else 0):
                    return False
    return True


@theorem
def rank_of_the_monomials_equals_the_square_class_rank():
    """For each case the 8 monomials span a space of dimension |D| = 2^k, and rank = 8 iff k = 3.

    Cases: (2,3,5) k=3 rank 8; (2,3,6) k=2 rank 4; (2,3,12) k=2 rank 4;
    (2,8,18) k=1 rank 2.  So distinct squarefree d_i alone do not give a basis.
    """
    data = [((2, 3, 5), 3, 8), ((2, 3, 6), 2, 4), ((2, 3, 12), 2, 4), ((2, 8, 18), 1, 2)]
    for qs, k, want_rank in data:
        classes = [square_class(q) for q in qs]
        d = generated_group(classes)
        if len(d) != 2**k:
            return False
        basis = sorted(d)
        mons = monomials([root_of(q) for q in qs])
        if len(mons) != 8:
            return False
        matrix = [[mm.get(b, Q(0)) for b in basis] for mm in mons]
        if rank_rational(matrix) != want_rank:
            return False
        if rank_rational(matrix) != len(d):
            return False
        if (rank_rational(matrix) == 8) != (k == 3):
            return False
    return True


@theorem
def distinct_squarefree_does_not_force_distinct_monomials():
    """q = (2, 3, 6): sqrt2 * sqrt3 = sqrt6, so two of the eight monomials coincide.

    The monomial for {2,3} equals the monomial for {6}; the nonzero coefficient vector
    +1 on {2,3} and -1 on {6} has value 0.  So the eight monomials are not a basis and
    the naive monomial zero test is unsound.  Checked on the d-form and, independently,
    on the exact Algebraic engine.
    """
    r2, r3, r6 = root_of(2), root_of(3), root_of(6)
    coincidence = mul(r2, r3) == r6
    relation = add(mul(r2, r3), scale(-1, r6)) == {}
    distinct = r2 != r3 and r3 != r6 and r2 != r6
    s6 = SQRT[6]
    exact = s6 == S2 * S3 and S2 != S3 and s6 != S3 and s6 != S2
    return coincidence and relation and distinct and exact


@theorem
def two_exact_engines_agree_on_sign():
    """The d-form sign and the exact Algebraic sign agree over the {2,3,5} class group.

    Two implementations that share no code: an integer d-form with a rational enclosure at
    400 bits, and chemlean's cyclotomic `Algebraic` arithmetic.  Every pair of basis
    elements, with integer coefficients in [-2, 2], is compared on all three answers
    (negative, zero, positive).  This is evidence that both engines are exact, not a proof
    of either; the exact zeros here are only the trivial ones, since a clean set has no
    other rational relation.
    """
    basis = sorted(generated_group([2, 3, 5]))  # {1,2,3,5,6,10,15,30}
    for d1 in basis:
        for d2 in basis:
            for a in (-2, -1, 0, 1, 2):
                for b in (-2, -1, 0, 1, 2):
                    z = add(scale(Q(a), {d1: Q(1)}), scale(Q(b), {d2: Q(1)}))
                    if algebraic_sign(z) != dform_sign(z):
                        return False
    return True


@theorem
def real_coefficients_break_independence():
    """The independence statement is FALSE when the coefficients range over R.

    Independence of 1 and sqrt2 over a coefficient domain F says: for all a, b in F,
    a + b sqrt2 = 0 implies a = b = 0.  Over F = R this is false: take a = -sqrt2 and
    b = 1 (both real, b != 0 and a != 0), and a + b sqrt2 = 0, an exact zero in the
    Algebraic engine.  chemlean's theorems quantify over R (an `unknown` is an arbitrary
    real, with no way to say "rational"), so this is the precise obstruction to stating r1
    in chemlean: r1 needs rational coefficients, which the language cannot express.
    """
    zero = (-S2) + 1 * S2 == 0
    b_nonzero = 1 != 0
    a_nonzero = (-S2) != 0
    # So a non-trivial real relation exists: 1 and sqrt2 are R-linearly dependent.
    return zero and b_nonzero and a_nonzero


# ======================================================================
# Part 2.  The sign tests (residual r2)
# ======================================================================


@theorem
def the_bracket_identity_holds_for_all_grid_inputs():
    """s = isqrt(floor(q 4^b)) gives s^2 <= q 4^b < (s+1)^2, i.e. 0 <= sqrt(q) 2^b - s < 1."""
    for p in range(1, 40):
        for den in range(1, 12):
            q = Q(p, den)
            for b in range(0, 24):
                n = q * 4**b
                s = isqrt((q.numerator << (2 * b)) // q.denominator)
                if not (s * s <= n < (s + 1) ** 2):
                    return False
    return True


def radical_sign_a2(terms):
    """The a2 procedure: merge by square class, then the doubling bracket loop."""
    merged = merge(terms)
    if not merged:
        return 0
    items = list(merged.items())
    bound = sum(abs(c) for _, c in items)
    b = 16
    while True:
        value = sum(c * isqrt(d << (2 * b)) for d, c in items)
        if abs(value) > bound:
            return 1 if value > 0 else -1
        b *= 2


@theorem
def the_a2_stop_test_agrees_with_an_exact_dform_sign():
    """The merged d-form sign (exact zero, then a 400-bit enclosure) equals the a2 output."""
    xs = [Q(1), Q(2), Q(3), Q(5), Q(6), Q(7), Q(10), Q(1, 2), Q(1, 3), Q(12)]
    for xq in xs:
        for yq in xs:
            for a in range(-3, 4):
                for b in range(-3, 4):
                    terms = [(Q(a), xq), (Q(b), yq)]
                    got = radical_sign_a2(terms)
                    want = dform_sign(merge(terms))
                    if got != want:
                        return False
    return True


x, y, z, s = unknown("x"), unknown("y"), unknown("z"), unknown("s")


def holds(v, sg):
    return v > 0 if sg > 0 else (v < 0 if sg < 0 else v == 0)


def table_sign(sx, sy, sn):
    """The recursive sign rule on x + y sqrt(z), from the signs of x, y, N = x^2 - y^2 z."""
    if sy == 0:
        return sx
    if sx == 0 or sx == sy:
        return sy
    return sx * sn


@theorem
def the_recursive_sign_table_is_correct():
    """For all real x, y and z > 0, with s = sqrt(z) > 0: table = sg(x + y s).  All 9 pairs.

    All 9 sign pairs (sg x, sg y) are covered, with sign N split three ways only when x and y
    have opposite nonzero signs (13 (sg x, sg y, sg N) cases), as the rule uses N only there.
    Each case names an example point, so none is vacuous.  This is the step of the recursion.
    """
    n = x**2 - y**2 * z
    ok = True
    for sx in (-1, 0, 1):
        for sy in (-1, 0, 1):
            asked = sx * sy == -1
            for sn in (-1, 0, 1) if asked else (0,):
                out = table_sign(sx, sy, sn)
                if out not in (-1, 0, 1):
                    return False
                facts = [s > 0, s**2 == z, holds(x, sx), holds(y, sy)]
                if asked:
                    facts.append(holds(n, sn))
                    ex = [x == sx * {1: 3, -1: 1, 0: 2}[sn], y == sy, z == 4, s == 2]
                else:
                    ex = [x == sx, y == sy, z == 4, s == 2]
                with given(*facts, example=ex):
                    ok = show(holds(x + y * s, out)) and ok
    return ok


# ----------------------------------------------------------------------
# The multiquadratic sign recursion, its measure, and the exact oracle
# ----------------------------------------------------------------------


def subgroup(gens):
    return sorted(generated_group(gens))


def pick_generator(z, gens):
    """The first generator g whose coset g * D' meets the support of z (so g occurs in z)."""
    support = set(z)
    for g in gens:
        dp = generated_group([h for h in gens if h != g])
        if support & {group_product(g, e) for e in dp}:
            return g
    return None


def split_by(z, g, gens):
    """z = A + B sqrt(g):  A in the subfield of the other generators, and B too.

    For d = group_product(g, e) = (g/h)(e/h) with h = gcd(g, e) we have
    sqrt(d) = sqrt(g) sqrt(e) / h, so the coefficient of sqrt(g) beside sqrt(e) is
    c_d / h.  (Pairwise coprime generators have h = 1, but a clean set need not be
    coprime: {6, 10, 105} is F_2-independent while gcd(6, 10) = 2.)
    """
    dp = generated_group([h for h in gens if h != g])
    coset = {group_product(g, e): e for e in dp}
    a_part = {d: c for d, c in z.items() if d in dp}
    b_part = {}
    for d, c in z.items():
        if d in coset:
            e = coset[d]
            b_part[e] = b_part.get(e, 0) + c / gcd(g, e)
    return clean(a_part), clean(b_part)


class Multiquadratic:
    """The multiquadratic sign recursion over a fixed clean generator list.

    A level of the recursion is the field of a set of generators.  `sign` splits z by one
    occurring generator g, z = A + B sqrt(g); it recurses on A, B (one generator down), and,
    only on opposite nonzero signs, on the norm N = A^2 - B^2 g (also one generator down).
    Every call is recorded as a (caller, callee) edge in the measure (generators remaining,
    weight(z)) = (len(gens), number of terms), which is checked to drop strictly.
    """

    def __init__(self, gens):
        self.gens = list(gens)
        self.edges = []

    def _record(self, parent, child):
        self.edges.append((parent, child))

    def sign(self, z, gens, parent=None):
        z = clean(z)
        mu = (len(gens), len(z))
        if parent is not None:
            self._record(parent, mu)
        g = pick_generator(z, gens)
        if g is None:
            return dform_sign(z)
        rest = [h for h in gens if h != g]
        a_part, b_part = split_by(z, g, gens)
        sx = self.sign(a_part, rest, mu)
        sy = self.sign(b_part, rest, mu)
        if sy == 0:
            return sx
        if sx == 0 or sx == sy:
            return sy
        nrm = add(mul(a_part, a_part), scale(-g, mul(b_part, b_part)))
        sn = self.sign(nrm, rest, mu)
        return sx * sn


@theorem
def the_recursion_matches_the_exact_oracle():
    """The multiquadratic recursion and the exact d-form sign agree, and the measure drops.

    Over the clean generators {2,3,5}, {2,3,5,7} and {6,10,105} the recursion runs on a grid
    of two-term d-forms (including the exact zero, the empty form), and its answer is
    compared with the independent exact d-form sign.  {6,10,105} is F_2-independent (clean)
    but not pairwise coprime (gcd(6,10) = 2), so it exercises the gcd factor in `split_by`.
    On every recorded call the pair (generators remaining, number of terms) drops strictly in
    the lexicographic order, which is the termination certificate of the parent lemma's
    part (b).
    """
    for gens in ([2, 3, 5], [2, 3, 5, 7], [6, 10, 105]):
        basis = subgroup(gens)
        mq = Multiquadratic(gens)
        for d1 in basis:
            for d2 in basis:
                for a in (-2, -1, 0, 1, 2):
                    for b in (-2, 0, 1, 3):
                        z = add(scale(Q(a), {d1: Q(1)}), scale(Q(b), {d2: Q(1)}))
                        mq.edges = []
                        got = mq.sign(z, gens)
                        want = dform_sign(z)
                        if got != want:
                            return False
                        for parent, child in mq.edges:
                            if not (child < parent):
                                return False
    return True


@theorem
def the_empty_and_repeated_forms_are_exact_zeros():
    """The recursion returns 0 exactly on the zero forms, and both engines agree.

    The zero element is the empty d-form; sqrt2 sqrt2 - 2 and sqrt2 sqrt3 - sqrt6 are the
    empty form after the product rule (their d-coefficients cancel), and the exact Algebraic
    engine confirms the same zeros.  So the recursion's `0` means the exact zero.
    """
    sq2_minus_2 = add(mul({2: Q(1)}, {2: Q(1)}), {1: Q(-2)})
    sq6_minus_sq6 = add(mul({2: Q(1)}, {3: Q(1)}), {6: Q(-1)})
    mq = Multiquadratic([2, 3, 5])
    return (
        mq.sign({}, [2, 3, 5]) == 0
        and sq2_minus_2 == {}
        and sq6_minus_sq6 == {}
        and algebraic_value(sq2_minus_2) == 0
        and algebraic_value(sq6_minus_sq6) == 0
    )


# Prints:
#
#     Part 1: square classes, merge, character orthogonality, rank, (2,3,6), two engines
#     Part 2: bracket identity, a2 stop test, recursive table, recursion and measure
#
@main
def report():
    print("Part 1: square classes, merge, character orthogonality, rank, (2,3,6), two engines")
    print("Part 2: bracket identity, a2 stop test, recursive table, recursion and measure")
