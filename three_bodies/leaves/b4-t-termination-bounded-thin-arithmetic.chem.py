"""b4-t-termination-bounded-thin-arithmetic: exact checks for the T3 bounded-class and
thin-set cluster (inventory residuals t-termination-r25, r26, r34, r37).

Companion to b4-t-termination-bounded-thin-arithmetic.md. This program checks exact
rational identities and finite models the hand proofs use. It does NOT prove the universal
statements; those are hand proofs in the .md. Every claim that rests on an unshown step is
a named sorry. Every genuinely open piece of the cluster is a named sorry too.

What is checked here (exact, no float):

A. A finite closure system in which two sets have the same closure yet different rational
   density. This is the finite model of refutation R1: a Zariski closure does not determine
   the rational density of a set (the predecessor's Prop B4(a) is false for general W).
B. A nonzero polynomial of degree <= d cannot vanish at d + 1 distinct points, by exact
   invertibility of the (d+1) x (d+1) evaluation matrix (the interpolation/grid lemma that
   underlies the low-degree Zariski closure used in Prop C3 and in the model of Theorem C).
C. An open rational region has full low-degree Zariski closure: six rational points of the
   disk x^2 + y^2 < 4 give an invertible degree-<= 2 evaluation matrix. Instance of Prop C3
   (a semialgebraic set with full Zariski closure has Zariski-dense rational points).
D. The quarter turn leaves the centred square invariant exactly: S3(i) HOLDS on an
   integrable (rotation) slice, so S3(i) needs a non-integrability premise.
E. The Euler start of equal masses, exact: the rigid rotation solves the equations, the
   gaps are 5, 5, 10, the energy is -1/4. The proper-hull example for K4.
F. A generator that is constant on the level makes every slab the whole level or empty;
   and the escaping family keeps the energy and angular momentum at the binary values while
   the third body goes to arbitrarily large radius, so the level is non-compact. Together:
   the known first integrals give no compact core (Prop C1).
G. The planar (ternary) arithmetic obstruction x^2 + y^2 + z^2 = 7 has no rational solution
   (mod 8), while 7 is a sum of four rational squares. The boundary of the Hasse-Minkowski
   route for S2.
H. A single cycle has only trivial invariant subsets. Finite model of b4-f Prop 5, the fact
   that a dense orbit forbids a proper closed invariant set with interior (Prop C2).

JOINS BY READING (named sorries; no program checks them):
  J1. The flow preserves the induced Liouville measure on a regular energy level. Textbook,
      NOT READ. Sorry `liouville_measure_on_regular_energy_level`.
  J2. Semialgebraic cell decomposition and dimension: a semialgebraic set has nonempty
      interior iff its real Zariski closure is all of R^N, and it is a finite union of cells
      whose Zariski closure is the equality-constrained variety. Real algebraic geometry,
      NOT READ. Sorry `semialgebraic_cell_decomposition`.
  J3. Hasse-Minkowski / Meyer for rational quadratic forms. Quoted, NOT READ.
      Sorry `hasse_minkowski`.
  J4. Faltings: a curve of genus >= 2 over Q has finitely many rational points. Quoted,
      NOT READ. Sorry `faltings`.
  J5. Pila-Wilkie counting. Quoted, NOT READ. Sorry `pila_wilkie`.
  J6. The box-and-variety certificate frame of r2-g9-t3-rational-points-on-thin-sets
      (countable scheme, semialgebraic sound acceptance sets, open condition OC). Inherited
      reading of t2 Theorem 5; not re-audited. Sorry `box_and_variety_scheme_frame`.

OPEN PIECES OF THE CLUSTER (named sorries; neither proved nor refuted here):
  S3(i), S3(ii), S4, S5, S6, K1 K2 K3 K5, K4, W algebraicity, W cap Q^N trichotomy,
  O nowhere dense, omega(x) Diophantine.

No float run is used. Sources are named in the .md with their read status.
"""

