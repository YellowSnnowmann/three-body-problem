"""Leaf c4-t3-s1-l4-herman-on-the-standard-strata: which standard invariant Q-varieties meet X,
and what is known about Herman's question (for the floored bounded set) on each.

JOINS BY READING (no program checks them; the .md lists them with their sources):
  J1. Continuation: a solution with all gaps bounded below on [0, T) extends past T; two bodies
      cannot swap order on a line without a collision. Textbook ODE. Named sorry.
  J2. "Hit". The repo's hit distance is a positive rational. A collision makes some gap tend to
      0, so it is a hit for every positive hit distance. Read, not re-derived.
  J3. Homographic solutions: a start with positions a central configuration and velocities
      lambda q + mu J q stays homographic (Wintner, Moeckel). Recalled, NOT read. Named sorry.
  J4. Poincare recurrence: a compact forward-invariant set with interior, in a volume-preserving
      flow, lies in the non-wandering set (c2-m1-c1 of this repo, read). Named sorry.
  J5. Herman's question and its status: read in part (section 7 of ICM 1998 as returned by a
      search tool). "Open" below means: the sources I saw call it wide open. Named sorries.
  J6. The Kepler problem (central stratum, homographic stratum): textbook. Not re-derived.
Sources: see the .md. Floats: none. Every number is a Fraction; no state here needs a square root.
"""

from fractions import Fraction as Q
import random

from chemlean import *

G = Q(1)

# ------------------------------------------------------------------ exact accelerations


def sqrt_exact(r2):
    from math import isqrt

    n, d = r2.numerator, r2.denominator
    p, q = isqrt(n), isqrt(d)
    assert p * p == n and q * q == d, "distance not rational"
    return Q(p, q)


def accel(x, m):
    out = []
    for i in range(3):
        ai = [Q(0)] * len(x[0])
        for j in range(3):
            if i == j:
                continue
            d = [x[j][t] - x[i][t] for t in range(len(x[0]))]
            r = sqrt_exact(sum(t * t for t in d))
            for t in range(len(d)):
                ai[t] += G * m[j] * d[t] / r**3
        out.append(ai)
    return out


# ------------------------------------------------------------------ 1. collinear


@theorem
def collinear_outer_gap_is_strictly_concave():
    """Order x1 < x2 < x3 on a line, a = x2 - x1, b = x3 - x2, c = a + b. Then
    c'' = -G m2 (1/a^2 + 1/b^2) - G (m1 + m3) / c^2, so c'' <= -G (m1 + m3) / c^2.
    Also a'' = -G (m1+m2)/a^2 + G m3 (1/b^2 - 1/c^2) and b'' symmetrically. Checked at 300
    random exact states and masses. The general identity is by hand (md, Theorem 1)."""
    rng = random.Random(7)
    for _ in range(300):
        m = [Q(rng.randint(1, 9), rng.randint(1, 5)) for _ in range(3)]
        a, b = Q(rng.randint(1, 30), rng.randint(1, 6)), Q(rng.randint(1, 30), rng.randint(1, 6))
        c = a + b
        x1 = [Q(0)]
        x2 = [a]
        x3 = [c]
        # 1D accelerations
        a1 = G * m[1] / a**2 + G * m[2] / c**2
        a2 = -G * m[0] / a**2 + G * m[2] / b**2
        a3 = -G * m[1] / b**2 - G * m[0] / c**2
        # cross-check against the 3D routine on a line with rational distances
        acc = accel([x1 + [Q(0), Q(0)], x2 + [Q(0), Q(0)], x3 + [Q(0), Q(0)]], m)
        if not (acc[0][0] == a1 and acc[1][0] == a2 and acc[2][0] == a3):
            return False
        app = a2 - a1
        bpp = a3 - a2
        cpp = a3 - a1
        if app != -G * (m[0] + m[1]) / a**2 + G * m[2] * (1 / b**2 - 1 / c**2):
            return False
        if bpp != -G * (m[1] + m[2]) / b**2 + G * m[0] * (1 / a**2 - 1 / c**2):
            return False
        if cpp != app + bpp:
            return False
        if cpp != -G * m[1] * (1 / a**2 + 1 / b**2) - G * (m[0] + m[2]) / c**2:
            return False
        if not cpp <= -G * (m[0] + m[2]) / c**2:
            return False
    return True


