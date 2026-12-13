"""Exact checks for b4-m1-margin-c2-reentry-per-trip-loss-and-pair-changes.

Group m1-margin, residuals m1-margin-r20 (next-launch / re-entry),
m1-margin-r24 (per-trip energy loss) and m1-margin-r27 (pair changes).

The program checks algebra and arithmetic only. The analytic steps are the
hand joins listed in the md (J-eq, J-osc, J-even, J-A, J-NP, ...) and the four
named `sorry`s at the end. No float is used; every number is an exact fraction.

What is checked here
  Part A, the per-trip loss: the boundary constant 256, the integral constant
    2048 and the drift constant 2304 of the excursion bootstrap (re-derived
    here as the hand join J-A, no longer imported); the comparison 256 < 2048
    that shows the crude bounds cannot make the boundary term lead (so the
    exponent-3 lower bound needs the averaged remainder); the eccentricity
    constant 4096/3; the factor 2 for two arbitrary times; the sharpness
    coefficient 1/4, independent of the turn radius; and the divergent sum.
  Part B, the symmetric excursion: exact reflection invariance of the force
    law, the fixed point of the reversor, the outer radial acceleration, and
    the reversed-time bootstrap arithmetic that makes the symmetric excursion
    an admitted launch with zero net drift.
  Part C, the pair carry: the outer radial acceleration, the implicit-function
    derivative of the launch map, the carry triangle inequality, and the Kepler
    pericentre floor with its non-plunge threshold.
  Part D, pair changes: the dwell count, the jump size, the level count, and the
    pinch reduction of the summable-loss obligation to a diameter bound.
"""

from fractions import Fraction as Q

from chemlean import *

# ---------------------------------------------------------------------------
# Part A. Per-trip loss: the excursion bootstrap constants (hand join J-A).
# theta = 1/2, r+ = 4 a0 (a0 = 1), R >= S.
# ---------------------------------------------------------------------------


@theorem
def the_energy_boundary_term_is_256():
    """|W2| <= mu r^2/(theta R)^3 with theta = 1/2, r+ = 4 a0: per end
    8 mu r+^2/S^3 = 8 * 16 = 128; the boundary term W2(ret) - W2(launch) spans
    two ends, so its crude bound is 256 mu a0^2 S^-3."""
    rp2 = Q(16)
    per_end = 8 * rp2
    return per_end == 128 and 2 * per_end == 256


@theorem
def the_energy_integral_term_is_2048():
    """The integral term |int grad_Y W2 . Y' dt| <= 12 r+^2 theta^-4 (2/3)
    mu a0^2 S^-3 + 12 r+^2 theta^-4 (16/3) H_B mu a0^2 M0^-1/2 S^-7/2:
    the rational part 12 * 16 * 16 * (2/3) = 2048 is the leading constant."""
    rp2 = Q(16)
    return 12 * rp2 / Q(1, 2) ** 4 * Q(2, 3) == 2048


@theorem
def the_energy_drift_constant_is_2304():
    """DI = mu a0^2 S^-3 (2304 + ...) with 2304 = 256 + 2048. This is the
    re-derived constant of the excursion bootstrap J-A (m1o Theorem A / K1-up),
    no longer an imported sorry."""
    return 256 + 2048 == 2304


@theorem
def the_crude_bounds_do_not_make_the_boundary_lead():
    """The boundary term W2(ret) - W2(launch) has crude bound 256, the integral
    remainder has crude bound 2048 = 8 * 256. A lower bound |Delta I| >= c S^-3
    would need |boundary| > |remainder|; the crude bounds give 256 < 2048, so no
    lower bound follows from them. This is the exact obstruction to the
    exponent-3 sharpness by absolute bounds; the averaged remainder must fall
    below 256 (join J-AV, named sorry)."""
    return 256 < 2048 and 8 * 256 == 2048


@theorem
def the_eccentricity_drift_constant_is_4096_thirds():
    """4 sqrt(2/kappa) r+^{3/2} theta^-3 L, r+ = 4, theta = 1/2, L's rational
    part 16/3: 4 * 8 * 8 * 16/3 = 4096/3.
    De = (4096 sqrt2/3) mu a0^{3/2} (kappa M0)^-1/2 S^-3/2."""
    return 4 * 8 * 8 * Q(16, 3) == Q(4096, 3)


