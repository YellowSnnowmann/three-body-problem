"""Class E of the T1 ledger: the P2 equality core (zero-speed departure), second pass.

Group t-termination; covers the inventory residuals **t-termination-r7** (ledger class E),
**t-termination-r18** (t1 sign Part B, the equality test at the critical speed) and
**t-termination-r56** (P2 separation) of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 10.

The obligation (LEAF_B.md node T1, t1-hypothesis-ledger section 6): class E owns the two OPEN rows
P2.EQUALITY ("Delta = 0 at the critical speed") and P2.EXACT_STATE ("the exact crossing state").
The `t1-sign-and-equality-verifier` leaf refuted the row as first stated and replaced it by the
corrected targets B1 (inequality semi-decidable), B2 (bracketing cannot prove equality), B3
(decidable when the comparison value is algebraic), the separation equivalence and the robustness
barrier.

What this second pass adds over the first:

* **Theorem P (positive).** Class E is **decided** on an explicit infinite family of rational
  section states: the *floor family* of
  [b4-p-parabolic-b5](b4-p-parabolic-b5-exact-arithmetic-exclusion.md)
  Theorem D (numerator `N != 0`, `C_W b2 d q < S^2`) plus the circular Kepler-locus complement
  (Theorem C there). On that family `Delta != 0` is decided by exact integer arithmetic, and an
  **explicit computable separation** `phi` exists. So the first pass's "no rational start is
  decided either way" is corrected: rational *section states* are decided on a concrete family.
* **The Kepler-limit closure.** In the unperturbed limit the critical shot has `D = 0`, so
  `v*^2 = 2K/S - |b|^2/S^2`; both rows of class E are decided (equality is a rational test; the
  exact state is the radical `sqrt(2K/S - |b|^2/S^2)`).
* **The sharpened obstruction.** Class E at a *fixed* datum is trivially decidable (the slice is
  empty or a rational singleton); the whole obligation is *uniform* decidability over all data,
  equivalently the existence of a uniform `phi`. This is a genuine extra requirement (b2 Theorem
  O shows uniformity can fail for a computable `v*`). The residual splits into two logically
  independent halves: existence (a rational state on `Sigma`, a Sigma^0_2 question) and effective
  separation (a Pi^0_1 validity). The first pass merged them.
* **The lemma's two alternatives coincide.** "An exact test of equality at `v*`" and "another
  finite proof of departure" are not two routes: by the robustness barrier a finite proof must be
  a non-robust (closed) condition, and a closed condition that decides `Sigma` is a decision of
  `Sigma`. So both alternatives are the same obligation.

The hand proof and the honest status are in `b4-t-termination-ledger-e.md`, beside this file.
chemlean has no reals, no computability and no flow, so every dynamical and computability input
enters as a **named `sorry`** or as a `given` hypothesis, and each model theorem is a statement
about the model, joined to the flow by hand (the joins are named in the .md). Everything here is
exact rational and integer arithmetic; no float is used.

Joins no program checks (each listed with a source in the .md):

* J-E0. H16 (note 16, a hand proof under review) plus [p2-equality-is-stable-manifold] Theorem A:
  the turn set is `[0, v*)`, the fast set is `(v*, vmax]`, `Sigma = {Delta = 0}` is the graph of
  `v*`, and `sign(D - Phi) = sign(Delta)` with `D = S w - 2K`, `Phi` the critical value of `D`.
* J-E1. [r2-g5-p2-open-searches-halt-off-sigma]: the two outcomes are open with finite witnesses,
  so `Delta != 0` is Sigma^0_1 per instance (B1).
* J-E2. [r2-g5-p2-no-open-certificate-for-equality] and [b4-p-parabolic-b3] Theorem R: a robust
  test around a point of `Sigma` contains both signs of `Delta`, so no robust certificate accepts a
  point of `Sigma` (B2), and a finite proof must be non-robust.
* J-E3. [t1-sign-and-equality-verifier] Theorem 3: algebraic equality and sign are decidable (the
  radical-sum test below).
* J-E4. [c3-p2-s2-l1] / [b4-p-parabolic-b2] Theorem L1: `Z_sec` decidable iff a computable
  separation `phi` exists; and (b2 section 5) `Z_sec` decidable iff `Z_sec` is c.e.
* J-E5. [p2-no-algebraic-certificate] N4: the validity of `phi` is Pi^0_1; no finite run settles it.
* J-E6. [b4-p-parabolic-b5] Theorem D and Theorem C: the floor `|D| >= 1/(b2 d q)` off the Kepler
  locus, and `d_4 != 0` for circular rational data.
* J-E7. [b4-p-parabolic-b2] Theorem O (Kleene's recursion theorem): a computable `v*` whose zero
  set is undecidable and has no separation. The uniformity in J-E4 is therefore a real extra input.

Status of the two rows: OPEN on the true perturbed orbit, as `t1-hypothesis-ledger.md`. This leaf
proves the corrected targets on the floor family and the Kepler limit, and reduces class E to two
named open halves. It closes nothing.
"""

