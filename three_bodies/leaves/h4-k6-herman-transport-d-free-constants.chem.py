"""Scalar steps of h4-k6-herman-transport-d-free-constants (see the markdown beside it).

The lemma. Prove the four transport readings S (Herman, applied to the exact map F = Psi G Psi^{-1}
with its required intersection property J-flux), R (h43 R1-R3: inverse chart T,
T_r = p^3/W_t, T_lambda = -b_lambda/W_t, F = Psi G Psi^{-1}), E1 (note 184 sec 3 exact
return map in scaled eigen-coordinates on |y| <= 1 plus the cut-off extension equal to it on
the band) and E2 (the C^5 graph h exists and solves both fixed-point equations) with constants
free of d; then

  Gamma = Phi(C_psi) is a C^2 embedded essential P-invariant circle in M,

with t in (3d, 4d), rotation number n + gamma0 = gamma0 (mod 1), and t-oscillation O(p^3)
(proved in the sharper d-free form O(p^3 d^{5/2})); since d <= 1 this gives the task's O(p^3).

What this round ADDS to the round-4 attempt (which read R2s from note 185 sec 5):

  * R2s is DERIVED, not read. From the centred-twist order (CTO) of
    h4-k6-herman-i2-twist-error-decision -- p^3 omega = P(D(t)) (1 + O(p^4)) with d-free C^8
    constants -- the scaled profile is W^(x) = G x^(-3/2) (1 + O(p^2)) in C^1, so its
    derivative floors at mu^ = m^/2 = (3/4) G 5^(-5/2), free of d. Theorems
    `the_scaled_model_profile_is_G_x_to_the_minus_three_halves`,
    `a_p_squared_relative_error_keeps_the_profile_within_p_squared_of_the_model`,
    `the_scaled_twist_floor_is_d_free_given_the_centred_twist_order`.
  * The d-uniform graph iteration (E2) is PROVED as arithmetic: with the base error E and the
    gap kappa p^5, the ball {|h| <= p^M} is invariant and the map contracts by
    1 - kappa p^5/2 once E <= kappa p^5/2 and the remainder at zero is <= (kappa p^5/2) p^M.
    Theorems `the_ball_of_radius_p_M_is_invariant_and_contracting`,
    `the_iteration_contracts_by_one_minus_half_kappa_p_fifth`,
    `the_base_error_in_the_epsilon_scale_is_below_the_gap`.
  * The obstruction is SHARPENED: the base estimate must carry NO negative power of d. A
    d-free O(p^9) error is beaten by the gap (`a_d_free_base_error_is_beaten_by_the_gap`); a
    single negative power of d makes the error at d = exp(-a/p^3) exceed the gap
    (`one_negative_power_of_d_in_the_base_error_breaks_the_gap`).

Named sorries (joins made by reading; no program here checks them):

  (CTO) centred twist order: p^3 omega = P(D(t)) (1 + O(p^4)) with d-free C^8 constants
        (h4-k6-herman-i2-twist-error-decision, itself conditional on U-A, CHART, SLOW-C8,
        KEP-mean). R2s is DERIVED from this below; this replaces the round-4 read of note
        185 sec 5. Sorry `centred_twist_order`.
  (S)   Herman, Asterisque 144 VII 11.3 with 11.11 A.2; licensed pair (c1, C2) = (5, 0.154),
        threshold 5 Gamma^2 = 5/16 at Gamma = 1/4; the printed (5.8, 0.081) / 29/80 is NOT
        licensed (needs statement L, false as a general claim). Constants absolute, hence
        d-free. Statement read, proof NOT read. Sorry `herman_theorem_licensed_pair`.
  (E1)  note 184 sec 3: on |y| <= 1 the exact return map in the scaled eigen-coordinates, the
        cut-off extension equal to it on the band, the d-free C^7 norms O(p^9)/O(p^12) and
        the eigenvalue/gap statements. Read, not re-derived. Sorry `scaled_exact_return`.
  (E2)  note 184 sec 3 / note 185 sec 5: the simultaneous iteration converges to a C^5 graph
        h, |h| <= p^M, f_h invertible, solving both fixed-point equations, d-uniform on
        exp(-a/p^3) <= d <= d0 (the open graph S4(EXCL)). Read, not re-derived; the iteration
        ARITHMETIC given (E1) is proved here. Sorry `scaled_graph_iteration`.
  (BUD) RD5 (tau^ bounded in C^5 on I = [5/2, 9/2] uniformly in d) and SUP_lam
        (||d_lam tau^||_{C^3} + ||b^||_{C^5} <= eps* nu on the exponential range). Open.
        Sorry `scaled_drift_and_lambda_budget`.
  (CT)  the centred twist error has no 1/W pole; the O(p^4/d) is the physical t_B chart.
        Read from h4-k6-herman-i2-twist-error-decision. Sorry `centred_twist_has_no_pole`.
  (J-flux) h4-k2-graph-full-band-exactness, J-flux: the exact section return map P on the working
        band is exact for omega = 2 pi p^2 (1+e) dt ^ dlam, 0 < 1+e <= 2, hence has the
        intersection property. Proved-conditional there, read in part here. This is a required
        hypothesis of (S) when it is applied to F = Psi G Psi^{-1}; the sibling
        h4-k6-herman-uniform-exact-transport lists it as a sorry.
        Sorry `intersection_property_of_the_exact_return_map`.

The step from the scaled fixed-point equations to invariance of the graph is shown
(`the_fixed_point_equations_give_invariance_of_the_graph`). Everything else below is exact
rational arithmetic on one step of the markdown. pi never appears.
"""

from chemlean import *

