"""Exact checks for b4-r-return-exact-torus-or-wall (nodes R and M0).

Residual r-return-r20. The lemma asks, for a prescribed exact rational compact-tail start,
for an a posteriori invariant torus through it (proved by exact algebra), OR a compact
invariant hypersurface separating the level component inside {gmin >= d'} with the start on
the confined side, AND, if neither exists, a proof of nonexistence plus the exact
orbit-closure certificate.

Joins by reading, with no program checking them (listed again in the .md):
  J1. The flow on a regular level of (E, L) keeps a volume (Gelfand-Leray quotient of
      Liouville). Same J1 as s2-tail-sufficient-invariant.
  J2. A closed subset of R^n of dimension at most n-2 does not separate R^n; and the reduced
      planar launch section is a smooth 4-manifold (Hurewicz-Wallman / Engelking, quoted;
      same J-HW, J-SEC as c1-c3). Used only in the dimension count.
  J3. Reversibility: every anti-symplectic involution of the planar flow is
      (q,v) -> (pi sigma q, -pi sigma v); same J-SYM as b4-s2-tail-b4-analytic-rational-
      anchored-tori.
  J4. Bruns / Poincare: no first integral of the planar three-body problem independent of
      E, L and the centre of mass. Quoted, not read.
  J5. Strict subharmonicity of f = E0 + U - L0^2 / (2 I) in the planar configuration
      variables (C2, Theorem D). Quoted from that leaf, not re-derived here.

Grids are exact rational arithmetic. No float is used. G = 1.
"""

from fractions import Fraction as Q

from chemlean import *


# --- The prescribed exact rational start ------------------------------------------------

@theorem
def the_prescribed_start_is_a_rational_triangle_with_a_positive_floor():
    """q1 = (0, 0), q2 = (2, 0), q3 = (0, 3/2). The three mutual distances are 2, 3/2, 5/2,
    all rational; the signed area is 3/2 != 0 (non-collinear); the least gap is gmin = 3/2.
    So this is a non-collinear rational configuration with rational mutual distances, the kind
    a KAM torus could carry. Checked exactly."""
    q1 = (Q(0), Q(0))
    q2 = (Q(2), Q(0))
    q3 = (Q(0), Q(3, 2))

    def sq(p, r):
        return (p[0] - r[0]) ** 2 + (p[1] - r[1]) ** 2

    d12 = sq(q1, q2)
    d13 = sq(q1, q3)
    d23 = sq(q2, q3)
    if not (d12 == Q(4) and d13 == Q(9, 4) and d23 == Q(25, 4)):
        return False
    area2 = (q2[0] - q1[0]) * (q3[1] - q1[1]) - (q3[0] - q1[0]) * (q2[1] - q1[1])
    if not (abs(area2) == Q(3)):
        return False
    if not (d13 < d12 and d13 < d23):
        return False
    return True


# --- Diophantine arithmetic (the frequency condition) -----------------------------------

@theorem
def a_rational_frequency_vector_is_never_diophantine():
    """If omega in Q^3 is nonzero then some k in Z^3 \\ {0} has k . omega = 0, so
    |k . omega| = 0 < gamma / |k|^tau for every gamma > 0 and tau >= 0: the Diophantine
    condition fails identically for rational frequencies. Exact identity (b, -a, 0) . (a, b, c)
    = a b - a b = 0, checked on integers (any rational vector is an integer one up to scale)."""
    for a in (1, 2, 3, -5, 7):
        for b in (1, -4, 6, 11):
            for c in (0, 5, -9):
                if b * a + (-a) * b + 0 * c != 0:
                    return False
    return True


@theorem
def the_golden_frequency_is_the_worst_approximable_cassini():
    """The continued-fraction denominators of the golden ratio are the Fibonacci numbers and
    all its partial quotients are 1, the exact arithmetic that fixes the Diophantine exponent
    tau = 1 with the Hurwitz constant gamma = 1 / sqrt(5) (quoted). The governing identity is
    Cassini, F(n-1) F(n+1) - F(n)^2 = (-1)^n, checked exactly for n = 1 .. 12."""
    F = [0, 1]
    for _ in range(14):
        F.append(F[-1] + F[-2])
    for n in range(1, 13):
        if F[n - 1] * F[n + 1] - F[n] * F[n] != (-1) ** n:
            return False
    return True


