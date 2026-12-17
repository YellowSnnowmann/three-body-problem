"""Scalar checks for lemma h14-inner-eccentricity-band (see h14-inner-eccentricity-band.md).

Joins by reading, not checked here:
  J1  Note 89 (3) is true as written (only its algebra is used here, not its proof). Since
      2026-12-17 `j1_note_89_3_is_read` calls h311's J1, the same lemma (note 89 (3), read, in the
      contrapositive at D = R/(2a)), a named sorry whose text names both forms.
  J2  Checked since 2026-12-17 (`j2_the_energy_form_and_the_bounds_of_note_95`). E = eps + rho B
      - Psi is h11's checked `jacobi_energy_and_spin_are_the_notes`, with h11's readings. The two
      bounds are checked here for plain numbers. Read: the names. T = |u|^2/2 + rho |V|^2/2 >= 0
      and T = E + sum w x with x = 1/gap and weights 1, Lambda alpha, Lambda beta of sum
      W = 1 + Lambda (h11); every gap is at least 1 on a safe prefix; pair 12 is closest, so
      xm = 1/r; and E < 0 here (section 3: -E >= 1/3). Then r (-E) <= 1 + Lambda.
  (J3 of an earlier draft is gone: the tide bound is derived in section 4, step 1, of the note.)
  J4  The window of 20 physical time units (7 axis units, a <= 2) on one side of each point of the
      traverse. Checked since 2026-12-17 (`j4_a_window_on_one_side_of_every_point`), from h311's
      checked tide gradient |dF/dY| <= (1803/18) alpha beta r^2/R^4 and h15's checked rate and
      duration steps. Read: (a) f = x = -rho B/p^2 has rate f' = -V.grad Psi/p^2 (Y'' = K grad U
      and B' = K V.grad(U - 1/R), checked in h311, with Psi = Lambda F and rho K = Lambda), so
      |f'| <= w = |V| G/p^2 with G = |grad Psi| = Lambda |dF/dY|; (b) on the traverse
      (d <= x <= 6d, so B < 0) section 3 gives |V|^2 <= 8 K p^2, 4 p^2 R >= 1, r <= S_0 and
      r <= R/2, the givens of those theorems, and Lambda alpha beta = gamma; (c) w^2 <= cap^2
      with cap = sqrt(8 K) 256 c p^7, c = (1803/18) gamma S_0^2, so |f'| <= cap, and tau runs
      from the time where x = 6d to the time where x = d; (d) p small: 2048 sqrt(8 K) c p^3 <=
      kappa1, which depends only on the masses, beside kappa1 p^4 <= d; (e) the window lies in
      the traverse, so in the safe prefix.
This file checks only the arithmetic that joins those facts. A float run is not used.
"""

from totum import *

_h11 = use("h11-diameter-from-spin")
_h15 = use("h15-traverse-selection")
_h311 = use("h311-floor-small-eccentricity")


@theorem
def taylor_weights_give_the_tide_constant():
    """alpha, beta > 0 with alpha + beta = 1: (alpha beta^2 + beta alpha^2)/2 * 2 = alpha beta <= 1/4."""
    al, be = unknown("al"), unknown("be")
    with given(al > 0, be > 0, al + be == 1):
        weights = (al * be * be + be * al * al) / 2 * 2
        return show(weights == al * be) and show(al * be <= exact("1/4"))


@theorem
def tide_constant_after_halving_the_distance():
    """With r <= R/2 the second derivative of 1/|x| is at most 2/(R/2)^3 = 16/R^3 on the segment.

    So |Psi| <= Lambda * (1/4) * ... is covered by the safe round bound 8 gamma r^2 / R^3:
    Lambda * nu = gamma, and alpha beta <= 1/4 gives gamma r^2 / (R - r)^3 <= 8 gamma r^2 / R^3.
    """
    R, r = unknown("R"), unknown("r")
    with given(R > 0, r > 0, 2 * r <= R):
        # (R - r) >= R/2, so 1/(R-r)^3 <= 8/R^3, written without division
        return show(R - r >= R / 2) and show((R - r) ** 3 * 8 >= R**3)


