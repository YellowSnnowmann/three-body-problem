"""Exact arithmetic behind r2-g5-p2-effective-dichotomy-at-fixed-S.md.

Family: masses 1, 3, 2, G = 1, K = 6, inner pair near the circle r = 1, h = 2 (note 15 start).
Checked here, in exact fractions through `must` (which raises on a false claim):
  - the explicit tidal constants T, T1, W, r4, the theta-rate constant, and the drift of (h, Ecc);
  - the inner box (r in [9/10, 11/10], |u| <= 3) from |h - 2|, |Ecc| <= 1/100;
  - the weights of Jacobi coordinates and the second moment 3/16;
  - the explicit chain "root >= 8.01e6 gives D <= Z/1000" and the choice root = 10^8, S0 = 10^16;
  - the deadline arithmetic w0^3 t <= 1728 for t >= S^(3/2) / (3 sqrt 6);
  - the finite-window monotonicity constants of F, and the decay of the cone-only bound on dF/dv.
Joins by reading: everything in the markdown header. Two named sorries:
  the cone estimates of note 16 section 7 (re-read, not re-derived, in full),
  and the uniform-in-T bound dF(T)/dv >= S^(-1/2) (not obtained here).
A float run is not used as proof. One float run (the sup of |D2 g|) is evidence and is in the .md.
"""

from fractions import Fraction as Fr_

from chemlean import *


def must(claim: bool) -> bool:
    """`show` ignores a False bool, so fail loudly."""
    if not claim:
        raise AssertionError("claim is false")
    return True


F = Fr_
K = F(6)
S0 = F(10) ** 16
A_ = F(10) ** 24  # S0^(3/2)
D2G = F(24)  # crude bound on |D^2 g| |X|^4, triangle inequality on the closed form (true sup is 6)
RMAX = F(11, 10)  # pair separation bound
REL = F(1) + F(1, 10**12)  # slack for (R - 3r/4)^-k versus R^-k at R >= S0


# ------------------------------------------------------------------ Jacobi weights


@theorem
def the_jacobi_offsets_and_weights_of_masses_1_3_2():
    """x1 - c = -(3/4) q, x2 - c = q/4 (q = x2 - x1). Weights m1/(m1+m2) = 1/4, 3/4."""
    m1, m2, m3 = F(1), F(3), F(2)
    a1, a2 = -m2 / (m1 + m2), m1 / (m1 + m2)
    w1, w2 = m1 / (m1 + m2), m2 / (m1 + m2)
    first = w1 * a1 + w2 * a2
    second = w1 * a1**2 + w2 * a2**2
    absfirst = w1 * abs(a1) + w2 * abs(a2)
    kappa, mass, n, f = m1 + m2, m1 + m2 + m3, m1 * m2 / (m1 + m2), m3 * (m1 + m2) / (m1 + m2 + m3)
    return must(
        a1 == F(-3, 4) and a2 == F(1, 4) and first == 0 and second == F(3, 16)
        and absfirst == F(3, 8) and kappa == 4 and mass == 6 and n == F(3, 4) and f == F(4, 3)
    )


@theorem
def the_start_of_note_15_is_the_circle_r_1_h_2_ecc_0():
    """q = (1,0), u = (0,2): h = q x u = 2, kappa = 4, r = h^2 / kappa = 1, so Ecc = 0."""
    h = F(1) * F(2) - F(0) * F(0)
    kappa = F(4)
    return must(h == 2 and h**2 / kappa == 1)


# ------------------------------------------------------------------ the inner box


@theorem
def the_inner_box_follows_from_h_and_ecc_within_one_hundredth():
    """r = h^2 / (4 (1 + c)), c = Ecc . unit radial vector, |c| <= |Ecc|; |u| <= 4 (1 + |Ecc|) / h."""
    hs = [F(199, 100), F(201, 100)]
    cs = [F(-1, 100), F(1, 100)]
    rs = [h**2 / (4 * (1 + c)) for h in hs for c in cs]
    us = F(4) * (1 + F(1, 100)) / F(199, 100)
    return must(min(rs) >= F(9, 10) and max(rs) <= F(11, 10) and us < 3)


