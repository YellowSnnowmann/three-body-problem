"""Exact algebra behind c3-p2-s2-l3-parameter-monotonicity-of-vstar.md.

Checked here (identities, or exact fractions through `must`):
  - toy model (no inner pair): the energy with the radial push is conserved, so
    v*^2 = 2K/S - h^2/S^2 - 2 eps c S^-4 and dv*/deps = -c / (S^4 v*);
  - every numeric margin of the re-run of notes 15 and 16 with the push (section 3 of the
    markdown): the radial-acceleration margin, the energy margin, the inner-response
    coefficients, the bootstrap D <= z/1000, the section-4 error budget z/16, the p'' bound,
    and the radial-speed comparison R2' - R1' >= (7/10) w (section 4 of the markdown);
  - the norm of the Jacobian of the push field, and the analytic push U = c (1 + R^2)^-2;
  - the leading term of dF/deps and the exponents behind the S^-2 correction (section 6).
Not checked: that the markdown's re-run lists every step of notes 15 and 16 (hand join K-H),
and the C^1 bootstrap in eps (named sorry below).
Joins by reading: see the markdown file. No float run. No outside source was read.
"""

from chemlean import *
from fractions import Fraction as Frac


def must(claim: bool) -> bool:
    """Exact fractions; `show` ignores a False bool, so fail loudly."""
    if not claim:
        raise AssertionError("claim is false")
    return True


# ---------------------------------------------------------------- toy model (section 2)


@theorem
def radial_energy_with_the_push_is_conserved():
    """U = c R^-4 as a potential, eps U.  Radial force: R'' = -K/R^2 + h^2/R^3 + 4 eps c R^-5.
    E = R'^2/2 + h^2/(2 R^2) - K/R + eps c R^-4.  Then dE/dt = R' (R'' - h^2/R^3 + K/R^2 - 4 eps c R^-5) = 0."""
    r, rd, k, h, c, e = (unknown(n) for n in ("R", "Rd", "K", "h", "c", "eps"))
    with given(r > 0):
        rdd = -k / r**2 + h**2 / r**3 + 4 * e * c / r**5
        de = rd * rdd + (-(h**2) / r**3) * rd + k / r**2 * rd - 4 * e * c / r**5 * rd
        return show(de == 0)


@theorem
def toy_critical_speed_squared_is_linear_in_eps_with_negative_slope():
    """At R = S: v*^2 = 2K/S - h^2/S^2 - 2 eps c S^-4.  With q = S^-4 > 0, w = v*:
    w w' = -c q, so w' = -c q / w < 0 for an outward push (c > 0)."""
    q, w, wp, c = (unknown(n) for n in ("q", "w", "wp", "c"))
    with given(q > 0, w > 0, c > 0, w * wp == -c * q):
        return show(2 * w * wp == -2 * c * q) and show(wp < 0)


@theorem
def an_inward_push_gives_a_positive_slope():
    """Sign rule: outward push (c > 0) lowers v*, inward (c < 0) raises it."""
    q, w, c, wp = (unknown(n) for n in ("q", "w", "c", "wp"))
    with given(q > 0, w > 0, c < 0, w * wp == -c * q):
        return show(wp > 0)


# ------------------------------------------- the analytic push U = c (1 + R^2)^-2 (section 1)


@theorem
def the_analytic_push_has_derivative_minus_four_rho():
    """U(R) = (1 + R^2)^-2.  Then U'(R) = -4 rho(R) with rho = R (1 + R^2)^-3, checked as
    (1 + R^2)^3 U' = -4 R with U' written out by the chain rule."""
    r = unknown("R")
    with given(r > 0):
        s = 1 + r**2
        u_prime = -2 * s ** (-3) * (2 * r)
        rho = r * s ** (-3)
        return show(u_prime == -4 * rho)


@theorem
def rho_is_at_most_R_to_the_minus_five():
    """rho = R / (1 + R^2)^3 <= R / R^6 = R^-5, since (1 + R^2)^3 >= R^6."""
    r = unknown("R")
    with given(r > 0):
        return show((1 + r**2) ** 3 - r**6 > 0)


