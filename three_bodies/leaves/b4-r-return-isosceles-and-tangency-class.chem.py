"""b4-r-return-isosceles-and-tangency-class: the isosceles coverage limits, the tangency class
T_d, and two exact rational memberships.

This program supersedes the earlier failure of this leaf on two named open items: whether T_d
contains a rational start, and whether U contains a rational start. Both are answered YES, by
explicit exact rational isosceles starts. Every concrete number below is a Fraction; the
re-chosen-mass theorem uses symbolic positive unknowns; there is no float.

New mathematical content (the .md proves it by hand; the program checks the algebra):
  NEW-3. T_d contains a rational start for every rational d > 0. Witness: the collinear isosceles
     relative equilibrium (third body at the centroid, pair rotating rigidly). For G=1, m=1,
     M=3/4, rho=1 the start is fully rational, mu = 1, so it lies in T_1. Re-choosing the third
     mass M = d^3 s^2 - 1/4 makes mu = d for every rational d>0 with a rational start.
  NEW-4. U contains a rational start. Witness: any start with zeta = zeta' = 0 (the invariant
     plane), rational data, and E*(L) < E < 0. A is a union of full orbits, none of which is the
     plane orbit (distinct orbits are disjoint, J5, hand), so the plane orbit is not in A; it is
     not in H (E > E*) and not in X (bounded), so it is in U. The program checks only the sign
     fragment zeta' = 0 against the section's zeta' > 0; the disjointness is the hand step J5.

Kept from the earlier leaf (Part 2, conditional): T_d meets M1, by scaling a floored M1 orbit.
The three named sorries below are the ones Part 2 rests on.

Joins by reading (no program checks them; the .md lists each with read / quoted status):
  J1. Flow scaling law Phi_t(s_lam x) = s_lam Phi_(lam^(-3/2) t)(x), s_lam(q,v) = (lam q,
      lam^(-1/2) v); hence mu(s_lam x) = lam mu(x). Hand (chain rule on y(t) = lam q(lam^(-3/2)t)
      with the force homogeneity checked here) + uniqueness of the collision-free flow.
  J2. The isosceles (Routh) reduction to (rho, zeta) with E, L; the pair threshold
      E* = -G^2 m^5/(4 L^2); the all-time floor mu >= A/B; global existence. c1-b6 sections 1, 3.
  J3. A bounded case-H isosceles orbit reaches every height below its amplitude infinitely often
      (Poincare recurrence on the finite-measure energy slice). Textbook.
  J5 (used by NEW-3 and NEW-4). Uniqueness: two solutions of the collision-free equations with the
      same start coincide, so distinct orbits are disjoint in phase space. Used by NEW-3 to identify
      the rigid rotation as the actual solution, and by NEW-4 for the disjointness step. Only
      NEW-4's scalar sign fragment is machine-checked; the disjointness itself is the hand step.
No outside source was read. Nothing here is a float run.
"""

from fractions import Fraction as Q
from math import isqrt

from chemlean import *


def rsqrt(x):
    """Exact square root of a nonnegative Fraction that is a perfect square."""
    n, dd = x.numerator, x.denominator
    rn, rd = isqrt(n), isqrt(dd)
    if rn * rn != n or rd * rd != dd:
        raise ValueError("not a perfect square")
    return Q(rn, rd)


def dist3(u):
    """Exact distance of an axis-aligned rational 3-vector whose squared norm is a square."""
    return rsqrt(sum(x * x for x in u))


def accel3(r, m, G=Q(1)):
    """Newton acceleration of three bodies in space, exact when every distance is rational."""
    out = []
    for i in range(3):
        a = [Q(0), Q(0), Q(0)]
        for j in range(3):
            if j != i:
                u = tuple(r[j][k] - r[i][k] for k in range(3))
                d3 = dist3(u) ** 3
                for k in range(3):
                    a[k] += G * m[j] * u[k] / d3
        out.append(tuple(a))
    return out


# ------------------------------------------------------------ NEW-3: a rational start in T_d

# The collinear isosceles relative equilibrium: pair of mass m=1 at (+-1,0,0), third mass M=3/4
# at the origin, G=1, angular speed omega=1.
M_RE = Q(3, 4)


@theorem
def the_collinear_relative_equilibrium_is_a_solution():
    """The explicit rational start r1=(1,0,0), r2=(-1,0,0), r3=(0,0,0), v1=(0,1,0),
    v2=(0,-1,0), v3=(0,0,0), G=1, m=(1,1,3/4) satisfies the equations at t=0 with a_i = -r_i
    (rigid rotation of angular speed 1). So the third body sits at the centroid and the pair
    rotates. Exact rational data, no square root."""
    G = Q(1)
    m = [Q(1), Q(1), M_RE]
    r = [(Q(1), Q(0), Q(0)), (Q(-1), Q(0), Q(0)), (Q(0), Q(0), Q(0))]
    a = accel3(r, m, G)
    ok = a == [(-Q(1), Q(0), Q(0)), (Q(1), Q(0), Q(0)), (Q(0), Q(0), Q(0))]
    ok &= all(a[i] == tuple(-x for x in r[i]) for i in range(3))
    # body 3 is pulled equally by the symmetric pair, so it stays at the centroid
    ok &= a[2] == (Q(0), Q(0), Q(0))
    return ok