from fractions import Fraction

from chemlean import *


def _det(matrix):
    """Exact determinant by Gaussian elimination over Fraction (helper; no gap inside)."""
    m = [[Fraction(x) for x in row] for row in matrix]
    n = len(m)
    determinant = Fraction(1)
    for col in range(n):
        pivot = None
        for row in range(col, n):
            if m[row][col] != 0:
                pivot = row
                break
        if pivot is None:
            return Fraction(0)
        if pivot != col:
            m[col], m[pivot] = m[pivot], m[col]
            determinant = -determinant
        determinant *= m[col][col]
        for row in range(col + 1, n):
            factor = m[row][col] / m[col][col]
            for k in range(col, n):
                m[row][k] -= factor * m[col][k]
    return determinant


# ---------------------------------------------------------------------------
# A. A closure system in which the same closure carries different rational density.
#    The predecessor's Prop B4(a) said Z(W) = R^N iff W cap Q^N is Zariski dense. A
#    Zariski-like closure is not injective, so this fails in general (W = R^N \ Q^N). This
#    finite topology is the exact model of that failure.
# ---------------------------------------------------------------------------

_UNIVERSE = (0, 1, 2)
_CLOSED = (frozenset(), frozenset({0}), frozenset(_UNIVERSE))
_RATIONALS = frozenset({0, 1})


def _closure(subset):
    """The smallest closed set containing `subset` (closed sets listed small to large)."""
    subset = frozenset(subset)
    for closed in _CLOSED:
        if subset <= closed:
            return closed
    return None


@theorem
def the_model_closed_sets_form_a_closure_system():
    """The listed sets are closed under finite intersection and finite union, so `_closure`
    is a genuine closure operator (stands for the real Zariski closure)."""
    for a in _CLOSED:
        for b in _CLOSED:
            if (a & b) not in _CLOSED:
                return False
            if (a | b) not in _CLOSED:
                return False
    return True


@theorem
def the_closure_of_the_rationals_is_the_whole_universe():
    """The designated rationals are dense (their closure is the whole space), as Q^N is in
    R^N."""
    return _closure(_RATIONALS) == frozenset(_UNIVERSE)


@theorem
def two_sets_with_the_same_closure_do_not_share_rational_density():
    """W1 = {2} and W2 = {1, 2} have the same closure, the whole universe, yet W1 cap Q is
    empty-closed (NOT dense) while W2 cap Q is dense. A closure does not determine rational
    density. Finite model of refutation R1."""
    w1 = frozenset({2})
    w2 = frozenset({1, 2})
    same = _closure(w1) == _closure(w2) == frozenset(_UNIVERSE)
    w1_not_dense = _closure(w1 & _RATIONALS) != frozenset(_UNIVERSE)
    w2_dense = _closure(w2 & _RATIONALS) == frozenset(_UNIVERSE)
    return same and w1_not_dense and w2_dense


# ---------------------------------------------------------------------------
# B. The grid / root lemma. The (d+1) x (d+1) matrix (x_i^j), j = 0..d, at d+1 distinct
#    rationals x_i, is a Vandermonde and is invertible, so the only polynomial of degree
#    <= d vanishing at d+1 distinct points is zero. Underlies the low-degree Zariski
#    closure in B and C.
# ---------------------------------------------------------------------------


@theorem
def a_nonzero_polynomial_of_degree_at_most_d_has_at_most_d_roots():
    """Checked exactly for d = 0..6 with the distinct points x_i = (i+1)/(i+2)."""
    for d in range(0, 7):
        xs = [Fraction(j + 1, j + 2) for j in range(d + 1)]
        matrix = [[xs[i] ** j for j in range(d + 1)] for i in range(d + 1)]
        if _det(matrix) == 0:
            return False
    return True


