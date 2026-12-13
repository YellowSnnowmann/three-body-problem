"""Lemma b4-m1-margin-c8-l1-l2-l3-launch-chain (v2): the launch chain of the class-L rows, with
the wrapping rate derived, the margin Lipschitz proved directly (no mean value theorem), and a
precise obstruction showing completeness does NOT shrink class L.

Residual m1-margin-r30. Feeds the class-L rows P1.LAUNCH, S2.NEXT_LAUNCH, M1.REENTRY_LAUNCH of the
t1-hypothesis-ledger. This supersedes the v1 files of the same stem.

What changed from v1 (five named sorries -> three), and why:
- v1 imported the margin Lipschitz from s2-exit-margin-lipschitz, keeping a `mean value inequality`
  sorry. Here the ball-Lipschitz bound for every margin slot is PROVED DIRECTLY from elementary
  inequalities between two points (reverse triangle, triangle inequality, AM-GM, Cauchy-Schwarz),
  with no mean value theorem and no convexity (Part 3, the same route as the sibling leaf
  b4-a-admission-launch-chain, which this leaf joins as an independent parallel). This removes the
  `mean_value_inequality_on_a_convex_box` sorry.
- v1 kept `interval_newton_locates_the_crossing_time` as a sorry. Here the crossing is reached by
  chemlean's `happens` (the monotone forward crossing) and its uniqueness follows from strict
  monotonicity (Part 4). This removes that sorry too.
- The wrapping rate of the routine's OWN augmented field is derived (Part 2); the v1 correction of
  the sibling leaf b4-m1-margin-local-07 (whose v-row constant omits a factor 2) is kept, and its
  numerical evidence is replaced by a reproducible one.

What is NEW here that is not a repeat:
- Part 5 states a precise OBSTRUCTION: L1's completeness (recognition) needs a strict gap floor
  g* > d on the true image over the window, and for a launch chain that window is the excursion
  between two outward crossings. Admission certifies the OSCULATING pair floor at the crossing
  instant, a quantity distinct from the current H-box gap -- it does NOT bound the excursion's
  future minimum gap. b4-m1-margin-a2 states this exactly (its compact-phase clause (i-c) is
  "separate and is the S2 obligation", "not implied by the launch margins"). So v1's step "an
  admitted excursion has a strict gap floor g* > d by a2" is UNWARRANTED, and the claimed shrink
  of class L to a one-step L1'+L2' is conditional on the S1/S2 excursion floor (a DR/peri input),
  not on admission. Class L is therefore relocated, not shrunk. This is proved as far as it can be
  by an exact rational witness that H-box (current gap) does not bound the pair floor.

Joins made by reading, not checked by this program (repeated in the .md):
- The constraint algebra of Part 1 is checked; that a lift on c = 0 projects to the true
  collision-free three-body flow is L1's reading, used as a hypothesis.
- |r|, |v|, |r x v| for a Jacobi pair are linear in the state z with row norm c <= sqrt 2; the
  vector assembly of the cross-product bound and of |z(t)-z'| <= F|t-t'| is by hand; the program
  checks the scalar ingredients.
- The five margin slots j_0, j_ab, j_R and their thresholds are those of s2-exit-margin-lipschitz.
- The named sorries at the end are the genuinely analytic facts: Picard-Lindelof existence and
  inclusion on a convex box, the Lagrange remainder of the vector Taylor step, and the completeness
  of the validated enclosure search. For a CONCRETE box these are supplied, machine-checked, by
  chemlean's own `reaches` rule (Taylor models + Lohner + outward rounding; docs/specs/orbits.md,
  read), which is why they are not extra axioms of the repository. For the general symbolic
  statement they stay named.

No float is used in any theorem. The one numeric line in the .md is an exact rational check, marked
as computed evidence, and enters no theorem.
"""

from chemlean import *

# =============================================================================================
# Part 1. The augmented polynomial field, and its invariant constraint
# =============================================================================================
# w = x_i - x_j, z = v_i - v_j, rho meant to be 1/|w|:
#   x_i' = v_i,   v_i' = sum_j m_j rho_ij^3 (x_j - x_i),   rho_ij' = -rho_ij^3 (w_ij . z_ij).
rho, w1, w2, w3, z1, z2, z3 = (unknown(x) for x in ("rho", "w1", "w2", "w3", "z1", "z2", "z3"))


