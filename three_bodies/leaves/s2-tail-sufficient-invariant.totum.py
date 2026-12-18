"""Exact checks for s2-tail-sufficient-invariant (node S2, infinite compact tail).

Joins by reading, with no program checking them (listed again in the .md):
  J1. The flow on a regular level of (E, L) keeps a volume (Gelfand-Leray quotient of Liouville).
  J2. Central configurations of three bodies: exactly the Lagrange triangle and one collinear
      configuration per ordering (textbook, not read).
  J3. Components of {U >= c} on the shape sphere are path connected (analytic sets, not read).
  J4. The Hill region lift: a path of shapes inside {U_s >= c} lifts to a path in the level (hand).
  J5. U on the collinear arc of the shape sphere has a mirror symmetry, so the gradient there is
      tangent to the arc (hand).
  J6. (2026-12-18) b4-r-return-certificate-obstructions-w-torus-wall's
      `an_a_posteriori_kam_theorem_for_the_flow_with_three_angles` states the step that
      `a_posteriori_kam_for_three_degrees_of_freedom` names: an a posteriori KAM theorem for the
      Hamiltonian flow with three angles (not note 9's map), with a Diophantine condition on the
      frequency vector, non-degeneracy after Arnold's planetary change of variables, and checked
      constants. The called sorry is that program's own.
  J7. (2026-12-18) The same program's `the_prescribed_rational_point_lies_on_a_true_invariant_torus`
      (the anchor: the given exact rational start lies on a true invariant torus, with the
      Diophantine frequency of its KAM step) states what `a_rational_point_on_a_kam_torus` asks for
      Q-torus (section 1 of the .md: a proved torus through one exact rational start). The anchor
      for the given start gives the rational point by existence; its sorry is that program's own.
Grids are exact rational arithmetic. They check an identity or an inequality at the listed points
and are not a proof for all points unless the docstring says the identity is polynomial and cites it.
No float is used. G = 1.
"""

from fractions import Fraction as Q

from totum import *

# The program that owns the three-angle a posteriori KAM step and the rational anchor (J6, J7).
_wall = use("b4-r-return-certificate-obstructions-w-torus-wall")


@theorem
def the_best_scale_on_a_ray_is_u_over_l_squared():
    """E + U x - L^2 x^2 / 2 = (E + U^2 / (2 L^2)) - (L^2 / 2) (x - U / L^2)^2, an identity.
    Here x = 1 / lambda is the inverse scale of a shape with I = 1. So the largest value on the ray
    is E + U^2 / (2 L^2) at x = U / L^2, and a shape is reached by the Hill region iff
    U^2 >= -2 E L^2. Checked on an exact grid (the identity is a polynomial one: expand the square)."""
    for e in (Q(-1), Q(-3, 2), Q(-1, 7)):
        for u in (Q(1), Q(5, 3), Q(7)):
            for l in (Q(1, 2), Q(2), Q(3, 4)):
                for x in (Q(0), Q(1, 3), Q(2), Q(9, 5)):
                    lhs = e + u * x - l * l * x * x / 2
                    rhs = (e + u * u / (2 * l * l)) - (l * l / 2) * (x - u / (l * l)) ** 2
                    if lhs != rhs or lhs > e + u * u / (2 * l * l):
                        return False
    return True


@theorem
def equal_distances_minimise_the_potential_at_fixed_inertia():
    """Tangent bound 1/r >= 3/(2 rho) - r^2/(2 rho^3) for r, rho > 0, because
    (r - rho)^2 (r + 2 rho) = r^3 - 3 rho^2 r + 2 rho^3 >= 0.  Summing with weights w = m_i m_j and
    r = r_ij, rho the common value with sum w r^2 = sum w rho^2 gives U >= (3/2) sum w / rho
    - (1/2) sum w r^2 / rho^3 = sum w / rho: equality iff all r_ij equal, the Lagrange triangle.
    So the Lagrange triangle is the global minimum of U at fixed I. The polynomial identity is
    checked on an exact grid."""
    for r in (Q(1, 5), Q(1, 2), Q(1), Q(7, 3), Q(10)):
        for rho in (Q(1, 3), Q(1), Q(4, 3), Q(5)):
            if r**3 - 3 * rho**2 * r + 2 * rho**3 != (r - rho) ** 2 * (r + 2 * rho):
                return False
            if (r - rho) ** 2 * (r + 2 * rho) < 0:
                return False
            if 1 / r < 3 / (2 * rho) - r * r / (2 * rho**3):
                return False
    return True


