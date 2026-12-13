"""b4-f-foundations-t3-coverage-obstructions: exact checks for the T3 obstruction cluster.

Companion program for b4-f-foundations-t3-coverage-obstructions.md. It checks exact
rational identities and finite models used by the hand proofs; the universal
statements are hand proofs in the .md. Every step resting on an unshown textbook
result is a named `sorry`. No float is used.

JOINS BY READING (no program checks them):
  J1. Liouville / divergence theorem for a compact polyhedral set.
      Sorry `liouville_and_divergence_theorem_for_polyhedral_sets`.
  J2. A finite union of boxes with non-empty interior has a relatively open set of
      regular facet boundary points. Sorry `polyhedral_regular_boundary_points`.
  J3. The collision-free centre-of-mass set D is open and connected, and the
      acceleration is real analytic on it. Sorry `collision_free_set_connected_analytic`.
  J4. The flow preserves the induced Liouville measure on a regular energy level.
      Sorry `liouville_measure_on_regular_energy_level`.
  J5. Badly approximable numbers are null (Khinchin). NOT READ.
      Sorry `badly_approximable_null`.
  J6. A semialgebraic set of empty interior has proper real-algebraic Zariski closure
      (real algebraic dimension theory). Textbook, NOT READ. Sorry `semialgebraic_dimension`.
  J7. The orbit size at a rational time is a computable real, uniformly in the start,
      for starts in X. Sorry `flow_computable_on_X`.
  J8. The Chazy trichotomy X = B u P u O. Inherited; used only to state the equivalence
      of T3 with three r.e. sets. Sorry `chazy_trichotomy_on_X`.

Sources actually opened for this file: the three round-1 T3 leaves named in the .md,
r2-g9-t3-coverage-reduction.md, r2-g9-t3-rational-points-on-thin-sets.md and
t3-necessary-semidecidability.md. Every external theorem carries its read status in
the .md. No float run is used.
"""

from itertools import combinations, permutations

from chemlean import *

# ---------------------------------------------------------------------------
# A1. Finite model of "into itself means onto" for a measure-preserving map.
#     Counting measure is the finite analogue of the Liouville measure. This is the
#     model for r56 Proposition 2 and for the energy-slice Proposition 4.
# ---------------------------------------------------------------------------

POINTS = range(6)


def subsets_of(points):
    pts = list(points)
    return [frozenset(c) for r in range(len(pts) + 1) for c in combinations(pts, r)]


@theorem
def into_itself_means_onto_for_a_measure_preserving_bijection():
    """Every bijection of 6 points and every P with phi(P) inside P has phi(P) = P."""
    for perm in permutations(POINTS):
        for P in subsets_of(POINTS):
            image = frozenset(perm[x] for x in P)
            if image <= P and image != P:
                return False
    return True


@theorem
def a_bijection_cannot_carry_a_finite_set_strictly_inside_a_smaller_set():
    """Strict inclusion phi(P) inside Q with Q a proper subset of P is impossible:
    a bijection preserves cardinality, so |phi(P)| = |P| > |Q| >= |phi(P)|."""
    for perm in permutations(POINTS):
        for P in subsets_of(POINTS):
            image = frozenset(perm[x] for x in P)
            for Q in subsets_of(POINTS):
                if Q < P and image <= Q:
                    return False
    return True


# ---------------------------------------------------------------------------
# A2. Finite model of a DENSE ORBIT (r56 Proposition 5). A single cycle sigma is the
#     analogue: the orbit of any point is the whole set. Its only invariant subsets are
#     the empty set and the whole set, so an exactly invariant set that meets the dense
#     orbit is everything.
# ---------------------------------------------------------------------------


def cycle(n):
    return tuple((i + 1) % n for i in range(n))


@theorem
def a_single_cycle_has_only_trivial_invariant_subsets():
    """n = 1..8, sigma the n-cycle: every P with sigma(P) inside P is empty or all,
    and then sigma(P) = P."""
    for n in range(1, 9):
        sigma = cycle(n)
        for r in range(n + 1):
            for P in combinations(range(n), r):
                image = frozenset(sigma[x] for x in P)
                if image <= frozenset(P) and 0 < r < n:
                    return False
    return True


@theorem
def an_invariant_subset_meeting_the_dense_orbit_is_everything():
    """n = 1..8, sigma the n-cycle, 0 in P, sigma(P) = P: then P is everything. Model of
    Proposition 5 (a dense orbit can only meet the whole invariant set)."""
    for n in range(1, 9):
        sigma = cycle(n)
        for r in range(n + 1):
            for P in combinations(range(n), r):
                if 0 not in P:
                    continue
                if frozenset(sigma[x] for x in P) == frozenset(P) and r != n:
                    return False
    return True