W_BOUND = exact("0.1925")  # ||psi||_W for the licensed pair (5, 0.154) at 5/16: 0.154*5/4
SUP = exact("0.0046")  # ||psi||_{C^0} < 0.0046 (r2-g4-herman-statement-read H1; both pairs)


# ---------------------------------------------------- A. The scale-covariance dictionary (exact)


@theorem
def the_scaled_twist_profile_is_d_free():
    """Omega0(t) = K (rho/(2t))^(3/2); Omega^(x) = d^(3/2) Omega0(d x) = G x^(-3/2),
    G = K (rho/2)^(3/2), free of d. Exact on the squares:
    Omega0(dx)^2 (dx)^3 = G^2 = Omega0(x)^2 x^3."""
    G, d, x, W1, W2 = (unknown(n) for n in ("G", "d", "x", "W1", "W2"))
    with given(d > 0, x > 0, W1**2 * (d * x) ** 3 == G**2, W2**2 * x**3 == G**2):
        return show(d**3 * W1**2 == W2**2)


@theorem
def the_scaled_twist_derivative_is_d_free():
    """Omega0'(t)^2 t^5 = (9/4) G^2, so (d^(5/2) Omega0'(d x))^2 x^5 = (9/4) G^2, free of d: one
    factor d^(3/2) sits in W^, one factor d in x = t/d."""
    G, d, x, V1, V2 = (unknown(n) for n in ("G", "d", "x", "V1", "V2"))
    with given(
        d > 0,
        x > 0,
        V1**2 * (d * x) ** 5 == exact("9/4") * G**2,
        V2**2 * x**5 == exact("9/4") * G**2,
    ):
        return show(d**5 * V1**2 == V2**2)


@theorem
def the_scaled_binding_is_the_lifted_increment_over_nu():
    """W = d^(-3/2) W^ and omega~ = W/p^3 give omega~ = W^/nu, nu = p^3 d^(3/2). So the chart
    coordinate r = omega~ - n - gamma0 = W^/nu - n - gamma0 is the same in both charts."""
    p3, e, W, Wh = (unknown(n) for n in ("p3", "e", "W", "Wh"))
    with given(p3 > 0, e > 0), given(Wh == e * W):
        return show(W / p3 == Wh / (p3 * e))


@theorem
def the_two_scalings_are_consistent():
    """nu = p^3 d^(3/2) (chart) equals (p eps)^(3/2) with eps = p d (note 185 sec 4). Exact on
    squares, with d = s^2: nu = p^3 s^3, p eps = p^2 s^2, so nu^2 = (p eps)^3. The two scalings
    of the tree are the same quantity and are not in conflict."""
    p, s = unknown("p"), unknown("s")
    with given(p > 0, s > 0):
        nu = p**3 * s**3
        eps = p * s**2
        return show(nu**2 == (p * eps) ** 3)


@theorem
def the_inverse_chart_derivatives_in_scaled_form():
    """h43 sec 4: T_r = p^3 / W_t and T_lambda = -b_lambda / W_t. With x = T/d,
    W^_x = d^(5/2) W_t, b^_lambda = d^(3/2) b_lambda (e = d^(3/2), d e = d^(5/2)):
        x_r = T_r / d = nu / W^_x,      x_lambda = T_lambda / d = -b^_lambda / W^_x.
    Both right sides are d-free in form. In the model W_t = d Omega_0/dt < 0 (and W^_x < 0);
    the identities are exact algebra for W_t != 0, and the transport bounds use |W^_x|."""
    p3, d, e, Wt, bl, Whx, blh, Tr, Tl, xr, xl = (
        unknown(n) for n in ("p3", "d", "e", "Wt", "bl", "Whx", "blh", "Tr", "Tl", "xr", "xl")
    )
    with (
        given(p3 > 0, d > 0, e > 0, Wt < 0),
        given(
            Whx == d * e * Wt,
            blh == e * bl,
            Tr == p3 / Wt,
            Tl == -bl / Wt,
            xr == Tr / d,
            xl == Tl / d,
            example=[
                p3 == 1,
                d == 1,
                e == 1,
                Wt == -1,
                bl == 1,
                Whx == -1,
                blh == 1,
                Tr == -1,
                Tl == 1,
                xr == -1,
                xl == 1,
            ],
        ),
    ):
        return show(xr == p3 * e / Whx) and show(xl == -blh / Whx)


@theorem
def the_scaled_twist_lower_bound_is_d_free():
    """m_d = (3/2) K (rho/2)^(3/2) (5d)^(-5/2) = (3/2) G C5 d^(-5/2), C5 = 5^(-5/2). With
    e = sqrt(d), d^(5/2) = d^2 e, so mu^ = d^(5/2) m_d/2 = (3/4) G C5, free of d (mu = m_d/2 in
    the t chart)."""
    G, C5, d, e, md, muh = (unknown(n) for n in ("G", "C5", "d", "e", "md", "muh"))
    with (
        given(d > 0, e > 0, G > 0, C5 > 0),
        given(
            e**2 == d,
            md == exact("3/2") * G * C5 / (d**2 * e),
            muh == d**2 * e * md / 2,
        ),
    ):
        return show(muh == exact("3/4") * G * C5)


# ----------------------------------------- B. The window, the band, the twist floor (d-free)


@theorem
def the_min_twist_is_d_free_and_positive():
    """Omega^(x) = G x^(-3/2): |d Omega^/dx| = (3/2) G x^(-5/2), smallest at x = 5, so
    m^ = (3/2) G 5^(-5/2) > 3G/112 > 0, because 5^5 = 3125 < 3136 = 56^2."""
    g = unknown("g")
    with given(g > 0):
        return show(exact("56") ** 2 > exact("5") ** 5) and show(exact("3") / 2 > 0)