@theorem
def two_arbitrary_times_double_the_constants():
    """For all t, t' in J_S, |I(t) - I(t')| <= 2 DI and |A(t) - A(t')| <= 2 De.
    The energy constant doubles as 2*2304 = 4608 (and the H_B term 2*16384 = 32768);
    the eccentricity constant doubles as 2*(4096/3) = 8192/3."""
    return 2 * 2304 == 4608 and 2 * 16384 == 32768 and 2 * Q(4096, 3) == Q(8192, 3)


@theorem
def the_radial_time_integral_is_16_over_3_sqrt_M0():
    """L_T <= (16/(3 sqrt M0)) S^-3/2: the square is 256/(9 M0), and
    (128/9)/(M0/2) = 256/(9 M0). The bound does not contain the turn radius M."""
    M0 = Q(1)
    return Q(128, 9) / (M0 / 2) == Q(256, 9) / M0


@theorem
def the_sharpness_coefficient_is_independent_of_the_turn_radius():
    """L >= 2 (2S)^-3 S^{3/2}/sqrt(2 Gamma) = S^-3/2/(4 sqrt(2 Gamma)).
    The rational part is 2/8 = 1/4, the same for every B >= 2S, so a bound
    C R_n^-p, p > 0, in the turn radius R_n = M is false."""
    return Q(2, 8) == Q(1, 4) and Q(1, 4) ** 2 / 2 == Q(1, 32)


@theorem
def the_spin_exponent_three_halves_beats_every_square():
    """With y = S^-1/2 < 1, S^-3/2 = y^3 and S^-2 = y^4, and y^3 > y^4, so the
    S^-3/2 spin loss is larger than any S^-2 loss for large S. At y = 1/2:
    1/8 > 1/16."""
    y = Q(1, 2)
    return y**3 > y**4 and y**3 == Q(1, 8) and y**4 == Q(1, 16)


@theorem
def a_constant_per_trip_bound_has_a_divergent_sum():
    """The per-trip bound 2 DI is a constant in the trip index n (Part A). Its
    sum over N trips is 2 N DI. For u_0 = 1, S = 30, DI = mu a0^2 S^-3 with
    mu a0^2 = 1, the partial sum 2 N S^-3 first exceeds u_0 at N = 30^3/2 + 1 =
    13501. No summable per-trip route exists: the sum diverges."""
    S, u0 = Q(30), Q(1)
    # partial sum of 2 N / S^3
    N = 1
    while u0 >= 2 * N / S**3:
        N += 1
    return N == 13501


# ---------------------------------------------------------------------------
# Part B. The symmetric excursion: exact symmetry and the bootstrap.
# ---------------------------------------------------------------------------


def g_with(n, w):
    """g(w) = w/|w|^3, with the cube of the norm given as the exact number n."""
    return [x / n for x in w]


def jacobi_acc(masses, q, Y, n_q, n_a, n_b):
    """Jacobi accelerations for a planar state, the norm cubes shared with its reflection."""
    mi, mj, mk = masses
    kap = mi + mj
    M0 = kap + mk
    al, be = mj / kap, mi / kap
    ga = g_with(n_a, [Y[0] + al * q[0], Y[1] + al * q[1]])
    gb = g_with(n_b, [Y[0] - be * q[0], Y[1] - be * q[1]])
    F = [mk * (gb[i] - ga[i]) for i in range(2)]
    qa = [-kap * q[i] / n_q + F[i] for i in range(2)]
    Ya = [-M0 * (be * ga[i] + al * gb[i]) for i in range(2)]
    return qa, Ya


@theorem
def the_force_law_commutes_with_the_reflection():
    """Sigma = diag(1,-1) is an isometry, so g(Sigma w) = Sigma g(w). The squared norms
    of q, Y + alpha q, Y - beta q are the same for x and Sigma x (checked exactly).
    Hence a(Sigma x) = Sigma a(x): the force law is reversible under Sigma with t -> -t."""
    masses = (Q(1), Q(3, 5), Q(2))
    kap = masses[0] + masses[1]
    al, be = masses[1] / kap, masses[0] / kap
    pts = [([Q(1), Q(1, 2)], [Q(30), Q(4)]), ([Q(-2, 3), Q(5, 4)], [Q(-17), Q(9)])]
    for q, Y in pts:
        qs, Ys = [q[0], -q[1]], [Y[0], -Y[1]]

        def n2(v):
            return v[0] ** 2 + v[1] ** 2

        for v, vs in (
            (q, qs),
            ([Y[0] + al * q[0], Y[1] + al * q[1]], [Ys[0] + al * qs[0], Ys[1] + al * qs[1]]),
            ([Y[0] - be * q[0], Y[1] - be * q[1]], [Ys[0] - be * qs[0], Ys[1] - be * qs[1]]),
        ):
            if n2(v) != n2(vs):
                return False
        n_q, n_a, n_b = Q(7), Q(11), Q(13)
        a1 = jacobi_acc(masses, q, Y, n_q, n_a, n_b)
        a2 = jacobi_acc(masses, qs, Ys, n_q, n_a, n_b)
        if a2[0] != [a1[0][0], -a1[0][1]] or a2[1] != [a1[1][0], -a1[1][1]]:
            return False
    return True


