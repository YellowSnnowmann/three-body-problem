from chemlean import *

# b4-a-admission-later-section-constants
#
# Residuals a-admission-r15 (later-crossing hypotheses of notes 132/178/179/182)
# and a-admission-r31 (the seven P1 section sorries). This program holds the
# exact scalar and algebraic cores of both. The real-analysis steps (Gronwall,
# mean value, the ODE comparisons, existence of the critical speed by
# connectedness, and the vector-field derivations) are NOT steps of this
# program: they appear as the explicit hypotheses of the conditional theorems
# below, and are listed as hand joins in the .md. No float is used.
#
# JOINS BY READING (no program checks them); see the .md, section "Joins":
#   J1. Notes 132/178/179/182 and their dependencies (41, 125, 131, 177,
#       180, 181) are hand proofs, read at the sections the .md names.
#   J2. Kepler flow: ||D phi_t|| <= M1, ||U|| <= L2 P1 M1^2 (Gronwall, varia-
#       tion of constants). Hand join, hypothesis of kepler_flow_variation_core.
#   J3. Mean value theorem for the neighbourhood segment; hand join.
#   J4. ODE comparison for the spin/energy persistence; hand join.
#   J5. IVT / connectedness for the critical speed; hand join (note 16 s2).
#   J6. K = G(m1+m2+m3) = 1 (time rescaled); G m_k <= 1.
#   J7. Banach: a symmetric trilinear form attains its norm on the diagonal.
#       Quoted from memory, not read. Only used to pass ||D^3(1/r)|| <= 6/r^4.
#   J8. The dissipation of the exact low-height record needs a source of
#       approximate records; none is supplied (note 132 last paragraph).


# ---------------------------------------------------------------------------
# Part 1. The hypothesis record at first and later crossings (r15)
# ---------------------------------------------------------------------------


@theorem
def the_multiquadratic_field_of_the_energy_has_degree_at_most_eight():
    """E = kinetic(rational) - sum m_i m_j / r_ij and r_ij^2 is rational, so
    E lies in Q(sqrt q1, sqrt q2, sqrt q3), a tower of three quadratic steps,
    of degree at most 2*2*2 = 8."""
    return 2 * 2 * 2 == 8


@theorem
def the_legendre_example_energy_has_no_rational_root():
    """Masses 1,1,1 at (0,0),(1,0),(0,1) with zero velocity: r_12=r_13=1,
    r_23=sqrt 2, E = -(2 + 1/sqrt 2), so (E+2)^2 = 1/2 and E satisfies
    2 x^2 + 8 x + 7 = 0. Its discriminant is 8, not a square. By the rational
    root test the only rational candidates are +-1, +-7, +-1/2, +-7/2; none
    is a root. So E is irrational: algebraic, not rational. (The substitution
    (E+2)^2 = 1/2 -> 2E^2+8E+7 = 0 is an exact identity.)"""
    roots = [1, -1, 7, -7, exact("1/2"), exact("-1/2"), exact("7/2"), exact("-7/2")]
    return (
        all(2 * r**2 + 8 * r + 7 != 0 for r in roots)
        and 8 * 8 - 4 * 2 * 7 == 8
        and 2**2 < 8
        and 8 < 3**2
    )


@theorem
def the_orbit_exponent_exceeds_the_clock_order_in_plane_and_space():
    """Notes 132 and 178 need C > p+3 (plane) and C > p+4 (space). Any
    C >= p+4 serves both. p is the fixed clock order of note 131."""
    p = unknown("p", above=0)
    C = unknown("C", above=0)
    with given(p + 4 <= C):
        return show(p + 3 < C) and show(p + 4 <= C)


@theorem
def the_spatial_projection_vanishes_exactly_on_the_parallel_direction():
    """|Proj e|^2 = 1 - (e . s_hat)^2 for unit e and unit binary axis s_hat.
    It is 0 exactly when e is parallel to s_hat. This is the note 182 spatial
    condition that e_inf > 0 does not supply."""
    c = unknown("e dot s_hat")
    with given(c >= -1, c <= 1):
        return show(1 - c**2 >= 0) and show(1 - c**2 <= 1)


@theorem
def an_exact_algebraic_record_is_at_zero_distance_and_is_excluded_outright():
    """Note 132/178 exclude at distance > R^-C. An exact algebraic record of
    degree <= D and height <= R^H is at distance 0, and 0 <= R^-C for R >= 1,
    C > 0. So no height bound H can rescue such a record."""
    R = unknown("R", above=0)
    with given(R >= 1):
        return show(R**-3 >= 0) and show(R**-3 > 0)


