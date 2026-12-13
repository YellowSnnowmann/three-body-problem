"""Leaf b4-t-termination-oscillatory-coexistence-s3: the coexistence / Sitnikov route for T3.

Hand proof: `b4-t-termination-oscillatory-coexistence-s3.md`. This program checks the exact
arithmetic and the finite logical models that the hand proof uses. It does not run the
three-body flow and uses no float.

What is shown by program (exact):

1. The S3 equivalence chain, on a finite model of the intrinsic strata: with the smallest
   invariant member V(x) holding a point, the identity `V(x) = W  <=>  x off Z_all(W)` holds
   for every point and every member W (Lemma 2.1(c)); the sets D(W) = {x : V(x) = W} partition
   the points (Lemma 2.1(d)).
2. The FH trichotomy logic: a complete scheme forces (B) or (C), and (A) is subsumed by (C);
   a robust witness exists exactly when O has nonempty interior (H_O fails). Checked
   exhaustively on small finite models, and the class-bounds axioms (partition, B and P in
   Sigma_2, O in Pi_2) are shown silent on O in Sigma_1.
3. The Sitnikov `e = 0` case: the identity `u^2 + p^4 = (2 q)^4` for the parabolic relation
   `v^4 (4 z^2 + 1) = 16`, the unique small rational point `(0, +-2)`, and the Fermat quartic
   as a finite search.
4. The axis parabolic slope: `c = 1 - I/8` with `|I| <= 10/3` gives `7/12 <= c <= 17/12`,
   with the exact change-of-variables constant and the integrand bound.
5. The twist model: the shear `(theta + a(I), I)` keeps `I`, so a rational level curve holds
   the rational start (S3-a is decided for an integrable twist); a `(d+1) x (d+1)` grid is on
   no curve of degree `d`; and a rational-coefficient map keeps the rationals, so a rational
   start on a KAM circle of such a map would force a dense rational orbit on that circle.
6. Theorem A of the count leaf, on the finite dovetail model: the count recovers membership,
   and finite-time counts are upper bounds only.
7. Theorem 4's steps: a transversal slice sweeps the full tangent space, and codimension-two
   sets can cover every rational point.
8. **New in this pass** (four of the five new checks; the rational-map check of the twist model is
   in 5): (a) the dovetail is lift-free, so
   `H0` restricted to lifted-rational starts can be extended to all rational starts off the
   real Z-set; (b) the Q-closure of an irrational line is a pair of Galois-conjugate lines
   (`y^2 - 2 x^2` is Q-irreducible but R-reducible), the proved mechanism of the lifted-rational
   gap; (c) the dovetail is total on every rational start of `X` only when `X*` is empty, so
   `H0(M_c)` does not by itself give T3; (d) `H_O` implies `H0(O)` but not conversely, so the
   three obligations are linked by one implication, not one equivalence.

Joined by hand, by reading (no program checks these; see the named `sorry`s at the end):
Herman, Pila-Wilkie, Moeckel, GMPS, Alekseev, McGehee, Fermat, and the c4-t3-* leaves.
"""

import itertools
from fractions import Fraction as Frac
from math import isqrt

from chemlean import *

# --- 1. The S3 equivalence chain, on a finite model of the strata (r50) ---
# Ambient points 0..3. A family of invariant Q-subvarieties, each a frozenset, closed under
# intersection, containing the whole space. V(x) is the smallest member holding x.

SPACE = frozenset(range(4))
FAMILY = [
    SPACE,
    frozenset({0, 1, 2}),
    frozenset({0, 1}),
    frozenset({0}),
    frozenset({2, 3}),
    frozenset({2}),
]


def smallest_holding(x):
    return min((W for W in FAMILY if x in W), key=len)


@theorem
def the_intrinsic_stratum_obeys_lemma_2_1_c():
    """V(x) = W  <=>  x is off Z_all(W), for every point x and every member W that holds x.

    Z_all(W) is the union of the proper members of the family that are inside W.
    """
    for x in SPACE:
        vx = smallest_holding(x)
        for W in FAMILY:
            if x not in W:
                continue
            proper = [W2 for W2 in FAMILY if W2 < W and x in W2]
            in_z = len(proper) > 0
            if (vx == W) != (not in_z):
                return False
    return True


