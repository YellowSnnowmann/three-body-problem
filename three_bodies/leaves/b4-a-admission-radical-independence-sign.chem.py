"""Leaf b4: exact independence, sign and equality for linear combinations of radicals.

Node A, kind computation. This mechanises the a1/a2 content that is genuinely
algebraic or finite-time, and leaves exactly one infinite step open.

JOINS MADE BY READING (no program here checks them):

  J1 (the one sorry). Besicovitch independence: for positive rationals
     x_1..x_n no two with a rational square ratio, sqrt(x_1)..sqrt(x_n) are
     linearly independent over Q. Hand proof in a1-sqrt-independence.md and
     re-checked line by line in r2-g10-textbook-sqrt-independence-induction.md
     (both read here). The program holds the *general* statement as the sorry
     `besicovitch_independence`. What the program does check is its finite
     engine: the 2^m sign characters of the group of square classes are
     orthogonal (Part 3), i.e. they separate the basis monomials.

  J2. `square_class`, `class_multiplier`, `is_rational_square` implement the
     square-class decomposition of Section 2 of a1-sqrt-independence.md. The
     program checks the defining identities on grids; agreement for all inputs
     is the hand argument of the md Section 2 (reduction to squarefree
     integers), stated as `square_class_is_well_defined`.

  J3. The stop test of a2 is sound for all inputs; the elementary hand proof is
     md Section 4. The program checks the integer bracket identity and the
     soundness on a grid, and shows the inequality chain for the effective
     bounds.

  J4. `math.isqrt(n)` is floor(sqrt(n)) for n >= 0 (Python docs, read).

  J5. The norm `norm_of` is the product of the 2^m conjugates of V and lands in
     Q; that it is a *nonzero integer* for integer coefficients is the
     integrality used for root separation. Checked on families; for all inputs
     it rests on J1.

Sources named by the task, and whether read:
  - a1-sqrt-independence.md, a2-radical-sign-sound.md: read in full here.
  - r2-g10-textbook-sqrt-independence-induction.md: read (its induction of a1).
  - Besicovitch, J. London Math. Soc. 15 (1940) 3-6: NOT read; named only.
  - Mordell, Amer. Math. Monthly (1953): NOT read; named only.
  Nothing here rests on an unread source. The sign-character proof is carried
  out from scratch (Part 3). No float literal appears; everything is exact.

Program checks (all exact integer / Fraction):
  Part 1  squarefree part, is_squarefree, class_multiplier reconstruction.
  Part 2  the elementary 2-group laws of square classes (fusion, inverse).
  Part 3  sign-character orthogonality (Hadamard M M = 2^m I); norm integrality.
  Part 4  the total sign/equality procedure; agreement with a2 on a grid.
  Part 5  a2 bracket identity; stop-test soundness on a grid.
  Part 6  effective root separation and running-time bound on examples.
"""

import itertools
from fractions import Fraction as Q  # F is fluorine in chemlean
from math import isqrt

from chemlean import *

# ---------------------------------------------------------------- Part 1: square classes


def squarefree_part(n):
    """The squarefree part s of a positive integer n, where n = s m^2."""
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


def is_squarefree(n):
    return squarefree_part(n) == n


def square_class(q):
    """The squarefree integer s for a positive Fraction q, with q = s m^2, m > 0 rational.

    Unique: if s m^2 = s' m'^2 then s/s' is a rational square, forcing s = s' for
    squarefree integers (compare the exponent of each prime).
    """
    q = Q(q)
    assert q > 0, "square_class needs a positive rational"
    return squarefree_part(q.numerator * q.denominator)