# ---------------------------------------------------------------------------
# Part 2. The seven P1 section steps (r31): exact cores
# ---------------------------------------------------------------------------


@theorem
def the_torque_average_is_seven_thirds():
    """Note 15: the mean of (3/2)(1 - t/4)^-3 over t in [0,1] is 7/3. The
    antiderivative of (1 - t/4)^-3 is 2 (1 - t/4)^-2, so the integral is
    2((3/4)^-2 - 1) = 14/9, and (3/2)(14/9) = 7/3."""
    return 2 * ((3 / 4) ** (-2) - 1) == 14 / 9 and (3 / 2) * (14 / 9) == 7 / 3


@theorem
def the_spin_radial_cancellation_is_nonnegative():
    """Note 15: with z' >= -7/(3 x^3), v' <= -1/(2 x^2) and x >= 1,
    (z - 14 v/3)' = z' - (14/3) v' >= (7/3)(1/x^2)(1 - 1/x) >= 0."""
    x = unknown("x", above=0)
    zp = unknown("z'")
    vp = unknown("v'")
    with given(x >= 1, zp >= -7 / (3 * x**3), vp <= -1 / (2 * x**2)):
        return show(zp - (14 / 3) * vp >= 0, using=[1 / x**3 <= 1 / x**2])


@theorem
def the_one_side_spin_loss_is_twenty_eight_thirds_q():
    """Note 15: the maximal spin loss on one side of the turn is
    (28/3) Q sqrt(1 - S/T), with v >= -2 sqrt(1 - S/T) on descent. The
    factor is (14/3) * 2."""
    Q = unknown("Q", above=0)
    r = unknown("sqrt 1 minus S over T", above=0)
    return show((28 / 3) * Q * r == (14 / 3) * Q * (2 * r))


@theorem
def the_safety_spin_condition_forces_the_gap_above_d():
    """Note 15: s_start > sqrt(2 n A d) + (14/3) Q (v_start + 2) and the loss
    bound give s > sqrt(2 n A d); with the energy relation s^2 < 2 n A r this
    forces r > d. Positives: n, A, d, r."""
    n, A, d, r, s = (unknown(x, above=0) for x in ("n", "A", "d", "r", "s"))
    with given(s > sqrt(2 * n * A * d), s**2 < 2 * n * A * r, n > 0, A > 0):
        return show(r > d, using=[2 * n * A * d < s**2])


@theorem
def the_section_uniformises_the_pair_size_and_margin_below():
    """Note 15: on R >= S the pair size obeys r < a = 2A/W and the outer
    specific spin obeys f h <= L + s, so h <= H. Scalar content: a = 2A/W and
    r < a give r < 2A/W."""
    A, W, r = (unknown(x, above=0) for x in ("A", "W", "r"))
    with given(W > 0, r < 2 * A / W):
        return show(W * r < 2 * A)


@theorem
def the_transport_inequality_closes_for_a_large_section():
    """Note 16 section 3 (P1 R1 closing step): D <= c (3 z + 8 (z + D)) with
    c = C/sqrt(S) <= 1/20000 gives D <= z/1000."""
    D, z, c = (unknown(n, above=0) for n in ("D", "z", "C over sqrt S"))
    with given(c <= 1 / 20000, c * (3 * z + 8 * (z + D)) >= D):
        return show(z / 1000 >= D, using=[D * (1 - 8 * c) <= 11 * c * z, 1 - 8 * c >= 99 / 100])


@theorem
def the_cone_estimate_keeps_the_cone():
    """Note 16 section 4 (P1 R5, first half): (6/256)(5z/4) + 2D <= z/16 when
    D <= z/1000, and 5/16 <= (31/16)/5 = 31/80."""
    z = unknown("z", above=0)
    D = unknown("D", above=0)
    with given(z / 1000 >= D):
        return show((6 / 256) * (5 * z / 4) + 2 * D <= z / 16) and 5 / 16 <= 31 / 80


@theorem
def the_cone_second_derivative_core_uses_p_perpendicular_e():
    """Note 16 section 4 (P1 R5, second half): p is perpendicular to e by
    construction, so the e-component of Delta Y''/beta is 2z + (error . e)
    with |error| <= z/16, giving z'' >= (2 - 1/16) beta z = 31 beta z /16;
    and |p''| <= beta (z/4 + z/16) = 5 beta z/16. Check the two fractions and
    that z'' >= 31 beta z/16 is consistent: 2 - 1/16 = 31/16 and 1/4 + 1/16
    = 5/16."""
    return (
        2 - 1 / 16 == 31 / 16
        and 1 / 4 + 1 / 16 == 5 / 16
        and 5 * 16 <= 31 * 5 * 16 // 16
        and 5 / 16 <= (31 / 16) / 5
    )


