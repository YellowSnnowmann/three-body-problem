"""Scalar and algebraic checks for

    b4-p-parabolic-a5-section-admissibility-and-critical-shot  (escalation)

Companion markdown refines the single hypothesis H16 (notes 15 and 16) into six
named inputs HE, HR, HD, HS, HT, HU, proves HE, HR, HD and the never-turning spin
integral SL0 outright (elementary, no note 15/16 hand proof), and states the precise
obstruction for HS, HT, HU.  The connectedness argument for the critical shot (r13)
uses HS for collision-freeness of the whole family; SL0 covers only its never-turning
subset.  The analysis (energy conservation; the Jacobi angular momentum bound; the
pull-range geometry; the connectedness argument for the critical shot; the
integration of the radial speed) is hand-proved in the markdown.  No program
checks it.

Every theorem below is exact rational or polynomial arithmetic; there is no sorry.
Residual IDs covered: p-parabolic-r11, r12, r13, r14.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# HE. The energy band (r11, energy half).  Elementary.
# ---------------------------------------------------------------------------


@theorem
def the_pair_energy_stays_below_the_margin():
    """E <= -W, outer kinetic energy >= 0, far potential >= -W/2 give
    E_pair = E - K_out - U_far <= -W/2.  (The far-potential bound is the triangle
    inequality of section 2: over the ascent R >= S and r <= a give R - a >= 2 Bp/W,
    so |U_far| <= Bp/(R-a) <= W/2.)"""
    E, W, K, U, pair = (unknown(name) for name in ("E", "W", "K_out", "U_far", "E_pair"))
    W = unknown("W", above=0)
    with given(E <= -W, K >= 0, U >= -W / 2, pair == E - K - U, W > 0):
        return show(pair <= -W / 2)


@theorem
def the_inner_energy_stays_below_the_margin_over_n():
    """E_pair = n eps, E_pair <= -W/2, n > 0 give eps <= -W/(2n) = -w0."""
    pair, n, eps, W = (unknown(name) for name in ("E_pair", "n", "eps", "W"))
    n, W = unknown("n", above=0), unknown("W", above=0)
    with given(pair == n * eps, pair <= -W / 2, n > 0):
        return show(eps <= -W / (2 * n))


@theorem
def the_far_potential_drops_below_half_the_floor():
    """A + 2*B/W <= S and r <= a < S give B/(R - r) <= W/2 for R >= S:
    B/(S - a) <= B/(2B/W) = W/2.  Elementary triangle-inequality step of HE."""
    B, W, a, S, R, r = (unknown(name, above=0) for name in ("B", "W", "a", "S", "R", "r"))
    with given(R >= S, r <= a, a + 2 * B / W <= S, W > 0, B > 0):
        return show(B / (R - r) <= W / 2)


@theorem
def the_energy_closure_forces_the_pair_inside_a():
    """s^2/(2 n r^2) - A/r <= -W/2 with 2 n w0 = W and n > 0 gives
    2 A r - W r^2 <= A^2/W, hence r < 2A/W = a at a supposed first equality
    (the square (r - A/W)^2 >= 0).  Elementary r < a closure of HE."""
    A, W, r = unknown("A", above=0), unknown("W", above=0), unknown("r", above=0)
    with given(W > 0, r > 0):
        return show(2 * A * r - W * r**2 <= A**2 / W)


@theorem
def the_crossing_radius_equality_is_impossible():
    """2 A r - W r^2 at r = a = 2A/W is 2 A a - W a^2 = 0, so s^2 < n(2 A r - W r^2)
    would give s^2 < 0 at r = a: the pair cannot reach r = a.  (A > 0, W > 0.)"""
    A, W = unknown("A", above=0), unknown("W", above=0)
    with given(A > 0, W > 0):
        return show(2 * A * (2 * A / W) - W * (2 * A / W) ** 2 == 0)


@theorem
def the_band_margin_is_a_quarter_of_the_crossing_energy():
    """W = -n eps0/2 and 2 n w0 = W with n > 0 give w0 = -eps0/4."""
    n, eps0, W, w0 = (unknown(name) for name in ("n", "eps0", "W", "w0"))
    n, W, w0 = unknown("n", above=0), unknown("W", above=0), unknown("w0", above=0)
    with given(n > 0, -n * eps0 / 2 == W, 2 * n * w0 == W):
        return show(w0 == -eps0 / 4)


# ---------------------------------------------------------------------------
# HR. The radial bounds.  Elementary (Jacobi angular momentum + pull range).
# ---------------------------------------------------------------------------


@theorem
def the_pull_range_gives_the_upper_radial_bound():
    """h2 <= (3/8)/R2 and g >= (7/8)/R2, R2 > 0, give the outer radial
    acceleration h2 - g <= -1/(2 R2).  (h2 = h_outer^2/R^3 with h_outer <= H and
    R >= 8 H^2/3; g the pull lower bound 15/17 >= 7/8 of the markdown.)"""
    R2, h2, g = unknown("R2", above=0), unknown("h2", above=0), unknown("g")
    with given(R2 > 0, h2 <= 3 / (8 * R2), g >= 7 / (8 * R2)):
        return show(h2 - g <= -1 / (2 * R2))


@theorem
def the_pull_range_gives_the_lower_radial_bound():
    """g <= (16/9)/R2 and R2 > 0 give g <= 2/R2, hence -g >= -2/R2."""
    R2, g = unknown("R2", above=0), unknown("g")
    with given(R2 > 0, g <= 16 / (9 * R2)):
        return show(g <= 2 / R2)


@theorem
def the_two_pull_constants_are_below_their_integer_bounds():
    """7/8 <= 15/17 and 16/9 <= 2: the pull range [7/8, 16/9] is within the range
    the radial bounds need.  (The markdown proves the pull lower bound 15/17 and
    upper bound 16/9 from t_a >= 3/4 and the cosine identity.)"""
    return show(7 / 8 <= 15 / 17) and show(16 / 9 <= 2)


@theorem
def the_pull_lower_bound_follows_from_the_cosine_identity():
    """c >= 15/16 and mean(t^2) <= 17/16 give the pull lower bound
    (15/16)(16/17) = 15/17 through sum_a w_a / t_a^2 >= 1 / mean(t_a^2).
    Scalar core: c/mean >= 15/17 given c >= 15/16, mean <= 17/16, mean > 0."""
    c, m = unknown("c", above=0), unknown("mean", above=0)
    with given(c >= 15 / 16, m <= 17 / 16, m > 0, c >= 15 / 16):
        return show(c / m >= 15 / 17)


# ---------------------------------------------------------------------------
# HD. The direction estimate (r12 input), derived from HR.
# ---------------------------------------------------------------------------


@theorem
def the_direction_condition_is_met_above_the_two_size_thresholds():
    """sqrt(S) >= 4096 H and S >= 1024 a give 4H/sqrt(S) + a/S <= 1/512, hence the
    outer-to-end directions are within 1/256 of e (note 16 section 2)."""
    H, a, rt, S = (unknown(name, above=0) for name in ("H", "a", "sqrt S", "S"))
    with given(rt >= 4096 * H, 1024 * a <= S, rt**2 == S, H >= 0, a >= 0):
        return show(4 * H / rt + a / S <= 1 / 512)


@theorem
def the_direction_drift_is_bounded_by_the_radial_integral():
    """h_outer <= H and int dt/R^2 <= 4/sqrt(S) give the direction drift
    int h_outer dt / R^2 <= H * 4/sqrt(S).  Multiplication of the two bounds."""
    names = ("H", "drift", "int dt over R^2", "sqrt S")
    H, drift, integral, rt = (unknown(name, above=0) for name in names)
    with given(drift == H * integral, integral <= 4 / rt, H >= 0, rt > 0):
        return show(drift <= 4 * H / rt)


# ---------------------------------------------------------------------------
# SL0. The never-turning spin-loss integral, used by r13.  Elementary.
# ---------------------------------------------------------------------------


@theorem
def the_instantaneous_torque_bound_in_scaled_units():
    """r <= a and R - a >= S(1 - a/S) with a/S <= 1/4 give the scaled torque
    |z'| <= 2/(x - a/S)^3 <= 128/(27 x^3).  Scalar core: a/S <= 1/4, x >= 1 give
    x - a/S >= (3/4) x, so 2/(x-a/S)^3 <= 128/(27 x^3)."""
    x, aa = unknown("x", above=1), unknown("a over S", above=0)
    with given(aa <= 1 / 4):
        return show(2 / (x - aa) ** 3 <= 128 / (27 * x**3))


@theorem
def the_never_turning_spin_loss_stays_below_half_the_floor():
    """Q = n G m_k a^2/S^(3/2), Q <= 3 sigma/56 (condition Q) give the total
    never-turning spin loss (256/81) Q <= sigma/2 (note 15 states the sharper
    14/9 which also suffices; 256/81 is what the elementary integral gives)."""
    Q, sigma = unknown("Q", above=0), unknown("sigma", above=0)
    with given(3 * sigma / 56 >= Q, sigma > 0):
        return show(sigma / 2 >= (256 / 81) * Q)


@theorem
def the_integral_of_the_scaled_torque_is_at_most_256_over_81():
    """int_1^inf 128/(27 x^3) * sqrt(x) dx = (128/27)(2/3) = 256/81, the total
    scaled spin loss of a never-turning unresolved ascent with d tau <= sqrt(x) dx."""
    return show((128 / 27) * (2 / 3) == 256 / 81)


@theorem
def the_inner_specific_spin_stays_above_half_the_floor_over_n():
    """s = n h, s >= sigma/2 and n > 0 give h >= sigma/(2n)."""
    s, n, h, sigma = (unknown(name, above=0) for name in ("s", "n", "h", "sigma"))
    n, sigma = unknown("n", above=0), unknown("sigma", above=0)
    with given(n > 0, s == n * h, s >= sigma / 2):
        return show(h >= sigma / (2 * n))


@theorem
def the_spin_loss_leaves_half_the_floor():
    """Unconditional form of note 15's loss bound: loss <= (28/3) Q with
    Q = c/r, r = S^(3/2) and r >= 56 c/(3 sigma) give loss <= sigma/2."""
    Q, r, c, sigma = (unknown(name, above=0) for name in ("Q", "r", "n G m_k a^2", "sigma"))
    with given(r > 0, sigma > 0, c / r == Q, r >= 56 * c / (3 * sigma)):
        return show(sigma / 2 >= (28 / 3) * Q)


# ---------------------------------------------------------------------------
# r13.  The critical shot.  Endpoint signs and the middle-shot limit.
# ---------------------------------------------------------------------------


@theorem
def the_fast_endpoint_starts_outside_the_turn_region():
    """v = 3/sqrt(S) gives v^2 - 4/S = 5/S > 0."""
    v, r, S = (unknown(name, above=0) for name in ("v", "sqrt S", "S"))
    with given(r > 0, r**2 == S, v == 3 / r):
        return show(v**2 - 4 / S == 5 / S) and show(5 / S > 0)


@theorem
def the_slow_endpoint_turns_immediately():
    """At v = 0 the radial acceleration upper bound is -1/(2S^2) < 0."""
    S = unknown("S", above=0)
    with given(S > 0):
        return show(-1 / (2 * S**2) < 0)


@theorem
def the_turn_region_is_exited_monotone():
    """R' >= 0, R'' + 2/R^2 >= 0 give d/dt(R'^2 - 4/R) >= 0: once a shot is in
    the fast-escape set it stays, so it never turns.  Scalar core."""
    R, Rp, Rpp = unknown("R", above=0), unknown("R'", above=0), unknown("R''")
    with given(Rp >= 0, Rpp + 2 / R**2 >= 0):
        return show(2 * Rp * (Rpp + 2 / R**2) >= 0)


@theorem
def the_middle_shot_has_a_small_radial_speed():
    """R'^2 <= 4/R and R >= S0 > 0 give R'^2 <= 4/S0: the middle shot leaves with
    radial speed to zero."""
    rp2, R, S0 = (unknown(name, above=0) for name in ("R'^2", "R", "S0"))
    with given(rp2 <= 4 / R, R >= S0, S0 > 0):
        return show(rp2 <= 4 / S0)


@theorem
def the_slow_shot_forces_a_turn_if_it_stays_slow():
    """R'^2 - 1/R <= -c < 0 with R'^2 >= 0 gives R <= 1/c: a shot with
    R'^2 < 1/R somewhere is bounded, hence turns once the shot is known to
    exist for all forward time (that existence is HS, not SL0).  This is the
    input R'^2 >= 1/R on the middle shot."""
    rp2, R, c = unknown("R'^2", above=0), unknown("R", above=0), unknown("c", above=0)
    with given(rp2 <= 1 / R - c, c > 0):
        return show(1 / c >= R)


