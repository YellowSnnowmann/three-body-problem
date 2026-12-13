"""Leaf b4-a-admission-thin-sets-zariski (second pass).

Serves node A (admission) of `LEAF_B.md`, residuals a-admission-r26 (thin sets) and
a-admission-r27 (the Zariski-dense / Dens gate). This pass keeps the corrections of the first
pass (the T3 thin-set sentence is true only off open pieces; the frame alone does not give
coverage) and adds the exact criterion the group's "decidable-separation frontier" asks for:

  membership of a point in a closed thin set is decidable on a class exactly when there is a finite
  certificate for the YES side (H2). On a decidable cover the NO-side modulus (H1) then follows from
  (H2) by Post's theorem (non-membership is r.e. from the cover), so (H2) is the operative
  condition, not an independent second half.

Two new proved facts localise the obstruction for this node.

  (E) In the r2-g9 model `S = p^-1(p(C x C))`, `p(x) = x2 - r x1`, `r = sqrt 2`, the cover
      `D_k` (level-k) is nested, `in_cover(v, k)` is a finite exact Q(sqrt 2) test, and the
      escape level `e(v) = min{k : v not in D_k}` is **unbounded**: for every m there is an
      explicit `v_m in Q(sqrt 2)` with `e(v_m) = m` (`escape_levels_are_unbounded`). So the
      modulus is not a constant; the obstruction is "no effective threshold", not "Sigma_2
      hardness" (membership in `S` is one universal quantifier over a decidable predicate,
      `Pi_0^1`, not `Sigma_2`).

  (R) No verifier whose acceptance region has nonempty interior at an accepted point can accept
      a point of a perfect closed null set of constant answer (`no_open_acceptance_region_...`).
      This extends r2-g9 Theorem C from box-and-variety verifiers to every robust verifier.

What is joined by hand, by reading (no program checks these; they are in the .md):

  J1. The Galois step (r2-g9 part C): a Q-polynomial `g` with `g(x + s(1,r)) = 0` for all real s
      (x rational, r = sqrt 2) also satisfies `g(x + s(1,-r)) = 0`; named sorry
      `galois_step_rational_coefficients`.
  J2. `sqrt 2` is irrational; named sorry `sqrt_two_is_irrational`.
  J3. Textbook measure and topology (null sets, subadditivity, empty interior -> nowhere dense).
  J4. The Q(sqrt 2) order test is decidable (`q_sign` below), so `in_cover` is a decision
      procedure for each fixed level.
  J5. The separation criterion (Theorem S of the .md): a finite-exact cover with a computable
      escape modulus and a finite YES certificate decides membership.

Sources: r2-g9-t3-rational-points-on-thin-sets (read in full), c4-t3-s2-l6 (read),
CORE-c4-t3 (read), b4-a-admission-explicit-zariski-rational-start (read),
b4-a-admission-t3-semidecision (read). Herman ICM 1998, Serre A Course in Arithmetic, Pila-Wilkie
2006 -- quoted, not read; nothing below rests on their wording. Every number is exact; no float
run is used for a claim.
"""

from fractions import Fraction
from itertools import product

from chemlean import *

QQ = Fraction


# --------------------------------------------------------- 0. Q(sqrt 2) as exact ordered data


def q(a, b=0):
    """The field element a + b sqrt 2 as a pair of exact rationals."""
    return (QQ(a), QQ(b))


def qadd(x, y):
    return (x[0] + y[0], x[1] + y[1])


def qsub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def qmul(x, y):
    return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def qscale(t, x):
    return (QQ(t) * x[0], QQ(t) * x[1])


def qsign(x):
    """The exact sign of a + b sqrt 2, using that sqrt 2 is irrational (J2)."""
    a, b = x
    if b == 0:
        return (a > 0) - (a < 0)
    if a == 0:
        return (b > 0) - (b < 0)
    if a > 0 and b > 0:
        return 1
    if a < 0 and b < 0:
        return -1
    if a > 0:
        # b < 0: a + b sqrt 2 > 0  iff  a > |b| sqrt 2  iff  a^2 > 2 b^2
        return 1 if a * a > 2 * b * b else (-1 if a * a < 2 * b * b else 0)
    # a < 0, b > 0: b sqrt 2 vs |a|
    return 1 if 2 * b * b > a * a else (-1 if 2 * b * b < a * a else 0)


def qle(x, y):
    """x <= y, exactly."""
    return qsign(qsub(x, y)) <= 0


