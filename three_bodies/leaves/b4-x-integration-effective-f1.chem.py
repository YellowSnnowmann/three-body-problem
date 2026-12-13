"""Leaf b4-x-integration-effective-f1, round 2: the exact, terminating F1/A decision.

Inventory residuals covered: x-integration-r18 (a1), r19 (a2-a4), r20 (a5), r21 (a6),
r22 (a7).  Node A / F1 of LEAF_B.md.  This leaf supersedes b4-x-integration-effective-f1
(round 1) and b4-x-integration-exact-algebra over the whole range r18-r22.

What is new over the round-1 leaves (see the .md, section 0):

  (F) F1's whole inner-pair A-certificate -- E_in, the margin u, the eccentricity e, the
      semi-major axis a, periapse and apoapse, and the three pair gaps -- is built as one
      a4 tower over the rational radicands 1/q_ij (and the level-1 radicand e^2) and its
      every comparison is decided exactly, with NO independence theorem (a1) and NO
      quantifier elimination (a6).  The certificate's Kepler identities and its floor /
      eccentricity comparisons are cross-checked against an independent, tower-free
      oracle (a5 section 6, the parabola vertex / discriminant route).
  (G) The energy sign is checked against the flat-sum bracket oracle on an EXHAUSTIVE
      finite grid, not only a random sample.
  (H) The t <= 2 and t <= 3 reductions of the independence zero test are checked as
      polynomial identities (the isolate-and-square step), and the character matrices are
      checked at sizes 2, 4 and 8 -- the whole finite algebraic kernel of the a1 instance
      F1 uses.

Named sorries (each a precisely bounded smaller statement; see the .md):
  * f1_independence_for_at_most_three_radicals (r18): a1 for n <= 3, its kernel checked
  * tower_induction_beyond_the_f1_depth (r19): the a4 frame is needed only for depth > 4
  * v_star_equality_is_not_a_finite_test (r20)
  * effective_cad_qe_general (r21)
  * boundary_equality_for_transcendental_images (r22)

JOINS BY READING (no program here checks them):
  J1. a1's hand induction (a1-sqrt-independence.md; r2-g10-textbook-sqrt-independence-
      induction.md) for every n.  F1 needs only the n <= 3 instance, and only if the
      flat-sum/d-form route is used; the tower route (F) needs no a1.
  J2. a4's induction frame (r2-g10-textbook-sign-tower-induction.md): the bare
      natural-number induction over levels.  The table and the value rules are machine
      checked there and here.  It is needed only for depth > 4; F1 has depth <= 4.
  J3. The Kepler facts (eps = |u|^2/2 - K/r; apsides as roots of 2 eps rho^2 + 2K rho -
      h^2).  Textbook; the tests are checked, the facts are not re-derived.
  J4. The a6 Tarski-Seidenberg theorem and the a7 validated-enclosure statement are quoted
      (see the .md); nothing here rests on their wording.

Sources read: a1-a7 (.md and .chem.py); b4-x-integration-effective-f1 round 1 and
b4-x-integration-exact-algebra (.md and .chem.py); r2-g10-textbook-sqrt-independence-
induction.md; r2-g10-textbook-sign-tower-induction.md; r2-g10-textbook-tarski-seidenberg-
fragment.md; CORE-c3-p2.md (sections S2, S3, item 14); LEAF_B.md; CONTINUE.md;
B-NONH-AUDIT.md (sections 1-2, 11); ROUND2.md (g10-textbook).
Quoted, NOT read: Besicovitch 1940; Mordell 1953; Tarski 1951; Collins 1975;
Basu-Pollack-Roy; Bochnak-Coste-Roy; Lohner / Makino-Berz / Tucker; GMPS.  No float run is
proof; every check below is exact rational or integer arithmetic.
"""

import random
from fractions import Fraction as Q
from math import isqrt

from chemlean import *

# a4's Tower and Num, checked by `use` rather than copied: the bodies run here are a4's own.
a4 = use("a4-sign-tower")
Tower, Num = a4.Tower, a4.Num


def sign_of(v):
    return (v > 0) - (v < 0)