# ---------------------------------------------------------------------------
# r12.  The cone improvement with the transport input HT.
# ---------------------------------------------------------------------------


@theorem
def the_direction_replacement_square_costs_at_most_six_over_256():
    """|l - e| <= 1/256 and |l + e| <= 2 give the component bound
    |3 l^2 - 3 e^2| <= 6/256 for the matrix 3 l l^T - 3 e e^T."""
    ell, e = unknown("ell"), unknown("e")
    with given((ell - e) ** 2 <= (1 / 256) ** 2, (ell + e) ** 2 <= 4):
        return show((3 * ell**2 - 3 * e**2) ** 2 <= (6 / 256) ** 2)


@theorem
def the_off_set_difference_is_at_most_the_inner_bound():
    """ΔX = ΔY - Δξ with |Δξ| <= D gives |ΔX| <= |ΔY| + D."""
    dx, dy, dxi = (unknown(name) for name in ("delta X", "delta Y", "delta xi"))
    with given(dx == dy - dxi, dxi <= 1, -dxi <= 1):
        return show(dx <= dy + 1)


@theorem
def the_cone_error_is_at_most_a_sixteenth_part_of_z():
    """D <= z/1000 and z >= 0 give (6/256)(5z/4) + 3D <= z/16 (the note-16 cone
    error bound, with the conservative 3D remainder)."""
    z, D = (unknown(name, above=0) for name in ("z", "D"))
    with given(z / 1000 >= D, z >= 0):
        return show((6 / 256) * (5 * z / 4) + 3 * D <= z / 16)


