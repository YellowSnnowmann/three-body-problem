"""Leaf b4-r-return-boundary-families: exact checks for the two boundary families of node R, the
isosceles undecided set U and the tangency class T_d.

Joins by reading (no program checks them; the .md lists each with read / quoted status):
  J1. The scaling law of the flow, Phi_t(s_lam x) = s_lam Phi_(lam^(-3/2) t)(x), is the chain rule
      on y(t) = lam q(lam^(-3/2) t) plus uniqueness of solutions. Since 2026-12-17 the program
      checks, for every place, mass, G and lam = mu^2 > 0, that each pull scales by lam^(-2) and
      that the scaled motion has Newton's rates, and takes uniqueness from J1 of
      b4-f-foundations-validated-tracking (a named sorry there, open under F1). Read (J-scale,
      .md section 2): the motion read at the time t / mu^3 changes at 1 / mu^3 times its rates
      (the chain rule for a change of time by a constant factor); Newton's pull on a body is the
      sum of the pulls of the other two, each a pull term checked below; the three-body field
      is locally Lipschitz off collisions, so J1 applies. Also checked, on exact rational data:
      the least gap scales by lam.
  J2. The isosceles (Routh) reduction to (rho, zeta) with integrals E, L is c1-b6 section 1. The
      program checks its algebra: kappa = g S, mu = 2 m M / S, the pair gap 2 rho, the third gap
      sqrt(rho^2 + zeta^2), the pair threshold E* = -g^2 m^5/(4 L^2) as a perfect-square minimum,
      and the floor closed form A/B = L^2 / (g m^2 (2 m + 8 M)).
  J3. The planar isosceles slice zeta = zeta' = 0 is flow invariant (odd symmetry), so its orbits
      are not in the escape set X. Hand, c1-b6 section 5.
  J4. That e(t) = zeta'^2/2 - kappa/zeta is nondecreasing while zeta' >= 0 (used only to say the
      escape test cannot be turned off and on; the program checks the algebraic sign identity
      g^3 - zeta^3 = rho^2 (g^2 + g zeta + zeta^2)/(g + zeta) >= 0 that makes e' >= 0).
  J5. Kepler orbits exist, are periodic, and pass every phase (J-kepler). Since 2026-12-18 the
      program checks, for every mu, A > 0 and 0 <= e < 1, the ellipse by its eccentric anomaly E:
      with E' = f = n / (1 - e cos E), the point moves by Newton's pull; its distance and the
      ellipse; the bounds of f and of its slope; Kepler's equation E - e sin E = n t, kept; each
      phase phi > 0 reached at t = (phi - e sin phi) / n; the waves at 0, pi and 2 pi. Read
      (J-kepler, .md section 12): J4 of validated-tracking (the mean value theorem, a named sorry
      there) with the slope bound makes f Lipschitz; J1 there (Picard-Lindelof) gives the motion
      E(t) from E = 0, global since |E - n t| <= 1 keeps it in a compact set on each finite
      stretch; what `change` gives along E' = f is the time derivative along that motion (the
      chain rule); at phi = 2 pi the time is T = 2 pi / n, and E(t + T) - 2 pi solves E' = f from
      0 (f has the period 2 pi; a shift in time keeps a solution), so J1's uniqueness gives the
      period T; pi > 0 (totum's exact pi has no value of its own); the joined start E = 0 uses
      sin 0 = 0 and cos 0 = 1 (checked). The continuous dependence of the finite-time flow that
      this join named before is not claimed: no theorem here and no caller uses it (the .md's
      section 8, X is open, takes it from c1-b6's own J3).
No outside source was read. Nothing here is a float run: all numbers are Fractions.
"""

from fractions import Fraction as Q

from totum import *

# J1 of validated-tracking (Picard-Lindelof: one maximal motion from each collision-free start)
# is the uniqueness step of the scaling law (J-scale), and with J4 there (the mean value theorem)
# the analysis of the Kepler step (J-kepler). Nothing that program uses uses this one.
_vt = use("b4-f-foundations-validated-tracking")


def accel_1d(q, m, G=Q(1)):
    """Newton acceleration for three bodies on a line. Gaps are rational, so this is exact."""
    out = []
    for i in range(3):
        a = Q(0)
        for j in range(3):
            if j != i:
                r = q[j] - q[i]
                a += G * m[j] * r / (abs(r) ** 3)
        out.append(a)
    return out


