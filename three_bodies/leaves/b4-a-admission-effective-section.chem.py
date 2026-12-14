from chemlean import *

# b4-a-admission-effective-section
#
# Node A residual a-admission-r31: the explicit effective P1 section of notes 15 and 16
# (a computable S0 and a constant B make the note-15/16 launch conditions hold for every
# crossing with R >= S0, including the Part 2 spin floor from d), and the seven analytic
# steps that p1-effective-section left as `sorry`.
#
# This program holds every exact algebraic core. Two things are new against the predecessor
# (the first draft of this leaf, and p1-effective-section):
#
#   1. It states the CORRECTED constant B. Two entries of the predecessor's B were wrong, a
#      third needed care:
#      the second variation carries three factors of M1 (M2 = L2 P1 M1^3, not L2 P1 M1^2);
#      the section-derivative cross term is theta F (grad P)^T, of norm <= Pp Fm^2 (the
#      predecessor had this right; the sibling a4 uses a larger factor P1); and the
#      far-pair entry of B must be 2 sup|DPhi|/rho, NOT 2 sup|Phi|/rho (sup|Phi| bounds the
#      STATE, not its differential, so the predecessor's entry was not a Lipschitz bound on
#      DPhi). The last correction is the one that makes B a valid transport constant.
#
#   2. It records the regularised-flow identity that removes the exponential from B (the
#      Levi-Civita lift 2|w'|^2 = kappa + eps r, whose right side is linear in r, so the
#      s-dynamics is a harmonic oscillator with no Gronwall exponent), and the rational
#      over-approximation that makes the section membership decidable. These replace the
#      predecessor's "(Open) a non-exponential B" and answer node A's "decidable rational
#      membership".
#
# The seven real-analysis steps are NOT steps of this program. They are named `sorry`s
# below (Part E) and each is proved by hand in the .md, resting only on H16 (notes 15 and
# 16, hand proofs under review) and on standard theorems (Gronwall, the mean value theorem,
# the comparison theorem for ODEs, connectedness). chemlean has no rule for them: its
# `gronwall` refuses a `K` that changes with time (docs/specs/growth.md) and its rates are
# scalar, so the matrix Gronwall of step R2 cannot even be stated. No float is used.
#
# JOINS BY READING (no program checks them); see the .md, section "Joins".
#   J1. Notes 15 and 16 are hand proofs, read in full in this worktree (H16).
#   J2. Banach (1938): a symmetric trilinear form attains its norm on the diagonal. Quoted,
#       not read; used only for ||D^3(1/r)|| <= 6/r^4.
#   J3. Units K = G(m1+m2+m3) = 1 by rescaling time; then G m_k <= 1.
#   J4. The standard real-analysis theorems used by the seven hand proofs.


# ---------------------------------------------------------------------------
# Part A. Exact geometry and algebra on the domain D'.
# ---------------------------------------------------------------------------


@theorem
def the_inner_energy_is_bounded_below_by_the_squared_spin():
    """With |u|^2 >= h^2/r^2: eps = |u|^2/2 - kappa/r >= h^2/(2r^2) - kappa/r
    = (h/r - kappa/h)^2/2 - kappa^2/(2h^2) >= -kappa^2/(2h^2). x = 1/r."""
    h, k, x = unknown("h", above=0), unknown("kappa", above=0), unknown("1 over r", above=0)
    with given(h > 0):
        return show(
            h**2 * x**2 / 2 - k * x + k**2 / (2 * h**2) >= 0,
            using=[(h * x - k / h) ** 2 >= 0],
        )


@theorem
def the_periapse_is_at_least_half_the_semilatus_rectum():
    """r_per = p/(1+e) with 0 <= e < 1 gives r_per > p/2, p = h^2/kappa."""
    p, e = unknown("p", above=0), unknown("e", above=0)
    with given(e < 1):
        return show(p / (1 + e) > p / 2)


@theorem
def the_polar_revolution_integral_is_four_pi_kappa_squared_over_h_cubed():
    """The rational core of R2's integral: with p = h^2/kappa,
    (2 kappa/h)(1/p) = 2 kappa^2/h^3, and the angular integral of
    (1 + e cos phi)/p over one revolution is 2 pi/p (Kepler's polar relation).
    Times 2 pi gives 4 pi kappa^2/h^3."""
    h, k = unknown("h", above=0), unknown("kappa", above=0)
    with given(h > 0, k > 0):
        return show((2 * k / h) * (k / h**2) == 2 * k**2 / h**3)


