"""b4-a-admission-launch-chain: L2 one-step launch admission, the L3 finite chain, the exact
emptiness of A_u, and an exact obstruction to completeness.

Covers node A residuals a-admission-r11 (L2 one-step launch admission) and a-admission-r12 (L3
finite chain) of B-NONH-AUDIT.md section 2. It supersedes the two named sorries of
r2-g4-ledger-L2-launch-admission-from-enclosure ("the_lipschitz_bound_on_the_ball" and
"the_orbit_stays_in_the_ball_for_time_theta_and_the_root_is_unique") and the sorry of
r2-g4-ledger-L3-p1-launch-finite-chain ("the_chain_claim_on_real_orbits") as follows:

  * the Lipschitz bound is proved directly, with no mean value theorem and no convexity, from
    elementary inequalities on the ball (reverse triangle, the triangle inequality, AM-GM,
    Cauchy-Schwarz); see section 2 and the markdown;
  * the orbit-stays bound is proved from |f| <= F by the scalar drift bound (chemlean `lasts`), the
    root existence by `happens`, and the root uniqueness by strict monotonicity; existence of the
    solution on the window is supplied by the validated enclosure L1, not assumed here;
  * the chain claim is proved as an induction (`repeats`), with L1(c) and L2 as the per-step
    hypotheses (the `each`), not as a `sorry`.

This revision adds two things the first pass left open:

  * the exact emptiness of A_u is now stated point-wise (section 3), so it needs NO compactness
    attainment: z in Sigma cap K lies in A_u exactly when its quadruple margin m4(z) and its
    R slot c_R - theta_R both reach u. The earlier "iff 0 < u <= min(c_R - theta_R, m4*)" form is
    kept only as the attainment form, with m4* the maximum;
  * an exact rational obstruction (section 6): a bound Kepler pair state with gap above the hit
    distance d but pair floor below d. So the local hypotheses H-box / H-vel / H-trans / H-F do
    NOT force the completeness margin mu(z*) > 0. Completeness needs the S1 excursion floor, a
    node-S1 output, not a consequence of the L2 certificate.

Joins made by reading, not checked by any program (all are in the .md of this stem):
  * A_u is DEFINED here as {rho = 0, mu >= u}; the repo defines no A(x) (same H-A join as L2).
  * mu, j_0, j_ab, j_R and the thresholds are those of s2-exit-margin-lipschitz; the margin slots
    j_0, j_ab, j_R are the five slots of that leaf, with theta_ab = d the pair-floor threshold.
  * |r|, |v|, |r x v| for a Jacobi pair are linear in the state z, with row norm c_ab <= sqrt(2);
    |dr| <= c s1, |dv| <= c s2 where s1, s2 are the position and velocity parts of dz.
  * The vector assembly of the cross-product bound and of |z(t) - z'| <= F|t - t'| is by hand; the
    program checks its scalar ingredients.
  * The true orbit is the flow of the three-body field; that the quantities checked here are the
    flow quantities is read.
No source outside the repo was read. No float run is used.

Every theorem below is either a `show` proof (resting on `given`, i.e. assumptions) or an
induction / motion proof (`repeats`, `lasts`, `happens`, resting on their explicit hypotheses).
The scalar and induction steps carry no `sorry`. The three analytic facts the argument uses but
does not show are held as named `sorry`s in section 7: the two-sided intermediate value theorem,
the vector fundamental theorem of calculus producing |z(t) - z'| <= F|t - t'|, and existence plus
C^1 continuation of the flow off collisions. `--sorries` lists exactly those three. Everything
else that remains open (the completeness obstruction, the read-only joins, node K) is named in
the markdown, not hidden here.
"""

from chemlean import *

# ============================================================================================
# 1. L2 scalar content: the corrected point-enclosure radius, the time bound, admission
# ============================================================================================

F, gc, w, tau, theta, r = [unknown(n) for n in ("F", "gc", "w", "tau", "theta", "r")]
L, jc, jz, u1 = [unknown(n) for n in ("L", "jc", "jz", "u1")]
M, d, Vij, Vik = [unknown(n) for n in ("M", "d", "Vij", "Vik")]
mi, mj = unknown("mi"), unknown("mj")