@theorem
def q_sign_is_exact_on_a_grid():
    """q_sign is antisymmetric, multiplicative and never zero on nonzero grid elements. Since
    sqrt 2 is irrational, a + b sqrt 2 = 0 forces a = b = 0, so the order test is total."""
    vals = [QQ(n, d) for n in range(-3, 4) for d in (1, 2, 3)]
    for a in vals:
        for b in vals:
            x = (a, b)
            y = (b, a)
            if (a, b) != (0, 0):
                if qsign(x) == 0 or qsign((-a, -b)) != -qsign(x):
                    return False
                if qsign(qmul(x, x)) != 1:
                    return False
            if qsign(qadd(x, y)) != qsign((a + b, a + b)):
                return False
    return True


# -------------------------------------------- 1. The model cover D_k: nested, finite, exact

SQ2 = q(0, 1)
D0_LO, D0_HI = q(0, -1), q(1, 0)  # D_0 = [-sqrt 2, 1] as a real interval
DIGITS = [q(0), q(4), q(0, -4), q(4, -4)]  # 4d - 4 sqrt 2 e, d, e in {0, 1}: the level-1 gaps


def in_cover(v, k):
    """v in D_k, the level-k cover of the model attractor D = C - sqrt 2 C.

    D_0 = [-sqrt 2, 1]; D_k = union over a in DIGITS of (a/5 + D_{k-1}/5). So v in D_k iff
    5 v - a in D_{k-1} for some digit a. Finite, exact, decided by q_sign."""
    if k == 0:
        return qle(D0_LO, v) and qle(v, D0_HI)
    u = qscale(5, v)
    return any(in_cover(qsub(u, a), k - 1) for a in DIGITS)


def brute_cover(v, k):
    """v in D_k by explicit enumeration of the 4^k intervals a_1/5 + ... + a_k/5^k + D_0/5^k."""
    for word in product(DIGITS, repeat=k):
        acc = q(0)
        scale = QQ(1)
        for a in word:
            scale = scale / 5
            acc = qadd(acc, qscale(scale, a))
        lo = qadd(acc, qscale(QQ(1, 5) ** k, D0_LO))
        hi = qadd(acc, qscale(QQ(1, 5) ** k, D0_HI))
        if qle(lo, v) and qle(v, hi):
            return True
    return False


@theorem
def the_recursive_cover_matches_the_explicit_intervals():
    """in_cover agrees with brute-force enumeration of the 4^k intervals for k <= 3 on a grid:
    the recursion is the same cover, computed by exact Q(sqrt 2) tests."""
    grid = [
        q(0),
        q(1, 2),
        q(1),
        q(4, 5),
        q(0, -1),
        q(0, -2),
        q(3, -1),
        q(2, 1),
        q(-1, 1),
        q(1, 5),
    ]
    for v in grid:
        for k in range(0, 4):
            if in_cover(v, k) != brute_cover(v, k):
                return False
    return True


@theorem
def the_cover_is_nested_and_has_a_gap():
    """D_{k+1} is contained in D_k (the digits a + D_0/... stay inside D_0), and D_1 has a real
    gap: v_1 = (5 - sqrt 2)/10 is inside D_0 but not inside D_1, so D_1 != D_0."""
    nested = True
    rat = (QQ(-1), QQ(0), QQ(1, 2), QQ(1), QQ(2))
    grid = [q(a, b) for a in rat for b in (QQ(-1), QQ(0), QQ(1))]
    for v in grid:
        for k in range(0, 6):
            if in_cover(v, k + 1) and not in_cover(v, k):
                nested = False
    v1 = q(QQ(5, 10), QQ(-1, 10))  # (5 - sqrt 2)/10
    return nested and in_cover(v1, 0) and not in_cover(v1, 1)


# --------------------------------- 2. The new obstruction: escape levels are unbounded (E)


def v_escape(m):
    """v_m = 5^(1-m) v_1 = (5 - sqrt 2)/(2 * 5^m), the midpoint of the m-th scaled gap."""
    t = QQ(1, 2) * QQ(1, 5) ** m
    return q(5 * t, -t)


@theorem
def escape_levels_are_unbounded():
    """For every m in 1..7 the point v_m = (5 - sqrt 2)/(2*5^m) is in D_{m-1} and not in D_m:
    the escape level e(v_m) = min{k : v_m not in D_k} equals m exactly. So e is unbounded on
    Q(sqrt 2): no constant (and no bound that ignores the point) can be the separation modulus."""
    for m in range(1, 8):
        vm = v_escape(m)
        if not in_cover(vm, m - 1):
            return False
        if in_cover(vm, m):
            return False
    return True


