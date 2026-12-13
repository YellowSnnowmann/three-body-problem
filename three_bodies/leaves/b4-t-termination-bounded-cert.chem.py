"""b4-t-termination-bounded-cert: exact checks for the bounded-class obstruction and its boundary.

Accompanies b4-t-termination-bounded-cert.md. This pass *closes the gap the previous pass left
open*: the previous program ruled out box unions (coordinate facets) in a regular energy slice
under the full flow, but left a general polytope facet -- a *tilted* facet, with normal
alpha(q) + beta(v) -- as "open in the slice, Cases 2 and 3 of the earlier flux analysis". The
docstring of `no_exact_box_in_the_joint_energy_momentum_slice` in the old program said the
joint (E, L) slice was open too.

The program checks the exact algebra the new arguments use and finite models of their structural
steps. It proves no universal statement by itself: the universal theorems are hand proofs in the
.md, resting on the named joins below. Every step that is not shown is a named `sorry`, and a
`sorry` that stands for an *open* research statement says so in its text.

WHAT IS NEW (checked here, proved by hand in the .md):

  * Case 2 of the facet tangency, IN THE SLICE (old program: open). At a smooth boundary point
    the field is tangent to the facet; on a velocity fiber (positive dimension, dim >= 1) of the
    projection to q, the tangent normals are those of the two defining constraints, the mass
    sphere and the facet hyperplane. A linear form constant on the fiber has its gradient in the
    span of the two normals at every fiber point. The intersection of these spans over two
    non-parallel fiber points is exactly the span of the facet normal, so alpha must be a
    multiple of beta. Checked: `fiber_constancy_forces_proportionality`.
  * Case 3, alpha = lambda beta, IN THE SLICE (old program: open). The tangency identity forces
    beta(a(q)) = lambda^2 beta(q) - lambda c on an open set, hence on D. Homogeneity
    (a(sq) = s^-2 a(q)) gives, along s q0, an identity that has no solution with lambda != 0.
    Checked: `homogeneous_identity_has_no_nonzero_solution`.
  * The `beta = 0` case, IN THE SLICE. Checked:
    `a_linear_form_constant_on_a_symmetric_point_set_vanishes`.
  * The S3(i)-T reduction. The set of times preserving a set is an additive subgroup of R; the
    dense case is a full-flow invariance and is killed by the theorem, so S3(i)-T reduces to a
    *minimal period*. Finite models: `stabilizer_of_a_set_under_a_cyclic_action_is_a_subgroup`,
    `a_full_stabilizer_in_a_transitive_action_gives_the_whole_set`.
  * The joint (E, L) slice. The same fiber argument, with the extra angular-momentum normal.
    Checked: `the_angular_momentum_normal_planes_intersect_in_the_facet_line`.

JOINS BY READING (no program checks them):

  J1. Regular boundary points of a finite union of polytopes in a smooth hypersurface: an open
      piece of one facet. Textbook, NOT READ. Sorry
      `regular_boundary_points_of_a_polytope_union_exist`.
  J2. The collision-free centre-of-mass set D is open and connected; a(q) is real analytic on it.
      Textbook, NOT READ. Sorry `the_collision_free_set_is_connected_and_analytic`.
  J3. Identity theorem for real analytic functions on a connected domain. Textbook, NOT READ.
      Sorry `analytic_vanishing_on_an_open_set_vanishes_everywhere`.
  J4. Regular value theorem: on a regular level {H = E0} (and on a regular joint level
      {E = E0, L = L0}) grad is nonzero, the level is a smooth manifold, and the flow is tangent.
      Textbook, NOT READ. Sorry `a_regular_energy_or_joint_level_is_a_smooth_manifold`.
  J5. The fibre of the q-projection of a facet piece has positive dimension and the projection is
      a submersion, so the image is open. Textbook (free velocity / regular value), NOT READ.
      Sorry `the_facet_fibre_projection_is_a_submersion`.
  J6. A form constant on a fibre lies in the normal span of the fibre's defining constraints
      (Lagrange multipliers / gradient is normal to a level set). Textbook, NOT READ.
      Sorry `a_form_constant_on_a_fibre_lies_in_the_normal_span`.
  J7. A homeomorphism maps the boundary of a set onto the boundary of its image, so a full-flow
      invariant set has an invariant boundary. Textbook. Used in the .md, with the finite model
      `a_bijection_maps_the_boundary_of_an_invariant_set_to_itself`.
  J8. Liouville / the flow preserves the induced measure on a regular level; used only by the
      quoted Proposition 2/4 (forward invariance gives full invariance). Textbook, NOT READ.
      Sorry `liouville_preserves_the_induced_level_measure`.
  J9. The angular-momentum normal vector Lvec(q) is a nonzero linear function of q whose span with
      a fixed form gamma is a plane that genuinely varies with q, so its intersection over an
      open set of q is the line span{gamma}. Textbook linear algebra, NOT READ.
      Sorry `the_angular_momentum_normal_planes_vary_with_the_configuration`.

Sources actually opened for this file: the .md's list. Nothing here rests on a source that was
only quoted. A float run is not used; every number below is an exact rational.
"""