@theorem
def collinear_energy_forces_one_gap_to_stay_small():
    """Arithmetic of Theorem 1 step 3. If E < 0 and c > 2 m1 m3 G / |E| and both gaps exceed
    K = 2 G (m1 m2 + m2 m3) / |E|, the potential energy is above E, which is impossible
    (T >= 0, U = E - T <= E). Checked at exact values."""
    rng = random.Random(11)
    for _ in range(200):
        m = [Q(rng.randint(1, 9), rng.randint(1, 4)) for _ in range(3)]
        E = -Q(rng.randint(1, 50), rng.randint(1, 7))
        K = 2 * G * (m[0] * m[1] + m[1] * m[2]) / (-E)
        cmin = 2 * m[0] * m[2] * G / (-E)
        a = K + Q(rng.randint(1, 9), 3)
        b = K + Q(rng.randint(1, 9), 3)
        c = a + b
        if c <= cmin:
            continue
        U = -G * (m[0] * m[1] / a + m[1] * m[2] / b + m[0] * m[2] / c)
        if not U > E:
            return False
    return True


# ------------------------------------------------------------------ 2. mirror isosceles


@theorem
def mirror_isosceles_pair_gap_is_strictly_concave():
    """Bodies i, j mirror images in a plane or line through k, equal masses m, third mass mk.
    The separation rho of the pair obeys rho'' = -2 G m / rho^2 - G mk rho / s^3, s = |q_i - q_k|.
    Exact check at three states (planar mirror, planar mirror with other masses, spatial with the
    mirror plane z = 0 for the pair-axis family)."""
    cases = [
        # planar (ii): i, j mirror in the y axis, k at the origin; rho = 6, s = 5
        ([(Q(3), Q(4)), (Q(-3), Q(4)), (Q(0), Q(0))], [Q(1), Q(1), Q(2)], 0),
        ([(Q(3), Q(4)), (Q(-3), Q(4)), (Q(0), Q(0))], [Q(3), Q(3), Q(1)], 0),
        # pair-axis (iv): pair on the z axis, k in the plane z = 0; rho = 8, s = 5
        ([(Q(3, 2), Q(0), Q(4)), (Q(3, 2), Q(0), Q(-4)), (Q(-3, 2), Q(0), Q(0))], [Q(1), Q(1), Q(2)], 2),
    ]
    for x, m, ax in cases:
        a = accel(x, m)
        rho = abs(x[0][ax] - x[1][ax])
        s = sqrt_exact(sum((x[0][t] - x[2][t]) ** 2 for t in range(len(x[0]))))
        if len(x[0]) == 3 and ax == 2:
            s = sqrt_exact(sum((x[0][t] - x[2][t]) ** 2 for t in range(3)))
        rel = abs(a[0][ax] - a[1][ax])
        want = 2 * G * m[0] / rho**2 + G * m[2] * rho / s**3
        # the relative acceleration points inward, so |.| is the inward amount
        sign = -1 if (x[0][ax] - x[1][ax]) * (a[0][ax] - a[1][ax]) < 0 else 1
        if sign != -1 or rel != want:
            # for case 3, s is the distance from body i to body k
            return False
    return True


# ------------------------------------------------------------------ 3. spatial isosceles, (iii)

# Masses (1, 1, 1), G = 1, pair on the half-turn-symmetric Sitnikov-type family, k on the axis.
# Reduced Hamiltonian at fixed axial momentum l (md section 5):
#   H = p_r^2/m + l^2/(m r^2) + p_z^2/(2 mu_z) - m^2/r - 2 m mk / sqrt(r^2/4 + z^2),
# with r the pair separation, z the height of k above the pair midpoint.
M, MK = Q(1), Q(1)


def U_axis(l2, r):
    """The effective potential at z = 0, masses 1, 1, 1."""
    return l2 / r**2 - (M**2 + 4 * M * MK) / r


@theorem
def the_circular_symmetric_euler_start_is_a_rational_point_of_X():
    """x* : q_i = (5,0,0), q_j = (-5,0,0), q_k = 0, v_i = (0,1/2,0), v_j = (0,-1/2,0), v_k = 0,
    masses (1,1,1). Centre of mass and momentum zero. Gaps 10, 5, 5. The acceleration of i is
    -1/20 e_x, equal to v^2 / r = (1/4)/5, so the three bodies turn rigidly. Energy -1/4, axial
    momentum l = (m/2) r^2 phi' = 5. It lies in the planar, the central, the Sitnikov-type and the
    Euler-homographic strata."""
    q = [(Q(5), Q(0), Q(0)), (Q(-5), Q(0), Q(0)), (Q(0), Q(0), Q(0))]
    v = [(Q(0), Q(1, 2), Q(0)), (Q(0), Q(-1, 2), Q(0)), (Q(0), Q(0), Q(0))]
    m = [Q(1)] * 3
    ok = all(sum(m[i] * q[i][t] for i in range(3)) == 0 for t in range(3))
    ok &= all(sum(m[i] * v[i][t] for i in range(3)) == 0 for t in range(3))
    a = accel(q, m)
    ok &= a[0] == [Q(-1, 20), Q(0), Q(0)] and a[1] == [Q(1, 20), Q(0), Q(0)]
    ok &= a[2] == [Q(0), Q(0), Q(0)]
    ok &= Q(1, 4) / 5 == Q(1, 20)
    T = sum(m[i] * sum(c * c for c in v[i]) / 2 for i in range(3))
    # gaps 10, 5, 5: U = -(1/10 + 1/5 + 1/5)
    U = -(Q(1, 10) + Q(1, 5) + Q(1, 5))
    ok &= T + U == Q(-1, 4)
    ok &= M * Q(10) ** 2 * Q(1, 10) / 2 == 5  # l = (m/2) r^2 phi', phi' = 1/10
    return ok


