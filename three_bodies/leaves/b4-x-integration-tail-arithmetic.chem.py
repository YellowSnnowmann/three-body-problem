"""Leaf b4-x-integration-tail-arithmetic: the arithmetic alternative for bounded tails.

Group x-integration. Covers the inventory residuals x-integration-r35 (S2 tail), x-integration-r36
(Q_II) and x-integration-r57 (T_d). Serves Statement P of CORE-c5 / c5-s2tail-C5 and the T_d
question of c1-a4.

What this program checks: exact rational arithmetic and the algebraic core of two scaling laws and
two explicit rational starts. chemlean has no vectors, so the cross products and the flow are
stated as scalar identities (the norms, the energy split, the barrier inequality). The dynamical
inputs enter as named `sorry`s in the .md and are not re-derived here.

Sections:
  1. Kepler scaling covariance (the algebraic core of c1-a4 Lemma S).
  2. The planar Euler collinear relative equilibrium: an exact rational point of T_d.
  3. The spatial isosceles barrier: an exact rational start in R_spatial \\ H, refuting P-spatial.

Joins no program checks (the .md lists them with sources): J-flow (the flow-scaling law),
J-iso (the reduced isosceles energy split), J-central (central configurations are Euler/Lagrange),
J-desc (the mod-3 descent, no rational equilateral configuration).
"""

from chemlean import *

# ------------------------------------------------------------------ symbols
_lam = unknown("lambda")
_T = unknown("T")
_U = unknown("U")
_I = unknown("I")
_L = unknown("L")
_g = unknown("g")
_D = unknown("D")
_d = unknown("d")
_S1 = unknown("S1")
_r = unknown("r")
_c = unknown("c")


# ================================================================== 1. scaling covariance
# c1-a4 Lemma S: s_lam(q, v) = (lam q, lam^(-1/2) v). The program checks the algebra of how the
# conserved and geometric quantities transform. The flow-scaling itself (J-flow) is not a program.


@theorem
def energy_scales_inversely():
    """T -> T/lam, U -> U/lam, so E = T - U -> E/lam. The energy sign is kept."""
    lam, T, U = _lam, _T, _U
    with given(lam > 0):
        E = T - U
        E_scaled = T / lam - U / lam
        return show(E_scaled == E / lam)


@theorem
def angular_momentum_scales():
    """|L| -> sigma |L| with sigma = lam^(1/2); equivalently |L|^2 -> lam |L|^2. (Written with
    sigma^2 = lam, since chemlean takes whole powers of unknowns only.)"""
    lam, sigma, L = _lam, unknown("sigma"), _L
    with given(lam > 0, sigma > 0, sigma**2 == lam, L >= 0):
        return show((sigma * L)**2 == lam * L**2)


@theorem
def floor_predicate_scales():
    """For lam > 0: g >= d implies lam*g >= lam*d, and D <= S1 implies lam*D <= lam*S1. So a
    start in Fl(d, S1) is sent by s_lam into Fl(lam*d, lam*S1)."""
    lam, g, D, d, S1 = _lam, _g, _D, _d, _S1
    with given(lam > 0, g >= d, D <= S1):
        return show(lam * g >= lam * d) and show(lam * D <= lam * S1)


@theorem
def floor_predicate_scales_back():
    """The converse: for lam > 0, lam*g >= lam*d implies g >= d. So the map is onto Fl(lam*d,
    lam*S1) as well, and R(d, S1) and R(lam*d, lam*S1) are matched by s_lam."""
    lam, g, d = _lam, _g, _d
    with given(lam > 0, lam * g >= lam * d):
        return show(g >= d)


@theorem
def T_d_is_transitive_under_scaling():
    """inf_t gap(s_lam x) = lam * inf_t gap(x). So x in T_d implies s_lam x in T_{lam d}:
    the tangency level moves with lam, and T_d meets a scaling curve only at lam = 1."""
    lam, gi, d = _lam, unknown("g_inf"), _d
    with given(lam > 0, gi == d):
        return show(lam * gi == lam * d)


@theorem
def rational_square_scaling_is_rational():
    """lam = r^2 with r rational > 0: q -> r^2 q, v -> v/r sends rational states to rational
    states, and lam*(1/r)^2 = 1 identifies it with s_lam. So P(data) for rational data is
    equivalent to P(scaled data) at every rational-square scale."""
    r = _r
    with given(r > 0):
        lam = r**2
        return show(lam > 0) and show(lam * (1 / r)**2 == 1)


