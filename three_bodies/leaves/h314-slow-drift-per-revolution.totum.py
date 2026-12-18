"""Scalar checks for leaf h314-slow-drift-per-revolution (note 183 section 1; note 184 section 1; note 52).

Joins by reading, not checked here (the markdown lists them as J1 to J8):
  * the Hamiltonian H = Hi + rho B + U on the tubes of note 52, U = -Psi, and the circle action of Hi;
  * the analytic step estimate (1) of note 52 section 2 and the constants K, M_a there;
  * that the data of the band fit the hypotheses b = O(p^3), d = O(p^6) of note 52 section 3;
  * the outer identities 1/R = K (1 + A.N)/|h|^2, B = K^2 (|A|^2 - 1)/(2|h|^2), B >= -K/R;
  * the weak floor bounds r <= rmax, R >= 1/(4 p^2) on a safe prefix (note 184 section 1, leaf h313);
  * Psi = lambda F(Y, q), F = alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R (note 95). J6, the
    bound |dF/dY| <= c r^2 / R^4 for r <= R/2, is shown in leaf h311 with c = (1803/18) alpha beta
    (`the_gradient_of_the_tide_is_order_r_squared_over_R_to_the_4`), with the joins J2 (a), (b)
    and (d) of that program's docstring; so |dPsi/dY| <= (1803/18) gamma r^2/R^4, as
    lambda alpha beta = gamma.
  * J5, split in two (2026-12-17). Its rotation half (every generator is rotation invariant, so
    {L, chi} = 0 and L o P = L) is `the_total_spin_is_kept_exactly` of leaf h21, called here and
    open there: the same generators (primitives along the circle action of note 52), the same
    map P and the same claim, with more (p is a constant for every bracket). Its E half is a
    definition, joined by reading: D is what the steps leave, D = H o P - Hi - rho B - Z (section
    3 of the .md: each step's new remainder is exact), so H o P = Hi + rho B + Z + D; and for
    x = P(x'), (H o P)(x') = H(x) = E. No estimate enters it.
  * J7 is shown (2026-12-17) from J2, J3 and J4, which stay named sorries, with these joins:
    (a) P is the composition of the time-one flows of chi_1, ..., chi_S (sections 3 and 4 of the
    .md), and I' = I o P^-1, so I - I' is the change of I from y = P^-1(x) to x along them;
    (b) along the flow of chi_k each coordinate moves at a rate at most m(chi_k) in size, and I at
    the rate dI(X_chi_k), at most lip m(chi_k) with lip = sup |dI| on the tube (J4); the flow
    line stays in the tube (J2's flow condition); (c) m(chi_k) <= ||chi_k|| <= M_a ||D|| (J2, as
    ||G|| = max(sup |G|, m(G))), ||U|| = d <= d1 p^6 (J3), and each step at least halves ||D|| (the
    bound (mu/delta) r of .md section 3, with `step_condition_is_met_for_small_p`); (d) the
    displacement in the ambient norm is at most the sum of the lengths of the flow lines (the
    triangle inequality of the norm); (e) t = (I - 1)/p^2 and t' = (I' - 1)/p^2.
Checked here: scalar inequalities, the weight counts of the iteration, the inductions, and J7.
Not checked: the other analytic estimates; each is a named sorry.
"""

from totum import *

_h311 = use("h311-floor-small-eccentricity")
_h21 = use("h21-equivariant-normal-form")


@theorem
def outer_ellipse_stays_off_the_parabola():
    """f = -rho B/p^2 >= d and 2 h2 p^2 >= K give 1 - |A|^2 >= d/(rho K) > 0 (so |A| <= 1 - kappa(d))."""
    rho, K, d, f, p2, h2, B, A2 = (
        unknown(n) for n in ("rho", "K", "d", "f", "p2", "h2", "B", "A2")
    )
    with given(
        rho > 0,
        K > 0,
        d > 0,
        p2 > 0,
        h2 > 0,
        f >= d,
        rho * B == -f * p2,
        2 * h2 * B == K * K * (A2 - 1),
        2 * h2 * p2 >= K,
        example=[rho == 10, K == 1, d == 1, f == 1, p2 == 1, h2 == 1, B == -1 / 10, A2 == 4 / 5],
    ):
        # 1 - A2 = -2 B h2 / K^2 = 2 f p2 h2 / (rho K^2) >= f / (rho K)
        return (
            show(K * K * (1 - A2) == 2 * f * p2 * h2 / rho)
            and show(rho * K * (1 - A2) >= f)
            and show(rho * K * (1 - A2) >= d)
        )


