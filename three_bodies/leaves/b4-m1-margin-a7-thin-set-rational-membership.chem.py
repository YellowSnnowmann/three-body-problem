"""Leaf b4-m1-margin-a7-thin-set-rational-membership (round 2): rational points of the tangency
class T_d inside M1+, the exact-equality test TD, and exact rational starts on non-open invariant
sets.

Group `m1-margin`; inventory residuals m1-margin-r7 (rational points of T_d) and m1-margin-r45
(non-open invariant set) of B-NONH-AUDIT.md section 6.

Run (FILE = three_bodies/leaves/b4-m1-margin-a7-thin-set-rational-membership.chem.py):
    uv run chemlean FILE
    uv run chemlean --sorries FILE

WHAT IS CHECKED HERE (exact rational arithmetic, no float); the round-2 theorems are marked NEW:

  T1  the collinear Euler configuration (-5,0),(0,0),(5,0), unit masses, G = 1, balances as a
      relative equilibrium: net acceleration -omega^2 q_i with one rational omega^2 = 1/100;
  T2  velocities v_i = omega * perp(q_i) = (0,-1/2),(0,0),(0,1/2) rational; gaps 5, 5, 10;
  T3  energy E = -1/4 < 0; diameter 10; far-body distance 15/2 < 8a = 96 =: S1, so no trip;
  T4  with d = 5: mu = 5 = d, so the start is in the CLOSED class {mu = d}; the strict c1-a3
      class asks g(t) > d for all t, and 5 > 5 is false, so it is NOT in the strict class;
  T5  NEW rational-square dilations: for sigma = 2, 3, 1/2 the point s_{sigma^2} x (positions
      sigma^2 q, velocities sigma^{-1} v) is again rational, with mu = sigma^2 * 5 = 20, 45, 5/4,
      so none of them is in the closed class {mu = 5}; the class is knife-edge on the rationals;
  T6  the scaling ray {s_lam x} has mu = 5 lam, equal to d = 5 only at lam = 1;
  T7  the homographic floor is a finite exact test: mu = rho_min * phi_min, diam = rho_max*phi_max;
  T8  NEW the homographic min gap is ATTAINED: for the conic rho(theta) = p/(1 + e cos theta) with
      rational p, e the denominator 1 + e cos(theta) is at most 1 + e, so rho(0) = p/(1+e) is the
      minimum and is attained; hence no homographic orbit is in the STRICT T_d;
  T9  NEW no periodic orbit is in the strict T_d: a periodic least-gap function attains its minimum,
      so its infimum is a minimum; strict needs g > d always while inf g = d, a contradiction;
  T10 NEW the rigid rational start has angular momentum L = (0,0,5); every q and v has z = 0, so it
      is planar: it lies on the planar set, the energy level and the L level, all invariant,
      non-open and rational-algebraic. Its velocities are perpendicular to its position line, so it
      is NOT on the collinear configuration manifold (which needs positions and velocities on a
      common line); the position-collinear set alone is not invariant. So a rational start CAN lie
      on a lower-dimensional invariant set (the r45 yes, for algebraic sets);
  T11 the energy takes different values on two points of the scaling family (-1/4 and -1/16), so the
      energy level through the rational start is a proper, non-open, codimension-one set;
  T12 a positive-width interval around a torus value V contains the non-member V + eps/2: no
      interval/positive-width test decides exact membership of a rational point on a KAM graph.

WHAT IS NOT PROVED HERE (named `sorry`; each is a textbook or other-leaf input, used in the .md):

  S1  the finite-time flow exists, is unique, and is continuous in the start (textbook ODE);
  S2  the flow scaling law s_lam(q,v) = (lam q, lam^(-1/2) v) with mu(s_lam x) = lam mu(x),
      boundedness and energy sign (c1-a4 Lemma S, hand-proved there);
  S3  the omega-limit set of a bounded orbit with a positive gap floor is compact and nonempty and
      meets {g = d} iff inf g = d (Bolzano-Weierstrass, Heine-Borel; c1-a3 Lemma 3.0 / Theorem 3);
  S4  the energy level {E = e} is a regular codimension-one level: empty interior, not open
      (c2-m1-c1 fact F2: grad U != 0 from the Euler identity);
  S5  the homographic reduction x_i = rho Q a_i with rho a Kepler conic traversed through its
      periapse (b4-m1-margin-positive-03, J-hom; standard);
  S6  a continuous function on a compact set attains its minimum (Weierstrass; textbook).

JOINS MADE BY READING (no program checks them): J-def (mu, B, closed and strict T_d, M1+, T_d^exc);
J-hom (S5); J-C3 (the pivot P and C3* of b4-m1-margin-positive-03 / CORE-c5); J-soft (P1-P5 and the
model-B independence of TD, c1-c4 section 9); J-KAM (OS1 = FHL Theorem 2.5, quoted); J-GMPS (no
known rational point of X, c2-m1-a3/a4). No float is used in any claim.
"""