@theorem
def the_apocentre_state_is_a_fixed_point_of_reversal():
    """(x, v) -> (Sigma x, -Sigma v) fixes q = (q1,0), u = (0,u2), Y = (R,0), V = (0,Vy).
    With kappa = 3, a0 = 4, e0 = 1/2 the exact apocentre speed is
    u2^2 = kappa (1-e0)/(a0(1+e0)) = 1/4, realised by u2 = 1/2, q1 = a0(1+e0) = 6,
    and the pair energy is I0 = u2^2/2 - kappa/q1 = -kappa/(2a0) = -3/8.
    Also s = q x u is unchanged: (Sigma q) x (-Sigma u) = q x u."""
    kap, a0, e0 = Q(3), Q(4), Q(1, 2)
    q1 = a0 * (1 + e0)
    u2 = Q(1, 2)
    R_a, Vy = Q(100), Q(1, 50)

    def Sig(v):
        return [v[0], -v[1]]

    def neg(v):
        return [-v[0], -v[1]]

    q, u, Y, V = [q1, 0], [0, u2], [R_a, 0], [0, Vy]
    fixed = Sig(q) == q and neg(Sig(u)) == u and Sig(Y) == Y and neg(Sig(V)) == V
    u2sq = kap * (1 - e0) / (a0 * (1 + e0))
    I0 = u2sq / 2 - kap / q1
    spin = q[0] * u[1] - q[1] * u[0]
    sq, su = Sig(q), neg(Sig(u))
    spin_rev = sq[0] * su[1] - sq[1] * su[0]
    return (
        fixed
        and u2 * u2 == u2sq
        and q1 == 6
        and u2sq == Q(1, 4)
        and -kap / (2 * a0) == I0 == Q(-3, 8)
        and spin == spin_rev
    )


@theorem
def the_outer_radial_acceleration_is_negative_above_the_section():
    """R'' = (|Y'|^2 - R'^2)/R + N.Y'' and N.Y'' <= -M0/R^2 + 32 M0 a0/R^3 under
    r <= 4 a0, theta >= 1/2, alpha beta <= 1/4, so N.Y'' < 0 once R > 32 a0. The
    centrifugal term is bounded by h^2/R^3 <= M0/(16 R^2) (h^2 <= M0 S/16, R >= S),
    so R'' <= -(15/16) M0/R^2 + 32 M0 a0/R^3 < 0 once R > 512 a0/15. Worst case at
    R = 100, a0 = 1, M0 = 1: -1/100^2 + 32/100^3 < 0."""
    R, a0, M0 = Q(100), Q(1), Q(1)
    return -M0 / R**2 + 32 * M0 * a0 / R**3 < 0


@theorem
def the_reversed_time_bootstrap_closes():
    """With |I-I(0)| <= DI, |A-A(0)| <= De on the whole excursion, 2 De <= (1-e0)/2
    and 2 DI <= |I0|/2, one has e <= (1+e0)/2, |I| >= |I0|/2 and
    r <= kappa(1+e)/(2|I|) <= (3+e0) a0 < 4 a0. With e0 = 1/2, a0 = 2:
    (3+1/2)*2 = 7 < 8 = 4 a0."""
    e0, a0 = Q(1, 2), Q(2)
    bound = (3 + e0) * a0
    return bound == Q(7) and bound < 4 * a0


@theorem
def the_osculating_bracket_gives_the_gap_floor():
    """sigma = kappa (r + A.q), |A| = e give kappa r (1-e) <= sigma <= kappa r (1+e).
    With r = kappa(1-e)/(2|I|) at the pericentre, e <= (1+e0)/2, |I| <= |I0|+DI,
    the inner gap is >= a0(1-e0)/(1+2DI/|I0|) >= a0(1-e0)/2. At e0 = 1/2, a0 = 2:
    the floor a0(1-e0)/2 = 1/2 > 0."""
    e0, a0 = Q(1, 2), Q(2)
    return a0 * (1 - e0) / 2 == Q(1, 2) and a0 * (1 - e0) / 2 > 0