@theorem
def a_strict_inward_step_leaves_the_set_behind():
    """Toy for the first-exit step of the barrier: if p(x) = 0 and p'(x) > 0 then p(x - s) < 0 for small
    s > 0, so x is not the image of a point of {p >= 0} under the time s map. On p(x) = x with x' = 1
    this reads: the point 0 of {x >= 0} has the preimage -s outside the set. Checked at rational s."""
    for s in (Q(1, 2), Q(1, 10), Q(1, 1000)):
        if not (0 - s < 0):
            return False
    return True


@theorem
def a_set_that_is_closed_forward_invariant_and_has_a_strict_barrier_is_invariant_both_ways():
    """Liouville step. The level M carries an invariant volume (J1). A compact A with phi_t(A) in A for
    t >= 0 and A = closure of its interior has phi_t(A) = A: A minus phi_t(A) is relatively open in A
    and null, so empty. Hand proof in the .md (section 3). J1 is not checked here."""
    return sorry("J1: invariant volume on a regular level of (E, L); the rest is the hand proof")


@theorem
def no_local_maximum_of_the_potential_on_the_shape_sphere():
    """Central configurations of three bodies are the Lagrange triangle (a global minimum, shown above)
    and one collinear configuration per ordering (Moulton). The latter is the minimum of U along its
    collinear arc (U to infinity at both ends, one critical point), so not a local maximum on the sphere."""
    return sorry("J2, J5: classification of central configurations (Euler, Lagrange, Moulton; not read)")


@theorem
def the_hill_component_of_any_start_reaches_a_vanishing_gap():
    """Every component of the (E, L) level that has an open and closed compact part is impossible: the
    shape component of {U_s >= c} cannot be compact (no local maximum), so by J3 and J4 the level
    component of x0 contains points with a gap below any d."""
    return sorry("J3, J4: path connectedness of analytic sublevel components; lift of a shape path")


@theorem
def no_strict_barrier_certifies_any_regular_start():
    """Theorem 2 of the .md: no set A = {p_a >= 0} with a strict inward flow on each vanishing p_a and
    a floor d, d' > 0 exists inside a regular level of (E, L), E < 0, planar. Rests on the three
    sorries above."""
    return sorry("assembly of the three sorries above; the hand proof is section 3 of the .md")


@theorem
def a_rational_point_on_a_kam_torus():
    """Does an invariant torus with Diophantine frequency of a three-body Hamiltonian away from collision
    contain a point with rational coordinates, for rational masses and rational G? Not known here.
    Since 2026-12-18 a call to the anchor of the torus-wall leaf, which puts the given rational start
    on a true torus (J7)."""
    return _wall.the_prescribed_rational_point_lies_on_a_true_invariant_torus()


@theorem
def a_posteriori_kam_for_three_degrees_of_freedom():
    """The Figueras-Haro-Luque style theorem for the Hamiltonian flow with three angles (not the map of
    note 9). Needs a checked inequality with explicit constants in that setting. Since 2026-12-18
    a call to the program that owns the same step (J6)."""
    return _wall.an_a_posteriori_kam_theorem_for_the_flow_with_three_angles()


@theorem
def the_floored_set_has_empty_interior_in_every_level():
    """Herman's question restricted to the set R_{d,S} of starts with a floor d and diameter S for all
    forward time. By Poincare recurrence R's interior lies in the non-wandering set."""
    return sorry("open: wide open (Herman, ICM 1998, quoted in note 9, not read)")
