from math import isqrt

from totum import *
from fractions import Fraction as Q  # F is fluorine in totum

# J2-a1: the same step as `sqrt_independence` of node A's a1 (a1 uses no program).
_a1 = use("a1-sqrt-independence")
# J4-a5: the same status record of v* as `the_critical_speed_is_not_in_the_table` of node A's
# a5 (a5 uses no program).
_a5 = use("a5-kepler-state-table")

# Lemma t1-sign-and-equality-verifier: exact sign of the total energy.
#
# JOINS BY READING (no program here checks them):
#   J1. That the Python below is the algorithm of the .md (merge by square class, zero
#       test by coefficients, interval refinement) is read, not machine-checked.
#   J2. The independence of square roots of distinct squarefree integers is proved by
#       hand in t1-sign-and-equality-verifier.md section 3. Since 2026-12-17
#       `sqrt_independence_for_zero_test` calls `sqrt_independence` of a1-sqrt-independence
#       (node A), a named sorry there with the same claim (J2-a1): the square roots of
#       distinct squarefree integers are independent over Q, for every finite set. That a
#       nonzero merged sum is then nonzero is this program's merge (each class is one
#       squarefree integer, `split`), read. (Besicovitch 1940, Mordell 1953: named, NOT read.)
#   J3. isqrt is floor(sqrt(n)) (Python standard library docs).
#   J4. The claim that the critical speed of note 16 has no algebraic identity is a
#       statement about the definition, read from note 16 sections 1 and 2. Since 2026-12-18
#       `critical_speed_equality_is_not_algebraic` calls `the_critical_speed_is_not_in_the_table`
#       of a5-kepler-state-table (node A), a named sorry there with the same record (J4-a5):
#       v* of note 16 is defined by a limit of the motion, may be irrational, and no formula
#       or algebraic characterisation of it is shown. Read: the two texts name the same v*
#       (note 16's critical outward speed, the one P2 compares Rdot or u with), and "not shown
#       to be algebraic; no formula is given" is "no closed form or algebraic
#       characterisation is known". The rest of this sorry's text (note 16's definition, "need
#       not be rational") describes v*; it adds no claim.
# Everything here is exact rational and integer arithmetic. No float is used.


def squarefree_part(n):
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