# ---------------------------------------------------------------- the d-form oracle


def squarefree_part_int(n):
    """The squarefree part s of a positive integer n, where n = s * m * m."""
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
    return squarefree_part_int(q.numerator * q.denominator)


def merge(terms):
    """terms: list of (a, num, den) meaning a * sqrt(num/den).  Returns {s: coefficient}."""
    out = {}
    for a, num, den in terms:
        s = square_class(Q(num, den))
        k = isqrt((num * den) // s)  # num*den/s = k^2
        out[s] = out.get(s, 0) + Q(a) * Q(k, den)
    return {s: c for s, c in out.items() if c != 0}


def bracket_sign(dform, cap=2000):
    """Sign of sum c_s sqrt(s) by rational interval brackets -- an independent, exact method.

    Each sqrt(s) lies in [isqrt(floor(s 4^b))/2^b, (isqrt(floor(s 4^b))+1)/2^b).  When the
    bracket excludes 0 the sign is right.  It terminates for every nonzero value and returns 0
    immediately on an empty d-form.  Returns (sign, b).
    """
    items = sorted(dform.items())
    if not items:
        return 0, 0
    for b in range(cap + 1):
        lo = hi = Q(0)
        for s, c in items:
            t = isqrt(s << (2 * b))  # floor(sqrt(s) 2^b)
            s_lo = Q(t, 1 << b)
            s_hi = Q(t + 1, 1 << b)
            if c > 0:
                lo += c * s_lo
                hi += c * s_hi
            else:
                lo += c * s_hi
                hi += c * s_lo
        if lo > 0:
            return 1, b
        if hi < 0:
            return -1, b
    raise RuntimeError("bracket cap reached")


def flat_sign(a_const, a_rad, q):
    """Sign of a_const + a_rad / sqrt(q) = a_const + a_rad sqrt(1/q), q > 0 rational.  Exact."""
    return bracket_sign(merge([(Q(a_const), 1, 1), (Q(a_rad), Q(q).denominator, Q(q).numerator)]))[
        0
    ]


def flat_sign3(c0, c1, q1, c2, q2, c3, q3):
    """Sign of a rational plus up to three rational multiples of 1/sqrt(q_i).  Exact.

    Each listed term (c_i, q_i) contributes c_i / sqrt(q_i) = c_i sqrt(1/q_i); q_i > 0 rational.
    This is the flat-sum layer of a2/a3 on the F1 terms (T and the three 1/r_ij).
    """
    terms = [(Q(c0), 1, 1)]
    for c, q in ((c1, q1), (c2, q2), (c3, q3)):
        if c != 0:
            terms.append((Q(c), Q(q).denominator, Q(q).numerator))
    return bracket_sign(merge(terms))[0]


def sqrt_minus_rational_sign(q, d):
    """Sign of sqrt(q) - d, q > 0 and d rational, by the bracket oracle.  Exact."""
    df = merge([(1, Q(q).numerator, Q(q).denominator)])  # sqrt(q) as sum c_s sqrt(s)
    df[1] = df.get(1, Q(0)) - Q(d)
    df = {s: c for s, c in df.items() if c != 0}
    return bracket_sign(df)[0]


# ---------------------------------------------------------------- F1 data and the tower


def three_body_energy(m, G, x, v):
    """Rational centre-of-mass scalars of a 3-body state: pair gaps, T, and the inner data.

    m: masses (rational > 0).  x, v: three rational 3-vectors.  Returns a dict with q_ij (the
    squared gaps), the centre-frame kinetic energy T, and the inner-pair {1, 2} data uu, h2.
    """
    m1, m2, m3 = (Q(c) for c in m)
    M = m1 + m2 + m3
    q = {}
    for i, j in ((0, 1), (1, 2), (0, 2)):
        d = [Q(x[i][k]) - Q(x[j][k]) for k in range(3)]
        q[(i, j)] = d[0] * d[0] + d[1] * d[1] + d[2] * d[2]
    w = [sum(m[i] * Q(v[i][k]) for i in range(3)) / M for k in range(3)]
    T = (
        sum(m[i] * sum(Q(v[i][k]) ** 2 for k in range(3)) / 2 for i in range(3))
        - M * sum(w[k] ** 2 for k in range(3)) / 2
    )
    rel = [Q(x[0][k]) - Q(x[1][k]) for k in range(3)]
    uvel = [Q(v[0][k]) - Q(v[1][k]) for k in range(3)]
    uu = sum(c * c for c in uvel)
    h2 = (
        (rel[1] * uvel[2] - rel[2] * uvel[1]) ** 2
        + (rel[2] * uvel[0] - rel[0] * uvel[2]) ** 2
        + (rel[0] * uvel[1] - rel[1] * uvel[0]) ** 2
    )
    return {"m": (m1, m2, m3), "G": Q(G), "q": q, "T": T, "uu": uu, "h2": h2}


def f1_tower_sign(d, order=(0, 1, 2)):
    """Sign of E = T - G sum m_i m_j / r_ij, decided by a depth-3 tower over rational radicands.

    No independence theorem is used.  order: the order the three pairs are adjoined.
    """
    m1, m2, m3 = d["m"]
    G, T, q = d["G"], d["T"], d["q"]
    pairs = [(0, 1), (1, 2), (0, 2)]
    t = Tower()
    gen = {}
    for idx in order:
        i, j = pairs[idx]
        gen[(i, j)] = Num.const(t, Q(1) / q[(i, j)]).sqrt()  # = 1 / r_ij
    E = Num.const(t, T) - G * (
        m1 * m2 * gen[(0, 1)] + m1 * m3 * gen[(0, 2)] + m2 * m3 * gen[(1, 2)]
    )
    return E.sign()


def f1_oracle_sign(d):
    """The same E by the flat-sum d-form and the independent bracket oracle."""
    m1, m2, m3 = d["m"]
    G, T, q = d["G"], d["T"], d["q"]
    return flat_sign3(T, -G * m1 * m2, q[(0, 1)], -G * m1 * m3, q[(0, 2)], -G * m2 * m3, q[(1, 2)])


def inner_certificate(d):
    """The inner-pair {1,2} A-certificate as tower numbers, or None-flag if the pair is unbound.

    Builds E_in, the margin u, e^2, e, a, periapse and apoapse as elements of one a4 tower and
    returns them with the tower.  Uses only a4's Num; no a1, no quantifier elimination.
    """
    m1, m2, m3 = d["m"]
    G, T, q = d["G"], d["T"], d["q"]
    t = Tower()
    r12 = Num.const(t, q[(0, 1)]).sqrt()
    r13 = Num.const(t, q[(0, 2)]).sqrt()
    r23 = Num.const(t, q[(1, 2)]).sqrt()
    E = Num.const(t, T) - G * (m1 * m2 / r12 + m1 * m3 / r13 + m2 * m3 / r23)
    mu = m1 * m2 / (m1 + m2)
    k = G * m1 * m2
    E_in = Num.const(t, mu * d["uu"] / 2) - k / r12
    u = E_in - E
    L2 = mu * mu * d["h2"]  # |L_in|^2, rational
    if E_in.sign() >= 0:
        return {"t": t, "E": E, "E_in": E_in, "u": u, "bound": False}
    e2 = Num.const(t, 1) + 2 * E_in * Q(L2) / (mu * k * k)
    a = (-k) / (2 * E_in)
    e = e2.sqrt()
    peri = a * (1 - e)
    apo = a * (1 + e)
    return {
        "t": t,
        "E": E,
        "E_in": E_in,
        "u": u,
        "bound": True,
        "e2": e2,
        "a": a,
        "e": e,
        "peri": peri,
        "apo": apo,
        "mu": mu,
        "k": k,
        "L2": L2,
    }


def eps_radical_free(uu, s, K):
    """Sign of eps = uu/2 - K/sqrt(s): radical-free rational comparison.  uu >= 0, s, K > 0."""
    lhs, rhs = Q(uu) ** 2 * Q(s), 4 * Q(K) ** 2
    return (lhs > rhs) - (lhs < rhs)


def peri_floor_oracle(d, thr):
    """Sign of (periapse - thr) by the tower-free a5 section-6 (vertex / discriminant) route.

    eps = uu/2 - K/sqrt(s), K = G(m1+m2), s = q_12, h2 = |rel x u|^2.  All signs are flat sums
    in 1/sqrt(s), decided by the independent bracket oracle.  thr > 0 rational.
    """
    m1, m2 = d["m"][0], d["m"][1]
    G, q = d["G"], d["q"]
    s = q[(0, 1)]
    K = G * (m1 + m2)
    uu, h2 = d["uu"], d["h2"]
    e = eps_radical_free(uu, s, K)
    if e == 0:
        return sign_of(Q(h2) - 2 * Q(K) * Q(thr))  # periapse = h^2/(2K)
    if e < 0:
        # peri >= d iff (d <= a) and q(d) <= 0; a = -K/(2 eps) the vertex.
        # d <= a  iff (2 eps d + K >= 0).   q(d) = 2 eps d^2 + 2K d - h^2.
        vert = flat_sign(uu * thr + K, -2 * K * thr, s)  # sign(2 eps d + K)
        if vert < 0:
            return -1
        qd = flat_sign(uu * thr * thr + 2 * K * thr - h2, -2 * K * thr * thr, s)
        return -sign_of(qd)
    # eps > 0: q convex, q(0) = -h^2 <= 0, periapse the positive root; peri >= d iff q(d) <= 0.
    qd = flat_sign(uu * thr * thr + 2 * K * thr - h2, -2 * K * thr * thr, s)
    return -sign_of(qd)


def bound_start(rng):
    """A random rational start whose inner pair {1,2} is bound (E_in < 0), for the certificate.

    Small relative speeds and unit-ish gaps make E_in < 0 the common case; the caller checks it.
    """
    m = [Q(rng.randint(1, 5)) for _ in range(3)]
    x = [[Q(rng.randint(-8, 8), rng.randint(1, 2)) for _ in range(3)] for _ in range(3)]
    v = [[Q(rng.randint(-2, 2), rng.randint(1, 4)) for _ in range(3)] for _ in range(3)]
    return m, x, v


# ---------------------------------------------------------------- checks


@theorem
def the_tower_energy_matches_the_oracle():
    """E's tower sign equals the independent bracketing sign on 400 random rational starts.

    The tower is a1-free; the oracle is flat-sum + brackets (a2/a3).  Agreement is a check of
    the algebra, not a proof; the proof is a2 / a3 / the a4 rule (joins J1-J2).
    """
    rng = random.Random(20261214)
    for _ in range(400):
        m = [Q(rng.randint(1, 5)) for _ in range(3)]
        x = [[Q(rng.randint(-8, 8), rng.randint(1, 4)) for _ in range(3)] for _ in range(3)]
        v = [[Q(rng.randint(-6, 6), rng.randint(1, 4)) for _ in range(3)] for _ in range(3)]
        if any(x[i] == x[j] for i in range(3) for j in range(i + 1, 3)):
            continue
        d = three_body_energy(m, Q(rng.randint(1, 3)), x, v)
        if f1_tower_sign(d) != f1_oracle_sign(d):
            return False
    return True


@theorem
def the_energy_sign_is_complete_on_a_finite_grid():
    """Exhaustive: over the whole 6^3 gaps x 3^3 masses x a rational T, tower and oracle agree.

    This is a finite exhaustive check of the tower-vs-oracle algebra for the energy E = T -
    G sum m_i m_j / r_ij; the random check above covers other shapes.  It is a check of the
    algebra, not a proof of the rule.
    """
    qs = [Q(1), Q(2), Q(4), Q(8), Q(9), Q(18)]
    for q12 in qs:
        for q13 in qs:
            for q23 in qs:
                for m1 in (Q(1), Q(2), Q(3)):
                    for m2 in (Q(1), Q(2), Q(3)):
                        for m3 in (Q(1), Q(2), Q(3)):
                            for T in (Q(-2), Q(0), Q(1, 3), Q(5)):
                                d = {
                                    "m": (m1, m2, m3),
                                    "G": Q(1),
                                    "q": {(0, 1): q12, (1, 2): q23, (0, 2): q13},
                                    "T": T,
                                    "uu": Q(0),
                                    "h2": Q(0),
                                }
                                if f1_tower_sign(d) != f1_oracle_sign(d):
                                    return False
    return True


@theorem
def the_tower_route_is_order_independent():
    """Reordering the radicands gives the same sign: the tower value does not depend on order."""
    rng = random.Random(7)
    orders = [(0, 1, 2), (2, 1, 0), (1, 0, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1)]
    for _ in range(200):
        m = [Q(rng.randint(1, 5)) for _ in range(3)]
        x = [[Q(rng.randint(-8, 8), rng.randint(1, 4)) for _ in range(3)] for _ in range(3)]
        v = [[Q(rng.randint(-6, 6), rng.randint(1, 4)) for _ in range(3)] for _ in range(3)]
        if any(x[i] == x[j] for i in range(3) for j in range(i + 1, 3)):
            continue
        d = three_body_energy(m, Q(rng.randint(1, 3)), x, v)
        signs = {f1_tower_sign(d, order) for order in orders}
        if len(signs) != 1:
            return False
    return True


@theorem
def the_tower_catches_a_dependent_zero():
    """sqrt 2 + sqrt 8 - 3 sqrt 2 = 0: an exact zero the bracketing rule cannot settle alone.

    Tower (radicands 2, 8): sqrt 8 = 2 sqrt 2, so the value collapses to 0 by the sign rule.
    The d-form oracle also gives 0, but only because the merge empties first.
    """
    t = Tower()
    a = Num.const(t, 2).sqrt()  # level 1: sqrt 2
    b = Num.const(t, 8).sqrt()  # level 2: sqrt 8 = 2 sqrt 2
    return (a + b - 3 * a).sign() == 0 and merge([(1, 2, 1), (1, 8, 1), (-3, 2, 1)]) == {}


@theorem
def the_tower_route_needs_no_independence():
    """A tower of two *dependent* radicals (2 and 8) still returns the right sign."""
    t = Tower()
    a = Num.const(t, 2).sqrt()
    b = Num.const(t, 8).sqrt()
    return (a + b).sign() > 0 and (a - b).sign() < 0 and (b - 2 * a).sign() == 0


@theorem
def the_pair_gap_floor_test_at_t0_is_rational():
    """The exact test r_ab >= d is the rational test r_ab^2 >= d^2, checked against the oracle.

    For a rational squared gap q > 0 and a rational d > 0, q >= d^2 holds iff sqrt(q) >= d
    (monotonicity of sqrt).  The right-hand sign sqrt(q) - d is computed by the independent
    bracket oracle, so the equivalence is checked, not assumed.
    """
    rng = random.Random(3)
    for _ in range(400):
        q = Q(rng.randint(1, 60), rng.randint(1, 4))
        d = Q(rng.randint(1, 9), rng.randint(1, 3))
        if (q >= d**2) != (sqrt_minus_rational_sign(q, d) >= 0):
            return False
    return True


@theorem
def the_inner_certificate_kepler_identities_hold():
    """The tower certificate satisfies the exact Kepler identities, checked as sign-0 tests.

    For a bound inner pair: periapse * apoapse = a^2 (1 - e^2), periapse + apoapse = 2a, and
    e^2 = 1 + 2 E_in L_in^2 / (mu k^2) with e = sqrt(e^2).  All in the tower, exactly.
    """
    rng = random.Random(20261215)
    seen_bound = 0
    for _ in range(600):
        m, x, v = bound_start(rng)
        if any(x[i] == x[j] for i in range(3) for j in range(i + 1, 3)):
            continue
        d = three_body_energy(m, Q(rng.randint(1, 3)), x, v)
        cert = inner_certificate(d)
        if not cert["bound"]:
            continue
        seen_bound += 1
        mu, k, L2 = cert["mu"], cert["k"], cert["L2"]
        e2_from = Num.const(cert["t"], 1) + 2 * cert["E_in"] * Q(L2) / (mu * k * k)
        if (cert["e2"] - e2_from).sign() != 0:
            return False
        if (cert["peri"] * cert["apo"] - cert["a"] * cert["a"] * (1 - cert["e2"])).sign() != 0:
            return False
        if (cert["peri"] + cert["apo"] - 2 * cert["a"]).sign() != 0:
            return False
        if (cert["peri"] - cert["a"] * (1 - cert["e"])).sign() != 0:
            return False
    return seen_bound > 100


@theorem
def the_inner_certificate_matches_the_a5_floor_oracle():
    """The tower's periapse floor decision equals the tower-free a5 section-6 decision.

    For each of many bound starts, the sign of (periapse - d) built in the tower equals the
    sign from the vertex / discriminant route on eps = uu/2 - K/sqrt(s).  Independent methods,
    exact.  Bound starts have eps < 0, so the vertex branch is the one exercised.
    """
    rng = random.Random(99)
    answers = set()
    seen_bound = 0
    for _ in range(600):
        m, x, v = bound_start(rng)
        if any(x[i] == x[j] for i in range(3) for j in range(i + 1, 3)):
            continue
        d = three_body_energy(m, Q(rng.randint(1, 3)), x, v)
        cert = inner_certificate(d)
        if not cert["bound"]:
            continue
        seen_bound += 1
        for thr in (Q(1, 10), Q(1, 2), Q(1), Q(2), Q(4), Q(8)):
            got = cert["peri"].cmp(thr)
            want = peri_floor_oracle(d, thr)
            if got != want:
                return False
            answers.add(got)
    # both floor answers appear: periapse below and above a threshold
    return seen_bound > 100 and -1 in answers and 1 in answers


@theorem
def character_matrices_are_orthogonal_for_the_f1_rank():
    """H_m H_m^T = 2^m I for m = 1, 2, 3: the whole finite core of the a1 instance F1 uses.

    The multiquadratic sign characters chi_d(g) = (-1)^{popcount(d & g)} are orthogonal up to
    2^m, so the Hadamard matrix is invertible and the matrix step of the character proof of a1
    is exact at every rank F1 can produce (the three pairs give rank <= 3).
    """
    for m in range(1, 4):
        n = 1 << m
        H = [[(-1) ** bin(d & g).count("1") for g in range(n)] for d in range(n)]
        for a in range(n):
            for b in range(n):
                want = (1 << m) if a == b else 0
                if sum(H[a][k] * H[b][k] for k in range(n)) != want:
                    return False
    return True


@theorem
def the_isolate_and_square_identity_for_two_radicals():
    """From c0 + c1 s1 + c2 s2 = 0 with s1^2 = q1, s2^2 = q2:

    c2^2 q2 = c0^2 + c1^2 q1 + 2 c0 c1 s1.  The exact algebraic step of the t <= 2 zero test.
    """
    c0, c1, c2, s1, s2, q1, q2 = (unknown(n) for n in ("c0", "c1", "c2", "s1", "s2", "q1", "q2"))
    with given(s1**2 == q1, s2**2 == q2, c0 + c1 * s1 + c2 * s2 == 0):
        return show(c2**2 * q2 == c0**2 + c1**2 * q1 + 2 * c0 * c1 * s1)


@theorem
def the_isolate_and_square_identity_for_three_radicals():
    """From c0 + c1 s1 + c2 s2 + c3 s3 = 0 with s_i^2 = q_i:

    c3^2 q3 - c0^2 - c1^2 q1 - c2^2 q2 = 2 c0 c1 s1 + 2 c0 c2 s2 + 2 c1 c2 s1 s2.
    The exact algebraic step of the t <= 3 zero test (the left side is rational).
    """
    c0, c1, c2, c3 = (unknown(n) for n in ("c0", "c1", "c2", "c3"))
    s1, s2, s3, q1, q2, q3 = (unknown(n) for n in ("s1", "s2", "s3", "q1", "q2", "q3"))
    with given(s1**2 == q1, s2**2 == q2, s3**2 == q3, c0 + c1 * s1 + c2 * s2 + c3 * s3 == 0):
        return show(
            c3**2 * q3 - c0**2 - c1**2 * q1 - c2**2 * q2
            == 2 * c0 * c1 * s1 + 2 * c0 * c2 * s2 + 2 * c1 * c2 * s1 * s2
        )


def eps_sign_tower(uu, s, K):
    """The same eps, built as a tower element uu/2 - K sqrt(1/s), signed by the a4 rule."""
    t = Tower()
    r = Num.const(t, Q(1) / Q(s)).sqrt()  # 1/r
    return (Num.const(t, Q(uu) / 2) - Q(K) * r).sign()


@theorem
def the_eps_test_is_exact_and_matches_the_tower():
    """The radical-free eps test equals the tower sign of the same eps on 400 inputs, all branches.

    eps = uu/2 - K/sqrt(s).  eps >= 0 iff uu r >= 2K iff uu^2 s >= 4 K^2 (both sides >= 0).  This
    closes a5's eps >= 0 gap.  The three branches (eps < 0, = 0, > 0) are each reached.
    """
    rng = random.Random(11)
    seen = set()
    for _ in range(400):
        uu = Q(rng.randint(0, 40), rng.randint(1, 5))
        s = Q(rng.randint(1, 30))
        K = Q(rng.randint(1, 9), rng.randint(1, 4))
        fast = eps_radical_free(uu, s, K)
        if fast != eps_sign_tower(uu, s, K):
            return False
        seen.add(fast)
    zero = eps_radical_free(2, 4, 2) == 0
    pos = eps_radical_free(2, 9, 2) > 0
    neg = eps_radical_free(2, 1, 2) < 0
    return seen == {-1, 0, 1} and zero and pos and neg


@theorem
def the_eps_zero_and_unbound_floor_branches_are_decided():
    """The eps = 0 and eps > 0 periapse-floor branches are exact (a5 section 6a, completed).

    eps = 0: periapse = h^2/(2K) in Q, so periapse >= d iff 2 K d <= h^2 (rational).
    eps > 0: q convex, q(0) = -h^2 <= 0, so periapse >= d iff q(d) <= 0, a depth-1 sign.
    """
    base = {"m": (Q(1), Q(1), Q(1)), "G": Q(1), "q": {(0, 1): Q(4)}, "T": Q(0), "uu": Q(2)}
    z = dict(base)
    z["h2"] = Q(8)  # eps = 1 - 2/2 = 0; periapse = 8/4 = 2
    c1 = peri_floor_oracle(z, Q(1)) > 0
    c2 = peri_floor_oracle(z, Q(3)) < 0
    c3 = peri_floor_oracle(z, Q(2)) == 0
    p = dict(base)
    p["q"] = {(0, 1): Q(9)}  # eps = 1 - 2/3 = 1/3 > 0
    p["h2"] = Q(5)  # q(1) = 2/3 + 4 - 5 = -1/3 <= 0
    c4 = peri_floor_oracle(p, Q(1)) > 0
    p2 = dict(p)
    p2["h2"] = Q(0)  # q(1) = 14/3 > 0
    c5 = peri_floor_oracle(p2, Q(1)) < 0
    return c1 and c2 and c3 and c4 and c5


def tower_bits(depth, B):
    """Worst-case bit size of a rational coordinate after multiplying up to `depth` levels.

    Squaring at a level doubles a coordinate's size; the radicand and carry add O(B).  So
    size_l <= 2 size_{l-1} + (B + 1), size_0 = B, giving 2^n (2B+1) - (B+1) = O(2^n B).
    """
    size = Q(B)
    for _ in range(depth):
        size = 2 * size + (B + 1)
    return size


@theorem
def the_tower_bit_size_recurrence_has_its_closed_form():
    """tower_bits(depth, B) = 2^depth (2B+1) - (B+1); at the F1+A depth 4 it is below 2^5 (B+1).

    This closes a4's "the bit size is not bounded here": for F1's fixed depth the intermediate
    exact rationals stay O(B) bits.
    """
    for B in (1, 2, 5, 9):
        for depth in range(0, 5):
            want = Q((1 << depth) * (2 * B + 1) - (B + 1))
            if tower_bits(depth, B) != want:
                return False
    return tower_bits(4, 9) < (1 << 5) * (9 + 1)


# ---------------------------------------------------------------- named sorries


@theorem
def f1_independence_for_at_most_three_radicals():
    """a1 for n <= 3: distinct squarefree s_1, s_2, s_3 have Q-independent square roots.

    This is the *only* instance of a1 the flat-sum/d-form route uses (three pairs give at most
    three nontrivial classes).  Its algebraic kernel -- the character matrices of size 2, 4, 8
    and the isolate-and-square reductions -- is machine checked above.  What chemlean cannot
    express is the field-tower / automorphism step (no field, no degree, no tower law); the
    hand proof is a1-sqrt-independence.md sections 3-5.  The tower route (F) needs no a1 at all.
    """
    return sorry(
        "a1 for n <= 3: the multiquadratic independence step needs a field, a degree and a "
        "tower law, which chemlean has none of; the kernel (characters, reductions) is checked"
    )


@theorem
def tower_induction_beyond_the_f1_depth():
    """a4's frame is needed only for depth > 4; F1's tower has depth <= 4.

    The per-level step -- the table and the value rules run on a4's own bodies -- is machine
    checked (r2-g10-textbook-sign-tower-induction; a4).  For a fixed depth the frame is the
    finite chain of those steps, no meta-induction.  Only the statement for *unbounded* depth
    remains: chemlean has no induction over nested pairs.
    """
    return sorry(
        "the a4 induction frame for unbounded depth; F1 depth <= 4 is the finite chain of the "
        "machine-checked per-level steps, and chemlean has no induction over a data structure"
    )


@theorem
def v_star_equality_is_not_a_finite_test():
    """v*(d): the critical outward speed of note 16 / H16.

    H16 gives v* as a computable real with sound rational brackets, but equality Rdot = v*(d)
    is the parabolic escape set Z_Q, which is Sigma^0_2 and not Sigma^0_1, so no finite interval
    test decides it.  By CORE-c3-p2 S2-l1, Z is decidable iff a computable separation phi > 0
    exists; by CORE-c3-p2 item 14 no finite order of the ladder shows v* non-algebraic.
    """
    return sorry(
        "H16 supplies the two-outcome brackets; equality is Sigma^0_2, no finite test decides it "
        "(CORE-c3-p2 S2-l1, item 14)"
    )


@theorem
def effective_cad_qe_general():
    """a6: every polynomial formula over Q has an effective quantifier elimination.

    The one-quantifier kernel is proved in b4-a-admission-effective-semialgebraic-qe; the
    general case (Collins CAD with the BPR projection) is quoted (Collins 1975; Basu-Pollack-
    Roy), not read.  F1 needs no QE at all: its decision is a finite sign computation (F).
    """
    return sorry(
        "multi-block effective CAD (Collins/BPR), quoted not read; F1 needs no QE, and the "
        "one-quantifier kernel is proved in b4-a-admission-effective-semialgebraic-qe"
    )


@theorem
def boundary_equality_for_transcendental_images():
    """a7: a start whose section image Phi(x0) lies on a boundary of Omega not given by an integral.

    No exact test is known; this is the open join H-bd of a7-section-propagation.  Integral
    boundaries are decided exactly by a7 Theorem 1 (integral saturation).
    """
    return sorry("open join H-bd: a transcendental image on a non-integral boundary of Omega")


# Prints:
#
#     full certificate decided: True (tower)
#     energy tower vs oracle: -1 -1
@main
def show_leaf():
    m, G = [Q(1), Q(2), Q(3)], Q(1)
    x = [[Q(1), Q(1), Q(0)], [Q(-1, 4), Q(1, 4), Q(1, 8)], [Q(2), Q(0), Q(-1)]]
    v = [[Q(0), Q(1), Q(0)], [Q(-1), Q(0), Q(1, 2)], [Q(1, 1), Q(-1, 3), Q(0)]]
    d = three_body_energy(m, G, x, v)
    cert = inner_certificate(d)
    print("full certificate decided:", cert["bound"], "(tower)")
    print("energy tower vs oracle:", f1_tower_sign(d), f1_oracle_sign(d))