@theorem
def the_cone_error_is_at_most_a_sixteenth_part_of_z_with_the_sharp_transport():
    """The sharper threshold D <= z/91 already gives (6/256)(5z/4) + 3D <= z/16.
    (3D <= 17z/512 needs D <= 17z/1536, and 1/91 < 17/1536; 1/90 does not.)"""
    z, D = (unknown(name, above=0) for name in ("z", "D"))
    with given(z / 91 >= D, z >= 0):
        return show((6 / 256) * (5 * z / 4) + 3 * D <= z / 16)


@theorem
def the_radial_cone_acceleration_keeps_thirty_one_sixteenths():
    """|z''/beta - 2z| <= z/16, beta > 0, z >= 0 give z'' >= 31 beta z/16."""
    z, zpp, beta = (unknown(name) for name in ("z", "z''", "beta"))
    z, beta = unknown("z", above=0), unknown("beta", above=0)
    with given(zpp / beta - 2 * z >= -z / 16, beta > 0, z >= 0):
        return show(zpp >= 31 * beta * z / 16)


@theorem
def the_transverse_cone_acceleration_is_at_most_five_sixteenths():
    """|p''/beta + p| <= z/16, |p| <= z/4, beta > 0, z >= 0 give
    |p''| <= 5 beta z/16."""
    z, ppp, p, beta = (unknown(name) for name in ("z", "p''", "p", "beta"))
    z, beta = unknown("z", above=0), unknown("beta", above=0)
    with given(
        ppp / beta + p <= z / 16,
        -(ppp / beta + p) <= z / 16,
        p <= z / 4,
        -p <= z / 4,
        beta > 0,
        z >= 0,
    ):
        return show(ppp <= 5 * beta * z / 16) and show(-ppp <= 5 * beta * z / 16)