def split(x):
    """x > 0 rational -> (s, m) with x = s m^2, s squarefree integer, m rational."""
    n, d = x.numerator, x.denominator
    s = squarefree_part(n * d)
    k = isqrt((n * d) // s)
    assert k * k * s == n * d
    return s, Q(k, d)


def merge(terms):
    """terms: (a, x) meaning a sqrt(x), x >= 0 rational. Returns {s: coefficient}."""
    out = {}
    for a, x in terms:
        if a == 0 or x == 0:
            continue
        s, m = split(x)
        out[s] = out.get(s, 0) + a * m
    return {s: c for s, c in out.items() if c != 0}


def sign_of_radical_sum(terms):
    """Exact sign. Zero test by coefficients; else refine rational intervals."""
    merged = merge(terms)
    if not merged:
        return 0
    bits = 8
    while True:
        # sqrt(s) in [lo, lo+1]/2^bits with lo = isqrt(s 4^bits)
        lo = sum(c * isqrt(s << (2 * bits)) for s, c in merged.items() if c > 0) + sum(
            c * (isqrt(s << (2 * bits)) + 1) for s, c in merged.items() if c < 0
        )
        hi = sum(c * (isqrt(s << (2 * bits)) + 1) for s, c in merged.items() if c > 0) + sum(
            c * isqrt(s << (2 * bits)) for s, c in merged.items() if c < 0
        )
        if lo > 0:
            return 1
        if hi < 0:
            return -1
        bits *= 2


def energy_terms(m, pos, vel, G):
    """Total energy as a list of (a, x): a sqrt(x). m, G rational; pos, vel rational vectors."""
    terms = []
    kin = sum(Q(1, 2) * m[i] * sum(c * c for c in vel[i]) for i in range(len(m)))
    terms.append((kin, Q(1)))
    for i in range(len(m)):
        for j in range(i + 1, len(m)):
            q = sum((a - b) ** 2 for a, b in zip(pos[i], pos[j]))
            if q == 0:
                raise ValueError("collision: potential undefined")
            # -G m_i m_j / sqrt(q) = -(G m_i m_j / q) sqrt(q)
            terms.append((-G * m[i] * m[j] / q, q))
    return terms


def energy_sign(m, pos, vel, G):
    return sign_of_radical_sum(energy_terms(m, pos, vel, G))


ONE = [Q(1)] * 3
# 3-4-5 triangle: all distances rational (5, 3, 4); potential is -(1/5+1/3+1/4) = -47/60.
P345 = [(Q(0), Q(0)), (Q(3), Q(4)), (Q(3), Q(0))]
# Right isosceles: distances 1, 1, sqrt 2; potential is -(2 + sqrt(1/2)).
PISO = [(Q(0), Q(0)), (Q(1), Q(0)), (Q(0), Q(1))]


@theorem
def exact_zero_is_found_on_a_rational_triangle():
    """E = 0 exactly: 3-4-5 triangle, unit masses, kinetic 47/60 (needs |v|^2 = 47/30 total)."""
    # v0 = (a, 0) with a^2/2 = 47/60 is irrational, so use three bodies: 47/60 = 1/2 (a^2+b^2+c^2)
    # with rational a,b,c? 47/30 = a^2+b^2+c^2. Take G to scale instead: kinetic 1/2, G = 30/47.
    vel = [(Q(1), Q(0)), (Q(0), Q(0)), (Q(0), Q(0))]
    return energy_sign(ONE, P345, vel, Q(30, 47)) == 0 and energy_sign(ONE, P345, vel, Q(1)) == -1


@theorem
def irrational_potential_is_never_exactly_cancelled_by_rational_kinetic():
    """On the isosceles triangle E has a sqrt 2 part, so E != 0 for all rational data."""
    ok = True
    for num in range(1, 40):
        vel = [(Q(num, 7), Q(0)), (Q(0), Q(0)), (Q(0), Q(0))]
        for g in (Q(1), Q(1, 3), Q(5, 2)):
            ok = ok and energy_sign(ONE, PISO, vel, g) != 0
    return ok


@theorem
def close_call_sign_is_exact():
    """E = K - G (2 + 1/sqrt 2). With G = 1 the threshold is K = 2.70710678...

    K = 2.7071 gives E < 0 and K = 2.7072 gives E > 0. A coarse float cannot be trusted at
    this scale; the exact test decides it by integer square roots.
    """
    terms = [(Q(27071, 10000), Q(1)), (Q(-2), Q(1)), (Q(-1, 2), Q(2))]  # 2.7071 - 2 - sqrt2/2
    t2 = [(Q(27072, 10000), Q(1)), (Q(-2), Q(1)), (Q(-1, 2), Q(2))]
    return sign_of_radical_sum(terms) == -1 and sign_of_radical_sum(t2) == 1


@theorem
def merge_collects_square_classes():
    """sqrt 8 - 2 sqrt 2 + sqrt(1/2) - sqrt 2 / 2 = 0 by the merge alone."""
    return sign_of_radical_sum([(Q(1), Q(8)), (Q(-2), Q(2)), (Q(1), Q(1, 2)), (Q(-1, 2), Q(2))]) == 0


@theorem
def sqrt_independence_for_zero_test():
    """Distinct squarefree integers have Q-independent square roots, so a nonzero merged
    sum is nonzero as a real number (this is what makes 'coefficients vanish' an iff).

    Since 2026-12-17 this calls `sqrt_independence` of a1-sqrt-independence, the same claim
    for every finite set of distinct squarefree integers (join J2-a1). The hand proof in
    t1-sign-and-equality-verifier.md section 3 stays as a second reading of it."""
    return _a1.sqrt_independence()


@theorem
def critical_speed_equality_is_not_algebraic():
    """P2: equality u = v* of note 16 has no algebraic identity; v* is defined by the flow.

    This records that no closed form or algebraic characterisation of v* is known here; note
    16 defines v* as the unique speed whose outer leg tends to infinity with speed tending to
    zero, and says it need not be rational. Since 2026-12-18 this calls
    `the_critical_speed_is_not_in_the_table` of a5-kepler-state-table, the same record of the
    same v* (a named sorry there; join J4-a5)."""
    return _a5.the_critical_speed_is_not_in_the_table()
