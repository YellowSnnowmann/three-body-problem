"""Exact checks for b4-s2-tail-spin-floor-all-time (group s2-tail, node S2 / T).

The all-time spin floor of the nearest pair on an infinite compact tail.  See the .md for the
whole argument; this program checks the exact arithmetic the .md uses.

What is NEW here, over the earlier pass of the same leaf:
  * the MIRROR-SUBMANIFOLD SPIN IDENTITY (Theorem M): on the flow-invariant reflection
    submanifold that swaps two equal-mass bodies, the mirrored pair's spin is identically 0
    and the total angular momentum is 0.  This kills the LITERAL nearest-pair spin floor at
    every "tall" state of that submanifold, with an exact rational witness.
  * the THRESHOLD AUDIT for the explicit C5 start x0: it lies in the open complement
    |L| <= Hc of the one proved regime (sibling b4-m1-margin-c7), exactly.

Joins made by reading (no program checks them; listed in the .md):
  J1. Lagrange identity |q x u|^2 + (q.u)^2 = r^2 |u|^2, so ell^2 <= r^2 |u|^2.  Grid-checked in
      Part 0; the identity for all data is by hand.
  J2. Jacobi split of the pair energy and of the kinetic energy (standard).  Hand, in the .md.
  J3. Jacobi split of the total angular momentum L = mu_in s + mu_out h (hand; the sibling
      b4-r-return-spin-floor-nb states it, checked there at exact data).
  J4. Reflection equivariance of the three-body vector field under a mass-preserving relabelling
      (hand; textbook).  It makes the mirror submanifold of Theorem M flow-invariant.
  J5. Liouville / region-type / class-K inputs: read from m0-tail-spin-floor, K5, C4 (named
      `sorry`s where used in the .md).
  J6. Painleve (a three-body singularity is a collision).  Textbook, not read.

No float is used.  Every number checked here is an exact rational.  G = 1.
"""

from fractions import Fraction as Q
from itertools import product

from chemlean import *


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


# ----------------------------------------------------------------------------------
# Part 0.  Lagrange's identity holds on a grid (the algebraic input of Part 1).
# ----------------------------------------------------------------------------------
@theorem
def lagrange_identity_holds_on_a_rational_grid():
    """|q|^2 |v|^2 = (q.v)^2 + (q x v)^2 for planar rational q, v.  Hand join J1."""
    pts = [(Q(a, 3), Q(b, 5)) for a in range(-4, 5) for b in range(-4, 5)]
    for q in pts:
        for v in pts:
            lhs = (q[0] ** 2 + q[1] ** 2) * (v[0] ** 2 + v[1] ** 2)
            dot = q[0] * v[0] + q[1] * v[1]
            if lhs != dot**2 + cross(q, v) ** 2:
                return False
    return True


# ----------------------------------------------------------------------------------
# Part 1.  The sound direction: a spin floor floors the gap (proved, explicit constants).
# ----------------------------------------------------------------------------------
r = unknown("r", "m", above=0)  # pair gap g_P
kappa = unknown("kappa", "m^3 s^-2", above=0)  # m_i + m_j (pair, G = 1; the .md definition)
u2 = unknown("u2", "m^2 s^-2", above=0)  # |u|^2, the pair relative speed squared
ell2 = unknown("ell2", "m^4 s^-2", above=0)  # |ell_P|^2 = (q x u)^2 (the pair's specific spin)
C = unknown("C", "m^3 s^-2", above=0)  # cap constant: |u|^2 <= C/r
sigma2 = unknown("sigma2", "m^4 s^-2", above=0)  # the spin floor squared
sig_g = unknown("sig_g", "m", above=0)  # a small gap bound (d)


@theorem
def cap_and_lagrange_give_the_gap_floor():
    """|u|^2 <= C/r and ell^2 <= r^2 |u|^2 give ell^2 <= C r, i.e. r >= ell^2/C."""
    with given(u2 <= C / r, ell2 <= r**2 * u2):
        step = r * (C / r - u2) >= 0
        return show(ell2 <= C * r, using=[step])