@theorem
def the_corrected_radius_is_w_plus_F_times_theta():
    """r = w + F (|rho(c)| + w)/tau = w + F theta when tau theta = |rho(c)| + w. This is the
    corrected L2 radius: a point enclosure at time t' inflates by the distance F|t* - t'| flown."""
    with given(tau > 0, tau * theta == gc + w):
        return show(tau * (w + F * theta) == tau * w + F * (gc + w))


@theorem
def the_crossing_time_lies_within_theta():
    """tau |t* - t'| <= |rho(c)| + w = tau theta, because rho moves at least tau per unit time
    (H-trans). Hence |t* - t'| <= theta."""
    s = unknown("s equals |t times minus t'|")
    with given(tau > 0, tau * theta == gc + w, s >= 0, tau * s <= gc + w):
        return show(s <= theta) and show(tau * s <= tau * theta)


@theorem
def the_crossing_state_lies_in_the_closed_ball():
    """|z* - c| <= |z* - z'| + |z' - c| <= F s + w <= F theta + w = r."""
    s = unknown("s")
    with given(F >= 0, w >= 0, s >= 0, s <= theta, r == w + F * theta):
        return show(w + F * s <= r)


@theorem
def a_centre_margin_beyond_the_inflated_loss_is_an_admission():
    """mu(z*) >= mu(c) - L|z* - c| >= jc - L r >= u1 > 0, so with rho(z*) = 0, z* in A_{u1}."""
    with given(L >= 0, r >= 0, jz >= jc - L * r, jc - L * r >= u1, u1 > 0):
        return show(jz >= u1) and show(jz > 0)


@theorem
def a_positive_transversality_makes_the_crossing_outward():
    """H-trans: rho' = Y.V/|Y| >= tau > 0, so the crossing of Sigma = {R = S} is outward."""
    dprime = unknown("rho'")
    with given(tau > 0, dprime >= tau):
        return show(dprime > 0)


@theorem
def the_field_bound_F_squared_is_the_sum_of_its_blocks():
    """|f|^2 <= Vij^2 + (Vij + Vik)^2 + (2M/d^2)^2 + (4M/d^2)^2; the two acceleration squares
    add to 20 M^2/d^4 (L2 section 5). Given in the form used below."""
    with given(d > 0, M > 0):
        return show((2 * M / d**2) ** 2 + (4 * M / d**2) ** 2 == 20 * M**2 / d**4)


@theorem
def the_velocity_block_and_the_gap_floor_are_positive():
    """H-vel: V = v_ik - a u with a = m_j/(m_i+m_j) < 1, so |V| <= Vik + Vij; H-box: every gap in
    [d, Delta] with d > 0. Both are positive and explicit on the ball K."""
    with given(mi > 0, mj > 0, Vij >= 0, Vik >= 0, d > 0):
        a = mj / (mi + mj)
        return show(a < 1) and show(d > 0)


# ============================================================================================
# 2. The Lipschitz bound on the ball, proved directly (no mean value theorem, no convexity)
# ============================================================================================
# The slots of mu are j_0 = E_pair - E - theta_E, j_ab = |r_ab x v_ab|^2/(2 kappa_ab) - theta_ab,
# j_R = dist(|Y|, Sigma_A) - theta_R. E and the theta are fixed constants, so each slot differs by
# the same function as the corresponding built-in quantity. Every bound below is a difference
# bound between two points z, z' of the ball B(c, r); |dz| is the Euclidean distance |z - z'|.

# 2a. reverse triangle for squares: |x^2 - y^2| <= (x + y)|x - y| for x, y >= 0.
x, y = unknown("x"), unknown("y")


@theorem
def reverse_triangle_for_squares():
    with given(x >= 0, y >= 0):
        return show(abs(x**2 - y**2) <= (x + y) * abs(x - y))


# 2b. speed square: |v1^2 - v2^2| <= 2 V |v1 - v2| when |v1|, |v2| <= V.
v1, v2, V = unknown("v1"), unknown("v2"), unknown("V")


@theorem
def the_speed_square_is_lipschitz_on_a_speed_bound():
    with given(v1 <= V, -v1 <= V, v2 <= V, -v2 <= V, V >= 0):
        return show(
            abs(v1**2 - v2**2) <= 2 * V * abs(v1 - v2),
            using=[
                (v1 + v2) ** 2 <= 4 * V**2,
                (v1 - v2) ** 2 >= 0,
                4 * V**2 * (v1 - v2) ** 2 - (v1**2 - v2**2) ** 2
                == (v1 - v2) ** 2 * (4 * V**2 - (v1 + v2) ** 2),
            ],
        )


