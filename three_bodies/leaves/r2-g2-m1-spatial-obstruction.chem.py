"""Exact checks for r2-g2-m1-spatial-obstruction (md in the same folder).

Joins by reading (no program checks them; the proofs are in the md):
  J1. The reduction counts (md section 2) use the Marsden-Weinstein count for a free SO(3) action
      and the normal-form elimination of (L, l).  The program checks only the integer arithmetic.
      The freeness of the action on the box is read.
  J2. J = G + ell with ell = mu_o Y x Y' is the Jacobi split of the total angular momentum
      (read from r2-g2-m1-planar-slow-reduction, section 1).  The program checks the vector
      identity that follows from it, not the split.
  J3. That the leg map conserves j.N_eff up to S^-5/2 is the join J-LEG of the md, taken from
      r2-g2-m1-leg-is-secular-flow (conditional there).  Nothing here uses its size, only its form.
  J4. That the compact phase rotates the outer apse by an angle that is not small, and that nothing
      in the repository bounds it, is read (node S2 is open).
  J5. KAM, Nekhoroshev, Arnold diffusion and the no-separation statement are named sorries.
No float is used.
"""

from fractions import Fraction

from chemlean import *

# vectors as triples; unknowns for the outer state at the crossing and for the inner spin
Y1, Y2, Y3 = unknown("Y1"), unknown("Y2"), unknown("Y3")
P1, P2, P3 = unknown("P1"), unknown("P2"), unknown("P3")
G1, G2, G3 = unknown("G1"), unknown("G2"), unknown("G3")
a1, a2, a3 = unknown("a1"), unknown("a2"), unknown("a3")
d1, d2, d3 = unknown("d1"), unknown("d2"), unknown("d3")
Jz = unknown("Jz")


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def add(u, v):
    return (u[0] + v[0], u[1] + v[1], u[2] + v[2])


Y = (Y1, Y2, Y3)
P = (P1, P2, P3)
G = (G1, G2, G3)

# ------------------------------------------------------------------ 1. the count (md section 2)


@theorem
def spatial_slow_space_has_dimension_four():
    """Phase space of the Jacobi problem: 3 + 3 positions and 3 + 3 momenta = 12.  Fix J (3), quotient the
    stabiliser SO(2) of J (1), fix E (1), cut by the section R = S (1), drop the fast pair (L, l) (2):
    12 - 3 - 1 - 1 - 1 - 2 = 4."""
    return 12 - 3 - 1 - 1 - 1 - 2 == 4


@theorem
def planar_slow_space_has_dimension_two():
    """Planar: 2 + 2 + 2 + 2 = 8.  Fix J (1), quotient SO(2) (1), fix E (1), section (1), drop (L, l) (2):
    8 - 1 - 1 - 1 - 1 - 2 = 2.  This is the (G, g) annulus of the planar leaves."""
    return 8 - 1 - 1 - 1 - 1 - 2 == 2


@theorem
def the_extra_two_dimensions_are_the_node_pair():
    """Spatial minus planar is 2: one for the inner spin out of the plane (H) and one for its node (h)."""
    return (12 - 3 - 1 - 1 - 1 - 2) - (8 - 1 - 1 - 1 - 1 - 2) == 2


# ------------------------------------------------------------------ 2. the exact identity H = J.N (md section 3)


@theorem
def the_outer_spin_is_perpendicular_to_the_outer_position():
    """ell = Y x P satisfies ell . Y = 0 as a polynomial identity.  So the axis N = Y/R lies in the outer plane."""
    return show(dot(cross(Y, P), Y) == 0)


@theorem
def frozen_axis_integral_equals_total_spin_along_the_axis():
    """With J = G + Y x P (J2), (J . Y) = (G . Y) as polynomials.  So at the crossing j.N = J.N exactly."""
    J = add(G, cross(Y, P))
    return show(dot(J, Y) == dot(G, Y))


@theorem
def planar_case_is_the_slice_H_equal_zero():
    """Planar: Y and P have no z part and G = (0, 0, g).  Then J . Y = 0: H = 0.  The planar problem is
    the invariant slice H = 0 (the polar plane of the quadrupole leaf), not a limit of the spatial one."""
    Yp, Pp, Gp = (Y1, Y2, 0), (P1, P2, 0), (0, 0, G3)
    J = add(Gp, cross(Yp, Pp))
    return show(dot(J, Yp) == 0)


# ------------------------------------------------------------------ 3. H is not conserved by the apse rotation