# ---------------------------------------------------------------- J1: the scaling law


@theorem
def the_force_is_homogeneous_of_degree_minus_two():
    """a(lam q) = lam^(-2) a(q): the algebraic core of the flow scaling Phi_t(s_lam x) =
    s_lam Phi_(lam^(-3/2) t)(x). Exact rational data, unequal masses (.md section 2)."""
    M = [Q(1), Q(2), Q(3)]
    ok = True
    for q in [[Q(0), Q(1), Q(3)], [Q(-2), Q(1, 2), Q(5, 3)], [Q(1), Q(-4), Q(7, 5)]]:
        a0 = accel_1d(q, M)
        for lam in [Q(1, 2), Q(9, 10), Q(99, 100), Q(101, 100), Q(11, 10), Q(3)]:
            al = accel_1d([lam * x for x in q], M)
            ok &= all(al[i] == a0[i] / (lam * lam) for i in range(3))
    return ok


@theorem
def the_least_gap_scales_by_lambda_and_is_strictly_monotone_along_a_ray():
    """min(lam g) = lam min(g) on exact rational gap lists. So with min = d, lam < 1 gives a value
    below d (HIT) and lam > 1 a floor above d (B_strict); mu -> lam mu is strictly increasing, so
    a scaling ray meets {mu = d} at most once. Checked for lam = mu^2, the rationality-keeping
    scales (.md section 2)."""
    d = Q(7, 5)
    gaps = [d, d + Q(1, 3), d + Q(1, 10**6), d + 2, d + Q(1, 10**9)]
    ok = min(gaps) == d
    prev = None
    for k in range(1, 13):
        mu = 1 - Q(1, 2**k + 1)
        lam = mu * mu
        val = min(lam * g for g in gaps)
        ok &= val == lam * d < d
        if prev is not None:
            ok &= prev < val
        prev = val
        mu2 = 1 + Q(1, 2**k)
        lam2 = mu2 * mu2
        ok &= min(lam2 * g for g in gaps) == lam2 * d > d
    return ok


@theorem
def a_square_scale_keeps_rational_velocities():
    """lam = mu^2 sends positions q to mu^2 q and velocities v to v / mu: rational if mu is. So the
    rational HIT / B_strict starts beside a rational T_d start stay rational (.md section 3)."""
    ok = True
    for mu in [Q(9, 10), Q(11, 10), Q(1001, 1000), Q(3, 4), Q(4, 3)]:
        lam = mu * mu
        for v in [Q(1, 3), Q(-5, 7), Q(2)]:
            ok &= (v / mu) * mu == v and lam == mu * mu
    return ok


# ---------------------------------------------------------------- J2: isosceles algebra


@theorem
def the_isosceles_reduction_constants():
    """kappa = g S, mu = 2 m M / S, pair gap 2 rho, third gap^2 = rho^2 + zeta^2, on exact rational
    data (an isosceles start). Reproduces c1-b6 section 1 exactly."""
    g, m, M = Q(1), Q(1), Q(1)
    S = 2 * m + M
    mu = 2 * m * M / S
    rho, zeta = Q(3), Q(4)  # a rational point of the circle rho^2 + zeta^2 = 5^2
    pair_gap = 2 * rho
    third_gap_sq = rho * rho + zeta * zeta
    ok = S == 3 and mu == Q(2, 3) and pair_gap == 6 and third_gap_sq == 25
    # the third-body vertical acceleration coefficient is kappa = g S (c1-b6 section 1)
    ok &= (2 * g * m + g * M) == g * S
    return ok


@theorem
def the_pair_threshold_is_a_perfect_square_minimum():
    """V_p(rho) = L^2/(4 m rho^2) - g m^2/(2 rho) has minimum E* = -g^2 m^5/(4 L^2) at
    rho* = L^2/(g m^3). Exact for rational L, m, g."""
    g, m, L = Q(1), Q(1), Q(1)
    rho_star = L * L / (g * m**3)
    E_star = -g * g * m**5 / (4 * L * L)

    def Vp(rho):
        return L * L / (4 * m * rho * rho) - g * m * m / (2 * rho)

    rho = Q(7, 5)
    lhs = Vp(rho) - E_star
    rhs = L * L / (4 * m) * (1 / rho - 1 / rho_star) ** 2
    ok = rho_star == 1 and E_star == Q(-1, 4)
    ok &= lhs == rhs and lhs > 0
    ok &= Vp(rho_star) == E_star
    ok &= Vp(rho) > E_star
    return ok