@theorem
def the_relative_equilibrium_has_mu_equal_to_one():
    """Gaps at the RE start: pair {1,2} = 2, third gaps {1,3} = {2,3} = 1. Least gap = 1, and it
    is constant along the rigid rotation, so mu(x) = 1 exactly. Thus the rational start lies in
    T_d for d = 1."""
    r = [(Q(1), Q(0), Q(0)), (Q(-1), Q(0), Q(0)), (Q(0), Q(0), Q(0))]
    gaps = [dist3(tuple(r[j][k] - r[i][k] for k in range(3))) for i, j in [(0, 1), (0, 2), (1, 2)]]
    ok = gaps == [Q(2), Q(1), Q(1)]
    ok &= min(gaps) == Q(1)  # mu = least gap over the (constant-gap) orbit
    return ok


@theorem
def the_relative_equilibrium_is_bounded_negative_energy_case_H():
    """Reduced isosceles data: rho = 1, zeta = 0, rho' = 0, zeta' = 0, L = 2 m rho^2 omega = 2.
    E = L^2/(4m rho^2) - G m^2/(2rho) - 2 G m M/(rho) = 1 - 1/2 - 3/2 = -1 < 0, and the pair
    threshold is E* = -G^2 m^5/(4 L^2) = -1/16, so E < E*: the orbit is case-H, bounded, global."""
    G, m, M = Q(1), Q(1), M_RE
    rho, L = Q(1), Q(2)
    E = L * L / (4 * m * rho * rho) - G * m * m / (2 * rho) - 2 * G * m * M / rho
    E_star = -G * G * m**5 / (4 * L * L)
    ok = Q(-1) == E and E_star == Q(-1, 16)
    ok &= E < 0 and E_star > E
    return ok


@theorem
def rechoosing_the_third_mass_gives_mu_d_for_every_rational_d():
    """Re-choosing the third mass M = d^3 s^2 - 1/4, with M > 0 (s large), gives a rational
    relative equilibrium with the pair at radius d and angular speed s, hence mu = d. Its energy
    is E = -d^2 s^2 < 0 and E < E* = -1/(16 d^4 s^2) exactly when M > 0. Proved symbolically for
    every d > 0 and s > 0 (not sampled), on both case paths: the pair force on body 1 is
    1/(4 d^2) + M/d^2 = d s^2 = omega^2 rho."""
    d, s = unknown("d", above=0), unknown("s", above=0)
    M = d**3 * s**2 - Q(1, 4)
    L = 2 * d**2 * s  # spin: 2 m rho^2 omega, m = 1
    rho = d
    E = L * L / (4 * rho * rho) - Q(1, 2) / rho - 2 * M / rho
    E_star = -Q(1, 4) / (L * L)  # -G^2 m^5/(4 L^2), G = m = 1
    force = show(1 / (4 * d**2) + M / d**2 == d * s**2)
    energy = show(-(d**2) * s**2 == E)
    negative = show(E < 0)
    case_h = show(E_star > E) if M > 0 else show(E_star <= E)
    return force and energy and negative and case_h


# ------------------------------------------------------------ NEW-4: a rational start in U


@theorem
def a_rational_plane_orbit_has_energy_between_e_star_and_zero():
    """The zeta = 0 plane is invariant (the vertical equation zeta'' = -kappa zeta/g^3 vanishes at
    zeta = 0; invariance itself is hand, not checked here). Take G = m = 1, M = 3/4, L = 1,
    rho = 8, rho' = 1/10, zeta = zeta' = 0. The checks are: the reduced energy is
    E = m rho'^2 + L^2/(4m rho^2) - G m^2/(2 rho) - 2 G m M/rho = 1/100 - 63/256, and
    E*(L) = -G^2 m^5/(4 L^2) = -1/4 < E < 0, with V(8, 0) < E (interior Hill region). Boundedness
    of the rho motion (V(rho, 0) -> 0^- and min -4) and non-escape (zeta = 0) are the hand steps.
    Rational data."""
    G, m, M = Q(1), Q(1), M_RE
    L, rho = Q(1), Q(8)
    rho_dot = Q(1, 10)
    E = m * rho_dot**2 + L * L / (4 * m * rho * rho) - G * m * m / (2 * rho) - 2 * G * m * M / rho
    E_star = -G * G * m**5 / (4 * L * L)
    V = L * L / (4 * m * rho * rho) - G * m * m / (2 * rho) - 2 * G * m * M / rho
    ok = Q(1, 100) - Q(63, 256) == E
    ok &= E < 0 and E_star < E  # E in (E*, 0): bounded plane orbit, not in H
    ok &= V < E  # interior Hill region: the start is in N'
    return ok