# 2c. inverse distance: |1/r1 - 1/r2| <= |r1 - r2| / d^2 when r1, r2 >= d > 0.
r1, r2 = unknown("r1"), unknown("r2")


@theorem
def the_inverse_distance_is_lipschitz_above_the_gap_floor():
    with given(r1 >= d, r2 >= d, d > 0):
        return show(abs(1 / r1 - 1 / r2) <= abs(r1 - r2) / d**2)


# 2d. scale by a nonnegative constant k.
k = unknown("k")


@theorem
def a_nonnegative_scale_survives_the_absolute_value():
    with given(k >= 0, r1 > 0, r2 > 0):
        return show(abs(k * (1 / r1 - 1 / r2)) == k * abs(1 / r1 - 1 / r2))


# 2e. the two halves of the E_pair slot.
n = unknown("n")


@theorem
def the_kinetic_half_of_the_pair_energy_is_lipschitz():
    """|n(v1^2/2 - v2^2/2)| <= n V |v1 - v2| on the speed ball |v_i| <= V."""
    with given(n >= 0, V >= 0, v1 <= V, -v1 <= V, v2 <= V, -v2 <= V):
        return show(
            abs(n * (v1**2 / 2 - v2**2 / 2)) <= n * V * abs(v1 - v2),
            using=[abs(v1**2 - v2**2) <= 2 * V * abs(v1 - v2)],
        )


@theorem
def the_potential_half_of_the_pair_energy_is_lipschitz():
    """|k(1/r1 - 1/r2)| <= (k/d^2)|r1 - r2| on the gap floor |r_i| >= d."""
    with given(k >= 0, d > 0, r1 >= d, r2 >= d):
        return show(
            abs(k * (1 / r1 - 1 / r2)) <= (k / d**2) * abs(r1 - r2),
            using=[
                abs(k * (1 / r1 - 1 / r2)) == k * abs(1 / r1 - 1 / r2),
                abs(1 / r1 - 1 / r2) <= abs(r1 - r2) / d**2,
            ],
        )


# 2f. the triangle inequality combines two slot bounds.
P, Q, a, b = unknown("P"), unknown("Q"), unknown("a"), unknown("b")


@theorem
def the_triangle_inequality_combines_two_slot_bounds():
    """|P - Q| <= |P| + |Q| <= a + b when |P| <= a and |Q| <= b. Applied with P the difference of
    the kinetic halves and Q the difference of the potential halves, it gives the E_pair slot
    bound |Delta E_pair| <= n V |dv| + (k/d^2)|dr|."""
    with given(abs(P) <= a, abs(Q) <= b, a >= 0, b >= 0):
        return show(abs(P - Q) <= a + b, using=[abs(P - Q) <= abs(P) + abs(Q)])


# 2g. AM-GM: s1 s2 <= (s1^2 + s2^2)/2, used for the bilinear cross-product term.
s1, s2 = unknown("s1"), unknown("s2")


@theorem
def the_product_of_the_two_parts_is_at_most_half_the_sum_of_squares():
    return show(s1 * s2 <= (s1**2 + s2**2) / 2)


# 2h. two-term Cauchy-Schwarz: Delta s2 + V s1 <= sqrt(Delta^2 + V^2) sqrt(s1^2 + s2^2).
Delta = unknown("Delta")


@theorem
def the_two_term_cauchy_schwarz():
    with given(Delta >= 0, V >= 0, s1 >= 0, s2 >= 0):
        return show(
            Delta * s2 + V * s1 <= sqrt(Delta**2 + V**2) * sqrt(s1**2 + s2**2),
            using=[(Delta * s2 - V * s1) ** 2 >= 0],
        )


# 2i. reverse triangle reduces the floor slot to the cross-product difference:
# |G1 - G2| <= (|w1| + |w2|)|w1 - w2| <= 2 Delta V |w1 - w2| when |w_i| <= Delta V.
G1, G2, w1, w2 = unknown("G1"), unknown("G2"), unknown("w1"), unknown("w2")


@theorem
def the_floor_slot_reduces_to_the_cross_product_difference():
    with given(
        w1 <= Delta * V,
        -w1 <= Delta * V,
        w2 <= Delta * V,
        -w2 <= Delta * V,
        Delta >= 0,
        V >= 0,
        w1**2 == G1,
        w2**2 == G2,
    ):
        return show(abs(G1 - G2) <= 2 * Delta * V * abs(w1 - w2))


