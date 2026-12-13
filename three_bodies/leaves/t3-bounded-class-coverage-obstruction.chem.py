from itertools import combinations, permutations

from chemlean import *

# Lemma t3-bounded-class-coverage-obstruction: finite models and exact checks
# for the box-invariance obstruction. The proof is in the .md.
#
# JOINS BY READING (no program checks them):
#   J1. Liouville: the flow F = (v, a(q)) has divergence zero. Textbook.
#       Sorry `liouville_and_divergence_theorem_for_polyhedral_sets`.
#   J2. A finite union of boxes with nonempty interior is a polyhedral set: its
#       boundary has a relatively open dense set of regular facet points.
#       Sorry `polyhedral_regular_boundary_points`.
#   J3. The collision-free set D of centre-of-mass configurations is open and
#       connected (collision sets have codimension at least 2), and the
#       acceleration a is real analytic on D. Sorry `collision_free_set_connected_analytic`.
#   J4. The hand case analysis of section 2 of the .md (four cases). Not run.
#       Sorry `no_facet_has_zero_flux`.
# Sources: none opened. Repository leaves read: t3-necessary-semidecidability.md,
# r2-g9-t3-coverage-reduction.md, r2-g9-t3-flow-computable.md (headers),
# LEAF_B.md, leaves/README.md.

# --- (1) volume-preserving self-map of a regular set that maps it into itself maps it onto itself.
# Finite model: a bijection of a finite set preserves counting measure.
POINTS = range(5)


def subsets_of(points):
    pts = list(points)
    return [frozenset(c) for r in range(len(pts) + 1) for c in combinations(pts, r)]


@theorem
def into_itself_means_onto_for_a_measure_preserving_bijection():
    """Every bijection phi of 5 points and every subset P with phi(P) inside P has phi(P) = P."""
    for perm in permutations(POINTS):
        for P in subsets_of(POINTS):
            image = frozenset(perm[x] for x in P)
            if image <= P and image != P:
                return False
    return True


# --- (2) the continuous-time hypothesis matters. Harmonic oscillator, flow = rotation.
# The time-pi/2 map is the exact rational matrix (q, p) -> (p, -q). It maps the
# square [-1, 1]^2 onto itself. But the flux through the face q = 1 is p, not 0.
CORNERS = [(-1, -1), (-1, 1), (1, -1), (1, 1)]


def quarter_turn(point):
    q, p = point
    return (p, -q)


@theorem
def a_box_can_be_invariant_for_one_time_map_of_an_oscillator():
    """The quarter-turn maps the corner set of the square onto itself, exactly."""
    return {quarter_turn(c) for c in CORNERS} == set(CORNERS)


@theorem
def but_not_invariant_for_the_oscillator_flow():
    """At the point (1, 1/2) on the face q = 1 the flow has q' = p = 1/2 > 0, so it leaves the square."""
    q, p = 1, 1 / 2
    return q + p * exact("0.001") > 1


# --- (3) why the centre of mass must be removed. Three bodies, masses 1, 2, 3.
# The momentum balance sum m_i a_i = 0 is exact; it makes the face v_cm = c invariant.
MASSES = (1, 2, 3)
# Pythagorean positions: pair distances 3, 4, 5 so that all accelerations are rational.
POS = ((0, 0), (3, 0), (0, 4))
DIST = {(0, 1): 3, (0, 2): 4, (1, 2): 5}


def accel(i):
    ax = ay = 0
    for j in range(3):
        if j == i:
            continue
        r = DIST[(min(i, j), max(i, j))]
        ax += MASSES[j] * (POS[j][0] - POS[i][0]) / r**3
        ay += MASSES[j] * (POS[j][1] - POS[i][1]) / r**3
    return (ax, ay)


@theorem
def momentum_balance_holds_exactly_at_the_sample_configuration():
    """sum_i m_i a_i = 0 (G = 1), so the centre of mass has no acceleration."""
    sx = sum(MASSES[i] * accel(i)[0] for i in range(3))
    sy = sum(MASSES[i] * accel(i)[1] for i in range(3))
    return sx == 0 and sy == 0


@theorem
def individual_accelerations_do_not_vanish_at_the_sample_configuration():
    """Each body has nonzero acceleration, so a face v_i = c of a box is not invariant."""
    return all(accel(i) != (0, 0) for i in range(3))


@theorem
def moving_pair_sum_is_positive_for_every_non_constant_shift():
    """Section 2, case 4: for every shift w of the bodies that is not the same for all
    three, the sum over pairs with w_i != w_j of m_i m_j / r_ij is positive. Checked
    for every choice of which bodies move together (the partitions of {0,1,2})."""
    for moving in ({0}, {1}, {2}):
        total = 0
        for (i, j), r in DIST.items():
            if (i in moving) != (j in moving):
                total += MASSES[i] * MASSES[j] / r
        if total <= 0:
            return False
    return True


# --- Named hand steps.
@theorem
def liouville_and_divergence_theorem_for_polyhedral_sets():
    """The flux of a divergence-free smooth field through the boundary of a compact polyhedral set is 0."""
    return sorry(
        "liouville_and_divergence_theorem_for_polyhedral_sets: textbook (J1); "
        "div(v, a(q)) = 0 because a does not depend on v"
    )


@theorem
def polyhedral_regular_boundary_points():
    """A finite union of boxes with nonempty interior has boundary points near which it is a half-ball."""
    return sorry("polyhedral_regular_boundary_points: textbook polyhedral geometry (J2)")


@theorem
def collision_free_set_connected_analytic():
    """D is connected and the acceleration is real analytic on D."""
    return sorry(
        "collision_free_set_connected_analytic: collision sets are subspaces of "
        "codimension d >= 2 in the centre-of-mass space (J3)"
    )


@theorem
def no_facet_has_zero_flux():
    """No hyperplane piece in D x V has the flow field tangent to it everywhere."""
    return sorry(
        "no_facet_has_zero_flux: four-case hand proof, section 2 of the .md (J4)"
    )
