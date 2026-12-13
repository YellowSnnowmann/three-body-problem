"""Algebra behind r2-g5-p2-ivt-criterion-for-later-preimages.md (second round).

Checked here, in exact algebra or by `lasts`, under the stated `given` facts:
  - the start leg: R - S = v t + c t^2 / 2 with c < 0 has one more zero, inward (section 3);
  - a transversal crossing time moves continuously with the offset (linear model);
  - a graze-born crossing has outward speed sqrt(2 c eps), small, so Delta < -kappa there
    when v* >= 2 kappa (section 4, Proposition G_k);
  - an inserted value below -2 kappa < 0 does not change the sign of a maximum (Prop. G_k);
  - the ascent sandwich (1/R - 1/Rm) <= R'^2 <= 4 (1/R - 1/Rm) from -2/R^2 <= R'' <= -1/(2R^2):
    the two monotone quantities, by `lasts` with w >= 0 and the R'' bounds `throughout` (assumed:
    the ascent window and H16 (a));
  - the drift integral pieces: (2 sqrt 2 / 3) S^(-3/2) and 8 Rm^(-3/2) (section 6, Lemma DR0);
  - the inner angle grows at rate >= s0 / a^2 (section 6, winding).
Not checked (named sorries, see --sorries): the intermediate value theorem; connectedness of a
limit set; continuous dependence on data; H16 in its exterior reading with H_ret; the tidal rate
bound of the s1 leaf; and the open residue NICE + SIGN (section 7).
No float run. No outside source was read.
"""

from chemlean import *

# ---------------------------------------------------------------- local models (section 3, 4)


@theorem
def the_start_leg_has_one_more_zero_and_it_is_inward():
    """R - S = v t + c t^2 / 2, c < 0, v > 0: zero tau = -2 v / c > 0, and R'(tau) = -v."""
    v, c = unknown("v"), unknown("c")
    with given(v > 0, c < 0):
        tau = -2 * v / c
        return show(tau > 0) and show(v * tau + c * tau**2 / 2 == 0) and show(v + c * tau == -v)


@theorem
def a_transversal_crossing_time_is_a_continuous_function_of_the_offset():
    """Linear model near T0: g(t) = a + r (t - T0), r > 0. Zero at T0 - a / r."""
    a, r, t0 = unknown("a"), unknown("r"), unknown("T0")
    with given(r > 0):
        zero = t0 - a / r
        return show(a + r * (zero - t0) == 0) and show(zero - t0 == -a / r)


@theorem
def a_graze_born_crossing_is_slow():
    """Near a graze at tg with R'' = -c < 0: R - S = eps - c (t - tg)^2 / 2. For eps = c s^2 / 2
    the outward zero is tg - s, and the outward speed there is c s, whose square is 2 c eps."""
    c, s = unknown("c"), unknown("s")
    with given(c > 0, s > 0):
        eps = c * s**2 / 2
        t = -s  # tg = 0
        height = eps - c * t**2 / 2
        slope = -c * t
        return show(height == 0) and show(slope > 0) and show(slope**2 == 2 * c * eps)


@theorem
def a_slow_crossing_has_delta_below_minus_kappa():
    """Delta = v - vstar. If 0 <= v < kappa and vstar >= 2 kappa, then Delta < -kappa."""
    v, vs, k = unknown("v"), unknown("vstar"), unknown("kappa")
    with given(k > 0, v >= 0, v < k, vs >= 2 * k):
        return show(v - vs < -k)


@theorem
def a_value_below_minus_two_kappa_does_not_change_the_sign_of_a_maximum():
    """If the old maximum m is positive and the new entry g is at most -2 kappa < 0, then
    max(m, g) = m: g < m. If m < 0 then max(m, g) < 0 too. (Proposition G_k, step 2.)"""
    m, g, k = unknown("m"), unknown("g"), unknown("kappa")
    with given(k > 0, g <= -2 * k, m > 0):
        positive_case = show(g < m)
    with given(k > 0, g <= -2 * k, m < 0):
        negative_case = show(g < 0)
    return positive_case and negative_case


# ---------------------------------------------------------------- ascent sandwich (section 6)

# rho = 1/R, so rho' = -w rho^2. This keeps every rate a polynomial.
rho, w, acc = unknown("rho"), unknown("w"), unknown("acc")
start_low, start_high = unknown("G0"), unknown("H0")


@theorem
def r_prime_squared_minus_four_over_r_never_falls_on_an_ascent():
    """H = w^2 - 4 rho has H' = 2 w (acc + 2 rho^2) >= 0 while w >= 0 and acc >= -2 rho^2.
    With H = -4/Rm at the apex, w^2 <= 4 (1/R - 1/Rm) before it."""
    return lasts(
        [(rho, -w * rho**2), (w, acc)],
        always=[],
        never_falls=[w**2 - 4 * rho >= start_high],
        throughout=[rho > 0, w >= 0, acc >= -2 * rho**2],
    )