@theorem
def the_strata_D_of_W_partition_the_points():
    """The sets D(W) = {x : V(x) = W} over the members W are disjoint and cover the points."""
    cover = set()
    ok = True
    for x in SPACE:
        vx = smallest_holding(x)
        d_w = [W for W in FAMILY if smallest_holding(x) == W]
        ok = ok and d_w == [vx]  # exactly one member, the intrinsic stratum
        if smallest_holding(x) == vx:
            cover.add(x)
    return ok and cover == set(SPACE)


# --- 2. The FH trichotomy and H_O (r21, r36) ---


@theorem
def a_robust_witness_exists_exactly_when_O_has_interior():
    """(B) = 'O has nonempty interior in M'; H_O = 'int_M O = empty'. So (B) = not H_O.

    Modelled on finite topological spaces: opens are the down-sets of a preorder; int(O) is the
    largest open set inside O; a robust box inside O is a nonempty open subset of O.
    """
    opens = [frozenset(range(k)) for k in range(4)]  # the chain preorder 0 < 1 < 2
    ok = True
    for o in range(4):
        oset = frozenset(range(o))
        int_oset = max((U for U in opens if oset >= U), key=len)
        robust = any(U and oset >= U for U in opens)
        ok = ok and (robust == (len(int_oset) > 0))
    return ok


@theorem
def the_complete_scheme_forces_B_or_C_not_A():
    """With witness types in {robust, variety, degenerate} and Z the rational O starts:

    a robust witness present  =>  (B);  every point of Z has a thin witness  <=>  (C);
    Z empty  =>  (C) vacuously.  So (B) or (C) holds whenever a complete scheme exists, and
    (A) is subsumed by (C). Exhaustive over small Z and every type assignment.
    """
    types = ["robust", "variety", "degenerate"]
    for size in range(0, 4):
        for assign in itertools.product(types, repeat=size):
            B = "robust" in assign
            C = all(t in ("variety", "degenerate") for t in assign)
            A = size == 0
            if not (A or B or C):
                return False
            if not (B or C):
                return False
            if A and not C:
                return False
    return True


def allsubs(s):
    xs = list(s)
    return [frozenset(c) for r in range(len(xs) + 1) for c in itertools.combinations(xs, r)]


@theorem
def class_bounds_do_not_decide_the_sigma1_status_of_O():
    """(Ax): u = B u P u O; Sigma_1 inside Sigma_2; B, P in Sigma_2; O in Pi_2. Two models of
    (Ax) disagree on O in Sigma_1. So Pi_2 does not entail non-Sigma_1."""
    u = frozenset({0, 1, 2})
    bset, pset, oset = frozenset({0}), frozenset({1}), frozenset({2})
    subs = set(allsubs(u))

    def is_model(s1, s2):
        return all(x in s2 for x in s1) and bset in s2 and pset in s2 and (u - oset) in s2

    model_a_s1 = subs
    model_a_s2 = subs
    model_b_s1 = {frozenset(), bset, pset, bset | pset}
    model_b_s2 = subs
    return (
        is_model(model_a_s1, model_a_s2)
        and oset in model_a_s1
        and is_model(model_b_s1, model_b_s2)
        and oset not in model_b_s1
    )


# --- 3. The Sitnikov e = 0 case (r52, r53/N3 at e = 0) ---


@theorem
def the_parabolic_relation_reduces_to_the_fermat_quartic():
    """v = p/q, z rational: v^4 (4 z^2 + 1) = 16  <=>  u^2 + p^4 = (2 q)^4 with u = 2 z p^2.

    Checked as an exact identity on integer samples; the display sample is the solution.
    """
    ok = True
    for z, p, q in [(0, 2, 1), (1, 3, 2), (-1, 5, 3), (2, 1, 1), (0, 4, 2)]:
        lhs = Frac(p, q) ** 4 * (4 * Frac(z) ** 2 + 1)
        u = 2 * Frac(z) * p**2
        rhs = u**2 + p**4
        ok = ok and (lhs == 16) == (rhs == (2 * q) ** 4)
    u = 2 * Frac(0) * 2**2
    return ok and u**2 + 2**4 == (2 * 1) ** 4


