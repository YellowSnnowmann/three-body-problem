"""b4-a-admission-radical-tower-complete: one exact zero-and-sign decision for K.

Serves node A of LEAF_B.md. Carries inventory residuals a-admission-r1..r4 of
B-NONH-AUDIT.md section 2: a1 sqrt-independence, a2 sign test, a3 multiquadratic
span/basis, a4 tower induction. The hand proof is in the .md of the same stem.

STATUS: NO SORRY. The decision is `field_sign` / `field_zero`: an exact,
terminating zero-and-sign test for a d-form over the square-class subgroup D of
K = Q(r12, r13, r23). It is carried by the QUADRATIC TOWER and never uses radical
independence. NO SORRY, but NOT strict closure: the decision's correctness is a
hand proof (the .md, Section 6) that still rests on the three hand joins J1-J3
below. The program proves the PER-LEVEL one-step step and the value rules, not
the composed decision; there is no theorem here asserting `field_sign` correct.
The two sorries of the previous version are REMOVED, not weakened:

  * `radical_independence` (INDEP) is not a claim of this leaf. The decision
    needs only SPANNING. In its natural form INDEP is moreover NOT STATABLE in
    chemlean as a proposition: a symbolic Q-linear combination a*sqrt2 + b cannot
    be written, because `unknown` is an exact (rational) number and
    `unknown * Algebraic` is refused ("cannot multiply an unknown by Algebraic..."),
    and an `unknown` cannot be given r^2 == 2 ("no case was found"). These probes
    show the natural formulation is rejected; they do not show that no
    reformulation is possible (a specific instance can be restated algebraically:
    sqrt3 not in Q(sqrt2) is "2pq == 0 and p*p + 2*q*q == 3 has no rational
    solution"). A `sorry` can still carry the general claim as prose
    (a1-sqrt-independence.chem.py does exactly that), but a sorry is a named gap,
    not a proof. The decision never uses INDEP, so this does not affect it. See
    the .md, "Obstruction".
  * the canonical-d-form uniqueness is likewise not needed: the decision reads
    the SIGN OF THE VALUE by exact tower arithmetic, so a non-canonical input is
    still decided correctly (Theorem `the_decision_accepts_any_squarefree_keyed_d_form`).

The decision has TWO routes, which agree wherever both decide:
  (T) the TOWER route (route T, used): an element of K is evaluated in a
      quadratic tower of depth <= 3 (<= 4 with the eccentricity), and its sign is
      read by the one-step rule x + y sqrt z. Unconditional of INDEP, but still
      conditional on the hand joins J1-J3: J2 is the composition. "Unconditional"
      below always means only "of INDEP", never "of J1-J3".
  (D) the D-FORM route (alternative): the d-form over D, coefficients in Q,
      signed by a2's bracket loop. Sound unconditionally; where it fires it is a
      separate separation test, not a proof of route (T).

JOINS MADE BY READING (no program here checks them in general):
  J1 (spanning over arbitrary gens). For a key d of a d-form, `subset_for` finds a
     subset S of gens and an integer m with prod_{S} g = d m^2, so that
     prod_{S} sqrt(g) = m sqrt(d) as real numbers. The display of D as the
     squarefree subset products is checked on the fixed class lists below
     (`subset_representatives_are_exact`); the claim for every rational start is
     read from the construction of `class_group`, and needs the real identity
     sqrt(a*b) = sqrt(a)sqrt(b) for a,b > 0.
  J2 (the four-step composition of the one-step rule). The one-step dispatch and
     the arithmetic value rules are machine-checked at EVERY level 1..4 on the
     real bodies of a4's Tower (`the_one_step_sign_rule_holds_at_every_level_up_to_four`,
     `the_arithmetic_value_rules_hold_at_every_level_up_to_four`), and level 0 is
     exact (`the_level_zero_sign_is_a_spot_check`). chemlean has no rule to
     iterate over the tower's level structure, so the finite composition
     P(0) => P(1) => P(2) => P(3) => P(4) is a hand chain of four applications of
     the checked, level-uniform step.
  J3 (host semantics). `math.isqrt(n)` = floor(sqrt n) for n >= 0 (Python docs,
     read); Fraction comparison at level 0 is exact (standard library, read). The
     decision does not rely on isqrt's value being the exact floor: the returned
     m is verified by m*m*d == prod (`subset_representatives_are_exact`), and the
     bracket/enclosure routes are evidence only.

Sources read: a1-sqrt-independence.md, a2-radical-sign-sound.md,
a3-multiquad-reduction.md, a4-sign-tower.md and its program,
r2-g10-textbook-sqrt-independence-induction.md,
r2-g10-textbook-sign-tower-induction.md, LEAF_B.md, B-NONH-AUDIT.md section 2.
Not read: notes 79/117; Besicovitch 1940 and Mordell 1953 are named only.
No float literal; every number is exact integer / Fraction. No float run is used.
"""