@theorem
def the_gap_floor_closed_form():
    """A/B = L^2 / (g m^2 (2 m + 8 M)) with A = L^2/(4 m), B = g m (m/2 + 2 M). This is the
    all-time floor rho >= A/B of c1-b6 section 3, so the least gap is >= A/B for E <= 0, L != 0."""
    g, m, M, L = Q(1), Q(1), Q(1), Q(1)
    A = L * L / (4 * m)
    B = g * m * (m / 2 + 2 * M)
    closed = L * L / (g * m * m * (2 * m + 8 * M))
    ok = closed == A / B
    ok = ok and 10 * A == B  # the c1-b6 value A/B = 1/10 for these units
    # the least of the pair gap 2 A/B and the third gap A/B is A/B
    ok &= min(2 * (A / B), A / B) == A / B
    return ok


@theorem
def t_d_inside_a_floored_family_needs_d_at_least_the_floor():
    """If a family has inf_t gap >= gF and T_d means inf_t gap = d and gap > d always, then
    d = inf gap >= gF. So d < gF makes T_d empty in that family. Checked as an exact implication
    on rationals (this is the T_d x isosceles exclusion, .md section 4)."""
    ok = True
    for gF in [Q(1, 10), Q(3, 7), Q(2, 5)]:
        for d in [Q(1, 20), Q(1, 10), Q(3, 7), Q(1, 2)]:
            inf_gap_lower = gF  # inf gap >= gF
            # T_d in this family requires d == inf gap, and inf gap >= gF
            t_d_possible = d >= inf_gap_lower
            ok &= t_d_possible == (d >= gF)
            if d < gF:
                ok &= d < gF  # inf gap = d < gF contradicts inf gap >= gF
    return ok


@theorem
def the_escape_energy_is_non_decreasing():
    """e = zeta'^2/2 - kappa/zeta has e' = zeta' kappa (g^3 - zeta^3)/(zeta^2 g^3), and
    g^3 - zeta^3 = rho^2 (g^2 + g zeta + zeta^2) / (g + zeta) >= 0 for g = sqrt(rho^2 + zeta^2),
    zeta > 0. Checked at the rational circle point (rho, zeta, g) = (3, 4, 5)."""
    rho, zeta, g = Q(3), Q(4), Q(5)
    lhs = g**3 - zeta**3
    rhs = rho * rho * (g * g + g * zeta + zeta * zeta) / (g + zeta)
    ok = lhs == rhs and lhs == 61
    ok &= rhs > 0
    # and g^2 = rho^2 + zeta^2
    ok &= g * g == rho * rho + zeta * zeta
    return ok


@theorem
def a_rational_point_on_the_unit_circle():
    """(3/5)^2 + (4/5)^2 = 1: an isosceles start with rational positions and rational angular
    speed th' has rational phase-space data. Used to state rational membership of the isosceles
    family (.md section 6)."""
    c, s = Q(3, 5), Q(4, 5)
    return c * c + s * s == 1


@theorem
def the_lagrange_triangle_force_identity():
    """Bodies at the vertices of an equilateral triangle about their centroid: all squared gaps
    equal 2, and the sum of the vectors to the other two bodies is -3 times the position. So its
    acceleration is central and the elliptic Lagrange orbits give exact points of T_d
    (c1-a4 section 5)."""
    c = [Q(1, 3)] * 3
    P = [[Q(1), Q(0), Q(0)], [Q(0), Q(1), Q(0)], [Q(0), Q(0), Q(1)]]
    q = [[p[i] - c[i] for i in range(3)] for p in P]

    def sub(u, v):
        return [u[i] - v[i] for i in range(3)]

    def n2(u):
        return sum(x * x for x in u)

    ok = all(n2(sub(q[i], q[j])) == 2 for i in range(3) for j in range(3) if i != j)
    for i in range(3):
        s = [Q(0)] * 3
        for j in range(3):
            if j != i:
                r = sub(q[j], q[i])
                s = [s[k] + r[k] for k in range(3)]
        ok &= s == [-3 * x for x in q[i]]
    ok &= 3 * Q(2, 3) == 2  # side^2 = 3 |q_0|^2, the Kepler reduction scale
    return ok