@theorem
def the_start_ball_and_the_drift_keep_the_box_strictly_inside():
    """Start ball radius 1/200, drift at most 20 / S^(3/2) <= 20e-24: still below 1/100."""
    drift = F(20) / A_
    return must(F(1, 200) + drift < F(1, 100) and F(1, 200) + drift < F(201, 100) - F(2))


# ------------------------------------------------------------------ explicit tidal constants


@theorem
def the_differential_tidal_acceleration_is_at_most_4_point_5_over_R_cubed():
    """T = -m3 [g(Y + 3q/4) - g(Y - q/4)], |Dg(X)| = 2/|X|^3, segment length r <= 11/10,
    nearest distance >= R - (3/4) r.  So |T| <= 2 m3 r / (R - 3r/4)^3 = 4 r / (...)^3."""
    m3 = F(2)
    worst = 2 * m3 * RMAX  # times (1 - (3/4) r / R)^-3 <= REL
    return must(worst * REL <= F(9, 2) and worst == F(22, 5))


@theorem
def the_octupole_remainder_T1_is_at_most_44_over_R_to_the_4():
    """T - T0, T0 = -m3 Dg(Y) q.  |T1| <= m3 * r * (3/4) r * sup|D^2 g| with sup|D^2 g| <= 24 / |X|^4."""
    m3 = F(2)
    c = m3 * RMAX * F(3, 4) * RMAX * D2G
    return must(c * REL**2 <= 44 and c == F(2) * F(11, 10) ** 2 * F(3, 4) * 24)


@theorem
def the_outer_remainder_W_is_at_most_17_over_R_to_the_4():
    """Y'' = -K g(Y) + W, W = -K sum w_i [g(Y + a_i q) - g(Y)] (first moment 0, second moment 3/16):
    |W| <= K (3/16)/2 r^2 sup|D^2 g| = K (3/32) r^2 24 / R^4."""
    c = K * F(3, 32) * RMAX**2 * D2G
    return must(c * REL**2 <= 17 and c == F(6) * F(3, 32) * F(121, 100) * 24)


@theorem
def the_slow_rates_have_remainder_r4_at_most_59_over_R_to_the_4():
    """h' = q x T, Ecc' = (T x h + u x (q x T)) / 4.  Remainders of T1: |q||T1| and (|T1||h| + |u||q||T1|)/4."""
    t1 = F(44)
    rem_h = RMAX * t1
    rem_e = (t1 * F(201, 100) + 3 * RMAX * t1) / 4
    return must(rem_h <= 49 and rem_e <= 59 and max(rem_h, rem_e) == rem_e)


@theorem
def the_slow_rates_themselves_are_at_most_5_and_6_over_R_cubed():
    """|T| <= 9/2 / R^3: |h'| <= r |T| <= 4.95, |Ecc'| <= (|T||h| + |u| |q| |T|)/4 <= 5.97."""
    t = F(9, 2)
    hp = RMAX * t
    ep = (t * F(201, 100) + 3 * RMAX * t) / 4
    return must(hp <= 5 and ep <= 6)


@theorem
def the_phase_rate_perturbation_T_theta_is_at_most_126_over_R_cubed():
    """theta = Theta(Ecc, phi), theta' = nu(b) + Theta_c . Ecc', |Theta_c| <= 21 (note 16 section 7)."""
    return must(F(21) * 6 == 126)


@theorem
def the_integrated_drift_of_h_and_ecc_is_at_most_17_over_S_to_the_3_halves():
    """int dt / R^2 <= (2/K)(R'(0) - R'(t)) <= (1/3) sqrt(24/S) <= 1.7 / sqrt S, and R >= S,
    so int 10 dt / R^3 <= 17 / S^(3/2) (10 = rounded bound for |h'|, |Ecc'|)."""
    k_int = F(1, 3) ** 2 * 24  # square of the constant in front of 1/sqrt S
    return must(k_int <= F(17, 10) ** 2 and F(10) * F(17, 10) == 17 and F(17) / A_ < F(20) / A_)