# ---------------------------------------------------------------------------
# C. An open rational region has full low-degree Zariski closure. Six rational points
#    strictly inside the disk x^2 + y^2 < 4 give an invertible degree-<= 2 evaluation
#    matrix (monomials 1, x, y, x^2, xy, y^2), so no nonzero quadratic vanishes on them
#    and the degree-<= 2 Zariski closure is R^2. Instance of Prop C3.
# ---------------------------------------------------------------------------


@theorem
def an_open_rational_region_has_full_low_degree_zariskiclosure():
    """The disk x^2 + y^2 < 4 is open in R^2 and nonempty; its rational points include six
    at which the degree-<= 2 monomials have an invertible evaluation matrix. So the
    low-degree Zariski closure of those rational points is R^2, matching Z(W) = R^2. This
    is why, for a SEMIALGEBRAIC W with full Zariski closure, W cap Q^N is Zariski dense
    (Prop C3); it is false for a general W (part A)."""
    points = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 0), (1, -1)]
    for x, y in points:
        if x * x + y * y >= 4:
            return False
    matrix = [[1, x, y, x * x, x * y, y * y] for x, y in points]
    return _det(matrix) != 0


# ---------------------------------------------------------------------------
# D. The quarter turn leaves the centred square invariant exactly. Integrable-slice
#    instance where phi_T(P) = P holds; S3(i) needs a non-integrability premise.
# ---------------------------------------------------------------------------


def _turn_once(point):
    x, y = point
    return (-y, x)


@theorem
def the_quarter_turn_maps_the_centred_square_onto_itself():
    """phi(x, y) = (-y, x) is a quarter turn about the origin. It permutes the four corners
    and the four side midpoints of the centred square [-1, 1]^2, so it maps that square onto
    itself exactly, and four turns return every corner home. Rational instance of exact
    phi_T(P) = P on an integrable (rotation) slice. (The unit square [0, 1]^2 is NOT
    invariant, since its centre is not the fixed point.)"""
    corners = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    if sorted(_turn_once(c) for c in corners) != sorted(corners):
        return False
    edges = [(0, -1), (1, 0), (0, 1), (-1, 0)]
    if sorted(_turn_once(e) for e in edges) != sorted(edges):
        return False
    points = corners
    for _ in range(4):
        points = [_turn_once(p) for p in points]
    return sorted(points) == sorted(corners)


# ---------------------------------------------------------------------------
# E. The Euler start of equal masses, exact. Body 2 at the origin at rest, body 3 at (5, 0)
#    with velocity (0, 1/2), body 1 at (-5, 0) with velocity (0, -1/2). The rigid rotation
#    at angular speed 1/10 solves the equations. Gaps 5, 5, 10. Energy -1/4.
# ---------------------------------------------------------------------------

_MASS = Fraction(1)
_EULER_POS = {
    1: (Fraction(-5), Fraction(0)),
    2: (Fraction(0), Fraction(0)),
    3: (Fraction(5), Fraction(0)),
}
_EULER_VEL = {
    1: (Fraction(0), Fraction(-1, 2)),
    2: (Fraction(0), Fraction(0)),
    3: (Fraction(0), Fraction(1, 2)),
}
_EULER_OMEGA = Fraction(1, 10)


def _gap_squared(i, j):
    (ax, ay), (bx, by) = _EULER_POS[i], _EULER_POS[j]
    return (bx - ax) ** 2 + (by - ay) ** 2


@theorem
def the_euler_start_has_the_stated_gaps():
    """Squared gaps r12^2 = 25, r23^2 = 25, r13^2 = 100, so the gaps are 5, 5, 10."""
    return _gap_squared(1, 2) == 25 and _gap_squared(2, 3) == 25 and _gap_squared(1, 3) == 100


@theorem
def the_rigid_rotation_solves_the_euler_equations():
    """Body 3: the pull from 1 is 1/100 toward the left, from 2 is 1/25 toward the left,
    total 1/20; the centripetal need is omega^2 * 5 = 1/20. Body 2 is at rest at the
    centre, so its pull vanishes."""
    pull_3 = Fraction(_MASS, 100) + Fraction(_MASS, 25)
    need_3 = _EULER_OMEGA**2 * 5
    return pull_3 == need_3 and _EULER_VEL[2] == (0, 0)