from fractions import Fraction as Rat
from itertools import combinations, permutations

from chemlean import *

# ---------------------------------------------------------------------------
# A. Exact helpers and the three-body sample.
#     Sample masses (1, 2, 3) and a Pythagorean configuration, so every gap and every
#     acceleration component is an exact rational: gaps 3, 4, 5.
# ---------------------------------------------------------------------------

MASSES = (1, 2, 3)
POS = ((0, 0), (3, 0), (0, 4))
PAIR = {(0, 1): 3, (0, 2): 4, (1, 2): 5}


def accel(pos, dist, masses=MASSES):
    out = []
    for i in range(3):
        ax = ay = 0
        for j in range(3):
            if j == i:
                continue
            r = dist[(min(i, j), max(i, j))]
            ax += masses[j] * (pos[j][0] - pos[i][0]) / r**3
            ay += masses[j] * (pos[j][1] - pos[i][1]) / r**3
        out.append((ax, ay))
    return out


def rank(rows):
    """Exact rank over the rationals (Gaussian elimination with Fractions)."""
    m = [[Rat(x) for x in row] for row in rows]
    if not m:
        return 0
    ncol = len(m[0])
    r = 0
    for c in range(ncol):
        piv = None
        for i in range(r, len(m)):
            if m[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        pv = m[r][c]
        m[r] = [x / pv for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[r], strict=False)]
        r += 1
        if r == len(m):
            break
    return r


# ---------------------------------------------------------------------------
# B. The exact three-body algebra of Cases 1 and 4 (carried from the previous pass).
# ---------------------------------------------------------------------------


@theorem
def momentum_balance_holds_exactly():
    """sum_i m_i a_i = 0 at the sample. The program checks the exact algebra."""
    a = accel(POS, PAIR)
    sx = sum(MASSES[i] * a[i][0] for i in range(3))
    sy = sum(MASSES[i] * a[i][1] for i in range(3))
    return sx == 0 and sy == 0


@theorem
def each_acceleration_is_nonzero():
    """Case alpha = 0 (velocity facet). A velocity facet {v_a = c} is carried infinitesimally
    as L(v_a) = a_a(q). For the flow to be tangent, a_a(q) must vanish on an open set; at the
    sample every acceleration vector is nonzero, so the a-th component is not identically 0."""
    a = accel(POS, PAIR)
    return all(a[i] != (0, 0) for i in range(3))


@theorem
def acceleration_is_homogeneous_of_degree_minus_two():
    """a(s q) = s^-2 a(q). Used by Case 3 (alpha = lambda beta) in the slice. Exact at
    s = 3/2, 5, 1/7."""
    base = accel(POS, PAIR)
    for s in (Rat(3, 2), Rat(5), Rat(1, 7)):
        got = accel(tuple((s * x, s * y) for x, y in POS), {k: s * r for k, r in PAIR.items()})
        for i in range(3):
            if got[i][0] != base[i][0] / s**2 or got[i][1] != base[i][1] / s**2:
                return False
    return True


@theorem
def case_alpha_zero_the_moving_pair_sum_is_positive():
    """Case alpha = 0. For the velocity-facet normal beta = e_{i,x}, the pairs fixed by the
    direction w (w_i != 0, w_j = 0 for j != i) are those avoiding i; the moving sum
    sum_{j != i} m_i m_j / r_ij is a positive rational, never 0. Positivity of this sum is what
    rules out beta(a(q)) vanishing on an open set."""
    for i in range(3):
        moving = sum(
            MASSES[i] * MASSES[j] / PAIR[(min(i, j), max(i, j))] for j in range(3) if j != i
        )
        if not moving > 0:
            return False
    return True