@theorem
def the_window_is_a_condition_on_nu_alone():
    """Half-width of the window |r| <= 2 in x is 4 nu / mu^ around x* = 7/2; it lies in [3,4] iff
    delta^ <= 1/2 iff nu <= mu^/8. Both nu and mu^ are d-free, so this is a condition on nu
    alone."""
    nu, mu = unknown("nu"), unknown("mu")
    with given(nu > 0, mu > 0), given(nu <= mu / 8):
        fits = show(4 * nu / mu <= exact("1/2"))
    with given(nu > 0, mu > 0), given(4 * nu / mu <= exact("1/2")):
        back = show(nu <= mu / 8)
    return fits and back


@theorem
def the_window_condition_follows_from_p_cubed_below_a_mass_number():
    """nu = p^3 d^(3/2) <= p^3 for d <= 1, and p^3 <= m^/16 > 3G/1792 is a mass-only bound
    (p_W = (3G/1792)^(1/3)). So the window closes for every d in (0,1] once p <= p_W, free of
    d."""
    nu, p3, mh = (unknown(n) for n in ("nu", "p3", "mh"))
    with given(nu > 0, p3 > 0, mh > 0), given(nu <= p3, p3 <= mh / 16):
        return show(nu <= mh / 8)


@theorem
def the_strip_window_lies_in_the_open_band():
    """3d < t < 4d implies 2d < t < 5d for d > 0. The band is open, with margin d/2 on each
    side."""
    d, t = unknown("d"), unknown("t")
    with given(d > 0, 3 * d < t, t < 4 * d):
        return show(2 * d < t) and show(t < 5 * d)


# ------------------------------------- B2. R2s: the frequency estimate DERIVED, not read


@theorem
def the_scaled_model_profile_is_G_x_to_the_minus_three_halves():
    """Omega0(t) = K (rho/(2t))^(3/2). With Om = Omega0(d x),
    (d^(3/2) Om)^2 x^3 = Om^2 (d x)^3 = K^2 (rho/2)^3 = G^2. So the scaled model profile
    d^(3/2) Omega0(d x) = G x^(-3/2) is free of d. (This is the homogeneity that lets the whole
    frequency estimate be stated with d-free constants.)"""
    K, rho, G, d, x, Om = (unknown(n) for n in ("K", "rho", "G", "d", "x", "Om"))
    with given(
        K > 0,
        rho > 0,
        G > 0,
        d > 0,
        x > 0,
        K**2 * (rho / 2) ** 3 == G**2,
        Om**2 * (d * x) ** 3 == K**2 * (rho / 2) ** 3,
        example=[K == 1, rho == 2, G == 1, d == 1, x == 1, Om == 1],
    ):
        return show(d**3 * Om**2 * x**3 == G**2)


@theorem
def a_p_squared_relative_error_keeps_the_profile_within_p_squared_of_the_model():
    """W = W0 (1 + s) with |s| <= A p^2 gives |W - W0| <= A p^2 W0. So a relative error that is
    O(p^2) with a d-free constant keeps the profile within a d-free relative O(p^2) of the model
    (this is how the i2 prefactor P(D)/Omega0 = 1 + O(p^2) and the twist remainder O(p^4) enter
    R2s)."""
    W0, W, s, A, p = (unknown(n) for n in ("W0", "W", "s", "A", "p"))
    with given(
        W0 > 0,
        p > 0,
        A >= 0,
        s <= A * p**2,
        -s <= A * p**2,
        W0 * (1 + s) == W,
        example=[W0 == 1, p == 1, A == 1, s == 0, W == 1],
    ):
        return show(W0 * A * p**2 >= W - W0) and show(W0 * A * p**2 >= W0 - W)


@theorem
def the_scaled_twist_floor_is_d_free_given_the_centred_twist_order():
    """R2s, derived. Given the centred twist order (CTO) the scaled profile is
    W^(x) = G x^(-3/2) (1 + s), with |s| <= A p^2 and |s'| <= B p^2, so
    W^_x = -(3/2) G x^(-5/2) + err with |err| <= G Q, Q = ((3/2) A + B) p^2, on [2,5]
    (x^(-3/2), x^(-5/2) <= 1). Put Wx = |W^_x|; then Wx = Wm - err' with Wm >= m^ and
    0 <= err' <= G Q. The model derivative has magnitude at least
    m^ = (3/2) G C5, C5 = 5^(-5/2). For Q <= (3/4) C5 the error is at most m^/2, so
    |W^_x| >= m^/2 = (3/4) G C5 = mu^, free of d. This DERIVES R2s from CTO; the round-4
    attempt read the same conclusion from note 185 sec 5."""
    G, C5, Q, m, Wm, err, Wx = (unknown(n) for n in ("G", "C5", "Q", "m", "Wm", "err", "Wx"))
    with given(
        G > 0,
        C5 > 0,
        exact("3/4") * C5 >= Q,
        m == exact("3/2") * G * C5,
        Wm >= m,
        err >= 0,
        err <= G * Q,
        Wx == Wm - err,
        example=[
            G == 1,
            C5 == 1,
            Q == 0,
            m == exact("3/2"),
            Wm == exact("3/2"),
            err == 0,
            Wx == exact("3/2"),
        ],
    ):
        return show(Wx >= exact("3/4") * G * C5)