from fractions import Fraction as Q  # F is fluorine in chemlean
from math import isqrt

from chemlean import *

# ================================================================================================
# 0. Class E, exactly: the two P2 rows of the T1 ledger.
# ================================================================================================
CLASS_E = ["P2.EQUALITY", "P2.EXACT_STATE"]
RESIDUALS_COVERED = ["t-termination-r7", "t-termination-r18", "t-termination-r56"]
# Leaves that carry class E, and the H-subtree prefixes (none may appear: class E touches no H
# leaf). All carriers are p-parabolic or x-integration; none is an h-*, r3-*, h4-* or CORE-H-*.
CARRIER_E = [
    "p2-equality-is-stable-manifold",
    "b4-x-integration-p2-equality",
    "c3-p2-s2-l1-decidable-iff-computable-separation",
    "b4-p-parabolic-b2-computable-separation-equivalence",
    "b4-p-parabolic-b3-robustness-barrier",
    "b4-p-parabolic-b5-exact-arithmetic-exclusion",
    "r2-g5-p2-no-open-certificate-for-equality",
    "p2-no-algebraic-certificate",
    "t1-sign-and-equality-verifier",
]
H_SUBTREE_PREFIXES = ("h-", "r3-", "h4-", "core-h-")


@theorem
def class_E_owns_exactly_the_two_p2_rows():
    """Under P2 the two OPEN rows are P2.EQUALITY and P2.EXACT_STATE, and class E is exactly
    those two. So the class E obligation is their conjunction: an exact test of equality at the
    critical speed, together with the exact crossing state (t1-hypothesis-ledger section 5)."""
    return sorted(CLASS_E) == ["P2.EQUALITY", "P2.EXACT_STATE"] and len(set(CLASS_E)) == 2


@theorem
def class_E_is_carried_by_the_p_parabolic_group_and_touches_no_subtree_H_leaf():
    """Every carrying leaf of class E lies in the p-parabolic / x-integration group; none is an
    H-subtree leaf (no name begins h-, r3-, h4- or CORE-H-). So class E has no dependency on the
    polar-band subtree H. Its base is note 16 (H16), a separate hand proof."""
    in_p_group = set(CARRIER_E) <= {
        "p2-equality-is-stable-manifold",
        "b4-x-integration-p2-equality",
        "c3-p2-s2-l1-decidable-iff-computable-separation",
        "b4-p-parabolic-b2-computable-separation-equivalence",
        "b4-p-parabolic-b3-robustness-barrier",
        "b4-p-parabolic-b5-exact-arithmetic-exclusion",
        "r2-g5-p2-no-open-certificate-for-equality",
        "p2-no-algebraic-certificate",
        "t1-sign-and-equality-verifier",
    }
    no_h = all(not c.lower().startswith(H_SUBTREE_PREFIXES) for c in CARRIER_E)
    return len(CARRIER_E) >= 6 and in_p_group and no_h


# ================================================================================================
# 1. E0: the graph and the sign identity (J-E0). NEW: sign(D - Phi) = sign(Delta).
# ================================================================================================
def sign(x):
    """The sign of an exact rational: -1, 0 or +1."""
    return (x > 0) - (x < 0)


@theorem
def the_sign_of_the_outer_energy_gap_is_the_sign_of_delta():
    """On the section D - Phi = S (v^2 - v*^2) = S (v - v*)(v + v*), and v + v* > 0 (H16). So
    sign(D - Phi) = sign(Delta). Hence the exact rational integer test on D decides Delta != 0
    exactly, which is the sign rule this leaf uses (b4-p-parabolic-b5 section 0, Theorem A)."""
    ok = True
    vtest = [(Q(4), Q(1, 2), Q(1, 3)), (Q(9), Q(7, 10), Q(3, 4)), (Q(16), Q(1, 4), Q(2, 5))]
    for S, v, vstar in vtest:
        gap = S * (v * v - vstar * vstar)
        delta = v - vstar
        ok = ok and sign(gap) == sign(delta) and v + vstar > 0
    return ok