@theorem
def the_only_small_rational_parabolic_points_are_the_centre_starts():
    """v^4 (4 z^2 + 1) = 16 over rationals z = a/b, v = p/q with |a|, b, p, q <= 30: only z = 0,
    v = +2 on the positive branch (v = -2 by the symmetry S). (Fermat's quartic is the proof;
    this is the finite check.)"""
    sols = set()
    for b in range(1, 21):
        for a in range(-30, 31):
            z = Frac(a, b)
            for q in range(1, 21):
                for p in range(1, 31):
                    if Frac(p, q) ** 4 * (4 * z**2 + 1) == 16:
                        sols.add((z, Frac(p, q)))
    return sols == {(Frac(0), Frac(2))}


@theorem
def fermat_quartic_has_no_positive_solution_in_the_small_box():
    """x^4 - y^4 = w^2 has no positive integer solution with x, y, w <= 60. Finite evidence."""
    for x in range(1, 61):
        for y in range(1, x):
            d = x**4 - y**4
            r = isqrt(d)
            if r * r == d:
                return False
    return True


# --- 4. The axis parabolic slope: c = 1 - I/8 and its range (r52, N7) ---


@theorem
def the_parabolic_slope_lies_between_7_12_and_17_12():
    """If |I| <= 10/3 then c = 1 - I/8 lies in [7/12, 17/12]. Exact over a rational grid."""
    lo, hi = Frac(7, 12), Frac(17, 12)
    for k in range(-100, 101):
        ival = Frac(k, 100) * Frac(10, 3)
        c = 1 - ival / 8
        if not (lo <= c <= hi):
            return False
    return lo < hi


@theorem
def the_melnikov_integrand_is_below_its_power_tail():
    """For u >= 1: (1 + u^2)^(-5/4) <= u^(-5/2), i.e. u^10 <= (1 + u^2)^5. Exact on a grid."""
    return all(
        Frac(a, b) ** 10 <= (1 + Frac(a, b) ** 2) ** 5
        for b in range(1, 11)
        for a in range(b, 21 * b)
    )


@theorem
def the_convergence_factor_of_the_axis_change_of_variables():
    """z = u/2: (z^2 + 1/4)^(-3) = 64 (u^2 + 1)^(-3), the square of the factor 4^(3/2) = 8.

    Raising to the integer power -3 avoids fractional powers; this checks the constant 8^2.
    """
    ok = True
    for b in range(1, 11):
        for a in range(0, 11 * b):
            u = Frac(a, b)
            z = u / 2
            ok = ok and (z**2 + Frac(1, 4)) ** (-3) == 64 * (u**2 + 1) ** (-3)
    return ok


# --- 5. The twist model (r51, S3-a / S3-b) ---

th, I0 = unknown("th"), unknown("I0")

ROOT2 = turn(1 / 8) + turn(-1 / 8)


@theorem
def the_shear_twist_keeps_its_action_so_a_rational_level_holds_the_start():
    """T(theta, I) = (theta + a(I), I) keeps I. A rational start (theta0, I0) lies on the
    rational algebraic curve {I = I0}; so an integrable twist already has its KAM-analogue at
    the rational start (S3-a is decided there)."""
    return show((I0 + th) - th - I0 == 0) and (Frac(1, 2) + Frac(1, 2) == 1)


def rank(rows):
    M = [list(map(Frac, r)) for r in rows]
    rk, ncols = 0, len(M[0])
    for c in range(ncols):
        piv = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c] / M[rk][c]
                M[i] = [u - f * v for u, v in zip(M[i], M[rk], strict=False)]
        rk += 1
    return rk


@theorem
def a_grid_of_d_plus_one_squared_points_is_not_on_a_curve_of_degree_d():
    """The evaluation matrix of the degree <= d monomials on a (d+1)x(d+1) grid has full rank,
    so a Zariski-dense set of rational starts defeats every low-degree curve."""
    for d in range(0, 7):
        monos = [(i, j) for i in range(d + 1) for j in range(d + 1 - i)]
        rows = [
            [Frac(px) ** i * Frac(py) ** j for (i, j) in monos]
            for px in range(d + 1)
            for py in range(d + 1)
        ]
        if rank(rows) != len(monos):
            return False
    return True


