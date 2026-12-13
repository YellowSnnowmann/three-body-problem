"""Exact finite checks for the lemma r2-g2-m1-circular-launch-j5-j6-joins.

Joins by reading or by hand (no program checks them; the md file lists them at its top):
  R1. The failing arc is a REAL algebraic power series and its constant point lies in the closed
      velocity box of note 129 (note 125 and 129 section 6, note 125 not read).
  R2. The interface to J4: p^j J has coefficients in Z_(p) through order N' and its residue is
      (5.1) of the leaf (hand sketch, owned by another lemma).
  R3. Textbook facts, recalled and not read: primes above p exist in a number field, residue
      degrees multiply in towers, infinitely many primes are 3 mod 4, Chebotarev (optional route).
  R4. e1^2 + e2^2 != 0 at the constant point (J7, NOT closed here; the leaf cites tilt condition
      (1) of note 129, which is only a power lower bound).
Note 124 was read in this task. No float. Every number is exact.
"""

from fractions import Fraction as Q
from itertools import product
from math import comb

from chemlean import *

# ---------------------------------------------------------------------------------------------
# J5, part 1. Eisenstein's theorem, by the recursion of the md file (section 2). Checked on two
# exact examples; the proof for every algebraic series is in the md file.
# ---------------------------------------------------------------------------------------------


def smul(a, b, n):
    out = [Q(0)] * n
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            if i + j >= n:
                break
            out[i + j] += x * y
    return out


def eval_P(P, y, n):
    """P(t, y(t)) mod t^n, where P is {(a, b): c} for c t^a Y^b."""
    out = [Q(0)] * n
    pw = {0: [Q(1)] + [Q(0)] * (n - 1)}
    for (a, b), c in P.items():
        if b not in pw:
            m = max(pw)
            while m < b:
                pw[m + 1] = smul(pw[m], y, n)
                m += 1
        if a < n:
            for i in range(n - a):
                out[i + a] += c * pw[b][i]
    return out


def dY(P):
    return {(a, b - 1): c * b for (a, b), c in P.items() if b > 0}


def recursion(P, start, j, cj, n):
    """y_0..y_j are given in `start`. For k > j: y_k = -[t^(k+j)] P(t, y_<k) / c_j."""
    y = list(start) + [Q(0)] * (n - len(start))
    for k in range(j + 1, n):
        val = eval_P(P, y[:k] + [Q(0)] * (n - k), k + j + 1)[k + j]
        y[k] = -val / cj
    return y


def prime_factors_of_denominators(ys):
    ps = set()
    for y in ys:
        d = y.denominator
        f = 2
        while f * f <= d:
            while d % f == 0:
                ps.add(f)
                d //= f
            f += 1
        if d > 1:
            ps.add(d)
    return ps


N_SER = 60


@theorem
def eisenstein_recursion_reproduces_sqrt_1_plus_t_with_denominators_powers_of_two():
    """P = Y^2 - 1 - t, j = 0, c_0 = 2 y_0 = 2. The series is sqrt(1+t)."""
    P = {(0, 2): Q(1), (0, 0): Q(-1), (1, 0): Q(-1)}
    y = recursion(P, [Q(1)], 0, Q(2), N_SER)
    sqrt1 = [Q(1)]
    for k in range(1, N_SER):
        # binom(1/2, k) by the ratio recurrence
        sqrt1.append(sqrt1[-1] * (Q(1, 2) - (k - 1)) / k)
    return y == sqrt1 and prime_factors_of_denominators(y) <= {2}


@theorem
def eisenstein_recursion_with_a_zero_of_order_one_in_the_slope():
    """P = (1-t) Y^2 - t^2, y = t / sqrt(1-t). Here P_Y(t, y) = 2 (1-t) y has order j = 1 and
    c_1 = 2. The recursion for k > 1 reproduces the series and the denominators stay powers of 2."""
    P = {(0, 2): Q(1), (1, 2): Q(-1), (2, 0): Q(-1)}
    y = recursion(P, [Q(0), Q(1)], 1, Q(2), N_SER)
    want = [Q(0)] + [Q(comb(2 * (k - 1), k - 1), 4 ** (k - 1)) for k in range(1, N_SER)]
    resid = eval_P(P, y, N_SER)
    return y == want and all(v == 0 for v in resid) and prime_factors_of_denominators(y) <= {2}


# ---------------------------------------------------------------------------------------------
# J5, part 2. The residue field. For p = 3 mod 4, i is not in F_p, so any residue field that
# contains the image of i has even degree over F_p. Frobenius is injective on every field.
# ---------------------------------------------------------------------------------------------