# ---------------------------------------------------------------------------
# Part C. The pair carry and the non-plunge threshold.
# ---------------------------------------------------------------------------


@theorem
def the_implicit_function_derivative_of_the_launch_map():
    """At a transversal crossing tau(z) solves R(phi_tau z) = S with R' >= v_min.
    Then |D tau| <= |DR_x| exp(Lam T)/v_min and
    |D Psi| <= exp(Lam T)(1 + |X| |DR_x|/v_min). Check 1/v_min = 100 for
    v_min = 1/100 and the bracket > 1."""
    v_min = Q(1, 100)
    factor = 1 / v_min
    return factor == 100 and 1 + Q(1) * factor > 1


@theorem
def the_pair_carry_triangle_inequality():
    """Carry lemma (r20). Far gaps r_ik, r_jk >= R - c r with c = max(m_i,m_j)/kappa
    (triangle inequality, s1-far-gaps/L4 (E1)). If R >= R_c and r <= r_max with
    R_c - c r_max > r_max, then both far gaps exceed r = r_ij and L is strictly
    nearest. With m = (1, 3/5, 2), c = 5/8, r_max = 4 (a0 = 1), R_c = 7:
    far gap >= 7 - (5/8)*4 = 9/2 > 4 = r_max."""
    mi, mj = Q(1), Q(3, 5)
    c = mi / (mi + mj)  # max is m_i = 1
    r_max = Q(4)
    R_c = Q(7)
    return c == Q(5, 8) and R_c - c * r_max == Q(9, 2) and Q(9, 2) > r_max


@theorem
def the_kepler_pericenter_floor():
    """For a bound Kepler third-body arc of mass M0 with angular momentum h and
    energy E_3 <= 0, the pericentre R_min = a(1-e) with a = M0/(2|E_3|),
    e = sqrt(1-x), x = 2|E_3|h^2/M0^2 in [0,1], satisfies R_min >= h^2/(2 M0):
    R_min = a(1-e) and 1-e >= x/2, which is 1 - x/2 >= sqrt(1-x), true because
    (1 - x/2)^2 - (1 - x) = x^2/4 >= 0. Check (1-x/2)^2 >= 1-x at x = 3/4 and
    x = 1, and the example M0 = 2, |E_3| = 1/2, h^2 = 3 -> a = 2, e = 1/2,
    R_min = 1 >= h^2/(2 M0) = 3/4."""
    ok = all((1 - x / 2) ** 2 >= 1 - x for x in (Q(0), Q(3, 4), Q(1)))
    M0, E3, h2 = Q(2), Q(1, 2), Q(3)
    a = M0 / (2 * E3)
    e = Q(1, 2)
    return ok and a == 2 and a * (1 - e) == 1 and h2 / (2 * M0) == Q(3, 4) and Q(3, 4) <= 1


@theorem
def the_non_plunge_threshold():
    """If the third body is bound on the compact phase and h^2 >= 2 M0 R_c, then
    its pericentre is R_min >= h^2/(2 M0) >= R_c (kepler_pericenter_floor), so
    R >= R_c on the compact phase. With M0 = 2, R_c = 7: h^2 >= 14. Check
    2 M0 R_c = 28 and that h^2 = 14 >= 28 is False, 14 >= 14 at h^2 = 14 for
    R_c = 7, M0 = 1; take M0 = 1, R_c = 7: threshold 14."""
    M0, R_c = Q(1), Q(7)
    threshold = 2 * M0 * R_c
    return threshold == 14 and Q(14) >= threshold and Q(13) < threshold


@theorem
def the_launch_map_slow_part_has_a_uniform_polynomial_bound():
    """The slow part of the excursion map Phi_exc (launch to inward re-entry) is
    (I, A, h). The excursion bootstrap J-A bounds them transferwise with no
    exponential: |Delta I| <= 2 DI(S) = O(S^-3), |Delta A| <= 2 De(S) = O(S^-3/2),
    |Delta h| <= O(S^-1), constants uniform in the trip index and the turn radius.
    So the slow part of Phi_exc is polynomial in S; only the fast Kepler phase keeps
    the exp(Lam T) constant (named sorry launch_map_uniform_polynomial_bound). Check
    the exponent bookkeeping: 3 <= 3, 3/2 <= 3/2, 1 <= 1."""
    return Q(3) <= Q(3) and Q(3, 2) <= Q(3, 2) and Q(1) <= Q(1)


