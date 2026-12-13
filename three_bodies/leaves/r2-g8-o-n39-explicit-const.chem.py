from chemlean import *

# Lemma r2-g8-o-n39-explicit-const.  See the .md beside this file.
#
# This program checks the SCALAR steps only: exponents, the barrier inequality, the closure of
# the three bootstraps, the integral constants I_j, the Gronwall numbers, and the sum that gives C.
# The analysis (the leg a priori bounds, the Jacobi bounds, the Kepler-flow constants, the
# energy identity, C^1 at beta = 0) is held as named sorries and is argued in the .md.
#
# Joins by reading, NOT checked here:
#  J1. The tidal derivative bounds |D_q W|, |D_xi W|, |D_q T|, |D_Y T| follow from the norms of
#      DF, D^2F of s1-tidal-force-and-potential-bounds-general (section 2 there). Hand, in the .md.
#  J2. int_0^1 sqrt(s/(1-s)) ds = pi/2. Textbook. Named sorry `beta_integral_is_half_pi`.
#  J3. Kepler-flow derivative constants kappa_0..kappa_3, omega_1 on the compact set K.
#      Named sorry `kepler_flow_derivative_constants`.
#  J4. The inner pair stays in K and |q| <= rho_q on the whole leg. Named sorry
#      `inner_leg_stays_in_the_kepler_set`.
#  J5. beta is C^1 across beta = 0 (note 38 section 4, hand). Named sorry `beta_is_C1_across_zero`.
#  J6. The leg a priori bounds as a continuity argument (section 4 of the .md). Named sorry
#      `leg_a_priori_bounds_by_continuity`.
#  J7. Comparison principle for a 2x2 linear system with nonnegative off-diagonal entries (Gronwall).
#      Named sorry `gronwall_comparison_two_by_two`.
#  J8. The energy identity E = n (I - Psi*) + f B_phys. Named sorry `energy_identity_with_psi_star`.
#  J9. The incoming leg is the outgoing leg of the time-reversed flow. Named sorry
#      `time_reversal_of_the_leg`.

y = unknown("y", above=0)  # y = S^(-1/2), at most 1
A1 = unknown("A1", above=0)
A2 = unknown("A2", above=0)
A3 = unknown("A3", above=0)
A4 = unknown("A4", above=0)
A5 = unknown("A5", above=0)
t1 = unknown("t1", above=0)
t2 = unknown("t2", above=0)
t3 = unknown("t3", above=0)
t4 = unknown("t4", above=0)
t5 = unknown("t5", above=0)
Yv = unknown("Yv", above=0)
av = unknown("av", above=0)
bv = unknown("bv", above=0)


def I(j, p16):
    """I_j = (3/4)/(j - 3/2) + (6/5) 16^j; p16 is 16^j given as an exact integer (16^(13/4) = 2^13, etc.)."""
    return exact("3/4") / (j - exact("3/2")) + exact("6/5") * p16


@theorem
def exponents_of_the_five_terms():
    """The powers of r in the five integrands, from |zeta| <= c r^(-1/2), |W| ~ r^-4, |D_xi W| ~ r^-4,
    |D_q W| ~ r^-4 with |dq| ~ r^(3/2), |d xi| <= r^(9/4), |d zeta| <= r^(3/4)."""
    k = exact("9/4")
    return (
        -4 + exact("3/4") == exact("-13/4")  # T1: d zeta . W
        and exact("-1/2") - 4 + k == exact("-9/4")  # T2: zeta . D_xi W d xi
        and exact("-1/2") - 4 + exact("3/2") == -3  # T3: zeta . D_q W d q
        and -4 + k == exact("-7/4")  # d Psi*, d U : the d xi part
        and -3 + exact("3/2") == exact("-3/2")  # |T| |dq| part of d Psi*
    )