@theorem
def the_inverse_gap_constraint_is_invariant_in_space():
    """c = rho^2 |w|^2 - 1 has c' = -2 rho^2 (w.z) c. So c = 0 at one time gives |w|^2 = 1/rho^2 > 0
    at every time: a lift that starts on the constraint never collides."""
    wz = w1 * z1 + w2 * z2 + w3 * z3
    Nw = w1**2 + w2**2 + w3**2
    rp = -(rho**3) * wz
    cp = 2 * rho * rp * Nw + rho**2 * 2 * wz
    cc = rho**2 * Nw - 1
    return show(cp == -2 * rho**2 * wz * cc)


# =============================================================================================
# Part 2. The wrapping rate of the augmented interval Jacobian: entry bounds, row sums, Gronwall
# =============================================================================================
# On a box with every gap in [d, Delta] (so 0 < rho d <= 1) and every relative speed |z| <= V.
d, Delta, V = unknown("d"), unknown("Delta"), unknown("V")
mm = unknown("mm")
W = [unknown(s) for s in ("Wa", "Wb", "Wc")]  # |w_a| components, |w|^2 <= Delta^2
Z = [unknown(s) for s in ("Za", "Zb", "Zc")]  # |z_a| components, |z|^2 <= V^2


@theorem
def a_mass_entry_of_the_velocity_block_is_bounded():
    """d v_i'/d x_j = m_j rho^3 I, entry norm m_j rho^3 <= m_j / d^3, since rho d <= 1."""
    with given(rho > 0, d > 0, rho * d <= 1, mm >= 0):
        return show((mm * rho**3) ** 2 * d**6 <= mm**2)


@theorem
def a_velocity_to_rho_entry_is_bounded():
    """d v_i'/d rho_ij = 3 m_j rho^2 (x_j - x_i), norm <= 3 m_j Delta / d^2."""
    W2 = W[0] ** 2 + W[1] ** 2 + W[2] ** 2
    with given(
        rho > 0, d > 0, rho * d <= 1, Delta >= 0, mm >= 0, Delta**2 >= W2, rho**4 * d**4 <= 1
    ):
        return show(
            (
                (3 * mm * rho**2 * W[0]) ** 2
                + (3 * mm * rho**2 * W[1]) ** 2
                + (3 * mm * rho**2 * W[2]) ** 2
            )
            * d**4
            <= (3 * mm * Delta) ** 2
        )


@theorem
def a_rho_to_velocity_entry_is_bounded():
    """d rho_ij'/d v_i = -rho^3 w_ij, norm rho^3 |w| <= Delta / d^3."""
    W2 = W[0] ** 2 + W[1] ** 2 + W[2] ** 2
    with given(rho > 0, d > 0, rho * d <= 1, Delta >= 0, Delta**2 >= W2):
        return show(
            ((rho**3 * W[0]) ** 2 + (rho**3 * W[1]) ** 2 + (rho**3 * W[2]) ** 2) * d**6 <= Delta**2
        )


@theorem
def a_rho_to_position_entry_is_bounded():
    """d rho_ij'/d x_i = -rho^3 z_ij, norm rho^3 |z| <= V / d^3."""
    Z2 = Z[0] ** 2 + Z[1] ** 2 + Z[2] ** 2
    with given(rho > 0, d > 0, rho * d <= 1, V >= 0, Z2 <= V**2):
        return show(
            ((rho**3 * Z[0]) ** 2 + (rho**3 * Z[1]) ** 2 + (rho**3 * Z[2]) ** 2) * d**6 <= V**2
        )


@theorem
def the_dot_product_square_is_at_most_its_norm_product():
    """(w.z)^2 <= |w|^2 |z|^2, by completing the square (the Lagrange identity), proved here."""
    W2 = W[0] ** 2 + W[1] ** 2 + W[2] ** 2
    Z2 = Z[0] ** 2 + Z[1] ** 2 + Z[2] ** 2
    dot = W[0] * Z[0] + W[1] * Z[1] + W[2] * Z[2]
    cross2 = (
        (W[1] * Z[2] - W[2] * Z[1]) ** 2
        + (W[2] * Z[0] - W[0] * Z[2]) ** 2
        + (W[0] * Z[1] - W[1] * Z[0]) ** 2
    )
    return show(W2 * Z2 - dot**2 == cross2) and show(cross2 >= 0)