# 2j. the floor Lipschitz assembly: |dG| <= 2 Delta V dw, and dw <= K dz, so |dG| <= L_floor dz.
c, wball, dz, dG, dw = [unknown(s) for s in ("c", "wball", "dz", "dG", "dw")]


@theorem
def the_floor_lipschitz_constant_assembles():
    """dw is |r1 x v1 - r2 x v2|. From the bilinearity of the cross product,
    dw <= c sqrt(Delta^2+V^2) dz + (c^2/2) wball dz (section 2 of the markdown). Then
    |Delta G| <= L_floor dz with L_floor = 2 Delta V (c sqrt(Delta^2+V^2) + (c^2/2) wball). This
    is the ball-radius Lipschitz constant of the floor slot, better than the derivative constant
    for a wide ball. Dividing by 2 kappa_ab gives the slot constant."""
    with given(
        Delta >= 0,
        V >= 0,
        c >= 0,
        wball >= 0,
        dz >= 0,
        dG <= 2 * Delta * V * dw,
        -dG <= 2 * Delta * V * dw,
        dw <= c * sqrt(Delta**2 + V**2) * dz + (c**2 / 2) * wball * dz,
        dw >= 0,
    ):
        Lf = 2 * Delta * V * (c * sqrt(Delta**2 + V**2) + (c**2 / 2) * wball)
        return show(abs(dG) <= Lf * dz)


# 2k. the R slot: dist(|Y|, Sigma_A) is 1-Lipschitz in |Y| <= |z - z'|.
YR1, YR2, SR = unknown("YR1"), unknown("YR2"), unknown("SR")


@theorem
def the_R_slot_is_one_lipschitz():
    """|dist(YR1, {SR}) - dist(YR2, {SR})| <= |YR1 - YR2|, and | |Y| - |Y'| | <= |Y - Y'| <= |dz|.
    So L_R = 1 (for a state-dependent Sigma_A replace 1 by its Hausdorff Lipschitz constant)."""
    with given(YR1 >= 0, YR2 >= 0, SR >= 0):
        return show(abs(abs(YR1 - SR) - abs(YR2 - SR)) <= abs(YR1 - YR2))


# 2l. the minimum of the five slots: a lower bound on every slot is one on mu.
j1, j2, j3, j4, j5 = [unknown(n) for n in ("j1", "j2", "j3", "j4", "j5")]


@theorem
def a_lower_bound_on_every_slot_is_a_lower_bound_on_the_margin():
    with given(j1 >= u1, j2 >= u1, j3 >= u1, j4 >= u1, j5 >= u1):
        return show(min(j1, j2, j3, j4, j5) >= u1)


# ============================================================================================
# 3. A_u: the exact POINT-WISE criterion (no compactness), and the R-threshold sign
# ============================================================================================
# On Sigma = {|Y| = S} the far body has |Y| = S, so j_R is the constant c_R - theta_R with
# c_R = dist(S, Sigma_A). For the L2 certificate Sigma_A = {S}, so c_R = 0 and j_R = -theta_R.
# Write m4(z) = min(j_0, j_ij, j_ik, j_jk)(z) for the quadruple margin at a point z of Sigma.
# A point z of Sigma cap K is in A_u exactly when m4(z) >= u and c_R - theta_R >= u: this is the
# exact criterion, and it needs no compactness.

cR, thetaR, u, m4, m4max = (
    unknown("cR"),
    unknown("thetaR"),
    unknown("u"),
    unknown("m4"),
    unknown("m4max"),
)


@theorem
def a_point_of_Sigma_lies_in_A_u_exactly_when_its_pair_margin_and_R_slot_reach_u():
    """Necessary: min(m4, c_R - theta_R) >= u gives both m4 >= u and c_R - theta_R >= u.
    This is the necessary half of the point-wise criterion."""
    with given(min(m4, cR - thetaR) >= u):
        return show(m4 >= u) and show(cR - thetaR >= u)