@theorem
def barrier_inequality_at_nine_quarters():
    """phi = r^k, k = 9/4: phi'' = r^(k-3)[k(k-1) r p^2 - k g] with r p^2 >= 9/5, g <= 26/25.
    Then k(k-1)(9/5) - k(26/25) = 2178/800, and minus 41/20 (= 2.05) is 538/800 = 0.6725 > 0.
    With A = 2 and f0 <= 1 this gives A * 0.6725 = 1.345 > f0."""
    k = exact("9/4")
    lhs = k * (k - 1) * exact("9/5") - k * exact("26/25")
    margin = lhs - exact("41/20")
    return (
        lhs == exact("2178/800")
        and margin == exact("538/800")
        and 2 * margin > 1
    )


@theorem
def radial_speed_floor_on_the_inner_region():
    """r <= M/16, p^2 >= 2(1-gamma)(1/r - 1/M) gives r p^2 >= 2 (1-gamma) (15/16) >= 9/5
    when 1 - gamma >= 24/25. Equality at gamma = 1/25."""
    return 2 * exact("24/25") * exact("15/16") == exact("9/5")


@theorem
def time_density_constant():
    """r p^2 >= 9/5 gives dtau = dr/p <= sqrt(5/9) r^(1/2) dr <= (3/4) r^(1/2) dr, since (3/4)^2 = 9/16 >= 5/9."""
    return exact("3/4") ** 2 >= exact("5/9") and exact("9/16") >= exact("5/9")


@theorem
def duration_of_the_second_region():
    """int_{M/16}^M dr/p <= (1-gamma)^(-1/2) (1/sqrt 2)(pi/2) M^(3/2).
    Squared: (pi^2/8)(25/24) <= 36/25, using pi <= 63/20 (3.15)."""
    pi_hi = exact("63/20")
    return pi_hi**2 / 8 * exact("25/24") <= exact("36/25") and pi_hi > exact("314/100")


@theorem
def integral_constants():
    """I_j = (3/4)/(j-3/2) + (6/5) 16^j. The four values used."""
    return (
        I(exact("3"), 4096) == exact("1/2") + exact("6/5") * 4096
        and I(exact("13/4"), 8192) == exact("3/7") + exact("6/5") * 8192
        and I(exact("9/4"), 512) == 1 + exact("6/5") * 512
        and I(exact("7/4"), 128) == 3 + exact("6/5") * 128
        and 8192**4 == 16**13 and 512**4 == 16**9 and 128**4 == 16**7
    )


@theorem
def second_region_covers_a_short_leg():
    """If M < 16 the whole leg lies in the second region and has duration <= (6/5) M^(3/2) < (6/5) 64,
    and (6/5) 16^j >= (6/5) 64 for j >= 3/2, so I_j still bounds int r^-j dtau."""
    return 64**2 == 16**3 and exact("6/5") * 64 == exact("384/5")


@theorem
def initial_data_of_the_variation():
    """|d zeta_0| <= |dx| + x|dN| + |d zeta_perp| <= 1 + 3/2 + 1 = 7/2, and the first contact needs
    |u'(0)| <= A phi'(0) = A (9/4) x with A = 2, x >= 1: 7/2 <= 9/2."""
    return 1 + exact("3/2") + 1 == exact("7/2") and exact("7/2") <= 2 * exact("9/4") * 1


@theorem
def first_region_zeta_bound():
    """|w| <= 7/2 + (41/10)(rho - 1) + 3/4 <= 5 rho for every rho = r^(3/4) >= 1."""
    rho = unknown("rho", above=0)
    with given(rho >= 1, example=[rho == 1]):
        s = exact("7/2") + exact("41/10") * (rho - 1) + exact("3/4") <= 5 * rho
        return show(s)