@theorem
def the_dot_product_square_is_at_most_Delta_squared_V_squared():
    """(w.z)^2 <= |w|^2 |z|^2 <= Delta^2 V^2 on the box: the input of the diagonal entry bound."""
    W2 = W[0] ** 2 + W[1] ** 2 + W[2] ** 2
    Z2 = Z[0] ** 2 + Z[1] ** 2 + Z[2] ** 2
    dot = W[0] * Z[0] + W[1] * Z[1] + W[2] * Z[2]
    cross2 = (
        (W[1] * Z[2] - W[2] * Z[1]) ** 2
        + (W[2] * Z[0] - W[0] * Z[2]) ** 2
        + (W[0] * Z[1] - W[1] * Z[0]) ** 2
    )
    lag = show(W2 * Z2 - dot**2 == cross2)
    with given(Delta**2 >= W2, Z2 <= V**2, Delta >= 0, V >= 0):
        return show(dot**2 <= Delta**2 * V**2, using=[lag])


@theorem
def the_rho_diagonal_entry_is_bounded():
    """d rho_ij'/d rho_ij = -3 rho^2 (w.z), magnitude <= 3 Delta V / d^2, from
    (w.z)^2 <= Delta^2 V^2 and rho^4 d^4 <= 1."""
    dot = W[0] * Z[0] + W[1] * Z[1] + W[2] * Z[2]
    with given(
        rho > 0,
        d > 0,
        rho * d <= 1,
        Delta >= 0,
        V >= 0,
        rho**4 * d**4 <= 1,
        dot**2 <= Delta**2 * V**2,
    ):
        return show((3 * rho**2 * dot) ** 2 * d**4 <= (3 * Delta * V) ** 2)


m2, m3, rho2, rho3 = unknown("m2"), unknown("m3"), unknown("rho2"), unknown("rho3")


@theorem
def the_velocity_row_sum_is_twice_the_mass_over_d_cubed_plus_the_coupling():
    """For body i, with the two others of masses m2, m3 and inverse gaps rho2, rho3 (rho_t d <= 1),
    the absolute max-norm row sum of the v-block obeys

        row_v <= 2 (m2 + m3) / d^3 + 3 (m2 + m3) Delta / d^2.

    The first term double-counts the diagonal -S_i and the off-diagonal +m_j rho^3 (both signs of
    the same row); this factor 2 is what the sibling b4-m1-margin-local-07 omits. Using
    M - m_i <= M = m2 + m3 for the worst body gives Lambda_v = 2 M / d^3 + 3 M Delta / d^2."""
    Wa, Wb = W[0], W[1]
    with given(
        m2 >= 0,
        m3 >= 0,
        rho2 > 0,
        rho3 > 0,
        d > 0,
        Delta >= 0,
        rho2 * d <= 1,
        rho3 * d <= 1,
        Wa >= 0,
        Wb >= 0,
        Wa <= Delta,
        Wb <= Delta,
        rho2**2 * d**2 <= 1,
        rho3**2 * d**2 <= 1,
    ):
        lhs = 2 * (m2 * rho2**3 + m3 * rho3**3) + 3 * (m2 * rho2**2 * Wa + m3 * rho3**2 * Wb)
        rhs = 2 * (m2 + m3) / d**3 + 3 * (m2 + m3) * Delta / d**2
        return show(lhs * d**3 <= rhs * d**3)


@theorem
def the_rho_row_position_velocity_coupling_is_bounded():
    """The position and velocity entries of the rho row are 2 rho^3 |z|_1 and 2 rho^3 |w|_1. With
    |z|_1 <= 2V and |w|_1 <= 2Delta (D <= 3) and rho^3 d^3 <= 1, both are at most
    4 (V + Delta)/d^3."""
    L1z, L1w = unknown("L1z"), unknown("L1w")
    with given(
        rho > 0,
        d > 0,
        rho * d <= 1,
        V >= 0,
        Delta >= 0,
        rho**3 * d**3 <= 1,
        L1z >= 0,
        L1w >= 0,
        L1z <= 2 * V,
        L1w <= 2 * Delta,
    ):
        return show(2 * rho**3 * (L1z + L1w) * d**3 <= 4 * (V + Delta))


@theorem
def the_width_obeys_gronwall_with_the_augmented_rate():
    """If a width g grows at most by the augmented rate L_F and gains C per unit time from the
    Taylor remainder (g' <= L_F g + C), then g(t) <= e^{L_F t} g(0) + (C/L_F)(e^{L_F t} - 1).
    This is the drift step (chemlean rule `gronwall`) that turns the routine's per-step error into a
    bound on the true orbit."""
    g, Lg, Cg = unknown("g"), unknown("Lg"), unknown("Cg")
    g0, Eg, Wg = unknown("g0"), unknown("Eg"), unknown("Wg")
    return gronwall(
        g,
        [(g, Lg * g + Cg)],
        grows_by=Lg,
        adds=Cg,
        starts_below=g0,
        growth=Eg,
        total=Wg,
    )