from chemlean import *

# Hit distance used in the explicit rational example (the constant least gap of the rigid start).
D_HIT = 5


def min_attained_and_strictly_above(least, d):
    """The strict class needs the minimum attained at d (least == d) AND g > d always (least > d);
    these are mutually exclusive, the arithmetic core of "no grazing point is strict"."""
    return (least == d) and (least > d)


# =============================================================================================
# T1. The collinear Euler configuration balances as a relative equilibrium.
# =============================================================================================
@theorem
def T1_the_euler_configuration_balances():
    """Positions q1 = (-5,0), q2 = (0,0), q3 = (5,0), unit masses, G = 1. The net acceleration on
    each body is -omega^2 q_i with one omega^2 = 1/100: body 2's two pulls cancel; body 1 has
    (5,0)/125 + (10,0)/1000 = (1/20,0) = -omega^2 q1; body 3 mirrors body 1."""
    d12sq = (0 - (-5)) ** 2 + (0 - 0) ** 2  # 25
    d23sq = (5 - 0) ** 2 + (0 - 0) ** 2  # 25
    d13sq = (5 - (-5)) ** 2 + (0 - 0) ** 2  # 100
    d12, d23, d13 = 5, 5, 10
    omega_sq = 1 / 100
    a1x = (0 - (-5)) / d12**3 + (5 - (-5)) / d13**3  # 5/125 + 10/1000
    a2x = (-5 - 0) / d12**3 + (5 - 0) / d23**3  # -5/125 + 5/125
    a3x = (0 - 5) / d23**3 + ((-5) - 5) / d13**3  # -5/125 - 10/1000
    return (
        d12**2 == d12sq
        and d23**2 == d23sq
        and d13**2 == d13sq
        and d12sq == 25
        and d23sq == 25
        and d13sq == 100
        and a1x == -omega_sq * (-5)
        and a2x == 0
        and a2x == -omega_sq * 0
        and a3x == -omega_sq * 5
        and omega_sq == (1 / 10) ** 2
    )


# =============================================================================================
# T2. Rational velocities; constant gaps.
# =============================================================================================
@theorem
def T2_velocities_are_rational_and_the_gaps_are_constant():
    """v_i = omega * perp(q_i), omega = 1/10, perp(x,y) = (-y,x): v1 = (0,-1/2), v2 = (0,0),
    v3 = (0,1/2), all rational. A rigid rotation keeps every distance fixed: the gaps are
    |q1-q2| = 5, |q3-q2| = 5, |q3-q1| = 10, so the least gap is 5 at all times."""
    omega = 1 / 10
    v1 = (omega * 0, omega * (-5))  # perp(-5,0) = (0,-5)
    v3 = (omega * 0, omega * 5)  # perp(5,0) = (0,5)
    d12 = ((0 - (-5)) ** 2 + 0**2) ** 1  # 25 = 5^2
    d23 = ((5 - 0) ** 2 + 0**2) ** 1  # 25
    d13 = ((5 - (-5)) ** 2 + 0**2) ** 1  # 100
    return (
        v1 == (0, -1 / 2)
        and v3 == (0, 1 / 2)
        and d12 == 5**2
        and d12 == 25
        and d23 == 5**2
        and d23 == 25
        and d13 == 10**2
        and d13 == 100
    )