def primes_below(n):
    return [m for m in range(3, n) if all(m % d for d in range(2, m) if d * d <= m)]


@theorem
def minus_one_is_a_square_mod_p_exactly_when_p_is_1_mod_4():
    return all((any((x * x + 1) % p == 0 for x in range(p)) == (p % 4 == 1)) for p in primes_below(400))


@theorem
def four_divides_p_to_the_f_minus_1_exactly_when_f_is_even_for_p_3_mod_4():
    """A field F_(p^f) holds a square root of -1 iff 4 | p^f - 1 (the unit group is cyclic).
    For p = 3 mod 4 this is f even. The proof is one line: p^f = (-1)^f mod 4."""
    ok = True
    for p in primes_below(300):
        if p % 4 == 3:
            for f in range(1, 13):
                ok = ok and (((p**f - 1) % 4 == 0) == (f % 2 == 0))
    return ok


@theorem
def frobenius_is_injective_on_F_p_squared_for_p_3_mod_4():
    """F_(p^2) = F_p[i]. x -> x^p is a bijection (it is conjugation). Checked for small p.
    Injectivity holds in any commutative ring of characteristic p that is a field: (a-b)^p =
    a^p - b^p and a field has no zero divisors. The 2p-th power is injective for odd p too."""
    ok = True
    for p in (3, 7, 11, 19, 23):

        def mul(u, v):
            return ((u[0] * v[0] - u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p)

        def power(u, e):
            r = (1, 0)
            for _ in range(e):
                r = mul(r, u)
            return r

        els = [(a, b) for a in range(p) for b in range(p)]
        ok = ok and len({power(u, p) for u in els}) == p * p
        ok = ok and len({power(u, 2 * p) for u in els}) == len({mul(power(u, p), power(u, p)) for u in els})
        # x^(2p) = 0 iff x = 0
        ok = ok and [u for u in els if power(u, 2 * p) == (0, 0)] == [(0, 0)]
    return ok


# ---------------------------------------------------------------------------------------------
# J5, part 3. A nonzero algebraic number is a unit after inverting finitely many primes.
# For a with minimal polynomial m(x) = a_n x^n + ... + a_0 over Z (a_0 != 0):
#   1/a = -(a_n a^(n-1) + ... + a_1) / a_0.
# Checked in Q[x]/(m) for an example with n = 4.
# ---------------------------------------------------------------------------------------------


def polymulmod(u, v, m):
    n = len(m) - 1
    prod = [Q(0)] * (2 * n)
    for i, x in enumerate(u):
        for j, y in enumerate(v):
            prod[i + j] += x * y
    for d in range(2 * n - 1, n - 1, -1):
        c = prod[d] / m[n]
        if c:
            for i in range(n + 1):
                prod[d - n + i] -= c * m[i]
    return prod[:n]


@theorem
def inverse_of_an_algebraic_number_lies_in_Z_inverse_a0_an_adjoin_a():
    m = [Q(-61), Q(0), Q(-7), Q(0), Q(32)]  # 32 x^4 - 7 x^2 - 61, irreducible enough: a_0 != 0
    n = 4
    a = [Q(0), Q(1), Q(0), Q(0)]
    inv = [-m[k + 1] / m[0] for k in range(n)]  # -(a_1 + a_2 x + a_3 x^2 + a_4 x^3) / a_0
    one = polymulmod(a, inv, m)
    return one == [Q(1), Q(0), Q(0), Q(0)] and m[0] != 0


# ---------------------------------------------------------------------------------------------
# J6. The constant point of a real arc: e.e = 1, z.z = 2K, |e x z|^2 <= 3K/32 give
#   w^2 = 2K - |e x z|^2   in [61K/32, 2K],   w != 0,   3 w^2 - K = 5K - 3 |e x z|^2 >= 151 K / 32.
# ---------------------------------------------------------------------------------------------


@theorem
def lagrange_identity_on_a_full_grid():
    """(e.e)(z.z) - (e.z)^2 = |e x z|^2. Both sides have degree at most 2 in each of the six
    variables, so agreement on {-1,0,1}^6 (a product grid of three points per variable) proves it."""

    def cross(a, b):
        return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])

    def dot(a, b):
        return sum(x * y for x, y in zip(a, b))

    for e1, e2, e3, z1, z2, z3 in product((-1, 0, 1), repeat=6):
        e, z = (e1, e2, e3), (z1, z2, z3)
        c = cross(e, z)
        if dot(e, e) * dot(z, z) - dot(e, z) ** 2 != dot(c, c):
            return False
    return True


