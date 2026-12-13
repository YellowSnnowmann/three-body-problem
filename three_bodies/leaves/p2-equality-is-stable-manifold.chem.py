"""Exact algebra behind p2-equality-is-stable-manifold.md.

Checked here, as polynomial or rational identities, or as exact exponent arithmetic:
  - the blow-up equations x' = -x y / 2 and y' = y^2/2 - K + h^2 x^2 + c x^4;
  - the linearisation at x = 0, y = sqrt(2K): the rates -sqrt(K/2) and +sqrt(2K);
  - why Duhamel plus Gronwall on the raw inner state cannot give C (1 + t)
    (the kernel t * R^-3 = t^-1 is not integrable);
  - the averaging identity that removes the phase from the slow rates at order R^-3;
  - the outer energy identity F' = 2 R' w + 2 h h' / R^2, and Q = R F - h^2 / R;
  - the radial Green function exponents 4/3 and -1/3, and the second variation law tau^2;
  - the exponent tables of sections 5 and 6 of the markdown file (first variations,
    the lower bound on dF/dv, second variations, and the Cauchy estimate for v_T).
Joins by reading: all analysis (trichotomy, graph, the bootstrap closing, the smoothness of
the circle action, the implicit function step) is in the markdown file, joins J1 to J9.
A float run is not used. No outside source was read.
"""

from chemlean import *
from fractions import Fraction as Frac  # after the star import: chemlean has an element Fr


def must(claim: bool) -> bool:
    """Exponent arithmetic is done in exact fractions. `show` ignores a False bool, so fail loudly."""
    if not claim:
        raise AssertionError("exponent claim is false")
    return True

# ------------------------------------------------------------------ blow-up equations


@theorem
def the_blown_up_radial_position_obeys_x_prime_equals_minus_x_y_over_two():
    """x = R^(-1/2), R' = x y.  dx/dt = -(1/2) R^(-3/2) R' = -x^4 y / 2, so dx/ds = x^-3 dx/dt."""
    x, y = unknown("x"), unknown("y")
    with given(x > 0):
        dxdt = -(x**3) * (x * y) / 2
        dxds = dxdt / x**3
        return show(dxdt == -(x**4) * y / 2) and show(dxds == -x * y / 2)


@theorem
def the_blown_up_radial_speed_obeys_the_saddle_equation():
    """y = R'/x.  With R'' = -K x^4 + h^2 x^6 + c x^8:
    dy/dt = R''/x - R' x'/x^2 and dy/ds = x^-3 dy/dt = y^2/2 - K + h^2 x^2 + c x^4."""
    x, y, k, h, c = (unknown(name) for name in ("x", "y", "K", "h", "c"))
    with given(x > 0):
        rdot = x * y
        xdot = -(x**4) * y / 2
        rdd = -k * x**4 + h**2 * x**6 + c * x**8
        dydt = rdd / x - rdot * xdot / x**2
        dyds = dydt / x**3
        return show(dyds == y**2 / 2 - k + h**2 * x**2 + c * x**4)


@theorem
def the_inner_mean_anomaly_runs_at_rate_nu_over_x_cubed_in_the_new_time():
    """dM/dt = nu, so dM/ds = nu R^(3/2) = nu x^-3: not continuous at x = 0."""
    x, nu = unknown("x"), unknown("nu")
    with given(x > 0, nu > 0):
        rate_in_s = nu / x**3
        return show(rate_in_s * x**3 == nu)


@theorem
def the_linearisation_at_x_zero_has_rates_minus_sqrt_half_k_and_plus_sqrt_two_k():
    """Jacobian [[-y/2, -x/2], [2 h^2 x + 4 c x^3, y]] at x = 0, y^2 = 2K: diagonal -y/2, y."""
    y, k = unknown("y"), unknown("K")
    with given(k > 0, y > 0, y * y == 2 * k):
        return show((y / 2) ** 2 == k / 2) and show(y * y == 2 * k) and show(y**2 / 2 - k == 0)


@theorem
def radius_grows_like_exp_of_sqrt_two_k_s_and_a0_squared_is_nine_k_over_two():
    """dR/ds = -2 x^-3 dx/ds = y x^-2 = y R; and A0 = (3/2) sqrt(2K) has A0^2 = 9K/2."""
    x, y, k, w = unknown("x"), unknown("y"), unknown("K"), unknown("w")
    with given(x > 0, k > 0, w > 0, w * w == 2 * k):
        dxds = -x * y / 2
        drds = -2 * dxds / x**3
        a0 = exact("3") / 2 * w
        return show(drds == y / x**2) and show(a0 * a0 == 9 * k / 2)


# ------------------------------------------------------------------ section 5: why the old route fails