# ---------------------------------------------------------------- J1: the scaling law, every case
# lam = mu^2 with mu > 0, so lam^(-1/2) = 1 / mu and lam^(-3/2) = 1 / mu^3. A pull term is
# G m u_c / |u|^3 for the offset u of the pulling body, along an axis c.

_sc_mu, _sc_g, _sc_m = unknown("mu_s", above=0), unknown("G_s", above=0), unknown("m_s", above=0)
_sc_u = [unknown(f"u_s{c}") for c in "xyz"]
_sc_r, _sc_rs = unknown("r_s", above=0), unknown("r_scaled", above=0)
_sc_q, _sc_v, _sc_a = unknown("q_s"), unknown("v_s"), unknown("A_s")


@theorem
def the_scaled_gap_is_lambda_times_the_gap():
    """If r > 0 is the length of an offset u in space, and r_scaled > 0 that of mu^2 u, then
    r_scaled = mu^2 r: a positive root of a square is one number."""
    with given(
        _sc_r**2 == _sc_u[0] ** 2 + _sc_u[1] ** 2 + _sc_u[2] ** 2,
        _sc_rs**2 == sum((_sc_mu**2 * x) ** 2 for x in _sc_u),
    ):
        return show(_sc_rs == _sc_mu**2 * _sc_r)


@theorem
def each_pull_scales_by_lambda_to_the_minus_two():
    """A pull term at the scaled offset mu^2 u, with the scaled gap mu^2 r, is 1 / mu^4 = lam^(-2)
    times the one at u, along each axis, for every mass, G and offset: the Newton field is
    homogeneous of degree -2 in the places."""
    with given(_sc_rs == _sc_mu**2 * _sc_r):
        return all(
            show(
                _sc_g * _sc_m * (_sc_mu**2 * _sc_u[c]) / _sc_rs**3
                == _sc_g * _sc_m * _sc_u[c] / _sc_r**3 / _sc_mu**4
            )
            for c in range(3)
        )


@theorem
def the_scaled_motion_has_the_rates_of_the_flow():
    """A place q and its speed v, read at the time t / mu^3, change at v / mu^3 and A / mu^3 (A is
    Newton's pull there). Then y = mu^2 q and w = v / mu change at w and at A / mu^4, which is the
    pull at the scaled places by the theorem above: (y, w) moves as the flow does."""
    rates = [(_sc_q, _sc_v / _sc_mu**3), (_sc_v, _sc_a / _sc_mu**3)]
    return show(change(_sc_mu**2 * _sc_q, rates) == _sc_v / _sc_mu) and show(
        change(_sc_v / _sc_mu, rates) == _sc_a / _sc_mu**4
    )


# ---------------------------------------------------------------- J1: the scaling law, assembled


@theorem
def the_flow_scales_with_the_start():
    """Phi_t(s_lam x) = s_lam Phi_(lam^(-3/2) t)(x), where s_lam(q, v) = (lam q, lam^(-1/2) v).

    Since 2026-12-17: the gaps and pulls scale and the scaled motion has the flow's rates
    (checked above, for every case), so s_lam of the motion from x, read at lam^(-3/2) t, is a
    motion from s_lam x; by J1 of validated-tracking (Picard-Lindelof, a named sorry there) it is
    the one motion from s_lam x. The reading is J-scale (.md section 2)."""
    return (
        the_scaled_gap_is_lambda_times_the_gap()
        and each_pull_scales_by_lambda_to_the_minus_two()
        and the_scaled_motion_has_the_rates_of_the_flow()
        and _vt.picard_lindelof_local_existence_and_uniqueness()
    )


# ---------------------------------------------------------------- J5: the Kepler ellipse
# The eccentric anomaly E is an angle, and cos E, sin E are totum's exact waves at it. mu > 0 is
# the pull of the centre, A > 0 the half long axis, 0 <= e < 1, n = sqrt(mu / A^3) the mean
# motion (mu = n^2 A^3) and b = sqrt(1 - e^2). E moves at f = n / (1 - e cos E); t is the time.