@theorem
def the_reduced_equilibrium_is_a_strict_minimum_in_both_directions():
    """At l = 5, r0 = 10: U'(r0) = 0, U''(r0) = 1/200 > 0, U_zz = 16 m mk / r0^3 = 2/125 > 0,
    mixed derivative 0 by evenness in z, and U(r0) = -1/4 = the energy of x*. Exact.
    General masses: U'' = m (m + 4 mk) / r0^3 and U_zz = 16 m mk / r0^3, both positive (md)."""
    r0, l2 = Q(10), Q(25)
    c = M**2 + 4 * M * MK
    d1 = -2 * l2 / r0**3 + c / r0**2
    d2 = 6 * l2 / r0**4 - 2 * c / r0**3
    uzz = 16 * M * MK / r0**3
    return (
        d1 == 0
        and d2 == Q(1, 200)
        and d2 == M * (M + 4 * MK) / r0**3
        and uzz == Q(2, 125)
        and U_axis(l2, r0) == Q(-1, 4)
        and r0 == 2 * l2 / (M**2 * (M + 4 * MK))
    )


E_BAND = Q(-199, 800)  # energy slightly above the minimum -1/4


@theorem
def an_open_energy_band_of_the_sitnikov_stratum_is_bounded_with_a_gap_floor():
    """Masses (1,1,1). Take E = -199/800 and any axial momentum with l^2 in (24, 251/10).
    Every point of the stratum with these values has r > l^2/5 >= 24/5, r <= 4000/199 < 21 and
    s = |q_i - q_k| <= 10, and s >= r/2. So all gaps stay in [12/5, 21] for all time, whatever
    the other coordinates. The bounds are by hand (md Theorem 4); here the constants.
    Also checks that E exceeds the minimum energy -25/(4 l^2) for every l^2 in the range,
    so the band is not empty, and that l^2 = 25 (the point x*) is inside the range."""
    ok = Q(24) < Q(25) < Q(251, 10)
    for l2 in [Q(24), Q(241, 10), Q(25), Q(251, 10)]:
        ok &= E_BAND > Q(-25, 4) / l2  # E > E_min(l) = -25/(4 l^2)
        # step 1: U(r, z) <= E < 0 and U >= U(r, 0) = l2/r^2 - 5/r, so l2/r^2 < 5/r: r > l2/5
        ok &= l2 / 5 >= Q(24, 5)
    ok &= Q(25, 4) / Q(251, 10) < -E_BAND * 1 + 1  # arithmetic sanity
    ok &= E_BAND > Q(-25, 4) / Q(251, 10)  # the range stops where the band closes
    ok &= E_BAND < Q(-25, 4) / Q(25126, 1000)  # l^2 = 25.126 is already past the end
    # step 2: 5/r >= l2/r^2 - E >= -E, so r <= 5/(-E) = 4000/199
    ok &= 5 / (-E_BAND) == Q(4000, 199) and Q(4000, 199) < 21
    # step 3: U <= E gives 2/s >= l2/r^2 - 1/r - E >= -1/(4 l2) - E, minimum at l2 <= 251/10
    worst = -Q(1, 4) / Q(24) - E_BAND
    ok &= worst == Q(572, 2400) and worst > Q(1, 5) and 2 / worst < 10
    # floor of all gaps: r > 24/5 and s >= r/2 > 12/5
    ok &= Q(24, 5) / 2 == Q(12, 5)
    return ok


# ------------------------------------------------------------------ 4. homographic Lagrange start