@theorem
def the_diagonal_of_the_third_derivative_of_one_over_r_is_at_most_six():
    """15 c^3 - 9 c lies in [-6, 6] on [-1, 1]: 6 - 15c^3 + 9c =
    (1-c)(15 c^2 + 15 c + 6) with the quadratic positive (discriminant
    225 - 360 < 0), and oddness gives the other side. This passes
    ||D^3(1/r)|| <= 6/r^4 through J2."""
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


# ---------------------------------------------------------------------------
# Part B. The corrections to the constant B.
# ---------------------------------------------------------------------------


@theorem
def the_second_variation_bound_carries_three_factors_of_the_first_variation():
    """R2 corrected. With U(t) = D^2 phi_t, U(0) = 0, the propagator bound
    ||U(t)|| <= int_0^t ||Psi(t,s)|| ||D^2F(s)|| ||J(s)||^2 ds has
    ||Psi(t,s)|| <= M1, ||D^2F|| <= L2 and ||J(s)|| <= M1, so three factors
    of M1: ||U|| <= L2 P1 M1^3. The first draft's M2 = L2 P1 M1^2 under-bounds
    (it drops the propagator factor). Here: for M1 >= 1, L2, P1 > 0,
    L2 P1 M1^3 >= L2 P1 M1^2, so the corrected constant dominates it."""
    M1, L2, P1 = (unknown(n, above=0) for n in ("M1", "L2", "P1"))
    with given(M1 >= 1, L2 > 0, P1 > 0):
        return show(L2 * P1 * M1**3 >= L2 * P1 * M1**2)


@theorem
def the_section_derivative_cross_term_is_bounded_by_pp_times_fm_squared():
    """DPhi = D phi_{theta P} + theta F (grad P)^T with |F| <= Fm,
    |grad P| = |P'(eps)| |grad eps| <= Pp Fm and 0 <= theta <= 1, so the
    cross-term norm is at most Pp Fm^2. This is the sharper form; the sibling
    a4 uses the larger P1 Pp Fm^2, which is also valid."""
    Fm, Pp, th = (unknown(n, above=0) for n in ("Fm", "Pp", "theta"))
    with given(th <= 1):
        return show(th * Fm * (Pp * Fm) <= Pp * Fm**2)


@theorem
def the_far_pair_entry_of_b_must_be_the_differential_bound_over_rho():
    """The transport term needs a GLOBAL Lipschitz constant of DPhi on D, i.e.
    Bp_glob := max(B0, 2 sup|DPhi|/rho) with B0 >= sup|DPhi|. For |y - y'| >= rho
    it suffices that |DPhi(y) - DPhi(y')| <= 2 sup|DPhi| <= (2 sup|DPhi|/rho)|y-y'|,
    i.e. 2 B0 <= (2 B0/rho) |y-y'| whenever |y-y'| >= rho > 0. The predecessor's
    entry 2 sup|Phi|/rho bounds the STATE Phi, not its differential, so it is not
    a Lipschitz bound on DPhi and B built from it need not bound the transport."""
    B0, rho, gap = (unknown(n, above=0) for n in ("B0", "rho", "|y minus y'|"))
    with given(rho > 0, gap >= rho):
        return show((2 * B0 / rho) * gap >= 2 * B0)


# ---------------------------------------------------------------------------
# Part C. Exact scalar cores of the seven analytic steps.
# ---------------------------------------------------------------------------


@theorem
def the_transport_inequality_closes_for_a_large_section():
    """R1 closing step: D <= c (3 z + 8 (z + D)) with c = C/sqrt(S) <= 1/20000
    gives D <= z/1000. D (1 - 8c) <= 11 c z and 1 - 8c >= 99/100."""
    D, z, c = (unknown(n, above=0) for n in ("D", "z", "C over sqrt S"))
    with given(c <= 1 / 20000, c * (3 * z + 8 * (z + D)) >= D):
        return show(z / 1000 >= D, using=[D * (1 - 8 * c) <= 11 * c * z, 1 - 8 * c >= 99 / 100])


@theorem
def the_cone_estimate_keeps_the_cone():
    """R5 first half: (6/256)(5z/4) + 2D <= z/16 when D <= z/1000, and
    5/16 <= (31/16)/5 = 31/80."""
    z = unknown("z", above=0)
    D = unknown("D", above=0)
    with given(z / 1000 >= D):
        return show((6 / 256) * (5 * z / 4) + 2 * D <= z / 16) and 5 / 16 <= 31 / 80