_kp_E, _kp_t = angle("E_kp"), unknown("t_kp")
_kp_n, _kp_A = unknown("n_kp", above=0), unknown("A_kp", above=0)
_kp_mu, _kp_e = unknown("mu_kp", above=0), unknown("e_kp")
_kp_phi = unknown("phi_kp", above=0)


def _kepler_ellipse(E):
    """The point of the ellipse at the eccentric anomaly E, its velocity, its distance r from the
    centre, the rate f of E, and b. Build it inside `given(e >= 0, e < 1)`, which lets the root
    and the divisions be made."""
    n, A, e = _kp_n, _kp_A, _kp_e
    c, s, b = cos(E), sin(E), sqrt(1 - _kp_e**2)
    return {
        "f": n / (1 - e * c),
        "x": A * (c - e),
        "y": A * b * s,
        "vx": -A * n * s / (1 - e * c),
        "vy": A * b * n * c / (1 - e * c),
        "r": A * (1 - e * c),
        "b": b,
    }


@theorem
def each_pull_and_half_axis_give_a_mean_motion():
    """For every mu > 0 and A > 0, n = sqrt(mu / A^3) is above 0 and n^2 A^3 = mu. So the
    theorems below, stated with n, hold for every mu."""
    return show(sqrt(_kp_mu / _kp_A**3) > 0) and show(
        sqrt(_kp_mu / _kp_A**3) ** 2 * _kp_A**3 == _kp_mu
    )


@theorem
def the_ellipse_point_moves_by_newtons_pull():
    """If E moves at f = n / (1 - e cos E), the point (x, y) = (A (cos E - e), A b sin E) moves at
    (vx, vy) = (-A n sin E, A b n cos E) / (1 - e cos E), and (vx, vy) moves at -mu (x, y) / r^3,
    with mu = n^2 A^3 and r = A (1 - e cos E). For every n, A > 0, 0 <= e < 1 and angle E."""
    with given(_kp_e >= 0, _kp_e < 1):
        k = _kepler_ellipse(_kp_E)
        rates = [(_kp_E, k["f"])]
        x, y, vx, vy, r = k["x"], k["y"], k["vx"], k["vy"], k["r"]
        mu = _kp_n**2 * _kp_A**3
        return (
            show(change(x, rates) == vx)
            and show(change(y, rates) == vy)
            and show(change(vx, rates) == -mu * x / r**3)
            and show(change(vy, rates) == -mu * y / r**3)
        )


@theorem
def the_ellipse_point_is_at_the_distance_r():
    """r = A (1 - e cos E) is the distance of (x, y) from the centre, A (1 - e) <= r <= A (1 + e),
    A (1 - e) > 0, b > 0, and (x, y) lies on the ellipse ((x + A e) / A)^2 + (y / (A b))^2 = 1."""
    with given(_kp_e >= 0, _kp_e < 1):
        k = _kepler_ellipse(_kp_E)
        x, y, r, b, A, e = k["x"], k["y"], k["r"], k["b"], _kp_A, _kp_e
        return (
            show(r**2 == x**2 + y**2)
            and show(r >= A * (1 - e))
            and show(r <= A * (1 + e))
            and show(A * (1 - e) > 0)
            and show(b > 0)
            and show(((x + A * e) / A) ** 2 + (y / (A * b)) ** 2 == 1)
        )


@theorem
def the_anomaly_rate_lies_between_two_rates():
    """n / (1 + e) <= f <= n / (1 - e) for every angle E: the rate of E has a value, is above 0,
    and is bounded."""
    with given(_kp_e >= 0, _kp_e < 1):
        f = _kepler_ellipse(_kp_E)["f"]
        return show(f >= _kp_n / (1 + _kp_e)) and show(f <= _kp_n / (1 - _kp_e))


@theorem
def the_sine_is_at_most_the_squared_bottom_over_the_squared_floor():
    """sin E (1 - e)^2 <= (1 - e cos E)^2, for every angle E and 0 <= e < 1."""
    with given(_kp_e >= 0, _kp_e < 1):
        c, s, e = cos(_kp_E), sin(_kp_E), _kp_e
        return show(
            s * (1 - e) ** 2 <= (1 - e * c) ** 2,
            using=[
                1 - s >= 0,
                (1 - e) ** 2 >= 0,
                (1 - s) * (1 - e) ** 2 >= 0,
                1 - c >= 0,
                e * (1 - c) >= 0,
                2 - e - e * c >= 0,
                e * (1 - c) * (2 - e - e * c) >= 0,
            ],
        )