@theorem
def the_euler_start_has_energy_minus_one_quarter():
    """K = (1/2)(|v1|^2 + |v3|^2) = 1/4, U = -(1/5 + 1/10 + 1/5) = -1/2, E = -1/4."""
    kinetic = Fraction(1, 2) * (
        (_EULER_VEL[1][0] ** 2 + _EULER_VEL[1][1] ** 2)
        + (_EULER_VEL[3][0] ** 2 + _EULER_VEL[3][1] ** 2)
    )
    potential = -(Fraction(_MASS, 5) + Fraction(_MASS, 10) + Fraction(_MASS, 5))
    return (
        kinetic == Fraction(1, 4)
        and potential == Fraction(-1, 2)
        and kinetic + potential == Fraction(-1, 4)
    )


# ---------------------------------------------------------------------------
# F. No compact core from the first integrals. On the level the known first integrals and
#    lift constraints are constant, so every slab from them is the whole level or empty; and
#    the level is non-compact (the escaping family). Both facts, exactly.
# ---------------------------------------------------------------------------


@theorem
def a_generator_constant_on_the_level_gives_only_the_whole_level_or_nothing():
    """Model: the level is a finite set L (standing for the non-compact M_c) and a generator
    g is constant, g = c on L. Then {x in L : g(x) >= 0} is L when c >= 0 and empty when
    c < 0; never a proper nonempty set, so never a compact core."""
    level = list(range(6))
    for c in (Fraction(3), Fraction(-2), Fraction(0)):
        value = {x: c for x in level}
        slab = [x for x in level if value[x] >= 0]
        if c >= 0 and slab != level:
            return False
        if c < 0 and slab != []:
            return False
    return True


@theorem
def the_escaping_family_realises_the_level_at_arbitrarily_large_radius():
    """Third body at (R, 0) moving radially, speed u, binary mass M = 1 at the origin. Its
    energy contribution is (1/2)u^2 - M/R, which is 0 exactly when R = 2M/u^2, and the
    angular momentum of the radial leg (R, 0) x (u, 0) is 0. Scaling u down sends R up, so
    the level occurs at arbitrarily large radius: M_c is non-compact. Held at the binary's
    E and L, so E and L on the level stay fixed."""
    mass = Fraction(1)
    for u in (Fraction(1), Fraction(1, 2), Fraction(1, 3), Fraction(1, 5)):
        radius = 2 * mass / (u * u)
        energy_third = Fraction(1, 2) * u * u - mass / radius
        if energy_third != 0:
            return False
        angular = radius * 0 - 0 * u
        if angular != 0:
            return False
    return True


# ---------------------------------------------------------------------------
# G. The planar (ternary) arithmetic obstruction. x^2 + y^2 + z^2 = 7 has no rational
#    solution (no solution mod 8), while 7 is a sum of four rational squares. So the
#    Hasse-Minkowski route to S2 is blocked below four variables.
# ---------------------------------------------------------------------------


@theorem
def seven_is_not_a_sum_of_three_rational_squares():
    """Squares mod 8 lie in {0, 1, 4}; no sum of three of them is 7 mod 8. Exact."""
    squares = (0, 1, 4)
    return all((a + b + c) % 8 != 7 for a in squares for b in squares for c in squares)


@theorem
def seven_is_a_sum_of_four_rational_squares():
    """7 = 2^2 + 1^2 + 1^2 + 1^2, so four variables do represent 7."""
    return 4 + 1 + 1 + 1 == 7


# ---------------------------------------------------------------------------
# H. A single cycle has only trivial invariant subsets. Finite model of b4-f Prop 5 (a
#    dense orbit forbids a proper closed invariant set with interior), the S3(i) caveat.
# ---------------------------------------------------------------------------