@theorem
def second_region_gronwall_numbers():
    """Scaled variables on M/16 <= r <= M. Coefficient a = 2.05 * 16^3 = 8396.8 <= 8400, omega = 92 >= sqrt(8400)
    (92^2 = 8464), duration <= 6/5, forcing c <= 1024 f0 <= 1024. Starting values u1 <= 1, w1 <= 7/2.
    Comparison solution <= e^(omega s) (u1 + w1/omega + c/a) and e^(omega s)(omega u1 + w1 + c/omega).
    e^111 <= 2^161. Then K_xi = 512 u_max and K_zeta = 8 w_max are both at most 2^171."""
    a = exact("41/20") * 4096
    om = 92
    e_exp = om * exact("6/5")
    u_fac = 1 + exact("7/2") / om + exact("1024") / exact("8400")
    w_fac = om + exact("7/2") + exact("1024") / om
    return (
        a == exact("41984/5")
        and a <= 8400
        and om**2 >= 8400
        and e_exp == exact("552/5")
        and 512 * u_fac <= 1024
        and 8 * w_fac <= 1024
    )


@theorem
def exponential_below_a_power_of_two():
    """e^111 <= 2^161: 111 log2(e) = 111 * 1.4426950 = 160.14. Checked with log2(e) <= 1.4427 = 14427/10000."""
    return 111 * exact("14427/10000") <= 161 and 111 * exact("14427/10000") > 160


@theorem
def energy_bootstrap_closes():
    """Y <= av + bv Y with bv <= 1/2 gives Y <= 2 av (Y finite)."""
    with given(Yv <= av + bv * Yv, bv <= exact("1/2"), Yv >= 0,
               example=[Yv == 1, av == 1, bv == exact("1/2")]):
        s = Yv <= 2 * av
        return show(s)


@theorem
def the_five_terms_sum_to_C_over_root_S():
    """With y = S^(-1/2) <= 1: T1 <= A1 y^4, T2 <= A2 y^2, T3 <= A3 y, T4 <= A4 y^5, T5 <= A5 y^2.
    Then T1+...+T5 <= (A1+A2+A3+A4+A5) y."""
    with given(y <= 1, t1 <= A1 * y**4, t2 <= A2 * y**2, t3 <= A3 * y, t4 <= A4 * y**5,
               t5 <= A5 * y**2,
               example=[y == 1, t1 == 1, t2 == 1, t3 == 1, t4 == 1, t5 == 1,
                        A1 == 1, A2 == 1, A3 == 1, A4 == 1, A5 == 1]):
        a1 = A1 * y**4 <= A1 * y
        a2 = A2 * y**2 <= A2 * y
        a4 = A4 * y**5 <= A4 * y
        a5 = A5 * y**2 <= A5 * y
        return show(t1 + t2 + t3 + t4 + t5 <= (A1 + A2 + A3 + A4 + A5) * y, using=[a1, a2, a4, a5])


@theorem
def derivative_of_B0_cancels_the_direction_term():
    """delta B0 = zeta . delta zeta with delta zeta = dx N + x dN + d zeta_perp, N . dN = 0,
    N . d zeta_perp = - zeta_perp . dN. Then the dN terms cancel: x zeta_perp.dN - x zeta_perp.dN = 0.
    Scalar check: let a = zeta_perp.dN. N.d zeta_perp = -a. zeta.delta zeta = x dx + x a + x(-a) + zeta_perp.d zeta_perp."""
    a = unknown("a")
    x = unknown("x")
    dx = unknown("dx")
    zz = unknown("zz")  # zeta_perp . d zeta_perp
    return (x * dx + x * a + x * (-a) + zz) == x * dx + zz


@theorem
def tidal_constants_at_theta_one_half():
    """At sigma0 = 1/2: 1/(sigma0^4) = 16, 1/(sigma0^3) = 8.
    C3 <= 3 l1 l2 * 16 <= 12; |D_q W_3| <= l1 l2 * 6 * 16 r/R^4 <= 24 r/R^4;
    |D_Y W_3| <= 2 l1 l2 * 6 * 16 r/R^4 <= 48 r/R^4; |D_q T| <= 2 mu * 8/R^3 = 16 mu/R^3;
    |D_Y T| <= 6 mu * 16 r/R^4 = 96 mu r/R^4."""
    q = exact("1/4")
    return (
        3 * q * 16 == 12
        and q * 6 * 16 == 24
        and 2 * q * 6 * 16 == 48
        and 2 * 8 == 16
        and 6 * 16 == 96
    )


