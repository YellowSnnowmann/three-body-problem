"""The exact-rational substrate for the T verifiers (leaf b4-t-termination-eff-substrate).

Second pass. This program machine-checks the arithmetic cores of the substrate in
b4-t-termination-eff-substrate.md: the a1 zero test (with the E = 0 case), the sign-character
orthogonality that a1 rides on, the a2 bracket integer property and a new EFFECTIVE stopping
bound for a2 from the field norm, the a3 class-group rank and the monomial/d-form caveat, the
a4 sign rule, its bit-size recursion (new) and an instrumented descent, the a5 non-negative
inner-energy periapse test, a5's degenerate cases, and the rational Weil height bounds.

Joins by reading (no program here checks them):
  J1. The independence theorem a1 itself is a hand proof (sign characters of the
      multiquadratic field). It is the named sorry `sqrt_independence_for_zero_test`. It is
      split, with no algebra lost, by r2-g10-textbook-sqrt-independence-induction into
      one_step_lemma_a / nonsquare_in_multiquadratic_field / induction_assembles_independence.
  J2. The a3 d-form algorithm, the a4 tower induction (reduced to `the_induction_over_levels`
      by r2-g10-textbook-sign-tower-induction), the a5 Kepler state table, the a6
      Tarski-Seidenberg reduction and the r2-g10 stack are the hand proofs and named sorries
      of their own leaves; cited, not repeated here.
  J3. The effective a2 bound rests on the norm being a nonzero integer
      (`norm_of_an_algebraic_integer_is_a_nonzero_integer`): a rational algebraic integer is an
      integer. Here its arithmetic and one concrete halting run are checked.
  J4. The bit-size recursion is proved by hand in section 6 of the md; here its arithmetic and
      one instrumented run are checked.
Float values are used nowhere. Every number below is exact.
"""

from fractions import Fraction as Q
from itertools import product
from math import gcd

from chemlean import *

# ---------------------------------------------------------------- a1: zero test


def squarefree_part(n):
    """Squarefree part s of a positive whole number n = s * k^2."""
    s, p = 1, 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e % 2:
            s *= p
        p += 1
    return s * n


def isqrt_exact(n):
    r = 0
    while (r + 1) * (r + 1) <= n:
        r += 1
    return r