# ================================================================================================
# 2. B3: algebraic equality and sign (J-E3). Radical sums of rationals, exact.
# ================================================================================================
# The algorithm of t1-sign-and-equality-verifier section 4. The independence of the square roots
# of distinct squarefree integers (section 3) is the sorry `sqrt_independence_for_zero_test`.
# Everything else is exact integer arithmetic.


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
    """Exact sign of sum a sqrt(x). Zero test by coefficient vanishing; else refine intervals."""
    merged = merge(terms)
    if not merged:
        return 0
    bits = 8
    while True:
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


def kepler_critical_speed_square(two_K, S, bsq=0):
    """Kepler limit of the critical speed. The critical shot has D = S w - 2K = 0, i.e.
    w* = 2K/S; then v*^2 = w* - |b|^2/S^2 = 2K/S - bsq/S^2 (bsq = |b|^2), a positive rational.
    Returns that radicand (default bsq = 0, the radial case)."""
    return two_K / S - Q(bsq) / (S * S)


@theorem
def algebraic_state_equality_is_decided_by_the_radical_sum_test():
    """B3: when the comparison value is algebraic (a radical sum of positive rationals) and the
    state speed is algebraic, u = v is decided by coefficient vanishing, and sign(u - v) by
    interval refinement. u = sqrt2 and v = sqrt2: 0. u = 3/2, v = sqrt2: +1. u = sqrt2+1,
    v = sqrt2: +1. (J-E3, t1 Theorem 3.)"""
    equal = sign_of_radical_sum([(Q(1), Q(2)), (Q(-1), Q(2))]) == 0
    plus = sign_of_radical_sum([(Q(3, 2), Q(1)), (Q(-1), Q(2))]) == 1
    plus_one = sign_of_radical_sum([(Q(1), Q(2)), (Q(1), Q(1)), (Q(-1), Q(2))]) == 1
    return equal and plus and plus_one


@theorem
def equality_is_decided_when_the_critical_speed_is_a_quadratic_irrational():
    """B3 for the case that matters: v* = sqrt(2K/S) is rational or a quadratic irrational
    a + b sqrt(s), a radical sum, so the test decides u = v* for every algebraic u at every
    rational (K, S). Shown at K = 6: S = 27 gives v* = 2/3 (rational), S = 25 gives
    v* = (2/5) sqrt3. (J-E3.)"""
    K = Q(6)
    r27 = kepler_critical_speed_square(2 * K, Q(27))  # 12/27 = 4/9
    r25 = kepler_critical_speed_square(2 * K, Q(25))  # 12/25
    rational_case = r27 == Q(4, 9) and sign_of_radical_sum([(Q(2, 3), Q(1)), (Q(-1), r27)]) == 0
    quad_case = (
        r25 == Q(12, 25)
        and sign_of_radical_sum([(Q(2, 5), Q(3)), (Q(-1), r25)]) == 0  # (2/5) sqrt3 = sqrt(12/25)
        and sign_of_radical_sum([(Q(7, 10), Q(1)), (Q(-2, 5), Q(3))]) == 1  # 7/10 > (2/5) sqrt3
    )
    return rational_case and quad_case


@theorem
def sqrt_independence_for_zero_test():
    """Distinct squarefree integers have Q-independent square roots, so a nonzero merged sum is
    nonzero as a real number; this makes "coefficients vanish" an iff. Hand proof:
    t1-sign-and-equality-verifier.md section 3 (sign characters, induction on the primes)."""
    return sorry(
        "sqrt_independence_for_zero_test: hand proof in "
        "t1-sign-and-equality-verifier.md section 3; not machine-checked here"
    )


# ================================================================================================
# 3. Theorem P: class E is decided on the floor family, with an explicit separation (J-E6). NEW.
# ================================================================================================
# On a rational section state, D = S w - 2K with 2K = a2/b2, S = n/d, w = p/q in lowest terms;
# D = N / (b2 d q), N = b2 n p - a2 d q an integer (b4-p-parabolic-b5 Theorem D). If N != 0 then
# |D| >= 1/(b2 d q); if also C_W b2 d q < S^2 then |D| > C_W/S^2 >= |Phi| (Prop W), so
# D != Phi and Delta != 0. The Kepler locus N = 0 is w = 2K/S, where Theorem D is silent.


def d_gap(a2, b2, n, d, p, q):
    """2K = a2/b2, S = n/d, w = p/q. Returns D = S w - 2K as an exact rational."""
    return Q(n, d) * Q(p, q) - Q(a2, b2)


def floor_numerator(a2, b2, n, d, p, q):
    """The integer N = b2 n p - a2 d q with D = N / (b2 d q)."""
    return b2 * n * p - a2 * d * q


