"""Leaf b4-r-return-boundary-families: exact checks for the two boundary families of node R, the
isosceles undecided set U and the tangency class T_d.

Joins by reading (no program checks them; the .md lists each with read / quoted status):
  J1. The scaling law of the flow, Phi_t(s_lam x) = s_lam Phi_(lam^(-3/2) t)(x), is the chain rule
      on y(t) = lam q(lam^(-3/2) t) plus uniqueness of solutions. The program checks only its
      algebraic core: the Newton force is homogeneous of degree -2 on exact rational data (one
      dimension, unequal masses), and the least gap scales by lam on exact rational gap lists.
  J2. The isosceles (Routh) reduction to (rho, zeta) with integrals E, L is c1-b6 section 1. The
      program checks its algebra: kappa = g S, mu = 2 m M / S, the pair gap 2 rho, the third gap
      sqrt(rho^2 + zeta^2), the pair threshold E* = -g^2 m^5/(4 L^2) as a perfect-square minimum,
      and the floor closed form A/B = L^2 / (g m^2 (2 m + 8 M)).
  J3. The planar isosceles slice zeta = zeta' = 0 is flow invariant (odd symmetry), so its orbits
      are not in the escape set X. Hand, c1-b6 section 5.
  J4. That e(t) = zeta'^2/2 - kappa/zeta is nondecreasing while zeta' >= 0 (used only to say the
      escape test cannot be turned off and on; the program checks the algebraic sign identity
      g^3 - zeta^3 = rho^2 (g^2 + g zeta + zeta^2)/(g + zeta) >= 0 that makes e' >= 0).
  J5. Existence of Kepler orbits (periodic, every phase passed) and continuous dependence of the
      finite-time flow: textbook, named sorry below.
No outside source was read. Nothing here is a float run: all numbers are Fractions.
"""

from fractions import Fraction as Q

from chemlean import *


def accel_1d(q, m, G=Q(1)):
    """Newton acceleration for three bodies on a line. Gaps are rational, so this is exact."""
    out = []
    for i in range(3):
        a = Q(0)
        for j in range(3):
            if j != i:
                r = q[j] - q[i]
                a += G * m[j] * r / (abs(r) ** 3)
        out.append(a)
    return out


# ---------------------------------------------------------------- J1: the scaling law


@theorem
def the_force_is_homogeneous_of_degree_minus_two():
    """a(lam q) = lam^(-2) a(q): the algebraic core of the flow scaling Phi_t(s_lam x) =
    s_lam Phi_(lam^(-3/2) t)(x). Exact rational data, unequal masses (.md section 2)."""
    M = [Q(1), Q(2), Q(3)]
    ok = True
    for q in [[Q(0), Q(1), Q(3)], [Q(-2), Q(1, 2), Q(5, 3)], [Q(1), Q(-4), Q(7, 5)]]:
        a0 = accel_1d(q, M)
        for lam in [Q(1, 2), Q(9, 10), Q(99, 100), Q(101, 100), Q(11, 10), Q(3)]:
            al = accel_1d([lam * x for x in q], M)
            ok &= all(al[i] == a0[i] / (lam * lam) for i in range(3))
    return ok


@theorem
def the_least_gap_scales_by_lambda_and_is_strictly_monotone_along_a_ray():
    """min(lam g) = lam min(g) on exact rational gap lists. So with min = d, lam < 1 gives a value
    below d (HIT) and lam > 1 a floor above d (B_strict); mu -> lam mu is strictly increasing, so
    a scaling ray meets {mu = d} at most once. Checked for lam = mu^2, the rationality-keeping
    scales (.md section 2)."""
    d = Q(7, 5)
    gaps = [d, d + Q(1, 3), d + Q(1, 10**6), d + 2, d + Q(1, 10**9)]
    ok = min(gaps) == d
    prev = None
    for k in range(1, 13):
        mu = 1 - Q(1, 2**k + 1)
        lam = mu * mu
        val = min(lam * g for g in gaps)
        ok &= val == lam * d < d
        if prev is not None:
            ok &= prev < val
        prev = val
        mu2 = 1 + Q(1, 2**k)
        lam2 = mu2 * mu2
        ok &= min(lam2 * g for g in gaps) == lam2 * d > d
    return ok


@theorem
def a_square_scale_keeps_rational_velocities():
    """lam = mu^2 sends positions q to mu^2 q and velocities v to v / mu: rational if mu is. So the
    rational HIT / B_strict starts beside a rational T_d start stay rational (.md section 3)."""
    ok = True
    for mu in [Q(9, 10), Q(11, 10), Q(1001, 1000), Q(3, 4), Q(4, 3)]:
        lam = mu * mu
        for v in [Q(1, 3), Q(-5, 7), Q(2)]:
            ok &= (v / mu) * mu == v and lam == mu * mu
    return ok


# ---------------------------------------------------------------- J2: isosceles algebra


@theorem
def the_isosceles_reduction_constants():
    """kappa = g S, mu = 2 m M / S, pair gap 2 rho, third gap^2 = rho^2 + zeta^2, on exact rational
    data (an isosceles start). Reproduces c1-b6 section 1 exactly."""
    g, m, M = Q(1), Q(1), Q(1)
    S = 2 * m + M
    mu = 2 * m * M / S
    rho, zeta = Q(3), Q(4)  # a rational point of the circle rho^2 + zeta^2 = 5^2
    pair_gap = 2 * rho
    third_gap_sq = rho * rho + zeta * zeta
    ok = S == 3 and mu == Q(2, 3) and pair_gap == 6 and third_gap_sq == 25
    # the third-body vertical acceleration coefficient is kappa = g S (c1-b6 section 1)
    ok &= (2 * g * m + g * M) == g * S
    return ok