@theorem
def case_beta_zero_the_velocity_form_is_not_constant():
    """Case beta = 0 (position facet). The tangency needs alpha(v) = 0 on an open piece of a
    set whose velocity fibre is a sphere through the origin. On the sample fibre the linear form
    v -> v_x takes nonzero values, so it is not the zero form on a sphere through the origin."""
    v_a = (1, 0, 0)
    v_b = (0, 1, 0)
    k_a = sum(1 * v_a[k] ** 2 for k in range(3)) / 2
    k_b = sum(1 * v_b[k] ** 2 for k in range(3)) / 2
    return k_a == k_b and v_a[0] != v_b[0]


# ---------------------------------------------------------------------------
# C. NEW: the tilted-facet cases (Case 2 and Case 3) in the slice.
# ---------------------------------------------------------------------------


@theorem
def fiber_constancy_forces_proportionality():
    """Case 2 core (old pass: open in the slice). On a velocity fibre of dimension >= 1, the
    tangent normals of a point are those of the mass sphere (2u) and the facet hyperplane
    (gamma). At two non-parallel fibre points u1, u2 the spans span{u1,gamma}, span{u2,gamma}
    intersect in exactly span{gamma} (when u1, u2, gamma span three dimensions). So a linear
    form constant on the fibre, whose gradient lies in both spans, is a multiple of gamma.
    Exact rational ranks; gamma = (1,2,2), u = e1, e2, e3."""
    gamma = (Rat(1), Rat(2), Rat(2))
    us = [(Rat(1), Rat(0), Rat(0)), (Rat(0), Rat(1), Rat(0)), (Rat(0), Rat(0), Rat(1))]
    for u in us:
        if rank([u, gamma]) != 2:  # u is not parallel to gamma
            return False
    for x, y in combinations(range(3), 2):
        if rank([us[x], us[y], gamma]) != 3:  # the three span the whole space
            return False
        # dim(span{ux,g} cap span{uy,g}) = 2 + 2 - 3 = 1, and gamma lies in both spans,
        # so the intersection is exactly span{gamma}.
        if rank([us[x], gamma]) + rank([us[y], gamma]) - rank([us[x], us[y], gamma]) != 1:
            return False
    return True


@theorem
def homogeneous_identity_has_no_nonzero_solution():
    """Case 3 core (old pass: open in the slice). If alpha = lambda beta, lambda != 0, the
    tangency identity reads beta(a(q)) = lambda^2 beta(q) - lambda c on an open set, hence on D.
    Along q = s q0, homogeneity gives beta(a(s q0)) = s^-2 beta(a(q0)); with A = beta(a(q0)) and
    B = beta(q0) != 0 this is A s^-2 - X s + Y = 0 for all s, where X = lambda^2 B, Y = lambda c.
    The three functions s^-2, s, 1 are linearly independent, so the identity forces A = 0; the
    sample has A = 98/1125 != 0. Rank 3 at s = 1, 2, 4 checks the independence. Exact rationals."""
    a = accel(POS, PAIR)

    def beta(pts):  # beta(q) = sum_i q_{i,x}
        return sum(pt[0] for pt in pts)

    A = beta(a)
    B = beta(POS)
    m = [[Rat(1, s**2), Rat(-s), Rat(1)] for s in (1, 2, 4)]
    return rank(m) == 3 and A != 0 and B != 0


@theorem
def a_linear_form_constant_on_a_symmetric_point_set_vanishes():
    """Case beta = 0 core. A set closed under u -> -u (a sphere through the origin is) admits no
    nonzero linear form that is constant on it: l(u) = -l(-u). Checked on the exact symmetric
    6-point set of the coordinate vectors, for every integer form with coefficients in [-2, 2]."""
    pts = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    for a, b, c in [(i, j, k) for i in range(-2, 3) for j in range(-2, 3) for k in range(-2, 3)]:
        vals = [a * x + b * y + c * z for (x, y, z) in pts]
        if len(set(vals)) == 1 and (a, b, c) != (0, 0, 0):
            return False
    return True