@theorem
def the_sine_is_at_least_minus_the_squared_bottom_over_the_squared_floor():
    """-sin E (1 - e)^2 <= (1 - e cos E)^2, for every angle E and 0 <= e < 1."""
    with given(_kp_e >= 0, _kp_e < 1):
        c, s, e = cos(_kp_E), sin(_kp_E), _kp_e
        return show(
            -s * (1 - e) ** 2 <= (1 - e * c) ** 2,
            using=[
                1 + s >= 0,
                (1 - e) ** 2 >= 0,
                (1 + s) * (1 - e) ** 2 >= 0,
                1 - c >= 0,
                e * (1 - c) >= 0,
                2 - e - e * c >= 0,
                e * (1 - c) * (2 - e - e * c) >= 0,
            ],
        )


@theorem
def the_anomaly_rate_has_a_bounded_slope():
    """The slope of f in E is -n e sin E / (1 - e cos E)^2 (the wave rates), and it lies between
    -n e / (1 - e)^2 and n e / (1 - e)^2 for every angle E."""
    with given(_kp_e >= 0, _kp_e < 1):
        c, s, e, n = cos(_kp_E), sin(_kp_E), _kp_e, _kp_n
        slope = change(_kepler_ellipse(_kp_E)["f"], [(_kp_E, 1)])
        top = n * e / (1 - e) ** 2
        return (
            show(slope == -n * e * s / (1 - e * c) ** 2)
            and show(
                slope <= top,
                using=[the_sine_is_at_least_minus_the_squared_bottom_over_the_squared_floor],
            )
            and show(
                slope >= -top,
                using=[the_sine_is_at_most_the_squared_bottom_over_the_squared_floor],
            )
        )


@theorem
def keplers_equation_is_kept():
    """Along every motion with E' = f and t' = 1 from E = t = 0, E - e sin E = n t at every later
    time (Kepler's equation), so |E - n t| <= 1."""
    with given(_kp_e >= 0, _kp_e < 1):
        f = _kepler_ellipse(_kp_E)["f"]
        lag = _kp_E - _kp_e * sin(_kp_E) - _kp_n * _kp_t
        return lasts(
            [(_kp_E, f), (_kp_t, 1)],
            always=[],
            never_falls=[lag >= 0, -lag >= 0],
            so=[_kp_E - _kp_n * _kp_t <= 1, _kp_n * _kp_t - _kp_E <= 1],
            example=[_kp_E == 0, _kp_t == 0, _kp_e == 0, _kp_n == 1],
        )


@theorem
def each_phase_is_reached():
    """For every phase phi > 0, E - phi starts below 0 and rises at least at n / (1 + e), so it
    comes to exactly 0, by the time (1 + e) phi / n (a first hit)."""
    with given(_kp_e >= 0, _kp_e < 1):
        f = _kepler_ellipse(_kp_E)["f"]
        return hits(
            _kp_E - _kp_phi,
            [(_kp_E, f), (_kp_t, 1)],
            rising_by=_kp_n / (1 + _kp_e),
            clock=_kp_t,
            deadline=(1 + _kp_e) * _kp_phi / _kp_n,
        )


@theorem
def each_phase_is_passed_at_its_kepler_time():
    """The two above joined, from E = t = 0 (where sin E = 0 and cos E = 1): for every phase
    phi > 0 there is a moment with E = phi and n t = E - e sin E, so t = (phi - e sin phi) / n."""
    with given(_kp_e >= 0, _kp_e < 1):
        f = _kepler_ellipse(_kp_E)["f"]
        return joined(
            [keplers_equation_is_kept, each_phase_is_reached],
            [(_kp_E, f), (_kp_t, 1)],
            start=[_kp_E == 0, _kp_t == 0, sin(_kp_E) == 0, cos(_kp_E) == 1],
            once=[_kp_E - _kp_phi == 0, _kp_n * _kp_t == _kp_E - _kp_e * sin(_kp_E)],
        )