@theorem
def the_scaled_twist_floor_gives_the_inverse_chart_derivative_bound():
    """With the derived floor |W^_x| >= mu^ the inverse chart gives sup |x_r| = nu / |W^_x|
    <= nu/mu^ and sup |x_lambda| = |b^_lambda| / |W^_x| <= eps* nu / mu^ (the b^ bound is BUD).
    This is the pair of bounds the transport's oscillation consumes, both d-free in form (nu and
    mu^ are d-free). Wx below denotes |W^_x|."""
    nu, mu, Wx, xr, bl, eps, xl = (unknown(n) for n in ("nu", "mu", "Wx", "xr", "bl", "eps", "xl"))
    with (
        given(nu > 0, mu > 0, Wx > 0),
        given(Wx >= mu, xr == nu / Wx, example=[nu == 1, mu == 1, Wx == 1, xr == 1]),
    ):
        rr = show(xr <= nu / mu)
    with (
        given(nu > 0, mu > 0, Wx > 0, eps > 0),
        given(
            Wx >= mu,
            bl <= eps * nu,
            bl >= 0,
            xl == bl / Wx,
            example=[nu == 1, mu == 1, Wx == 1, eps == 1, bl == 1, xl == 1],
        ),
    ):
        rl = show(xl <= eps * nu / mu)
    return rr and rl


# ---------------------------------------------------- C. The twist form, and where SC sits


@theorem
def the_twist_form_reduces_to_the_budget():
    """In the scaled chart, with W^ = a^ + b^ (a^ the lam-mean), the r-increment is
        phi = r_+ - r = nu^{-1} [ W^(lam_+, x + tau^) - W^(lam, x) ]
            = nu^{-1} [ tau^ Q^ + (b^(lam_+, x) - b^(lam, x)) ],   Q^ = integral of W^_x.
    The a^ part cancels in the second bracket. With |tau^| <= a, |Q^| <= cx, |db^| <= e:
        |phi| <= (a cx + e)/nu.
    This is why the whole smallness of phi is the budget on tau^ and b^, with the single factor
    nu^{-1}: the chart half of SC is this exact algebra, not a scaling mystery."""
    nu, tau, Q, db, a, cx, e = (unknown(n) for n in ("nu", "tau", "Q", "db", "a", "cx", "e"))
    with (
        given(nu > 0, a > 0, cx > 0, e > 0),
        given(tau >= 0, tau <= a, Q >= 0, cx >= Q, db >= 0, db <= e),
    ):
        num = tau * Q + db
        return show(num <= a * cx + e) and show(num / nu <= (a * cx + e) / nu)


@theorem
def the_single_budget_makes_phi_small_d_free():
    """Split lemma at 5/16: if A1 t4 <= 5/32 and A2 (tl + be) <= (5/32) nu, then the maximum of
    |d_r^i d_lam^j phi| over 1 <= i + j <= 4 is <= 5/32 + 5/32 = 5/16, and be <= nu/20."""
    t4, tl, be, nu, A1, A2 = (unknown(n) for n in ("t4", "tl", "be", "nu", "A1", "A2"))
    with (
        given(A1 > 0, A2 >= 4, nu > 0, t4 >= 0, tl >= 0, be >= 0),
        given(A1 * t4 <= exact("5/32"), A2 * (tl + be) <= exact("5/32") * nu),
    ):
        return show(exact("5/32") + exact("5/32") == exact("5/16")) and show(be <= nu / 20)


@theorem
def the_first_slot_of_the_graph_map_has_no_correction():
    """r is defined by r = omega~ - n - gamma0, so the lambda-component lambda + omega~ of the
    graph map equals lambda + gamma0 + r (mod 1). The first slot of F is exactly
    lambda -> lambda + gamma0 + r, with no correction, so its r-derivative (the twist) is exactly
    1. This is E1's 'shear first slot': an identity, not an estimate."""
    om, n, g0, r = (unknown(x) for x in ("om", "n", "g0", "r"))
    with given(r == om - n - g0):
        return show(om == n + g0 + r)


# ------------------------------------------ D. The transport: oscillation and rotation number


@theorem
def the_oscillation_constant_is_below_one():
    """eps*/2 + 2 SUP <= 1/2 + 2 * 0.0046 = 0.5092 < 1, so osc x <= nu / mu^."""
    return show(exact("1/2") + 2 * SUP < 1)


@theorem
def the_scaled_oscillation_is_at_most_nu_over_mu():
    """sup |d_lam T^| <= eps* nu / mu^ and sup |d_r T^| <= nu / mu^. By the mean value theorem on
    an arc of length <= 1/2, osc x <= (1/2) sup|d_lam T^| + (2 SUP) sup|d_r T^|
    <= (eps*/2 + 2 SUP) nu / mu^. With eps* <= 1 and eps*/2 + 2 SUP < 1: osc x <= nu / mu^,
    d-free."""
    eps, mu, nu, oscx = (unknown(n) for n in ("eps", "mu", "nu", "oscx"))
    with (
        given(mu > 0, nu > 0, eps > 0, eps <= 1),
        given(oscx >= 0, oscx <= (eps / 2 + 2 * SUP) * nu / mu),
    ):
        bracket = show(eps / 2 + 2 * SUP < 1)
        return bracket and show(oscx <= nu / mu)


@theorem
def the_t_oscillation_is_at_most_d_nu():
    """osc t = d osc x with osc x <= nu / mu^, so osc t <= d nu / mu^ = C d nu with
    C = 1/mu^ = (4/3) G^{-1} 5^{5/2} free of d. Since d nu = p^3 d^(5/2), the physical
    oscillation is O(p^3 d^{5/2})."""
    d, mu, nu, oscx, osct = (unknown(n) for n in ("d", "mu", "nu", "oscx", "osct"))
    with given(d > 0, mu > 0, nu > 0), given(oscx <= nu / mu, osct == d * oscx, osct >= 0):
        return show(osct <= d * nu / mu)