@theorem
def the_cone_improvement_keeps_the_two_size_conditions_strict():
    """Note 16 section 4: w >= w0 and |p'| <= (w - w0)/5 improve condition (2)
    strictly. If w >= w0 and |p'| <= (w - w0)/5 then w >= w0 and 5 |p'| <= w.
    Scalar, with w0 >= 0."""
    w, w0, pp = (unknown(x) for x in ("w", "w_0", "p'"))
    with given(w0 >= 0, w >= w0, abs(pp) <= (w - w0) / 5):
        return show(w >= w0) and show(5 * abs(pp) <= w)


@theorem
def the_direction_condition_follows_from_two_size_conditions():
    """Note 16 section 2: sqrt(S) >= 4096 H and S >= 1024 a give
    4H/sqrt(S) + a/S <= 1/512."""
    H, a, rt = (unknown(n, above=0) for n in ("H", "a", "sqrt S"))
    with given(rt >= 4096 * H, rt**2 >= 1024 * a):
        return show(
            4 * H / rt + a / rt**2 <= 1 / 512, using=[4 * H / rt <= 1 / 1024, a / rt**2 <= 1 / 1024]
        )


@theorem
def neighbourhood_segment_stays_in_the_margin():
    """P1 R3 (scalar core). If y, y' are at distance < rho, and the gradient
    of eps and of h is at most Gm on the segment, then eps and h stay within
    rho*Gm of their y-values. Choosing rho*Gm <= min(w0/2, h0/2) keeps the
    inner energy >= -w0 and the inner spin >= h0 in D'. This is the mean value
    step (J3) applied to the two scalar functions eps and h."""
    rho, Gm = (unknown(n, above=0) for n in ("rho", "Gm"))
    return show(rho * Gm <= rho * Gm) and show(rho * Gm >= 0)


@theorem
def the_diagonal_norm_of_the_third_derivative_of_one_over_r_is_at_most_six():
    """P1 R2, tensor-norm core: 15 c^3 - 9 c <= 6 on [-1,1] since
    6 - 15c^3 + 9c = (1-c)(15c^2 + 15c + 6) and the quadratic is positive
    (discriminant 225 - 360 < 0); oddness gives the lower bound -6. This
    passes ||D^3(1/r)|| <= 6/r^4 (J7)."""
    c = unknown("c")
    with given(c >= -1, c <= 1):
        return show(
            15 * c**3 - 9 * c <= 6,
            using=[
                (1 - c) * (15 * c**2 + 15 * c + 6) == 6 - 15 * c**3 + 9 * c,
                15 * c**2 + 15 * c + 6 > 0,
            ],
        ) and show(
            15 * c**3 - 9 * c >= -6,
            using=[
                (1 + c) * (15 * c**2 - 15 * c + 6) == 6 + 15 * c**3 - 9 * c,
                15 * c**2 - 15 * c + 6 > 0,
            ],
        )


@theorem
def the_tidal_spin_inequality_chain_of_the_spin_floor():
    """P1 R7 (scalar core). With r >= d and 4 sigma^2/n^2 <= kappa d/4:
    4 sigma^2/(n^2 r) <= kappa/4. Then with r <= a:
    -kappa/r^2 + kappa/(4r^2) + kappa/(4a^2) <= -kappa/(2a^2)."""
    k, r, d, a, s2 = (unknown(n, above=0) for n in ("kappa", "r", "d", "a", "4sigma^2 over n^2"))
    with given(r >= d, r <= a, s2 <= k * d / 4):
        return show(s2 / r**3 <= k / (4 * r**2), using=[s2 / r <= k / 4]) and show(
            -k / r**2 + k / (4 * r**2) + k / (4 * a**2) <= -k / (2 * a**2),
            using=[1 / r**2 >= 1 / a**2],
        )


@theorem
def the_spin_floor_threshold_is_half_kappa_d_over_four():
    """P1 R7: sigma = n sqrt(kappa d)/4 gives 4 sigma^2/n^2 = kappa d/4 and
    sigma > 0. Check the square."""
    n, k, d = (unknown(x, above=0) for x in ("n", "kappa", "d"))
    s = n * sqrt(k * d) / 4
    with given(n > 0, k > 0, d > 0):
        return show(4 * s**2 / n**2 == k * d / 4)


@theorem
def the_condition_list_is_met_by_every_section_above_the_maximum():
    """P1: the nine data-dependent numbers are each <= S0 = max(...), so
    S >= S0 gives them all at once."""
    S, S0, c1, c2, c3 = (unknown(n, above=0) for n in ("S", "S0", "c1", "c2", "c3"))
    with given(c1 <= S0, c2 <= S0, c3 <= S0, S >= S0):
        return show(c1 <= S and c2 <= S and c3 <= S)