@theorem
def the_constant_of_note_89_section_5():
    """157 * 16 = 2512, the factor in p >= d - 2512 gamma a^4 / R^3."""
    return 157 * 16 == 2512


@theorem
def the_explicit_tail_constant():
    """kappa1 = gamma (1024 r_max^2 + 1286144) from 2 * 8 * 64 and 2512 * 8 * 64."""
    return 2 * 8 * 64 == 1024 and 2512 * 8 * 64 == 1286144


@theorem
def the_outer_distance_floor():
    """If y = S p / (rho sqrt K) <= 29/100 then (1-y)^2 >= 1/2, so R >= (1-y)^2/(2 p^2) >= 1/(4 p^2)."""
    y = unknown("y")
    with given(y >= 0, y <= exact("29/100")):
        return show((1 - y) ** 2 >= exact("1/2"))


@theorem
def a_closest_gap_bound_from_energy():
    """r * (-E) <= 1 + Lambda and -E >= 1/3 give r <= 3 (1 + Lambda)."""
    r, mE, Lam = unknown("r"), unknown("mE"), unknown("Lam")
    with given(r > 0, Lam >= 0, mE >= exact("1/3"), r * mE <= 1 + Lam):
        return show(r <= 3 * (1 + Lam))


@theorem
def inverse_axis_from_energy_identity():
    """eps = E - rho B + Psi.  With E = -1/2 + D P, -rho B = x P, sigma = eps + 1/2:
    sigma = (x + D) P + Psi and 1/a = -2 eps = 1 - 2 sigma."""
    x, D, P, Psi, eps = (unknown(n) for n in ("x", "D", "P", "Psi", "eps"))
    with given(eps == -exact("1/2") + D * P + x * P + Psi):
        sigma = eps + exact("1/2")
        return show(sigma == (x + D) * P + Psi) and show(-2 * eps == 1 - 2 * sigma)


@theorem
def semi_major_axis_at_most_two():
    """a (1 - 2 sigma) = 1 and sigma <= 1/4 give a <= 2 (and a > 0)."""
    a, s = unknown("a"), unknown("s")
    with given(a > 0, a * (1 - 2 * s) == 1, s <= exact("1/4")):
        return show(a <= 2)


@theorem
def pericentre_floor_gives_the_eccentricity_bound():
    """Note 89 (3) contrapositive in unit-axis form: 1 - e >= inv - mu with inv = 1/a = 1 - 2 sigma.
    Then e <= 2 sigma + mu."""
    e, s, mu, inv = (unknown(n) for n in ("e", "s", "mu", "inv"))
    with given(inv == 1 - 2 * s, 1 - e >= inv - mu):
        return show(e <= 2 * s + mu)


@theorem
def the_eccentricity_constant_is_fifteen():
    """x <= 6d, |D| <= d, P >= 0, |Psi| <= psi, mu + 2 psi <= d P  imply  e <= 2 sigma + mu <= 15 d P.

    Here sigma = (x + D) P + Psi.  No division by d occurs."""
    x, D, d, P, Psi, psi, mu, e = (unknown(n) for n in ("x", "D", "d", "P", "Psi", "psi", "mu", "e"))
    with given(d > 0, P >= 0, x >= 0, x <= 6 * d, D <= d, D >= -d, Psi <= psi, Psi >= -psi, mu >= 0, mu + 2 * psi <= d * P):
        sigma = (x + D) * P + Psi
        with given(e <= 2 * sigma + mu):
            return show((x + D) * P <= 7 * d * P) and show(e <= 15 * d * P)


@theorem
def the_sigma_range_when_energy_clearance_is_at_most_d():
    """x in [d, 6d], |D| <= d, 2|Psi| <= d P: sigma in [-dP/2, 7dP + dP/2], hence |sigma| <= 8 d P."""
    x, D, d, P, Psi = (unknown(n) for n in ("x", "D", "d", "P", "Psi"))
    with given(d > 0, P >= 0, x >= d, x <= 6 * d, D <= d, D >= -d, 2 * Psi <= d * P, -2 * Psi <= d * P):
        sigma = (x + D) * P + Psi
        return show(sigma <= 8 * d * P) and show(sigma >= -8 * d * P)