@theorem
def the_cone_second_derivative_core_uses_p_perpendicular_to_e():
    """R5 second half: p is perpendicular to e by construction, so the
    e-component of Delta Y''/beta is 2z + (error . e) with |error| <= z/16,
    giving z'' >= (2 - 1/16) beta z = 31 beta z /16; and
    |p''| <= beta (z/4 + z/16) = 5 beta z/16."""
    return 2 - 1 / 16 == 31 / 16 and 1 / 4 + 1 / 16 == 5 / 16 and 5 / 16 <= (31 / 16) / 5


@theorem
def the_cone_improvement_keeps_the_size_conditions_strict():
    """R5 conclusion: w' = z'' >= 31 beta z /16 > 0 gives w >= w0 on the
    prefix; |p''| <= 5 beta z /16 <= (5/31) z'' integrates with p'(0) = 0 to
    |p'| <= (w - w0)/5 < w/4, strictly improving condition (2)."""
    w, w0, pp = (unknown(x) for x in ("w", "w_0", "p'"))
    with given(w0 >= 0, w >= w0, abs(pp) <= (w - w0) / 5):
        return show(w >= w0) and show(5 * abs(pp) <= w)


@theorem
def the_torque_average_is_seven_thirds():
    """R4 (note 15): the mean of (3/2)(1 - t/4)^-3 over [0,1] is 7/3."""
    return 2 * ((3 / 4) ** (-2) - 1) == 14 / 9 and (3 / 2) * (14 / 9) == 7 / 3


@theorem
def the_spin_radial_cancellation_is_nonnegative():
    """R4 (note 15): with z' >= -7/(3x^3), v' <= -1/(2x^2) and x >= 1,
    (z - 14 v/3)' = z' - (14/3) v' >= (7/3)(1/x^2)(1 - 1/x) >= 0."""
    x = unknown("x", above=0)
    zp = unknown("z'")
    vp = unknown("v'")
    with given(x >= 1, zp >= -7 / (3 * x**3), vp <= -1 / (2 * x**2)):
        return show(zp - (14 / 3) * vp >= 0, using=[1 / x**3 <= 1 / x**2])


@theorem
def the_one_side_spin_loss_is_twenty_eight_thirds_q():
    """R4 (note 15): the worst spin loss on one side of the turn is
    (28/3) Q sqrt(1 - S/T), with v >= -2 sqrt(1 - S/T) on descent; the
    factor is (14/3) * 2."""
    Q = unknown("Q", above=0)
    root = unknown("sqrt 1 minus S over T", above=0)
    return show((28 / 3) * Q * root == (14 / 3) * Q * (2 * root))


@theorem
def the_spin_loss_fits_in_half_the_spin_floor():
    """R4: if the one-side loss is at most (28/3)Q and (28/3)Q <= sigma/2,
    then a starting spin s >= sigma keeps s >= sigma/2 =: sigma_floor after the
    ascent; with s = n h and sigma/(2n) = h0 this keeps h >= h0."""
    s, sigma, loss, Q = (unknown(x, above=0) for x in ("s", "sigma", "loss", "Q"))
    with given(s >= sigma, loss <= (28 / 3) * Q, sigma / 2 >= (28 / 3) * Q):
        return show(s - loss >= sigma / 2)


@theorem
def the_energy_condition_holds_above_the_section():
    """R4 energy persistence. With n eps0 = -2W, f(9 + H^2) <= W S and S > 0:
    E <= n eps0 + f(9 + H^2)/(2 S) <= -2W + W/2 = -3W/2 <= -W. So the total
    energy stays <= -W and the inner energy stays <= -W/(2n) = -w0."""
    W, S, f, H = (unknown(x, above=0) for x in ("W", "S", "f", "H"))
    n_eps0 = unknown("n eps0")
    with given(
        W > 0,
        S > 0,
        n_eps0 == -2 * W,
        f * (9 + H**2) <= W * S,
        example=[W == 2, S == 100, f == 1, H == 1, n_eps0 == -4],
    ):
        return show(
            n_eps0 + f * (9 + H**2) / (2 * S) <= -W, using=[f * (9 + H**2) / (2 * S) <= W / 2]
        )