# =============================================================================================
# Part 3. The margin is ball-Lipschitz, proved directly (no mean value theorem, no convexity)
# =============================================================================================
# Slots: j_0 = E_pair - E - theta_E with E_pair = n|v|^2/2 - k/|r|; j_ab = |r_ab x v_ab|^2/(2 kappa)
# - theta_ab; j_R = dist(|Y|, Sigma_A) - theta_R. E and the thresholds are fixed constants, so each
# slot differs between z and z' by the same function as the quantity named. |dz| is |z - z'|.

# 3a. reverse triangle for squares: |x^2 - y^2| <= (x + y)|x - y| for x, y >= 0.
x, y = unknown("x"), unknown("y")


@theorem
def reverse_triangle_for_squares():
    with given(x >= 0, y >= 0):
        return show(abs(x**2 - y**2) <= (x + y) * abs(x - y))


# 3b. speed square: |v1^2 - v2^2| <= 2 V |v1 - v2| when |v1|, |v2| <= V.
v1, v2 = unknown("v1"), unknown("v2")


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


# 3c. inverse distance: |1/r1 - 1/r2| <= |r1 - r2| / d^2 when r1, r2 >= d > 0.
r1, r2 = unknown("r1"), unknown("r2")


@theorem
def the_inverse_distance_is_lipschitz_above_the_gap_floor():
    with given(r1 >= d, r2 >= d, d > 0):
        return show(abs(1 / r1 - 1 / r2) <= abs(r1 - r2) / d**2)


# 3d. scale by a nonnegative constant k, then the two halves of the E_pair slot.
k, n = unknown("k"), unknown("n")


@theorem
def a_nonnegative_scale_survives_the_absolute_value():
    with given(k >= 0, r1 > 0, r2 > 0):
        return show(abs(k * (1 / r1 - 1 / r2)) == k * abs(1 / r1 - 1 / r2))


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


# 3e. the triangle inequality combines the two halves into the E_pair slot bound.
P, Q, a, b = unknown("P"), unknown("Q"), unknown("a"), unknown("b")


@theorem
def the_triangle_inequality_combines_two_slot_bounds():
    """|P - Q| <= |P| + |Q| <= a + b when |P| <= a and |Q| <= b: the E_pair slot bound
    |Delta E_pair| <= n V |dv| + (k/d^2)|dr|."""
    with given(abs(P) <= a, abs(Q) <= b, a >= 0, b >= 0):
        return show(abs(P - Q) <= a + b, using=[abs(P - Q) <= abs(P) + abs(Q)])


# 3f. AM-GM and two-term Cauchy-Schwarz, for the bilinear cross-product term.
s1, s2 = unknown("s1"), unknown("s2")


@theorem
def the_product_of_the_two_parts_is_at_most_half_the_sum_of_squares():
    return show(s1 * s2 <= (s1**2 + s2**2) / 2)


@theorem
def the_two_term_cauchy_schwarz():
    with given(Delta >= 0, V >= 0, s1 >= 0, s2 >= 0):
        return show(
            Delta * s2 + V * s1 <= sqrt(Delta**2 + V**2) * sqrt(s1**2 + s2**2),
            using=[(Delta * s2 - V * s1) ** 2 >= 0],
        )


# 3g. floor slot: reverse triangle reduces |Delta |r x v|^2| to the cross-product difference.
G1, G2, w1b, w2b = unknown("G1"), unknown("G2"), unknown("w1b"), unknown("w2b")


@theorem
def the_floor_slot_reduces_to_the_cross_product_difference():
    with given(
        w1b <= Delta * V,
        -w1b <= Delta * V,
        w2b <= Delta * V,
        -w2b <= Delta * V,
        Delta >= 0,
        V >= 0,
        w1b**2 == G1,
        w2b**2 == G2,
    ):
        return show(abs(G1 - G2) <= 2 * Delta * V * abs(w1b - w2b))


# 3h. floor Lipschitz assembly.
c, wball, dz, dG, dw = [unknown(s) for s in ("c", "wball", "dz", "dG", "dw")]