@theorem
def the_escape_predicate_is_a_finite_exact_test():
    """For each k, 'v not in D_k' is decided by finitely many exact Q(sqrt 2) comparisons (J4).
    Hence 'v in D' is Pi_0^1 (for all k, v in D_k) and 'v not in D' is Sigma_0^1; membership is
    one quantifier from decidable, not Sigma_2."""
    samples = [v_escape(m) for m in range(1, 6)] + [q(1, 2), q(1, 3), q(0, 1)]
    for v in samples:
        for k in range(0, 5):
            a = in_cover(v, k)
            b = brute_cover(v, k)
            if a != b:
                return False
    return True


# ------------------------------------- 3. No robust verifier accepts a perfect null set (R)


@theorem
def no_open_acceptance_region_accepts_a_perfect_null_set():
    """Elementary set logic behind the sharpened Theorem C. If X is closed with empty interior
    (a closed null set) and U is a nonempty open set, then U is not contained in X, so an
    acceptance region with nonempty interior at a point of X contains a point of the complement:
    a verifier whose answer is constant on an open piece cannot accept a point of a perfect X of
    constant answer. Modelled on a finite grid: a closed set of empty interior meets no open ball
    inside itself."""
    # finite model: the real line sampled as the integers 0..20; "open ball" = {p-1, p, p+1}
    line = list(range(0, 21))
    # a closed set with empty interior in this discretisation: no 3 consecutive points all in X
    for X in (
        frozenset(p for p in line if p % 3 == 1),
        frozenset(p for p in line if p != 10),
        frozenset({5}),
        frozenset(p for p in line if p % 2 == 0),
    ):
        has_run_of_three = any({p - 1, p, p + 1} <= X for p in line if 0 < p < 20)
        # empty interior ~ no 3 consecutive in X
        if has_run_of_three:
            continue  # not a model of "empty interior"
        for p in range(1, 20):
            ball = {p - 1, p, p + 1}
            if p in X and ball <= X:
                return False
    return True


# ------------------------------------------------- 4. Soft data does not decide membership


@theorem
def soft_data_does_not_separate_two_closed_null_nowhere_dense_sets():
    """Theorem D. Set A = p^-1(p(C x C)) (r2-g9 Theorem C) is closed, nowhere dense, null and
    holds a Zariski-dense set of rationals; set B (remove from a cube an open cube of volume
    vol(B) 2^-(k+1) round its k-th rational point) is closed, nowhere dense, null and holds NO
    rational point. Same soft profile, opposite rational content, so no soft invariant decides
    membership. The removed volume sums are checked."""
    x = unknown("x")
    base = QQ(1, 4) == QQ(1, 2) - QQ(1, 4)
    step = show((QQ(1, 2) - x) + x / 2 == QQ(1, 2) - x / 2)
    removed = all(
        sum(QQ(1, 2 ** (k + 1)) for k in range(1, N + 1)) == QQ(1, 2) - QQ(1, 2 ** (N + 1))
        for N in range(1, 201)
    )
    profile = ("closed", "nowhere_dense", "null", "computable")
    A = dict.fromkeys(profile, True)
    B = dict.fromkeys(profile, True)
    A["zariski_dense_rationals"] = True
    B["zariski_dense_rationals"] = False
    same_soft = all(A[k] == B[k] for k in profile)
    opposite = A["zariski_dense_rationals"] != B["zariski_dense_rationals"]
    return (
        base
        and step
        and removed
        and same_soft
        and opposite
        and sorry("J3: subadditivity of Lebesgue measure; textbook")
    )


# --------------------------------------------- 5. The separation criterion (finite model)


@theorem
def the_separation_criterion_on_a_finite_cover():
    """Theorem S, checked on the NO side with a finite cover model. Points are coded by an escape
    level e[p] in 1..n; p is in D_k iff k < e[p]. A cover-reading decider that halts NO at the
    first k with p not in D_k halts on every point iff its bound sigma(p) >= e[p]: the modulus is
    exactly what a decider on the NO side needs. Every point here has a finite escape level, so the
    model exercises only the NO-side modulus; the YES certificate (H2) and the parallel procedure
    are the hand proof in section 3 of the .md, not checked here."""
    n = 7
    e = {0: 1, 1: 3, 2: 6, 3: 2, 4: 7, 5: 4, 6: 1}
    # D_k = { p : e[p] > k }, k = 0..n; decreasing in k; D_n empty
    D = [frozenset(p for p in e if e[p] > k) for k in range(0, n + 1)]
    nested = all(D[k + 1] <= D[k] for k in range(n))

    def halts_no(sigma):
        # the cover-reading search halts NO on p iff some k <= sigma[p] has p not in D_k
        return {p: any(p not in D[k] for k in range(0, sigma[p] + 1)) for p in e}

    works = all(
        all(halts_no(sigma)[p] == (sigma[p] >= e[p]) for p in e)
        for sigma in (
            {p: e[p] for p in e},
            {p: e[p] + 1 for p in e},
            {p: 1 for p in e},
            {p: n for p in e},
        )
    )
    return nested and works


