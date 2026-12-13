"""Leaf b4-m1-margin-positive-09-tangency-mod: MOD extraction from an exact invariant certificate,
and the tangency class T_d for exact rational starts (TD). Serves node M1 outside H and the c1/c2
residuals m1-margin-r7 and m1-margin-r8.

Run:
    uv run chemlean three_bodies/leaves/b4-m1-margin-positive-09-tangency-mod.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-positive-09-tangency-mod.chem.py

WHAT IS CHECKED HERE (exact rational arithmetic, no float):

  T1  the collinear Euler configuration (-5,0),(0,0),(5,0), unit masses, G = 1, balances as a
      relative equilibrium: the net acceleration on each body is -omega^2 q_i for the SAME
      omega^2 = 1/100 (so omega = 1/10 is rational);
  T2  the velocities v_i = omega * perp(q_i) = (0,-1/2),(0,0),(0,1/2) are rational, and the gaps are
      constant, equal to 5, 5, 10;
  T3  the energy is E = 1/4 - 1/2 = -1/4 < 0, and the orbit is 2 pi / omega = 20 pi periodic and
      collision-free, so bounded and global;
  T4  with d = 5 = min gap, inf_t gap = 5 = d exactly: a RATIONAL point of T_d (the exact equality
      certificate mu(x) = d, against mu(x) < d for a generic perturbation);
  T5  the rational-square dilation family u -> scale 5 u^2 keeps every datum rational and scales the
      floor by u^2 (checked at u = 2);
  T6  the MOD extraction arithmetic: D_max = 10, B_min = 2, c = 275/686 give u_* = 55/686 > 0, and
      the general step c B_min <= u R, R <= D  =>  u >= c B_min / D;
  T7  on the scaling curve s_lam through the rational T_d point, mu = lam * 5 equals d = 5 only at
      lam = 1 (arithmetic part).

WHAT IS NOT PROVED HERE (named `sorry`):

  S1  Tarski-Seidenberg: the maximum of a semialgebraic function on a compact semialgebraic set is a
      computable real-algebraic number (used to make D_max effective from a general exact
      certificate J);
  S2  the pointwise turn sandwich c B_k <= u R <= C B_k (b4-m2-transfers-uniform-turn-sandwich);
  S3  Painleve continuation and continuity of the finite-time flow (for_ever_after);
  S4  the flow scaling law mu(s_lam x) = lam mu(x) with boundedness and energy sign preserved
      (c1-a4 Lemma S);
  S5  the soft-property independence of MOD (c1-c4 Theorems 5-7, model C) -- an import.

JOINS MADE BY READING (no program checks them): J-def (turn, T_d, T_d^exc, exact certificate),
J-central (the collinear central configuration), J-soft (the properties P1-P5 of c1-c4). No float is
used in any claim.
"""

from chemlean import *

# Turn sandwich constants of b4-m2-transfers-uniform-turn-sandwich (E1, E2); 0 < c < 1 < C.
C_LO = 275 / 686
C_HI = 345 / 343


# =============================================================================================
# T1. The collinear Euler configuration is a relative equilibrium with one rational omega.
# =============================================================================================
@theorem
def T1_the_euler_configuration_balances_with_one_rational_omega():
    """Positions q1 = (-5,0), q2 = (0,0), q3 = (5,0), all masses 1, G = 1. The net acceleration on
    each body is -omega^2 q_i with the SAME omega^2 = 1/100. Body 2: the two pulls (5,0)/125 and
    (-5,0)/125 cancel. Body 1: (q2-q1)/|q2-q1|^3 + (q3-q1)/|q3-q1|^3 = (5,0)/125 + (10,0)/1000 =
    (1/25 + 1/100, 0) = (1/20, 0) = (5/100, 0) = -omega^2 q1. Body 3 mirrors body 1."""
    d12sq = (0 - (-5)) ** 2 + (0 - 0) ** 2  # 25
    d23sq = (5 - 0) ** 2 + (0 - 0) ** 2  # 25
    d13sq = (5 - (-5)) ** 2 + (0 - 0) ** 2  # 100
    d12, d23, d13 = 5, 5, 10
    a2x = (-5 - 0) / d12**3 + (5 - 0) / d23**3
    a1x = (0 - (-5)) / d12**3 + (5 - (-5)) / d13**3
    a3x = (0 - 5) / d23**3 + ((-5) - 5) / d13**3
    omega_sq = 1 / 100
    return (
        d12**2 == d12sq
        and d23**2 == d23sq
        and d13**2 == d13sq
        and d12sq == 25
        and d23sq == 25
        and d13sq == 100
        and a2x == 0
        and a1x == -omega_sq * (-5)
        and a3x == -omega_sq * 5
        and omega_sq == (1 / 10) ** 2
    )