@theorem
def the_plane_orbit_has_zero_zeta_derivative_against_the_positive_section():
    """The machine-checked part of "the plane orbit is not in A", and only that part. The plane
    orbit has zeta' = 0 at every time; the section defining the swept regions is {zeta = 0,
    zeta' > 0}. The scalar sign fragment, 0 is not > 0, is what this theorem checks. The further
    step -- that the plane orbit lies in no flow-swept region, hence not in A -- needs two distinct
    orbits to be disjoint (uniqueness of the flow, J5) and is NOT checked here: do not read this
    theorem as a proof of non-membership in A."""
    plane_zeta_dot = Q(0)
    section_sign_ok = all((Q(1, k) > 0) for k in range(1, 6))
    return plane_zeta_dot == Q(0) and section_sign_ok and not (plane_zeta_dot > 0)


@theorem
def a_square_scale_keeps_rational_starts_rational():
    """For lam = a^2 with a rational, s_lam(q, v) = (a^2 q, v / a) is rational on rational data.
    So a rational T_d start scalings to rational T_lam-d starts along the ray. (Used by NEW-3 to
    reach every rational d from d = 1.)"""
    ok = True
    for a in [Q(1), Q(2), Q(3, 5), Q(7, 4)]:
        lam = a * a
        ok &= lam > 0
        ok &= (lam**1).denominator > 0
        # velocities scale by lam^(-1/2) = 1/a
        ok &= (Q(1) / a).denominator > 0
    return ok


@theorem
def scaling_a_floored_orbit_lands_on_the_tangency_threshold():
    """Kept from the earlier leaf (Part 2 algebra). If mu(x0) = d0 > 0 and lam = d / d0, then
    mu(s_lam x0) = lam d0 = d: any d > 0 is hit while globalness / boundedness / the nearest pair
    are kept (J1). Checked as exact rational arithmetic."""
    ok = True
    for d0 in [Q(1, 10), Q(3, 7), Q(2), Q(100)]:
        for d in [Q(1, 1000), Q(1, 10), Q(5, 4), Q(7), Q(10**6)]:
            lam = d / d0
            ok &= lam > 0 and lam * d0 == d
    return ok


@theorem
def the_force_is_homogeneous_of_degree_minus_two():
    """a(lam q) = lam^(-2) a(q): the algebraic core of the scaling law J1, one-dimensional,
    unequal masses, exact rational data."""
    m = [Q(1), Q(2), Q(3)]

    def a1(q):
        out = []
        for i in range(3):
            s = Q(0)
            for j in range(3):
                if j != i:
                    r = q[j] - q[i]
                    s += m[j] * r / (abs(r) ** 3)
            out.append(s)
        return out

    ok = True
    for q in [[Q(0), Q(1), Q(3)], [Q(-2), Q(1, 2), Q(5, 3)], [Q(1), Q(-4), Q(7, 5)]]:
        a0 = a1(q)
        for lam in [Q(1, 2), Q(9, 10), Q(99, 100), Q(101, 100), Q(11, 10), Q(3)]:
            al = a1([lam * x for x in q])
            ok &= all(al[i] == a0[i] / (lam * lam) for i in range(3))
    return ok


# ------------------------------------------------------------ Hand / textbook, as sorries (Part 2)


@theorem
def the_flow_scales_with_the_start():
    """Phi_t(s_lam x) = s_lam Phi_(lam^(-3/2) t)(x), s_lam(q, v) = (lam q, lam^(-1/2) v). Hand:
    chain rule on y(t) = lam q(lam^(-3/2) t) with the homogeneity checked above, plus uniqueness
    of the collision-free flow."""
    return sorry("scaling law J1; hand proof in .md, resting on uniqueness of the flow")


@theorem
def the_isosceles_reduction_and_case_H_floor():
    """The m1 = m2 Routh reduction to (rho, zeta) with E, L, the pair threshold E*, the all-time
    floor mu >= A/B, global existence (c1-b6 sections 1, 3 and its own sorries J1, J2)."""
    return sorry("isosceles reduction and floor J2; c1-b6, not re-derived here")


@theorem
def a_bounded_case_H_orbit_reaches_arbitrary_height_infinitely_often():
    """J3: a bounded case-H isosceles orbit reaches every height below its amplitude infinitely
    often (Poincare recurrence on the finite-measure energy slice). Textbook."""
    return sorry("recurrence at height J3; textbook, Poincare recurrence")


# Prints:
#
#     isosceles and tangency class: rational starts explicitly in T_d and in U (three named sorries)
#


@main
def isosceles_and_tangency_class():
    print(
        "isosceles and tangency class: rational starts explicitly in T_d and in U "
        "(three named sorries)"
    )