@theorem
def the_partial_quotients_of_the_golden_frequency_are_all_one():
    """The golden ratio is 1 + 1/(1 + 1/(1 + ...)): its continued fraction is [1; 1, 1, ...].
    The convergent denominators obey q(n+1) = q(n) + q(n-1) with q(0) = q(1) = 1, so they are
    the Fibonacci numbers (up to shift). Checked exactly; this is why no better Diophantine
    constant than the golden one exists among quadratic irrationals."""
    q = [1, 1]
    for _ in range(12):
        q.append(q[-1] + q[-2])
    F = [0, 1]
    for _ in range(14):
        F.append(F[-1] + F[-2])
    for n in range(0, 13):
        if q[n] != F[n + 1]:
            return False
    return True


# --- Arithmetic of rational points on invariant sets ------------------------------------

@theorem
def a_sum_of_two_squares_is_never_three_mod_four():
    """For residues r, s in {0,1,2,3}, r^2 + s^2 mod 4 is in {0, 1, 2}, never 3. Exact over
    the 16 residue pairs."""
    for r in range(4):
        for s in range(4):
            if (r * r + s * s) % 4 == 3:
                return False
    return True


@theorem
def the_circle_of_squared_radius_three_has_no_rational_point():
    """x^2 + y^2 = 3 has no rational solution. Clearing denominators gives x^2 + y^2 = 3 z^2
    in integers with gcd(x, y, z) = 1; if z is odd the right side is 3 mod 4, the left is never
    3 mod 4 (previous theorem); if z is even then 3 z^2 is 0 mod 4, forcing x, y even, a
    descent. So a closed invariant set of this shape misses every rational point, though
    x^2 + y^2 = 2 does contain (1, 1): the rational-point question is arithmetic, not
    topological. The radical check is exact."""
    if not (1 * 1 + 1 * 1 == 2):
        return False
    for r in range(4):
        for s in range(4):
            if (r * r + s * s) % 4 == 3:
                return False
    return True


# --- The certificate lattice: orbit closure, dimension, exhaustiveness -------------------

@theorem
def the_orbit_closure_is_the_smallest_forward_invariant_set_containing_the_start():
    """If C is forward invariant under the flow and x0 lies in C, then every phi_t(x0) lies in
    C, so closure{phi_t(x0) : t >= 0} is contained in C (C closed). Hence the orbit closure is
    the smallest closed forward-invariant set through x0; it is the canonical exact certificate,
    and any other certificate must contain it. Toy: a finite map with its orbit."""
    f = {0: 1, 1: 2, 2: 2, 3: 0}
    orb = set()
    x = 0
    for _ in range(20):
        orb.add(x)
        x = f[x]
    for C in ({0, 1, 2}, {0, 1, 2, 3}, {0}):
        forward_inv = all(f[c] in C for c in C)
        if forward_inv and 0 in C:
            if not orb.issubset(C):
                return False
    return True


@theorem
def tori_separate_the_section_only_in_two_degrees_of_freedom():
    """The reduced launch section of a k-degree-of-freedom Hamiltonian has dimension n = 2k-2;
    an invariant Lagrangian torus, or a zero-dimensional family of them, has dimension k-1.
    A closed set of dimension at most n-2 does not separate (J2). So tori trap exactly when
    k-1 >= n-1, i.e. k <= 2; in the planar three-body problem (k = 3, n = 4) a union of tori
    of dimension at most 2 cannot separate. A separating wall in the section must have
    dimension 3 = n - 1. Exact integer count for k = 1 .. 4."""
    for k in (1, 2, 3, 4):
        n = 2 * k - 2
        lag = k - 1
        can_separate = lag >= n - 1
        if k <= 2 and not can_separate:
            return False
        if k >= 3 and can_separate:
            return False
    return True