@theorem
def the_spin_floor_threshold_is_half_kappa_d_over_four():
    """R7: sigma = n sqrt(kappa d)/4 gives 4 sigma^2/n^2 = kappa d/4."""
    n, k, d = (unknown(x, above=0) for x in ("n", "kappa", "d"))
    s = n * sqrt(k * d) / 4
    with given(n > 0, k > 0, d > 0):
        return show(4 * s**2 / n**2 == k * d / 4)


@theorem
def the_tidal_spin_inequality_chain_of_the_spin_floor():
    """R7 scalar core. With r >= d, r <= a and 4 sigma^2/n^2 <= kappa d/4:
    4 sigma^2/(n^2 r^3) <= kappa/(4 r^2). Then
    -kappa/r^2 + kappa/(4 r^2) + kappa/(4 a^2) <= -kappa/(2 a^2)."""
    k, r, d, a, s2 = (unknown(n, above=0) for n in ("kappa", "r", "d", "a", "4sigma^2 over n^2"))
    with given(r >= d, r <= a, s2 <= k * d / 4):
        return show(s2 / (r**3) <= k / (4 * r**2), using=[s2 / r <= k / 4]) and show(
            -k / r**2 + k / (4 * r**2) + k / (4 * a**2) <= -k / (2 * a**2),
            using=[1 / r**2 >= 1 / a**2],
        )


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
def the_condition_list_is_met_by_every_section_above_the_maximum():
    """The numbers of the S0 list are each <= S0 = max(...), so S >= S0 gives
    them all at once."""
    S, S0, c1, c2, c3 = (unknown(n, above=0) for n in ("S", "S0", "c1", "c2", "c3"))
    with given(c1 <= S0, c2 <= S0, c3 <= S0, S >= S0):
        return show(c1 <= S and c2 <= S and c3 <= S)


@theorem
def the_generic_threshold_is_far_above_the_special_family_threshold():
    """Size. In K = 1 units (time rescaled by c^2 = 1/6) the note 15 pair has
    kappa' = 2/3, h1' = 1/(2 sqrt 6), exponent 4 pi kappa'^2/h1'^3 =
    (768/9) pi sqrt 6 > 656. Then B^4 >= exp(4*656) > 2^2624 > 10^780. Only
    the exact integer parts are checked; the rescaling is by reading (J3)."""
    return 2**2624 > 10**780 and 768 * 314 * 2449 > 656 * 9 * 100 * 1000 and 2449**2 < 6 * 1000**2


# ---------------------------------------------------------------------------
# Part D. Two strengthening results: the exponential is removable (regularised
# flow) and the section membership is decidable (rational over-approximation).
# ---------------------------------------------------------------------------


@theorem
def the_levi_civita_lift_turns_the_kepler_flow_into_a_harmonic_oscillator():
    """q = w^2, r = |w|^2, w' = u conj(w)/2 in the Levi-Civita time dt = r ds.
    Then 2|w'|^2 = kappa + eps r with eps = |u|^2/2 - kappa/r: the right side is
    linear in r, so w'' = (eps/2) w is a harmonic oscillator of frequency
    nu = sqrt(|eps|/2) and the flow (4.2), (4.3) of b4-p-parabolic-a6 has no
    Gronwall exponent. This is the exact algebraic identity behind the removal
    of the exp(4 pi kappa^2/h1^3) in B (that leaf carries the whole bound)."""
    w1, w2, u1, u2 = (unknown(n) for n in ("w1", "w2", "u1", "u2"))
    kappa = unknown("kappa", above=0)
    q1 = w1 * w1 - w2 * w2
    q2 = 2 * w1 * w2
    r = w1 * w1 + w2 * w2
    p1 = (u1 * w1 + u2 * w2) / 2
    p2 = (u2 * w1 - u1 * w2) / 2
    uu = u1 * u1 + u2 * u2
    with given(r > 0, example=[w1 == 1, w2 == 0]):
        eps = uu / 2 - kappa / r
        return (
            show(2 * (p1 * p1 + p2 * p2) == kappa + eps * r)
            and show(r * r == q1 * q1 + q2 * q2)
            and show(2 * (p1 * w1 - p2 * w2) == u1 * r)
        )


@theorem
def a_rational_over_approximation_of_the_threshold_decides_the_section():
    """S0 is a computable real: pi, sqrt and exp enter only as positive
    constants with certified rational bounds (the sibling leaf checks pi in
    (314/100, 22/7) and the surd bounds). If S0 <= S0r for a rational S0r and
    S >= S0r then S >= S0, so the section membership S >= S0 is decided by the
    exact rational test S >= S0r whenever the truth is not exactly at the
    boundary. Scalar core: S0 <= S0r and S >= S0r give S >= S0."""
    S, S0, S0r = (unknown(n) for n in ("S", "S0", "S0r"))
    with given(S0r >= S0, S0r <= S, example=[S == 3, S0 == 2, S0r == 3]):
        return show(S >= S0)