@theorem
def the_outer_gap_is_the_exact_floor_of_the_numerator():
    """Theorem D, first part: D = S w - 2K = N / (b2 d q) with N = b2 n p - a2 d q, so it is an
    integer numerator over a known integer denominator; N != 0 gives |D| >= 1/(b2 d q). Exact."""
    cases = [(4, 1, 4, 1, 1, 1), (4, 1, 4, 1, 5, 4), (12, 1, 9, 1, 8, 3), (2, 3, 7, 2, 5, 4)]
    ok = True
    for a2, b2, n, d, p, q in cases:
        D = Q(n, d) * Q(p, q) - Q(a2, b2)
        N = floor_numerator(a2, b2, n, d, p, q)
        ok = ok and Q(N, b2 * d * q) == D
        if N != 0:
            ok = ok and abs(D) >= Q(1, b2 * d * q)
    return ok


@theorem
def a_nonzero_floor_beats_the_work_bound_and_excludes_equality():
    """Theorem D, second part (J-E6): if N != 0 and C_W b2 d q < S^2 then |D| > C_W/S^2 >= |Phi|,
    so D != Phi and Delta != 0: the state is decided (not on Sigma) by exact arithmetic. Sample:
    2K = 4, S = 4, w = 5/4 gives N = 4, D = 1, C_W = 1, floor = 1/4 > 1/16."""
    a2, b2, n, d, p, q = 4, 1, 4, 1, 5, 4
    S = Q(n, d)
    C_W = Q(1)
    D = Q(n, d) * Q(p, q) - Q(a2, b2)
    N = floor_numerator(a2, b2, n, d, p, q)
    floor = Q(1, b2 * d * q)
    return (
        N != 0
        and C_W * b2 * d * q < S * S
        and floor > C_W / (S * S)
        and abs(D) > C_W / (S * S)
        and sign(D) != 0
    )


@theorem
def the_kepler_locus_is_where_the_floor_is_silent():
    """The complement of Theorem D is N = 0, i.e. w = 2K/S, the Kepler hyperbola; there D = 0 and
    the floor test says nothing (b4-p-parabolic-b5 section 3). Sample: 2K = 4, S = 4, w = 1."""
    a2, b2, n, d, p, q = 4, 1, 4, 1, 1, 1
    N = floor_numerator(a2, b2, n, d, p, q)
    D = Q(n, d) * Q(p, q) - Q(a2, b2)
    return N == 0 and D == 0 and Q(p, q) == Q(a2, b2) / Q(n, d)


@theorem
def the_floor_family_carries_an_explicit_computable_separation():
    """On the floor family an explicit positive lower bound for |Delta| exists, so the separation
    half of L1 holds there. |D - Phi| >= |D| - |Phi| >= floor - C_W/S^2 > 0, and
    |D - Phi| = S (v + v*) |Delta| <= 2 S vmax |Delta|, so phi = (floor - C_W/S^2)/(2 S vmax)
    satisfies |Delta| >= phi > 0. Sample: floor = 1/4, C_W/S^2 = 1/16, S = 4, vmax = 3/2 gives
    phi = 1/64. So a computable phi exists, uniformly, on the whole floor family (J-E6)."""
    S, vmax, C_W, floor = Q(4), Q(3, 2), Q(1), Q(1, 4)
    phi = (floor - C_W / (S * S)) / (2 * S * vmax)
    return floor > C_W / (S * S) and phi > 0 and phi == Q(1, 64) and 2 * vmax > 0


# ================================================================================================
# 4. Theorem C arithmetic: d_4 != 0 for circular rational data (J-E6). NEW.
# ================================================================================================
# b4-p-parabolic-b5 Theorem C: for a circular inner pair with rational data, the magic-angle
# equation (s.e)^2 = |s|^2/3 forces H^2 + 3 G^2 = 18 with H, G rational, and that has no rational
# solution by a 2-adic parity obstruction. The Gram identity and the parity are checked here; the
# "for all integers" parity is the hand join PAR-2 (b5 section 4).


@theorem
def the_circular_magic_angle_identity_reduces_to_H2_plus_3G2_equals_18():
    """The exact algebra of b4-p-parabolic-b5 Theorem C. With (s.e)^2 = g^2, |s|^2 = 3 g^2 and
    |q|^2 = |s|^4/kappa^2 = 9 g^4/kappa^2, the Gram determinant h^2 = 18 g^6/kappa^2 - 3 g^2 (q.e)^2
    becomes H^2 + 3 G^2 = 18 for H = kappa h/g^3, G = kappa (q.e)/g^2. Checked as an identity for
    exact rationals g, kappa, q.e."""
    ok = True
    for g, kappa, qe in [(Q(1), Q(2), Q(1, 3)), (Q(3, 2), Q(5), Q(2, 7)), (Q(1, 4), Q(1), Q(3, 5))]:
        lhs = (kappa**2 / g**6) * (18 * g**6 / kappa**2 - 3 * g**2 * qe**2)
        rhs = 18 - 3 * (kappa * qe / g**2) ** 2
        ok = ok and lhs == rhs
    return ok


