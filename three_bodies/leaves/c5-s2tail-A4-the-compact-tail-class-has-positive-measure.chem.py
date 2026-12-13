"""Leaf c5-s2tail-A4: the compact-tail class F_d(S1) has positive measure for some rational masses.

G = 1, planar, centre of mass at rest. F_d(S1) = {y : gmin(phi_t y) >= d and R(phi_t y) <= S1, t >= 0}.

What this file checks, in exact arithmetic: ONE rational start with an infinite compact tail
(an Euler rigid rotation, rational masses, rational positions and velocities). It has measure zero
and is only a witness that the class is not empty at a rational start. The positive-measure claim
itself rests on a KAM theorem and is a named sorry below.

Joins by reading (no program checks them):
  J1. Liouville volume is kept by the flow and E, L are first integrals (textbook, not read).
  J2. Coarea/Fubini: mu(F) > 0 and a null critical set of (E, L) give a positive-measure set of levels
      with positive level measure (textbook, not read).
  J3. KAM input: Fejoz 2002 (J. Diff. Eq. 183), section 2.1 and the highlights of section 3.2
      (Theorem 3.3), PARTLY read: a positive measure of Lagrangian invariant tori in the perturbing
      region, which contains the lunar region a1/a2 small for any fixed masses. Whether the measure
      is positive for each FIXED mass vector, and its transfer from the rotation-reduced space to
      the Galilean phase space, are read from highlights only.
  J4. Arnold 1963 and Chierchia-Pinzari 2011: named from memory, NOT read. Nothing rests on them.
Sources: s2-tail-sufficient-invariant.md (read), m0-confinement-bound (read).
"""

from fractions import Fraction as Q

from chemlean import *

# Euler rigid rotation: masses (28, 42, 28) at x = -1, 0, 1, angular speed 7.
M = (Q(28), Q(42), Q(28))
X = (Q(-1), Q(0), Q(1))
OMEGA = Q(7)


def accel(i):
    """Newton acceleration of body i on the line (G = 1)."""
    a = Q(0)
    for j in range(3):
        if j != i:
            d = X[j] - X[i]
            a += M[j] * d / abs(d) ** 3
    return a


@theorem
def the_euler_start_is_a_rigid_rotation_with_rational_data():
    """Each body has acceleration -omega^2 * x_i (the centre is at 0), so the line rotates rigidly."""
    return all(accel(i) == -OMEGA**2 * X[i] for i in range(3))


@theorem
def the_euler_start_has_zero_momentum_and_centre():
    """Velocities (0, 7 x_i) in the perpendicular direction: sum m v = 0 and sum m x = 0."""
    return sum(m * x for m, x in zip(M, X)) == 0 and sum(m * OMEGA * x for m, x in zip(M, X)) == 0


@theorem
def the_euler_start_has_constant_gaps_one_one_two():
    """Rigid rotation keeps the gaps: gmin = 1 and R = 2 for all t, so it lies in F_1(2)."""
    gaps = (X[1] - X[0], X[2] - X[1], X[2] - X[0])
    return min(gaps) == 1 and max(gaps) == 2


@theorem
def the_euler_start_has_negative_energy():
    """E = T - U = (1/2) sum m (omega x)^2 - sum m m / r, exact. Bound motion needs E < 0."""
    T = sum(m * (OMEGA * x) ** 2 for m, x in zip(M, X)) / 2
    U = M[0] * M[1] / 1 + M[1] * M[2] / 1 + M[0] * M[2] / 2
    return T - U < 0


@theorem
def f_is_closed_so_the_union_over_n_covers_the_tori():
    """F_d(S1) is closed (compactness of {gmin >= d, R <= S1, |E| <= c}); every KAM torus is compact in P
    so it lies in F_{1/n}(n) for n large; sigma-additivity picks one n with positive measure.
    Hand proof in the .md, section 3."""
    return sorry("J1, J2 and the hand proof of section 3 of the .md; no program here checks measure theory")


@theorem
def a_positive_measure_set_of_compact_tori_exists_for_fixed_rational_masses():
    """KAM input: Fejoz 2002 Theorem 3.3 (highlights read), Arnold 1963 (not read). Constants are not made explicit,
    so d and S1 are existential here."""
    return sorry("J3: positive measure of Lagrangian tori in the lunar region for fixed rational masses (partly read)")


@theorem
def the_level_slice_has_positive_measure_for_a_positive_measure_set_of_levels():
    """Fubini over (E, L); the critical set of (E, L) is a proper analytic set, so null (J2)."""
    return sorry("J2: coarea on the reduced phase space")


@theorem
def some_rational_start_lies_on_a_kam_torus():
    """OPEN. Positive measure does not say a rational point is in F: a fat Cantor set can miss Q^n."""
    return sorry("open: arithmetic of rational points on KAM tori (not decided by measure)")