# ================================================================== 2. a rational point of T_d
# The planar Euler collinear relative equilibrium. Equal masses 1, G = 1, places -5/4, 0, 5/4,
# velocities (0,-1),(0,0),(0,1). It is a rigid rotation with rate omega = 4/5 about the centre.
# Gaps are constant: 5/4, 5/4, 5/2. So the infimum of every gap is attained, = 5/4 = d, and the
# orbit is bounded. Hence the start is a rational point of T_d. c1-a4 exhibited only irrational
# (Lagrange) points and left rationality open; this instance closes that instance positively.


@theorem
def euler_re_energy():
    """T = 1, U = 2, E = -1. (Masses 1, separated 5/4, 5/4, 5/2.)"""
    T = 1 / 2 * (1**2 + 0**2 + 1**2)
    U = 1 / (5 / 4) + 1 / (5 / 4) + 1 / (5 / 2)
    return show(T == 1) and show(U == 2) and show(T - U == -1)


@theorem
def euler_re_spin():
    """L_z = sum m_i (x_i vy_i - y_i vx_i) = (-5/4)(-1) + 0 + (5/4)(1) = 5/2; L_x = L_y = 0."""
    Lz = (-5 / 4) * (-1) + 0 * 0 + (5 / 4) * 1
    return show(Lz == 5 / 2)


@theorem
def euler_re_is_a_relative_equilibrium():
    """Force on the outer body equals -omega^2 x with omega = 4/5:
    (q1-q3)/r13^3 + (q2-q3)/r23^3 = (-5/2)/(5/2)^3 + (-5/4)/(5/4)^3 = -4/5 = -(4/5)^2 (5/4).
    (Body 3 at the centre feels zero net force, checked by symmetry.)"""
    f3 = (-5 / 2) / (5 / 2)**3 + (-5 / 4) / (5 / 4)**3
    return show(f3 == -4 / 5) and show(-(4 / 5)**2 * (5 / 4) == -4 / 5)


@theorem
def euler_re_gaps_and_diameter():
    """Gaps are 5/4, 5/4, 5/2: min gap 5/4, diameter 5/2. With d = 5/4 and S1 = 5/2 the start
    is in R(5/4, 5/2); every pair gap equals d exactly, so the infimum is attained."""
    g12, g23, g13 = 5 / 4, 5 / 4, 5 / 2
    return show(g12 == 5 / 4) and show(g13 == 5 / 2) and show(g12 >= 5 / 4) and show(g13 <= 5 / 2)


@theorem
def T_d_has_a_rational_homographic_point():
    """Assembled: the Euler collinear relative equilibrium is a rational, bounded, global,
    collision-free, all-gaps-equal-5/4 start. So T_d (d = 5/4) meets Q^8 non-trivially, and the
    point is homographic. It is NOT in M1 (the diameter 5/2 is bounded, no launch beyond S1)."""
    return (euler_re_energy() and euler_re_spin() and euler_re_is_a_relative_equilibrium()
            and euler_re_gaps_and_diameter())


# ================================================================== 3. refuting the spatial P
# Spatial isosceles (c1-b3, section 1). m1 = m2 = m = 1, m3 = 1, G = 1. Body 1 at (rho, z),
# body 2 at (-rho, z), body 3 at (0, 0, z3). zeta = z - z3 = (M/m3) z, s = sqrt(r^2 + zeta^2),
# r = |rho|, c = 2 m r^2 theta', B = 2 m m3, Pi = m^2/2 + 2 m m3, k = m^5/(4 c^2).
# c1-b3 (2a),(2b),(2e): r in [c^2/(4 m Pi), Pi/e] and, if e > k, s <= B/(e - k), all for all
# time, from the integrals alone. Explicit rational start: r = 1 (circular pair), zeta = 3/4,
# zeta' = 0, theta' = 1/2. Then c = 1, s = 5/4, E = -37/20, |L| = 1.


@theorem
def spatial_isosceles_energy():
    """m = m3 = 1, r = 1, rho = (1,0), z = 1/4, z3 = -1/2, theta' = 1/2, zeta' = 0.
    T = 1/4, U = 1/2 + 2/(5/4) = 21/10, E = -37/20."""
    T = 1 / 2 * (1 * (0**2 + (1 / 2)**2 + 0**2) + 1 * (0**2 + (-1 / 2)**2 + 0**2) + 0)
    U = 1 * 1 / (2 * 1) + 1 * 1 / (5 / 4) + 1 * 1 / (5 / 4)
    return show(T == 1 / 4) and show(U == 21 / 10) and show(T - U == -37 / 20)