@theorem
def push_jacobian_has_norm_at_most_five_times_its_scale():
    """D[4 c rho(R) Y / R] = 4 c (1+R^2)^-3 (I - 6 R^2/(1+R^2) l l^T).  Eigenvalues 1 (twice) and
    1 - 6 x with x = R^2/(1+R^2) in [0, 1).  So |1 - 6x| <= 5 and the norm is <= 20 |c| R^-6."""
    x = unknown("x")
    with given(x >= 0, x < 1):
        return show(1 - 6 * x > -5) and show(1 - 6 * x <= 1)


# ------------------------------------------ re-run of notes 15 and 16 with the push (section 3)

PUSH = Frac(1, 1024)  # the standing condition |eps c| S^-3 <= 1/1024, units K = 1


@theorem
def margin_M1_radial_acceleration_bounds_survive_the_push():
    """Note 15: radial pull g in [225/256, 16/9] (units K/R^2), and h^2/R^3 <= (3/8)/R^2.
    The push adds at most 4 |eps c| R^-5 <= 4 |eps c| S^-3 / R^2 <= (1/256)/R^2.
    Upper: 3/8 - 225/256 + 1/256 <= -1/2.  Lower: -16/9 - 1/256 >= -2."""
    p = 4 * PUSH
    return (
        must(p == Frac(1, 256))
        and must(Frac(3, 8) - Frac(225, 256) + p <= Frac(-1, 2))
        and must(-Frac(16, 9) - p >= -2)
    )


@theorem
def margin_M2_pair_energy_stays_below_minus_half_W():
    """E <= -W, outer kinetic >= 0, |far potential| <= W/4 (S >= a + 4B/W), |push potential| <= W/4.
    Then E_pair = E - kin - far - push <= -W/2."""
    e, kin, far, push, w = (unknown(n) for n in ("E", "kin", "far", "push", "W"))
    with given(w > 0, e <= -w, kin >= 0, far >= -w / 4, push >= -w / 4):
        return show(e - kin - far - push <= -w / 2)


@theorem
def margin_M3_inner_response_coefficients_still_fit_C():
    """Note 16 section 3 with the push.  |Delta eps| <= J [15w/(4 sqrt S) + (5 + 5/1024) z/m^2
    + 4 d/m^2 + T_E].  The derivative bound adds B d |T1| <= 8 B d/m^2 and B |Delta T| <= 40 B (z+d)/m^2.
    With B, J >= 1 every coefficient fits under C = 64 J B^2: 15/4, 5 + 5/1024 + 40, 4 + 8 + 40."""
    c_z = 5 + 5 * PUSH + 40
    c_d = 4 + 8 + 40
    return must(Frac(15, 4) <= 64) and must(c_z <= 64) and must(c_d <= 64)


@theorem
def margin_M3_the_energy_term_is_bounded_by_z():
    """T_E = (|lambda|/4)(U(S) - U(R2)) and U(S) - U(R2(s)) = int 4 rho R2' <= 8 S^-1/2 int rho.
    So int_0^t T_E <= 2 |lambda| S^-1/2 I(t), and z >= (255/256) |lambda| I(t).
    Hence int T_E <= (512/255) S^-1/2 z."""
    return must(Frac(1, 4) * 8 == 2) and must(2 / Frac(255, 256) == Frac(512, 255))


@theorem
def bootstrap_gives_D_at_most_z_over_1000():
    """D <= C (9 z + 8 D)/sqrt S + (C/64)(512/255) z/sqrt S with sqrt S >= 20000 C.
    Worst case: D (1 - 8/20000) <= (9 + 512/(255*64)) z / 20000.  Then D <= z/1000."""
    k = Frac(9) + Frac(512, 255 * 64)
    bound = (k / 20000) / (1 - Frac(8, 20000))
    return must(bound <= Frac(1, 1000))


@theorem
def section_four_error_budget_still_fits_one_sixteenth():
    """Errors in Delta Y''/beta - (2 z e - p): direction (6/256)(5z/4), inner offsets 2D <= z/500,
    push Jacobian 20 kappa |eps1 c| S^-3 (5z/4) with kappa = (512/511)^6 (513/512)^3.
    Sum <= z/16."""
    kappa = Frac(512, 511) ** 6 * Frac(513, 512) ** 3
    budget = Frac(6, 256) * Frac(5, 4) + Frac(2, 1000) + 20 * kappa * PUSH * Frac(5, 4)
    return must(kappa <= Frac(103, 100)) and must(budget <= Frac(1, 16))