@theorem
def the_half_power_of_d_is_at_most_one():
    """With s = sqrt(d): s^2 = d and d <= 1 give s <= 1, hence d^(5/2) = d^2 s <= 1. This is what
    lets the sharper O(p^3 d^(5/2)) oscillation imply the task's O(p^3) for every d in (0,1]."""
    d, s = unknown("d"), unknown("s")
    with given(d > 0, d <= 1, s > 0, s**2 == d):
        return show(s <= 1) and show(d**2 * s <= 1)


@theorem
def the_task_p3_oscillation_follows_from_the_d5_2_one():
    """The task states the t-oscillation as O(p^3). With nu = p^3 d^(3/2) and s = sqrt(d),
    osc t <= d nu / mu^ = p^3 d^(5/2) / mu^ = p^3 d^2 s / mu^ <= p^3 / mu^, because d^2 s <= 1
    (previous theorem) and 1/mu^ = (4/3) G^{-1} 5^{5/2} is free of d. So the sharper
    O(p^3 d^{5/2}) implies the task's O(p^3) with the same absolute constant, for every d in
    (0,1], including the exponential range."""
    d, s, mu, p, osct = (unknown(n) for n in ("d", "s", "mu", "p", "osct"))
    with (
        given(d > 0, d <= 1, s > 0, mu > 0, p > 0),
        given(osct >= 0, osct <= p**3 * d**2 * s / mu, d**2 * s <= 1),
    ):
        return show(osct <= p**3 / mu)


@theorem
def the_derivative_of_psi_is_small_so_f_prime_is_positive():
    """sup |psi'| <= W sqrt(2 S4)/(2 pi)^2, S4 <= 4/3, 2 pi >= 6, sqrt(8/3) < 1.64, with
    W = ||psi||_W <= 0.1925 for the licensed pair (5, 0.154): sup |psi'| < 0.1925 * 1.64 / 36
    < 0.0088, so f' = 1 + psi' > 0.99 and f is a diffeomorphism."""
    s, d1 = unknown("s"), unknown("d1")
    with given(s > 0, s**2 <= exact("8/3")):
        root = show(s < exact("1.64"))
    with given(d1 >= 0, d1 <= W_BOUND * exact("1.64") / 36):
        return (
            root
            and show(W_BOUND * exact("1.64") / 36 < exact("0.0088"))
            and show(d1 < exact("0.0088"))
            and show(1 - d1 > exact("0.99"))
        )


@theorem
def the_second_derivative_of_psi_is_bounded():
    """sup |psi''| <= W sqrt(2 S2)/(2 pi), S2 <= 2, sqrt(2 S2) <= 2, 2 pi >= 6:
    sup |psi''| <= W/3 < 0.0642 for W = ||psi||_W <= 0.1925. So psi is C^2 and C_psi is a C^2
    embedding."""
    d2 = unknown("d2")
    with given(d2 >= 0, d2 <= W_BOUND * 2 / 6):
        return show(exact("0.0642") > W_BOUND * 2 / 6) and show(exact("0.0642") > d2)


@theorem
def the_circle_lies_in_the_open_window_of_the_chart():
    """|psi| <= 0.0046 < 1, so C_psi is in A_1 and in the chart strip |r| <= 2."""
    return show(SUP < 1) and show(SUP < 2)


@theorem
def the_lifted_rotation_number_is_n_plus_gamma_zero():
    """In the chart the lift is x -> x + gamma0 + psi(x), rotation number gamma0 + m with m = 0
    (H1: |m| <= 1.0067 ||psi||_W < 1/2). Undoing r = omega~ - n - gamma0 adds the integer n to
    every displacement, so the section rotation number is n + gamma0 = gamma0 (mod 1)."""
    n = unknown("n")
    with given(n == n):
        integer_shift = show(n - n == 0)
    return integer_shift and show(exact("1.0067") * W_BOUND < exact("1/2"))


@theorem
def the_regular_longitude_is_exactly_the_mean_longitude():
    """Kepler: mean anomaly M = E - e sin E. With pericentre angle w, eccentric longitude
    Fph = E + w, (k, h) = (e cos w, e sin w):
    lam = M + w = Fph - e sin(Fph - w) = Fph - k sin Fph + h cos Fph.
    Given the angle-difference formula sin(Fph - w) = sin Fph cos w - cos Fph sin w, the two are
    equal. Derivative 1 - e cos(Fph - w) >= 1 - e > 0: a monotone change of angle."""
    fp, e, sf, cf, sw, cw, sfw, k, h = (
        unknown(n) for n in ("fp", "e", "sf", "cf", "sw", "cw", "sfw", "k", "h")
    )
    with given(k == e * cw, h == e * sw, sfw == sf * cw - cf * sw):
        identity = show(fp - e * sfw == fp - k * sf + h * cf)
    c, ecc = unknown("c"), unknown("ecc")
    with given(ecc >= 0, ecc < 1, c <= 1):
        monotone = show(1 - ecc * c > 0)
    return identity and monotone


@theorem
def the_fixed_point_equations_give_invariance_of_the_graph():
    """With y = h(x), x_+ = f_h(x). Stable: the equation read at x_+ = f_h(x) says
    h_s(x_+) = D_s h_s(x) + r_s(x, h(x)), and the map says y+_s = D_s y_s + r_s. Unstable:
    D_u h_u(x) = h_u(x_+) - r_u(x, h(x)), and the map says y+_u = D_u y_u + r_u. With y = h(x),
    y+ = h(x_+), i.e. P(x, h(x)) = (f_h(x), h(f_h(x))). (Reused from r3-k6.)"""
    ds, hs, hsp, rs, ys, ysp = (unknown(n) for n in ("ds", "hs", "hsp", "rs", "ys", "ysp"))
    du, hu, hup, ru, yu, yup = (unknown(n) for n in ("du", "hu", "hup", "ru", "yu", "yup"))
    with given(hsp == ds * hs + rs, ysp == ds * ys + rs, ys == hs):
        stable = show(ysp == hsp)
    with given(du > 1), given(du * hu == hup - ru, yup == du * yu + ru, yu == hu):
        unstable = show(yup == hup)
    return stable and unstable


