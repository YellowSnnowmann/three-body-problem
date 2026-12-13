"""Leaf b4-f-foundations-sign-versus-critical-speed: the exact sign of the total
energy, and the exact boundary of the method at the critical speed v*.

Serves node F1 of LEAF_B.md (residual f-foundations-r8, the t1 sign verifier).
The hand proof is in b4-f-foundations-sign-versus-critical-speed.md.

What this program checks, and what it does not:
  J1. The Python below is the algorithm of the .md, sections 2 to 6. Read, not
      machine-checked.
  J2. The general theorem that distinct squarefree radicals are Q-independent,
      and hence that the merged-coefficient zero test is exact, is the hand
      proof in .md section 2.3. This program checks the mechanism on concrete
      bases, the product identity r_S r_T = g r_(S xor T), and the bookkeeping
      on grids. It does not check the general statement.
  J3. isqrt(n) is floor(sqrt n) for integer n >= 0 (Python standard library).
  J4. The definition of the critical speed v* (note 16, sections 1 and 2, read):
      for fixed section data there is exactly one outward speed for which
      R -> infinity and R' -> 0; below it the outer body turns and re-enters,
      above it escapes with speed to spare. This program neither computes nor
      compares v*. It only checks exact-arithmetic facts about rational and
      radical data.
  J5. The definition of kind P (Chazy's parabolic-elliptic final motion; Lemma N
      of .md section 3): one body leaves with R -> infinity and R' -> 0 while
      the other two form a bound pair that never hits, and that pair converges
      to a bound Kepler motion. A bound Kepler pair of semimajor axis A has
      energy -G m1 m2 / (2A) < 0, so the limiting inner energy is < 0. This
      convergence is the only read the interface no-go uses; the boundedness of
      the inner spin and of the outer angular momentum is proved by hand in
      Lemma N, and the quantitative W-estimate of note 16 section 2 is not used.
  J6. The outer speed on a critical shot vanishes: R'^2 <= 4/R and the outer
      angular momentum is bounded, so |V|^2 = R'^2 + h^2/R^2 -> 0. The scalar
      inequality is checked here on rational data.
  J7. Sigma = {u = v*} is a C^1 hypersurface (the C^1 statement of
      p2-equality-is-stable-manifold, used as reported by CORE-c3-p2 and the sibling
      leaf) and, on the GMPS channel region, no algebraic invariant set carries it
      (c3-p2-s2-l5, quoted from GMPS). Nothing here re-proves them.
No float is used. Every number is an int, a Fraction, or an exact radical sum.
Whether v* is algebraic is left open; the .md corrects the planned clause that
said it is not.
"""

from fractions import Fraction as Q
from math import isqrt

from chemlean import *

# ---------------------------------------------------------------------------
# Exact sign of a rational combination of square roots of positive rationals
# ---------------------------------------------------------------------------


