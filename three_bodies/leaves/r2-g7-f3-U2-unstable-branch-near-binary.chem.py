from chemlean import *

# Lemma r2-g7-f3-U2-unstable-branch-near-binary.  See the .md of the same name.
#
# What this file checks: the algebra under the collinear E = 0 proof (blown-up variables).
#   - v' = w^2/2 from the three equations and the energy relation (v is a Lyapunov function);
#   - the Jensen step  m2/a + m3/b >= (m2+m3)/R,  R = (m2 a + m3 b)/(m2+m3)  (so U_b < U_*);
#   - the saddle test for  lam^2 + (v/2) lam - k = 0  when k > 0;
#   - the equal-mass numbers U_b < U_* in exact squares.
# What it does not check (named sorries): convexity of U on a chamber, the planar L = 0 extension,
#   the stable manifold facts for planar orbits, regularity of the pair energy at collision.
#
# Joins by reading, not checked here:
#   J1. The blow-up equations of the .md (Section 2) were derived by hand in the .md.
#   J2. U is convex on a collinear chamber (sum of 1/(positive linear form)); Hess U >= 0.
#   J3. McGehee, Marchal-Saari: not read.

v = unknown("v", above=0)
w = unknown("w")
Ut = unknown("Ut")  # the shape potential U~(theta) at the current point


@theorem
def speed_is_monotone():
    """With U~ = v^2/2 + w^2/2, the equation v' = v^2/2 + w^2 - U~ gives v' = w^2/2 >= 0."""
    with given(Ut == v**2 / 2 + w**2 / 2):
        vprime = v**2 / 2 + w**2 - Ut
        return show(vprime == w**2 / 2, using=[])


m2 = unknown("m2", above=0)
m3 = unknown("m3", above=0)
a = unknown("a", above=0)
b = unknown("b", above=0)


@theorem
def jensen_two_terms():
    """(m2/a + m3/b)(m2 a + m3 b) - (m2+m3)^2 = m2 m3 (a-b)^2/(a b) >= 0."""
    gap = (m2 / a + m3 / b) * (m2 * a + m3 * b) - (m2 + m3) ** 2
    return show(gap == m2 * m3 * (a - b) ** 2 / (a * b), using=[]) and show(
        m2 * m3 * (a - b) ** 2 / (a * b) >= 0, using=[]
    )


p = unknown("p", above=0)  # v*/2
k = unknown("k", above=0)  # U~''(theta*)


@theorem
def euler_point_is_a_saddle_in_the_shape_plane():
    """lam^2 + p lam - k = 0, p,k > 0: discriminant p^2+4k > 0 and product of roots -k < 0."""
    return show(p**2 + 4 * k > 0, using=[]) and show(-k < 0, using=[])


@theorem
def equal_mass_end_value_below_euler_value():
    """Masses 1,1,1.  Euler (-1,0,1): U~ = (5/2) sqrt 2.  Pair 23 collision: U~_b = 2 sqrt(2/3).
    Squares: 25/2 and 8/3."""
    ustar2 = exact("5/2") ** 2 * 2
    ub2 = exact("4") * exact("2/3")
    return ustar2 == exact("25/2") and ub2 == exact("8/3") and ub2 < ustar2


@theorem
def convexity_of_U_on_a_chamber_gives_U2_positive():
    """OPEN as a program step. U~'' = Hess U(g',g') + U > 0 on the whole arc."""
    return sorry(
        "hand proof in the .md Section 3: each term 1/(positive linear form) is convex, and"
        " grad U . gamma = -U by homogeneity of degree -1. Not encoded."
    )


@theorem
def planar_L0_extension():
    """OPEN. Planar L = 0 orbits not in W^s_E leave along the unstable branch (needs index of the
    Euler point on the shape sphere and the lambda lemma)."""
    return sorry(
        "named in the .md Section 8 as P1, P2. Not needed for the no-open-clearance corollary,"
        " which uses only collinear collision orbits and continuity of the flow."
    )


@theorem
def pair_energy_limit_at_binary_collision():
    """OPEN as a program step. h23(t) tends to (U~_b - v_c^2/2)/r_c at collision."""
    return sorry(
        "hand proof in the .md Section 6: Jacobi decomposition and w sin(alpha) -> 0."
    )


@main
def show_it():
    print("algebra checked; convexity, planar extension, pair-energy limit are sorries")