@theorem
def the_fifth_fits_inside_the_cone_acceleration():
    """5/16 <= 31/80, so |p''| <= 5 beta z/16 <= z''/5."""
    return 5 / 16 <= 31 / 80


@theorem
def the_improved_conditions_hold_with_room():
    """|p'| <= (w - w0)/5 and w >= w0 >= 0 give |p'| <= w/4 and w >= w0/2."""
    pp, w, w0 = (unknown(name) for name in ("p'", "w", "w0"))
    w, w0 = unknown("w", above=0), unknown("w0", above=0)
    with given(pp <= (w - w0) / 5, -pp <= (w - w0) / 5, w >= w0, w0 >= 0):
        return show(pp <= w / 4) and show(-pp <= w / 4) and show(w >= w0 / 2)


# ---------------------------------------------------------------------------
# The obstruction.  Each named input is load-bearing.
# ---------------------------------------------------------------------------


@theorem
def the_cone_improvement_fails_without_a_transport_bound():
    """If the offset difference D is of the size of z, the error term 3D exceeds
    2z and the cone estimate z'' >= 31 beta z/16 is vacuous: with D = z the
    permitted value of z''/beta is as low as -z.  So HT (D << z) cannot be dropped."""
    z = unknown("z", above=0)
    with given(z > 0):
        return show(2 * z - ((6 / 256) * (5 * z / 4) + 3 * z) < 0)


@theorem
def the_spin_band_fails_without_the_loss_bound():
    """s0 = sigma and a loss L > sigma/2 give s0 - L < sigma/2: HS is load-bearing
    for the spin band (r11 spin half)."""
    sigma, L = unknown("sigma", above=0), unknown("L", above=0)
    with given(sigma / 2 < L, sigma > 0):
        return show(sigma - L < sigma / 2)