@theorem
def spatial_isosceles_spin():
    """L = (0, 0, 1): L_z = (1)(1/2) + (-1)(-1/2) + 0 = 1; L_x = L_y = 0."""
    Lz = 1 * (1 / 2) + (-1) * (-1 / 2) + 0 * 0
    Lx = 0 * 0 - (1 / 4) * (1 / 2) + 0 * 0 - (1 / 4) * (-1 / 2) + 0
    return show(Lz == 1) and show(Lx == 0)


@theorem
def spatial_isosceles_barrier_applies():
    """m = 1, c = 2 m r^2 theta' = 1, B = 2 m m3 = 2, Pi = 5/2, k = m^5/(4 c^2) = 1/4,
    e = -E = 37/20. e > k, so s <= B/(e - k) = 2/(8/5) = 5/4 for all time. Also
    r <= Pi/e = 50/37 and r >= c^2/(4 m Pi) = 1/10 for all time."""
    m = 1
    c = 1
    B = 2
    Pi = 5 / 2
    k = m**5 / (4 * c**2)
    e = 37 / 20
    return (show(k == 1 / 4) and show(e > k)
            and show(B / (e - k) == 5 / 4) and show(Pi / e == 50 / 37)
            and show(c**2 / (4 * m * Pi) == 1 / 10)
            and show(1**2 + (3 / 4)**2 == (5 / 4)**2))


@theorem
def spatial_isosceles_gaps_and_diameter():
    """For all time the barriers (2a),(2b),(2e) give: r in [1/10, 50/37], s in [1/10, 5/4], so
    the gaps 2r and s are all >= 1/10 and the diameter is <= max(100/37, 5/4) = 100/37 < 3. At
    the start s = 5/4, 2r = 2. With d = 1/10, S1 = 3 the start is in R_spatial(1/10, 3)."""
    rmin = 1 / 10
    smax = 5 / 4
    dmax = 100 / 37
    return (show(2 * rmin == 1 / 5) and show(2 * rmin >= rmin) and show(smax <= 3)
            and show(dmax <= 3) and show(rmin > 0))


@theorem
def spatial_isosceles_is_not_homographic():
    """The configuration at t = 0 has squared sides 4, 25/16, 25/16: isosceles, not equilateral
    (4 != 25/16), not collinear (the three places (1,0,1/4), (-1,0,1/4), (0,0,-1/2) are not on
    one line). So it is not a central configuration; the orbit is not homographic (J-central)."""
    r12_sq, r13_sq, r23_sq = 4, 25 / 16, 25 / 16
    return show(r12_sq != r13_sq) and show(r12_sq == 2**2)


@theorem
def P_spatial_is_false():
    """Assembled: a rational, collision-free, global, bounded start whose every gap stays >= 1/10
    and whose diameter stays <= 100/37 < 3 for all time, that is not homographic. So
    R_spatial(1/10, 3) meets Q^12 off H, and the spatial analogue of Statement P is FALSE."""
    return (spatial_isosceles_energy() and spatial_isosceles_spin()
            and spatial_isosceles_barrier_applies() and spatial_isosceles_gaps_and_diameter()
            and spatial_isosceles_is_not_homographic())


# ================================================================== 4. the planar isosceles fails
# The spatial barrier needs the out-of-plane height zeta. In the plane the mirror isosceles has
# L = 0 (C5-a Lemma 1), so it misses the level L0 != 0. Checked: the planar mirror data has zero
# spin.


@theorem
def planar_mirror_data_has_zero_spin():
    """Bodies 1, 2 mirror in the plane: q1 = (a, b), q2 = (a, -b), v1 = (va, vb), v2 = (va, -vb).
    L_z = m(a vb - b va) + m(a (-vb) - (-b) va) = 0. So the planar mirror family misses L0 != 0,
    and the spatial barrier (which needs zeta out of the mirror line) has no planar counterpart."""
    a, b, va, vb, m = (unknown("a"), unknown("b"), unknown("va"), unknown("vb"), unknown("m"))
    with given(m > 0):
        Lz = m * (a * vb - b * va) + m * (a * (-vb) - (-b) * va)
        return show(Lz == 0)