@theorem
def a_rational_lagrange_homographic_start_exists_in_space():
    """Masses (1,1,1). Positions (1,0,0), (0,1,0), (0,0,1): an equilateral triangle with all
    squared sides 2, rational coordinates. Centroid (1/3,1/3,1/3). Put q' = q - centroid. The
    pull on each body is -3 q' / (2 sqrt 2), the same factor for all three (a central
    configuration). Velocities v = mu' (1,1,1) x q' with mu' = 1/10 are rational and are the
    rotation about the normal (mu = sqrt 3 mu'). Kinetic energy 3/100, potential -3/sqrt 2,
    and 3/100 < 3/sqrt 2 exactly because (3/100)^2 < 9/2. So E < 0, and the start is rational."""
    q = [(Q(1), Q(0), Q(0)), (Q(0), Q(1), Q(0)), (Q(0), Q(0), Q(1))]
    c = tuple(sum(p[t] for p in q) / 3 for t in range(3))
    qp = [tuple(p[t] - c[t] for t in range(3)) for p in q]
    sq = lambda u, w: sum((u[t] - w[t]) ** 2 for t in range(3))  # noqa: E731
    ok = sq(q[0], q[1]) == sq(q[1], q[2]) == sq(q[0], q[2]) == 2
    for i in range(3):
        pull = tuple(sum(q[j][t] - q[i][t] for j in range(3) if j != i) for t in range(3))
        ok &= pull == tuple(-3 * qp[i][t] for t in range(3))
    n = (Q(1), Q(1), Q(1))

    def cross(u, w):
        return (u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0])

    mu = Q(1, 10)
    v = [tuple(mu * x for x in cross(n, p)) for p in qp]
    T = sum(sum(x * x for x in vi) for vi in v) / 2
    ok &= T == Q(3, 100)
    ok &= T**2 < Q(9, 2)
    ok &= all(sum(v[i][t] for i in range(3)) == 0 for t in range(3))
    return ok


@theorem
def the_central_stratum_has_a_pure_kepler_potential():
    """q_i = r, q_j = -r, q_k = 0. The gaps are 2|r|, |r|, |r|, so the potential is
    -G (m_i m_j / 2 + m_k (m_i + m_j)) / |r|, a multiple of 1/|r|. Masses (1,1,1): coefficient
    1/2 + 2 = 5/2 > 0. Exact."""
    coeff = Q(1, 2) * M * M + MK * (M + M)
    return coeff == Q(5, 2) and coeff > 0


# ------------------------------------------------------------------ named hand parts


@theorem
def solutions_extend_while_the_gaps_stay_bounded_below():
    """J1."""
    return sorry("textbook ODE continuation; ordering on a line is preserved without collisions")


@theorem
def a_collision_is_a_hit_for_every_positive_hit_distance():
    """J2."""
    return sorry("reading of the repo's hit convention; a gap tending to 0 passes every d > 0")


@theorem
def a_start_with_central_configuration_data_stays_homographic():
    """J3. Wintner, Moeckel. Needed for the homographic row of the table."""
    return sorry("homographic invariance, recalled and NOT read")


@theorem
def a_compact_forward_invariant_set_with_interior_is_nonwandering():
    """J4. Read in c2-m1-c1 of this repo. Used to turn 'open set of floored orbits' into
    'the non-wandering set has interior' on a stratum."""
    return sorry("Poincare recurrence on the stratum level; proved in c2-m1-c1, not re-run here")


@theorem
def herman_for_the_planar_three_body_level_is_open():
    """The planar version of Herman's question is not Herman's own question. Open."""
    return sorry("OPEN: Q_fl(planar). No theorem found. Herman's question is for N-body in space")


@theorem
def herman_for_the_spatial_three_body_level_is_open():
    """Herman 1998, 7.3. Wide open (Clarke-Fejoz-Guardia 2024, snippet)."""
    return sorry("OPEN: Herman's question. The sources I saw call it wide open")


@theorem
def no_other_invariant_q_variety_is_a_standard_stratum():
    """The list of standard strata is the fixed spaces of c2-m1-c2 plus the homographic
    varieties. That no other Q-variety carries floored bounded orbits is not claimed."""
    return sorry("completeness of the list of invariant Q-varieties: not claimed, not known")


# Prints:
#
#     stratum | dof | meets X | Q_fl status
#
@main
def show():
    rows = [
        ("spatial level", "4", "yes", "OPEN (Herman 7.3)"),
        ("planar level", "3", "yes", "OPEN (not Herman's own question)"),
        ("collinear, fixed line", "2", "NO (Theorem 1)", "true, vacuous"),
        ("planar mirror isosceles (ii)", "2", "NO (Theorem 2)", "true, vacuous"),
        ("pair-axis isosceles (iv)", "2", "NO (Theorem 2)", "true, vacuous"),
        ("Sitnikov-type isosceles (iii)", "2", "yes (x*, Theorem 4)", "FALSE (Theorem 4)"),
        ("central, planar or spatial", "1", "yes (x*)", "FALSE (Kepler)"),
        ("homographic Lagrange/Euler", "1", "yes (rational Lagrange start)", "FALSE (Kepler)"),
    ]
    print("stratum | reduced dof | meets X | Q_fl status")
    for r in rows:
        print(" | ".join(r))