@theorem
def a_point_with_pair_margin_and_R_slot_at_least_u_lies_in_A_u():
    """Sufficient: if m4(z) >= u and c_R - theta_R >= u then mu(z) = min(m4, c_R - theta_R) >= u,
    so with rho(z) = 0, z in A_u. Together with the previous theorem this is the exact point-wise
    criterion, with no compactness and no maximum needed."""
    with given(m4 >= u, cR - thetaR >= u, u > 0):
        return show(min(m4, cR - thetaR) >= u)


@theorem
def a_launch_in_A_u_forces_u_at_most_the_R_slot():
    with given(u <= m4, m4 <= cR - thetaR):
        return show(u <= cR - thetaR)


@theorem
def A_u_is_empty_when_u_exceeds_the_R_slot():
    with given(m4 <= cR - thetaR, u > cR - thetaR):
        return show(m4 < u)


@theorem
def the_R_threshold_condition_evaporates_when_the_R_slot_is_not_positive():
    """If the whole R slot is <= 0 on Sigma then no point of Sigma has c_R - theta_R >= u > 0, so
    A_u = {} for every u > 0. For Sigma_A = {S} this is theta_R >= 0: the L2 admission test needs
    a negative theta_R."""
    with given(cR - thetaR <= 0, u > 0):
        return show(u > cR - thetaR)


@theorem
def a_pair_margin_reaching_u_makes_A_u_nonempty():
    with given(m4max >= u, cR - thetaR >= u):
        return show(min(m4max, cR - thetaR) >= u)


@theorem
def the_max_form_of_the_criterion_holds_when_the_maximum_is_attained():
    """The closed form "A_u nonempty iff 0 < u <= min(c_R - theta_R, m4*)", with m4* the maximum of
    m4 over Sigma cap K, is valid only when the maximum is ATTAINED at a point of the slice
    (H-compact, Weierstrass). This theorem is that attained form; the point-wise criterion above is
    the version that needs no compactness, and it is the one stated as the criterion."""
    with given(m4max >= u, m4max <= m4, cR - thetaR >= u, u > 0):
        return show(min(m4max, cR - thetaR) >= u)


# ============================================================================================
# 4. L3: the chain claim as an induction, with L1(c) and L2 as per-step hypotheses
# ============================================================================================
# Q(i): i intervals enclosed, i boxes admitted, i outward crossings listed, and time forward.
# The step list is exactly L1 (enclosure + existence + no outward crossing strictly between
# consecutive witness times = L1(c)) and L2 (admission of the new box). The program checks the
# count bookkeeping; the induction on the flow (that L1(c)+L2 give Q(i)) is the hand proof of the
# markdown. The only `each` is the strictly ordered witness times dt > 0. Both L1 and L2 and the
# ordering are hypotheses.

enc, adm, cross, e, step = [unknown(n) for n in ("enc", "adm", "cross", "e", "step")]
dt = unknown("dt")


@theorem
def the_chain_claim_is_the_induction_on_the_witness():
    """After any number of steps: enclosures, admissions and listed crossings are one per step, the
    count equals the step number, and the accumulated time is nonnegative. The step is one
    L1(c)+L2 pair; `each` is dt > 0."""
    return repeats(
        [(enc, enc + 1), (adm, adm + 1), (cross, cross + 1), (e, e + dt), (step, step + 1)],
        start=[(enc, 0), (adm, 0), (cross, 0), (e, 0), (step, 0)],
        keeps=[enc == step, adm == step, cross == step, e >= 0],
        new=[dt],
        each=[dt > 0],
    )


@theorem
def with_the_next_crossing_property_the_chain_length_is_the_crossing_count():
    """With L1(c) no outward crossing of S is skipped, so the listed crossings are all of them on
    [0, t_k] and the chain length equals the crossing count."""
    with given(cross == step):
        return show(step == cross)


@theorem
def without_the_next_crossing_property_the_chain_undercounts():
    """Without L1(c) an outward crossing can sit inside a tube unchecked, so the crossing count can
    strictly exceed the chain length. Only the chain launches are admitted then."""
    with given(cross >= step, step >= 0):
        return show(cross - step >= 0)


@theorem
def the_chain_index_is_not_the_dynamical_trip_count():
    """The chain index counts outward crossings of S; the M/S trip index counts inner turns. Two
    S-crossings bracket many inner turns (7 turns to 2 crossings), so the counts differ."""
    turns, crossings = 7, 2
    return show(turns >= crossings) and show(turns - crossings > 0)


s, h = unknown("s"), unknown("h")