@theorem
def a_spin_floor_floors_the_gap():
    """ell^2 >= sigma^2 and ell^2 <= C r give r >= sigma^2 / C  (the gap floor, gap side)."""
    with given(ell2 >= sigma2, ell2 <= C * r):
        step = C * r - ell2 >= 0
        return show(r >= sigma2 / C, using=[step])


@theorem
def the_converse_is_unavailable_by_algebra():
    """A small gap bounds the spin ABOVE (ell^2 <= 2 kappa r, r <= d gives ell^2 <= 2 kappa d).

    This is the ONLY direction the pair algebra gives (J1).  'gap floor => spin floor' is not
    an algebraic fact; it is dynamical, and it is false at the level of states (Part 3)."""
    with given(ell2 <= 2 * kappa * r, r <= sig_g):
        step = 2 * kappa * (sig_g - r) >= 0
        return show(ell2 <= 2 * kappa * sig_g, using=[step])


@theorem
def the_kept_pair_floor_needs_the_hysteresis_factor():
    """If the kept pair satisfies g_P <= h gmin and g_P >= sigma^2/C, then gmin >= sigma^2/(C h).
    Checked on a grid of exact rationals."""
    C = Q(5, 7)
    sig2 = Q(9, 10)
    for num in range(1, 40):
        hh = Q(num, 10)
        for rn in range(1, 40):
            rp = Q(rn, 10)
            if rp >= sig2 / C:
                gp = rp / hh
                if not (gp >= sig2 / (C * hh)):
                    return False
    return True


# ----------------------------------------------------------------------------------
# Part 2.  The mirror submanifold: sigma-invariant data kills the pair spin and L.
# ----------------------------------------------------------------------------------
@theorem
def the_mirror_submanifold_kills_the_pair_spin():
    """Theorem M, first half.  sigma = reflection in the y axis, swapping the equal-mass bodies
    2 and 3 and fixing body 1.  sigma-invariant data:
        x_1 = (0,y_1), v_1 = (0,r_1);  x_2 = (h,y_2), v_2 = (p,q);  x_3 = (-h,y_2), v_3 = (-p,q).
    Then q_23 = x_2 - x_3 = (2h,0) and u_23 = v_2 - v_3 = (2p,0), both along the mirror normal,
    so q_23 x u_23 = 0 identically.  Proved symbolically and on a grid."""
    h, p = unknown("h"), unknown("p")
    symbolic = show(cross((2 * h, 0), (2 * p, 0)) == 0)
    grid = True
    for hh, pp in product([Q(a, 2) for a in range(-3, 4)], repeat=2):
        if cross((2 * hh, 0), (2 * pp, 0)) != 0:
            grid = False
    return symbolic and grid


@theorem
def the_mirror_submanifold_has_zero_total_angular_momentum():
    """Theorem M, second half.  On the sigma-invariant submanifold with m_2 = m_3 = m and the
    centre of mass at rest, the total angular momentum is identically 0:
        L = m_1 (x_1 x v_1) + m (x_2 x v_2) + m (x_3 x v_3)
          = m (h q - y_2 p) + m (-h q + y_2 p) = 0."""
    m, m1, h, y2, y1, p, q, r1 = (unknown(n) for n in ("m", "m1", "h", "y2", "y1", "p", "q", "r1"))
    x1 = (0, y1)
    v1 = (0, r1)
    x2 = (h, y2)
    v2 = (p, q)
    x3 = (-h, y2)
    v3 = (-p, q)
    L = m1 * cross(x1, v1) + m * cross(x2, v2) + m * cross(x3, v3)
    return show(L == 0)