# ------------------------------------------------------------------ the unresolved ascent and the clock


@theorem
def the_clock_R_to_the_3_halves_grows_at_most_3_sqrt_6_per_unit_time():
    """R'^2 <= 4K/R = 24/R and d(R^(3/2))/dt = (3/2) R^(1/2) R' <= (3/2) sqrt 24 = 3 sqrt 6; b^2 = 54."""
    b2 = F(9, 4) * 24
    return must(b2 == 54)


@theorem
def the_speed_range_is_inside_the_fast_escape_threshold():
    """v in [0, 5/sqrt S]: 25/S > 4K/S = 24/S, so v = 5/sqrt S escapes fast at once; 0 turns."""
    return must(F(25) > 4 * K and F(2) ** 2 * K == 24)


@theorem
def two_unresolved_speeds_must_separate_by_the_cube_root_of_1728_over_t():
    """z >= w0 t, z <= R1 + R2 <= 2 (a + b t)^(2/3), t >= a/b: z^3 <= 8 (a + bt)^2 <= 32 b^2 t^2 = 1728 t^2,
    so w0^3 t <= 1728 = 288 K."""
    b2 = F(54)
    return must(32 * b2 == 1728 and 288 * K == 1728)


@theorem
def the_clock_time_and_the_deadline_at_the_first_section():
    """a/b = S^(3/2) / (3 sqrt 6) >= 1.36e23 at S0 (7.35 > 3 sqrt 6 since 7.35^2 = 54.02 > 54)."""
    return must(F(735, 100) ** 2 > 54 and A_ / F(735, 100) > F(136, 1) * F(10) ** 21)


# ------------------------------------------------------------------ the cone chain at root 10^8


@theorem
def the_pair_gap_is_a_thousandth_of_z_once_the_root_is_8_point_01_million():
    """D <= 10 (phi + ecc + spin), phi <= 2 (theta + 21 ecc), theta <= 400 (Z+D)/r + 40000 (Z+D)/r^3,
    ecc, spin <= 400 (Z+D)/r^3, with D <= Z/1000 so Z + D <= 1.001 Z.
    D/Z <= 1.001 (8000/r + 1_000_000/r^3) must be <= 1/1000."""
    def ratio(root):
        return F(1001, 1000) * (F(8000) / root + F(10) ** 6 / root**3)
    ok_small = ratio(F(8_010_000)) <= F(1, 1000)
    ok_note = ratio(F(10) ** 8) <= F(1, 1000)
    too_small = ratio(F(8_000_000)) > F(1, 1000)
    return must(ok_small and ok_note and too_small)


@theorem
def the_sections_hypotheses_hold_at_S0():
    """Direction: 2 * 1.01 * 1.7 / sqrt S + a/S <= 1/512; and cone side conditions 4H/sqrt S."""
    root = F(10) ** 8
    direction = F(2) * F(101, 100) * F(17, 10) / root + F(60, 13) / S0
    return must(direction <= F(1, 512))


# ------------------------------------------------------------------ monotonicity of F


@theorem
def F_is_strictly_increasing_in_the_speed_on_a_common_unresolved_window():
    """Delta F = Delta V . (V1 + V2) + 2 K rho / (R1 R2), rho = R2 - R1 >= 0.99 z.
    Delta V . (V1 + V2) >= w e . (V1 + V2) - |p'| |perp| >= 0 up to terms below 0.02 z / (R1 R2);
    the potential part is 2 * 6 * 0.99 z / (R1 R2) = 11.88 z / (R1 R2). Net coefficient >= 11.8."""
    pot = 2 * K * F(99, 100)
    loss = F(2, 100)
    return must(pot == F(1188, 100) and pot - loss >= F(118, 10))