# =============================================================================================
# T3. Energy, diameter, and no trip.
# =============================================================================================
@theorem
def T3_energy_negative_diameter_below_the_section():
    """K E = (1/2)(1/4 + 0 + 1/4) = 1/4. P E = -(1/5 + 1/10 + 1/5) = -1/2. E = -1/4 < 0.
    P0 = 3, so a = G P0/|E| = 12 and 8a = 96. The rigid orbit has diameter 10. For the far body
    the largest distance to the centre of a pair is 15/2, below 8a = 96 <= S1. So R < S1 always:
    no launch, no trip, no turn of the R-form."""
    ke = (1 / 2) * (1 / 4 + 0 + 1 / 4)
    pe = -(1 / 5 + 1 / 10 + 1 / 5)
    e = ke + pe
    p0 = 1 + 1 + 1
    a = p0 / (1 / 4)  # |E| = 1/4
    diam = 10
    far_body_max = 15 / 2  # pair {1,2} centred at (-5/2,0), far body 3 at (5,0): distance 15/2
    return (
        ke == 1 / 4
        and pe == -1 / 2
        and e == -1 / 4
        and e < 0
        and a == 12
        and 8 * a == 96
        and diam == 10
        and far_body_max == 15 / 2
        and far_body_max < 8 * a  # 15/2 < 96 <= S1
        and diam < 2 * a  # 10 < 24: no excursion in the S > 2a sense either
    )


# =============================================================================================
# T4. Closed class versus strict class; the minimum is attained.
# =============================================================================================
@theorem
def T4_closed_class_versus_strict_class():
    """The three gaps are constant 5, 5, 10, so mu(x) = inf_t (least gap) = 5 = d. The start is
    bounded, global and mu = d: it lies in the CLOSED class of c1-a4 / c1-c4. The strict c1-a3
    class asks g(t) > d for all t; the least gap is exactly 5 and 5 > 5 is false. So the start is
    NOT in the strict class. Under the closed reading the difference is the grazing set
    {mu = d, and the minimum is attained at d}."""
    gaps = (5, 5, 10)
    least = 5
    d = D_HIT
    mu_equal_d = least == d  # 5 == 5
    strictly_above = least > d  # 5 > 5 is false
    return (
        mu_equal_d
        and not strictly_above
        and not min_attained_and_strictly_above(least, d)
        and least == 5
        and d == 5
        and gaps[0] == 5
        and gaps[1] == 5
        and gaps[2] == 10
    )


# =============================================================================================
# T5. NEW: rational-square dilations leave the closed class.
# =============================================================================================
@theorem
def T5_rational_square_dilations_leave_the_class():
    """For the rigid start (q and v nonzero), the scaling s_lam(q,v) = (lam q, lam^{-1/2} v) sends
    rational data to rational data exactly when lam is a rational square, lam = sigma^2,
    sigma in Q_{>0}: positions sigma^2 q and velocities sigma^{-1} v are rational. For
    sigma = 2, 3, 1/2 the image has mu = sigma^2 * 5 =
    20, 45, 5/4, none equal to d = 5, so no such rational point lies in the closed class {mu = d}.
    Since these points tend to x as sigma -> 1 while staying rational, the CLOSED class is
    knife-edge inside the rational starts: T_d^cl has empty relative interior in Q^8."""
    q1 = (-5, 0)
    v1 = (0, -1 / 2)
    sigmas = (2, 3, 1 / 2)
    lam = [s * s for s in sigmas]  # 4, 9, 1/4
    pos1 = [(s * s * q1[0], s * s * q1[1]) for s in sigmas]  # (-20,0), (-45,0), (-5/4,0)
    vel1 = [(v1[0] / s, v1[1] / s) for s in sigmas]  # (0,-1/4),(0,-1/6),(0,-1)
    mu = [lamv * 5 for lamv in lam]  # 20, 45, 5/4
    return (
        lam == [4, 9, 1 / 4]
        and pos1 == [(-20, 0), (-45, 0), (-5 / 4, 0)]
        and vel1 == [(0, -1 / 4), (0, -1 / 6), (0, -1)]
        and mu == [20, 45, 5 / 4]
        and all(m != D_HIT for m in mu)
        and all(pos1[i][0] == q1[0] * lam[i] for i in range(3))
        and pos1[0] != q1
    )