@theorem
def a_fixed_clearance_eta_gives_a_constant_with_one_over_d():
    """If |D| <= eta only, the same chain gives e <= (12 + 2 eta/d + 1) d P.  For eta fixed the factor
    (12 + 2 eta/d) is unbounded as d -> 0: it is the 1/d that the note asks about."""
    d, eta = unknown("d"), unknown("eta")
    with given(d > 0, eta > 0):
        return show((12 * d + 2 * eta) / d == 12 + 2 * eta / d) and show(2 * eta / d > 0)


@theorem
def traverse_of_x_gives_traverse_of_t_when_the_offset_is_at_most_d():
    """x = t - D with |D| <= d: x = 6d gives t >= 5d, x = d gives t <= 2d (note 184 section 1)."""
    t, D, d = unknown("t"), unknown("D"), unknown("d")
    with given(d > 0, D <= d, D >= -d):
        return show(6 * d + D >= 5 * d) and show(d + D <= 2 * d)


@theorem
def safe_in_physical_units_is_safe_in_axis_units():
    """A gap g >= 1 in units of length is g/a >= 1/a in units of a, for any a > 0."""
    g, a = unknown("g"), unknown("a")
    with given(g >= 1, a > 0):
        return show(g / a >= 1 / a)


@theorem
def the_nearest_gap_is_at_most_the_weight_over_minus_e():
    """J2: T >= 0, T = E + sum w x and 0 < x <= xm give -E <= W xm, W = w1 + w2 + w3.

    With xm = 1/r (pair 12 closest) and E < 0 this is r <= (1 + Lambda)/(-E).
    """
    w1, w2, w3, x1, x2, x3, xm, e, t = (
        unknown(n) for n in ("w1", "w2", "w3", "x1", "x2", "x3", "xm", "E", "T")
    )
    with given(
        w1 > 0,
        w2 > 0,
        w3 > 0,
        x1 > 0,
        x2 > 0,
        x3 > 0,
        x1 <= xm,
        x2 <= xm,
        x3 <= xm,
        t >= 0,
        t == e + w1 * x1 + w2 * x2 + w3 * x3,
        example=[w1 == 1, w2 == 1, w3 == 1, x1 == 1, x2 == 1, x3 == 1, xm == 1, e == -1, t == 2],
    ):
        return show(-e <= (w1 + w2 + w3) * xm)


@theorem
def the_inner_speed_is_bounded_by_the_weight():
    """J2: E <= 0, gaps at least one (0 < x <= 1), T = E + sum w x and T = u2/2 + rho V2/2
    give u2/2 <= W = w1 + w2 + w3, that is |u|^2/2 <= 1 + Lambda."""
    w1, w2, w3, x1, x2, x3, e, t, u2, v2, rho = (
        unknown(n) for n in ("w1", "w2", "w3", "x1", "x2", "x3", "E", "T", "u2", "V2", "rho")
    )
    with given(
        w1 > 0,
        w2 > 0,
        w3 > 0,
        x1 > 0,
        x2 > 0,
        x3 > 0,
        x1 <= 1,
        x2 <= 1,
        x3 <= 1,
        e <= 0,
        rho > 0,
        v2 >= 0,
        t == e + w1 * x1 + w2 * x2 + w3 * x3,
        t == u2 / 2 + rho * v2 / 2,
        example=[
            *[w1 == 1, w2 == 1, w3 == 1, x1 == 1, x2 == 1, x3 == 1, e == -1, t == 2],
            *[u2 == 4, v2 == 0, rho == 1],
        ],
    ):
        return show(u2 / 2 <= w1 + w2 + w3)


@theorem
def j1_note_89_3_is_read():
    """J1, read and not rechecked: note 89 (3) and its contrapositive at D = R/(2a).

    The same lemma as h311's J1, a named sorry there, which this calls."""
    return _h311.j1_periapsis_against_actual_distance()


@theorem
def j2_the_energy_form_and_the_bounds_of_note_95():
    """J2: E = eps + rho B - Psi (h11's checked Jacobi forms), r <= (1 + Lambda)/(-E) and
    |u|^2/2 <= 1 + Lambda (above). The names are read (top of the program)."""
    return (
        _h11.jacobi_energy_and_spin_are_the_notes()
        and the_nearest_gap_is_at_most_the_weight_over_minus_e()
        and the_inner_speed_is_bounded_by_the_weight()
    )


