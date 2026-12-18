"""Leaf A3: polynomials in inverse pair distances are exact elements of K.

Joins made by reading (no program checks them):
  J1  Lemma a1 (sqrt of pairwise non-square-ratio positive rationals are Q-independent).
      Hand proof in a1-sqrt-independence.md. It was the `sorry` below until 2026-12-17; now
      `sqrt_independence_needed_for_zero_test` calls a1's `sqrt_independence`, which states
      it for every finite set of squarefree integers (the d occurring in K) and with it the
      zero test of a1's md (the Corollary of section 1). The zero test and the claim "the
      d-form is a basis expansion" rest on it. The sign step does not.
  J2  Lemma a2 (radical_sign is sound). Hand proof in a2-radical-sign-sound.md; it rests on a1.
  J3  That `mul`, `inv_dist`, `poly` below implement the maths of a3-multiquad-reduction.md
      for all inputs is read from the md. The map key is de/gcd(d,e)^2 with coefficient
      gcd(d,e); totum cannot state gcd (see the ring-law sorry below).
  J4  The state of the other leaves (their code) is used by import of radical_sign only.
  J5  The 64 checked identities are only a pairwise multiplication table. The induction that
      extends them to arbitrary finite Q-linear combinations and every monomial of P is a
      hand step. It is the exact block in `every_polynomial_in_inverse_distances_lies_in_the_span`.
  J6  The two triple-product theorems use only s23 = s12*s13. A general rank-two merge uses
      s23 = s12*s13/gcd(s12,s13)^2; its extra reduction is not checked by the scalar package.
Sources: b_critical_energy.py compare (read, lines 29-140), b_radical_sign.py via a2 (not
re-read here). Notes 79 and 117 were NOT read. LEAF_B.md read (F1 text).

Feature retry, totum main 6f04e153 ("integers" #127, "finite sets"). The general
algebraic core is now stated over symbolic positives and checked by totum, instead of
being sampled on a grid or on random elements. The integer and finite-set features do not
reach the two remaining blocks: (i) gcd/squarefree integer arithmetic in a proof, and
(ii) quantification or induction over the terms of a polynomial. Integers (ADR 39) are
checker-only (`whole`, `floor`); the prover cannot write them, and gcd and parity are
absent. Explicit finite sets (ADR 40) are `least`/`greatest` of written polynomials, with
no set type, no symbolic length, and no set that a condition picks out, so the class set D
and the eight monomials cannot be a quantified family. See the feature-retry.md.

All checks here are exact (Fractions). No float is used.
"""

import random
import sys
from fractions import Fraction as Q  # F is fluorine in totum
from math import gcd
from pathlib import Path

from totum import *

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from b_radical_sign import radical_sign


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


def isqrt_exact(n):
    from math import isqrt

    r = isqrt(n)
    assert r * r == n
    return r