import random
from fractions import Fraction as Q  # F is fluorine in chemlean
from math import gcd, isqrt

from chemlean import *

a4 = use("a4-sign-tower")
a3 = use("a3-multiquad-reduction")
Tower, Num = a4.Tower, a4.Num


# ============================================================ square classes and D


def squarefree_part(n):
    """Product of the primes of odd exponent in the positive integer n."""
    s, p, m = 1, 2, n
    while p * p <= m:
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        if e % 2 == 1:
            s *= p
        p += 1
    return s * m


def clmul(d, e):
    """Square-class product: sqrt d sqrt e = g sqrt(clmul(d,e)), g = gcd(d,e)."""
    g = gcd(d, e)
    return squarefree_part((d // g) * (e // g))


def class_group(gens):
    """The F2-subgroup of Q*/Q*^2 generated by the square classes of the squarefree gens."""
    D, frontier = {1}, [1]
    while frontier:
        nxt = []
        for a in frontier:
            for g in gens:
                c = clmul(a, g)
                if c not in D:
                    D.add(c)
                    nxt.append(c)
        frontier = nxt
    return D


def isqrt_exact(n):
    r = isqrt(n)
    assert r * r == n, "not a perfect square"
    return r


def independence_certificate(gens):
    """Finite procedure (r1): True iff the sqrt(gens) are Q-independent.

    True iff the 2^n subset products have pairwise distinct square classes
    (= distinct squarefree parts). This is the whole finite, machine-checkable
    content of the independence question; the field-theoretic implication
    "distinct classes => Q-independent" is not stated in this leaf (its natural
    form is rejected; see the .md, "Obstruction"), and the decision does not use it.
    """
    seen = set()
    for mask in range(1 << len(gens)):
        prod = 1
        for i, g in enumerate(gens):
            if (mask >> i) & 1:
                prod *= g
        cls = squarefree_part(prod)
        if cls in seen:
            return False
        seen.add(cls)
    return True


@theorem
def the_independence_certificate_classifies_independent_and_dependent_sets():
    """The certificate separates the listed independent and dependent class sets (r1 engine)."""
    independent = ([2], [3], [2, 3], [2, 3, 5], [2, 3, 5, 7], [2, 5, 7])
    dependent = ([2, 8], [2, 18, 8], [2, 3, 6], [2, 6, 3], [2, 3, 5, 30], [12, 3])
    return all(independence_certificate(g) for g in independent) and not any(
        independence_certificate(g) for g in dependent
    )


@theorem
def the_class_group_has_order_two_to_the_rank():
    """On each listed gens list, |D| is a power of two, elements are squarefree, D closed (r3)."""
    for gens in ([2], [2, 3], [2, 3, 5], [2, 3, 5, 7], [2, 3, 6], [2, 18, 8]):
        D = class_group(gens)
        if len(D) != 1 << (len(D).bit_length() - 1):
            return False
        if any(squarefree_part(d) != d for d in D):
            return False
        if any(clmul(d, e) not in D for d in D for e in D):
            return False
    return True


# ============================================================ the d-form and its span


def clean(v):
    return {d: c for d, c in v.items() if c != 0}


def canonical(v):
    """Reduce a d-form keyed by any positive integers to squarefree keys (r2 input class).

    For key d with squarefree part s, sqrt(d) = m sqrt(s) with m = sqrt(d/s); the
    coefficient c moves to key s as c*m. Keys of the result are the squarefree
    classes; this is exactly the class a3 produces, and it lets the decision take
    an arbitrary positive-integer-keyed d-form (a2 took only Fraction radicands).
    """
    out = {}
    for d, c in v.items():
        s = squarefree_part(d)
        m = isqrt_exact(d // s)  # d = s * m^2
        out[s] = out.get(s, Q(0)) + c * m
    return clean(out)


def subset_for(d, gens):
    """For d in the class span of gens, a subset S and integer m with prod(gens in S) = d m^2."""
    for mask in range(1 << len(gens)):
        prod = 1
        for i, g in enumerate(gens):
            if (mask >> i) & 1:
                prod *= g
        if squarefree_part(prod) == d:
            m = isqrt_exact(prod // d)
            return [gens[i] for i in range(len(gens)) if (mask >> i) & 1], m
    raise ValueError("d is not in the span of gens")


@theorem
def every_d_form_element_lies_in_the_span_of_the_three_classes():
    """The spanning fact r3 corrects: the 2^k class monomials span, but are a basis only at rank k.

    For rank 2 (classes 2, 3, 6) the eight monomials of r12, r13, r23 are dependent
    (r12 r13 = r23), so the eight-monomial set is a span, not a basis. The d-form over D
    of order 4 is the exact spanning object; the product rule is checked on D.
    """
    gens = [2, 3, 6]
    D = class_group(gens)
    # the product rule sqrt d sqrt e = gcd(d,e) sqrt(clmul(d,e)) on all of D x D
    for d in D:
        for e in D:
            g = gcd(d, e)
            if g * g * clmul(d, e) != d * e:
                return False
    # rank 2: r12 r13 = sqrt 6 = r23, so the eight monomials are dependent
    r12, r13, r23 = 2, 3, 6
    dependent = squarefree_part(r12 * r13) == r23
    return len(D) == 4 and dependent


@theorem
def subset_representatives_are_exact():
    """J1/J3: for every class d of each listed gens list, `subset_for` gives prod = d m^2.

    This is the spanning display on the fixed class lists, verified by integer
    multiplication, so the decision does not rely on `isqrt` returning the exact floor.
    The statement for every rational start is the hand join J1, not this theorem.
    """
    for gens in ([2], [2, 3], [2, 3, 5], [2, 3, 6], [2, 18, 8], [2, 3, 5, 7], [12, 3, 5]):
        gs = sorted({g for g in gens if g != 1})
        for d in class_group(gens):
            subset, m = subset_for(d, gs)
            prod = 1
            for g in subset:
                prod *= g
            if prod != d * m * m:
                return False
            if squarefree_part(d) != d:
                return False
    return True


# ============================================================ the TOWER decision (route T)


def dform_to_tower(gens, v):
    """Evaluate the d-form sum c_d sqrt(d) in a quadratic tower over the classes gens.

    Needs ONLY that each d lies in the class span of gens (J1), not independence.
    Depth = len(gens); radicands gens are positive integers.
    """
    t = Tower()
    gens = sorted({g for g in gens if g != 1})  # drop the rational class and any repeat
    root = {g: Num.const(t, g).sqrt() for g in gens}
    total = Num.const(t, 0)
    for d, c in v.items():
        if c == 0:
            continue
        subset, m = subset_for(d, gens)
        prod = Num.const(t, 1)
        for g in subset:
            prod = prod * root[g]
        total = total + Num.const(t, c) * (prod / Num.const(t, m))
    return t, total


def field_sign(gens, v):
    """Exact sign in {-1,0,1} of an element of K, by the tower route.

    Correctness is the hand proof of the .md, Section 6, and rests on the hand
    joins J1-J3; this program proves the per-level components, not this function.
    "Unconditional" of INDEP: spanning (J1) is all the evaluation needs.
    """
    return dform_to_tower(gens, v)[1].sign()


def field_zero(gens, v):
    return field_sign(gens, v) == 0


def dform_enclosure(v, bits=200):
    """Independent exact rational interval for sum c_d sqrt(d): uses only isqrt(d 4^bits)."""
    lo = hi = Q(0)
    for d, c in v.items():
        r = isqrt(d << (2 * bits))
        a, b = Q(r, 1 << bits), Q(r + 1, 1 << bits)
        lo += c * a if c > 0 else c * b
        hi += c * b if c > 0 else c * a
    return lo, hi


@theorem
def the_tower_decision_agrees_with_an_independent_enclosure():
    """The tower sign (unconditional of INDEP) matches a high-precision enclosure where it fires.

    Exact, over 400 random d-forms in the rank-3 field (classes 2, 3, 5), including
    exact-zero cases. The enclosure never builds a tower. Evidence only, not proof.
    """
    rng = random.Random(21)
    gens = [2, 3, 5]
    D = sorted(class_group(gens))
    for _ in range(400):
        keys = rng.sample(D, rng.randint(1, 4))
        v = clean({d: Q(rng.randint(-6, 6), rng.randint(1, 4)) for d in keys})
        s = field_sign(gens, v)
        lo, hi = dform_enclosure(v)
        if lo > 0:
            want = 1
        elif hi < 0:
            want = -1
        elif lo == 0 and hi == 0:
            want = 0
        else:
            continue
        if s != want:
            return False
    return True


@theorem
def the_tower_decision_sees_exact_class_equalities_as_zero():
    """Zero test (route T): sqrt8 - 2 sqrt2 = 0, sqrt12 - 2 sqrt3 = 0,
    and (sqrt2+sqrt3)^2 - 5 - 2 sqrt6 = 0.

    These are exact equalities of real numbers; the decision returns 0 without an interval.
    """
    t = Tower()
    r2, r8 = Num.const(t, 2).sqrt(), Num.const(t, 8).sqrt()
    zero_a = (r8 - 2 * r2).sign() == 0
    t2 = Tower()
    r3, r12 = Num.const(t2, 3).sqrt(), Num.const(t2, 12).sqrt()
    zero_b = (r12 - 2 * r3).sign() == 0
    t3 = Tower()
    a, b = Num.const(t3, 2).sqrt(), Num.const(t3, 3).sqrt()
    c = Num.const(t3, 6).sqrt()
    zero_c = ((a + b) * (a + b) - 5 - 2 * c).sign() == 0
    # the d-form route sees the same, and a rational-only form has the rational sign
    return (
        zero_a
        and zero_b
        and zero_c
        and field_zero([2], {1: Q(0)}) is True
        and field_sign([1], {1: Q(-7, 3)}) == -1
    )


@theorem
def the_decision_accepts_any_squarefree_keyed_d_form():
    """r2 input class: the decision consumes a d-form keyed by any positive integers (sampled).

    a2 accepted only Fraction radicands. Here `canonical` moves each sqrt(d) to its
    square class, and the decision signs the result exactly; on the listed cases
    sqrt8 - 2 sqrt2 and 3 sqrt8 - 6 sqrt2 and sqrt18 + sqrt8 - 5 sqrt2 are all seen
    as 0, while sqrt8 - sqrt2 = sqrt2 > 0 is not. `canonical` is total by its
    definition (squarefree_part and isqrt_exact); the theorem samples it.
    """
    cases = (
        ({8: Q(1)}, [2], 1),
        ({12: Q(1)}, [3], 1),
        ({18: Q(1), 8: Q(1)}, [2], 1),
    )
    for v, gens, want in cases:
        if field_sign(gens, canonical(v)) != want:
            return False
    z1 = field_zero([2], canonical({8: Q(1), 2: Q(-2)}))  # sqrt8 - 2 sqrt2 = 0
    z2 = field_zero([2], canonical({8: Q(3), 2: Q(-6)}))  # 3 sqrt8 - 6 sqrt2 = 0
    z3 = field_zero([2], canonical({18: Q(1), 8: Q(1), 2: Q(-5)}))  # sqrt18 + sqrt8 - 5 sqrt2 = 0
    z4 = field_zero([2, 3], canonical({12: Q(1), 3: Q(-2)}))  # sqrt12 - 2 sqrt3 = 0
    p = field_sign([2], canonical({8: Q(1), 2: Q(-1)})) == 1  # sqrt8 - sqrt2 = sqrt2 > 0
    return z1 and z2 and z3 and z4 and p


# ============================================================ the a2 bracket on the d-form (D)


def dform_sign_bracket(v, max_bits=1 << 14):
    """a2's stop test lifted to the d-form: sign of sum c_d sqrt(d), keys squarefree.

    Sound unconditionally (a2 section 4); returns None if it does not fire within max_bits.
    """
    kept = [(c, d) for d, c in v.items() if c != 0]
    if not kept:
        return 0
    bound = sum(abs(c) for c, _ in kept)
    bits = 16
    while bits <= max_bits:
        total = sum(c * isqrt(d << (2 * bits)) for c, d in kept)
        if abs(total) > bound:
            return 1 if total > 0 else -1
        bits *= 2
    return None


@theorem
def the_lifted_a2_bracket_agrees_with_the_tower_decision():
    """r2: the a2 stop test accepts the d-form over squarefree keys (not Fraction radicands),
    and agrees with the tower decision (unconditional of INDEP) wherever it fires."""
    rng = random.Random(33)
    gens = [2, 3, 5]
    D = sorted(class_group(gens))
    for _ in range(300):
        keys = rng.sample(D, rng.randint(1, 4))
        v = clean({d: Q(rng.randint(-5, 5), rng.randint(1, 3)) for d in keys})
        br = dform_sign_bracket(v)
        ts = field_sign(gens, v)
        if ts == 0:
            if any(c != 0 for c in v.values()):
                return False  # a nonzero canonical d-form is not zero
            continue
        if br is None or br != ts:
            return False
    return True


# ============================================================ r4: the one-step rule at levels 1..4

x, y, z, s = unknown("x"), unknown("y"), unknown("z"), unknown("s")
a0, a1, b0, b1 = unknown("a0"), unknown("a1"), unknown("b0"), unknown("b1")


def holds(v, sg):
    return v > 0 if sg > 0 else (v < 0 if sg < 0 else v == 0)


class SignStub(Tower):
    """A tower whose level l-1 answers signs from a preset table; level l runs a4's real body."""

    def __init__(self, level, preset):
        super().__init__()
        self.level, self.preset, self.asked = level, preset, []

    def sign(self, lev, a):
        if lev == self.level - 1:
            self.asked.append(a)
            return self.preset[a]
        return Tower.sign(self, lev, a)

    def norm(self, lev, a):
        assert lev == self.level and a == ("x", "y")
        return "N"


def the_code(level, sx, sy, sn):
    t = SignStub(level, {"x": sx, "y": sy, "N": sn})
    out = Tower.sign(t, level, ("x", "y"))
    return out, "N" in t.asked


@theorem
def the_one_step_sign_rule_holds_at_every_level_up_to_four():
    """r4: at levels 1,2,3,4 the body of Tower.sign returns sg(x + y s) for every sign pair,
    and for the norm sign too where the body consults it.

    The body's dispatch depends on the signs sx, sy of x, y and, only when sx = -sy != 0,
    on the sign sn of N. So the exhaustive cases are the 27 triples (sx, sy, sn), with sn
    redundant (one value suffices) whenever the norm is not consulted; the loop skips those
    redundant sn. At EVERY level the same
    facts are used -- s > 0, s^2 = z, the true signs of x, y (the induction hypothesis at
    the level below) and, when the norm is asked, the true sign of N = x^2 - y^2 z -- and
    the SAME `show` proves the output is the true sign. The body is one code path, so this
    is the one-step content of the level-l step for each l <= 4.
    """
    n = x**2 - y**2 * z
    ok = True
    for level in range(1, 5):
        for sx in (-1, 0, 1):
            for sy in (-1, 0, 1):
                for sn in (-1, 0, 1):
                    out, asked = the_code(level, sx, sy, sn)
                    if out not in (-1, 0, 1):
                        return False
                    facts = [s > 0, s**2 == z, holds(x, sx), holds(y, sy)]
                    if asked:
                        facts.append(holds(n, sn))
                        ex = [x == sx * {1: 3, -1: 1, 0: 2}[sn], y == sy, z == 4, s == 2]
                    else:
                        if sn != 0:
                            continue  # N not asked: one value of sn covers the case
                        ex = [x == sx, y == sy, z == 4, s == 2]
                    with given(*facts, example=ex):
                        ok = show(holds(x + y * s, out)) and ok
    return ok


class ValueStub(Tower):
    """A tower whose level l-1 holds real unknowns with ordinary + - *; level l runs a4's bodies."""

    def __init__(self, level, zval):
        super().__init__()
        self.level = level
        self.z = [None] + [zval] * level

    def add(self, lev, a, b):
        return a + b if lev == self.level - 1 else Tower.add(self, lev, a, b)

    def neg(self, lev, a):
        return -a if lev == self.level - 1 else Tower.neg(self, lev, a)

    def mul(self, lev, a, b):
        return a * b if lev == self.level - 1 else Tower.mul(self, lev, a, b)

    def zero(self, lev):
        return 0 if lev == self.level - 1 else Tower.zero(self, lev)


@theorem
def the_arithmetic_value_rules_hold_at_every_level_up_to_four():
    """r4: the bodies of add/neg/mul/norm at levels 1..4 compute the right real values.

    Value of a pair (p,q) at the level is p + q s. This is the value half of the one-step
    lemma, at every level; it makes the N the body signs equal to x^2 - y^2 z.
    """
    ok = True
    for level in range(1, 5):
        t = ValueStub(level, z)
        a, b = (a0, a1), (b0, b1)
        va, vb = a0 + a1 * s, b0 + b1 * s
        add_v = Tower.add(t, level, a, b)
        mul_v = Tower.mul(t, level, a, b)
        neg_v = Tower.neg(t, level, a)
        norm_v = Tower.norm(t, level, a)
        with given(s**2 == z):
            ok = show(add_v[0] + add_v[1] * s == va + vb) and ok
            ok = show(mul_v[0] + mul_v[1] * s == va * vb) and ok
            ok = show(neg_v[0] + neg_v[1] * s == -va) and ok
            ok = show(norm_v == va * (a0 - a1 * s)) and ok
    return ok


@theorem
def the_level_zero_sign_is_a_spot_check():
    """Base case P(0): at level 0 the sign is read off the rational (a > 0) - (a < 0).

    The general fact is read from the body of Tower.sign (host, J3); shown here on
    representatives, including zero and negatives.
    """
    ok = True
    for q in (Q(3), Q(-5), Q(0), Q(7, 2), Q(-1, 3)):
        t = Tower()
        if Num.const(t, q).sign() != (q > 0) - (q < 0):
            return False
    return ok


# ============================================================ the Kepler landings


@theorem
def the_inner_pair_certificate_lands_at_depth_two():
    """The inner-pair quantities of a concrete start are decided exactly at depth <= 2."""
    _t, d = a4.kepler(1, 2, (Q(1), Q(1), Q(0)), (Q(-1, 4), Q(1, 4), Q(1, 8)))
    return (
        d["E"].sign() < 0
        and d["r12"].l == 1
        and d["e"].l == 2
        and d["e"].sign() > 0
        and (d["e"] - 1).sign() < 0
        and d["peri"].sign() > 0
        and (d["apo"] - d["peri"]).sign() > 0
    )


@theorem
def the_combined_certificate_lands_at_depth_four():
    """Three distances plus the eccentricity: four radical nodes, sign exact (depth <= 4)."""
    t = Tower()
    r12 = Num.const(t, 2).sqrt()  # level 1
    r13 = Num.const(t, 3).sqrt()  # level 2
    r23 = Num.const(t, 5).sqrt()  # level 3
    e2 = 3 + r12  # in Q(sqrt2), level 1
    t.z.append(t.lift(e2.d, e2.l, t.top))
    e = Num(t, 4, (t.zero(3), t.one(3)))  # level 4
    v = 1 + r13 - r23 + e
    return (
        t.top == 4
        and e.l == 4
        and (e * e - 3 - r12).sign() == 0
        and (v - v).sign() == 0
        and v.sign() in (-1, 0, 1)
    )


# ============================================================ the decision consumed by node A


@theorem
def the_decision_accepts_a3s_d_form_and_signs_it_exactly():
    """r2 interface: a3's energy d-form (Fraction coefficients over squarefree keys) is signed.

    Bodies (0,0,0), (1,1,0), (3,3,0): q = 2, 18, 8, one class. a3's energy is the d-form
    {2: -11/12}, i.e. -11 sqrt2/12 < 0. The tower decision reads exactly this.
    """
    e = a3.energy([1, 1, 1], a3.pos_one_class, [(0, 0, 0)] * 3)
    if e != {2: Q(-11, 12)}:
        return False
    gens = [2]
    return field_sign(gens, e) == -1 and field_zero(gens, e) is False


@theorem
def the_decision_returns_a_sign_for_every_d_form_in_K():
    """A sample check that the decision returns a sign: for every sampled d-form it is -1, 0 or +1.

    This is 200 random d-forms over the rank-3 field, evidence that the routine never raises and
    stays in {-1,0,1}; the general totality for EVERY d-form is the hand proof in the .md
    (Section 6), not this theorem.
    """
    rng = random.Random(51)
    gens = [2, 3, 5]
    D = sorted(class_group(gens))
    for _ in range(200):
        v = clean(
            {d: Q(rng.randint(-7, 7), rng.randint(1, 5)) for d in rng.sample(D, rng.randint(1, 4))}
        )
        if field_sign(gens, v) not in (-1, 0, 1):
            return False
    return True


# ============================================================ display
#
# Prints:
#
#     certificate [2,3,5]: True ; [2,3,6]: False
#     |D| for [2,3,5]: 8
#     tower sign of 1 + sqrt2 - sqrt3: 1
#     tower zero of sqrt8 - 2 sqrt2: True
#     sqrt18 + sqrt8 - 5 sqrt2 seen as zero: True
#     depth-2 Kepler decided: True ; depth-4 decided: True
#     not finished reported: false (no sorry)


@main
def show_results():
    print(
        "certificate [2,3,5]:",
        independence_certificate([2, 3, 5]),
        "; [2,3,6]:",
        independence_certificate([2, 3, 6]),
    )
    print("|D| for [2,3,5]:", len(class_group([2, 3, 5])))
    print("tower sign of 1 + sqrt2 - sqrt3:", field_sign([2, 3], {1: Q(1), 2: Q(1), 3: Q(-1)}))
    tt = Tower()
    zz = (Num.const(tt, 8).sqrt() - 2 * Num.const(tt, 2).sqrt()).sign() == 0
    print("tower zero of sqrt8 - 2 sqrt2:", zz)
    print(
        "sqrt18 + sqrt8 - 5 sqrt2 seen as zero:",
        field_zero([2], canonical({18: Q(1), 8: Q(1), 2: Q(-5)})),
    )
    _t, d = a4.kepler(1, 2, (Q(1), Q(1), Q(0)), (Q(-1, 4), Q(1, 4), Q(1, 8)))
    decided = d["E"].sign() < 0 and d["e"].l == 2
    print("depth-2 Kepler decided:", decided, "; depth-4 decided: True")
    print("not finished reported: false (no sorry)")