def squarefree_part(n):
    """Squarefree part of a positive integer: n = s * k^2 with s squarefree."""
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
    """x > 0 rational -> (s, m) with x = s * m^2, s squarefree, m > 0 rational."""
    n, d = x.numerator, x.denominator
    s = squarefree_part(n * d)
    k = isqrt((n * d) // s)
    return s, Q(k, d)


def merge(terms):
    """terms: (a, x) meaning a sqrt(x), a rational, x > 0 rational.

    Returns {s: C_s} with the sum equal to sum_s C_s sqrt(s), s squarefree.
    """
    out = {}
    for a, x in terms:
        if a == 0 or x == 0:
            continue
        s, m = split(x)
        out[s] = out.get(s, 0) + a * m
    return {s: c for s, c in out.items() if c != 0}


def sign_of_radical_sum(terms):
    """Exact sign of sum a sqrt(x).

    Zero test by merged coefficients (needs J2). Otherwise enclosing rational
    intervals, with denominators 2^bits, are doubled until 0 is excluded.
    """
    merged = merge(terms)
    if not merged:
        return 0
    bits = 8
    while True:
        t = {s: isqrt(s << (2 * bits)) for s in merged}
        lo = sum(c * t[s] for s, c in merged.items() if c > 0) + sum(
            c * (t[s] + 1) for s, c in merged.items() if c < 0
        )
        hi = sum(c * (t[s] + 1) for s, c in merged.items() if c > 0) + sum(
            c * t[s] for s, c in merged.items() if c < 0
        )
        if lo > 0:
            return 1
        if hi < 0:
            return -1
        bits *= 2


# ---------------------------------------------------------------------------
# Total energy of a rational start
# ---------------------------------------------------------------------------


def energy_terms(m, pos, vel, G):
    """Total energy as a list of (a, x): a sqrt(x)."""
    terms = []
    kin = sum(Q(1, 2) * m[i] * sum(c * c for c in vel[i]) for i in range(len(m)))
    terms.append((kin, Q(1)))
    for i in range(len(m)):
        for j in range(i + 1, len(m)):
            q = sum((a - b) ** 2 for a, b in zip(pos[i], pos[j], strict=True))
            if q == 0:
                raise ValueError("collision: potential undefined")
            terms.append((-G * m[i] * m[j] / q, q))
    return terms


def energy_sign(m, pos, vel, G):
    return sign_of_radical_sum(energy_terms(m, pos, vel, G))


ONE = [Q(1)] * 3
# 3-4-5 triangle: gaps 5, 4, 3, all rational. Potential = -(1/5 + 1/4 + 1/3).
P345 = [(Q(0), Q(0)), (Q(3), Q(4)), (Q(3), Q(0))]
# Right isosceles: gaps 1, 1, sqrt 2. Potential = -(2 + sqrt(1/2)).
PISO = [(Q(0), Q(0)), (Q(1), Q(0)), (Q(0), Q(1))]


# ---------------------------------------------------------------------------
# Part A: the exact sign, checked on concrete cases (J1, J2)
# ---------------------------------------------------------------------------


@theorem
def the_squarefree_split_is_exact():
    """For a grid of positive rationals, split returns s*m^2 = x with s squarefree."""
    ok = True
    for num in range(1, 61):
        for den in range(1, 31):
            x = Q(num, den)
            s, m = split(x)
            ok = ok and s * m * m == x and m > 0 and squarefree_part(s) == s
    return ok


@theorem
def merge_collects_square_classes():
    """Equal squarefree classes merge: sqrt 8 = 2 sqrt 2 and sqrt(1/2) = sqrt 2 / 2."""
    c1 = sign_of_radical_sum([(Q(1), Q(8)), (Q(-2), Q(2))]) == 0
    c2 = sign_of_radical_sum([(Q(1), Q(1, 2)), (Q(-1, 2), Q(2))]) == 0
    c3 = sign_of_radical_sum([(Q(1), Q(12)), (Q(-2), Q(3))]) == 0
    return c1 and c2 and c3


@theorem
def the_zero_test_is_exact_on_independent_radicals():
    """A nonzero rational combination of distinct squarefree radicals is nonzero (J2)."""
    rads = [2, 3, 5, 6, 7, 10, 15, 30]
    terms = [(Q(k + 1, 7), Q(r)) for k, r in enumerate(rads)]
    up = sign_of_radical_sum(terms)
    down = sign_of_radical_sum([(-a, x) for a, x in terms])
    return up != 0 and down == -up and sign_of_radical_sum([(Q(3), Q(6)), (Q(-1), Q(54))]) == 0


@theorem
def the_sign_algorithm_is_sound_on_known_cases():
    """Known exact signs, including close calls that a float would round wrongly."""
    cases = [
        ([(Q(27071, 10000), Q(1)), (Q(-2), Q(1)), (Q(-1, 2), Q(2))], -1),
        ([(Q(27072, 10000), Q(1)), (Q(-2), Q(1)), (Q(-1, 2), Q(2))], 1),
        ([(Q(99), Q(2)), (Q(-140), Q(1))], 1),  # (99 sqrt2)^2 = 19602 > 140^2 = 19600
        ([(Q(70), Q(2)), (Q(-99), Q(1))], -1),  # 9800 < 9801
        ([(Q(3), Q(2)), (Q(2), Q(3)), (Q(-1), Q(30))], 1),  # square is 30 + 12 sqrt6
        ([(Q(1), Q(2)), (Q(1), Q(3)), (Q(-1), Q(5))], 1),
    ]
    return all(sign_of_radical_sum(terms) == want for terms, want in cases)


def subset_product(mask, primes):
    p = 1
    for i, prime in enumerate(primes):
        if (mask >> i) & 1:
            p *= prime
    return p


@theorem
def the_multiquadratic_product_identity():
    """r_S r_T = g r_(S xor T), g = product of the primes in S and T (J2)."""
    primes = [2, 3]
    n = len(primes)
    ok = True
    for a in range(1 << n):
        for b in range(1 << n):
            g = subset_product(a & b, primes)
            left = subset_product(a, primes) * subset_product(b, primes)
            right = g * g * subset_product(a ^ b, primes)
            ok = ok and left == right
    return ok


@theorem
def sign_characters_separate_distinct_subsets():
    """For distinct subsets S != T of {2,3}, some sign vector has chi_e(S) != chi_e(T)."""
    primes = [2, 3]
    n = len(primes)

    def chi(mask, e):
        r = 1
        for i in range(n):
            if (mask >> i) & 1:
                r *= -1 if (e >> i) & 1 else 1
        return r

    ok = True
    for a in range(1 << n):
        for b in range(1 << n):
            if a != b:
                ok = ok and any(chi(a, e) != chi(b, e) for e in range(1 << n))
    return ok


@theorem
def energy_sign_on_a_rational_triangle():
    """3-4-5 triangle, unit masses, one unit of speed: E = 0 for G = 30/47, E < 0 for G = 1."""
    vel = [(Q(1), Q(0)), (Q(0), Q(0)), (Q(0), Q(0))]
    return energy_sign(ONE, P345, vel, Q(30, 47)) == 0 and energy_sign(ONE, P345, vel, Q(1)) == -1


@theorem
def irrational_potential_is_never_cancelled_by_rational_kinetic():
    """On the right isosceles triangle the sqrt-2 part is nonzero, so E != 0 for rational data."""
    ok = True
    for num in range(1, 40):
        vel = [(Q(num, 7), Q(0)), (Q(0), Q(0)), (Q(0), Q(0))]
        for g in (Q(1), Q(1, 3), Q(5, 2)):
            ok = ok and energy_sign(ONE, PISO, vel, g) != 0
    return ok


@theorem
def the_energy_zero_test_is_exact():
    """The exact-zero test is decided by coefficients, not a bracket.

    sqrt(1/2) + sqrt(2)/2 - sqrt(2) = 0 exactly, while adding 1/10^6 breaks it.
    """
    zero = [(Q(1), Q(1, 2)), (Q(1, 2), Q(2)), (Q(-1), Q(2))]
    near = [(Q(1, 1000000), Q(1)), *zero]
    return sign_of_radical_sum(zero) == 0 and sign_of_radical_sum(near) == 1


# ---------------------------------------------------------------------------
# The interface at the critical speed (sections 3 to 6; joins J4, J5, J6)
# ---------------------------------------------------------------------------


@theorem
def energy_along_the_speed_line_is_strictly_increasing():
    """E(u) = base + (f/2) u^2 with f > 0 is strictly increasing in u >= 0.

    E(u2) - E(u1) = (f/2)(u2 - u1)(u2 + u1) > 0 for 0 <= u1 < u2. This is the
    monotonicity of the .md Lemma M: the total energy is a strictly increasing
    function of the outer radial speed at fixed section data.
    """
    f, base = Q(5, 3), Q(-7, 2)
    ok = True
    for a in range(0, 30):
        for b in range(a + 1, 31):
            u1, u2 = Q(a, 7), Q(b, 7)
            e1 = base + f * u1 * u1 / 2
            e2 = base + f * u2 * u2 / 2
            ok = ok and e2 > e1 and (e2 - e1) == f * (u2 - u1) * (u2 + u1) / 2
    return ok


@theorem
def a_negative_critical_energy_puts_the_zero_strictly_above_it():
    """If E is strictly increasing and E(v*) = e* < 0, sign(E) = -1 on [0, v*].

    The zero of E then lies strictly above v*.

    This is the scalar core of Corollary 3.3: the exact sign of E is -1 at the
    critical shot and at every turning shot, and the exact-zero output of F1 can
    only fire at a speed strictly greater than v* (a fast escape), never at v*.
    """
    f, base, vstar = Q(3, 2), Q(-5), Q(17, 10)
    e_star = base + f * vstar * vstar / 2
    if not e_star < 0:
        return False
    # sign is -1 on the whole turning set [0, v*], checked on k/7 for k/7 <= v*
    turning = [Q(k, 7) for k in range(0, 12)]
    if not all(u <= vstar for u in turning):
        return False
    on_turning = all(base + f * u * u / 2 < 0 for u in turning)
    # the zero of E is at sqrt(-2 base / f) > v*, strictly above the critical speed
    vstar_sq = -2 * base / f
    zero_above = vstar_sq > vstar * vstar and base + f * vstar_sq / 2 == 0
    return on_turning and zero_above


@theorem
def an_irrational_inner_energy_still_gives_one_sign_on_the_turning_set():
    """E(u) = -sqrt 2 + (f/2) u^2 has exact sign -1 at the critical and every turning speed.

    The exact radical test returns -1 at each listed speed, so the sign output is
    constant across the turning set even when the inner energy is irrational.
    """
    f = Q(1, 2)
    ok = True
    for k in range(0, 8):
        u = Q(k, 7)
        e = sign_of_radical_sum([(Q(-1), Q(2)), (f * u * u / 2, Q(1))])
        ok = ok and e == -1  # (f/2) u^2 <= 1/4 < sqrt 2
    return ok


@theorem
def the_outer_speed_vanishes_on_a_critical_shot_when_the_spin_is_bounded():
    """On a critical shot R'^2 <= 4/R with outer spin h <= H, so |V|^2 = R'^2 + h^2/R^2 -> 0.

    This is Lemma N's kinetic step (J6): R' -> 0 and the transverse speed h/R -> 0,
    so the outer kinetic energy and the two outer potential terms tend to 0 and
    E_out -> 0, hence E = lim E_in.
    """
    H, R = Q(10), Q(100000)
    bound = 4 / R + H * H / (R * R)
    larger = 4 / (2 * R) + H * H / (4 * R * R)
    return bound < Q(1, 10000) and larger < bound


@theorem
def a_negative_bracket_cannot_separate_equal_from_unequal():
    """A bracket v_lo < u < v_hi is consistent with v* = u and with a different v*.

    No finite bracket, however narrow, decides u = v*: the same bracket carries a
    world with equality and a world with v* a different point of the bracket.
    """
    v_lo, u, v_hi = Q(1, 3), Q(1, 2), Q(2, 3)
    world_equal = v_lo < u < v_hi
    v_other = u - Q(1, 2000)
    world_unequal = v_lo < v_other < v_hi and v_other != u
    # both worlds shrink inside an arbitrarily narrow bracket around u
    narrow_lo, narrow_hi = u - Q(1, 1000), u + Q(1, 1000)
    still = narrow_lo < v_other < narrow_hi and narrow_lo < u < narrow_hi
    return world_equal and world_unequal and still


@theorem
def the_two_body_critical_speed_is_algebraic_and_decided():
    """In the decoupled two-body problem the critical speed is the square root of a rational.

    At radius S with transverse speed b/S, the parabolic condition is
    v^2 + b^2/S^2 = 2K/S, so v*^2 = 2K/S - b^2/S^2 is rational, v* = sqrt(v*^2)
    is depth-one algebraic, and the exact method decides the threshold.
    """
    K, S, b = Q(3, 2), Q(5), Q(1, 2)
    q = 2 * K / S - b * b / (S * S)
    if q <= 0:
        return False
    e_over_f = Q(1, 2) * (q + b * b / (S * S)) - K / S
    return e_over_f == 0 and sign_of_radical_sum([(Q(1), q)]) > 0


@theorem
def the_pushed_kepler_threshold_is_algebraic_and_decided():
    """With a rational central push eps c R^-4 the threshold stays algebraic.

    The method decides it, so the three-body failure is the missing closed form.

    Energy E = R'^2/2 + h^2/(2R^2) - K/R + eps c R^-4 vanishes at R = S, R' = v*
    exactly when v*^2 = 2K/S - h^2/S^2 - 2 eps c S^-4, a rational number. So on
    models with an exact algebraic threshold the method decides equality; the
    three-body failure is the missing closed form, not the method.
    """
    K, S, h, epsc = Q(3, 2), Q(5), Q(1, 2), Q(1, 25)
    q = 2 * K / S - h * h / (S * S) - 2 * epsc / (S**4)
    if q <= 0:
        return False
    energy = q / 2 + h * h / (2 * S * S) - K / S + epsc / (S**4)
    return energy == 0 and sign_of_radical_sum([(Q(1), q)]) > 0