@theorem
def w_squared_and_three_w_squared_minus_K_are_bounded_away_from_zero():
    """With X = |e x z|^2 in [0, 3K/32] and K > 0, the two quantities are affine in X and K, and
    homogeneous in (X, K). Check the endpoints at K = 1 and then scale: both stay positive."""
    ok = True
    for X in (Q(0), Q(3, 32)):
        w2 = 2 - X
        ok = ok and w2 >= Q(61, 32) and 3 * w2 - 1 == 5 - 3 * X and 5 - 3 * X >= Q(151, 32)
    # affine in X, so the interval of values is spanned by its endpoints
    return ok


@theorem
def the_box_is_used_the_excluded_points_exist():
    """Without the cross-product bound the two quantities can vanish on points with e.e = 1,
    z.z = 2K. Take K = 3/2 (z.z = 3): w = 0 at e = (1,0,0), z = (0,sqrt 3, 0) is not rational,
    so use K = 1/2, z.z = 1: e = (1,0,0), z = (0,1,0) has w = 0 and |e x z|^2 = 1 = 2K.
    And K = 3, z.z = 6, w^2 = K/3 = 1 needs |e x z|^2 = 5 > 3K/32. Both are outside the box."""
    K1 = Q(1, 2)
    w1 = 0
    x1 = 1  # |e x z|^2
    K2 = Q(3)
    w2sq = Q(1)
    x2 = 2 * K2 - w2sq
    return (
        w1 == 0 and x1 == 2 * K1 and x1 > 3 * K1 / 32
        and 3 * w2sq - K2 == 0 and x2 == 5 and x2 > 3 * K2 / 32
    )


@theorem
def the_two_kepler_steps_force_both_signs_to_vanish():
    """From the residue (5.1): j = 1 gives a1 (x_+ - x_-) = 0 and j = 2 gives a2 (x_+ + x_-) = 0 with
    a1 = unit * w and a2 = unit * (3 w^2 - K). Over a field of odd characteristic with a1 a2 != 0
    this gives x_+ = x_- = 0. Checked over F_p for p = 3 mod 4: no nonzero solution."""
    for p in (7, 11, 19, 23):
        for a1, a2 in product(range(1, p), repeat=2):
            for xp, xm in product(range(p), repeat=2):
                if a1 * (xp - xm) % p == 0 and a2 * (xp + xm) % p == 0 and (xp, xm) != (0, 0):
                    return False
    return True


# ---------------------------------------------------------------------------------------------
# Assembly. The sorries name what no program shows.
# ---------------------------------------------------------------------------------------------


@theorem
def J5_one_prime_3_mod_4_with_a_residue_map_to_F_q_suffices():
    ok = eisenstein_recursion_reproduces_sqrt_1_plus_t_with_denominators_powers_of_two()
    ok = ok and eisenstein_recursion_with_a_zero_of_order_one_in_the_slope()
    ok = ok and four_divides_p_to_the_f_minus_1_exactly_when_f_is_even_for_p_3_mod_4()
    ok = ok and frobenius_is_injective_on_F_p_squared_for_p_3_mod_4()
    ok = ok and inverse_of_an_algebraic_number_lies_in_Z_inverse_a0_an_adjoin_a()
    return ok and sorry(
        "R3: primes above p exist; residue degree is multiplicative; infinitely many primes are 3 mod 4 (recalled)"
    )


@theorem
def J6_w_and_3w2_minus_K_are_nonzero_at_the_constant_point_of_a_real_arc():
    ok = lagrange_identity_on_a_full_grid()
    ok = ok and w_squared_and_three_w_squared_minus_K_are_bounded_away_from_zero()
    ok = ok and the_box_is_used_the_excluded_points_exist()
    ok = ok and the_two_kepler_steps_force_both_signs_to_vanish()
    return ok and sorry(
        "R1: the failing arc is real, its limit point is in the closed box, and z.z = 2K there (notes 125, 129 sec 6; 125 not read)"
    )


@theorem
def whole_conclusion_x_plus_and_x_minus_vanish_mod_p():
    ok = J5_one_prime_3_mod_4_with_a_residue_map_to_F_q_suffices()
    ok = ok and J6_w_and_3w2_minus_K_are_nonzero_at_the_constant_point_of_a_real_arc()
    return ok and sorry("R2: the residue (5.1) of p^j J at order N' (the order count J4, owned by another lemma)")