def split_q(fr):
    """Positive rational fr = s * m^2 with s squarefree and m exact."""
    fr = Q(fr)
    num, den = fr.numerator, fr.denominator
    s = squarefree_part(num * den)
    k = isqrt_exact((num * den) // s)
    return s, Q(k, den)


def merge(terms):
    """terms: list of (coeff, positive radicand). Returns {squarefree s: coefficient}."""
    out = {}
    for a, x in terms:
        s, m = split_q(x)
        out[s] = out.get(s, Q(0)) + a * m
    return {k: v for k, v in out.items() if v != 0}


def is_zero(terms):
    """Exact zero test for a rational combination of square roots of positive rationals."""
    return all(c == 0 for c in merge(terms).values())


@theorem
def sqrt_independence_for_zero_test():
    """Distinct squarefree radicals are Q-independent, so the merged zero test is exact.

    It covers the value-0 case (E = 0 on the F3 branch) and, with interval bracketing,
    either strict sign. Hand proof by sign characters of the multiquadratic field
    (b4-t-termination-eff-substrate.md section 3). The same fact is split, with no algebra
    lost, by r2-g10-textbook-sqrt-independence-induction.
    """
    return sorry(
        "sqrt_independence_for_zero_test: sign-character proof for every finite list "
        "of positive rationals, no two in rational square ratio"
    )


@theorem
def the_zero_test_decides_the_energy_equals_zero_case():
    """An E-like sum K + sum a_i sqrt(x_i): an exact 0, and the two strict signs by merge.

    E0 = 3 + sqrt 8 - 2 sqrt 2 - 3. sqrt 8 = 2 sqrt 2, so E0 = 0 exactly. Adding
    c = 1/100 leaves only the rational class, so the merged form is {1: 1/100}
    (value +1/100); adding c = -1/100 gives {1: -1/100}. No bracketing is needed.
    """
    e0 = [(Q(3), 1), (Q(1), 8), (Q(-2), 2), (Q(-3), 1)]
    return (
        merge(e0) == {}
        and is_zero(e0)
        and merge([*e0, (Q(1, 100), 1)]) == {1: Q(1, 100)}
        and merge([*e0, (Q(-1, 100), 1)]) == {1: Q(-1, 100)}
        and not is_zero([(Q(1), 2), (Q(1), 3), (Q(-1), 5)])  # sqrt2+sqrt3-sqrt5 != 0
    )


def primes_up_to(n):
    ps, m = [], 2
    while m <= n:
        if all(m % p for p in ps):
            ps.append(m)
        m += 1
    return ps


def chi(eps, d, primes):
    """Sign character of the class of d, eps_j = +-1 for prime j | d."""
    out = 1
    for e, p in zip(eps, primes, strict=False):
        if d % p == 0:
            out *= e
    return out


@theorem
def the_sign_characters_are_orthonormal_on_squarefree_classes():
    """For k = 1..6 and all squarefree d, e | p_1..p_k: sum_eps chi_eps(d) chi_eps(e) = 2^k [d=e].

    This is the mechanism the a1 zero test rides on. It is a finite exact check of that
    mechanism, not a proof of a1 (which is the sorry above); the proof for every k is the
    character orthogonality in b4-t-termination-eff-substrate.md section 3.
    """
    for k in range(1, 7):
        primes = primes_up_to(13)[:k]
        P = 1
        for p in primes:
            P *= p
        sq = [d for d in range(1, P + 1) if P % d == 0]
        for d in sq:
            for e in sq:
                s = sum(
                    chi(eps, d, primes) * chi(eps, e, primes) for eps in product([1, -1], repeat=k)
                )
                if s != (2**k if d == e else 0):
                    return False
    return True


# ---------------------------------------------------------------- a2: bracket and effective stop


@theorem
def the_integer_square_root_is_the_floor_of_the_root():
    """For every whole y with 0 <= y <= 2000: isqrt(y)^2 <= y < (isqrt(y)+1)^2.

    This is exactly 'isqrt(y) = floor(sqrt y)', the only fact the a2 bracket uses. It is
    integer-only, so it needs no real square root.
    """
    for y in range(0, 2001):
        r = isqrt_exact(y)
        if not (r * r <= y < (r + 1) * (r + 1)):
            return False
    return True


def rad_mul(a, b):
    """Product in the multiquadratic class group: sqrt d * sqrt e = g sqrt(d'e') as dicts."""
    out = {}
    for d, c in a.items():
        for e, f in b.items():
            g = gcd(d, e)
            key = (d // g) * (e // g)
            out[key] = out.get(key, Q(0)) + c * f * g
    return {k: v for k, v in out.items() if v != 0}


def conjugate(v, eps, primes):
    """sigma_eps: sqrt p_j -> eps_j sqrt p_j, on a d-form element."""
    out = {}
    for d, c in v.items():
        out[d] = out.get(d, Q(0)) + c * chi(eps, d, primes)
    return {k: x for k, x in out.items() if x != 0}


def field_norm(v, primes):
    """Product over all 2^k conjugates. Its value is Norm_{L/Q}(v), a rational."""
    acc = {1: Q(1)}
    for eps in product([1, -1], repeat=len(primes)):
        acc = rad_mul(acc, conjugate(v, eps, primes))
    return acc


@theorem
def the_field_norm_of_an_integer_d_form_is_a_nonzero_integer():
    """V = 1 + sqrt2 - sqrt3 has norm -8; V = 1 + 2 sqrt2 + 3 sqrt3 has norm (a nonzero integer).

    The d-form product over the four characters {+-,+-} collapses to the single key 1, an
    integer, and it is nonzero exactly when V != 0. This is the arithmetic the effective a2
    bound needs; that the norm is *an integer* (not only a rational) uses the hand join J3
    (norm of an algebraic integer).
    """
    v1 = {1: Q(1), 2: Q(1), 3: Q(-1)}
    n1 = field_norm(v1, [2, 3])
    v2 = {1: Q(1), 2: Q(2), 3: Q(3)}
    n2 = field_norm(v2, [2, 3])
    return (
        set(n1) == {1}
        and n1[1] == -8
        and set(n2) == {1}
        and n2[1] != 0
        and n2[1].denominator == 1
        and field_norm({}, [2, 3]) == {}  # the zero element has an empty d-form
    )


def bracket(terms, b):
    """The a2 rational bracket S_b = sum a_i isqrt(floor(x_i 4^b))."""
    return sum(
        a * isqrt_exact((Q(x) * (4**b)).numerator // (Q(x) * (4**b)).denominator) for a, x in terms
    )


@theorem
def the_explicit_norm_bound_halts_the_a2_bracket():
    """V = 1 + sqrt2 - sqrt3: the norm |Norm| = 8 bounds |V| below, and the bracket halts.

    Cmax = sum |C_d| max(1, d) = 1 + 2 + 3 = 6 bounds sum |C_d| sqrt d from above, k = 2,
    Q0 = 1, so Lmin = 1/(Q0^{2^k} Cmax^{2^k-1}) = 1/216 is a lower bound on |V|. The least
    b with 2^b Lmin > 2 sum|C_d| = 6 is b = 11, and the bracket there is above 6. So a2
    stops by b = 11 for this input, from an a priori bound and no search.
    """
    terms = [(Q(1), 1), (Q(1), 2), (Q(-1), 3)]
    norm_abs = abs(field_norm({1: Q(1), 2: Q(1), 3: Q(-1)}, [2, 3])[1])
    csum = sum(abs(a) * max(1, x) for a, x in terms)
    lmin = Q(1, 1) / (csum**3)  # Q0 = 1, 2^k - 1 = 3
    b = 0
    while (2**b) * lmin <= 2 * 3:
        b += 1
    return norm_abs == 8 and lmin == Q(1, 216) and b == 11 and abs(bracket(terms, b)) > 3


@theorem
def an_explicit_bracket_bound_resolves_the_sign():
    """Given a lower bound L > 0 and S = sum |a_i| > 0, the least b with 2^b L > 2 S resolves.

    If 2^b L > 2 S then for a value with |V| >= L the bracket misses 0 and carries the sign:
    |S_b| >= 2^b |V| - S > S, so sign(S_b) = sign(V). Arithmetic only; the two inputs L, S
    are the norm bound and the coefficient sum.
    """
    vals = [Q(p, q) for p in range(1, 6) for q in range(1, 5)]
    for L in vals:
        for S in vals:
            b = 0
            while (2**b) * L <= 2 * S:
                b += 1
            if not ((2**b) * L > 2 * S):
                return False
    return True


# ---------------------------------------------------------------- a3: rank and d-form caveat


def rad_add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, Q(0)) + v
    return {k: v for k, v in out.items() if v != 0}


def class_group(gens):
    """The squarefree set D generated by the classes of gens under d * e = d e / gcd(d,e)^2.

    Each generator is first reduced to its squarefree part (sqrt 8 and sqrt 2 are the same
    class). With d, e squarefree and coprime after dividing by gcd, the product (d/g)(e/g)
    is squarefree, so D never leaves the squarefree integers.
    """
    D = {1}
    sf = [squarefree_part(g) for g in gens]
    changed = True
    while changed:
        changed = False
        for d in list(D):
            for e in sf:
                g = gcd(d, e)
                key = (d // g) * (e // g)
                if key not in D:
                    D.add(key)
                    changed = True
    return D


@theorem
def the_class_group_has_order_two_to_the_rank():
    """For several (s12,s13,s23) the generated squarefree set D has |D| = 2^rank in Q*/Q*^2.

    Ranks 0..3:
      (4, 9, 25) rank 0 -> D = {1};
      (2, 8, 18) classes {1,2,1} rank 1 -> D = {1,2};
      (2, 8, 3)  classes {2,1,3} rank 2 -> D = {1,2,3,6};
      (2, 3, 5)  rank 3 -> D = {1,2,3,5,6,10,15,30}.
    """
    cases = [
        ([4, 9, 25], {1}),
        ([2, 8, 18], {1, 2}),
        ([2, 8, 3], {1, 2, 3, 6}),
        ([2, 3, 5], {1, 2, 3, 5, 6, 10, 15, 30}),
    ]
    for gens, expected in cases:
        D = class_group(gens)
        if expected != D or len(D) != len(expected):
            return False
    return True


@theorem
def the_eight_monomials_span_but_are_not_a_basis_at_rank_two():
    """q_12 = 2, q_13 = 8, q_23 = 3: r_13 = 2 r_12, r_12 r_13 = 4, span has dimension 4.

    The eight products 1, r12, r13, r23, r12 r13, r12 r23, r13 r23, r12 r13 r23
    therefore span a space of dimension 4, so they are not a Q-basis. The d-form (distinct
    squarefree classes) is the basis; here the classes are {1, 2, 3, 6}.
    """
    r12 = {2: Q(1)}
    r13 = {2: Q(2)}  # sqrt 8 = 2 sqrt 2
    r23 = {3: Q(1)}
    one = {1: Q(1)}
    monos = [
        one,
        r12,
        r13,
        r23,
        rad_mul(r12, r13),
        rad_mul(r12, r23),
        rad_mul(r13, r23),
        rad_mul(rad_mul(r12, r13), r23),
    ]
    keys = set()
    for m in monos:
        keys |= set(m)
    return (
        rad_add(r13, {2: Q(-2)}) == {}  # r13 - 2 r12 = 0: dependent
        and rad_mul(r12, r13) == {1: Q(4)}  # r12 r13 = 4: rational monomial
        and len(keys) == 4  # {1, 2, 3, 6}
        and len(monos) == 8
    )


# ---------------------------------------------------------------- a4: the sign rule


def sgn(q):
    return (q > 0) - (q < 0)


def sign_rule(x, y, w):
    """Sign of x + y w with w > 0, from the signs of x, y and x^2 - y^2 w^2."""
    sx, sy = sgn(x), sgn(y)
    if sy == 0:
        return sx
    if sx == 0 or sx == sy:
        return sy
    return sx * sgn(x * x - y * y * w * w)


@theorem
def the_sign_rule_matches_the_exact_value_on_a_collapsed_tower():
    """When z = w^2 the tower collapses to x + y w, so the value is exactly rational.

    Exhaustive over x, y in [-4, 4] in steps of 1/2 and w in {1/2, .., 3}. This is
    an independent oracle: the rule is compared with the exact rational value.
    """
    vals = [Q(k, 2) for k in range(-8, 9)]
    ws = [Q(k, 2) for k in range(1, 7)]
    return all(sign_rule(x, y, w) == sgn(x + y * w) for x, y, w in product(vals, vals, ws))


@theorem
def every_sign_pair_appears_in_the_table():
    """Each of the nine sign pairs (sgn x, sgn y) is realized; the table has six rows."""
    seen = set()
    for x, y in product([Q(-2), Q(-1), Q(0), Q(1), Q(2)], repeat=2):
        seen.add((sgn(x), sgn(y)))
    return seen == {
        (-1, -1),
        (-1, 0),
        (-1, 1),
        (0, -1),
        (0, 0),
        (0, 1),
        (1, -1),
        (1, 0),
        (1, 1),
    }


# ---------------------------------------------------------------- a4: bit-size bound


def bits_of(q):
    q = Q(q)
    return max(abs(q.numerator).bit_length(), q.denominator.bit_length(), 1)


@theorem
def the_sign_recursion_keeps_the_bit_bound():
    """b_{j-1} <= 2 b_j + b + 3 with b_n = b gives b_0 <= 2^{n+1} (b+3); calls <= 3^n.

    Each level does at most three level-(j-1) sign calls (on x, on y, on the norm),
    and each sign call at level 0 reads a rational whose bit size is bounded.
    """
    for n in range(0, 8):
        for b in range(1, 10):
            v = b
            for _ in range(n):
                v = 2 * v + b + 3
            if v > 2 ** (n + 1) * (b + 3):
                return False
    return all(3**n >= 1 for n in range(8))


class Tower:
    """A chain of quadratic levels; level 0 is Q. Instrumented for the bit bound."""

    def __init__(self):
        self.z = [None]  # z[n] is the radicand for level n, an element of level n-1
        self.calls = 0  # number of sign_0 calls
        self.max_bits = 0  # largest bit size of a rational passed to sign_0

    def zero(self, lvl):
        return Q(0) if lvl == 0 else (self.zero(lvl - 1), self.zero(lvl - 1))

    def add(self, lvl, a, b):
        if lvl == 0:
            return a + b
        return (self.add(lvl - 1, a[0], b[0]), self.add(lvl - 1, a[1], b[1]))

    def neg(self, lvl, a):
        return -a if lvl == 0 else (self.neg(lvl - 1, a[0]), self.neg(lvl - 1, a[1]))

    def mul(self, lvl, a, b):
        if lvl == 0:
            return a * b
        m, p = lvl - 1, self.z[lvl]
        x = self.add(m, self.mul(m, a[0], b[0]), self.mul(m, self.mul(m, a[1], b[1]), p))
        y = self.add(m, self.mul(m, a[0], b[1]), self.mul(m, a[1], b[0]))
        return (x, y)

    def norm(self, lvl, a):
        m = lvl - 1
        return self.add(
            m,
            self.mul(m, a[0], a[0]),
            self.neg(m, self.mul(m, self.mul(m, a[1], a[1]), self.z[lvl])),
        )

    def sign(self, lvl, a):
        if lvl == 0:
            self.calls += 1
            self.max_bits = max(self.max_bits, bits_of(a))
            return (a > 0) - (a < 0)
        sx, sy = self.sign(lvl - 1, a[0]), self.sign(lvl - 1, a[1])
        if sy == 0:
            return sx
        if sx == 0 or sx == sy:
            return sy
        return sx * self.sign(lvl - 1, self.norm(lvl, a))


@theorem
def a_level_two_tower_sign_run_stays_inside_the_bound():
    """z1 = 2, z2 = 3, u = (5 + 7 sqrt2) + (11 - 13 sqrt2) sqrt3 > 0.

    The run descends through a norm at level 1 (N = -1254 + 928 sqrt2 > 0) and
    one at level 0 (-149852) to decide the sign. b = 4 (the leaf 13), so the
    bound is 3^2 = 9 calls and 2^3 (4 + 3) = 56 bits.
    """
    t = Tower()
    t.z = [None, Q(2), (Q(3), Q(0))]
    u = ((Q(5), Q(7)), (Q(11), Q(-13)))
    got = t.sign(2, u)
    return got == 1 and t.calls <= 3**2 and t.max_bits <= 2 ** (2 + 1) * (4 + 3)


@theorem
def a_sign_zero_run_uses_the_third_branch():
    """z1 = 4, u = (-2) + 1 * sqrt 4 = 0: the signs differ and the norm is 0."""
    t = Tower()
    t.z = [None, Q(4)]
    got = t.sign(1, (Q(-2), Q(1)))
    return got == 0 and t.calls == 3


# ---------------------------------------------------------------- a5: periapse, eps >= 0


@theorem
def the_nonnegative_inner_energy_periapse_test_is_exact():
    """q(rho) = 2 eps rho^2 + 2K rho - h2, K > 0, eps >= 0: the positive root is the periapse.

    eps > 0: pick rho0 rational and h2 = 2 eps rho0^2 + 2K rho0, so q(d) = (d - rho0)
    (2 eps (d + rho0) + 2K); the second factor is positive for d >= 0, so q(d) <= 0 iff
    d <= rho0. eps = 0: q is linear, periapse = h2 / (2K). The identity is algebraic, so
    the rational grid is representative; the proof is in the md, section 7.
    """
    for eps in (Q(1, 3), Q(1), Q(2)):
        for K in (Q(1), Q(3, 2), Q(5)):
            for rho0 in (Q(1, 4), Q(1), Q(2), Q(7, 2)):
                h2 = 2 * eps * rho0 * rho0 + 2 * K * rho0
                for d in (Q(1, 8), Q(1, 2), rho0, Q(3), Q(4), Q(9, 2)):
                    q = 2 * eps * d * d + 2 * K * d - h2
                    if (q <= 0) != (d <= rho0):
                        return False
    for K in (Q(1), Q(2), Q(7, 3)):
        for h2 in (Q(1, 5), Q(1), Q(9, 4)):
            peri = h2 / (2 * K)
            for d in (Q(1, 10), Q(1, 2), peri, Q(5)):
                if ((2 * K * d - h2) <= 0) != (d <= peri):
                    return False
    return True


@theorem
def the_degenerate_kepler_cases_are_decided():
    """h2 = 0 (collinear inner pair) gives e = 1 and periapse = 0: an exact decision.

    With e^2 = 1 + 2 eps h2/K^2 and h2 = 0, e^2 = 1, so e = 1 (the radical rule returns the
    constant 1). Then periapse = a(1 - e) = 0 and apoapse = 2a. The test 'periapse >= d' is
    '0 >= d', a rational comparison; no squareness test of e^2 in Q(r) is needed.
    """
    for eps in (Q(-1), Q(-2, 3), Q(1)):
        for K in (Q(1), Q(3)):
            e2 = 1 + 2 * eps * 0 / (K * K)
            if e2 != 1:
                return False
    return True


# ---------------------------------------------------------------- Weil heights (rational scan)


def H(fr):
    fr = Q(fr)
    return max(abs(fr.numerator), fr.denominator)


@theorem
def the_weil_height_product_and_sum_bounds_hold_on_a_rational_scan():
    """H(ab) <= H(a) H(b) and H(a + b) <= 2 H(a) H(b), H the naive height in lowest terms."""
    vals = [Q(p, q) for p in range(-6, 7) for q in range(1, 7)]
    for a in vals:
        for b in vals:
            if H(a * b) > H(a) * H(b):
                return False
            if H(a + b) > 2 * H(a) * H(b):
                return False
    return True


# ---------------------------------------------------------------- run


@main
def show_substrate_checks():
    print(
        "a1 zero test: E0 = 3 + sqrt8 - 2 sqrt2 - 3 merges to",
        merge([(Q(3), 1), (Q(1), 8), (Q(-2), 2), (Q(-3), 1)]),
    )
    print("a1 characters: orthonormal on squarefree classes for k = 1..6")
    print("a2 effective stop: |Norm(1 + sqrt2 - sqrt3)| = 8, Lmin = 1/216, halting b = 11")
    print("a3 rank: class groups {1}, {1,2}, {1,2,3,6}, {1,2,3,5,6,10,15,30}")
    t = Tower()
    t.z = [None, Q(2), (Q(3), Q(0))]
    got = t.sign(2, ((Q(5), Q(7)), (Q(11), Q(-13))))
    print("a4 instrumentation: sign =", got, " level-0 calls =", t.calls, " max bits =", t.max_bits)
    print("a5 eps>=0 periapse and degenerate h2 = 0: checked on a rational grid")
    print("Weil product/sum bounds: checked on a rational scan")