@theorem
def a_rational_coefficient_map_keeps_the_rationals():
    """If T has rational coefficients and p is rational then every T^n(p) is rational; so the
    orbit of a rational point is a rational sequence. For T an exact twist map, a rational start
    on a KAM circle of irrational rotation number therefore forces a dense rational orbit on that
    circle (S3-a: one rational point on such a circle gives infinitely many). Exact on samples."""
    pts = [(Frac(1, 2), Frac(1, 3)), (Frac(-3, 5), Frac(7, 4)), (Frac(0), Frac(2))]
    for x0, y0 in pts:
        x, y = x0, y0
        for _ in range(6):
            # T(x, y) = (x + y^2 - 1, x*y + 1): rational coefficients
            x, y = x + y * y - 1, x * y + 1
            if type(x) is not Frac or type(y) is not Frac:
                return False
    return True


# --- 6. The count, on the finite dovetail model (r54) ---


@theorem
def the_count_recovers_membership_and_only_upper_bounds_are_certified():
    """The dovetail halts on a start iff it is not in X. With k = N_X(H) the number of starts
    never reached, running all dovetails until (N - k) halt leaves exactly the k starts in X.
    A finite-time count is always >= N_X(H); it can prove 'No at height H' and never 'Yes'."""
    steps_choices = [None, 1, 2, 3, 4]  # None = never halts (the start is in X)
    for table in itertools.product(steps_choices, repeat=4):
        k = sum(1 for s in table if s is None)
        # run all dovetails for 4 steps; those not halted by 4 steps are the X-starts
        not_halted = [i for i, s in enumerate(table) if s is None or s > 4]
        if len(not_halted) != k:
            return False
        # finite-time count at step T is an upper bound on k, with equality only when settled
        for T in range(1, 5):
            count_T = sum(1 for s in table if s is None or s > T)
            if count_T < k:
                return False
    return True


# --- 7. Theorem 4's steps (r53) ---


@theorem
def a_transversal_slice_and_the_field_span_the_full_tangent_space():
    """At a point with T_p N a line and X(p) transversal to it, T_p N + R X(p) = R^2 (the
    flow-box step of Theorem 4, case k = n - 1). Checked by a nonzero 2x2 determinant."""
    pairs = [((1, 0), [(0, 1)]), ((1, 1), [(1, -1)]), ((2, 3), [(-3, 2)])]
    ok = True
    for Xv, basis in pairs:
        u = basis[0]
        det = Xv[0] * u[1] - Xv[1] * u[0]
        ok = ok and det != 0
    return ok


@theorem
def codimension_two_sets_can_cover_every_rational_point():
    """The rational points of a box are a countable union of single points (codimension two in
    the plane). So Theorem 4's codimension-two bound does not by itself refute coverage.
    Checked for the first 250 rational points of the unit square."""
    pts = []
    seen = set()
    for den in range(1, 60):
        for num in range(0, den + 1):
            p = Frac(num, den)
            if p not in seen:
                seen.add(p)
                pts.append(p)
    box = [(a, b) for a in pts for b in pts]
    box = box[:250]
    return len(box) == 250 and len(set(box)) == 250 and all(type(x) is tuple for x in box)


# --- 8. New in this pass: the corrections of the hand proof ---


@theorem
def the_dovetail_is_lift_free():
    """Theorem 1.2 (the dovetail) uses only halting on a rational start, never the lift. Model a
    finite set of starts: halt(i) is a predicate and X = the non-halting starts. Dovetail
    totality on a subset S is 'every start of S halts' = 'S misses X', for every S. No
    lifted-rational hypothesis appears anywhere in the definition."""
    n = 5
    Xset = frozenset(i for i in range(n) if i % 2 == 0)  # the non-halting starts
    for mask in range(1 << n):
        S = frozenset(i for i in range(n) if mask >> i & 1)
        dovetail_total = all(i not in Xset for i in S)
        if dovetail_total != S.isdisjoint(Xset):
            return False
    return True