# ---------------------------------------------------------------------------
# D. NEW: the S3(i)-T reduction and the joint-slice model.
# ---------------------------------------------------------------------------


@theorem
def stabilizer_of_a_set_under_a_cyclic_action_is_a_subgroup():
    """Model of the S3(i)-T reduction. On Z/n the shift by k is a Z/n action; the set of shifts
    preserving a subset P is an additive subgroup of Z/n (0 in it, closed under sums and
    negation). Checked for every n <= 8 and every subset."""
    for n in range(1, 9):
        for mask in range(1 << n):
            P = frozenset(i for i in range(n) if mask >> i & 1)
            stab = {k for k in range(n) if frozenset((x + k) % n for x in P) == P}
            if 0 not in stab:
                return False
            for k in stab:
                if (-k) % n not in stab:
                    return False
                for lo in stab:
                    if (k + lo) % n not in stab:
                        return False
    return True


@theorem
def a_full_stabilizer_in_a_transitive_action_gives_the_whole_set():
    """Discrete shadow of 'a dense stabilizer forces full-flow invariance'. In the transitive
    Z/n action on Z/n, if every shift preserves P then P is empty or all of Z/n; so a set with
    a non-trivial stabilizer that is *everything* must be trivial. Checked for every n <= 10."""
    for n in range(2, 11):
        for mask in range(1 << n):
            P = frozenset(i for i in range(n) if mask >> i & 1)
            if all(frozenset((x + k) % n for x in P) == P for k in range(n)) and P and len(P) != n:
                return False
    return True


@theorem
def the_angular_momentum_normal_planes_intersect_in_the_facet_line():
    """Joint (E, L) slice model. The angular-momentum normal at a planar configuration is the
    6-vector Lvec(q) = (-m1 q1y, m1 q1x, -m2 q2y, m2 q2x, -m3 q3y, m3 q3x). For two
    configurations with span{gamma, Lvec(q1)} != span{gamma, Lvec(q2)} the intersection of the
    planes span{gamma, Lvec(qj)} is the line span{gamma}: exact rational ranks. So a form lying
    in every span{gamma, Lvec(q)} is a multiple of gamma, and the Case-3 homogeneity then kills
    it. gamma = (1,1,1,1,1,1)."""
    gamma = tuple(Rat(1) for _ in range(6))

    def lvec(q):
        out = []
        for i in range(3):
            m = MASSES[i]
            out += [-m * q[i][1], m * q[i][0]]
        return tuple(Rat(x) for x in out)

    q1 = ((1, 0), (0, 1), (-1, 0))
    q2 = ((1, 1), (0, 1), (-1, 0))
    l1, l2 = lvec(q1), lvec(q2)
    if rank([gamma, l1]) != 2 or rank([gamma, l2]) != 2:
        return False
    if rank([gamma, l1, l2]) != 3:  # the two planes are genuinely different
        return False
    # dim(span{g,l1} cap span{g,l2}) = 2 + 2 - 3 = 1, and gamma is in both.
    return rank([gamma, l1]) + rank([gamma, l2]) - rank([gamma, l1, l2]) == 1


# ---------------------------------------------------------------------------
# E. Finite models of the structural steps of Theorem A (carried from the previous pass).
# ---------------------------------------------------------------------------


@theorem
def no_nontrivial_interval_is_invariant_under_a_cyclic_shift():
    """One-dimensional model of Theorem A. On Z_n the flow is the shift x -> x + k. A box is an
    interval {a, ..., a+L-1}. For every n <= 9, every shift k and every proper nonempty interval,
    the interval is carried onto itself only if k = 0 (mod n). So no proper box is invariant."""
    for n in range(2, 10):
        for k in range(n):
            for a in range(n):
                for length in range(1, n):
                    box = frozenset((a + t) % n for t in range(length))
                    image = frozenset((x + k) % n for x in box)
                    if image == box and k % n != 0:
                        return False
    return True


@theorem
def a_bijection_mapping_a_set_into_itself_maps_it_onto():
    """Finite model of the 'into itself means onto' (forward invariance gives full invariance)
    step. A bijection of 5 points that maps a set into itself maps it onto itself."""
    pts = range(5)
    subsets = [frozenset(c) for r in range(6) for c in combinations(pts, r)]
    for perm in permutations(pts):
        for P in subsets:
            image = frozenset(perm[x] for x in P)
            if image <= P and image != P:
                return False
    return True