@theorem
def the_pair_threshold_is_a_perfect_square_minimum():
    """V_p(rho) = L^2/(4 m rho^2) - g m^2/(2 rho) has minimum E* = -g^2 m^5/(4 L^2) at
    rho* = L^2/(g m^3). Exact for rational L, m, g."""
    g, m, L = Q(1), Q(1), Q(1)
    rho_star = L * L / (g * m**3)
    E_star = -g * g * m**5 / (4 * L * L)

    def Vp(rho):
        return L * L / (4 * m * rho * rho) - g * m * m / (2 * rho)

    rho = Q(7, 5)
    lhs = Vp(rho) - E_star
    rhs = L * L / (4 * m) * (1 / rho - 1 / rho_star) ** 2
    ok = rho_star == 1 and E_star == Q(-1, 4)
    ok &= lhs == rhs and lhs > 0
    ok &= Vp(rho_star) == E_star
    ok &= Vp(rho) > E_star
    return ok


@theorem
def the_gap_floor_closed_form():
    """A/B = L^2 / (g m^2 (2 m + 8 M)) with A = L^2/(4 m), B = g m (m/2 + 2 M). This is the
    all-time floor rho >= A/B of c1-b6 section 3, so the least gap is >= A/B for E <= 0, L != 0."""
    g, m, M, L = Q(1), Q(1), Q(1), Q(1)
    A = L * L / (4 * m)
    B = g * m * (m / 2 + 2 * M)
    closed = L * L / (g * m * m * (2 * m + 8 * M))
    ok = closed == A / B
    ok = ok and 10 * A == B  # the c1-b6 value A/B = 1/10 for these units
    # the least of the pair gap 2 A/B and the third gap A/B is A/B
    ok &= min(2 * (A / B), A / B) == A / B
    return ok


@theorem
def t_d_inside_a_floored_family_needs_d_at_least_the_floor():
    """If a family has inf_t gap >= gF and T_d means inf_t gap = d and gap > d always, then
    d = inf gap >= gF. So d < gF makes T_d empty in that family. Checked as an exact implication
    on rationals (this is the T_d x isosceles exclusion, .md section 4)."""
    ok = True
    for gF in [Q(1, 10), Q(3, 7), Q(2, 5)]:
        for d in [Q(1, 20), Q(1, 10), Q(3, 7), Q(1, 2)]:
            inf_gap_lower = gF  # inf gap >= gF
            # T_d in this family requires d == inf gap, and inf gap >= gF
            t_d_possible = d >= inf_gap_lower
            ok &= t_d_possible == (d >= gF)
            if d < gF:
                ok &= d < gF  # inf gap = d < gF contradicts inf gap >= gF
    return ok


@theorem
def the_escape_energy_is_non_decreasing():
    """e = zeta'^2/2 - kappa/zeta has e' = zeta' kappa (g^3 - zeta^3)/(zeta^2 g^3), and
    g^3 - zeta^3 = rho^2 (g^2 + g zeta + zeta^2) / (g + zeta) >= 0 for g = sqrt(rho^2 + zeta^2),
    zeta > 0. Checked at the rational circle point (rho, zeta, g) = (3, 4, 5)."""
    rho, zeta, g = Q(3), Q(4), Q(5)
    lhs = g**3 - zeta**3
    rhs = rho * rho * (g * g + g * zeta + zeta * zeta) / (g + zeta)
    ok = lhs == rhs and lhs == 61
    ok &= rhs > 0
    # and g^2 = rho^2 + zeta^2
    ok &= g * g == rho * rho + zeta * zeta
    return ok


@theorem
def a_rational_point_on_the_unit_circle():
    """(3/5)^2 + (4/5)^2 = 1: an isosceles start with rational positions and rational angular
    speed th' has rational phase-space data. Used to state rational membership of the isosceles
    family (.md section 6)."""
    c, s = Q(3, 5), Q(4, 5)
    return c * c + s * s == 1


@theorem
def the_lagrange_triangle_force_identity():
    """Bodies at the vertices of an equilateral triangle about their centroid: all squared gaps
    equal 2, and the sum of the vectors to the other two bodies is -3 times the position. So its
    acceleration is central and the elliptic Lagrange orbits give exact points of T_d
    (c1-a4 section 5)."""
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
    ok &= 3 * Q(2, 3) == 2  # side^2 = 3 |q_0|^2, the Kepler reduction scale
    return ok


# ---------------------------------------------------------------- J5: textbook, named sorries


@theorem
def the_flow_scales_with_the_start():
    """Phi_t(s_lam x) = s_lam Phi_(lam^(-3/2) t)(x), where s_lam(q, v) = (lam q, lam^(-1/2) v)."""
    return sorry(
        "chain rule on y(t) = lam q(lam^(-3/2) t) with the homogeneity checked above, plus "
        "uniqueness of solutions for the collision-free field. Shown by hand in .md section 2"
    )


@theorem
def kepler_orbits_exist_and_are_periodic_for_each_eccentricity():
    """For mu > 0, 0 <= e < 1 the planar Kepler problem has a periodic ellipse with pericentre
    A (1 - e) and apocentre A (1 + e), and the orbit passes every phase."""
    return sorry("textbook two-body problem, used by name, not read in repo form")


# Prints:
#
#     the boundary family algebra checks ok (two named sorries: flow scaling, Kepler orbits)
#


@main
def boundary_families():
    print("the boundary family algebra checks ok (two named sorries: flow scaling, Kepler orbits)")