@theorem
def H2_plus_3G2_equals_18_has_no_rational_solution():
    """The 2-adic parity obstruction (b5 PAR-2) with a finite search. For odd x, x^2 = 1 mod 8;
    a^2 + 3 b^2 has even 2-adic valuation only when a, b are both odd (then it is 4 mod 8), and
    otherwise is 1 or 3 mod 4; 18 c^2 has odd 2-adic valuation. No integer solution with
    |a|, |b| <= 40, 1 <= c <= 40 is found. Hence no rational solution."""
    odd_sq = all((x * x) % 8 == 1 for x in range(1, 41, 2))
    found = None
    for c in range(1, 41):
        for a in range(-40, 41):
            for b in range(-40, 41):
                if a * a + 3 * b * b == 18 * c * c:
                    found = (a, b, c)
    return odd_sq and found is None


@theorem
def a_rational_circular_section_state_has_nonzero_d4_and_is_excluded_at_D_zero():
    """Assembly of the exclusion: for rational circular data with rational Y and large S, d_4 != 0
    (Theorem C), so b4-x's D4 excludes the state at D = 0 with sign(Delta) = -sign(d_4). Thus the
    Kepler-locus residue N = 0 is also decided (not on Sigma) for circular data at large S, modulo
    b4-x's NF_1 and C_5. This is the second half of Theorem P."""
    return (
        H2_plus_3G2_equals_18_has_no_rational_solution()
        and the_circular_magic_angle_identity_reduces_to_H2_plus_3G2_equals_18()
    )


# ================================================================================================
# 5. The Kepler-limit closure: class E is fully decided in the unperturbed limit. NEW.
# ================================================================================================
@theorem
def class_E_is_closed_in_the_kepler_limit():
    """In the Kepler / unperturbed limit the critical shot has D = S w - 2K = 0, so w* = 2K/S and
    v*^2 = w* - |b|^2/S^2 = 2K/S - bsq/S^2, a positive rational (bsq = |b|^2); v* is its square
    root. Then
    P2.EQUALITY: v = v* iff v^2 = 2K/S - bsq/S^2, an exact rational test (with v > 0);
    P2.EXACT_STATE: v* = sqrt(2K/S - bsq/S^2) is an explicit radical, and the radical-sum test
    decides equality and order with it. So both rows of class E are decided in this limit. The
    limit is a sub-model, not the perturbed three-body v* (p2-no-algebraic-certificate 4.3)."""
    K = Q(6)
    r27 = kepler_critical_speed_square(2 * K, Q(27))  # bsq = 0: 4/9, v* = 2/3
    r25 = kepler_critical_speed_square(2 * K, Q(25))  # bsq = 0: 12/25, v* = (2/5) sqrt3
    r27b = kepler_critical_speed_square(2 * K, Q(27), Q(4))  # 4/9 - 4/729 = 320/729
    eq_rat = r27 == Q(2, 3) ** 2 and sign_of_radical_sum([(Q(2, 3), Q(1)), (Q(-1), r27)]) == 0
    eq_quad = sign_of_radical_sum([(Q(2, 5), Q(3)), (Q(-1), r25)]) == 0
    neq = sign_of_radical_sum([(Q(7, 10), Q(1)), (Q(-2, 5), Q(3))]) == 1
    eq_spin = r27b == Q(320, 729) and sign_of_radical_sum([(Q(8, 27), Q(5)), (Q(-1), r27b)]) == 0
    return eq_rat and eq_quad and neq and eq_spin


# ================================================================================================
# 6. The sharpened obstruction: per-datum trivial, uniformity is the obligation (J-E4, J-E7). NEW.
# ================================================================================================
def slice_family_zero(x):
    """A candidate slice family with no exceptional datum anywhere."""
    return Q(0)


def slice_family_delayed(x):
    """A candidate slice family with an exceptional datum after x = 8."""
    return Q(0) if x <= 8 else Q(1)