def split(q):
    """q > 0 Fraction -> (s, m) with q = s m^2, s squarefree integer, m > 0 Fraction."""
    num, den = q.numerator, q.denominator
    s = squarefree_part(num * den)
    return s, Q(isqrt_exact(num * den // s), den)


# An element of K is a dict {squarefree d: nonzero Fraction c}, value sum c sqrt(d).


def clean(x):
    return {d: c for d, c in x.items() if c != 0}


def const(c):
    return clean({1: Q(c)})


def add(x, y):
    out = dict(x)
    for d, c in y.items():
        out[d] = out.get(d, 0) + c
    return clean(out)


def scale(a, x):
    return clean({d: Q(a) * c for d, c in x.items()})


def mul(x, y):
    out = {}
    for d, c in x.items():
        for e, f in y.items():
            g = gcd(d, e)
            k = (d // g) * (e // g)  # sqrt d sqrt e = g sqrt(d e / g^2)
            out[k] = out.get(k, 0) + c * f * g
    return clean(out)


def inv_dist(sq):
    """1/r for r = sqrt(sq), sq > 0 Fraction: 1/(m sqrt s) = sqrt(s) / (m s)."""
    s, m = split(sq)
    return clean({s: 1 / (m * s)})


def poly(terms):
    """terms: (coefficient, [list of inverse-distance elements]) -> element of K."""
    total = {}
    for coef, factors in terms:
        t = const(coef)
        for f in factors:
            t = mul(t, f)
        total = add(total, t)
    return total


def is_zero(x):
    return not x  # by a1: all coefficients of the d-form vanish


def sign(x):
    """Sign via radical_sign (a2). Terms (c, d) mean c sqrt(d)."""
    return radical_sign([(c, Q(d)) for d, c in x.items()])


def enclosure(x, bits=200):
    """Exact rational interval (lo, hi) containing sum c sqrt(d). Independent of radical_sign."""
    from math import isqrt

    lo = hi = Q(0)
    for d, c in x.items():
        r = isqrt(d << (2 * bits))
        a, b = Q(r, 1 << bits), Q(r + 1, 1 << bits)
        lo += c * a if c > 0 else c * b
        hi += c * b if c > 0 else c * a
    return lo, hi


def sq_dists(pos):
    out = []
    for i, j in ((0, 1), (0, 2), (1, 2)):
        out.append(sum((Q(pos[i][a]) - Q(pos[j][a])) ** 2 for a in range(3)))
    return out


def energy(masses, pos, vel, G=Q(1)):
    kin = sum(Q(m) * sum(Q(c) ** 2 for c in v) / 2 for m, v in zip(masses, vel, strict=True))
    pot = poly(
        [
            (-G * Q(masses[i]) * Q(masses[j]), [inv_dist(sq)])
            for (i, j), sq in zip(((0, 1), (0, 2), (1, 2)), sq_dists(pos), strict=True)
        ]
    )
    return add(const(kin), pot)


# ---- general symbolic lemmas: the reduction for every positive datum ---------------------
# Each is universal in its unknowns, with `given` the defining square relations. None is a
# sampled instance. `example=` only names one state so the search has a case to stand on.
# The proofs live in the standalone scalar package; these wrappers keep a3's public API.

_scalar = use("a3-multiquad-scalar-package")
_a1 = use("a1-sqrt-independence")


@theorem
def inverse_distance_is_a_rational_multiple_of_the_root():
    """For every q = s m^2 > 0 with r = m u and u^2 = s, 1/r = u/(m s).

    This is Section 2's formula 1/r_ij = sqrt(s_ij)/(m_ij s_ij), for every datum, not a
    grid. The squarefree property of s is not used and stays a join (a1, Section 2).
    """
    return _scalar.inverse_distance_is_a_rational_multiple_of_the_root()


@theorem
def same_class_inverse_distances_are_rational():
    """For every s, m12, m13, u > 0 with u^2 = s and r12 = m12 u, r13 = m13 u,
    (1/r12)(1/r13) = 1/(s m12 m13). This is the original merged-class claim, for all data.

    The old file checked a 7 x 5 x 5 grid. Here every positive s, m12, m13 is covered.
    """
    return _scalar.same_class_inverse_distances_are_rational()


@theorem
def square_root_product_rule():
    """For every positive d, e, g, d', e' with d = g d', e = g e' and
    u^2 = d, v^2 = e, w^2 = d'e', u v = g w.

    Fact 1 of Section 3, with g = gcd(d, e). The identity needs only d e = g^2 d'e';
    it does not need g to be the gcd, so the gcd itself is not assumed here.
    """
    return _scalar.square_root_product_rule()


@theorem
def the_eight_monomials_span_is_closed_under_products():
    """Check the 64 pairwise products of eight monomials for every positive q_ij = r_ij^2.

    The eight are 1, r12, r13, r23, r12 r13, r12 r23, r13 r23, r12 r13 r23. This checks
    all 8 x 8 = 64 pairs, a complete multiplication table, so it covers every pair and is
    not a sample. Each entry uses r_ij^2 = q_ij, a rational in the application. Despite the
    historical function name, these pairwise identities alone do not check closure of the
    full Q-span under products of arbitrary finite linear combinations; that extension is J5.
    """
    return _scalar.the_eight_monomials_span_is_closed_under_products()


@theorem
def triple_root_product_in_rank_two():
    """For s23 = s12*s13 only: if u1^2 = s12, u2^2 = s13, u3^2 = s23,
    then u1 u2 u3 = s23, with all six unknowns positive.

    This special triple-product relation does not cover a general rank-two merge, whose
    square-class relation is s23 = s12*s13/gcd(s12,s13)^2. That general reduction is open.
    """
    return _scalar.triple_root_product_in_rank_two()


@theorem
def inverse_product_of_three_pairs_reduces_to_the_roots():
    """For every s12, s13, s23 > 0, m_ij > 0 and r_ij = m_ij u_ij,
    (1/r12)(1/r13)(1/r23) = u12 u13 u23 / (m12 m13 m23 s12 s13 s23).

    The given relations include s23 = s12*s13, so this covers only that special merge.
    Joining it with `triple_root_product_in_rank_two` makes the inverse triple product
    rational in this case. General rank-two merges divide s12*s13 by gcd(s12,s13)^2 and
    are not covered; both the algebraic join and that limitation are read joins, not checks.
    """
    return _scalar.inverse_product_of_three_pairs_reduces_to_the_roots()


# ---- the exact Python bookkeeping, checked on concrete states ----------------------------
# These are checks, not the general claim. The general claim is the sorries below.

# r12^2 = 2, r13^2 = 18, r23^2 = 8: one class, K = Q(sqrt 2), degree 2, not 8.
pos_one_class = [(0, 0, 0), (1, 1, 0), (3, 3, 0)]
assert sq_dists(pos_one_class) == [2, 18, 8]
# exact products of inverse distances fall back to Q: (1/r12)(1/r13) = 1/4
a, b = inv_dist(Q(2)), inv_dist(Q(8))
assert mul(a, b) == const(Q(1, 4))
assert mul(a, a) == const(Q(1, 2))

# r12^2 = 2, r13^2 = 3, r23^2 = 6: s23 = s12 s13, degree 4 (rank 2), not 8.
a, b, c = inv_dist(Q(2)), inv_dist(Q(3)), inv_dist(Q(6))
assert mul(mul(a, b), c) == const(Q(1, 6))  # 1/(sqrt2 sqrt3 sqrt6) = 1/6 exactly

# A finite grid of the same-class claim. Evidence only; the theorem above is the general one.
assert all(
    mul(inv_dist(Q(s * k * k)), inv_dist(Q(s * ell * ell))) == const(Q(1, s * k * ell))
    for s in (1, 2, 3, 5, 6, 7, 10)
    for k in range(1, 6)
    for ell in range(1, 6)
)

# 200 seeded random elements of the d-form. Evidence only; the ring-law claim is a sorry.
_rng = random.Random(7)
_ds = [1, 2, 3, 5, 6, 10, 15, 30]


def _random_element():
    return clean({d: Q(_rng.randint(-5, 5), _rng.randint(1, 4)) for d in _rng.sample(_ds, 3)})


def _ring_laws_on_random_elements():
    for _ in range(200):
        x, y, z = _random_element(), _random_element(), _random_element()
        if mul(x, y) != mul(y, x):
            return False
        if mul(mul(x, y), z) != mul(x, mul(y, z)):
            return False
        if mul(x, add(y, z)) != add(mul(x, y), mul(x, z)):
            return False
    return True


assert _ring_laws_on_random_elements()


@theorem
def energy_is_a_d_form_and_zero_test_sees_merged_classes():
    """Energy of a state with a degenerate class: E has only the d in {1, 2}.

    Bodies at (0,0,0), (1,1,0), (3,3,0): r^2 = 2, 18, 8. Unit masses, G = 1, velocities 0.
    E = -(1/sqrt2 + 1/sqrt18 + 1/sqrt8) = -(1 + 1/3 + 1/2)/sqrt2 = -11 sqrt2 / 12 exactly.
    """
    e = energy([1, 1, 1], pos_one_class, [(0, 0, 0)] * 3)
    return e == {2: Q(-11, 12)} and sign(e) == -1 and not is_zero(e)


@theorem
def a_vanishing_energy_is_detected_exactly_when_classes_merge():
    """Same positions, velocities chosen so kinetic = sqrt2: impossible (kinetic is rational).

    Instead cancel exactly in the other direction: E1 - E1 = 0, and an element whose d-form
    has two entries cancelling after merging, e.g. 1/sqrt2 - sqrt2/2 = 0 and
    1/sqrt8 - sqrt2/4 = 0, is zero. Naive 'compare the three radicands' would see 3 radicals.
    """
    x = add(inv_dist(Q(2)), scale(-1, {2: Q(1, 2)}))
    y = add(inv_dist(Q(8)), scale(-1, {2: Q(1, 4)}))
    return is_zero(x) and is_zero(y) and x == {} and y == {}


def critical_value(pos):
    """E |L|^2 + I^3/2 (CM frame, masses 1,2,3, G=1, fixed rational velocities).

    The value is returned as an element of K.
    """
    m = [Q(1), Q(2), Q(3)]
    vel = [(Q(1), Q(0), Q(0)), (Q(0), Q(1, 2), Q(0)), (Q(0), Q(0), Q(-1, 3))]
    e = energy(m, pos, vel)
    tot = sum(m)
    cm = [sum(m[i] * Q(pos[i][k]) for i in range(3)) / tot for k in range(3)]
    dr = [sum(m[i] * vel[i][k] for i in range(3)) / tot for k in range(3)]
    rp = [[Q(pos[i][k]) - cm[k] for k in range(3)] for i in range(3)]
    rv = [[vel[i][k] - dr[k] for k in range(3)] for i in range(3)]
    kin = sum(m[i] * sum(c * c for c in rv[i]) / 2 for i in range(3))
    L = [Q(0)] * 3
    for i in range(3):
        p, v = rp[i], rv[i]
        cr = (p[1] * v[2] - p[2] * v[1], p[2] * v[0] - p[0] * v[2], p[0] * v[1] - p[1] * v[0])
        for k in range(3):
            L[k] += m[i] * cr[k]
    l2 = sum(c * c for c in L)
    # centre-of-mass kinetic energy differs from the lab one; rebuild E in the CM frame
    pot = e
    pot = add(
        pot, const(-sum(m[i] * sum(Q(vel[i][k]) ** 2 for k in range(3)) / 2 for i in range(3)))
    )
    e_cm = add(pot, const(kin))
    inertia = sum(m[i] * sum(c * c for c in rp[i]) for i in range(3))
    val = add(scale(l2, e_cm), const(inertia**3 / 2))
    return val


def agrees_with_enclosure(val):
    exact_sign = sign(val) if val else 0
    lo, hi = enclosure(val)
    other = 1 if lo > 0 else (-1 if hi < 0 else 0)
    return exact_sign != 0 and exact_sign == other


@theorem
def critical_expression_sign_on_rank_two_and_rank_three_states():
    """E |L|^2 + I^3/2 is an exact element of K; its sign (a2) matches an independent enclosure.

    State 1: r^2 = 12, 6, 2, classes 3, 6, 2 with 3*2 = 6: rank 2, K of degree 4, d in {1,2,3,6}.
    State 2: r^2 = 2, 3, 5, classes independent: rank 3, K of degree 8.
    The enclosure uses 200-bit integer square roots and is independent of radical_sign.
    Exact, two states only; this is a check, not the general sign claim.
    """
    p1 = [(0, 0, 0), (-2, -2, -2), (-2, -1, -1)]
    if sq_dists(p1) != [12, 6, 2]:
        return False
    v1 = critical_value(p1)
    if not set(v1) <= {1, 2, 3, 6}:
        return False
    p2 = [(0, 0, 0), (1, 1, 0), (1, -1, 1)]
    if sq_dists(p2) != [2, 3, 5]:
        return False
    v2 = critical_value(p2)
    return agrees_with_enclosure(v1) and agrees_with_enclosure(v2)


@theorem
def expansion_of_eight_monomials_is_a_spanning_set_not_a_basis():
    """With s12 = s13 the monomials r12 r13 and 1 are proportional: 8 monomials are dependent.

    r12 = sqrt2, r13 = 2 sqrt2, r23 = 3 sqrt2: r12 r13 = 4 (rational), so the vectors
    1 and r12 r13 coincide up to a factor. This is why the md corrects the task's 'Q-basis'.
    """
    r = [{2: Q(1)}, {2: Q(2)}, {2: Q(3)}]
    mons = [const(1), r[0], r[1], r[2], mul(r[0], r[1]), mul(r[0], r[2]), mul(r[1], r[2])]
    mons.append(mul(mul(r[0], r[1]), r[2]))
    dim_support = {d for mm in mons for d in mm}
    return dim_support == {1, 2} and len(mons) == 8


@theorem
def d_form_energy_matches_direct_pair_enclosure():
    """The d-form of E agrees with a direct enclosure of each 1/r_ij, which never uses d-forms.

    The sign check above compares radical_sign with an enclosure of the same d-form, so it
    cannot see a fault in split, inv_dist or mul. This one does: each pair term is enclosed
    straight from q_ij by integer square roots, and the two intervals must overlap and be tiny.
    Exact, 40 random rational-position states (random square classes, merges included).
    This is evidence, not the general claim.
    """
    from math import isqrt

    rng = random.Random(11)
    bits = 200
    for _ in range(40):
        pos = [tuple(Q(rng.randint(-6, 6), rng.randint(1, 3)) for _ in range(3)) for _ in range(3)]
        qs = sq_dists(pos)
        if any(q == 0 for q in qs):
            continue
        ms = [Q(rng.randint(1, 5), rng.randint(1, 3)) for _ in range(3)]
        e = energy(ms, pos, [(0, 0, 0)] * 3)
        lo, hi = enclosure(e, bits)
        dlo = dhi = Q(0)
        for (i, j), q in zip(((0, 1), (0, 2), (1, 2)), qs, strict=True):
            r = isqrt((q.numerator << (2 * bits)) // q.denominator)
            rlo, rhi = Q(r, 1 << bits), Q(r + 1, 1 << bits)
            c = ms[i] * ms[j]
            dlo -= c / rlo
            dhi -= c / rhi
        dlo, dhi = min(dlo, dhi), max(dlo, dhi)
        if lo > dhi or dlo > hi or hi - lo > Q(1, 10**30) or dhi - dlo > Q(1, 10**30):
            return False
    return True


# ---- the original general statements, left open with the exact missing step -------------


@theorem
def every_polynomial_in_inverse_distances_lies_in_the_span():
    """The general reduction: for every polynomial P over Q in three variables and every
    rational data with q_ij = s_ij m_ij^2 > 0, P(y12, y13, y23) is a Q-linear combination
    of 1, r12, r13, r23, r12 r13, r12 r23, r13 r23, r12 r13 r23, so lies in K.

    The algebraic pieces checked above are y_ij = u_ij/(m_ij s_ij), the 64 pairwise products
    of the eight monomials, and the special merged triple products with s23 = s12*s13.
    The table alone does not check products of arbitrary finite linear combinations, and the
    triple theorems do not cover a general merge with s23 = s12*s13/gcd(s12,s13)^2.
    What is NOT checked, and is why this is a sorry, is the induction on the terms of an
    arbitrary P: totum has no term or list type, no integer exponents or parity, and no
    way to quantify over a polynomial's monomials. J5 is that hand step. It is not replaced
    by any finite list of P.
    """
    return sorry(
        "every polynomial P: the reduction of an arbitrary term y12^a y13^b y23^c (a,b,c "
        "whole >= 0, parity cases) to the eight monomials. Missing in totum 6f04e153: "
        "whole-number exponents with parity/floor usable from a program (ADR 39: whole and "
        "floor are checker-only, the prover does not write them, and gcd/divisibility are "
        "absent), and a list/term type with induction over a symbolic number of terms "
        "(ADR 40: no set type, no symbolic length). The eight-monomial multiplication table "
        "checked above covers every pair of the eight monomials, not arbitrary finite linear "
        "combinations; joining it to every monomial of P is the missing induction."
    )


@theorem
def the_d_form_product_is_a_ring_product_for_every_class_set():
    """The map product (d,c)*(e,f) = (de/gcd(d,e)^2, c f gcd(d,e)) is the field product for
    every finite squarefree class set D: commutative, associative, distributive.

    This is what lets the algorithm's d-form represent P(y) for all inputs. It is not the
    same as the 64-entry monomial table above: the map merges classes by gcd and must agree
    with multiplication in K. Missing: gcd and squarefree are integer operations the prover
    cannot state (ADR 39 says gcd is absent from the certificate language), and explicit
    finite sets (ADR 40) give least/greatest of written polynomials, not a set D that a
    closure operation generates, so D cannot be quantified over.
    """
    return sorry(
        "the map product is a ring product for every squarefree class set D: needs gcd(d,e) "
        "and d/gcd(d,e) as integer operations in a proof, and a finite set D generated by "
        "s12, s13, s23 under d*e = de/gcd(d,e)^2. totum 6f04e153 has neither (ADR 39: "
        "whole/floor are checker-only and gcd is absent; ADR 40: no set type and no symbolic "
        "length). The 200 seeded random elements and the concrete asserts above are evidence, "
        "not this claim."
    )


@theorem
def sqrt_independence_needed_for_zero_test():
    """Zero test 'all d-form coefficients vanish' is exact: rests on lemma a1.

    A sorry until 2026-12-17 whose text was a1's claim for every finite set of squarefree
    integers (the d occurring in K). It is now a1's `sqrt_independence` itself (J1)."""
    return _a1.sqrt_independence()