@theorem
def the_raw_gronwall_kernel_is_t_times_r_to_the_minus_three_and_is_not_integrable():
    """Old route for Sublemma V: Duhamel over the linearised Kepler flow (norm C (1 + t - s)),
    then Gronwall on m = |dy| / (1 + t).  The kernel is (1 + s) |B(s)| with |B| ~ R^-3 = tau^-2.
    Exponent 1 - 2 = -1: the integral is a logarithm, so Gronwall gives (tau/tau0)^kappa,
    i.e. growth t^(1 + kappa) with kappa independent of S.  The route does not give C (1 + t)."""
    r = Frac(2, 3)
    kernel = 1 - 3 * r
    return must(kernel == -1) and must(not (kernel < -1))


# ------------------------------------------------------------------ section 5: the averaging identity


@theorem
def one_averaging_step_moves_the_phase_dependence_of_the_slow_rate_to_order_r_to_the_minus_four():
    """Slow variable b, phase theta.  b' = rho f + r4, theta' = nu + T, with rho = R^-3.
    G = g / nu where dg/dtheta = f - fbar, so dG/dtheta = (f - fbar) / nu.
    bbar = b - rho G has
      bbar' = rho fbar + r4 - rho' G - rho G_b b' - rho (f - fbar) T / nu - rho G_e e'.
    Every term after rho fbar is of order R^-4 (see the markdown file), and fbar has no theta."""
    rho, rhod, f, fbar, r4, g_b, g_e, edot, nu, t_th, big_g = (
        unknown(n) for n in ("rho", "rhod", "f", "fbar", "r4", "G_b", "G_e", "edot", "nu", "T", "G")
    )
    with given(nu > 0):
        bdot = rho * f + r4
        thdot = nu + t_th
        g_theta = (f - fbar) / nu
        bbar_dot = bdot - (rhod * big_g + rho * (g_b * bdot + g_theta * thdot + g_e * edot))
        claimed = (
            rho * fbar
            + r4
            - rhod * big_g
            - rho * g_b * bdot
            - rho * (f - fbar) * t_th / nu
            - rho * g_e * edot
        )
        return show(bbar_dot == claimed)


@theorem
def the_slow_block_kernels_after_averaging_are_integrable():
    """Exponents in tau (R ~ tau^(2/3)) of the coefficients in the averaged slow block, each times
    the weight of the variation it multiplies (b: 0, theta: 1, e: 1/3, R: 4/3, R': 1/3):
      R^-3 * db          -2
      R^-3 * de          -2 + 1/3 = -5/3
      R^-4 * dR          -8/3 + 4/3 = -4/3
      R^-4 * dtheta      -8/3 + 1 = -5/3     (theta enters only at order R^-4 after averaging)
      R^-5 * dR          -10/3 + 4/3 = -2    (R-derivative of the R^-4 remainder)
      R^-4 R'/R' * dR'   -8/3 + 1/3 = -7/3   (R' enters only in the remainder)
    All are below -1, so the slow block closes with gain O(tau0^-(1/3)) or better."""
    r = Frac(2, 3)
    weights = {"b": 0, "theta": 1, "e": Frac(1, 3), "R": Frac(4, 3), "Rd": Frac(1, 3)}
    terms = [
        -3 * r + weights["b"],
        -3 * r + weights["e"],
        -4 * r + weights["R"],
        -4 * r + weights["theta"],
        -5 * r + weights["R"],
        -4 * r + weights["Rd"],
    ]
    ok = must(terms == [-2, Frac(-5, 3), Frac(-4, 3), Frac(-5, 3), -2, Frac(-7, 3)])
    for exponent in terms:
        ok = ok and must(exponent < -1)
    return ok


@theorem
def the_averaging_change_of_variables_is_small_in_the_weighted_norm():
    """db - dbbar = d(R^-3 G): R^-3 * dtheta has exponent -2 + 1 = -1 < 0, so it tends to 0
    and is at most C tau0^-1 times the weighted norm."""
    r = Frac(2, 3)
    return must(-3 * r + 1 == -1) and must(-3 * r + 1 < 0)


# ------------------------------------------------------------------ section 5: the outer block


@theorem
def the_radial_variational_equation_has_solutions_tau_four_thirds_and_tau_minus_one_third():
    """On R^(3/2) = A0 tau with A0^2 = 9K/2: 2K / R^3 = 2K / (A0^2 tau^2) = (4/9) tau^-2.
    tau^p solves u'' = (4/9) tau^-2 u iff p (p - 1) = 4/9: p = 4/3 or p = -1/3."""
    k = unknown("K")
    with given(k > 0):
        a0_sq = 9 * k / 2
        coeff = 2 * k / a0_sq
        p1, p2 = Frac(4, 3), Frac(-1, 3)
        return (
            show(coeff == exact("4") / 9)
            and must(p1 * (p1 - 1) == Frac(4, 9))
            and must(p2 * (p2 - 1) == Frac(4, 9))
            and must(p1 - p2 == Frac(5, 3))
        )