@theorem
def a_single_cycle_has_only_trivial_invariant_subsets():
    """Under the 5-cycle phi(i) = i + 1 mod 5, the only subsets S with phi(S) inside S are
    the empty set and the whole 5-set. So a dense orbit leaves no proper closed invariant
    set; a slice box with phi_T(P) = P must then be the whole slice or have empty interior."""
    n = 5
    step = {i: (i + 1) % n for i in range(n)}
    for mask in range(1, (1 << n) - 1):
        subset = {i for i in range(n) if (mask >> i) & 1}
        if {step[i] for i in subset} <= subset:
            return False
    return True


# ---------------------------------------------------------------------------
# I. Joins by reading. Each is a named sorry.
# ---------------------------------------------------------------------------


@theorem
def liouville_measure_on_regular_energy_level():
    """J1: the flow preserves the induced Liouville measure dH / |grad H| on a regular
    energy level. Textbook, NOT READ. Used for the strict-inclusion statement (Prop C2)."""
    return sorry("J1: induced Liouville measure on a regular energy level; textbook, not read")


@theorem
def semialgebraic_cell_decomposition():
    """J2: a semialgebraic set has nonempty interior iff its real Zariski closure is all of
    R^N; it is a finite union of cells whose Zariski closure is the equality-constrained
    variety. Real algebraic geometry, NOT READ. Used in Prop C3."""
    return sorry("J2: semialgebraic cell decomposition and dimension; not read")


@theorem
def hasse_minkowski():
    """J3: a rational quadratic form represents a rational it represents locally
    everywhere. Quoted, NOT READ. The planar (ternary) form is not covered."""
    return sorry("J3: Hasse-Minkowski; quoted, not read")


@theorem
def faltings():
    """J4: a curve of genus >= 2 over Q has finitely many rational points. Quoted, NOT
    READ. Used in the curve case of the trichotomy (Prop C3)."""
    return sorry("J4: Faltings' theorem; quoted, not read")


@theorem
def pila_wilkie():
    """J5: rational points of height <= T on the transcendental part of a compact definable
    set number O(T^eps). Quoted, NOT READ. The infinite-time W is not known definable."""
    return sorry("J5: Pila-Wilkie counting; quoted, not read")


@theorem
def box_and_variety_scheme_frame():
    """J6: the box-and-variety certificate frame (countable scheme, semialgebraic sound
    acceptance sets, open condition OC) of r2-g9-t3-rational-points-on-thin-sets.
    Inherited reading of t2 Theorem 5; not re-audited."""
    return sorry("J6: the box-and-variety certificate frame of r2-g9; inherited")


# ---------------------------------------------------------------------------
# J. The open pieces of the cluster. Each is a named sorry: neither proved nor refuted.
# ---------------------------------------------------------------------------


@theorem
def s3i_exact_slice_box_equality():
    """S3(i): a time T and a finite union of boxes P in an energy-momentum slice with
    phi_T(P) = P exactly, certified by a finite computation, for a set containing a
    non-integrable orbit. OPEN. Strict inclusion is impossible (b4-f Prop 4); exact equality
    is trivially true on an integrable slice (part D) and needs no dense orbit (Prop C2)."""
    return sorry("S3(i): exact slice box equality for a non-integrable orbit; open")


@theorem
def s3ii_compact_darboux_core():
    """S3(ii): a compact K with interior in an energy-momentum slice, bounded by finitely
    many semialgebraic invariant (Darboux) hypersurfaces, containing a rational orbit, other
    than the Hill-type sets from E and L. OPEN. By Prop C1 no such core comes from the known
    first integrals; it needs a Darboux polynomial with a bounded sign region."""
    return sorry("S3(ii): a compact Darboux-bounded core in the slice; open")