@theorem
def the_mirror_symmetry_is_kept_by_the_flow_relation():
    """Join J4 (the pointwise form).  sigma = reflection in the y axis, m_2 = m_3 = m, body 1 on
    the mirror line.  The force on body 3 equals sigma of the force on body 2 exactly when the
    two distances from body 1 agree, r_12 = r_13 (the only non-polynomial inputs are the squared
    distances); sigma-symmetry forces that, and sigma(x_2 - x_3) = -(x_2 - x_3),
    sigma(x_2 - x_1) = x_3 - x_1.  Checked as the equality of the squared distances on a grid."""
    ok = True
    for hh in range(1, 6):
        for yy in range(-5, 6):
            x1g = (Q(0), Q(1))
            x2g = (Q(hh), Q(yy))
            x3g = (Q(-hh), Q(yy))
            d12 = (x2g[0] - x1g[0]) ** 2 + (x2g[1] - x1g[1]) ** 2
            d13 = (x3g[0] - x1g[0]) ** 2 + (x3g[1] - x1g[1]) ** 2
            d23 = (x2g[0] - x3g[0]) ** 2 + (x2g[1] - x3g[1]) ** 2
            if d12 != d13 or d23 != (2 * hh) ** 2:
                ok = False
    return ok


# ----------------------------------------------------------------------------------
# Part 3.  An exact rational mirror state whose nearest pair has spin 0.
# ----------------------------------------------------------------------------------
@theorem
def an_exact_rational_mirror_state_with_the_nearest_pair_spin_zero():
    """Theorem M, consequence.  Masses (1,1,1), centre of mass and momentum 0:
        x_1 = (0,-8), x_2 = (5,4), x_3 = (-5,4);  v_1 = (0,0), v_2 = (1/4,0), v_3 = (-1/4,0).
    Then x_3 = sigma(x_2), v_3 = sigma(v_2) (mirror in the y axis), the distances are
    r_12 = r_13 = 13, r_23 = 10, so the NEAREST pair is {2,3} and it is "tall"
    (|y_2 - y_1| = 12 > sqrt(3) * 5); the mirror pair {2,3} has q_23 = (10,0),
    u_23 = (1/2, 0), so ell_23 = 0 exactly; T = 1/16, U = 33/130, E = -199/1040 < 0.
    The whole orbit through this state keeps ell_23 = 0 (invariance of the submanifold)."""
    x1 = (Q(0), Q(-8))
    x2 = (Q(5), Q(4))
    x3 = (Q(-5), Q(4))
    v1 = (Q(0), Q(0))
    v2 = (Q(1, 4), Q(0))
    v3 = (Q(-1, 4), Q(0))
    cm = ((x1[0] + x2[0] + x3[0]) / 3, (x1[1] + x2[1] + x3[1]) / 3)
    momentum = (v1[0] + v2[0] + v3[0], v1[1] + v2[1] + v3[1])
    r12 = Q(13)  # |x1 - x2| = sqrt(25+144) = 13
    r13 = Q(13)
    r23 = Q(10)
    tin = Q(1, 2) * (v1[0] ** 2 + v1[1] ** 2 + v2[0] ** 2 + v2[1] ** 2 + v3[0] ** 2 + v3[1] ** 2)
    pot = Q(1) / r12 + Q(1) / r13 + Q(1) / r23
    q23 = (x2[0] - x3[0], x2[1] - x3[1])
    u23 = (v2[0] - v3[0], v2[1] - v3[1])
    return (
        cm == (Q(0), Q(0))
        and momentum == (Q(0), Q(0))
        and tin == Q(1, 16)
        and pot == Q(33, 130)
        and tin - pot == Q(-199, 1040)
        and cross(q23, u23) == 0
        and (Q(5) - Q(0)) ** 2 + (Q(4) - Q(-8)) ** 2 == r12**2  # r12^2 = 169
        and (Q(-5) - Q(0)) ** 2 + (Q(4) - Q(-8)) ** 2 == r13**2  # r13^2 = 169
        and (Q(5) - Q(-5)) ** 2 + (Q(4) - Q(4)) ** 2 == r23**2  # r23^2 = 100
        and (x2[0] == -x3[0] and x2[1] == x3[1] and v2[0] == -v3[0] and v2[1] == v3[1])
    )