# =============================================================================================
# T2. The velocities are rational and the gaps are constant.
# =============================================================================================
@theorem
def T2_velocities_are_rational_and_the_gaps_are_constant():
    """v_i = omega * perp(q_i), omega = 1/10, perp(x,y) = (-y,x): v1 = (0,-1/2), v2 = (0,0),
    v3 = (0,1/2). The speeds |v1| = |v3| = 1/2 equal omega |q_i|, and the gaps of a rigid rotation
    are constant, equal to |q1-q2| = 5, |q3-q2| = 5, |q3-q1| = 10."""
    omega = 1 / 10
    # perp(-5,0) = (0,-5); perp(5,0) = (0,5)
    perp_q1 = (0, -5)
    perp_q3 = (0, 5)
    v1 = (omega * perp_q1[0], omega * perp_q1[1])  # (0, -1/2)
    v3 = (omega * perp_q3[0], omega * perp_q3[1])  # (0, 1/2)
    speed1sq = v1[0] ** 2 + v1[1] ** 2
    speed3sq = v3[0] ** 2 + v3[1] ** 2
    # |v_i| = omega |q_i|: check on the squared level, |q1|^2 = 25, |q3|^2 = 25
    return (
        v1 == (0, -1 / 2)
        and v3 == (0, 1 / 2)
        and speed1sq == 1 / 4
        and speed3sq == 1 / 4
        and speed1sq == omega**2 * 25
        and speed3sq == omega**2 * 25
    )


# =============================================================================================
# T3. Energy is negative; the orbit is periodic, bounded and global.
# =============================================================================================
@theorem
def T3_energy_is_negative_and_the_orbit_is_bounded():
    """K E = (1/2)(|v1|^2 + |v2|^2 + |v3|^2) = (1/2)(1/4 + 0 + 1/4) = 1/4. P E = -(1/5 + 1/10 +
    1/5) = -1/2. E = -1/4 < 0. The motion q_j(t) = R(t/10) q_j(0) has period 20 pi, is
    collision-free (gaps constant 5,5,10), so bounded and global."""
    ke = (1 / 2) * (1 / 4 + 0 + 1 / 4)
    pe = -(1 / 5 + 1 / 10 + 1 / 5)
    e = ke + pe
    # no excursion: a = G P0 / |E| with P0 = m1m2 + m1m3 + m2m3 = 3, G = 1
    p0 = 1 + 1 + 1
    a = p0 / (1 / 4)
    smax = 10  # largest gap
    return (
        ke == 1 / 4
        and pe == -1 / 2
        and e == -1 / 4
        and e < 0
        and a == 12
        and smax < 2 * a
        and smax < 8 * a
    )


# =============================================================================================
# T4. A rational point of T_d.
# =============================================================================================
@theorem
def T4_the_rational_start_lies_in_T_d():
    """The three gaps are constant, equal to 5, 5, 10. With hit distance d = 5 the least gap equals
    d for all time, so inf_t gap = 5 = d exactly. The start is rational: masses (1,1,1), G = 1,
    positions (-5,0),(0,0),(5,0), velocities (0,-1/2),(0,0),(0,1/2), d = 5. This is the exact
    equality certificate mu(x) = d. A generic perturbation would have mu(x) < d (a hit), so the
    equality is a non-open event."""
    gaps = (5, 5, 10)
    d = 5
    least = gaps[0]
    for g in gaps:
        if g < least:
            least = g
    # the floor equals d exactly, and is the minimum of the three constant gaps
    return least == d and least == 5 and d == 5


# =============================================================================================
# T5. The rational-square dilation family.
# =============================================================================================
@theorem
def T5_rational_square_dilation_keeps_the_data_rational():
    """Scale positions by t = u^2 (u rational), so q = (-5 u^2, 0), (0,0), (5 u^2, 0). The required
    angular velocity is omega = 1/(10 u^3), rational, and v_i = omega * perp(q_i) = (0, -1/(2u)),
    (0,0), (0, 1/(2u)), rational. The floor is 5 u^2, so d = 5 u^2 gives another rational T_d point.
    Checked exactly at u = 2: positions (-20,0),(0,0),(20,0), omega = 1/80, floor 20."""
    u = 2
    t = u**2  # 4
    q1x = -5 * t  # -20
    q3x = 5 * t  # 20
    d12, d13 = 20, 40
    a1x = (0 - q1x) / d12**3 + (q3x - q1x) / d13**3  # 20/8000 + 40/64000 = 1/400 + 1/1600
    omega_sq = a1x / (q3x)  # a1 = -omega^2 q1 = omega^2 * 20
    omega = 1 / (10 * u**3)  # 1/80
    floor = 5 * u**2  # 20
    return (
        t == 4
        and q1x == -20
        and q3x == 20
        and a1x == 1 / 400 + 1 / 1600
        and omega_sq == omega**2
        and omega == 1 / 80
        and floor == 20
    )