@theorem
def s4_B_hard_relative_to_X():
    """S4: B is Pi_1-hard or Sigma_2-hard relative to X (a computable map from machine codes
    to rational starts in X splitting B from O). Either makes T3 impossible. OPEN. Halting
    alone (Sigma_1-hardness of a kind) does not; b4-f Propositions 6 to 8."""
    return sorry("S4: B Pi_1-hard or Sigma_2-hard rel X; open")


@theorem
def s5_rational_b_start_outside_interior():
    """S5: a rational start in B not in the interior of the real bounded set B_R. OPEN. A
    yes makes every open-type scheme incomplete (b4-f Theorem 3)."""
    return sorry("S5: a rational B start outside int B_R; open")


@theorem
def s6_interior_rationals_recursively_enumerable():
    """S6: the rational points of int B_R are r.e. OPEN. By Theorem 3 this is the best an
    open-type scheme could give, and it again asks for a finite invariance proof."""
    return sorry("S6: int B_R cap Q^N is r.e.; open")


@theorem
def k1_k2_k3_k5_uniform_bound_and_core():
    """K1: N = int_M B minus the good part is empty (a local uniform diameter bound).
    K2: int_M B is non-empty for rational-data shells. K3: at an interior point the gap
    margin delta is positive. K5: a good-part point has a core S' with a closed-graph or
    barrier boundary. OPEN, all four. K5's barrier half needs a compact Darboux core, S3(ii)."""
    return sorry("K1, K2, K3, K5: uniform bound, non-empty interior, margin, core; open")


@theorem
def k4_rational_edge_start_with_zariski_dense_orbit():
    """K4: a rational x in B with x not in the interior of B relative to its algebraic hull
    V_x. OPEN. A yes makes T3 fail for B for every Theorem-5 format (Prop C5). The sharp
    form of the task's bounded-class question."""
    return sorry("K4: a rational edge start with a Zariski dense orbit; open")


@theorem
def w_delta_zero_is_algebraic():
    """Whether the zero-speed-escape set W (Delta = 0 of p2) is a component of a real
    algebraic hypersurface. OPEN. W is defined by an infinite-time limit; nothing in p2
    shows it is algebraic. Its semialgebraic status is also open, so the general trichotomy
    of Prop C3 does not apply to it."""
    return sorry("W algebraic?; open")


@theorem
def w_meets_rationals():
    """Whether W cap Q^N is empty, finite, or Zariski dense. OPEN. Not decided by Z(W) in
    general (part A); the right object is Z(W cap Q^N). For a curve the trichotomy holds
    (Prop C3), but W is not known to be a curve."""
    return sorry("W cap Q^N empty / finite / Zariski dense?; open")


@theorem
def o_is_nowhere_dense():
    """Whether the oscillatory set O has empty interior in the slice. OPEN. ND_O is used by
    t3-negative-energy-zero-measure-exceptional-set and is not proved there."""
    return sorry("O nowhere dense?; open")


@theorem
def omega_of_x_is_diophantine():
    """For a rational three-body start x, whether the rotation number omega(x) of its
    invariant circle is Diophantine. OPEN: omega(x) is a Fourier sum, not known algebraic,
    and the frequency-line theorem does not pull back without its non-degeneracy."""
    return sorry("omega(x) Diophantine for rational data?; open")


@theorem
def the_bounded_and_thin_cluster_is_open():
    """The cluster as a whole: every bounded-class and thin-set sub-question is open, and
    none is closed here. T3 and D are not decided."""
    return (
        s3i_exact_slice_box_equality()
        and s3ii_compact_darboux_core()
        and s4_B_hard_relative_to_X()
        and s5_rational_b_start_outside_interior()
        and s6_interior_rationals_recursively_enumerable()
        and k1_k2_k3_k5_uniform_bound_and_core()
        and k4_rational_edge_start_with_zariski_dense_orbit()
        and w_delta_zero_is_algebraic()
        and w_meets_rationals()
        and o_is_nowhere_dense()
        and omega_of_x_is_diophantine()
    )