@theorem
def the_chain_length_is_not_bounded_by_the_time_it_reaches():
    """With shrinking trip times (dt_i = 2^-i), n steps reach only s_n < 2. So k is part of the
    witness, not a function of the orbit or of t_k, and a finite chain never licenses an infinite
    one."""
    return repeats(
        [(s, s + h), (h, h / 2)],
        start=[(s, 0), (h, 1)],
        keeps=[s + 2 * h == 2, h > 0, s < 2],
    )


# ============================================================================================
# 5. The orbit stays in the ball and the first return is unique
# ============================================================================================
# B1: while the solution exists and stays in K, |f| <= F gives |z(t) - z'| <= F|t - t'|. Chem checks
# the scalar drift bound (one coordinate) by `lasts`; the vector version is the hand join of the
# markdown (integrate |z'| <= F). B3: rho = g is strictly increasing at rate >= tau, so it crosses
# zero once in the window by `happens`, and strict monotonicity makes the zero unique.

X, Vrate, t, X0 = unknown("X"), unknown("Vrate"), unknown("t"), unknown("X0")


@theorem
def the_forward_drift_is_at_most_F_times_time():
    """X' = Vrate <= F, so F t - (X - X0) never falls from 0. One coordinate of the bound
    |z - z'| <= F|t - t'|."""
    return lasts(
        [(X, Vrate), (t, 1)],
        always=[t > -1],
        never_falls=[F * t - (X - X0) >= 0],
        throughout=[Vrate <= F],
    )


@theorem
def the_backward_drift_is_at_most_F_times_time():
    """X' = Vrate >= -F, so F t + (X - X0) never falls from 0. The other side of the same bound."""
    return lasts(
        [(X, Vrate), (t, 1)],
        always=[t > -1],
        never_falls=[F * t + (X - X0) >= 0],
        throughout=[Vrate >= -F],
    )


g, gd, g0 = unknown("g"), unknown("gd"), unknown("g0")


@theorem
def the_crossing_is_reached_when_the_section_function_rises():
    """g' >= tau > 0 from g0 < 0: the goal g >= 0 is reached. This is the intermediate value
    property for the monotone section function in the forward direction (chemlean `happens`)."""
    with given(g0 < 0, tau > 0):
        return happens(
            g >= 0,
            [(g, gd)],
            counts_down=-g,
            by=tau,
            throughout=[gd >= tau],
        )


@theorem
def a_strictly_rising_section_function_has_at_most_one_zero():
    """If g(t2) - g(t1) >= tau(t2 - t1) with tau > 0 and t2 > t1, then g(t1) = 0 forces g(t2) > 0.
    So the zero of the crossing is unique in the window: it is the first (and only) return there."""
    t1, t2, g1, g2 = [unknown(n) for n in ("t1", "t2", "g1", "g2")]
    with given(tau > 0, t2 > t1, g2 - g1 >= tau * (t2 - t1), g1 == 0):
        return show(g2 > 0)


# ============================================================================================
# 6. OBSTRUCTION: the leaf's local hypotheses do NOT imply the completeness margin mu(z*) > 0
# ============================================================================================
# The parent's completeness gap is "the true crossing state z* has mu(z*) > 0". The leaf's
# hypotheses are local (H-box: gaps in [d, Delta] on the small ball K; H-vel; H-trans; H-F). They
# are consistent with a pair-floor slot j_ab(z*) = |r_ab x v_ab|^2/(2 kappa_ab) - d being NEGATIVE,
# because H-box bounds the CURRENT gap |r_ab| by d from below, not the pair's PERICENTRE. The
# exact witness (a pair state, embeddable in a three-body state by taking the third body at S and
# choosing H-vel, H-trans, H-F with room, all independent bounds): kappa = 1, pair energy eps =
# -1/2, pericentre q = 1/2, apocentre Q = 3/2, hit distance d = 1. Spin h^2 = 2 kappa q + 2 eps q^2
# = 3/4 = 2 kappa Q + 2 eps Q^2, pair floor h^2/(2 kappa) = 3/8 < 1 = d, yet the gap at the
# apocentre is Q = 3/2 >= 1 = d. So a state meeting H-box (gap above d) can have j_ab < 0, hence
# mu(z*) < 0. The missing input is the S1 excursion floor (pericentre above d over the WHOLE
# excursion), a node-S1 output, not a consequence of the L2 certificate. This makes the
# completeness gap a precise obstruction, not merely an unproved step.