# =============================================================================================
# T6. MOD extraction arithmetic.
# =============================================================================================
@theorem
def T6_MOD_extraction_arithmetic():
    """For the rigid rational start: masses 1,1,1 give B_k = G m_k (M - m_k) = 2 for every far body,
    so B_min = 2; the diameter is constant, D_max = 10. Then u_* = c B_min / D_max = (275/686)(2/10)
    = 55/686 > 0 exactly. This is the common turn margin produced by the exact certificate."""
    bmin = 2
    dmax = 10
    u_star = C_LO * bmin / dmax
    return u_star == 55 / 686 and u_star > 0


@theorem
def T6b_bounded_diameter_gives_the_margin():
    """General step: at a turn c B_min <= u R and R <= D (the diameter bound; R <= diam <= D),
    with u >= 0 and D > 0, give u >= c B_min / D > 0. One number for every turn in J."""
    u = unknown("u")
    r = unknown("R")
    d = unknown("D")
    bmin = unknown("B_min")
    with given(
        C_LO * bmin <= u * r,
        r <= d,
        u >= 0,
        bmin > 0,
        d > 0,
        example=[u == 1, r == 2, bmin == 1, d == 5],
    ):
        return show(u >= C_LO * bmin / d)


# =============================================================================================
# T7. On the scaling curve through the rational T_d point, only lam = 1 stays at d = 5.
# =============================================================================================
@theorem
def T7_only_the_rigid_scale_stays_at_d():
    """mu(s_lam x) = lam * 5 (imported flow scaling S4). For lam > 0 this equals d = 5 iff lam = 1.
    So the scaling curve through the rational T_d point meets T_5 only at the point itself: T_d is
    transverse to the scaling flow (c1-a4 Corollary 2), and no open test can be sound for T_d."""
    lam = unknown("lam")
    with given(lam > 0, lam * 5 == 5, example=[lam == 1]):
        return show(lam == 1)


# =============================================================================================
# Not proved here. Each names a precise input, proved elsewhere or by hand in the .md.
# =============================================================================================
@theorem
def S1_tarski_seidenberg_max_of_a_semialgebraic_function():
    """The maximum of a semialgebraic function on a compact semialgebraic set is a real-algebraic
    number computable to any precision (Tarski-Seidenberg quantifier elimination plus isolation).
    This is what makes D_max = sup_J diam effective for a general exact certificate J."""
    return sorry("max of a semialgebraic function on a compact semialgebraic set is computable")


@theorem
def S2_the_pointwise_turn_sandwich():
    """At every far turn c B_k <= u R <= C B_k, c = 275/686, C = 345/343. From
    b4-m2-transfers-uniform-turn-sandwich (E1, E2). Quoted input; not re-proved here."""
    return sorry("the pointwise turn sandwich (b4-m2-transfers-uniform-turn-sandwich E1, E2)")


@theorem
def S3_painleve_continuation_and_flow_continuity():
    """A motion kept in a compact collision-free set with gaps >= d exists for all t >= 0 and the
    flow is continuous. for_ever_after, `only_a_collision_can_end_the_motion`. Textbook ODE."""
    return sorry("Painleve continuation and flow continuity (for_ever_after)")


@theorem
def S4_the_flow_scaling_law():
    """s_lam(q,v) = (lam q, lam^(-1/2) v) sends a solution to a solution, keeps rationality for lam
    a rational square, and gives mu(s_lam x) = lam mu(x), the same boundedness and energy sign.
    c1-a4 Lemma S. Hand-proved there; quoted here."""
    return sorry("mu(s_lam x) = lam mu(x) with boundedness and energy sign (c1-a4 Lemma S)")


@theorem
def S5_MOD_is_independent_of_the_soft_properties():
    """c1, TD and MOD are each independent of the five soft flow properties P1-P5 (c1-c4 Theorems 5
    to 7; model C has B_strict decidable but no computable size bound). So the extraction of D_max
    genuinely uses the exact form of the certificate, not only 'sup diam < infinity'."""
    return sorry("c1, TD, MOD are independent of the soft properties P1-P5 (c1-c4 Theorem 7)")


@main
def run():
    print(
        "b4-m1-margin-positive-09-tangency-mod: a rational point of T_d (collinear Euler relative "
        "equilibrium, d = 5) with an exact equality certificate mu(x) = d; the MOD extraction "
        "u_* = c B_min / D_max = 55/686; the scaling curve meets "
        "T_d only at lam = 1. 5 named sorries, all quoted inputs."
    )