@theorem
def transverse_drift_is_at_most_a_fifth_of_the_radial():
    """z'' >= (31/16) beta z + (255/256) lam rho, |p''| <= (5/16) beta z + lam rho/256.
    Both pieces of |p''| are at most a fifth of the matching pieces of z''."""
    return must(Frac(5, 16) <= Frac(31, 16) / 5) and must(Frac(1, 256) <= Frac(255, 256) / 5)


@theorem
def the_pushed_shot_is_strictly_faster_outward():
    """R2' - R1' = l2.Delta V + (l2 - l1).V1 >= (255/256 - 1/4) w - R1' |l2-l1|^2/2 - |l2-l1| H/R1.
    |l2 - l1| <= min(1/128, 5z/(2 R1)), z <= t w, t <= (2/3) R1^(3/2), R1' <= 2 R1^-1/2,
    H/sqrt S <= 1/2048.  The two losses are <= (20/1536) w and (5/3)(1/2048) w.
    The net coefficient is at least 7/10."""
    loss_curv = 2 * Frac(1, 256) * Frac(5, 2) * Frac(2, 3)  # (2) (1/128)/2 (5/2) (2/3)
    loss_trans = Frac(5, 2) * Frac(2, 3) * Frac(1, 2048)
    net = Frac(255, 256) - Frac(1, 4) - loss_curv - loss_trans
    return must(loss_curv == Frac(20, 1536)) and must(net >= Frac(7, 10))


@theorem
def a_linearly_growing_gap_cannot_fit_two_unresolved_shots():
    """z >= w1 (t - 1) and z <= 2 (S^(3/2) + 3t)^(2/3).  Cubing: w1^3 (t-1)^3 <= 8 (S^(3/2) + 3t)^2.
    Degree 3 against degree 2 in t: fails for large t.  Checked at one explicit time:
    with A = S^(3/2), t = 1 + 64 (A + 4)^2 / w1^3 and w1 <= 1 the left side exceeds the right."""
    a, w1 = unknown("A"), unknown("w1")
    with given(a >= 1, w1 > 0, w1 <= 1):
        t = 1 + 64 * (a + 4) ** 2 / w1**3
        lhs = w1**3 * (t - 1) ** 3
        rhs = 8 * (a + 3 * t) ** 2
        return show(lhs > rhs)


# ---------------------------------------- derivative formula, conditional (section 6)


@theorem
def leading_term_of_dF_deps_is_two_phi_of_S():
    """F = R'^2 + h^2/R^2 - 2K/R.  d_eps of the push power 2 R' 4 c R^-5 is d/dt(-2 c R^-4)."""
    r, rd, c = unknown("R"), unknown("Rd"), unknown("c")
    with given(r > 0):
        lhs = 2 * rd * 4 * c / r**5
        rhs = rd * (8 * c / r**5)
        return show(lhs == rhs)


@theorem
def extra_response_to_the_push_is_smaller_by_S_to_the_minus_two():
    """Exponents in tau (R ~ tau^(2/3), t0 ~ S^(3/2)).  Leading int R' R^-5: t0^(-8/3).
    Response through dR ~ tau^(4/3) t0^(-8/3): integrand exponent -7/3, ratio t0^(-4/3) = S^-2."""
    lead_int = Frac(-1, 3) - Frac(10, 3) + 1
    dr_exp = Frac(-1, 3) - Frac(10, 3) + 1
    corr = Frac(-1, 3) - Frac(8, 3) - Frac(2, 3) + Frac(4, 3)
    ratio_in_t0 = (corr + 1 + dr_exp) - lead_int
    return (
        must(lead_int == Frac(-8, 3))
        and must(corr < -1)
        and must(ratio_in_t0 == Frac(-4, 3))
        and must(ratio_in_t0 * Frac(3, 2) == -2)
    )


@theorem
def the_bootstrap_of_p2_sections_5_and_6_carries_the_extra_parameter_eps():
    """Sublemma C1-eps.  Sections 5.3 and 6.2 to 6.4 of p2-equality-is-stable-manifold.md with eps
    as one more first variation, forcing 4 c rho(R).  Gives C^1 in eps and
    dv*/deps = -(Phi(S)/v*)(1 + O(S^-2)).  Not needed for strict monotonicity (section 4)."""
    return sorry("weighted first and second variations in eps; v* is C^1 in eps with slope ~ -Phi/v*")