@theorem
def the_cone_only_derivative_of_F_is_not_uniform_in_time():
    """From z >= w0 t, R <= (a + b t)^(2/3): dF/dv >= 11.8 t (a + b t)^(-4/3).  With t = u a,
    in units of S^(-1/2): g(u) = 11.8 u / (1 + b u)^(4/3), b <= 7.35. g(1/2) >= 0.69 (cube check),
    and g(u) -> 0 like u^(-1/3), so a bound >= 1 for every T is out of reach of the cone alone."""
    b = F(735, 100)
    u = F(1, 2)
    at_half = (F(118, 10) * u) ** 3 >= F(69, 100) ** 3 * (1 + b * u) ** 4
    # decay: g(u)^3 = 11.8^3 u^3 / (1 + b u)^4 <= 11.8^3 / (b^4 u) -> 0
    big = F(10) ** 9
    decays = (F(118, 10) * big) ** 3 < F(1, 100) ** 3 * (1 + F(7) * big) ** 4
    return must(at_half and decays)


# ------------------------------------------------------------------ sorries


@theorem
def the_cone_estimates_of_note_16_section_7_hold_with_the_stated_constants():
    """|DT| <= 30 (Z+D)/m^3, |Dh'|, |DEcc'| <= 100 (Z+D)/m^3, |Dh|, |DEcc| <= 400 (Z+D)/S^(3/2),
    the Theta derivative bounds 0.9 <= F <= 1.1, |F_c| <= 3, |F_cc| <= 10, |Theta_c| <= 21,
    |Theta_cc| <= 70, the inverse map D <= 10 (|Dphi| + |DEcc| + |Dh|), and the closing of z'' >= 31 beta z / 16
    with the cone conditions (2). Re-read in the .md; not re-derived in full."""
    return sorry("re-derive note 16 section 7: all cone constants, with the inverse-map bound, in full")


@theorem
def the_derivative_of_F_in_v_is_at_least_S_to_the_minus_a_half_for_every_T():
    """p2 section 6.2 lower bound dF(T)/dv >= S^(-1/2) on J_T, uniformly in T, with computed constants."""
    return sorry(
        "dF(T)/dv = 2v + int_0^T d_v F' dt: bound the integral by 2 v* - S^(-1/2) using the critical-shot "
        "asymptotics of r1 and explicit first-variation weights (Sublemma V), with every constant computed"
    )


@theorem
def the_effective_dichotomy_at_S0_for_the_explicit_family():
    """(a) and (c) of H16 at S >= 10^16 for the explicit family, with the constants above,
    resting on the cone estimates. (b) in its uniform-in-T form is NOT claimed."""
    return (
        the_jacobi_offsets_and_weights_of_masses_1_3_2()
        and the_start_of_note_15_is_the_circle_r_1_h_2_ecc_0()
        and the_inner_box_follows_from_h_and_ecc_within_one_hundredth()
        and the_start_ball_and_the_drift_keep_the_box_strictly_inside()
        and the_differential_tidal_acceleration_is_at_most_4_point_5_over_R_cubed()
        and the_octupole_remainder_T1_is_at_most_44_over_R_to_the_4()
        and the_outer_remainder_W_is_at_most_17_over_R_to_the_4()
        and the_slow_rates_have_remainder_r4_at_most_59_over_R_to_the_4()
        and the_slow_rates_themselves_are_at_most_5_and_6_over_R_cubed()
        and the_phase_rate_perturbation_T_theta_is_at_most_126_over_R_cubed()
        and the_integrated_drift_of_h_and_ecc_is_at_most_17_over_S_to_the_3_halves()
        and the_clock_R_to_the_3_halves_grows_at_most_3_sqrt_6_per_unit_time()
        and the_speed_range_is_inside_the_fast_escape_threshold()
        and two_unresolved_speeds_must_separate_by_the_cube_root_of_1728_over_t()
        and the_clock_time_and_the_deadline_at_the_first_section()
        and the_pair_gap_is_a_thousandth_of_z_once_the_root_is_8_point_01_million()
        and the_sections_hypotheses_hold_at_S0()
        and F_is_strictly_increasing_in_the_speed_on_a_common_unresolved_window()
        and the_cone_estimates_of_note_16_section_7_hold_with_the_stated_constants()
    )