# -------------------------------- D2. The epsilon scaling and the d-uniform graph iteration


@theorem
def the_epsilon_scale_is_at_most_p():
    """eps = p d <= p for d <= 1: the graph scaling of note 185 sec 4 (eps = p d, with the
    normal displacement divided by eps^12 in sec 5) is below the
    graph scaling p of note 184. So a base error O(eps^9) is an O(p^9) error, and the epsilon
    scaling introduces no d of its own."""
    p, d, eps = unknown("p"), unknown("d"), unknown("eps")
    with given(p > 0, d > 0, d <= 1, eps == p * d, example=[p == 1, d == 1, eps == 1]):
        return show(eps <= p)


@theorem
def the_unscaled_frequency_is_O_eps_to_the_minus_three():
    """Note 185 sec 5 says the unscaled frequency omega has C^8 norm O(eps^-3), eps = p d. This
    follows from (5), p^3 omega = P(D)(1+O(p^4)) with P(D) = Theta(d^-3/2), and no separate claim
    is needed. Write d = u^2, d^3/2 = u^3; p^3 omega u^3 = C is p^3 omega = C d^-3/2, and
    omega = C/(p^3 u^3). The claimed bound omega <= C/(p^3 u^6) = C eps^-3 is
    omega p^3 u^6 = C u^3 <= C, which is d^3/2 <= 1, i.e. d <= 1. The quantity d^9/2/eps^3 that the
    earlier draft flagged is W^/p^3 with W^ the chart profile, not the unscaled omega; no negative
    power of d beyond eps^-3 appears."""
    p, u, w, C = unknown("p"), unknown("u"), unknown("w"), unknown("C")
    with given(
        p > 0,
        u > 0,
        u <= 1,
        w >= 0,
        C > 0,
        p**3 * w * u**3 == C,
        example=[p == 1, u == 1, w == 1, C == 1],
    ):
        return show(w * p**3 * u**6 <= C)


@theorem
def the_ball_of_radius_p_M_is_invariant_and_contracting():
    """The iteration arithmetic (note 184 sec 3). The new graph has C^6 norm at most
    (1 - kappa p^5 + E) p^M + R, where E is the base error in the diagonal factor and R the
    remainder at zero. If E <= kappa p^5 / 2 and R <= (kappa p^5 / 2) p^M, then
    (1 - kappa p^5 + E) p^M + R <= (1 - kappa p^5/2) p^M < p^M: the ball {|h| <= p^M} is
    invariant, with contraction factor 1 - kappa p^5/2, free of d. This is the arithmetic half of
    E2; what stays read is the base estimate itself."""
    pm, kappa, p5, E, R = (unknown(n) for n in ("pm", "kappa", "p5", "E", "R"))
    with given(
        pm > 0,
        kappa > 0,
        p5 > 0,
        E >= 0,
        kappa * p5 / 2 >= E,
        R >= 0,
        kappa * p5 * pm / 2 >= R,
        example=[pm == 1, kappa == 1, p5 == 1, E == 0, R == 0],
    ):
        return show((1 - kappa * p5 + E) * pm + R <= pm)


@theorem
def the_iteration_contracts_by_one_minus_half_kappa_p_fifth():
    """The same base error E <= kappa p^5/2 makes the Lipschitz factor on the ball
    1 - kappa p^5 + E <= 1 - kappa p^5/2 < 1, free of d. So the Banach fixed point is d-uniform
    once E is."""
    gap, kappa, p5, E, dnew = (unknown(n) for n in ("gap", "kappa", "p5", "E", "dnew"))
    with given(
        gap > 0,
        kappa > 0,
        p5 > 0,
        E >= 0,
        kappa * p5 / 2 >= E,
        dnew <= (1 - kappa * p5 + E) * gap,
        example=[gap == 1, kappa == 1, p5 == 1, E == 0, dnew == 0],
    ):
        return show(dnew <= (1 - kappa * p5 / 2) * gap)


@theorem
def the_base_error_in_the_epsilon_scale_is_below_the_gap():
    """E1's base error in the eps scaling is C eps^9 = C p^9 d^9 <= C p^9, because eps = p d <= p
    for d <= 1 and the ninth power is monotone (this is the given e9 <= C p9 with p9 = p^4 p^5).
    With 2 C p^4 <= kappa it is <= (kappa p^5)/2, half the gap kappa p^5, uniformly in d on
    d <= 1. So E2 is d-uniform once its base estimate is O(eps^9); the gap kappa p^5 is d-free."""
    C, kappa, p4, p5, p9, e9 = (unknown(n) for n in ("C", "kappa", "p4", "p5", "p9", "e9"))
    with given(
        C > 0,
        kappa > 0,
        p4 > 0,
        p5 > 0,
        p9 == p4 * p5,
        e9 >= 0,
        e9 <= C * p9,
        2 * C * p4 <= kappa,
        example=[C == 1, kappa == 2, p4 == 1, p5 == 1, p9 == 1, e9 == 0],
    ):
        return show(e9 <= kappa * p5 / 2)


# --------------------------------------- E. The d-range: the I2 obstruction, sharpened


@theorem
def a_d_free_base_error_is_beaten_by_the_gap():
    """A base error that is O(p^9) with a d-free constant -- or O(p^9 d^9), since d = 1 -- is
    C p^4 . p^5, below half the gap kappa p^5 once 2 C p^4 <= kappa. So a d-free base estimate
    closes E2 uniformly in d."""
    C, kappa, p4, p5 = (unknown(n) for n in ("C", "kappa", "p4", "p5"))
    with given(
        C > 0,
        kappa > 0,
        p4 > 0,
        p5 > 0,
        2 * C * p4 <= kappa,
        example=[C == 1, kappa == 2, p4 == 1, p5 == 1],
    ):
        return show(C * p4 * p5 <= kappa * p5 / 2)