@theorem
def the_floor_lipschitz_constant_assembles():
    """dw is |r1 x v1 - r2 x v2|. From the bilinearity of the cross product,
    dw <= c sqrt(Delta^2+V^2) dz + (c^2/2) wball dz. Then |Delta G| <= L_floor dz with
    L_floor = 2 Delta V (c sqrt(Delta^2+V^2) + (c^2/2) wball), the ball-radius Lipschitz constant of
    the floor slot. Dividing by 2 kappa_ab gives the slot constant."""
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


# 3i. the R slot is 1-Lipschitz, and a lower bound on every slot bounds the margin.
YR1, YR2, SR = unknown("YR1"), unknown("YR2"), unknown("SR")


@theorem
def the_R_slot_is_one_lipschitz():
    """|dist(YR1, {SR}) - dist(YR2, {SR})| <= |YR1 - YR2|, so L_R = 1."""
    with given(YR1 >= 0, YR2 >= 0, SR >= 0):
        return show(abs(abs(YR1 - SR) - abs(YR2 - SR)) <= abs(YR1 - YR2))


j1, j2, j3, j4, j5 = [unknown(n) for n in ("j1", "j2", "j3", "j4", "j5")]
u1 = unknown("u1")


@theorem
def a_lower_bound_on_every_slot_is_a_lower_bound_on_the_margin():
    with given(j1 >= u1, j2 >= u1, j3 >= u1, j4 >= u1, j5 >= u1):
        return show(min(j1, j2, j3, j4, j5) >= u1)


# =============================================================================================
# Part 4. The admission test, the crossing radius, and the crossing (existence and uniqueness)
# =============================================================================================
mu_c, Lj, rr, uu, mu_z = [unknown(s) for s in ("mu_c", "Lj", "rr", "uu", "mu_z")]


@theorem
def a_centre_margin_beyond_the_inflated_loss_is_admission():
    """With mu the margin vector and L_j its ball-Lipschitz constant, the box/ball lemma gives
    mu(z*) >= mu(c) - L_j r at the crossing state z*. So mu(c) - L_j r >= u' > 0 and rho(z*) = 0 put
    z* in A_{u'}."""
    with given(Lj >= 0, rr >= 0, mu_z >= mu_c - Lj * rr, mu_c - Lj * rr >= uu, uu > 0):
        return show(mu_z >= uu) and show(mu_z > 0)


w_c, F_c, rho_c, tau_c = unknown("w_c"), unknown("F_c"), unknown("rho_c"), unknown("tau_c")


@theorem
def the_crossing_radius_carries_the_flown_term():
    """L2's corrected point case: r = w + F (|rho(c)| + w)/tau. The radius minus the enclosure w is
    the distance flown F |t* - t'|, bounded by F (|rho(c)| + w)/tau via transversality."""
    with given(tau_c > 0):
        r = w_c + F_c * (rho_c + w_c) / tau_c
        return show(r - w_c == F_c * (rho_c + w_c) / tau_c) and show(
            tau_c * (r - w_c) == F_c * (rho_c + w_c)
        )


g, gd, g0 = unknown("g"), unknown("gd"), unknown("g0")


@theorem
def the_crossing_is_reached_when_the_section_function_rises():
    """g' >= tau > 0 from g0 < 0: the goal g >= 0 is reached. This is the forward crossing of the
    section function (chemlean rule `happens`), replacing interval-Newton-existence as a sorry."""
    with given(g0 < 0, tau_c > 0):
        return happens(g >= 0, [(g, gd)], counts_down=-g, by=tau_c, throughout=[gd >= tau_c])


@theorem
def a_strictly_rising_section_function_has_at_most_one_zero():
    """If g(t2) - g(t1) >= tau(t2 - t1) with tau > 0 and t2 > t1, then g(t1) = 0 forces g(t2) > 0:
    the crossing in the window is unique."""
    t1, t2, g1, g2 = [unknown(n) for n in ("t1", "t2", "g1", "g2")]
    with given(tau_c > 0, t2 > t1, g2 - g1 >= tau_c * (t2 - t1), g1 == 0):
        return show(g2 > 0)


# =============================================================================================
# Part 5. The finite chain for P1.LAUNCH, and the precise obstruction
# =============================================================================================
nn, tt, dt, tau0 = unknown("nn"), unknown("tt"), unknown("dt"), unknown("tau0")


@theorem
def a_chain_of_launches_takes_at_least_n_tau0():
    """Each step admits one launch and moves time forward by at least tau0 > 0. After k steps:
    k launches admitted, time >= k tau0. The bookkeeping half of P1.LAUNCH (L3)."""
    with given(tau0 > 0):
        return repeats(
            [(nn, nn + 1), (tt, tt + dt)],
            start=[(nn, 0), (tt, 0)],
            keeps=[tt >= nn * tau0, nn >= 0],
            new=[dt],
            each=[dt >= tau0],
        )