@theorem
def scaled_outer_radius_and_speed_are_bounded():
    """B >= -K/R and f = -rho B/p^2 >= d give p^2 R <= rho K/d; R >= 1/(4 p^2) and V^2 R = 2(B R+K) give V^2 <= 8 K p^2."""
    rho, K, d, f, p2, R, B, V2 = (unknown(n) for n in ("rho", "K", "d", "f", "p2", "R", "B", "V2"))
    with given(
        rho > 0,
        K > 0,
        d > 0,
        p2 > 0,
        R > 0,
        f >= d,
        rho * B == -f * p2,
        R * B >= -K,
        V2 * R == 2 * (B * R + K),
        V2 >= 0,
        4 * p2 * R >= 1,
        B <= 0,
        example=[
            rho == 10,
            K == 1,
            d == 1,
            f == 1,
            p2 == 1,
            R == 1 / 4,
            B == -1 / 10,
            V2 == 39 / 5,
        ],
    ):
        far = show(R * f * p2 <= rho * K) and show(R * d * p2 <= rho * K)
        # V2 = 2 (B + K/R) <= 2 K/R <= 8 K p^2, since 1/R <= 4 p^2
        fast = show(V2 * R <= 2 * K) and show(V2 <= 8 * K * p2)
        return far and fast


@theorem
def binding_rate_is_p_to_the_seventh():
    """dB/dt = V . dPsi/dY / rho. With V^2 <= 8 K q, |dPsi/dY| <= c rm^2 R^-4, R^-1 <= 4 q (q = p^2):
    |df/dt|^2 = rho^2 (dB/dt)^2 / q^2 <= 8 K c^2 rm^4 256^2 q^7, i.e. |df/dt| = O(p^7)."""
    K, c, rm, q, rho, V2, G2, Bdot2, fdot2, Rinv = (
        unknown(n) for n in ("K", "c", "rm", "q", "rho", "V2", "G2", "Bdot2", "fdot2", "Rinv")
    )
    with given(
        K > 0,
        c > 0,
        rm > 0,
        q > 0,
        rho > 0,
        V2 >= 0,
        G2 >= 0,
        Rinv > 0,
        Rinv <= 4 * q,
        V2 <= 8 * K * q,
        G2 <= c * c * rm * rm * rm * rm * Rinv * Rinv * Rinv * Rinv * Rinv * Rinv * Rinv * Rinv,
        # Cauchy-Schwarz: (V . g)^2 <= V2 G2 and Bdot = V.g/rho
        rho * rho * Bdot2 <= V2 * G2,
        fdot2 * q * q == rho * rho * Bdot2,
        example=[
            K == 1,
            c == 1,
            rm == 1,
            q == 1,
            rho == 1,
            V2 == 0,
            G2 == 0,
            Rinv == 1,
            Bdot2 == 0,
            fdot2 == 0,
        ],
    ):
        rinv8 = Rinv * Rinv * Rinv * Rinv * Rinv * Rinv * Rinv * Rinv
        top8 = 65536 * q * q * q * q * q * q * q * q
        return (
            show(rinv8 <= top8)
            and show(G2 <= c * c * rm * rm * rm * rm * top8)
            and show(fdot2 * q * q <= 8 * K * q * c * c * rm * rm * rm * rm * top8)
        )