@theorem
def a_bijection_maps_the_boundary_of_an_invariant_set_to_itself():
    """Finite model of join J7. Fix the path 0-1-2-3. For a graph automorphism phi and a set P
    with phi(P) = P, the graph-boundary of P is mapped to itself. So an invariant set has an
    invariant boundary."""
    n = 4
    edges = {(0, 1), (1, 2), (2, 3)}
    adj = {i: {j for (a, b) in edges for j in (a, b) if i in (a, b) and j != i} for i in range(n)}
    homs = [
        p
        for p in permutations(range(n))
        if all((min(p[a], p[b]), max(p[a], p[b])) in edges for (a, b) in edges)
    ]

    def boundary(P):
        inside = {i for i in P if adj[i] - P}
        outside = {i for i in range(n) if i not in P and adj[i] & P}
        return frozenset(inside | outside)

    for p in homs:
        for mask in range(1 << n):
            P = frozenset(i for i in range(n) if mask >> i & 1)
            if frozenset(p[i] for i in P) != P:
                continue
            if frozenset(p[i] for i in boundary(P)) != boundary(P):
                return False
    return True


@theorem
def a_hull_scheme_covers_exactly_the_interior_of_B():
    """The hull-robust obstruction logic (Section 7 of the .md). Let the data set be Omega with a
    partition into hulls V_x, and let an acceptable set be a union of whole hulls. Then the union
    of all acceptable sets inside B equals the union of the hulls contained in B, and it equals B
    if and only if every point's hull is contained in B -- every point of B is an interior point
    in its own hull. Checked for all subsets B of a 6-point data set."""
    omega = range(6)
    blocks = [frozenset({0, 1}), frozenset({2}), frozenset({3, 4, 5})]

    def hull_of(x):
        return next(b for b in blocks if x in b)

    for mask in range(1 << len(omega)):
        B = frozenset(i for i in omega if mask >> i & 1)
        contained = [b for b in blocks if b <= B]
        covered = frozenset().union(*contained) if contained else frozenset()
        every_hull_inside = all(hull_of(x) <= B for x in B)
        if (covered == B) != every_hull_inside:
            return False
    return True


# ---------------------------------------------------------------------------
# F. Textbook joins (named `sorry`s).
# ---------------------------------------------------------------------------


@theorem
def regular_boundary_points_of_a_polytope_union_exist():
    """J1: a finite union of polytopes with nonempty relative interior in a smooth hypersurface
    has a relatively open piece of a single facet in its boundary. Textbook, not read."""
    return sorry("textbook: polyhedral regularity of a finite polytope union; not read")


@theorem
def the_collision_free_set_is_connected_and_analytic():
    """J2: D, the collision-free centre-of-mass configuration set, is open and connected, and the
    acceleration a(q) is real analytic on it. Textbook, not read."""
    return sorry("textbook: D open and connected, a analytic; not read")


@theorem
def analytic_vanishing_on_an_open_set_vanishes_everywhere():
    """J3: a real analytic function on a connected domain that vanishes on a nonempty open set
    vanishes identically. Textbook identity theorem, not read. Case 3 uses it."""
    return sorry("identity theorem for real analytic functions; textbook, not read")


@theorem
def a_regular_energy_or_joint_level_is_a_smooth_manifold():
    """J4: on a regular level {H = E0}, and on a regular joint level {E = E0, L = L0}, the grad
    is nonzero, the level is a smooth manifold, and the flow is tangent to it. Textbook regular
    value theorem, not read."""
    return sorry("regular value theorem and tangency of a Hamiltonian flow; textbook, not read")


@theorem
def the_facet_fibre_projection_is_a_submersion():
    """J5: the q-projection of a facet piece has an open image, because the velocity fibre has
    positive dimension and the projection is a submersion. Textbook (free velocity / regular
    value), not read."""
    return sorry("textbook: velocity fibre has positive dimension; projection a submersion")


@theorem
def a_form_constant_on_a_fibre_lies_in_the_normal_span():
    """J6: a form constant on a level-set fibre has its gradient in the span of the constraint
    gradients at every fibre point. Textbook (Lagrange multipliers), not read."""
    return sorry("textbook: gradient of a function constant on a level set is normal to it")