# ---------------------------------------------------------------------------
# B. The three-body flux identities behind r56 Theorem 1.
#    Sample masses (1,2,3) and a Pythagorean configuration: every pair distance is
#    rational, so every acceleration is exactly rational.
# ---------------------------------------------------------------------------

MASSES = (1, 2, 3)
POS = ((0, 0), (3, 0), (0, 4))
PAIR = {(0, 1): 3, (0, 2): 4, (1, 2): 5}


def accel(pos, dist):
    out = []
    for i in range(3):
        ax = ay = 0
        for j in range(3):
            if j == i:
                continue
            r = dist[(min(i, j), max(i, j))]
            ax += MASSES[j] * (pos[j][0] - pos[i][0]) / r**3
            ay += MASSES[j] * (pos[j][1] - pos[i][1]) / r**3
        out.append((ax, ay))
    return out


def scaled_pos(pos, s):
    return tuple((s * x, s * y) for (x, y) in pos)


def scaled_dist(dist, s):
    return {k: s * r for k, r in dist.items()}


@theorem
def acceleration_is_homogeneous_of_degree_minus_two():
    """The Case 3 step a(s q0) = s^-2 a(q0). Exact at rational s = 3/2, 5, 1/7."""
    base = accel(POS, PAIR)
    for s in (exact("3/2"), 5, exact("1/7")):
        got = accel(scaled_pos(POS, s), scaled_dist(PAIR, s))
        for i in range(3):
            if got[i][0] != base[i][0] / s**2:
                return False
            if got[i][1] != base[i][1] / s**2:
                return False
    return True


@theorem
def momentum_balance_holds_exactly():
    """sum_i m_i a_i = 0 at the sample configuration: the centre of mass has no acceleration."""
    a = accel(POS, PAIR)
    sx = sum(MASSES[i] * a[i][0] for i in range(3))
    sy = sum(MASSES[i] * a[i][1] for i in range(3))
    return sx == 0 and sy == 0


@theorem
def individual_accelerations_are_nonzero():
    """Each acceleration is nonzero, so a face v_i = c of a box is not flow-invariant."""
    a = accel(POS, PAIR)
    return all(a[i] != (0, 0) for i in range(3))


@theorem
def case_three_negative_linear_term_forces_growth():
    """Case 3: g(s) = A/s^2 - k^2 B s + k C with k != 0 and B != 0 has a nonzero
    linear term -k^2 B s, so |g(s)| grows without bound. Sample A=1/3, B=-2/5, C=7/4,
    k=3: |g(s)| exceeds the constant part at s = 10, 100, 1000."""
    A, B, C, k = exact("1/3"), exact("-2/5"), exact("7/4"), 3
    for s in (10, 100, 1000):
        g = A / s**2 - k**2 * B * s + k * C
        if abs(g) <= abs(A / s**2) + abs(k * C):
            return False
    return True


@theorem
def moving_pair_sum_is_positive_for_every_split():
    """Case 4: for every nontrivial split of the bodies, the sum over moving pairs of
    m_i m_j / r_ij is positive (each term is positive)."""
    for mask in range(1, 7):
        total = 0
        for (i, j), r in PAIR.items():
            if ((mask >> i) & 1) != ((mask >> j) & 1):
                total += MASSES[i] * MASSES[j] / r
        if total <= 0:
            return False
    return True


def beta(b, q):
    return sum(b[i][0] * q[i][0] + b[i][1] * q[i][1] for i in range(3))


def in_centre_of_mass(q):
    return all(sum(MASSES[i] * q[i][c] for i in range(3)) == 0 for c in (0, 1))


@theorem
def a_functional_vanishing_on_the_centre_of_mass_is_a_multiple_of_the_mass_form():
    """Case 4: beta = sum b_i . x_i vanishes on V = {sum m_i q_i = 0} iff all b_i/m_i
    are equal. Checked on one such functional (vanishes on a basis of V) and one not."""
    basis = [
        ((2, 0), (-1, 0), (0, 0)),
        ((0, 3), (0, 0), (0, -1)),
    ]
    lam = (exact("3/5"), exact("-2/7"))
    b_multiple = tuple((MASSES[i] * lam[0], MASSES[i] * lam[1]) for i in range(3))
    ok = all(beta(b_multiple, q) == 0 for q in basis)
    b_other = ((1, 0), (0, 0), (0, 0))
    q_other = ((1, 0), (exact("-1/2"), 0), (0, 0))
    ok = ok and in_centre_of_mass(q_other) and beta(b_other, q_other) != 0
    ok = ok and all(in_centre_of_mass(q) for q in basis)
    return ok


# ---------------------------------------------------------------------------
# C. The Diophantine arithmetic behind r57 Theorem D and the boundary theorem E.
#    The first-moment (Borel-Cantelli) bound for exponent tau, the telescoping bound for
#    tau >= 2, the harmonic divergence for tau = 1, and rationals are resonant.
# ---------------------------------------------------------------------------