@theorem
def r_prime_squared_minus_one_over_r_never_rises_on_an_ascent():
    """G = w^2 - rho has G' = 2 w (acc + rho^2 / 2) <= 0 while w >= 0 and acc <= -rho^2 / 2.
    With G = -1/Rm at the apex, w^2 >= 1/R - 1/Rm before it."""
    return lasts(
        [(rho, -w * rho**2), (w, acc)],
        always=[],
        never_falls=[start_low - (w**2 - rho) >= 0],
        throughout=[rho > 0, w >= 0, 2 * acc <= -(rho**2)],
    )


@theorem
def far_from_the_apex_the_speed_is_at_least_a_fixed_share():
    """For S <= R <= Rm / 2: 1/R - 1/Rm >= 1/(2 R), so 1/|R'| <= sqrt(2 R)."""
    r, rm = unknown("R"), unknown("Rm")
    with given(r > 0, rm >= 2 * r):
        return show(1 / r - 1 / rm >= 1 / (2 * r))


@theorem
def the_far_piece_of_the_drift_integral():
    """Integrand R^-3 / |R'| <= sqrt 2 R^(-5/2). With R = u^2, dR = 2 u du, the integral of
    R^(-5/2) dR is that of 2 u^-4 du, whose antiderivative is -(2/3) u^-3 = -(2/3) R^(-3/2).
    So the far piece is at most (2 sqrt 2 / 3) S^(-3/2)."""
    u = unknown("u")
    with given(u > 0):
        return show(change(-(exact(2) / 3) / u**3, [(u, 1)]) == 2 / u**4) and show(
            (1 / u**5) * (2 * u) == 2 / u**4
        )


@theorem
def the_apex_piece_of_the_drift_integral():
    """For Rm/2 <= R <= Rm the integrand is sqrt(Rm) R^(-5/2) (Rm - R)^(-1/2) <=
    sqrt(Rm) (Rm/2)^(-5/2) (Rm - R)^(-1/2), and the last factor integrates to 2 sqrt(Rm / 2).
    With Rm = m^2 and r2 = sqrt 2 the product is 8 / m^3 = 8 Rm^(-3/2)."""
    m, r2 = unknown("m"), unknown("r2")
    with given(m > 0, r2 > 0):
        product = m * (r2**5 / m**5) * (2 * m / r2)
        identity = show(product == 2 * (r2**2) ** 2 / m**3)
    # with r2^2 = 2 the right side is 2 * 2^2 / m^3:
    return identity and 2 * 2**2 == 8


@theorem
def the_inner_angle_turns_at_a_rate_bounded_below():
    """d(angle of q)/dt = s / r^2 with spin s >= s0 > 0 and 0 < r <= a: rate >= s0 / a^2."""
    s, s0, r, a = unknown("s"), unknown("s0"), unknown("r"), unknown("a")
    with given(s0 > 0, s >= s0, r > 0, r <= a):
        return show(s / r**2 >= s0 / a**2)


# ---------------------------------------------------------------- named sorries


@theorem
def intermediate_value_theorem_on_a_connected_set():
    """A continuous real function on a connected set with a value < 0 and a value > 0 has a zero."""
    return sorry("textbook: the continuous image of a connected set is an interval")


@theorem
def the_limit_set_of_a_curve_in_a_compact_set_is_compact_connected_and_non_empty():
    """L = intersection over eps of the closure of P_in(x_v), v in (v* - eps, v*)."""
    return sorry("textbook: nested compact connected sets have a compact connected non-empty intersection")


@theorem
def the_flow_depends_continuously_on_the_state_on_a_compact_time_interval():
    """Used for continuity of every crossing map away from collisions."""
    return sorry("textbook: continuous dependence for ODE (Picard-Lindelof)")


@theorem
def h16_holds_on_the_whole_exterior_and_the_family_is_kept_by_an_excursion():
    """H16 (a) bounds on R >= S on ascent and descent, and H_ret: the reversed return state
    of a turning start lies in Fam again (the slack issue of H16 (a+))."""
    return sorry("hypothesis H16 (exterior reading) and H_ret, note 16, hand proof under review")


@theorem
def slow_data_move_at_rate_at_most_c_over_r_cubed_on_the_exterior():
    """|d slow / dt| <= C_tide / R^3 on R >= S, from |T| <= C1 r / R^3 of the s1 tidal leaf."""
    return sorry("tidal rate bound, s1-tidal-force-and-potential-bounds-general, item 1, not re-derived")


@theorem
def nice_passages_and_both_signs_on_the_arrival_set():
    """The open residue: for some x* in Sigma, the passage map Pi is nice on a neighbourhood
    of Lambda(x*, D), and Delta * Pi is > 0 on its fibre at one inner angle and < 0 at another."""
    return sorry("NICE + SIGN on Lambda(x*, D): a finite, open, semi-decidable check, not done")