@theorem
def the_spin_floor_fails_without_the_tidal_bound():
    """If the tidal radial perturbation P and the spin drift exceed their H16(e)
    bounds, the contradiction r'(T) <= r'(0) - cT with cT > 2V is not reached: the
    inequality cT <= 2V requires cT not exceed the speed range 2V.  HU is the input
    that supplies c = kappa/(2a^2) and cT = 5V/2 > 2V; without it no contradiction."""
    cT, V = unknown("c T", above=0), unknown("V", above=0)
    with given(cT > 2 * V, V > 0):
        return show(cT - 2 * V > 0)


# ---------------------------------------------------------------------------
# r14.  The spin floor from the NOHIT distance floor d.
# ---------------------------------------------------------------------------


@theorem
def the_low_spin_centrifugal_term_is_a_quarter_of_the_kepler_term():
    """4 sigma^2/n^2 <= kappa d/4 and r >= d > 0 give
    4 sigma^2/(n^2 r^3) <= kappa/(4 r^2)."""
    s2, k, r, d = (unknown(name, above=0) for name in ("4 sigma^2 over n^2", "kappa", "r", "d"))
    with given(s2 <= k * d / 4, r >= d, d > 0, k > 0):
        return show(s2 / r**3 <= k / (4 * r**2))


@theorem
def the_low_spin_radial_acceleration_is_at_most_minus_half_kappa_over_a_squared():
    """0 < r <= a and kappa > 0 give
    -kappa/r^2 + kappa/(4r^2) + kappa/(4a^2) <= -kappa/(2a^2)."""
    k, r, a = (unknown(name, above=0) for name in ("kappa", "r", "a"))
    with given(r > 0, r <= a, k > 0):
        return show(-k / r**2 + k / (4 * r**2) + k / (4 * a**2) <= -k / (2 * a**2))


@theorem
def a_negative_radial_acceleration_over_T_caps_the_speed_drop():
    """r'(T) <= r'(0) - c T and both radial speeds in [-V, V] give c T <= 2V;
    with c T = 5V/2 > 2V this is a contradiction, so s0 > sigma."""
    r0, rT, c, T, V = (unknown(name) for name in ("r' 0", "r' T", "c", "T", "V"))
    c, T, V = unknown("c", above=0), unknown("T", above=0), unknown("V", above=0)
    with given(rT <= r0 - c * T, r0 <= V, -r0 <= V, rT <= V, -rT <= V):
        return show(c * T <= 2 * V)


# ---------------------------------------------------------------------------
# The explicit S0 and the energy condition.
# ---------------------------------------------------------------------------


@theorem
def the_condition_list_is_met_by_every_section_above_the_maximum():
    """Each condition is at most S0 = max, so S >= S0 gives them all."""
    S, S0 = unknown("S", above=0), unknown("S0", above=0)
    c1, c2, c3, c4 = (unknown(name, above=0) for name in ("c1", "c2", "c3", "c4"))
    with given(c1 <= S0, c2 <= S0, c3 <= S0, c4 <= S0, S >= S0):
        return show(c1 <= S and c2 <= S and c3 <= S and c4 <= S)


@theorem
def the_energy_condition_is_met_above_its_threshold():
    """S >= f(9 + H^2)/W and S >= 1 give f(9/S + H^2/S^2)/2 <= W, hence
    E(v) <= n eps0 + W/2 = -3W/2 <= -W, since n eps0 = -2W and W > 0."""
    S, S1, f, H, W = (unknown(name, above=0) for name in ("S", "S1", "f", "H", "W"))
    with given(S >= 1, S1 == S, f * (9 + H**2) / W <= S, W > 0, H >= 0, f > 0):
        return show(f * (9 / S + H**2 / S1**2) / 2 <= W)


@theorem
def the_tidal_spin_condition_is_met_above_its_cube():
    """S3 = S^3 >= 128 n G m_k a^2 T/sigma gives 128 n G m_k a^2 T/S^3 <= sigma."""
    S, S3, c, T, sigma = (
        unknown(name, above=0) for name in ("S", "S3", "n G m_k a^2", "T", "sigma")
    )
    with given(S3 == S**3, S > 0, T > 0, sigma > 0, c > 0, 128 * c * T / sigma <= S3):
        return show(128 * c * T / S**3 <= sigma)


@theorem
def the_tidal_radial_condition_is_met_above_its_cube():
    """S3 = S^3 >= 512 G m_k a^3/kappa gives 128 G m_k a/S^3 <= kappa/(4a^2)."""
    S, S3, g, a, k = (unknown(name, above=0) for name in ("S", "S3", "G m_k a", "a", "kappa"))
    with given(S3 == S**3, S > 0, g > 0, a > 0, k > 0, 512 * g * a**2 / k <= S3):
        return show(128 * g / S**3 <= k / (4 * a**2))