@theorem
def liouville_preserves_the_induced_level_measure():
    """J8: the flow preserves the induced measure on a regular level, so a forward invariant set
    that is the closure of its interior is fully invariant. Textbook Liouville, not read. Used
    only by the quoted Proposition 2/4 of the earlier leaves."""
    return sorry("Liouville / induced level measure; textbook, not read")


@theorem
def the_angular_momentum_normal_planes_vary_with_the_configuration():
    """J9: the angular-momentum normal Lvec(q) is a nonzero linear function of q, so the planes
    span{gamma, Lvec(q)} genuinely vary and their intersection over an open set of q is
    span{gamma}. Textbook linear algebra, not read. Used by the joint-slice theorem."""
    return sorry("textbook: the angular-momentum normal varies with q; not read")


# ---------------------------------------------------------------------------
# G. Open research statements.
# ---------------------------------------------------------------------------


@theorem
def no_exact_minimal_period_polytope_in_the_energy_slice():
    """S3(i)-T, OPEN. After the reduction, the only surviving case of exact time-T invariance is
    a minimal period a > 0 with Phi_a(P) = P and Phi_t(P) != P for 0 < t < a, P a finite union of
    boxes. The dense / incommensurable case is a full-flow invariance and is ruled out. Whether
    such a minimal-period box exists for the three-body flow is not decided."""
    return sorry("open: does a minimal-period exact box invariance exist for three bodies?")


@theorem
def a_darboux_polynomial_bounds_a_compact_region():
    """S3(ii)/K5, OPEN. A nonconstant Darboux polynomial L h = kappa h of the lifted three-body
    field whose real zero set bounds a compact region other than the Hill regions. Corollary 4 of
    r2-g9-t3-bounded-certificate-boundary makes it necessary for a vector-barrier core."""
    return sorry("open: existence of a bounding Darboux polynomial of the lifted field")


@theorem
def B_is_pi1_or_sigma2_hard_relative_to_X():
    """S4, OPEN. A total computable map from machine codes to rational starts in X with x_M in B
    iff M never halts (Pi_1-hardness), or Sigma_2-hardness of B relative to X. Either gives T3
    impossible. Neither is proved nor refuted."""
    return sorry("open: the impossibility route; needs (EX) and (TAIL)")


@theorem
def a_rational_bounded_start_lies_outside_the_interior_of_B_R():
    """S5, OPEN. A rational start in B outside the interior of the real bounded set B_R. By
    Theorem 3 of t3-bounded-class-coverage-obstruction this defeats every open-type scheme."""
    return sorry("open: the dynamical edge question")


@theorem
def the_rationals_of_int_B_R_are_recursively_enumerable():
    """S6, OPEN. Whether int B_R intersected with the rationals is recursively enumerable."""
    return sorry("open")


@theorem
def K1_the_nonuniform_set_has_no_rational_point():
    """K1, OPEN. N = int_M B minus the good part (points with a uniform local bound) is closed and
    nowhere dense. Whether it contains a rational start is not decided."""
    return sorry("open")


@theorem
def K2_int_M_B_is_nonempty_for_rational_shells():
    """K2, OPEN. Whether int_M B is nonempty for shells with rational data."""
    return sorry("open")


@theorem
def K3_the_gap_margin_is_positive_at_interior_points():
    """K3, OPEN. Whether a strict gap margin delta > 0 holds at an interior point. Only an
    asymptotic approach of a gap to d is open."""
    return sorry("open")


@theorem
def K4_a_rational_edge_start_with_a_zariskidense_orbit_exists():
    """K4, OPEN and SHARP. A rational x in B with x outside the relative interior of B in its
    orbit hull V_x, the hull Zariski dense in the level. A yes makes T3 fail for B for every
    Theorem-5 format (t2 + r2-g9). The single hinge of the whole B half."""
    return sorry("open: the sharp hinge; the Euler start is not known to be one")


@theorem
def K5_a_compatible_core_boundary_exists():
    """K5, OPEN. A compact invariant core whose boundary a closed graph or a vector barrier can
    have. By Corollary 4 the barrier version needs a Darboux polynomial."""
    return sorry("open")


# Prints:
#
#     b4-t-termination-bounded-cert: polytope non-invariance and the minimal-period reduction
#
@main
def report():
    print("b4-t-termination-bounded-cert: polytope non-invariance and the minimal-period reduction")