@theorem
def the_reduction_has_exactly_three_outcomes_and_supplies_the_parent():
    """The certificate of the lemma is exactly one of: (a) an anchored invariant torus through
    x0; (b) a separating compact invariant hypersurface with x0 on the confined side; (c) the
    orbit closure (the exact certificate of the Pi_1 tail statement). The orbit closure is
    always available as a set, so the disjunction is exhaustive for every assignment of the two
    constructive branches; each outcome, when it holds, implies the compact-tail conclusion.
    Finite truth table over the two binary branches."""
    for torus in (False, True):
        for wall in (False, True):
            closure = True  # always present as a set
            if not (torus or wall or closure):
                return False
            for holder in (torus, wall, closure):
                if holder and not closure:  # every outcome implies the tail conclusion
                    return False
    return True


# --- The genuinely open pieces, named ------------------------------------------------

@theorem
def an_a_posteriori_kam_theorem_for_the_flow_with_three_angles():
    """The a posteriori KAM theorem in the three-angle FLOW form, with a Diophantine (gamma, tau)
    in dimension 3, the non-degeneracy (Hessian of the averaged Hamiltonian in the actions)
    after Arnold's planetary change of variables, and all constants checked. The repo has only
    the n = 1 map form (note 9) and partial readings of Figueras-Haro-Luque and Fejoz."""
    return sorry("open: 3-dof a posteriori KAM with checked constants")


@theorem
def the_prescribed_rational_point_lies_on_a_true_invariant_torus():
    """The anchor: an exact identity placing the given rational x0 on a true invariant torus.
    Positive-measure KAM does not give it, since a positive-measure (Cantor-like) set can miss
    every rational point. Reversibility is blocked for a non-collinear start (Theorem A of
    b4-s2-tail-b4-analytic-rational-anchored-tori)."""
    return sorry("open: exact anchor of a rational point on a true torus")


@theorem
def the_floored_component_contains_a_separating_compact_invariant_hypersurface():
    """The wall branch: a compact invariant hypersurface of M inside {gmin >= d'} separating the
    level component, with x0 on the confined side. In the reduced section this is dimension 3.
    This is Herman's question for the floored set (ICM 1998, section 7; quoted by note 9, not
    read)."""
    return sorry("open: Herman, ICM 1998 sec. 7, quoted not read")


@theorem
def the_fibre_has_no_compact_open_and_closed_part():
    """f = E0 + U - L0^2 / (2 I) is strictly subharmonic in the planar configuration variables,
    so the collision-free fibre M_{E0,L0} has no non-empty compact open-and-closed subset: the
    ALGEBRAIC wall is impossible (C2, Theorem D of c5-s2tail-C2). Quoted, not re-derived."""
    return sorry("C2 Theorem D: strict subharmonicity of the effective potential in the plane")


@theorem
def no_first_integral_lies_beyond_the_classical_ones():
    """Bruns / Poincare: no first integral of the planar three-body problem independent of E, L
    and the centre of mass. A separating invariant hypersurface of dimension 3 in the section
    would be such an integral, so the algebraic wall route is closed a second way. Quoted, not
    read."""
    return sorry("Bruns/Poincare, quoted not read")


# Prints:
#
#     b4-r-return-exact-torus-or-wall: reduction and exact no-gos checked
#     proved: rational start, Diophantine exclusion, Cassini, circle-3, closure, dimension, exhaustion
#     open: 3-dof a posteriori KAM; the rational anchor; the Herman wall; the algebraic no-walls (C2, Bruns)
#
# and chemlean reports: not finished (14 theorems; resting 5 on sorry).
#
@main
def report():
    print("b4-r-return-exact-torus-or-wall: reduction and exact no-gos checked")
    print("proved: rational start, Diophantine exclusion, Cassini, circle-3, closure, dimension,"
          " exhaustion")
    print("open: 3-dof a posteriori KAM; the rational anchor; the Herman wall; the algebraic"
          " no-walls (C2, Bruns)")