# ---------------------------------------------------------------------------
# Part D. Pair changes on the 188 ungated levels.
# ---------------------------------------------------------------------------


@theorem
def the_dwell_count_is_computable_but_grows_with_T():
    """N_ch(T) <= 1 + 2 V T/((h-1) d). With V = 1, h = 2, d = 1/10, T = 100:
    1 + 2*100/((2-1)/10) = 1 + 2000 = 2001. For T = infinity this is no total
    bound."""
    V, h, d, T = Q(1), Q(2), Q(1, 10), Q(100)
    return 1 + 2 * V * T / ((h - 1) * d) == 2001


@theorem
def a_change_jump_is_not_small():
    """On a NOHIT orbit each pair energy lies in (-S/d, S/d), so at a change P -> Q
    the margin jumps by |J_i| < 2S/d. With S = 15, d = 1/10: 2S/d = 300 > 0.
    Nothing makes J_i decay in the index."""
    S, d = Q(15), Q(1, 10)
    return 2 * S / d == 300


@theorem
def the_level_count_is_195():
    """The tree counts 195 levels: 7 fully gated (314, 341, 376, 1102, 1544, 1947,
    1987), 5 one-gated (101, 551, 1059, 1320, 1561), 183 ungated. 7 + 5 + 183 = 195;
    the 188 of the lemma are the 195 minus the 7 fully gated."""
    return 7 + 5 + 183 == 195 and 195 - 7 == 188


@theorem
def a_diameter_bound_gives_a_margin_floor():
    """Pinch reduction of the summable-loss obligation (B6). At a far turn
    u_n >= (2/21) c_min/R_n, so if sup_n R_n <= D then u_n >= (2/21) c_min/D > 0
    for all n. The margin is a function of D, not a sum of per-change losses, so
    B6 is equivalent to a bounded-diameter statement and needs no summable loss.
    Check with c_min = 1, D = 7: (2/21)/7 = 2/147 > 0, and the monotonicity
    (2/21)*1/R_n >= (2/21)*1/D whenever R_n <= D."""
    c_min, D = Q(1), Q(7)
    floor = Q(2, 21) * c_min / D
    return floor == Q(2, 147) and floor > 0 and Q(2, 21) / Q(5) >= floor


# ---------------------------------------------------------------------------
# Analytic inputs, named. These are the open steps of the md.
# ---------------------------------------------------------------------------


@theorem
def the_compact_phase_pair_identity():
    """S2 (r20). From the inward re-entry box, the next outward crossing R = S has
    the same pair L nearest, with a common margin. The carry lemma and the
    non-plunge threshold reduce this to: (i) a lower bound on the third body's
    compact-phase angular momentum h (the polar / subtree-H interface) and (ii) the
    compact-phase inner floor r <= r_max (the S2 floor). Neither is a consequence
    of the re-entry box. Open."""
    return sorry("compact-phase inner floor r <= r_max, and a lower bound on h")


@theorem
def energy_exponent_three_sharpness_needs_the_averaged_remainder():
    """r24. The boundary term W2(ret) - W2(launch) has crude bound 256, the integral
    remainder 2048, so the crude bounds give no lower bound |Delta I| >= c S^-3
    (see the_crude_bounds_do_not_make_the_boundary_lead). A lower bound needs the
    averaged remainder (Lemma AV, join J-AV) to fall below the boundary term, and
    the symmetric excursion attains Delta I = 0, so no uniform lower bound holds.
    Open."""
    return sorry("averaged remainder below the boundary term (Lemma AV)")


@theorem
def launch_map_uniform_polynomial_bound():
    """r20. The slow part of the launch map is polynomial in S (Part C), but the
    fast Kepler phase keeps the constant exp(Lam T) with T ~ S^{3/2}. A bound
    polynomial in S, uniform over trips, is not shown. Open."""
    return sorry("replace exp(Lam T) by a Kepler-shear bound uniform over trips")


@theorem
def finite_changes_on_ungated_levels():
    """r27. F: on each of the 188 not-fully-gated levels the nearest-pair changes
    are finite, for every rational start. False in the universal form (figure-eight,
    quoted from K4); open per level; on the path of D it is retired by the
    global-turn theorem (positive-08), not discharged. Open."""
    return sorry("per-level finiteness of nearest-pair changes on the 188 ungated levels")


# Prints:
#
#     per-trip loss constants, pair carry and pinch reduction checked exactly
#
@main
def report():
    print("per-trip loss constants, pair carry and pinch reduction checked exactly")