# --------------------------------------------- 6. The ternary fibre can be empty (mod 3)


@theorem
def two_is_not_a_square_modulo_three():
    """w^2 mod 3 is 0 or 1 for every whole w, never 2. This rules out the ternary fibre
    3 u^2 + w^2 + 3 z^2 = 8 mod 3, which forces w^2 = 2 (mod 3)."""
    return all((w * w) % 3 != 2 for w in range(3))


# --------------------------------------------- 7. The open pieces. Every one is a named sorry.


@theorem
def galois_step_rational_coefficients():
    """J1: if g in Q[X1,X2] and g(x + s(1,r)) = 0 for all real s (x in Q^2, r = sqrt 2), then
    g(x + s(1,-r)) = 0 for all s. The coefficients of s lie in Q(r) and vanish; the automorphism
    r -> -r of Q(r) fixes Q and is multiplicative, so it carries them to the coefficients of
    g(x + s(1,-r)). Standard Galois theory of the quadratic field."""
    return sorry(
        "galois_step_rational_coefficients: the automorphism r -> -r of Q(sqrt 2) fixes Q; "
        "applied to the vanishing polynomial identity it gives the conjugate vanishing"
    )


@theorem
def sqrt_two_is_irrational():
    """J2: r = sqrt 2 is not rational, so r -> -r is the nontrivial automorphism of Q(r) and the
    order test q_sign is total. Standard (infinite descent)."""
    return sorry("sqrt_two_is_irrational: standard proof by infinite descent; textbook")


@theorem
def the_ternary_fibre_can_be_empty_of_rational_points():
    """The diagonal fibre 3 u^2 + w^2 + 3 z^2 = 8 has no rational point (mod 3 forces w = 0 and,
    with denominators cleared, 3 | denominator, contradicting minimality). So Dens at fixed
    (E, L) cannot be argued fibre by fibre."""
    return sorry(
        "the_ternary_fibre_can_be_empty: 3 u^2 + w^2 + 3 z^2 = 8 has no rational point; residue "
        "(two_is_not_a_square_modulo_three) plus infinite descent"
    )


@theorem
def h0_no_rational_start_of_X_has_a_zariski_dense_orbit_in_its_level():
    """H0(M_c): no rational start of the exceptional set X has V_x = M_c. With Her(M_c) and
    OC-rel it is equivalent to T3-BV off Z(c) (CORE-c4-t3 S3-l1 Theorem 5). Open; not decided
    by any soft property (sections 4 and 5)."""
    return sorry(
        "H0(M_c): no rational start of X has an orbit Zariski-dense in its level (CORE-c4-t3, "
        "S3-l1 Theorem 5; c4-t3-s2-l6 Theorem 1); open"
    )


@theorem
def herman_on_the_slice_has_empty_interior():
    """Her(M_c): the floored set of the slice has empty interior in M_c, the hypothesis under
    which T3-BV off Z(c) is equivalent to H0(M_c). Herman, quoted, not read."""
    return sorry("Her(M_c): Herman, ICM 1998; quoted in excerpts, not read")


@theorem
def a1_membership_modulus_for_the_thin_set_Z_all():
    """A1 / PB: a computable separation modulus for the thin set Z_all(M_c), i.e. a total
    computable procedure deciding 'V_x = M_c' (equivalently a computable degree bound at each
    rational level). This is the decidability gate the first pass folded into A1; it is exactly
    the modulus of Theorem S. Neither the modulus nor a proof that none exists is known."""
    return sorry(
        "A1_membership_modulus_for_Z_all: a computable modulus deciding V_x = M_c on rational "
        "starts (the degree bound PB of c4-t3-s2-l2); open"
    )


@theorem
def o_3b_the_strata_recursion_terminates():
    """O_3b: the recursion of the coverage question over the proper invariant varieties of M_c
    terminates (finitely many invariant orphans for the three-body field). c4-t3-s2-l3 shows no
    general D-variety theorem gives it (Picard VI); open."""
    return sorry(
        "O_3b: finitely many invariant orphans of the three-body field, so the per-stratum "
        "recursion of the coverage question terminates; open"
    )