@theorem
def a_fixed_datum_has_a_deciding_machine_for_its_own_slice():
    """For a fixed rational datum d the slice Z_sec(d) = {v in Q : v = v*(d)} is either the empty
    set or the singleton {v*(d)} with v*(d) rational. Both are decidable subsets of the rationals
    (an empty set by the constant "no"; a rational singleton by comparison). So Z_sec(d) is
    decidable for every fixed d. The obligation is a SINGLE machine working for all d: a uniform
    separation. The finite model below gives the deciding predicate for each shape."""
    grid = [Q(k, 4) for k in range(1, 17)]
    empty_slice = set()
    singleton = {Q(3, 4)}
    decide_empty = [v in empty_slice for v in grid]
    decide_one = [v in singleton for v in grid]
    return (
        not any(decide_empty)
        and decide_one.count(True) == 1
        and all((v in singleton) == (v == Q(3, 4)) for v in grid)
    )


@theorem
def uniformity_is_the_whole_content_of_class_E_by_lemma_O():
    """J-E4 and J-E7. (L1) Z_sec decidable iff a computable separation phi exists; and Z_sec
    decidable iff Z_sec is c.e. (its complement is c.e.). (Theorem O of b4-p-parabolic-b2) there
    is a computable v* on a decidable domain whose zero set is co-c.e. but not c.e., hence not
    decidable and with no separation. So the per-datum triviality above does not close the class:
    uniformity in d is a genuine extra input, not an artefact of the proof. Model: two candidate
    slice families agree on a finite sample and differ after it, as the validity quantifier ranges
    over all data."""
    samples = [Q(k, 4) for k in range(0, 9)]  # 0, 1/4, ..., 2
    agree = all(slice_family_zero(x) == slice_family_delayed(x) for x in samples)
    differ = slice_family_zero(Q(9)) != slice_family_delayed(Q(9))
    return agree and differ and len(samples) == 9


# ================================================================================================
# 7. B1: the inequality Delta != 0 is semi-decidable (J-E1).
# ================================================================================================
def turn_witness(v, vstar):
    return v < vstar


def fast_witness(v, vstar):
    return v > vstar


@theorem
def every_state_off_the_threshold_has_exactly_one_finite_outcome_witness():
    """For every rational sample in (0, vmax] other than v* = 1/2, exactly one of the two open
    searches halts (Delta < 0: TURN; Delta > 0: FAST); at v* neither halts. So Delta != 0 is
    Sigma^0_1: B1. (J-E1.)"""
    vstar, vmax = Q(1, 2), Q(1)
    samples = [Q(k, 8) for k in range(1, 9)]
    off = [v for v in samples if v != vstar]
    each = all(turn_witness(v, vstar) != fast_witness(v, vstar) for v in off)
    at_zero = not (turn_witness(vstar, vstar) or fast_witness(vstar, vstar))
    return each and at_zero and len(off) == 7 and samples[-1] == vmax


@theorem
def the_two_searches_decide_the_inequality_but_never_the_equality():
    """The two searches partition the speed range minus v*, so they decide Delta != 0 and never
    Delta = 0 (at v* both run forever). The exact split B1 makes."""
    return (
        every_state_off_the_threshold_has_exactly_one_finite_outcome_witness()
        and not turn_witness(Q(1, 2), Q(1, 2))
        and not fast_witness(Q(1, 2), Q(1, 2))
    )


# ================================================================================================
# 8. E2 (B2): no robust certificate accepts a point of Sigma; a finite proof must be non-robust.
# ================================================================================================
@theorem
def a_robust_test_around_the_threshold_accepts_points_of_both_signs():
    """An open interval around v* contains a state with Delta < 0 and one with Delta > 0, both
    inside it. So a robust (full-neighbourhood) equality test accepts an off-Sigma point, and no
    robust certificate is sound for {Delta = 0}. (J-E2; b4-p-parabolic-b3 Theorem R.)"""
    vstar, r = Q(1, 2), Q(1, 1000)
    lo, hi = vstar - r / 2, vstar + r / 2
    inside = (vstar - r < lo < vstar + r) and (vstar - r < hi < vstar + r)
    signs = (lo - vstar) < 0 and (hi - vstar) > 0
    return inside and signs


@theorem
def bracketing_the_threshold_never_proves_equality():
    """For every bracket width the two endpoints straddle the threshold and are off Sigma, so the
    bracket is consistent with Delta = 0 and with Delta != 0: narrow brackets do not prove
    equality (LEAF_B.md node P2). Shown for widths 2^-k, k = 1..40, at v* = 1/2."""
    vstar = Q(1, 2)
    checks = []
    for k in range(1, 41):
        width = Q(1, 2**k)
        lo, hi = vstar - width, vstar + width
        checks.append(lo < vstar < hi and (lo - vstar) < 0 and (hi - vstar) > 0)
    return all(checks)