@theorem
def an_open_cover_of_the_rationals_can_leave_large_measure():
    """Source example: intervals of length eps/2^n around the n-th rational cover every
    rational and have measure at most eps, so the exceptional (closed) set has measure at
    least 1 - eps and contains no rational. Exact partial sums, eps = 1/2, n <= 40."""
    eps = exact("1/2")
    partial = exact("0")
    for n in range(1, 41):
        partial = partial + eps / 2**n
        if partial != eps * (1 - exact("1") / 2**n):
            return False
        if partial >= eps:
            return False
    return eps > 0 and partial < eps


@theorem
def per_denominator_bound_for_tau_at_least_two():
    """For tau in {2,3,4} and each k, the bad set for one denominator has measure at most
    2 gamma (k+1) k^{-tau-1} <= 4 gamma k^{-tau}, since k+1 <= 2k. k = 1..200."""
    for tau in (2, 3, 4):
        for k in range(1, 201):
            if 2 * (k + 1) * exact("1") / k ** (tau + 1) > 4 * exact("1") / k**tau:
                return False
    return True


@theorem
def k_to_minus_tau_sums_are_bounded_by_two():
    """sum_{j=1}^{K} j^{-tau} <= sum_{j=1}^{K} j^{-2} <= 2 - 1/K for tau >= 2, from
    1/j^2 <= 1/(j-1) - 1/j. Checked K = 1..200, tau in {2,3,4}."""
    for tau in (2, 3, 4):
        total = exact("0")
        for k in range(1, 201):
            total = total + exact("1") / k**tau
            if total > 2 - exact("1") / k:
                return False
    return True


@theorem
def harmonic_partial_sums_are_unbounded():
    """tau = 1: sum_{k=1}^{2^n} 1/k >= 1 + n/2, so the first-moment bound for the bad set
    is at least 4 gamma (1 + n/2) and diverges like log. Checked n = 1..12."""
    for n in range(1, 13):
        total = sum((exact("1") / k for k in range(1, 2**n + 1)), exact("0"))
        if total < 1 + exact(str(n)) / 2:
            return False
    return True


@theorem
def every_rational_frequency_is_resonant():
    """For every rational w = l/k and every gamma > 0, tau > 0, k w - l = 0, so
    |k w - l| = 0 < gamma k^-tau: w lies in the exceptional set of Dioph(gamma,tau).
    Checked k = 1..50, l = 0..k, three gammas, tau in {1,2,3}."""
    for k in range(1, 51):
        for ell in range(0, k + 1):
            w = exact(str(ell)) / k
            if k * w - ell != 0:
                return False
            for gamma in (exact("1"), exact("1/2"), exact("1/100")):
                for tau in (1, 2, 3):
                    if not (gamma / k**tau > 0):
                        return False
    return True


@theorem
def a_fixed_gamma_diophantine_set_has_empty_interior():
    """Dioph(gamma,tau) contains no interval: every rational is outside it, and the
    rationals are dense. The program checks only that rational samples are outside, for
    k = 1..50; density of Q and closedness are the hand part."""
    gamma, tau = exact("1/10"), 2
    for k in range(1, 51):
        for ell in range(0, k + 1):
            w = exact(str(ell)) / k
            if abs(k * w - ell) >= gamma / k**tau:
                return False
    return True


# ---------------------------------------------------------------------------
# D. Toy models for r58 (halting reduction). The toy "orbit" is bounded iff the machine
#    halts; the toy bound is computable, which is exactly why it is a toy and not a
#    halting reduction.
# ---------------------------------------------------------------------------


def size(h, t):
    return t + 1 if h is None else min(t, h) + 1


def decide(h, bound):
    s = 0
    while True:
        if h is not None and h <= s:
            return True
        if size(h, s) > bound:
            return False
        s += 1


TOY_MACHINES = [None, 0, 1, 5, 17, 40, None, 3]


@theorem
def toy_modulus_decides_halting():
    """With the computable bound beta(h) = h + 1 the run-both-sides procedure decides the
    toy halting problem: the shape of Prop 7, not its proof."""
    for h in TOY_MACHINES:
        bound = (h + 1) if h is not None else 3
        if decide(h, bound) != (h is not None):
            return False
    return True


A, B, e, u = (unknown(n, above=0) for n in ("A", "B", "e", "u"))


@theorem
def retained_fraction_at_most_half():
    """Remark: if A B u <= 1/2 then (A/e)(B e u) <= 1/2, so the children fill at most half
    the parent interval."""
    with given(A * B * u <= 1 / 2, example=[A == 1, B == 1, e == 1, u == 1 / 2]):
        return show((A / e) * (B * e * u) <= 1 / 2)


# ---------------------------------------------------------------------------
# E. Joins that no program checks. Each is a named sorry.
# ---------------------------------------------------------------------------