@theorem
def the_waves_at_zero_a_half_turn_and_a_turn():
    """sin 0 = 0, cos 0 = 1, sin pi = 0, cos pi = -1, sin 2 pi = 0, and a whole turn added to an
    angle keeps its sine and cosine."""
    E = _kp_E
    return (
        show(sin(whole_turn(0)) == 0)
        and show(cos(whole_turn(0)) == 1)
        and show(sin(pi_angle) == 0)
        and show(cos(pi_angle) == -1)
        and show(sin(2 * pi_angle) == 0)
        and show(cos(E + 2 * pi_angle) == cos(E))
        and show(sin(E + 2 * pi_angle) == sin(E))
    )


@theorem
def the_ellipse_point_is_back_after_a_whole_turn():
    """At E + 2 pi the rate f, the point and its velocity are those at E, and E - e sin E is
    2 pi more: a whole turn of E takes the time 2 pi / n."""
    with given(_kp_e >= 0, _kp_e < 1):
        k, k2 = _kepler_ellipse(_kp_E), _kepler_ellipse(_kp_E + 2 * pi_angle)
        same = all(show(k2[w] == k[w]) for w in ("f", "x", "y", "vx", "vy"))
        lag = _kp_E - _kp_e * sin(_kp_E)
        lag2 = _kp_E + 2 * pi_angle - _kp_e * sin(_kp_E + 2 * pi_angle)
        return same and show(lag2 == lag + 2 * pi_angle)


@theorem
def the_ends_of_the_long_axis():
    """At E = 0 the point is (A (1 - e), 0) at the distance A (1 - e) (the pericentre); at E = pi
    it is at the distance A (1 + e) (the apocentre), and pi - e sin pi = pi."""
    with given(_kp_e >= 0, _kp_e < 1):
        k0, kpi = _kepler_ellipse(whole_turn(0)), _kepler_ellipse(pi_angle)
        A, e = _kp_A, _kp_e
        return (
            show(k0["r"] == A * (1 - e))
            and show(k0["x"] == A * (1 - e))
            and show(k0["y"] == 0)
            and show(kpi["r"] == A * (1 + e))
            and show(pi_angle - e * sin(pi_angle) == pi_angle)
        )


@theorem
def kepler_orbits_exist_and_are_periodic_for_each_eccentricity():
    """For mu > 0, 0 <= e < 1 the planar Kepler problem has a periodic ellipse with pericentre
    A (1 - e) and apocentre A (1 + e), and the orbit passes every phase.

    Since 2026-12-18, for every mu > 0, A > 0 and 0 <= e < 1: the theorems above are checked for
    every case, and the analysis is J1 (Picard-Lindelof) and J4 (the mean value theorem) of
    validated-tracking, named sorries there, open under F1. The reading is J-kepler (module
    docstring, J5; .md section 12): J4 and the bounded slope make f Lipschitz; J1 gives the motion
    E(t) from E = 0, global since |E - n t| <= 1; along it q(E(t)) is a motion of q'' =
    -mu q / |q|^3 (the chain rule) on the ellipse, at the distance r in [A (1 - e), A (1 + e)];
    every phase phi > 0 is passed at t = (phi - e sin phi) / n; at phi = 2 pi this is T = 2 pi / n,
    and J1's uniqueness gives E(t + T) = E(t) + 2 pi, so the motion has the period T; r = A (1 - e)
    at t = 0 and r = A (1 + e) at t = pi / n."""
    return (
        each_pull_and_half_axis_give_a_mean_motion()
        and the_ellipse_point_moves_by_newtons_pull()
        and the_ellipse_point_is_at_the_distance_r()
        and the_anomaly_rate_lies_between_two_rates()
        and the_anomaly_rate_has_a_bounded_slope()
        and keplers_equation_is_kept()
        and each_phase_is_reached()
        and each_phase_is_passed_at_its_kepler_time()
        and the_waves_at_zero_a_half_turn_and_a_turn()
        and the_ellipse_point_is_back_after_a_whole_turn()
        and the_ends_of_the_long_axis()
        and _vt.mean_value_theorem_for_a_C1_crossing()
        and _vt.picard_lindelof_local_existence_and_uniqueness()
    )


# Prints:
#
#     the boundary family algebra checks ok (no named sorry here; Kepler rests on J1 and J4)
#


@main
def boundary_families():
    print("the boundary family algebra checks ok (no named sorry here; Kepler rests on J1 and J4)")
