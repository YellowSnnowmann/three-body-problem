"""Leaf c1-a4-tangency-class-has-no-open-certificate: exact checks behind the scaling proof that the
tangency class T_d has no open certificate.

Joins by reading (no program checks them):
  1. The scaling law of the flow, Phi_t(s_lam x) = s_lam Phi_(lam^(-3/2) t)(x), is a chain rule
     computation done by hand in the .md file, section 2. The program checks only its algebraic core
     (the force law is homogeneous of degree -2) on exact rational data, in one dimension, where all
     gaps are rational. It does not run the flow.
  2. The classical Lagrange homographic family (three equal masses at an equilateral triangle, each on
     a Kepler ellipse) is shown by hand in section 5. The program checks the force identity that
     shows it, on one rational equilateral triangle in Q^3 (side squared 2): the sum of the vectors
     to the other two bodies is -3 times the position from the centre of mass.
  3. That the scaled starts for lam near 1 are near the start, that bounded stays bounded, and the
     inf-scaling step are one line each in the .md file. The program checks the inf step on lists.
  4. Existence of Kepler orbits and continuous dependence are textbook, not read in repo form.
No outside source was read. The figure eight (Chenciner and Montgomery) is named in the .md as
quoted, and nothing here uses it. Nothing here is a float run: all numbers are Fractions.
"""

from fractions import Fraction as Q

from chemlean import *

M = [Q(1), Q(2), Q(3)]  # exact rational masses; G = 1


def accel_1d(q, m):
    """Newton acceleration for three bodies on a line, G = 1. Gaps are rational so this is exact."""
    out = []
    for i in range(3):
        a = Q(0)
        for j in range(3):
            if j != i:
                r = q[j] - q[i]
                a += m[j] * r / (abs(r) ** 3)
        out.append(a)
    return out


@theorem
def the_force_is_homogeneous_of_degree_minus_two():
    """a(lam q) = lam^(-2) a(q) for exact rational lam and several rational starts, with unequal
    masses. This is the algebraic core of the scaling law (.md section 2)."""
    ok = True
    for q in [[Q(0), Q(1), Q(3)], [Q(-2), Q(1, 2), Q(5, 3)], [Q(1), Q(-4), Q(7, 5)]]:
        a0 = accel_1d(q, M)
        for lam in [Q(1, 2), Q(9, 10), Q(99, 100), Q(101, 100), Q(11, 10), Q(3)]:
            al = accel_1d([lam * x for x in q], M)
            ok &= all(al[i] == a0[i] / (lam * lam) for i in range(3))
    return ok


@theorem
def the_infimum_scales_and_sorts_the_sides_of_d():
    """On exact lists of gaps (rational stand-ins for a gap record): min(lam g) = lam min(g). So with
    min(g) = d, lam < 1 gives a value below d and lam > 1 gives a floor above d. Checked for
    lam = mu^2 with rational mu close to 1 (the lams that keep rational velocities)."""
    d = Q(7, 5)
    gaps = [d, d + Q(1, 3), d + Q(1, 10**6), d + 2, d + Q(1, 10**9)]
    ok = min(gaps) == d
    for k in range(1, 13):
        mu_lo, mu_hi = 1 - Q(1, 2**k + 1), 1 + Q(1, 2**k)
        lo, hi = mu_lo**2, mu_hi**2
        ok &= min(lo * g for g in gaps) == lo * d < d
        ok &= min(hi * g for g in gaps) == hi * d > d
        ok &= abs(lo - 1) < Q(2, 2**k) and abs(hi - 1) < Q(3, 2**k)
    return ok


@theorem
def a_square_scale_keeps_rational_velocities():
    """lam = mu^2 sends positions q to mu^2 q and velocities v to v / mu: rational if mu is."""
    ok = True
    for mu in [Q(9, 10), Q(11, 10), Q(1001, 1000)]:
        lam = mu * mu
        for v in [Q(1, 3), Q(-5, 7)]:
            ok &= (v / mu) * mu == v and lam == mu * mu
    return ok


@theorem
def the_lagrange_triangle_force_identity():
    """Bodies at (1,0,0), (0,1,0), (0,0,1) minus the centroid (equal masses 1, so the centroid is the
    centre of mass). All three squared gaps equal 2, and for each body the sum of the vectors to the
    other two equals -3 times its position. So its acceleration is -3 q / a^3, central."""
    c = [Q(1, 3)] * 3
    P = [[Q(1), Q(0), Q(0)], [Q(0), Q(1), Q(0)], [Q(0), Q(0), Q(1)]]
    q = [[p[i] - c[i] for i in range(3)] for p in P]

    def sub(u, v):
        return [u[i] - v[i] for i in range(3)]

    def n2(u):
        return sum(x * x for x in u)

    ok = all(n2(sub(q[i], q[j])) == 2 for i in range(3) for j in range(3) if i != j)
    for i in range(3):
        s = [Q(0)] * 3
        for j in range(3):
            if j != i:
                r = sub(q[j], q[i])
                s = [s[k] + r[k] for k in range(3)]
        ok &= s == [-3 * x for x in q[i]]
    return ok


@theorem
def circumradius_and_side_agree_with_the_kepler_reduction():
    """For that triangle the circumradius squared is 2/3 and the side squared is 2, so side^2 = 3
    |q|^2 for every body: gap = sqrt(3) |q_0|, as used for the Kepler reduction in section 5."""
    q0 = [Q(2, 3), Q(-1, 3), Q(-1, 3)]
    return sum(x * x for x in q0) == Q(2, 3) and 3 * Q(2, 3) == 2


# --- Hand parts, as named sorries ---


@theorem
def the_flow_scales_with_the_start():
    """Phi_t(s_lam x) = s_lam Phi_(lam^(-3/2) t)(x), where s_lam (q, v) = (lam q, lam^(-1/2) v)."""
    return sorry(
        "chain rule on y(t) = lam q(lam^(-3/2) t) with the homogeneity checked above, plus "
        "uniqueness of solutions for the collision-free field. Shown by hand in section 2 of the "
        ".md file, not by program"
    )


@theorem
def kepler_orbits_exist_and_are_periodic_for_each_eccentricity():
    """For mu > 0 and 0 <= e < 1 the planar Kepler problem has a periodic ellipse with pericentre
    A (1 - e) and apocentre A (1 + e), and the orbit passes every phase."""
    return sorry("textbook two-body problem, used by name, not read in repo form")


@theorem
def a_finite_touch_with_a_nonzero_slope_crosses_d():
    """If the gap along the orbit touches d at a finite time t*, and its derivative along a direction v
    in the start space is not zero at t*, then there are starts arbitrarily near with gap < d."""
    return sorry(
        "C^1 dependence of the finite-time flow, gap is smooth off collision, then the sign of "
        "f(eps) = gap(Phi_t*(x + eps v)) - d. Section 4 of the .md file; textbook, not program"
    )