# ----------------------------------------------------------------------------------
# Part 4.  The explicit C5 start x0 lies in the open complement of the proved regime.
# ----------------------------------------------------------------------------------
@theorem
def the_explicit_C5_start_lies_in_the_open_complement_of_the_proved_regime():
    """The one proved regime (sibling b4-m1-margin-c7, Theorem 2) is |L| > Hc with
    Hc = S1 sqrt(2 mu_out mu_s / d).  For the explicit C5 start x0 (masses (1, 1/2, 1/10),
    d = 1/2, S1 = 30, L0 = 382637/483840) it is checked exactly that |L0|^2 < Hc^2, i.e. the
    start lies in the OPEN complement, where the floor is not proved.  Pair {1,2} (outer 3):
    mu_out = m_3(m_1+m_2)/M = 3/32, mu_s = 13/20."""
    ang0 = Q(382637, 483840)  # L0, the C5 start's total angular momentum
    d = Q(1, 2)
    s1 = 30  # S1, the tail bound
    mu_out = Q(3, 32)
    mu_s = Q(13, 20)
    hc2 = 2 * s1 * s1 * mu_out * mu_s / d  # Hc^2 = 2 S1^2 mu_out mu_s / d
    return ang0 * ang0 < hc2


# ----------------------------------------------------------------------------------
# Part 5.  The tidal torque on the pair takes BOTH signs (no monotone spin function).
# ----------------------------------------------------------------------------------
@theorem
def the_tidal_torque_on_the_pair_takes_both_signs():
    """d(ell_P)/dt = q x rel_tid, rel_tid = m3[(x3-x1)/r13^3 - (x3-x2)/r23^3].  Two exact
    rational configurations (mirror images in the pair's bisector) give torques of opposite sign:
    A: x1=(-5,0), x2=(9,0), x3=(0,12)  => torque < 0;
    B: x1=(-9,0), x2=(5,0), x3=(0,12)  => torque > 0;   A + B = 0."""
    qx = Q(-14)
    relty_A = 12 * (Q(1, 2197) - Q(1, 3375))
    torque_A = qx * relty_A
    relty_B = 12 * (Q(1, 3375) - Q(1, 2197))
    torque_B = qx * relty_B
    return torque_A < 0 and torque_B > 0 and torque_A + torque_B == 0


@theorem
def a_collinear_configuration_has_zero_torque():
    """When the three bodies are collinear the tidal torque is 0 (q || rel_tid)."""
    q = (Q(-2), Q(0))
    rel_tid = (Q(3, 7), Q(0))
    return cross(q, rel_tid) == 0


# ----------------------------------------------------------------------------------
# Part 6.  Finite models of the invariant-region impossibility lemmas (read, not proved here).
# ----------------------------------------------------------------------------------
@theorem
def region_type_invariance_forces_equality():
    """Finite model of m0 Theorem B.  If f is injective and f(J) is contained in J, then f(J)=J."""
    f = {0: 2, 1: 3, 2: 0, 3: 1}
    items = [0, 1, 2, 3]
    injective = len(set(f.values())) == 4
    ok = True
    for mask in range(16):
        J = {items[i] for i in range(4) if (mask >> i) & 1}
        image = {f[x] for x in J}
        if image.issubset(J) and image != J:
            ok = False
    return injective and ok


@theorem
def no_strictly_decreasing_certificate_on_a_recurrent_set():
    """Finite model of m0 Corollary B'.  A non-increasing B along an injective cycle is constant."""
    n = 6
    f = {i: (i + 1) % n for i in range(n)}
    ok = True
    for vals in product(range(3), repeat=n):
        B = dict(enumerate(vals))
        if all(B[f[i]] <= B[i] for i in range(n)) and any(B[f[i]] < B[i] for i in range(n)):
            ok = False
    return ok


@theorem
def a_volume_keeping_map_cannot_shrink_a_set_strictly_inside_itself():
    """Finite model of K5 Proposition N (a robust enclosure never accepts in the returning case)."""
    f = {0: 1, 1: 2, 2: 3, 3: 0}
    items = [0, 1, 2, 3]
    ok = True
    for mask in range(16):
        J = {items[i] for i in range(4) if (mask >> i) & 1}
        image = {f[x] for x in J}
        if image <= J and image != J:
            ok = False
    return ok