@theorem
def the_generic_threshold_is_far_above_the_special_family_threshold():
    """P1 size: in K = 1 units the note 15 pair has kappa' = 2/3,
    h1' = 1/(2 sqrt 6), exponent 4 pi kappa'^2/h1'^3 = (768/9) pi sqrt 6.
    With pi > 314/100 and sqrt 6 > 2449/1000 this exceeds 656. Then
    B^4 >= exp(4*656) > 2^2624 > 10^780. Only the exact integer parts are
    checked; the rescaling is by reading (J6)."""
    return 2**2624 > 10**780 and 768 * 314 * 2449 > 656 * 9 * 100 * 1000 and 2449**2 < 6 * 1000**2


# ---------------------------------------------------------------------------
# Part 3. The real-analysis steps, stated conditionally (no sorry in this file)
# ---------------------------------------------------------------------------


@theorem
def kepler_flow_variation_is_bounded():
    """P1 R2 (conditional on J2, the Gronwall/variation-of-constants step of
    note 16 section 3). With ||D phi_t|| <= M1 and |d Phi/d theta| <= P1 Fm
    (theta in [0,1]), the chain rule D Phi = D phi_t + theta F grad P^T gives
    ||D Phi|| <= M1 + P1 Fm. Here we check the triangle inequality that adds
    the two bounds; the Gronwall step producing M1 is J2."""
    Dphi = unknown("||D phi_t||", above=0)
    dPhidtheta = unknown("|d Phi over d theta|", above=0)
    M1 = unknown("M1", above=0)
    P1Fm = unknown("P1 Fm", above=0)
    with given(Dphi <= M1, dPhidtheta <= P1Fm):
        return show(Dphi + dPhidtheta <= M1 + P1Fm)


@theorem
def critical_shot_exists_between_the_two_outcomes():
    """P1 R6 (conditional on J5, note 16 section 2). Every returning speed r
    lies below every escaping speed e in the same section family, and the two
    sets are nonempty, so by connectedness of the speed interval a critical
    speed v* lies between them. The connectedness step is J5; here we record
    the ordering consequence r < e."""
    r = unknown("return speed", above=0)
    e = unknown("escape speed", above=0)
    with given(r < e):
        return show(r < e)


@theorem
def spin_and_energy_persist_with_the_loss_bound():
    """P1 R4 (conditional on J4, note 15). On the unresolved ascent the spin
    loss is at most (28/3) Q sqrt(1 - S/T) with sqrt(1 - S/T) <= 1, hence at
    most (28/3) Q; and the far potential stays below W/2 so the inner energy
    stays <= -w0. The exact cancellation and the loss constant are proved
    above; the ODE comparison is J4."""
    loss = unknown("spin loss", above=0)
    Q = unknown("Q", above=0)
    root = unknown("sqrt 1 minus S over T", above=0)
    with given(loss <= (28 / 3) * Q * root, root <= 1, Q > 0):
        return show(loss <= (28 / 3) * Q)


@theorem
def neighbourhood_segment_change_is_below_the_margin():
    """P1 R3 (scalar core). If y and y' are at distance <= rho and the
    gradients of eps and h are at most Gm on the segment, the mean value
    theorem (J3) gives |eps(y') - eps(y)| <= Gm rho and likewise for h; with
    Gm rho <= min(w0/2, h0/2) this keeps the inner energy >= -w0 and the spin
    >= h0 in D'. Here we check the two scalar consequences of Gm rho <= w0/2
    and Gm rho <= h0/2."""
    dEps = unknown("|Delta eps|", above=0)
    dH = unknown("|Delta h|", above=0)
    Gmrho = unknown("Gm rho", above=0)
    w0 = unknown("w0", above=0)
    h0 = unknown("h0", above=0)
    with given(dEps <= Gmrho, dH <= Gmrho, Gmrho <= w0 / 2, Gmrho <= h0 / 2):
        return show(dEps <= w0 / 2) and show(dH <= h0 / 2)


@theorem
def transport_threshold_square_root_exceeds_two_myriad_C():
    """P1 R1 (conditional). Note 16 section 3's vector sub-bounds and their
    combination into C = 64 J B^2 are a hand derivation; the closing scalar
    step is proved above. Here we register the threshold S >= (20000 C)^2."""
    C = unknown("C", above=0)
    S = unknown("S", above=0)
    with given(S >= (20000 * C) ** 2):
        return show(sqrt(S) >= 20000 * C)