@theorem
def the_outer_forcing_from_the_inner_phase_keeps_the_radial_variation_at_tau_four_thirds():
    """Green function G(tau, sigma) <= (3/5) tau^(4/3) sigma^(-1/3).  Forcing R^-4 * dtheta =
    sigma^(-8/3 + 1).  The sigma integrand has exponent -1/3 - 5/3 = -2 < -1: integrable,
    so dR = O(tau^(4/3)).  The outer direction: e' ~ h / R^2, its R-derivative times dR is
    R^-3 tau^(4/3) = tau^(-2/3): not integrable, so de grows like tau^(1/3) (its weight)."""
    r = Frac(2, 3)
    forcing = -4 * r + 1
    integrand = Frac(-1, 3) + forcing
    e_rate = -3 * r + Frac(4, 3)
    return (
        must(integrand == -2)
        and must(integrand < -1)
        and must(e_rate == Frac(-2, 3))
        and must(e_rate + 1 == Frac(1, 3))
    )


# ------------------------------------------------------------------ section 6: the read-out F


@theorem
def the_outer_energy_read_out_changes_only_by_the_tidal_power():
    """F = R'^2 + h^2/R^2 - 2K/R.  With R'' = -K/R^2 + h^2/R^3 + w:
    F' = 2 R' R'' + 2 h h'/R^2 - 2 h^2 R'/R^3 + 2 K R'/R^2 = 2 R' w + 2 h h'/R^2."""
    rr, rd, h, hd, k, w = (unknown(n) for n in ("R", "Rd", "h", "hd", "K", "w"))
    with given(rr > 0):
        rdd = -k / rr**2 + h**2 / rr**3 + w
        f_dot = 2 * rd * rdd + 2 * h * hd / rr**2 - 2 * h**2 * rd / rr**3 + 2 * k * rd / rr**2
        return show(f_dot == 2 * rd * w + 2 * h * hd / rr**2)


@theorem
def q_equals_r_f_minus_h_squared_over_r():
    """Q = R R'^2 - 2K = R F - h^2/R.  So |F(t) - F(T)| small on [t, T] and F(T) = 0 give
    |Q(t)| <= h^2/R(t) + R(t) |F(t) - F(T)|: the shot stays near parabolic on all of [0, T]."""
    rr, rd, h, k = (unknown(n) for n in ("R", "Rd", "h", "K"))
    with given(rr > 0):
        f = rd**2 + h**2 / rr**2 - 2 * k / rr
        return show(rr * rd**2 - 2 * k == rr * f - h**2 / rr)


@theorem
def the_speed_derivative_of_the_read_out_is_dominated_by_its_initial_value():
    """dF/dv at time 0 is 2 v >= 2 / sqrt(S) ~ tau0^(-1/3).  The corrections, as powers of tau0
    (direction dv: dR ~ tau^(4/3) tau0^(-1/3), dR' ~ (tau/tau0)^(1/3), inner db ~ tau0^(-2/3)):
      integral of dR' |W|           tau0^(-1/3) * tau0^(1 - 7/3)   = tau0^(-5/3)
      integral of |V| R^-5 dR       tau0^(-1/3) * tau0^(1 - 7/3)   = tau0^(-5/3)
      integral of |V| R^-4 dtheta   tau0^(-2/3) * tau0^(-1)        = tau0^(-5/3)
    All are smaller than tau0^(-1/3) for large S."""
    main = Frac(-1, 3)
    corrections = [Frac(-1, 3) + (1 - Frac(7, 3)), Frac(-1, 3) + (1 - Frac(7, 3)), Frac(-2, 3) - 1]
    ok = must(corrections == [Frac(-5, 3), Frac(-5, 3), Frac(-5, 3)])
    for c in corrections:
        ok = ok and must(c < main)
    return ok


@theorem
def the_data_derivative_of_the_read_out_has_a_summable_integrand():
    """|V| R^-4 * dtheta = tau^(-1/3 - 8/3 + 1) = tau^-2: integrable, tail from T is O(T^-1)."""
    r = Frac(2, 3)
    e = -r / 2 - 4 * r + 1
    return must(e == -2) and must(e < -1) and must(e + 1 == -1)


# ------------------------------------------------------------------ section 6: second variations


@theorem
def the_second_variation_of_the_radius_grows_like_tau_squared():
    """Constant forcing c in u'' = (4/9) tau^-2 u + c has the particular solution u = C tau^2 with
    2 C = (4/9) C + c, so C = 9 c / 14.  The forcing -6K R^-4 dR^2 has exponent -8/3 + 8/3 = 0."""
    c = unknown("c")
    big_c = 9 * c / 14
    r = Frac(2, 3)
    return show(2 * big_c == 4 * big_c / 9 + c) and must(-4 * r + 2 * Frac(4, 3) == 0)