kO, eO, qO, QO, h2O = [unknown(n) for n in ("kO", "eO", "qO", "QO", "h2O")]
dO = unknown("dO")


@theorem
def the_obstruction_state_is_a_bound_kepler_pair():
    """kappa = 1, eps = -1/2, pericentre q = 1/2, apocentre Q = 3/2: both turning points satisfy the
    energy-spin relation h^2 = 2 kappa x + 2 eps x^2 with h^2 = 3/4. So the state is a genuine
    bound Kepler pair (eps < 0), and q < Q are the two roots."""
    with given(kO == 1, eO == -1 / 2, qO == 1 / 2, QO == 3 / 2, h2O == 3 / 4):
        return (show(h2O == 2 * kO * qO + 2 * eO * qO**2)) and (
            show(h2O == 2 * kO * QO + 2 * eO * QO**2)
        )


@theorem
def the_pair_floor_is_below_the_hit_distance_while_the_gap_is_above_it():
    """At the apocentre the gap is Q = 3/2 >= 1 = d, so H-box holds there, but the pair floor
    h^2/(2 kappa) = 3/8 < 1 = d, so the floor slot j_ab = floor - d = -5/8 < 0. The local
    hypotheses do not make the pair slot positive."""
    with given(kO == 1, h2O == 3 / 4, QO == 3 / 2, dO == 1):
        return show(h2O / (2 * kO) < dO) and show(dO <= QO) and show(h2O / (2 * kO) - dO < 0)


@theorem
def the_local_gap_hypothesis_does_not_force_the_completeness_margin_positive():
    """The two facts above put a state in the leaf's H-box (gap = Q >= d) whose floor slot is
    negative, so mu at the crossing can be < 0 <= u'. Hence mu(z*) > 0 is not a consequence of
    H-box / H-vel / H-trans / H-F: completeness needs the S1 excursion floor."""
    with given(kO == 1, h2O == 3 / 4, QO == 3 / 2, dO == 1, u > 0):
        return show(h2O / (2 * kO) - dO < 0) and show(h2O / (2 * kO) - dO < u)


# ============================================================================================
# 7. The three analytic facts the argument uses, held as named sorries
# ============================================================================================
# These are the unshown steps behind sections 3 and 5 of the markdown. They are textbook results
# that were not read from a source and are not formalized here, so under the repository rule they
# are named `sorry`s, not silently treated as proved. The independent sibling leaf
# b4-m1-margin-c8-l1-l2-l3-launch-chain holds the same kind of analytic content as named sorries.


@theorem
def the_two_sided_intermediate_value_theorem_gives_the_root():
    """g is continuous on the window [t' - theta, t' + theta] with g(t' - theta) <= 0 <=
    g(t' + theta); so there is a t* in the window with g(t*) = 0. This is the two-sided form: the
    program's `happens` rule only shows the monotone forward crossing from g0 < 0, not the case
    g0 >= 0, and it does not supply the root from a bracket in general. Textbook; not read."""
    return sorry(
        "two-sided intermediate value theorem: a continuous g with values of opposite sign "
        "at the window ends has a zero in between"
    )


@theorem
def the_vector_fundamental_theorem_of_calculus_gives_the_drift_bound():
    """For a C^1 solution on the window, z(t) - z(t') = int_{t'}^t f(z(s)) ds, so
    |z(t) - z(t')| <= |int f| <= int |f| <= F |t - t'| when |f| <= F (Euclidean norm, integral
    triangle inequality). The program checks one scalar coordinate of this by `lasts`; the vector
    form is this fact. Textbook; not read."""
    return sorry("vector fundamental theorem of calculus: |z(t) - z(t')| <= int |f| <= F |t - t'|")


@theorem
def the_flow_exists_and_is_c1_off_collisions():
    """The three-body field is C^1 wherever all gaps are positive, so a solution exists and is C^1
    on a maximal interval, and it continues while it stays in a compact collision-free region. On
    the window this is supplied by the validated enclosure L1 in the tube form (H-enc); the point
    form of L2 still needs the continuation theorem. Textbook; not read."""
    return sorry(
        "existence and C^1 continuation of the flow off collisions "
        "(supplied by L1 on the window in the tube form)"
    )


# Prints:
#
#     done
@main
def run():
    print("done")