s, h = unknown("s"), unknown("h")


@theorem
def a_chain_length_is_not_bounded_by_the_time_it_reaches():
    """With trip times tau_n = 2^-n, n steps reach only s_n < 2, so a finite end time does not bound
    k. k is part of the witness, not a function of time alone."""
    return repeats(
        [(s, s + h), (h, h / 2)],
        start=[(s, 0), (h, 1)],
        keeps=[s + 2 * h == 2, h > 0, s < 2],
    )


# The obstruction witness: a bound Kepler pair with current gap above d but pair floor below d.
kO, eO, qO, QO, h2O = [unknown(n) for n in ("kO", "eO", "qO", "QO", "h2O")]
dO = unknown("dO")


@theorem
def the_obstruction_state_is_a_bound_kepler_pair():
    """kappa = 1, eps = -1/2, pericentre q = 1/2, apocentre Q = 3/2: both turning points satisfy the
    energy-spin relation h^2 = 2 kappa x + 2 eps x^2 with h^2 = 3/4. A genuine bound Kepler pair."""
    with given(kO == 1, eO == -1 / 2, qO == 1 / 2, QO == 3 / 2, h2O == 3 / 4):
        return (show(h2O == 2 * kO * qO + 2 * eO * qO**2)) and (
            show(h2O == 2 * kO * QO + 2 * eO * QO**2)
        )


@theorem
def the_gap_hypothesis_does_not_bound_the_pair_floor():
    """At the apocentre the current gap is Q = 3/2 >= 1 = d, so the H-box holds there, but the pair
    floor (the osculating pericentre bound) is h^2/(2 kappa) = 3/8 < 1 = d. So a state in the H-box
    can have a NEGATIVE pair-floor slot j_ab = floor - d = -5/8 < 0 <= u'. H-box does not bound the
    excursion floor. Hence admission (launch margins >= u) is strictly weaker than the compact-phase
    gap floor L1's completeness needs: the step "admitted => strict floor" is unwarranted."""
    with given(kO == 1, h2O == 3 / 4, QO == 3 / 2, dO == 1, uu > 0):
        return (
            (show(h2O / (2 * kO) < dO))
            and (show(dO <= QO))
            and (show(h2O / (2 * kO) - dO < 0))
            and (show(h2O / (2 * kO) - dO < uu))
        )


# =============================================================================================
# Part 6. The three genuinely analytic facts, held as named sorries
# =============================================================================================
@theorem
def picard_a_priori_enclosure_gives_existence_and_inclusion():
    """If Z + [0,h] F(B) is inside the convex box B, inside {gaps >= d > 0}, then the flow of the
    augmented field from any lift on the constraint in Z exists on [0,h], is unique, and stays in B.
    (Banach on C([0,h],B) with a weighted norm.) Textbook; not read here. For a concrete box this is
    supplied, machine-checked, by chemlean's `reaches` rule (Taylor models + Lohner)."""
    return sorry("picard_a_priori_enclosure_gives_existence_and_inclusion")


@theorem
def lagrange_remainder_encloses_the_taylor_step():
    """y_c(t+s) = sum_{j<p} s^j y_c^(j)(t)/j! + s^p y_c^(p)(xi_c)/p!, xi_c in [t,t+s], each
    y_c^(j) = F_{j,c}(y) a fixed polynomial of the augmented state. Textbook; not read here."""
    return sorry("lagrange_remainder_encloses_the_taylor_step")


@theorem
def validated_enclosure_convergence():
    """Completeness for one window on the augmented field, with the wrapping rate L_F of Part 2.
    Fix an exact rational start on the constraint. Suppose the true image has all gaps >= g* > d on
    [0,T]. Then for every eta > 0 there are p, hmax, hmin such that the routine succeeds, and every
    accepted box has width <= exp((L_F + eta) s_k) C h^p s_k. The constant C (a sup bound of the F_j
    on a neighbourhood of the compact true image) is not derived. Textbook; not read here. This is
    the ONLY remaining content of L1 completeness, and Part 5 shows its hypothesis (a strict gap
    floor on the excursion) is NOT supplied by launch admission: completeness relocates class L, it
    does not shrink it to a mechanical step."""
    return sorry("validated_enclosure_convergence")


# Prints:
#
#     done
@main
def run():
    print("done")