# ----------------------------------------------------------------------------------
# Part 7.  The open steps, named (the hard core).
# ----------------------------------------------------------------------------------
@theorem
def the_all_time_spin_floor_for_a_rational_start():
    """For a rational start y with E < 0, no hit, no final departure and R <= S1, the nearest
    pair has |ell_P(t)| >= sigma_0 > 0 for all t.  NOTE THE DIRECTION: the proved implication is
    the converse, floor => NB(d, S1) (Corollary 3); the assignment's word "equivalently" is
    wrong in the direction NB => floor, which is the dynamical statement at issue and is false
    at mirror states (Theorem M).

    THIS IS THE OPEN CORE (T of CORE-c5-s2tail).  For a non-symmetric start with L != 0 it is
    the same object as spin_floor_for_all_time of r2-g3, the_open_core of m0-tail-spin-floor,
    and the all-time floor of b4-r-return-spin-floor-nb.  The LITERAL statement (no L != 0) is
    false over the reals and at mirror states (Theorem M); the rational non-symmetric form is
    not proved and not refuted here."""
    return sorry(
        "the all-time spin floor of the nearest pair on the compact tail for a non-symmetric "
        "rational start; the c5/M1 hard core (T), not proved (the converse floor => NB is "
        "Corollary 3)"
    )


@theorem
def statement_P_rational_floored_starts_are_homographic():
    """P: for fixed data, R(d, S1) cap Q^8 is contained in the homographic set H.

    By C4 (under C3*), P is equivalent to: class K (semialgebraic) certificates of S2(b) exist
    for every rational start of its fate.  Open."""
    return sorry("Statement P of CORE-c5-s2tail: undecided (C4 Theorems 1, 2 under C3*)")


@theorem
def a_rational_point_on_an_anchored_invariant_torus():
    """A non-semialgebraic (analytic) certificate: an a-posteriori-validated invariant torus
    passing EXACTLY through the given rational point y.  Needs a 3-DOF a-posteriori KAM theorem
    with checked constants and an exact anchor.  Reversibility is blocked for a non-collinear
    start with pairwise-distinct masses (b4-s2-tail-b4-analytic-rational-anchored-tori, Theorem A).
    Open."""
    return sorry(
        "a true invariant torus through the prescribed rational point; the anchor, open; "
        "reversibility is blocked for non-collinear starts"
    )


@theorem
def statement_R_a_rational_bounded_orbit_with_liminf_gmin_zero():
    """Refutation candidate for the RATIONAL form: an exact rational start with E < 0, bounded,
    collisionless, and liminf gmin = 0.  This is Statement R / N2; by r2-g3 Corollary 3 such an
    orbit has |ell_P(t_n)| -> 0, so it refutes the rational spin floor.  Undecided."""
    return sorry(
        "Statement R / N2: a rational bounded collision-free orbit with liminf gmin = 0; "
        "undecided (a Diophantine condition on a limit frequency)"
    )


@theorem
def zhao_and_fejoz_give_real_orbits_with_liminf_gmin_zero():
    """Refutation of the REAL form only: Zhao (CPAM 2015, spatial, Theorem 1.1) and Fejoz
    (JDE 2002, planar, Theorem 3.5) give positive-measure sets of bounded collisionless orbits
    with liminf gmin = 0 on each negative level.  Read by the sibling
    b4-s2-tail-over-reals-refutation / -algebraic-fejoz-zhao-meyer; quoted here, not re-read."""
    return sorry(
        "Zhao Theorem 1.1 and Fejoz Theorem 3.5 (quoted): positive-measure bounded collisionless "
        "orbits with liminf gmin = 0 over the reals"
    )


# Prints:
#
#     b4-s2-tail-spin-floor-all-time checked
#
@main
def show_it():
    print("b4-s2-tail-spin-floor-all-time checked")