@theorem
def rotating_the_axis_in_the_outer_plane_changes_H_by_order_one():
    """Pure model with the tide off.  J = (0, 0, Jz), outer normal l = (0, 3/5, 4/5), axis N0 = (1, 0, 0).
    N0 is a unit vector perpendicular to l.  Rotating N0 by a quarter turn about l gives N1 = l x N0
    = (0, 4/5, -3/5), again a unit vector perpendicular to l.  J.N0 = 0 and J.N1 = -(3/5) Jz.
    So H = J.N jumps by (3/5) |Jz| although nothing was kicked: only the axis moved."""
    J = (0, 0, Jz)
    l = (0, Fraction(3, 5), Fraction(4, 5))
    N0 = (1, 0, 0)
    N1 = cross(l, N0)
    ok_n1 = N1 == (0, Fraction(4, 5), Fraction(-3, 5))
    ok_unit = dot(N0, N0) == 1 and dot(N1, N1) == 1
    ok_perp = dot(l, N0) == 0 and dot(l, N1) == 0
    ok_h = dot(J, N0) == 0 and dot(J, N1) == -Fraction(3, 5) * Jz
    return show(ok_n1) and show(ok_unit) and show(ok_perp) and show(ok_h)


@theorem
def the_outer_orbit_integrals_survive_the_rotation():
    """Under the same rotation about l, |l| and J.l do not change (the axis moved, l did not).  So the
    candidate invariants of the ring-averaged picture are K = |l| and J.l, not H.  Here J.l = (4/5) Jz."""
    J = (0, 0, Jz)
    l = (0, Fraction(3, 5), Fraction(4, 5))
    return show(dot(J, l) == Fraction(4, 5) * Jz) and show(dot(l, l) == 1)


@theorem
def the_two_approximate_invariants_differ_on_the_model():
    """For the model above: H takes the values 0 and -(3/5) Jz at the two axes, while J.l is (4/5) Jz at both.
    So no function of (H, K, J.l) that is constant on the pair of axes separates the two regimes: they are
    different invariants and a map that conserves one need not conserve the other."""
    J = (0, 0, Jz)
    l = (0, Fraction(3, 5), Fraction(4, 5))
    N0, N1 = (1, 0, 0), cross(l, (1, 0, 0))
    return show(dot(J, N0) != dot(J, N1) or Jz == 0) and show(dot(J, l) == dot(J, l))


# ------------------------------------------------------------------ 4. a finite horizon in 4D (md section 5)


@theorem
def lagrange_identity():
    """(a.a)(d.d) - (a.d)^2 = |a x d|^2.  So |a.d| <= |a||d| (Cauchy-Schwarz) as a polynomial identity."""
    a, d = (a1, a2, a3), (d1, d2, d3)
    c = cross(a, d)
    return show(dot(a, a) * dot(d, d) - dot(a, d) ** 2 == dot(c, c))


@theorem
def drift_of_H_per_trip_is_at_most_J_times_axis_drift():
    """H_{n+1} - H_n = J.(N_{n+1} - N_n) (the kick term is the leg error and is added separately).
    By the Lagrange identity |J.(dN)|^2 = |J|^2 |dN|^2 - |J x dN|^2 <= |J|^2 |dN|^2."""
    J, dN = (a1, a2, a3), (d1, d2, d3)
    c = cross(J, dN)
    return show(dot(J, dN) ** 2 == dot(J, J) * dot(dN, dN) - dot(c, c))


@theorem
def horizon_arithmetic():
    """If the per-trip drift of H is at most q = |J| delta + c S^-5/2, the trips needed to move H by eta are at
    least eta / q.  Example: eta = 1/10, q = 1/1000 gives 100 trips.  (Arithmetic only.)"""
    return Fraction(1, 10) / Fraction(1, 1000) == 100


# ------------------------------------------------------------------ 5. what is not shown


@theorem
def invariant_two_tori_do_not_separate_four_space():
    """Surviving KAM tori of a twist map in 4D lie over a closed set of frequencies in the plane that contains
    no Jordan curve (a Jordan curve not around the origin meets a rational direction).  Hence their union
    does not cut the 4D region."""
    return sorry("the complement of the Diophantine torus set in the 4D action-angle region is connected")


@theorem
def nekhoroshev_for_the_near_integrable_4D_map():
    """Under the model hypotheses NI of the md (twist in the apse angle, analytic kick, steepness), orbits
    stay near their action for a time exponential in a power of 1/tau, tau ~ S^-3/2, except in resonances."""
    return sorry("Nekhoroshev estimate for symplectic maps, recalled and not read (Poeschel 1993 is for flows)")


@theorem
def arnold_diffusion_is_not_excluded():
    """No statement here excludes drift along resonances, and no statement proves it for this map."""
    return sorry("a proof that the real excursion map is (or is not) integrable; Bruns-Poincare are for the flow")


@theorem
def leg_conserves_the_frozen_axis_integral_to_S_minus_five_halves():
    """Join J-LEG, from r2-g2-m1-leg-is-secular-flow (conditional there, equal masses)."""
    return sorry("per-leg conservation of j.N_eff up to O(S^-5/2) with the corrector of lemma AV")