@theorem
def the_tide_gradient_gives_the_constant_c():
    """J4: |dF/dY| R^4 <= (1803/18) alpha beta r^2 (h311), G = Lambda |dF/dY|,
    Lambda alpha beta = gamma and 0 < r <= S_0 give G R^4 <= c = (1803/18) gamma S_0^2."""
    g, gf, lam, al, be, gam, r, s0, big = (
        unknown(n) for n in ("G", "gF", "Lam", "al", "be", "gamma", "r", "S0", "R")
    )
    with given(
        gf >= 0,
        lam > 0,
        al > 0,
        be > 0,
        gam == lam * al * be,
        r > 0,
        r <= s0,
        big > 0,
        gf * big**4 <= exact("1803/18") * al * be * r**2,
        g == lam * gf,
        example=[gf == 0, lam == 1, al == 1, be == 1, gam == 1, r == 1, s0 == 1, big == 1, g == 0],
    ):
        return show(
            g * big**4 <= exact("1803/18") * gam * s0**2,
            using=[lam * (gf * big**4) <= lam * (exact("1803/18") * al * be * r**2), r**2 <= s0**2],
        )


@theorem
def the_traverse_is_longer_than_forty():
    """J4: tau >= 5 d/cap (h15) with cap = 256 k c p^7 (k = sqrt(8 K)), kappa1 p^4 <= d and
    2048 k c p^3 <= kappa1 give tau >= 40."""
    tau, d, p, c, k, kap, cap = (unknown(n) for n in ("tau", "d", "p", "c", "k", "kappa1", "cap"))
    one = [d == 1, p == exact("1/8"), c == 1, k == 1, kap == 4, cap == exact("1/8192")]
    with given(
        d > 0,
        p > 0,
        c > 0,
        k > 0,
        kap > 0,
        cap == 256 * k * c * p**7,
        kap * p**4 <= d,
        2048 * k * c * p**3 <= kap,
        example=one,
    ):
        positive = show(cap > 0)
        small = show(8 * cap <= d, using=[2048 * k * c * p**7 <= kap * p**4])
        with given(cap > 0, tau >= 5 * d / cap, example=[*one, tau == 40960]):
            long = show(tau >= 40, using=[8 * cap <= d, 5 * d / cap >= 40])
        return positive and small and long


@theorem
def the_window_of_seven_axis_units_fits_on_one_side():
    """7 axis units are 7 a^(3/2) <= 20 physical units when 0 < a <= 2 (49 a^3 <= 400), and
    every t in an interval [0, T] with T >= 40 has at least 20 units before it or after it."""
    a, t, span = unknown("a"), unknown("t"), unknown("T")
    with given(a > 0, a <= 2):
        short = show(49 * a**3 <= 400)
    with given(t >= 0, t <= span, span >= 40):
        if t >= 20:
            return short and show(t >= 20)
        return short and show(span - t >= 20)


@theorem
def j4_a_window_on_one_side_of_every_point():
    """J4: a window of 20 physical units (7 axis units) on one side of every point of the
    traverse, from |dx/dt| <= cap = O(p^7), itself from the O(p^8) outer force. Checked by the
    theorems called; the instantiation is read (J4 at the top of the program)."""
    return (
        _h311.the_gradient_of_the_tide_is_order_r_squared_over_R_to_the_4()
        and the_tide_gradient_gives_the_constant_c()
        and _h15.tide_force_is_order_p_to_the_eighth()
        and _h15.rate_of_f_is_order_p_to_the_seventh()
        and _h15.f_falls_no_faster_than_its_rate_cap()
        and _h15.a_traverse_lasts_at_least_five_d_over_the_cap()
        and the_traverse_is_longer_than_forty()
        and the_window_of_seven_axis_units_fits_on_one_side()
    )


@theorem
def band_dynamics_joins_are_open():
    """The joins: J1 rests on reading (h311's named sorry); J2 and J4 are checked."""
    return (
        j1_note_89_3_is_read()
        and j2_the_energy_form_and_the_bounds_of_note_95()
        and j4_a_window_on_one_side_of_every_point()
    )