@theorem
def one_negative_power_of_d_in_the_base_error_breaks_the_gap():
    """The obstruction, sharpened. Let the base error be C p^9 / h with h the exponential floor
    h = exp(-a/p^3) used as a variable, and let h kappa <= C p^4 (true for p small, since
    exp(-a/p^3) is below every fixed power of p). Then C p^9/h >= kappa p^5: the base error is
    at least the gap, so the contraction 1 - kappa p^5 + error fails and the ball {|h| <= p^M}
    is not invariant. A single negative power of d in the base estimate breaks the d-uniform
    graph at d = exp(-a/p^3). There is no slack in the sign of the d-power."""
    C, kappa, p, h, err, gap = (unknown(n) for n in ("C", "kappa", "p", "h", "err", "gap"))
    with given(
        C > 0,
        kappa > 0,
        p > 0,
        h > 0,
        err * h == C * p**9,
        gap == kappa * p**5,
        h * kappa <= C * p**4,
        example=[C == 1, kappa == 1, p == 1, h == 1, err == 1, gap == 1],
    ):
        return show(C * p**9 >= kappa * p**5 * h) and show(err >= gap)


@theorem
def the_pole_breaks_the_twist_floor_below_p_to_the_fourth():
    """If a correction to the centred twist carried 1/W, it would be C p^4 / d
    (h4-k6-herman-i2-twist-error-decision sec 3). The twist hypothesis (T) needs it <= mu^/4 with
    mu^ d-free, so (T) fails once C p^4 / d > mu^/4, i.e. for d < 4 C p^4 / mu^."""
    p, d, C, mu = (unknown(n) for n in ("p", "d", "C", "mu"))
    with given(p > 0, d > 0, C > 0, mu > 0), given(d < 4 * C * p**4 / mu):
        return show(C * p**4 / d > mu / 4)


@theorem
def the_exponential_range_lies_below_the_threshold():
    """exp(-a/p^3) <= p^4 for p small (a > 0 fixed), so it lies below 4 C p^4 / mu^ whenever
    mu < 4 C. Under the O(p^4/d) reading the barrier would not reach exp(-a/p^3)."""
    p, d, C, mu = (unknown(n) for n in ("p", "d", "C", "mu"))
    with given(p > 0, d > 0, C > 0, mu > 0), given(d <= p**4, mu < 4 * C):
        return show(d < 4 * C * p**4 / mu)


@theorem
def no_pole_means_the_centred_error_is_p4():
    """(CT) The decision: with no 1/W pole the centred twist error is C p^4 against P(D(t)),
    d-free, so (T) holds for p <= p_T with p_T free of d (C p^4 <= mu^/4). Against Omega_0(t) the
    error is C(p^4 + p^2(d + eta)); the p^2 d term is <= p^4 once d <= 1. So the d-free transport
    reaches the whole range d in (0,1], including exp(-a/p^3) <= d."""
    p, d, C, mu = (unknown(n) for n in ("p", "d", "C", "mu"))
    with given(p > 0, d > 0, C > 0, mu > 0), given(p**4 <= mu / (4 * C)):
        centred = show(C * p**4 <= mu / 4)
    with given(p > 0, d > 0), given(d <= 1):
        lower = show(p**2 * d <= p**2)
    return centred and lower


# ---------------------------------------------------- F. The named sorries (the open inputs)


@theorem
def centred_twist_order():
    """(CTO) h4-k6-herman-i2-twist-error-decision, item 1: p^3 omega = P(D(t)) (1 + r) with
    ||r||_{C^8(j,z)} <= C p^4, C free of p and d, P(D) = K I^-3 (rho/(2D))^(3/2). Its own reads
    are U-A, CHART, SLOW-C8 (that leaf derives KEP-mean). R2s is DERIVED from this here, not
    read from note 185."""
    return sorry("CTO: centred twist order p^3 omega = P(D)(1+O(p^4)), d-free (i2 leaf); read")


@theorem
def herman_theorem_licensed_pair():
    """(S) Herman, Asterisque 144 VII 11.3 with 11.11 A.2: licensed pair (c1, C2) = (5, 0.154),
    threshold 5 Gamma^2 = 5/16 at Gamma = 1/4, ||psi||_W <= 0.1925 = 0.154*5/4. The printed
    (5.8, 0.081) / 29/80 is NOT licensed (needs statement L). Constants absolute, hence d-free.
    Statement read, proof NOT read. The graph bound sup|psi| <= 0.0046 is valid for this pair
    (indeed < 0.0023)."""
    return sorry(
        "Herman Asterisque 144 VII 11.3, 11.11 A.2 (licensed pair 5/0.154, threshold 5/16); "
        "proof not read"
    )


@theorem
def scaled_exact_return():
    """(E1) Note 184 sec 3: on |y| <= 1 over the working band the exact return map in the scaled
    eigen-coordinates is x_+ = F_0(x,y), y_+ = D(T) y + r(x,y), D diagonal,
    |D_s|, |D_u^{-1}| <= 1 - kappa p^5, and the cut-off extension equals it on the band; the base
    derivative F_0 - id and r have d-free C^7 norms O(p^9), O(p^12). Its FORM is proved (the
    chart conjugation); what is read is the analytic content, the eigenvalues and the norms."""
    return sorry("E1: note 184 sec 3 scaled exact return map, extension and d-free C^7 norms; read")