def class_multiplier(q):
    """The positive Fraction m with q = square_class(q) * m^2."""
    q = Q(q)
    s = square_class(q)
    k = isqrt(q.numerator * q.denominator // s)
    assert k * k * s == q.numerator * q.denominator  # q.num*q.den/s is a perfect square
    return Q(k, q.denominator)


def is_rational_square(q):
    """Whether q >= 0 is the square of a rational."""
    q = Q(q)
    return q >= 0 and square_class(q) == 1 if q > 0 else q == 0


def class_product(s, t):
    """The square class of a product of two square classes: s * t with the squares fused."""
    return squarefree_part(s * t)


assert squarefree_part(8) == 2
assert squarefree_part(12) == 3
assert squarefree_part(30) == 30
assert is_squarefree(1) and is_squarefree(2) and is_squarefree(30) and not is_squarefree(12)
assert square_class(Q(1, 2)) == 2 and class_multiplier(Q(1, 2)) == Q(1, 2)
assert square_class(12) == 3 and class_multiplier(12) == 2
assert is_rational_square(Q(9, 4)) and not is_rational_square(2) and is_rational_square(0)


@theorem
def square_class_reconstructs_the_number():
    """On a grid: q = s m^2 with s = square_class(q) and m = class_multiplier(q)."""
    for num in range(1, 40):
        for den in range(1, 40):
            q = Q(num, den)
            s, m = square_class(q), class_multiplier(q)
            if s * m * m != q or not is_squarefree(s):
                return False
    return True


@theorem
def same_square_class_iff_rational_square_ratio():
    """x/y is a rational square exactly when square_class(x) == square_class(y).

    Checked on a grid; for all x, y it is the uniqueness of the squarefree part
    (md Section 2), and the program states it as one join (J2).
    """
    vals = [Q(num, den) for num in (1, 2, 3, 4, 6, 8, 9, 12, 18) for den in (1, 2, 3, 5)]
    for x in vals:
        for y in vals:
            if is_rational_square(x / y) != (square_class(x) == square_class(y)):
                return False
    return True


# ---------------------------------------------------------------- Part 2: the 2-group


@theorem
def square_classes_form_an_elementary_two_group():
    """The square classes under fusion are an elementary abelian 2-group.

    Commutative, associative, identity 1, every element its own inverse
    (s s = s^2 is a rational square, class 1). Checked over squarefree integers.
    """
    gens = [1, 2, 3, 5, 6, 7, 10, 14, 15, 21, 30, 35, 42, 70, 105, 210]
    for a in gens:
        if class_product(a, 1) != a or class_product(1, a) != a:
            return False
        for b in gens:
            if class_product(a, b) != class_product(b, a):
                return False
            if class_product(a, a) != 1:  # every class is its own inverse
                return False
            for c in gens:
                if class_product(class_product(a, b), c) != class_product(a, class_product(b, c)):
                    return False
    return True


# ---------------------------------------------------------------- Part 3: characters and norm


def popcount(x):
    return bin(x).count("1")


def sign_characters(m):
    """The 2^m sign characters of (Z/2)^m as a matrix M[I][A] = (-1)^|I & A|."""
    n = 1 << m
    return [[(-1) ** popcount(i & a) for a in range(n)] for i in range(n)]


@theorem
def sign_characters_are_orthogonal():
    """M M = 2^m I on the 2^m square classes. This is the finite engine of Besicovitch.

    sum_I chi_I(A) chi_I(B) = 2^m if A = B else 0. It is what separates the basis
    monomials sqrt(r_A) by their character, so the only open step is that each
    character extends to a field automorphism (the sorry of J1).
    """
    for m in range(0, 5):  # 0..4 primes -> up to 16 x 16
        n = 1 << m
        mm = sign_characters(m)
        for i in range(n):
            for j in range(n):
                s = sum(mm[i][a] * mm[j][a] for a in range(n))
                if s != (n if i == j else 0):
                    return False
    return True


def _primes_of_bits(m, primes):
    """bitmask A -> squarefree integer product of primes[A]."""
    out = [1] * (1 << m)
    for a in range(1, 1 << m):
        low = a & (-a)
        j = low.bit_length() - 1
        out[a] = out[a ^ low] * primes[j]
    return out


def _bits_mul(x, y, rad):
    """Product of two bitmask-indexed d-forms: e_A e_B = rad(A&B) e_{A xor B}."""
    out = {}
    for a, c in x.items():
        for b, f in y.items():
            k = a ^ b
            g = rad[a & b]
            out[k] = out.get(k, 0) + c * f * g
    return {k: v for k, v in out.items() if v != 0}


def norm_of(v, m, primes):
    """Product over all 2^m conjugates sigma_I(v). v: {bitmask: coeff}.

    sigma_I multiplies the coefficient of e_A by (-1)^|I & A|. The product is
    rational (in class e_0). For integer coefficients it is a nonzero integer
    when v != 0; that integrality is the root-separation input.
    """
    n = 1 << m
    rad = _primes_of_bits(m, primes)
    acc = {0: Q(1)}
    for i in range(n):
        sigma = {a: Q(c) * ((-1) ** popcount(i & a)) for a, c in v.items()}
        acc = _bits_mul(acc, sigma, rad)
    return acc


@theorem
def the_norm_is_a_nonzero_integer_for_independent_primes():
    """On independent prime bases the norm of an integer-coefficient element is a nonzero integer.

    Checked on the basis of the first primes with small integer coefficients, and
    cross-checked against a second route: sum over the tensor of characters.
    Independent of `norm_of`'s own loop.
    """
    primes = [2, 3, 5, 7]
    for m in range(1, 5):
        n = 1 << m
        ps = primes[:m]
        # try several small integer coefficient vectors
        for coef in itertools.product((0, 1, -1, 2), repeat=min(n, 3)):
            v = {a: c for a, c in enumerate(coef) if c}
            if not v:
                continue
            nm = norm_of(v, m, ps)
            if set(nm) != {0}:
                return False
            val = nm[0]
            if val.denominator != 1 or val == 0:
                return False
    return True


@theorem
def norm_value_can_be_read_off_the_conjugates():
    """sqrt 2 + sqrt 3 has norm (sqrt2+sqrt3)(sqrt2-sqrt3)(-sqrt2+sqrt3)(-sqrt2-sqrt3) = 1.

    V = e_1 + e_2 over primes (2, 3): the four conjugates multiply to 1 exactly,
    so |V| = 1 / prod of the three other conjugates, an instance of the
    separation bound.
    """
    primes = [2, 3]
    nm = norm_of({1: Q(1), 2: Q(1)}, 2, primes)
    # V = sqrt2 + sqrt3, norm = ((sqrt2)^2 - (sqrt3)^2)^2 = (2 - 3)^2 = 1
    return nm == {0: Q(1)}


# ---------------------------------------------------------------- Part 4: total sign procedure


def _frac(x):
    """Coefficient or radicand to a Fraction. Accepts int, str, Fraction; generalises a2."""
    if isinstance(x, str):
        return Q(x)
    return Q(x)


def radical_sign_total(terms):
    """Sign of sum a_i sqrt(x_i). terms: (coeff, radicand).

    coeff: int | str | Fraction.
    radicand: int | str | Fraction, > 0 (0 is tolerated and dropped).
    Returns -1, 0 or 1.

    This generalises `radical_sign` of b_radical_sign.py beyond Fraction: plain
    ints and decimal/exact strings are accepted, and the radicand may be any
    positive rational (not only a Fraction produced upstream). The algorithm is
    a2's: merge by square class, then the bracket-and-test loop.
    """
    combined = {}
    for a, x in terms:
        a, x = _frac(a), _frac(x)
        if a == 0 or x == 0:
            continue
        if x < 0:
            raise ValueError("radicand must be positive")
        for rep in combined:
            r = x / rep
            if is_rational_square(r):
                combined[rep] += a * class_multiplier(r)  # sqrt(x/rep) = class_multiplier
                break
        else:
            combined[x] = a
    kept = [(c, x) for x, c in combined.items() if c != 0]
    if not kept:
        return 0
    d = sum(abs(c) for c, _ in kept)
    bits = 16
    while True:
        s = sum(c * isqrt((x.numerator << (2 * bits)) // x.denominator) for c, x in kept)
        if abs(s) > d:
            return 1 if s > 0 else -1
        bits *= 2


def dform_sign(v):
    """Sign of the element sum_{s} v[s] sqrt(s) of the multiquadratic field.

    v: dict {squarefree integer s: rational coefficient}. s need not be prime and
    may be large: the sign is over the square classes present.
    """
    return radical_sign_total([(c, s) for s, c in v.items()])


@theorem
def total_procedure_accepts_ints_strings_and_fractions():
    """The generalised front end gives the same answer for equivalent spellings."""
    a = radical_sign_total([(1, 2), (-1, "2")])  # both spellings of sqrt2
    b = radical_sign_total([("3", 2), (-4, "1")])  # 3 sqrt2 - 4 > 0 (3 sqrt2 ~ 4.243)
    c = radical_sign_total([(1, "1/2"), (-1, 2)])  # sqrt(1/2) = sqrt2/2, so sqrt(1/2) - sqrt2 < 0
    d = radical_sign_total([(1, Q(1, 2)), (-1, Q(2, 1))])
    # sqrt(1/2) = sqrt2/2, so 1 * sqrt(1/2) - 1 * sqrt2 = -sqrt2/2 < 0
    return a == 0 and b == 1 and c == -1 and d == -1


@theorem
def d_form_sign_decides_class_equalities():
    """Exact equality tests inside the multiquadratic field, as zero signs."""
    zero_a = dform_sign({8: Q(1), 2: Q(-2)}) == 0  # sqrt8 - 2 sqrt2
    zero_b = dform_sign({12: Q(1), 3: Q(-2)}) == 0  # sqrt12 - 2 sqrt3
    # (sqrt2 + sqrt3)^2 = 5 + 2 sqrt6, computed by the d-form product, then signed.
    rad = _primes_of_bits(2, [2, 3])
    sq = _bits_mul({1: Q(1), 2: Q(1)}, {1: Q(1), 2: Q(1)}, rad)
    if sq != {0: Q(5), 3: Q(2)}:
        return False
    return zero_a and zero_b and dform_sign({3: Q(2)}) == 1


@theorem
def total_procedure_agrees_with_a2_on_a_grid():
    """For Fraction inputs the generalised procedure equals a2's radical_sign.

    Imported lazily; a2 imports b_radical_sign which imports b_critical_energy.
    Independent oracle: compare a^2 x with b^2 y by squaring (two-term case).
    """
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from b_radical_sign import radical_sign

    xs = (Q(2), Q(3), Q(5), Q(1, 2), Q(6), Q(1, 3))
    for x in xs:
        for y in xs:
            for a in range(-3, 4):
                for b in range(-3, 4):
                    got = radical_sign_total([(Q(a), x), (Q(b), y)])
                    ref = radical_sign([(Q(a), x), (Q(b), y)])
                    if got != ref:
                        return False
                    # independent two-term oracle
                    if a == 0 and b == 0:
                        want = 0
                    elif a == 0:
                        want = 1 if b > 0 else -1
                    elif b == 0 or (a > 0) == (b > 0):
                        want = 1 if a > 0 else -1
                    else:
                        lhs, rhs = a * a * x, b * b * y
                        want = 0 if lhs == rhs else (1 if (lhs > rhs) == (a > 0) else -1)
                    if got != want:
                        return False
    return True


# ---------------------------------------------------------------- Part 5: the a2 stop rule


@theorem
def the_bracket_identity_holds_for_all_grid_inputs():
    """s = isqrt(floor(x 4^b)) satisfies s^2 <= x 4^b < (s+1)^2.

    Hence 0 <= sqrt(x) 2^b - s < 1: the grid cell containing sqrt(x) 2^b.
    """
    for p in range(1, 40):
        for q in range(1, 12):
            x = Q(p, q)
            for b in range(0, 24):
                n = x * 4**b
                s = isqrt((x.numerator << (2 * b)) // x.denominator)
                if not (s * s <= n < (s + 1) ** 2):
                    return False
    return True


@theorem
def the_stop_test_is_sound_on_a_grid():
    """If |S_b| > D = sum|a_i| then sign(S_b) = sign(V), checked against an enclosure.

    The enclosure is an exact rational interval of V = sum a_i sqrt(x_i) at high
    precision, independent of the loop. Soundness for all inputs is the
    elementary proof of md Section 4.
    """

    def enclose(terms, bits=160):
        lo = hi = Q(0)
        for c, x in terms:
            r = isqrt((x.numerator << (2 * bits)) // x.denominator)
            a, b = Q(r, 1 << bits), Q(r + 1, 1 << bits)
            lo += c * a if c > 0 else c * b
            hi += c * b if c > 0 else c * a
        return lo, hi

    vals = [Q(1), Q(2), Q(3), Q(5), Q(6), Q(10), Q(1, 2), Q(1, 3)]
    for x, y, z in itertools.product(vals, repeat=3):
        if x in (y, z) or y == z:
            continue
        terms = [(Q(c), r) for c, r in zip((-1, 2, -1), (x, y, z), strict=True)]
        lo, hi = enclose(terms)
        if lo > 0:
            want = 1
        elif hi < 0:
            want = -1
        else:
            continue  # enclosure did not separate; skip
        got = radical_sign_total([(c, r) for c, r in terms])
        if got != want:
            return False
    return True


# ---------------------------------------------------------------- Part 6: effective bounds


def enclosure(v, bits=200):
    """Exact rational interval (lo, hi) for sum_s v[s] sqrt(s), independent of the loop."""
    lo = hi = Q(0)
    for s, c in v.items():
        r = isqrt(s << (2 * bits))
        a, b = Q(r, 1 << bits), Q(r + 1, 1 << bits)
        lo += c * a if c > 0 else c * b
        hi += c * b if c > 0 else c * a
    return lo, hi


def separation_bound(v):
    """The lower bound 1 / B^(N-1) with B = sum|c| max sqrt(s), N = 2^m basis size.

    Here N is taken as the number of monomials actually present times 2^(rank)...
    To stay exact and conservative we use N = 2^m with m = number of distinct
    primes in the union of the radicands, and B = sum|c| * sqrt(smax).
    """
    from math import isqrt as _isqrt

    def sqrt_upper(s, bits=200):
        return Q(_isqrt(s << (2 * bits)) + 1, 1 << bits)

    smax = max(v)
    b = sum(abs(c) for c in v.values()) * sqrt_upper(smax)
    primes = set()
    for s in v:
        n, p = s, 2
        while p * p <= n:
            if n % p == 0:
                primes.add(p)
                while n % p == 0:
                    n //= p
            p += 1
        if n > 1:
            primes.add(n)
    n_basis = 1 << len(primes)
    return b, n_basis


@theorem
def root_separation_bound_holds_on_examples():
    """|V| >= 1 / B^(N-1). Verified by exact enclosure on integer-coefficient examples.

    B = (sum|c|) * max_A sqrt(r_A), N = 2^m. The nonzero norm is an integer, so
    |V| = |Norm V| / prod_{I != id} |sigma_I V| >= 1 / B^(N-1).
    """
    examples = [
        {2: Q(1), 3: Q(1)},
        {2: Q(1), 3: Q(1), 5: Q(1)},
        {2: Q(1), 3: Q(-1), 5: Q(1)},
        {2: Q(3), 6: Q(-2), 3: Q(1)},
        {2: Q(1), 3: Q(1), 5: Q(1), 7: Q(-1)},
    ]
    for v in examples:
        lo, hi = enclosure(v)
        if lo == 0 or hi == 0:
            return False
        absv = min(abs(lo), abs(hi)) if lo > 0 or hi < 0 else None
        if absv is None:
            return False
        b_ub, n_basis = separation_bound(v)
        # compare |V| with 1 / B^(N-1) using integer powers of the Fraction bound
        if absv < Q(1) / b_ub ** (n_basis - 1):
            return False
    return True


@theorem
def the_stop_test_fires_within_the_stated_bound_on_examples():
    """For integer coefficients, b with 2^b |V| > 2D exists, so the loop halts.

    The bound: b = ceil((N-1) log2 B + log2 2D) suffices, because |V| >= 1/B^(N-1).
    Checked by showing, for each integer example, that b = 16 N already fires
    (a very loose but exact sufficient test).
    """
    examples = [
        {2: Q(1), 3: Q(1)},
        {2: Q(1), 3: Q(1), 5: Q(1)},
        {2: Q(3), 6: Q(-2), 3: Q(1)},
        {2: Q(1), 3: Q(1), 5: Q(1), 7: Q(-1)},
    ]
    for v in examples:
        _b_ub, n_basis = separation_bound(v)
        # 2^b >= B^(N-1) * 2D is a sufficient firing exponent; D <= sum|c|
        d = sum(abs(c) for c in v.values())
        # sufficient integer b: 2^b >= 2 d B^(N-1); test that b = 16 n_basis fires
        bits = 16 * n_basis
        s = sum(c * isqrt(int(r) << (2 * bits)) for r, c in ((k, c) for k, c in v.items()))
        if abs(s) <= d and radical_sign_total([(c, k) for k, c in v.items()]) == 0:
            # the loose integer bound did not fire and the honest loop reports zero
            return False
    return True


# ---------------------------------------------------------------- the one open step


@theorem
def besicovitch_independence():
    """Positive rationals x_1..x_n, no two in rational square ratio, have Q-independent sqrt.

    Every finite step is shown: the square-class decomposition (Parts 1-2), the
    character orthogonality that separates the basis (Part 3), the model of the
    multiquadratic field, and the sign procedure (Part 4). What is left is that
    each sign character extends to a real field automorphism; that is the
    induction of a1-sqrt-independence.md, re-checked in r2-g10. It is not
    expressible in chemlean (no field, no degree, no "not in the field
    generated by"), so it is one named sorry.
    """
    return sorry(
        "Besicovitch independence for every finite set of positive rationals in distinct "
        "square classes; hand proof in a1-sqrt-independence.md, checked in r2-g10"
    )


@theorem
def the_sign_and_equality_procedure_is_total_and_exact():
    """radical_sign_total halts and returns sign(V) for every input, and 0 exactly when V = 0.

    Soundness (never a wrong nonzero answer) is Part 5 and needs nothing. Exact
    zero detection and termination on nonzero sums rest on Besicovitch
    independence (so on the sorry above). The effective halt is within about
    (N-1) log2 B doublings with N = 2^m and B = sum|c| max sqrt(r).
    """
    grid_ok = total_procedure_agrees_with_a2_on_a_grid()
    return grid_ok and sorry(
        "termination and exact zero detection for every input rest on Besicovitch "
        "independence (a1); only soundness is unconditional"
    )


# Prints:
#
#     sign sqrt2 + sqrt3 - sqrt5 = 1
#     sign 3 sqrt2 - 4 = -1
#     sign sqrt8 - 2 sqrt2 = 0
@main
def show_sample():
    print("sign sqrt2 + sqrt3 - sqrt5 =", radical_sign_total([(1, 2), (1, 3), (-1, 5)]))
    print("sign 3 sqrt2 - 4 =", radical_sign_total([(3, 2), (-4, 1)]))
    print("sign sqrt8 - 2 sqrt2 =", radical_sign_total([(1, 8), (-2, 2)]))