@theorem
def liouville_and_divergence_theorem_for_polyhedral_sets():
    """J1: the flux of a divergence-free smooth field through the boundary of a compact
    polyhedral set is 0. Textbook (div(v, a(q)) = 0 because a does not depend on v)."""
    return sorry("J1: divergence theorem for compact polyhedral sets; textbook, not formalised")


@theorem
def polyhedral_regular_boundary_points():
    """J2: a finite union of boxes with nonempty interior has a relatively open set of
    regular facet boundary points."""
    return sorry("J2: polyhedral regular boundary points; textbook polyhedral geometry")


@theorem
def collision_free_set_connected_analytic():
    """J3: D, the collision-free centre-of-mass configurations, is open and connected, and
    the acceleration is real analytic on it."""
    return sorry("J3: collision sets have codimension >= 2, so D is connected; a is analytic on D")


@theorem
def liouville_measure_on_regular_energy_level():
    """J4: the flow preserves the induced Liouville measure on a regular energy level.
    Textbook (coarea / the invariant measure dH/|grad H|). Used by Proposition 4."""
    return sorry("J4: induced Liouville measure on a regular energy level is flow-invariant")


@theorem
def badly_approximable_null():
    """J5: badly approximable numbers form a null set (Khinchin). NOT READ. Used only by
    the tau = 1 case of Theorem D; the tau > 1 case needs no sorry."""
    return sorry("J5: Khinchin, badly approximable numbers are null; NOT READ")


@theorem
def semialgebraic_dimension():
    """J6: a semialgebraic set has dimension N iff it has nonempty interior; with empty
    interior its real-algebraic Zariski closure is proper. Textbook, NOT READ."""
    return sorry("J6: dimension theory of semialgebraic sets; real algebraic geometry; NOT READ")


@theorem
def flow_computable_on_X():
    """J7: the orbit size at a rational time is a computable real, uniformly in the start,
    for starts in X. Validated Taylor integration on the interval of existence."""
    return sorry("J7: flow computable on the promise set X; validated Taylor integration")


@theorem
def chazy_trichotomy_on_X():
    """J8: X = B u P u O, disjoint. Inherited from t3-necessary-semidecidability and
    r2-g9-t3-coverage-reduction; not proved here."""
    return sorry("J8: Chazy trichotomy on X; inherited hypothesis of the T3 leaves")


# ---------------------------------------------------------------------------
# F. The open pieces of the cluster, as named sorries. These stand for statements that
#    are neither proved nor refuted in this file.
# ---------------------------------------------------------------------------


@theorem
def b_is_recursively_enumerable_relative_to_X():
    """r56 residual: B (and P and O) are each r.e. relative to X. Equivalently, T3
    completeness holds. NEITHER PROVED NOR REFUTED."""
    return sorry("r56: B r.e. rel X is open; equivalently T3 completeness; t3-necessary-4")


@theorem
def exact_equality_box_in_energy_slice():
    """r56/S3(i) residual: some time T and a finite union of boxes P in a regular energy
    slice with phi_T(P) = P exactly, certified by a finite computation. OPEN."""
    return sorry(
        "S3(i): exact box equality in the slice; interval enclosures cannot prove equality"
    )


@theorem
def dense_orbit_on_the_energy_level():
    """S3(i) residue: does the time-T map on a regular energy level carry a dense orbit?
    If yes, Proposition 5 rules out every proper exactly invariant slice box. OPEN."""
    return sorry("S3(i): a dense orbit on a regular energy level; open, and would kill the residue")


@theorem
def rational_frequency_is_diophantine_for_rational_data():
    """r57 residual: for a rational start x of the three-body flow, the rotation number
    omega(x) of its invariant circle is Diophantine (or not). OPEN: omega(x) is a sum of
    Fourier terms and is not known algebraic or transcendental."""
    return sorry("r57: Diophantine nature of omega(x) for rational three-body data; open")


@theorem
def exists_a_rational_start_in_the_oscillatory_kind():
    """r58 residual (EX): some rational start in X is in O. Necessary for a halting
    reduction. OPEN: note 5 section 2b knows no reason for or against."""
    return sorry("(EX): a rational start on the unbounded-return set; open")


@theorem
def programmable_rational_halting_tails():
    """r58 residual (TAIL): a total computable f can produce a rational x_M such that the
    flow itself runs machine M after f halts. OPEN."""
    return sorry("(TAIL): the flow as a universal machine from rational data; open")


@theorem
def computable_bound_on_bounded_orbits_by_height():
    """r58 residual (BND): a computable beta bounds the diameter of every rational x in B
    by its bit length. If (BND) holds, a halting reduction (RED) fails and B is Pi_1 rel X.
    OPEN; a quantitative rigidity statement."""
    return sorry("(BND): computable diameter bound by bit length for B; open")