# ---------------------------------------------------------------------------
# Part E. The seven analytic steps of notes 15 and 16, named `sorry`.
# Each is proved by hand in the .md (section 3), resting on H16 (J1) and the
# standard theorems of J4. chemlean cannot state them (see the .md, section 6).
# ---------------------------------------------------------------------------


@theorem
def kepler_flow_variation_bounds():
    """R2. On D' the first variation obeys ||D phi_t|| <= M1 =
    exp(P1 + 4 pi kappa^2/h1^3) (Gronwall with the coefficient 1 + 2 kappa/r^3,
    whose polar-angle integral over one revolution is 4 pi kappa^2/h^3 by Part A),
    and the second variation obeys ||U(t)|| <= L2 P1 M1^3 (Part B). The integrals
    and the tensor norm are in Part A; the Gronwall step and the
    variation-of-constants step are hand (J4). chemlean's `gronwall` refuses a
    time-changing coefficient and its rates are scalar, so this cannot be stated
    here. The regularised-flow route of Part D removes the exponent entirely."""
    return sorry("kepler_flow_variation_bounds")


@theorem
def neighbourhood_segment_in_D_prime():
    """R3. eps and h are C^1 on D; their gradients are bounded by
    Gm = 4 kappa/r1^2 + r_max + 2 u1 + r1 + 1 on the r1/2-ball around D
    (the section-2 value: the ball enlarges |u| and |q| by r1/2). With
    rho = min(r1/2, (w0/2)/Gm, (h0/2)/Gm) and |y - y'| < rho, the mean value
    theorem keeps eps <= -w0/2 and h >= h0/2 on the segment, so it lies in D'.
    The gradient arithmetic is Part A; the MVT step is hand (J4)."""
    return sorry("neighbourhood_segment_in_D_prime")


@theorem
def transport_estimate_with_B():
    """R1. Note 16 section 3: B^2|Delta eps| + B d|T_1| + B|Delta T| <=
    C[(w0+w)/sqrt(S) + (z+d)/m^2] with C = 64 J B^2, integrating to
    D <= C[3z + 8(z+D)]/sqrt(S), with B the CORRECTED Part B constant. The
    closing scalar is Part C; the vector sub-bounds (|Delta eps|, |T|, |Delta T|)
    and the angle-supremum step are hand (J4)."""
    return sorry("transport_estimate_with_B")


@theorem
def spin_and_energy_persist_on_ascent():
    """R4. Note 15: on an unresolved ascent the far potential magnitude is
    < W/2 and the outer kinetic energy is >= 0, so the inner energy stays
    <= -W/2 (specific <= -w0); the spin loses at most (28/3)Q <= sigma/2, so
    h stays >= h0. The energy scalar and the loss/cancellation constants are
    Part C; the ODE comparison is hand (J4)."""
    return sorry("spin_and_energy_persist_on_ascent")


@theorem
def cone_improvement():
    """R5. Note 16 section 4: with D <= z/1000, |Delta Y''/beta - (2ze - p)|
    <= z/16, so z'' >= 31 beta z/16 and |p''| <= 5 beta z/16, giving
    w >= w0 and |p'| <= (w-w0)/5. The fractions and the p-perpendicular-e core
    are Part C; the derivative/Taylor estimate is hand (J4)."""
    return sorry("cone_improvement")


@theorem
def critical_shot_exists():
    """R6. Note 16 section 2: the returning speeds T and the escaping speeds F
    are nonempty, open and disjoint in the connected speed interval, so the
    complement is nonempty; a speed there leaves with R -> infinity and R' -> 0.
    Continuous dependence and connectedness are hand (J4). Not needed for the
    definition of S0, only for the use."""
    return sorry("critical_shot_exists")


@theorem
def spin_floor_from_hit_floor():
    """R7. Note 16 section 6: if the inner spin were <= sigma = n sqrt(kappa d)/4
    at the crossing, the radial equation would give r'' <= -kappa/(2a^2) for time T
    while |r'| <= V, which is impossible; so the spin is >= sigma. The inequality
    chain and the threshold are Part C; the comparison argument is hand (J4)."""
    return sorry("spin_floor_from_hit_floor")