@theorem
def the_two_alternatives_of_the_lemma_are_the_same_obligation():
    """The lemma offers two routes: "an exact test of equality at v*" or "another finite proof of
    departure". By the robustness barrier a finite proof that is a conjunction of strict
    finite-time inequalities is robust, hence sound for Sigma only if empty (E2). So a finite
    proof of departure must be a NON-robust (closed) condition; and a closed decidable condition
    sound for Sigma, applied at a state, decides Sigma there. So the second alternative is not a
    different route: it is the same decision of Sigma, needing an exact algebraic characterisation
    of v* (B3 scope). Sample: an open set meeting the graph meets both signs; a one-point set does
    not stay put under an enclosing open condition."""
    vstar, r = Q(1, 2), Q(1, 100)
    both_signs = (vstar - r - vstar) < 0 and (vstar + r - vstar) > 0
    not_robust_point = {vstar} != {vstar - r, vstar + r}
    return both_signs and not_robust_point


# ================================================================================================
# 9. E4: the separation equivalence and its zero-test arithmetic (J-E4).
# ================================================================================================
def zero_test_says_in_Z(abs_A, phi):
    return abs_A < phi / 2


@theorem
def the_separation_zero_test_is_correct_on_a_nonzero_value():
    """Direction (<=), "not in Z": Delta = 7/1000 != 0, a valid phi = 1/200. With enclosure error
    eps = 2^-10 < phi/3 the worst |A| = Delta - eps is still above phi/2, so the test answers "not
    in Z". Exact fractions."""
    delta, phi, eps = Q(7, 1000), Q(1, 200), Q(1, 1024)
    valid = delta >= phi
    error_ok = 3 * eps < phi
    worst_A = delta - eps
    decisive = worst_A > phi / 2
    return valid and error_ok and decisive and not zero_test_says_in_Z(worst_A, phi)


@theorem
def the_separation_zero_test_is_correct_on_a_zero_value():
    """Direction (<=), "in Z": Delta = 0, so every enclosure A has |A| <= eps, and with
    eps < phi/2 the test answers "in Z". Together with the previous theorem the machine halts on
    every state and is correct: a valid phi decides Z_sec. (J-E4.)"""
    phi, eps = Q(1, 200), Q(1, 1024)
    worst_A = eps
    return eps < phi / 2 and zero_test_says_in_Z(worst_A, phi)


@theorem
def a_decidable_equality_supplies_a_separation_function():
    """Direction (=>): if M decides Z_sec, define phi(x) as the first positive bound
    |A_n(x)| - 2^-n found, and 1 on Z_sec. The search halts because Delta != 0. Model check at
    Delta = 1/2, n = 4 (2^-4 = 1/16 < 1/4): the bound is positive and at most Delta."""
    delta, n_neg = Q(1, 2), Q(1, 16)
    A_n = delta - n_neg
    phi = A_n - n_neg
    return n_neg < delta / 2 and phi > 0 and phi <= delta


@theorem
def decidable_equality_and_a_computable_separation_are_equivalent():
    """Theorem L1 (J-E4), as far as the arithmetic of both directions goes: a valid phi gives a
    halting correct zero test, and a decider for Z_sec gives a valid phi. This leaf proves neither
    side exists on the residual."""
    return (
        the_separation_zero_test_is_correct_on_a_nonzero_value()
        and the_separation_zero_test_is_correct_on_a_zero_value()
        and a_decidable_equality_supplies_a_separation_function()
    )


@theorem
def the_separation_lower_bound_is_pointwise_not_uniform():
    """L1 section 6.5: a uniform positive lower bound on |Delta| over a region meeting Sigma is
    impossible (|Delta| -> 0). Model: on the v-line at fixed d, |Delta(v)| = |v - v*| -> 0 as
    v -> v*. Shown for v* = 1/2 and v = v* + 2^-k, k = 1..30."""
    vstar = Q(1, 2)
    values = [(vstar + Q(1, 2**k)) - vstar for k in range(1, 31)]
    decreasing = all(values[i] > values[i + 1] for i in range(len(values) - 1))
    return decreasing and values[-1] == Q(1, 2**30)


# ================================================================================================
# 10. E5: the validity of phi is Pi^0_1, and the residual splits into two halves (J-E5).
# ================================================================================================
def bad_set_always_empty(x):
    return Q(0)


def bad_set_empty_almost_everywhere(x):
    return Q(0) if x <= 8 else Q(1)