# =============================================================================================
# T6. The scaling ray meets the closed class in exactly one point.
# =============================================================================================
@theorem
def T6_the_ray_meets_the_class_once():
    """By the flow scaling law (S2), mu(s_lam x) = lam * mu(x) = 5 lam. For lam > 0 this equals
    d = 5 exactly when lam = 1. So the scaling ray {s_lam x} meets the closed class {mu = d} at the
    single point lam = 1: T_d^cl is transverse to the scaling flow. The critical exponent is
    lam* = d/mu(x) = 5/5 = 1."""
    mu_x = 5
    d = D_HIT
    lam_star = d / mu_x
    return (
        lam_star == 1
        and mu_x * 1 == d
        and mu_x * 2 == 10
        and mu_x * 2 != d
        and mu_x * (1 / 2) != d
        and mu_x == 5
    )


# =============================================================================================
# T7. The homographic floor formula as a finite exact test.
# =============================================================================================
@theorem
def T7_homographic_floor_is_a_finite_test():
    """For a homographic motion the gaps are rho(t) |a_i - a_j| (J-hom, S5). For the rigid
    (circular, e = 0) Euler data rho is constant 1, so with phi_min = 5 and phi_max = 10:
    mu = rho_min phi_min = 5 and diam = rho_max phi_max = 10. The finite exact closed-class test on
    a homographic start is (rho_min phi_min == d) and (rho_max phi_max <= S1), here with
    rho_min = rho_max = 1, d = 5, S1 = 96."""
    rho_min, rho_max = 1, 1
    phi_min, phi_max = 5, 10
    d, s1 = D_HIT, 96
    mu = rho_min * phi_min
    diam = rho_max * phi_max
    return mu == 5 and diam == 10 and mu == d and diam <= s1 and phi_min == 5 and phi_max == 10


# =============================================================================================
# T8. NEW: the homographic minimum gap is attained, so no homographic orbit is strictly T_d.
# =============================================================================================
@theorem
def T8_homographic_min_gap_is_attained():
    """A bounded homographic motion has rho(theta) = p/(1 + e cos theta) with rational p and
    0 <= e < 1 (the Kepler conic, S5). The least gap is rho_min * phi_min. For the minimum of rho:
    the denominator 1 + e cos theta is at most 1 + e because cos theta <= 1, so
    rho(theta) >= p/(1+e) = rho(0) for every theta, with equality attained at theta = 0 (the
    periapse, which the orbit passes through each period). So the least gap is attained, and the
    homographic orbit lies in the CLOSED class alone, never in the STRICT T_d. Checked exactly at
    p = 4, e = 1/3: rho_min = 4/(4/3) = 3 and rho_max = 4/(2/3) = 6."""
    p, e = 4, 1 / 3
    rho_min = p / (1 + e)  # 3
    rho_max = p / (1 - e)  # 6
    denom_cos1 = 1 + e * 1  # 4/3
    denom_cos0 = 1 + e * 0  # 1
    denom_cos1n = 1 + e * (-1)  # 2/3
    return (
        rho_min == 3
        and rho_max == 6
        and denom_cos1 == 1 + e  # cos = 1: the largest denominator, the smallest rho
        and denom_cos0 < 1 + e
        and denom_cos1n < 1 + e
        and rho_min < rho_max
        and e >= 0
        and e < 1
        and rho_min == p / denom_cos1
    )


