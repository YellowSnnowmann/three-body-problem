"""Leaf A3: polynomials in inverse pair distances are exact elements of K.

Joins made by reading (no program checks them):
  J1  Lemma a1 (sqrt of pairwise non-square-ratio positive rationals are Q-independent).
      Hand proof in a1-sqrt-independence.md. Here it is the `sorry` below. The zero test
      and the claim "the d-form is a basis expansion" rest on it. The sign step does not.
  J2  Lemma a2 (radical_sign is sound). Hand proof in a2-radical-sign-sound.md; it rests on a1.
  J3  That `mul`, `inv_dist`, `poly` below implement the maths of a3-multiquad-reduction.md
      for all inputs is read from the md. The code is checked only on the cases below.
  J4  The state of the other leaves (their code) is used by import of radical_sign only.
Sources: b_critical_energy.py compare (read, lines 29-140), b_radical_sign.py via a2 (not
re-read here). Notes 79 and 117 were NOT read. LEAF_B.md read (F1 text).

All checks here are exact (Fractions). No float is used.
"""

import random
import sys
from fractions import Fraction as Q  # F is fluorine in chemlean
from math import gcd
from pathlib import Path

from chemlean import *

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from b_radical_sign import radical_sign  # noqa: E402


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


# ---- the merge cases of the task -------------------------------------------------------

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


@theorem
def products_of_inverse_distances_in_same_class_are_rational():
    """If s12 = s13 then (1/r12)(1/r13) is rational. Exact, for a grid of squares."""
    for s in (1, 2, 3, 5, 6, 7, 10):
        for k in range(1, 6):
            for l in range(1, 6):
                x = mul(inv_dist(Q(s * k * k)), inv_dist(Q(s * l * l)))
                if set(x) - {1} or x.get(1) != Q(1, s * k * l):
                    return False
    return True


@theorem
def multiplication_is_commutative_associative_distributive_on_random_elements():
    """The d-form product is a ring product (needed for 'polynomial gives an element')."""
    rng = random.Random(7)
    ds = [1, 2, 3, 5, 6, 10, 15, 30]

    def rnd():
        return clean({d: Q(rng.randint(-5, 5), rng.randint(1, 4)) for d in rng.sample(ds, 3)})

    for _ in range(200):
        x, y, z = rnd(), rnd(), rnd()
        if mul(x, y) != mul(y, x):
            return False
        if mul(mul(x, y), z) != mul(x, mul(y, z)):
            return False
        if mul(x, add(y, z)) != add(mul(x, y), mul(x, z)):
            return False
    return True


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
    """E |L|^2 + I^3/2 (CM frame, masses 1,2,3, G=1, fixed rational velocities) as an element of K."""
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
    pot = add(pot, const(-sum(m[i] * sum(Q(vel[i][k]) ** 2 for k in range(3)) / 2 for i in range(3))))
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
    Exact, two states only; the general claim is in the md.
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


@theorem
def sqrt_independence_needed_for_zero_test():
    """Zero test 'all d-form coefficients vanish' is exact: rests on lemma a1."""
    return sorry(
        "a1 sqrt_independence: hand proof in a1-sqrt-independence.md, for every finite set of "
        "squarefree integers (the d occurring in K)"
    )