@theorem
def weight_count_of_the_iteration():
    """Weights: U has weight 6, rho B has field weight 3. The first step (loss 1/2) leaves weight 6+3=9,
    each further step (loss 1/(2(S-1))) adds 3. After S steps the weight is 6+3S. For every n from 9 to 200
    the step count S = ceil((n-6)/3) gives weight >= n, and one step fewer does not (for n > 9)."""
    ok = True
    for n in range(9, 201):
        S = -((-(n - 6)) // 3)
        ok = ok and (6 + 3 * S >= n) and (S >= 1) and (n == 9 or 6 + 3 * (S - 1) < n)
    return ok


@theorem
def action_drift_exponent():
    """|dI'/dt| <= C p^n and t' = (I'-1)/p^2 give |dt'/dt| <= C p^(n-2). For n = N + 2 the rate is O(p^N);
    over a revolution (time <= 7) and over a secular window of M p^-3 outer units it is O(p^N), O(p^(N-3))."""
    return all((N + 2) - 2 == N and N - 3 == (N + 2) - 5 for N in range(0, 100))


@theorem
def geometric_decay_of_the_remainder():
    """One step maps a remainder of size r to at most theta r with theta = mu/delta. If the first remainder is
    at most R1 then after any number of further steps r <= bound, bound multiplying by theta each time."""
    r, bound, theta, new = (unknown(n) for n in ("r", "bound", "theta", "new"))
    with given(theta >= 0, theta <= 1 / 2):
        return repeats(
            [(r, new), (bound, bound * theta)],
            start=[(r, 1), (bound, 1)],
            keeps=[r <= bound, r >= 0, bound >= 0],
            new=[new],
            each=[new >= 0, new <= theta * r],
        )


@theorem
def step_condition_is_met_for_small_p():
    """mu <= mu1 p^3 and delta = 1/(2 S): the flow condition mu <= delta/2 holds once p^3 <= 1/(4 S mu1).
    The product (mu/delta)^S is then at most (2 S mu1)^S p^(3S)."""
    mu1, S, p3, mu = (unknown(n) for n in ("mu1", "S", "p3", "mu"))
    with given(mu1 > 0, S > 0, p3 > 0, 4 * S * mu1 * p3 <= 1, mu <= mu1 * p3):
        return (
            show(mu <= 1 / (4 * S))
            and show(2 * S * mu <= 2 * S * mu1 * p3)
            and show(2 * S * mu <= 1 / 2)
        )


@theorem
def crossing_time_in_outer_periods_grows_like_p_to_the_3_minus_N():
    """Time at least w p^-N / C; one outer period is of order p^-3; so the count is p^(3-N), which is a negative
    power of p (large) exactly when N > 3. The exponent is (-N) - (-3) = 3 - N."""
    return all((-N) - (-3) == 3 - N and (3 - N < 0) == (N > 3) for N in range(0, 200))


@theorem
def crossing_a_band_in_t_takes_a_long_time():
    """If |dt'/dt| <= C p^(n-2) =: rate and t' must change by w > 0, the time is at least w / rate."""
    w, rate, T, change = (unknown(n) for n in ("w", "rate", "T", "change"))
    with given(w > 0, rate > 0, T >= 0, change >= w, change <= rate * T):
        return show(rate * T >= w) and show(T * rate >= w)


@theorem
def band_in_f_and_band_in_t_differ_by_a_small_constant():
    """f = t' - e0 + kap with |kap| <= kap0 < d. If f must go from 6d to d then t' goes from above 5d to below 2d
    (e0 absorbed in kap0); the middle part 2d <= t' <= 5d has width 3d, and f stays in [d, 6d] there."""
    d, kap0, f, t, k = (unknown(n) for n in ("d", "kap0", "f", "t", "k"))
    with given(
        d > 0,
        kap0 >= 0,
        kap0 < d,
        k >= -kap0,
        k <= kap0,
        f == t + k,
        t >= 2 * d,
        t <= 5 * d,
        example=[d == 1, kap0 == 0, f == 2, t == 2, k == 0],
    ):
        return show(f > d) and show(f < 6 * d)


# --- J2, J3, J4: open steps, named once so that J7 can rest on them (2026-12-17) ---------------


@theorem
def j2_the_one_step_estimate_of_note_52():
    """J2, read from note 52 section 2 and not re-derived (Cauchy estimates on complex tubes)."""
    return sorry(
        "J2: the one-step analytic estimate (1) of note 52 section 2: on nested invariant complex tubes, "
        "for the flow of chi with K ||chi|| <= delta, ||P_v G - G|| <= (K/delta) ||chi|| m(G), and "
        "||A D||, ||chi|| <= M_a ||D|| with no loss of width"
    )


@theorem
def j3_the_band_meets_the_hypotheses_of_note_52():
    """J3, the sizes of rho B and U on a fixed invariant complex tube around Kd."""
    return sorry(
        "J3: the data of the band satisfy the hypotheses of note 52 section 3 on a fixed invariant tube "
        "(compact outer ellipses with |A| <= 1 - kappa(d), |xi| in [1/4, rho K/d], |zeta|^2 <= 8K, near-circular "
        "inner ellipses, rotation invariant): m(rho B) <= b1 p^3 and ||U|| <= d1 p^6 with U = -Psi"
    )


@theorem
def j4_the_action_moves_only_with_the_remainder():
    """J4, the commutations of I and the bound on dI on the tube."""
    return sorry(
        "J4: {I, Hi} = 0, {I, rho B} = 0 and {I, Z} = 0 for the normalised Z of note 52 (3), so "
        "dI/dt = {I, D} and |{I, D}| <= sup|dI| m(D) on the tube; dI is bounded there"
    )


# --- J7: the displacement of the normal form, from J2, J3 and J4 (2026-12-17) ------------------
# v runs over the time 0..1 of one step's flow; z is one coordinate and i the action I along it; g
# and h are their rates, another number at each v; m = m(chi_k) and lip = sup |dI| are fixed.

_v, _z, _g, _i, _h = unknown("v"), unknown("z"), unknown("g"), unknown("i"), unknown("h")
_z0, _i0, _m, _lip = unknown("z0"), unknown("i0"), unknown("m"), unknown("lip")


@theorem
def a_flow_line_of_one_step_moves_a_coordinate_and_the_action_by_at_most_its_bounds():
    """J7, one step: the mean value along a flow line, by `lasts`.

    Along the flow of chi_k (v from 0 to 1), a coordinate z moves at a rate g with |g| <= m, and
    the action at a rate h with |h| <= lip m. Then z0 - m v <= z <= z0 + m v and
    i0 - lip m v <= i <= i0 + lip m v at every v: at v = 1, at most m and lip m.
    """
    return lasts(
        [(_v, 1), (_z, _g), (_i, _h)],
        always=[],
        never_falls=[
            _z - _z0 + _m * _v >= 0,
            _z0 + _m * _v - _z >= 0,
            _i - _i0 + _lip * _m * _v >= 0,
            _i0 + _lip * _m * _v - _i >= 0,
        ],
        throughout=[_g <= _m, _g >= -_m, _h <= _lip * _m, _h >= -_lip * _m],
        example=[
            _v == 0,
            _z == 0,
            _z0 == 0,
            _i == 0,
            _i0 == 0,
            _m == 1,
            _lip == 1,
            _g == 0,
            _h == 0,
        ],
    )


@theorem
def the_steps_move_a_point_and_the_action_by_at_most_two_m_a_d():
    """J7, the sum over the steps (note 52 (2)), by `repeats`.

    r is the size ||D|| of the remainder before a step; it starts at d and at least halves at each
    step (section 4). Step k moves a point along a flow line of length at most step <= M_a r
    (m(chi_k) <= ||chi_k|| <= M_a ||D||, J2), and the action by istep <= lip step. Then after any
    number of steps the sum w of the lengths and the change iw of the action keep
    w + 2 M_a r <= 2 M_a d and iw <= lip w: so w <= 2 M_a d and iw <= 2 lip M_a d.
    """
    ma, lip, d = unknown("Ma"), unknown("lip"), unknown("d")
    r, w, iw = unknown("r"), unknown("w"), unknown("iw")
    rn, step, istep = unknown("rn"), unknown("step"), unknown("istep")
    with given(ma > 0, lip >= 0, d >= 0):
        return repeats(
            [(r, rn), (w, w + step), (iw, iw + istep)],
            start=[(r, d), (w, 0), (iw, 0)],
            keeps=[w + 2 * ma * r <= 2 * ma * d, iw <= lip * w, r >= 0, w >= 0, iw >= 0],
            new=[rn, step, istep],
            each=[rn >= 0, 2 * rn <= r, step >= 0, step <= ma * r, istep >= 0, istep <= lip * step],
            example=[
                ma == 1,
                lip == 1,
                d == 1,
                r == 1,
                w == 0,
                iw == 0,
                rn == 1 / 2,
                step == 1,
                istep == 1,
            ],
        )


@theorem
def the_action_moves_by_order_p6_and_t_by_order_p4():
    """J7, the end. With w <= 2 M_a d, d <= d1 p^6 (J3) and |I - I'| <= lip w: the displacement is
    at most 2 M_a d1 p^6, |I - I'| <= 2 lip M_a d1 p^6, and t - t' = (I - I')/p^2 gives
    |t - t'| <= 2 lip M_a d1 p^4."""
    lip, ma, d, d1, p = unknown("lip"), unknown("Ma"), unknown("d"), unknown("d1"), unknown("p")
    w, di, dt = unknown("w"), unknown("dI"), unknown("dt")
    with given(
        lip >= 0,
        ma > 0,
        d >= 0,
        d1 > 0,
        p > 0,
        w >= 0,
        w <= 2 * ma * d,
        d <= d1 * p**6,
        di <= lip * w,
        di >= -lip * w,
        dt * p**2 == di,
        example=[lip == 1, ma == 1, d == 1, d1 == 1, p == 1, w == 0, di == 0, dt == 0],
    ):
        return (
            show(w <= 2 * ma * d1 * p**6)
            and show(di <= 2 * lip * ma * d1 * p**6)
            and show(di >= -2 * lip * ma * d1 * p**6)
            and show(dt <= 2 * lip * ma * d1 * p**4)
            and show(dt >= -2 * lip * ma * d1 * p**4)
        )


@theorem
def j7_the_displacement_of_the_normal_form():
    """J7, shown on 2026-12-17 from J2, J3 and J4 (which stay open) and the checked steps above.

    The normal form moves points by at most 2 M_a d <= 2 M_a d1 p^6 in the ambient norm (note 52
    (2)), so |I - I'| <= 2 lip M_a d1 p^6 and |t - t'| <= 2 lip M_a d1 p^4, with lip = sup |dI|
    on the tube (J4). Joins by reading: J7 (a) to (e) of the module docstring.
    """
    return (
        j2_the_one_step_estimate_of_note_52()
        and j3_the_band_meets_the_hypotheses_of_note_52()
        and j4_the_action_moves_only_with_the_remainder()
        and geometric_decay_of_the_remainder()
        and step_condition_is_met_for_small_p()
        and a_flow_line_of_one_step_moves_a_coordinate_and_the_action_by_at_most_its_bounds()
        and the_steps_move_a_point_and_the_action_by_at_most_two_m_a_d()
        and the_action_moves_by_order_p6_and_t_by_order_p4()
    )


@theorem
def h314_slow_drift_per_revolution():
    """The statement of the leaf: the scalar parts shown above, and the analytic parts.

    J6 (|dF/dY| <= (1803/18) alpha beta r^2/R^4 for r <= R/2) is shown in leaf h311 and called
    here. J5's rotation half is leaf h21's `the_total_spin_is_kept_exactly` (open there), and its
    E half is a definition (module docstring). J7 is shown from J2, J3 and J4. The other analytic
    parts (J2, J3, J4, J9) are named gaps.
    """
    return (
        outer_ellipse_stays_off_the_parabola()
        and scaled_outer_radius_and_speed_are_bounded()
        and binding_rate_is_p_to_the_seventh()
        and weight_count_of_the_iteration()
        and action_drift_exponent()
        and geometric_decay_of_the_remainder()
        and step_condition_is_met_for_small_p()
        and crossing_a_band_in_t_takes_a_long_time()
        and crossing_time_in_outer_periods_grows_like_p_to_the_3_minus_N()
        and band_in_f_and_band_in_t_differ_by_a_small_constant()
        and j2_the_one_step_estimate_of_note_52()
        and j3_the_band_meets_the_hypotheses_of_note_52()
        and j4_the_action_moves_only_with_the_remainder()
        and _h21.the_total_spin_is_kept_exactly()
        and _h311.the_gradient_of_the_tide_is_order_r_squared_over_R_to_the_4()
        and sorry(
            "J9: for time at most 7 the complex flow of Hi + rho B + Z + D maps a fixed tube into the next larger "
            "one (Hi preserves the invariant tubes; the rest has field O(p^3) on them), so Cauchy gives every "
            "derivative of the return increment of t' on a smaller tube at the same order in p"
        )
        and j7_the_displacement_of_the_normal_form()
    )