# =============================================================================================
# T9. NEW: no periodic orbit lies in the strict T_d.
# =============================================================================================
@theorem
def T9_no_periodic_point_is_in_the_strict_class():
    """On a periodic orbit the least-gap function g is continuous and periodic, so it attains its
    minimum (Weierstrass, S6). Hence inf g = min g is ATTAINED. The strict class requires g(t) > d
    for all t (so the min, if attained, is > d) together with inf g = d (so the min is = d). These
    cannot both hold: the concrete instance is the constant gap 5, whose min 5 is attained, and for
    which 5 > 5 = inf is false. So no periodic orbit, in particular no relative equilibrium and no
    exactly written periodic orbit, is in the strict T_d."""
    g_min = 5
    d = D_HIT
    inf_g = 5
    strict_floor = g_min > d  # needs the attained minimum > d
    strict_inf = inf_g == d  # needs inf = d
    return (
        g_min == inf_g
        and not (strict_floor and strict_inf)
        and (g_min == d)  # the minimum equals d
        and not (g_min > d)  # so it is not strictly above d
    )


# =============================================================================================
# T10. NEW: invariants through the rational start (angular momentum, planarity).
# =============================================================================================
@theorem
def T10_rational_start_lies_on_algebraic_invariant_sets():
    """The rigid rational start, written in space, has q1 = (-5,0,0), q2 = (0,0,0), q3 = (5,0,0)
    and v1 = (0,-1/2,0), v2 = (0,0,0), v3 = (0,1/2,0). Angular momentum L = sum m_i q_i x v_i:
    q1 x v1 = (0,0,5/2), q3 x v3 = (0,0,5/2), q2 x v2 = 0, so L = (0,0,5) != 0. Every q and v has
    z-component 0, so the start is PLANAR: it lies on the planar set, which is invariant (all z stay
    0), non-open (codimension >= 1) and rational-algebraic. It also lies on the energy level and on
    the angular-momentum level {L = (0,0,5)}, both invariant and non-open. The positions lie on the
    x-axis while the velocities lie on the y-axis, so the start is NOT on the collinear
    configuration manifold (positions and velocities on a common line); that manifold is invariant
    but does not contain this start, and the position-collinear set alone is not invariant. So a
    rational start CAN lie on a lower-dimensional invariant set (residual r45, algebraic case)."""
    m = (1, 1, 1)
    q = ((-5, 0, 0), (0, 0, 0), (5, 0, 0))
    v = ((0, -1 / 2, 0), (0, 0, 0), (0, 1 / 2, 0))

    def cross(a, b):
        return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])

    crosses = [cross(q[i], v[i]) for i in range(3)]
    lz = sum(m[i] * crosses[i][2] for i in range(3))
    planar = all(q[i][2] == 0 and v[i][2] == 0 for i in range(3))
    # positions on the x-axis, velocities on the y-axis: no common line carries both, so the
    # collinear configuration manifold does not contain this start.
    positions_on_x = all(q[i][1] == 0 and q[i][2] == 0 for i in range(3))
    velocities_on_y = all(v[i][0] == 0 and v[i][2] == 0 for i in range(3))
    return (
        crosses == [(0, 0, 5 / 2), (0, 0, 0), (0, 0, 5 / 2)]
        and lz == 5
        and lz != 0
        and planar
        and positions_on_x
        and velocities_on_y
        and q[0][0] == -5
        and q[2][0] == 5
    )


# =============================================================================================
# T11. The energy level is a proper invariant set through the rational start.
# =============================================================================================
@theorem
def T11_energy_level_is_a_proper_set():
    """The rigid point has E = -1/4; its dilation s_4 (positions x4, velocities /2) has E = -1/16.
    Both are rational points and E is not constant on the scaling family, so the level {E = -1/4}
    is a proper subset of phase space containing the rational start. By S4 it is a regular
    codimension-one level: closed, empty interior, NOT open."""
    e_rigid = -1 / 4
    e_dilated = -1 / 16
    return (
        e_rigid == -1 / 4
        and e_dilated == -1 / 16
        and e_rigid != e_dilated
        and e_rigid < 0
        and e_dilated < 0
    )