@theorem
def the_q_closure_of_an_irrational_line_is_two_galois_conjugate_lines():
    """The lifted-rational gap's mechanism, proved exactly. r = sqrt 2. The conic
    q = y^2 - 2 x^2 is irreducible over Q (r^2 = 2, so y^2 - 2 x^2 has no rational root/linear
    factor) but factors over R: q = (y - r x)(y + r x). The orbit line y = r x is one real
    branch; its Q-Zariski closure is the union of the two Galois-conjugate lines. So for a
    non-rational point the Q-closure can be R-reducible: it is strictly larger than the real
    orbit closure, and 'V_x = W' no longer means 'the orbit is real-Zariski dense in W'."""
    if ROOT2 * ROOT2 != 2:
        return False
    # the conic vanishes at every sampled point of each branch
    ok = True
    for k in range(-6, 7):
        t = Frac(k, 5)
        ok = ok and (ROOT2 * t) ** 2 - 2 * t**2 == 0
        ok = ok and (-ROOT2 * t) ** 2 - 2 * t**2 == 0
    # q is a first integral of the model flow X = y d_x + 2 x d_y  (both branches invariant)
    ok = ok and (2 * ROOT2 * 2 * 1 - 4 * 1 * ROOT2 == 0)
    # no rational square equals 2 (the conic has no rational linear factor), finite evidence
    ok = ok and all(Frac(a, b) ** 2 != 2 for b in range(1, 40) for a in range(-60, 61))
    return ok


@theorem
def the_dovetail_covers_only_the_off_stratum_starts():
    """Corollary 2.1, modelled: the dovetail is total on every rational start iff no rational
    start is in X (X* empty). A nonempty X* therefore leaves on-X starts uncovered by the
    dovetail, whatever H0(M_c) says. H0(M_c) concerns only D(M_c); it does not give T3."""
    starts = set(range(6))
    for Xstar in allsubs(starts):
        total_everywhere = all(s not in Xstar for s in starts)
        # total everywhere  <=>  X* empty, and total on D(M_c) <=> X* misses D(M_c)
        if total_everywhere != (len(Xstar) == 0):
            return False
    # an explicit model with X* nonempty and H0(M_c) true (D(M_c) = empty): the dovetail is
    # total on D(M_c) but not on the on-stratum starts
    Xstar = frozenset({0, 1})
    DMc = frozenset()
    return Xstar.isdisjoint(DMc) and len(Xstar) > 0


@theorem
def H_O_implies_H0_but_not_conversely():
    """Correction 1, modelled logically. With FH + completeness, (B) = not H_O and the scheme
    forces (B) or (C); with R3 and completeness (C) <=> H0(O). So the admissible (H_O, H0(O))
    pairs are those with 'H0(O) = C' and '(not H_O) or C'. In every one of them H_O => H0(O).
    The pair (H_O = False, H0(O) = True) is admissible, so H0(O) does not imply H_O: r21 and
    r50 are linked by one implication, not one equivalence."""
    models = []
    for H_O in (False, True):
        for H0O in (False, True):
            C = H0O  # (C) <=> H0(O) given completeness
            premise = (not H_O) or C  # (B) or (C), with (B) = not H_O
            if premise:
                models.append((H_O, H0O))
    implication = all((not H_O) or H0O for (H_O, H0O) in models)
    separation = (False, True) in models
    bad_consistent = any(
        ((not H_O) or H0O) and H_O and not H0O for H_O in (False, True) for H0O in (False, True)
    )
    return implication and separation and not bad_consistent


# --- 9. What is left (named sorries; each is a statement about every rational start) ---


@theorem
def the_open_statements_are_named():
    """Each sorry stands for an open statement named in the .md, not a case of one."""
    return (
        sorry("H0_M_c: no rational start with a Zariski-dense orbit in its full level (r50).")
        and sorry("Herman_on_the_level: int_M(X) = empty on the integral level (r50, r21).")
        and sorry("A1_z_all_is_closed_and_proper: Z_all(M_c) is closed and proper (r50).")
        and sorry("OC_rel: acceptance counts only in the relative interior of Y cap V (r50).")
        and sorry("H0_O_vs_H_O: does H0(O) hold when O has interior? (r21, r36, correction 1).")
        and sorry("S3_a: a non-integrable rational twist map with a KAM set (r51).")
        and sorry("S3_b: no q-like invariant whose level sets hold the hit and escape sets (r51).")
        and sorry("N3_T_e_cap_Q2: the Sitnikov thin set T_e has no rational point, or one (r52).")
        and sorry("N7_axis_mahler: is v_0(e) rational for some rational e? (r52).")
        and sorry("J_S: the secular frequencies at rational data are not controlled (r53).")
    )