@theorem
def scaled_graph_iteration():
    """(E2) Note 184 sec 3 / note 185 sec 5: the simultaneous iteration converges to a C^5 graph
    h, |h| <= p^M, f_h invertible, h solves both fixed-point equations, with constants free of d
    on exp(-a/p^3) <= d <= d0 (the open graph S4(EXCL)). Read, not re-derived; the iteration
    arithmetic given (E1) is proved above (the_ball_of_radius_p_M_is_invariant_and_contracting)."""
    return sorry("E2: note 184 sec 3 / note 185 sec 5 (E2): d-uniform C^5 invariant graph; read")


@theorem
def scaled_drift_and_lambda_budget():
    """(BUD) RD5: tau^ bounded in C^5 on I = [5/2,9/2] uniformly in d. SUP_lam:
    ||d_lam tau^||_{C^3} + ||b^||_{C^5} <= eps* nu on the exponential range. This is the exact
    analytic smallness the twist form above consumes; open (note 185 (6), exponents not
    extracted)."""
    return sorry(
        "BUD: scaled drift bounded in C^5 (RD5) and lam-dependent part <= eps* nu (SUP_lam); open"
    )


@theorem
def centred_twist_has_no_pole():
    """(CT) The centred twist correction carries no 1/W, so the centred error is O(p^4), d-free;
    the O(p^4/d) is the physical t_B chart, valid on the band only for d >= C p^4. Read from
    h4-k6-herman-i2-twist-error-decision and note 185 (5); that leaf is proved-conditional on
    U-A, CHART, SLOW-C8 (KEP-mean derived there)."""
    return sorry("CT: centred twist has no 1/W pole (h4-k6-herman-i2-twist-error-decision); read")


@theorem
def intersection_property_of_the_exact_return_map():
    """(J-flux) h4-k2-graph-full-band-exactness, J-flux (sections 9-10, proved-conditional there
    on J7-graph and the band/slice/averaging joins; exactness sources h42-exact-reduced-return and
    note 184 sec 4; topology r2-g4-stokes-intersection steps 1-5, assembled in
    r3-k6-herman-intersection-property-on-band and completed in
    h4-k6-herman-intersection-topology-complete): the exact section return map P on the working
    band is exact for the invariant two-form
    omega = 2 pi p^2 (1+e) dt ^ dlam with 0 < 1+e <= 2, so every essential loop and its image
    bound zero signed flux and, with the one-signed density, P has the intersection property. This
    is a required hypothesis of (S)
    when it is applied to F = Psi G Psi^{-1}, not an unused hypothesis; the sibling
    h4-k6-herman-uniform-exact-transport lists the same input as a sorry."""
    return sorry(
        "J-flux: exactness / zero flux, hence the intersection property, of the exact return map "
        "on the working band (h4-k2-graph-full-band-exactness); read in part"
    )


# ---------------------------------------------------- G. Assembly


@theorem
def the_lemma_h4_k6_herman_transport_d_free_constants():
    return (
        the_scaled_twist_profile_is_d_free()
        and the_scaled_twist_derivative_is_d_free()
        and the_scaled_binding_is_the_lifted_increment_over_nu()
        and the_two_scalings_are_consistent()
        and the_inverse_chart_derivatives_in_scaled_form()
        and the_scaled_twist_lower_bound_is_d_free()
        and the_min_twist_is_d_free_and_positive()
        and the_window_is_a_condition_on_nu_alone()
        and the_window_condition_follows_from_p_cubed_below_a_mass_number()
        and the_strip_window_lies_in_the_open_band()
        and the_scaled_model_profile_is_G_x_to_the_minus_three_halves()
        and a_p_squared_relative_error_keeps_the_profile_within_p_squared_of_the_model()
        and the_scaled_twist_floor_is_d_free_given_the_centred_twist_order()
        and the_scaled_twist_floor_gives_the_inverse_chart_derivative_bound()
        and the_twist_form_reduces_to_the_budget()
        and the_single_budget_makes_phi_small_d_free()
        and the_first_slot_of_the_graph_map_has_no_correction()
        and the_oscillation_constant_is_below_one()
        and the_scaled_oscillation_is_at_most_nu_over_mu()
        and the_t_oscillation_is_at_most_d_nu()
        and the_half_power_of_d_is_at_most_one()
        and the_task_p3_oscillation_follows_from_the_d5_2_one()
        and the_derivative_of_psi_is_small_so_f_prime_is_positive()
        and the_second_derivative_of_psi_is_bounded()
        and the_circle_lies_in_the_open_window_of_the_chart()
        and the_lifted_rotation_number_is_n_plus_gamma_zero()
        and the_regular_longitude_is_exactly_the_mean_longitude()
        and the_fixed_point_equations_give_invariance_of_the_graph()
        and the_epsilon_scale_is_at_most_p()
        and the_unscaled_frequency_is_O_eps_to_the_minus_three()
        and the_ball_of_radius_p_M_is_invariant_and_contracting()
        and the_iteration_contracts_by_one_minus_half_kappa_p_fifth()
        and the_base_error_in_the_epsilon_scale_is_below_the_gap()
        and a_d_free_base_error_is_beaten_by_the_gap()
        and one_negative_power_of_d_in_the_base_error_breaks_the_gap()
        and the_pole_breaks_the_twist_floor_below_p_to_the_fourth()
        and the_exponential_range_lies_below_the_threshold()
        and no_pole_means_the_centred_error_is_p4()
        and centred_twist_order()
        and herman_theorem_licensed_pair()
        and scaled_exact_return()
        and scaled_graph_iteration()
        and scaled_drift_and_lambda_budget()
        and centred_twist_has_no_pole()
        and intersection_property_of_the_exact_return_map()
    )