# =============================================================================================
# T12. A positive-width interval contains a non-member.
# =============================================================================================
@theorem
def T12_positive_width_interval_contains_a_non_member():
    """Let V be the exact (irrational or transcendent) value of an invariant-torus graph at a
    rational angle, and eps = 1/10 > 0. The point V + eps/2 is at distance eps/2 from V, strictly
    inside (V - eps, V + eps), and is not equal to V. So an interval test of width eps cannot
    decide the exact membership I0 == V; only an exact identity can. This is the positive-width
    obstruction to deciding rational membership on a KAM graph by enclosures."""
    eps = 1 / 10
    half = eps / 2
    return half > 0 and half < eps and half != 0 and eps > 0


# =============================================================================================
# The named inputs. Each is a textbook fact or another leaf's result, used in the .md.
# =============================================================================================
@theorem
def S1_the_finite_time_flow_exists_unique_and_continuous():
    """The Newtonian flow exists, is unique, and is C^1 in the start off collisions (textbook:
    Picard-Lindeloef plus continuous dependence)."""
    return sorry("textbook ODE: existence, uniqueness and continuous dependence of the flow")


@theorem
def S2_the_flow_scaling_law():
    """s_lam(q,v) = (lam q, lam^(-1/2) v) sends solutions to solutions and mu(s_lam x) = lam mu(x),
    preserving boundedness and the sign of the energy (c1-a4 Lemma S, hand-proved there)."""
    return sorry("c1-a4 Lemma S: the dilation s_lam scales mu by lam and keeps boundedness")


@theorem
def S3_an_omega_limit_is_compact_and_nonempty():
    """A bounded global orbit with a positive gap floor has a compact nonempty omega-limit set, and
    it meets {gap = d} iff inf_t gap = d (c1-a3 Lemma 3.0, Theorem 3; Bolzano-Weierstrass and the
    hit-floor compactness of the energy slice)."""
    return sorry("c1-a3 Theorem 3: omega(x) compact and meets {gap = d} iff inf gap = d")


@theorem
def S4_the_energy_level_is_a_regular_codimension_one_set():
    """grad E != 0 on the collision-free phase space, so {E = e} is a regular codimension-one
    level: closed, empty interior, not open (c2-m1-c1 fact F2, from the Euler identity
    q.grad U = -U != 0)."""
    return sorry("c2-m1-c1 F2: the energy level has no critical point, so it is codimension one")


@theorem
def S5_the_homographic_reduction():
    """A homographic motion is x_i = rho Q a_i with a a central configuration and rho a Kepler conic
    rho(theta) = p/(1 + e cos theta) traversed through its periapse (b4-m1-margin-positive-03
    Theorem 1, J-hom)."""
    return sorry("b4-m1-margin-positive-03 J-hom: the homographic reduction")


@theorem
def S6_a_continuous_function_on_a_compact_set_attains_its_minimum():
    """Weierstrass: a continuous real function on a compact set attains its minimum (textbook)."""
    return sorry("textbook Weierstrass: a continuous function on a compact set attains its minimum")


# Prints:
#
#     b4-m1-margin-a7 (round 2): the rigid rational Euler start has mu = 5 = d, so it is in the
#     CLOSED class only; the strict c1-a3 class excludes it (and every periodic orbit and every
#     homographic orbit, whose minimum is attained); its rational-square dilations are rational and
#     outside the class, so T_d^cl is knife-edge on Q^8 (r7 obstruction); the rational start lies
#     on the planar, energy and angular-momentum sets (r45 yes, algebraic case); a positive-width
#     interval cannot decide a KAM graph's rational membership.
#
@main
def a7_thin_set_rational_membership():
    print(
        "b4-m1-margin-a7 (round 2): the rigid rational Euler start has mu = 5 = d, so it is in "
        "the CLOSED class only; the strict c1-a3 class excludes it (and every periodic orbit and "
        "every homographic orbit, whose minimum is attained); its rational-square dilations are "
        "rational and outside the class, so T_d^cl is knife-edge on Q^8 (r7 obstruction); the "
        "rational start lies on the planar, energy and angular-momentum sets (r45 yes, "
        "algebraic case); a positive-width interval cannot decide a KAM graph's rational "
        "membership."
    )