@theorem
def second_variation_growth_table():
    """Largest forcing exponent per block (first-variation weights b 0, theta 1, e 1/3, R 4/3), and
    the resulting growth of the second variation:
      slow b:  theta-theta of the R^-4 remainder: -8/3 + 2 = -2/3      -> growth 1/3
      theta:   nu' d2b integrated: 1/3 + 1                               -> growth 4/3
      R:       Kepler R-R: -8/3 + 8/3 = 0; Green: 4/3 + (-1/3 + 0 + 1)    -> growth 2
      R':      one less                                                   -> growth 1
      e:       R-R of h/R^2 is R^-4, times dR^2: -8/3 + 8/3 = 0           -> growth 1
    """
    r = Frac(2, 3)
    b_forcing = -4 * r + 2
    b_growth = b_forcing + 1
    theta_growth = b_growth + 1
    r_forcing = -4 * r + 2 * (Frac(4, 3))
    r_growth = Frac(4, 3) + (Frac(-1, 3) + r_forcing + 1)
    e_forcing = -4 * r + 2 * (Frac(4, 3))
    e_growth = e_forcing + 1
    return (
        must(b_forcing == Frac(-2, 3))
        and must(b_growth == Frac(1, 3))
        and must(theta_growth == Frac(4, 3))
        and must(r_forcing == 0)
        and must(r_growth == 2)
        and must(r_growth - 1 == 1)
        and must(e_growth == 1)
    )


@theorem
def the_second_derivatives_of_the_read_out_grow_at_most_logarithmically():
    """F' ~ |V| W with W ~ R^-4; |V| ~ R' ~ tau^(-1/3).  Integrand exponents of d2 F(T):
    D(F') times second variations (theta 4/3, b 1/3, e 1, R 2, R' 1):
      theta -3 + 4/3, b -3 + 1/3, e -3 + 1, R -11/3 + 2, R' -8/3 + 1
    D2(F') times two first variations:
      theta-theta -3 + 2, theta-R -11/3 + 1 + 4/3, R-R -1/3 - 4 + 8/3,
      R'-theta -8/3 + 1/3 + 1, R'-R' -8/3 + 2/3, R'-R -11/3 + 1/3 + 4/3
    All are at most -1, and only theta-theta equals -1: d2 F(T) = O(log T)."""
    linear = [-3 + Frac(4, 3), -3 + Frac(1, 3), -3 + 1, Frac(-11, 3) + 2, Frac(-8, 3) + 1]
    quadratic = [
        -3 + 2,
        Frac(-11, 3) + 1 + Frac(4, 3),
        Frac(-1, 3) - 4 + Frac(8, 3),
        Frac(-8, 3) + Frac(1, 3) + 1,
        Frac(-8, 3) + Frac(2, 3),
        Frac(-11, 3) + Frac(1, 3) + Frac(4, 3),
    ]
    ok = True
    for e in linear:
        ok = ok and must(e < -1)
    for e in quadratic[1:]:
        ok = ok and must(e < -1)
    return ok and must(quadratic[0] == -1)


@theorem
def the_shooting_roots_are_cauchy_in_c1():
    """|v_T - v*| <= C S^(1/2) R(T)^-3 ~ T^-2.  The derivative difference is at most
    C (T^-1 + T^-2 log T): the tail of the first-variation integrals (exponent -2 + 1 = -1)
    plus |v_T - v_T'| times sup |d2 F(T)|.  Both exponents are negative.  The log is bounded
    by T^(1/2) for T >= 1 (we use only that its exponent can be taken as 1/2 < 2)."""
    r = Frac(2, 3)
    root_gap = -3 * r
    tail = -2 + 1
    log_bound = Frac(1, 2)
    return must(root_gap == -2) and must(root_gap + log_bound < 0) and must(tail < 0)


# ------------------------------------------------------------------ the steps that are not shown


@theorem
def the_critical_speed_is_real_analytic_in_all_data():
    """Sublemma AN.  Not attempted.  The read-out method of section 6 needs (k+1)-st derivatives of
    F(T) to be o(T^2); with k-fold shear factors t^k against |V| R^-4 = tau^-3 this fails from
    k + 1 = 4 on.  So the method stops at C^2 at best and says nothing about analyticity."""
    return sorry("analyticity of the critical speed in all data, or a counterexample")


@theorem
def a_returning_crossing_can_later_escape_parabolically():
    """Sublemma GL.  The global stable set meets the section in {Delta = 0} union
    P^-k({Delta = 0}) for the return maps P (markdown, Proposition E).  Whether some
    P^-k({Delta = 0}) with k >= 1 is non-empty is not shown here."""
    return sorry("existence (or not) of a section state with Delta < 0 whose orbit later escapes parabolically")