@theorem
def scaling_of_W():
    """W = S^2 W_3(q, S xi). |W| <= 12 rho^2 S^-2 r^-4 (S^2 / S^4). D_q W = S^2 D_q W_3: 24 rho S^-2 r^-4.
    D_xi W = S^3 D_Y W_3: 48 rho S^-1 r^-4 (S^3 / S^4)."""
    return 2 - 4 == -2 and 3 - 4 == -1 and 2 - 4 == -2


@theorem
def p_prime_has_g():
    """p' = |h|^2/r^3 - 1/r^2 + xi.W/r = -(1/r^2)(1 - |h|^2/r - r xi.W)."""
    hh = unknown("hh")
    r = unknown("r", above=0)
    xw = unknown("xw")
    with given(example=[hh == 1, r == 2, xw == 3]):
        return show(hh / r**3 - 1 / r**2 + xw / r == -(1 / r**2) * (1 - hh / r - r * xw))


@theorem
def the_turn_term_is_tiny():
    """T4: |zeta(T)| <= h/M, |W(T)| <= 12 rho^2 S^-2 M^-4, |dT| <= (25/24) M^2 |dp|,
    |dp| <= (K_zeta + K_xi h) M^(3/4). Product power of M: -1 - 4 + 2 + 3/4 = -9/4. Coefficient 12 * 25/24 = 25/2."""
    return -1 - 4 + 2 + exact("3/4") == exact("-9/4") and 12 * exact("25/24") == exact("25/2")


# ---- Named sorries: the hand steps that this program does not check ----


@theorem
def leg_a_priori_bounds_by_continuity():
    """Section 4 of the .md: h, g, p^2 bounds and the integrals I_j, by a continuity argument in tau."""
    return sorry("hand: leg a priori bounds. h' = xi ^ W, p' = -g/r^2, p^2/2 = int_r^M g/s^2 ds; closes for S large")


@theorem
def kepler_flow_derivative_constants():
    """kappa_0 >= |D_y Phi|, kappa_1 >= |d_theta Phi|, kappa_2 >= |D_y^2 Phi|, kappa_3 >= |d_theta D_y Phi|,
    omega_1 >= |omega'(I)| on the compact set K (spin floor from d, energy band from E). Finite statement
    about the unforced Kepler flow; not shown here."""
    return sorry("explicit bounds for the derivatives of the unforced Kepler flow through a fraction theta of the period on K")


@theorem
def inner_leg_stays_in_the_kepler_set():
    """|q| <= rho_q and y(t) in K on the whole leg, from the energy range, and from gaps >= d on the leg."""
    return sorry("hand: osculating pericentre >= d/2 on a leg of many periods; |q| <= kappa/|I| <= rho_q")


@theorem
def beta_is_C1_across_zero():
    """Note 38 section 4: beta is C^1 across beta = 0. The covector estimate at beta = 0 is the limit of the estimate at beta > 0."""
    return sorry("note 38 section 4 (hand, read)")


@theorem
def gronwall_comparison_two_by_two():
    """u' <= w, w' <= a u + c with a, c >= 0 gives u <= U, w <= U' for the solution of U'' = a U + c with the same data."""
    return sorry("textbook comparison principle for a Metzler linear system")


@theorem
def beta_integral_is_half_pi():
    """int_0^1 sqrt(s/(1-s)) ds = pi/2 (Beta(3/2,1/2) = pi/2)."""
    return sorry("textbook")


@theorem
def energy_identity_with_psi_star():
    """E = n (I - Psi*) + f B_phys, with grad_q Psi* = T/1 and Psi*(0,Y) = 0 (s1-tidal item 6)."""
    return sorry("hand, from the potential of the three-body system split as in s1-tidal section 1")


@theorem
def time_reversal_of_the_leg():
    """The incoming leg of the section is the outgoing leg of the time-reversed flow (zeta -> -zeta, u -> -u).
    The equations, the constants, and the function 1 - x^2/2 are unchanged."""
    return sorry("hand: the system is reversible and W depends only on positions")