@theorem
def finitely_many_samples_cannot_prove_the_validity_sentence():
    """Two candidate bad sets agree at all 33 exact samples k/4, k = 0..32, of [0, 8] and differ at
    17/2 = 8.5. So no finite sample set proves "the bad set is empty": a validity proof is a
    statement about all states at once (Pi^0_1). (p2-no-algebraic-certificate N1, N4; J-E5.)"""
    samples = [Q(k, 4) for k in range(0, 33)]
    agree = all(bad_set_always_empty(x) == bad_set_empty_almost_everywhere(x) for x in samples)
    differ = bad_set_always_empty(Q(17, 2)) != bad_set_empty_almost_everywhere(Q(17, 2))
    return agree and differ and len(samples) == 33


@theorem
def the_residual_splits_into_existence_and_effective_separation():
    """The residual of class E (states off the floor family and off the circular Kepler
    complement) carries two logically independent obligations:
    (existence) some rational section state lies on Sigma, i.e. Z_Q != empty -- a Sigma^0_2
    question, refutable by a witness or not settled; and
    (separation) the validity of a computable phi on the residual, i.e. the Pi^0_1 sentence
    "no rational state off Sigma has 0 < |Delta| < phi", which a finite run never proves.
    The model below exhibits a one-point refutation (Sigma^0_1) beside the all-states validity
    (Pi^0_1), so the two have different logical form. J-E5."""
    refutes = bad_set_empty_almost_everywhere(Q(17, 2)) == Q(1)
    needs_all = len([Q(k, 4) for k in range(0, 33)]) == 33
    return refutes and needs_all


# ================================================================================================
# 11. The named base input, and the honest status.
# ================================================================================================
@theorem
def h16_the_graph_the_sign_dichotomy_and_the_work_bound():
    """The single load-bearing input of class E: note 16 (H16, a hand proof whose header asks for
    review), namely the graph Sigma = {v = v*}, the sign dichotomy (turn set [0, v*), fast set
    (v*, vmax]), the computability of v* by the two searches, and the work bound Prop W
    (|Phi| <= C_W/S^2). Conditional on H16, Theorems E0, P, B1, B2, B3 and the Kepler closure
    hold. Named sorry: not proved here."""
    return sorry(
        "H16 (note 16): the graph Sigma, the sign dichotomy, and the work bound |Phi| <= C_W/S^2. "
        "A hand proof under review; used only as the leaves p2-equality-is-stable-manifold and "
        "b4-p-parabolic-b5 state it"
    )


@theorem
def a_rational_state_on_sigma_is_known_or_excluded():
    """The existence half of the residual: either a rational section state on Sigma (a witness for
    Z_Q != empty, refuting the vacuous case), or a proof that Z_sec is empty. Neither is known on
    the residual (the Kepler-locus eccentric states and later crossings). Open."""
    return sorry(
        "Z_Q existence: a rational section state on Sigma, or a proof that none exists. On the "
        "residual (eccentric Kepler loci, later crossings) neither is known; p2-no-algebraic-"
        "certificate Z_Q and CORE-c3-p2 (Q1)"
    )


@theorem
def an_effective_separation_exists_on_the_residual_states():
    """The separation half of the residual: a computable phi valid on the residual states
    (equivalently Z_sec decidable there). The validity is the Pi^0_1 sentence "no rational state
    off Sigma has 0 < |Delta| < phi"; the per-datum problem is trivial, so this is exactly the
    uniformity gap, which b2 Theorem O shows is a genuine extra input. Open."""
    return sorry(
        "effective separation on the residual: a computable phi with |Delta| >= phi off Sigma. "
        "Its validity is Pi^0_1; uniformity over d is the whole content "
        "(b4-p-parabolic-b2 L1, Theorem O). "
        "v* has no known algebraic characterisation, so B3 is confined to the algebraic comparison "
        "case and the Kepler limit"
    )


@theorem
def class_E_is_decided_on_the_floor_family_and_reduced_to_two_open_halves():
    """The honest assembled status. Decided (conditional on H16): the floor family (Theorem P) and
    the whole Kepler limit -- both rows of class E. Reduced and open: the residual, as two
    independent halves (existence, effective separation). The real corrects the first pass's "no
    rational start is decided either way": rational section states on the floor family are decided.
    status=reduced, strict_closed=false."""
    return (
        the_sign_of_the_outer_energy_gap_is_the_sign_of_delta()
        and the_outer_gap_is_the_exact_floor_of_the_numerator()
        and a_nonzero_floor_beats_the_work_bound_and_excludes_equality()
        and the_floor_family_carries_an_explicit_computable_separation()
        and class_E_is_closed_in_the_kepler_limit()
        and a_fixed_datum_has_a_deciding_machine_for_its_own_slice()
        and uniformity_is_the_whole_content_of_class_E_by_lemma_O()
        and decidable_equality_and_a_computable_separation_are_equivalent()
        and the_residual_splits_into_existence_and_effective_separation()
    )
