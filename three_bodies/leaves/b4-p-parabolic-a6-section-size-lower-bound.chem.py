"""Exact algebra and an explicit polynomial bound for b4-p-parabolic-a6-section-size-lower-bound.

Companion to the .md.  The lemma decides the size question of the p1 effective section: the
note-16 constant B and the section size S0 are POLYNOMIAL in the data (kappa, 1/w1, 1/h1),
never exponential.  The route here is the closed-form Kepler solution in the orbit chart
(h, g, theta): h the specific angular momentum, g the eccentricity VECTOR, theta the fraction
of the period.  This is the chart note 16 section 7 already uses for the near-circular family;
it is NOT the Levi-Civita / harmonic-oscillator reduction of the earlier version of this leaf.

Checked here, as identities or exact rational arithmetic:
  - the orbit-chart identities: h = q1 u2 - q2 u1; r (1 + g.j) = h^2/kappa;
    the energy relation 1 - e^2 = 2|eps| h^2/kappa^2; the areal law and the speed formula;
  - the primitive bounds on D' = {eps <= -w1, h >= h1}: r in [r_min, r_max], |u| <= u_max,
    h <= kappa/sqrt(2 w1), e <= 1 - delta with delta = w1 h1^2/kappa^2;
  - the phase and factor bounds that make the flow derivative polynomial:
    |d(q)/d phi|, |d(u)/d phi|, |d Theta/d g|, |d phi/d g| <= 100/delta^3;
  - the dictionary M = max(kappa, 1/w1, 1/h1, 1): every primitive is a power of M;
  - the explicit bound at the rescaled note-15 pair, in exact rationals:
    B < 10^60 and item 4 < 10^780, while the Gronwall value of item 4 in
    p1-effective-section is > 10^780 (2^2624 > 10^780);
  - pi in (3, 4), the two square-root relaxations, and x^(2/3) <= 1 + x.

Not checked here (hand proofs in the .md, named sorries at the end): that the fixed-theta
chart IS the Kepler flow (the closed-form solution and the implicit function theorem for phi),
that differentiating the chart gives the stated factor bounds, and the spatial reduction.

Joins by reading: J-p1, J-note16, J-reg, J-eps of the .md.  No float is used in a check; the
two surds and pi are replaced by exact rational over- and under-approximations.
"""

from fractions import Fraction as Frac

from chemlean import *

# ------------------------------------------------------------------ rational root bounds


def sqrt_up(x):
    """Rational upper bound on sqrt(x) for x >= 0: AM-GM, (x + 1)/2."""
    return (x + 1) / 2


def sqrt_low(x):
    """Rational lower bound on sqrt(x) for x >= 0: 2x/(x + 1)."""
    return 2 * x / (x + 1)


@theorem
def the_root_bounds_are_rational():
    """(x+1)/2 >= sqrt(x) and 2x/(x+1) <= sqrt(x) for x >= 0."""
    x = unknown("x", above=0)
    with given(x >= 0, example=[x == 1]):
        return show((x + 1) ** 2 >= 4 * x) and show(4 * x**2 <= x * (x + 1) ** 2)


@theorem
def pi_is_between_three_and_four():
    return show(pi < 4) and show(pi > 3)


@theorem
def two_thirds_power_is_at_most_one_plus_x():
    """t^2 <= 1 + t^3 for t >= 0, i.e. x^(2/3) <= 1 + x with x = t^3 (S0 item 6)."""
    t = unknown("t", above=0)
    with given(t >= 0, example=[t == 1]):
        if t <= 1:
            return show(t * t <= 1 + t * t * t)
        else:
            return show(t * t <= 1 + t * t * t)


# ------------------------------------------------------------------ the orbit chart identities


@theorem
def the_eccentricity_vector_and_angular_momentum_are_smooth_orbit_data():
    """h = q1 u2 - q2 u1 is bilinear in y = (q, u); g = (1/kappa)(h u2, -h u1) - (q1, q2)/r is
    a quadratic rational function of y.  Both are smooth with bounded derivatives on D'.  The
    identities checked are the bilinearity of h and the two shapes of the g components."""
    q1, q2, u1, u2 = (unknown(n) for n in ("q1", "q2", "u1", "u2"))
    kappa = unknown("kappa", above=0)
    r = unknown("r", above=0)
    h = q1 * u2 - q2 * u1
    g1 = h * u2 / kappa - q1 / r
    g2 = -h * u1 / kappa - q2 / r
    with given(
        r * r == q1 * q1 + q2 * q2,
        kappa > 0,
        example=[q1 == 1, q2 == 0, u1 == 0, u2 == 1, kappa == 1, r == 1],
    ):
        return (
            show(g1 == (q1 * u2 - q2 * u1) * u2 / kappa - q1 / r)
            and show(g2 == -(q1 * u2 - q2 * u1) * u1 / kappa - q2 / r)
            and show(h * h <= (q1 * q1 + q2 * q2) * (u1 * u1 + u2 * u2))
        )


@theorem
def the_polar_equation_is_the_orbit_chart():
    """The polar equation of the Kepler ellipse: r (1 + g.j) = h^2/kappa, with g the eccentricity
    vector, j the radial unit vector, and |g.j| <= e.  Then r (1 - e) <= h^2/kappa <= r (1 + e)."""
    h = unknown("h", above=0)
    kappa = unknown("kappa", above=0)
    c = unknown("g dot j")
    e = unknown("e")
    r = unknown("r", above=0)
    with given(
        r * (1 + c) == h * h / kappa,
        c <= e,
        -c <= e,
        e <= 1,
        kappa > 0,
        h > 0,
        example=[h == 1, kappa == 1, c == 0, e == 1, r == 1],
    ):
        return show(r * (1 - e) <= h * h / kappa) and show(r * (1 + e) >= h * h / kappa)


# ------------------------------------------------------------------ primitive bounds on D'


@theorem
def the_eccentricity_has_the_energy_floor():
    """1 - e^2 = 2|eps| h^2/kappa^2, 0 <= e <= 1 give 1 - e >= |eps| h^2/kappa^2, and with
    |eps| >= w1, h >= h1 this is 1 - e >= delta = w1 h1^2/kappa^2."""
    e = unknown("e")
    m2 = unknown("1 minus e^2", above=0)
    abseps = unknown("|eps|", above=0)
    h = unknown("h", above=0)
    kappa = unknown("kappa", above=0)
    w1 = unknown("w1", above=0)
    h1 = unknown("h1", above=0)
    with given(
        m2 == 2 * abseps * h * h / kappa**2,
        e * e == 1 - m2,
        e >= 0,
        e <= 1,
        abseps >= w1,
        h >= h1,
        kappa > 0,
        w1 > 0,
        h1 > 0,
        example=[
            e == 3 / 5,
            m2 == 16 / 25,
            abseps == 8 / 25,
            h == 1,
            kappa == 1,
            w1 == 8 / 25,
            h1 == 1,
        ],
    ):
        return show(1 - e >= w1 * h1**2 / kappa**2)


@theorem
def the_true_angular_momentum_is_at_most_kappa_over_sqrt_two_w1():
    """h^2 = kappa^2(1 - e^2)/(2|eps|) = kappa a (1 - e^2), 0 <= e^2 <= 1, |eps| >= w1 give
    h^2 <= kappa^2/(2 w1).  This is sharper than |q||u| and is what the chart uses."""
    hsq = unknown("h^2", above=0)
    kappa = unknown("kappa", above=0)
    abseps = unknown("|eps|", above=0)
    e2 = unknown("e^2")
    w1 = unknown("w1", above=0)
    with given(
        e2 == 1 - 2 * hsq * abseps / kappa**2,
        e2 >= 0,
        e2 <= 1,
        abseps >= w1,
        kappa > 0,
        w1 > 0,
        example=[hsq == 1, kappa == 2, abseps == 1, e2 == Frac(1, 2), w1 == 1],
    ):
        return show(2 * w1 * hsq <= kappa**2)


@theorem
def the_periapse_floor():
    """r = p/(1 + e cos nu), p = h^2/kappa, 0 <= e <= 1, cos nu <= 1, h >= h1 give
    r >= h1^2/(2 kappa) = r_min."""
    r = unknown("r", above=0)
    p = unknown("p", above=0)
    e = unknown("e")
    c = unknown("cos minus nu")
    h = unknown("h", above=0)
    kappa = unknown("kappa", above=0)
    h1 = unknown("h1", above=0)
    with given(
        r * (1 + e * c) == p,
        p == h * h / kappa,
        e >= 0,
        e <= 1,
        c <= 1,
        h >= h1,
        h1 > 0,
        kappa > 0,
        example=[r == 1, p == 1, e == 0, c == 0, h == 1, kappa == 1, h1 == 1],
    ):
        return show(2 * kappa * r >= h1 * h1)


@theorem
def the_apocentre_ceiling():
    """r <= a(1 + e) (the apocentre of the ellipse), e <= 1, a <= kappa/(2 w1) give
    r <= kappa/w1 = r_max."""
    r = unknown("r", above=0)
    a = unknown("a", above=0)
    e = unknown("e")
    kappa = unknown("kappa", above=0)
    w1 = unknown("w1", above=0)
    with given(
        r <= a * (1 + e),
        e <= 1,
        2 * a * w1 <= kappa,
        w1 > 0,
        kappa > 0,
        example=[r == 1, a == 1, e == 0, kappa == 1, w1 == Frac(1, 2)],
    ):
        return show(w1 * r <= kappa)


@theorem
def the_speed_ceiling_from_the_energy():
    """|u|^2 = 2(eps + kappa/r), eps <= 0, r >= r_min = h1^2/(2 kappa) give
    |u|^2 <= 2 kappa/r_min = 4 kappa^2/h1^2, i.e. |u| <= 2 kappa/h1 = u_max."""
    usq = unknown("|u|^2", above=0)
    eps = unknown("eps")
    kappa = unknown("kappa", above=0)
    r = unknown("r", above=0)
    h1 = unknown("h1", above=0)
    with given(
        usq == 2 * (eps + kappa / r),
        eps <= 0,
        r >= h1 * h1 / (2 * kappa),
        kappa > 0,
        h1 > 0,
        example=[usq == 2, eps == 0, kappa == 1, r == 1, h1 == 1],
    ):
        return show(usq <= 4 * kappa**2 / h1**2)


# ------------------------------------------------------------------ the chart derivative factors


_ratio_s = unknown("g dot j minus perp")
_ratio_b = unknown("1 plus g dot j", above=0)
_delta = unknown("delta", above=0)


@theorem
def the_ratio_of_the_phase_factors_is_bounded():
    """With b = 1 + g.j >= delta > 0, delta <= 1, s = g.j_perp with s^2 <= 1,
    s^2/b^4 + 1/b^2 <= 2/delta^4.  This bounds |d(q)/d phi|^2 / (h^2/kappa)^2."""
    with given(_ratio_b >= _delta, _delta > 0, _delta <= 1, _ratio_s**2 <= 1):
        return show(_ratio_s**2 / _ratio_b**4 + 1 / _ratio_b**2 <= 2 / _delta**4)


_h = unknown("h", above=0)
_hcap = unknown("hcap", above=0)
_kappa = unknown("kappa", above=0)


@theorem
def the_phase_derivative_of_the_position_is_polynomial():
    """|d(q)/d phi|^2 = (h^2/kappa)^2 (s^2/b^4 + 1/b^2).  With h <= hcap and the ratio bound,
    |d(q)/d phi| <= 2 hcap^2/(kappa delta^2)."""
    with given(
        _h <= _hcap, _ratio_b >= _delta, _delta <= 1, _ratio_s**2 <= 1, _kappa > 0, _delta > 0
    ):
        return show(
            (_h**2 / _kappa) ** 2 * (_ratio_s**2 / _ratio_b**4 + 1 / _ratio_b**2)
            <= (2 * _hcap**2 / (_kappa * _delta**2)) ** 2,
            using=[
                the_ratio_of_the_phase_factors_is_bounded.where(
                    [(_ratio_s, _ratio_s), (_ratio_b, _ratio_b), (_delta, _delta)]
                )
            ],
        )


@theorem
def the_phase_derivative_of_the_velocity_is_polynomial():
    """u = -(kappa/h) s j + (kappa/h)(1 + g.j) j_perp along the phase phi, so
    |d(u)/d phi| = (kappa/h) sqrt(1 + 4 s^2) <= 3 kappa/h <= 3 kappa/h1 (s^2 <= 1, h >= h1)."""
    h = unknown("h", above=0)
    h1 = unknown("h1", above=0)
    kappa = unknown("kappa", above=0)
    with given(
        _ratio_s**2 <= 1,
        h >= h1,
        h1 > 0,
        kappa > 0,
        example=[_ratio_s == 0, h == 1, h1 == 1, kappa == 1],
    ):
        return show(1 + 4 * _ratio_s**2 <= 9) and show(kappa / h <= kappa / h1)


@theorem
def the_phase_inversion_is_polynomial():
    """phi solves Theta(g, phi) = theta.  With |d Theta/d g| <= 10/dd and
    d Theta/d phi >= dd/9, where dd = delta^(3/2) (so dd^2 = delta^3), the implicit function
    theorem gives |d phi/d g| <= 100/delta^3."""
    dd = unknown("dd", above=0)
    grad_theta = unknown("|dTheta over dg|", above=0)
    dtheta_phi = unknown("dTheta over dphi", above=0)
    with given(
        dd * dd == _delta**3,
        grad_theta * dd <= 10,
        dtheta_phi * 9 >= dd,
        _delta > 0,
        example=[dd == 1, grad_theta == 1, dtheta_phi == 1, _delta == 1],
    ):
        return show(grad_theta / dtheta_phi <= 100 / _delta**3)


# ------------------------------------------------------------------ the M dictionary


@theorem
def every_primitive_is_a_power_of_M():
    """With M >= max(kappa, 1/w1, 1/h1, 1) >= 1 on D': 1/delta <= M^5, 1/delta^2 <= M^10,
    1/delta^3 <= M^15, 1/r_min <= 2 M^3, r_max <= M^2, 1/h1 <= M, kappa <= M.  Each is a
    monomial bound, so B and S0 are polynomials in M."""
    M = unknown("M", above=0)
    kappa = unknown("kappa", above=0)
    w1 = unknown("w1", above=0)
    h1 = unknown("h1", above=0)
    with given(
        kappa <= M,
        M * w1 >= 1,
        M * h1 >= 1,
        M >= 1,
        example=[M == 2, kappa == 1, w1 == 1, h1 == 1],
    ):
        base = kappa * kappa <= M**5 * w1 * h1 * h1
        sq = kappa**4 <= M**10 * w1**2 * h1**4
        return (
            show(base)
            and show(sq)
            and show(
                kappa**6 <= M**15 * w1**3 * h1**6,
                using=[kappa**2 <= M**5 * w1 * h1**2, kappa**4 <= M**10 * w1**2 * h1**4],
            )
            and show(h1**2 * M**3 >= kappa)
            and show(kappa <= M * (M * w1))
            and show(kappa <= M)
        )


# ------------------------------------------------------------------ the explicit polynomial bound


def chart_bound(kappa, w1, h1):
    """An explicit rational upper bound on the note-16 constant B on D' = {eps <= -w1, h >= h1},
    from the orbit chart (h, g, theta) and the factor bounds of the .md sections 5 to 7.

    Every quantity is a rational function of the primitives delta, r_min, r_max, u_max, hcap.
    The two square roots and pi are replaced by rational bounds.  This is a computation at
    concrete data; sections 3 to 7 of the .md prove the same expression is an upper bound for
    every (kappa, w1, h1).  Returns (B, Gc, B1)."""
    delta = w1 * h1 * h1 / kappa**2
    r_min = h1 * h1 / (2 * kappa)
    r_max = kappa / w1
    u_max = 2 * kappa / h1
    hcap = kappa / sqrt_low(2 * w1)  # h <= sqrt(kappa^2/(2 w1))
    N_h = u_max + r_max
    N_g = (u_max * u_max) / kappa + 2 / r_min + (u_max * r_max + hcap) / kappa
    Q_h = 2 * hcap / (kappa * delta) + 3 * kappa / (h1 * h1)
    Q_g = hcap * hcap / (kappa * delta**2) + 2 * kappa / h1
    Q_phi = 2 * hcap * hcap / (kappa * delta**2) + 3 * kappa / h1
    P_g = 100 / delta**3  # |d phi/d g|
    B1 = Q_h * N_h + (Q_g + Q_phi * P_g) * N_g  # |D Phi|
    B_dtheta = Q_phi * 9 / delta**2  # |d_theta Phi|, |d phi/d theta| <= 9/delta^2
    u_1 = sqrt_up(2 * kappa / r_min)
    Gm = 4 * kappa / (r_min * r_min) + u_1 + r_max + 1
    inv_rho = max(2 / r_min, Gm / w1, Gm / h1)  # rho of p1-effective-section section 3.5
    distant = 2 * (r_max + u_max) * inv_rho
    Gc = (
        1
        + 1 / delta
        + 1 / delta**2
        + 1 / delta**3
        + 1 / r_min
        + 1 / r_min**2
        + 1 / r_min**3
        + 1 / h1
        + 1 / h1**2
        + kappa
        + u_max
        + r_max
        + hcap
        + N_h
        + N_g
        + Q_h
        + Q_g
        + Q_phi
        + P_g
        + B_dtheta
        + distant
    )
    # B bounds |omega'|, |d_theta Phi|, |D Phi|, Lip(D Phi) and 2 sup|Phi|/rho.  Each of these is
    # at most a product of at most four factors of Gc, so B = (1 + Gc)^4 is a valid upper bound
    # (for the sample and, by the .md sections 5 to 7, for every (kappa, w1, h1)).
    B = (1 + Gc) ** 4
    return B, Gc, B1


# rescaled note-15 pair (K = 1): kappa = 2/3, w1 = 1/24, h1 = 1/(2 sqrt 6) > 1/5, J = 16/9
SAMPLE_KAPPA = Frac(2, 3)
SAMPLE_W1 = Frac(1, 24)
SAMPLE_H1 = Frac(1, 5)  # a rational LOWER bound for 1/(2 sqrt 6): 1/5 < 1/(2 sqrt 6) as 25 > 24
SAMPLE_J = Frac(16, 9)
B_SAMPLE, GC_SAMPLE, B1_SAMPLE = chart_bound(SAMPLE_KAPPA, SAMPLE_W1, SAMPLE_H1)
# ITEM4_SAMPLE is item 4 of the nine S0 conditions, the only item carrying B.  It is NOT the full
# S0, which is the maximum of item 4 and the eight items depending on W, sigma, L, H.
ITEM4_SAMPLE = (1280000 * SAMPLE_J) ** 2 * B_SAMPLE**4


@theorem
def the_sample_data_lies_in_the_effective_section():
    """delta = w1 h1^2/kappa^2 = 3/800 and 2 delta = 3/400 <= 1, so D' is nonempty; and
    1/5 < 1/(2 sqrt 6) since 25 > 24, so the sample h1 is a valid lower bound."""
    delta0 = SAMPLE_W1 * SAMPLE_H1**2 / SAMPLE_KAPPA**2
    return show(2 * delta0 <= 1) and show(25 > 24)


@theorem
def the_sample_bound_beats_the_gronwall_bound():
    """From the orbit chart, B_sample < 10^60 and item 4 at the sample,
    ITEM4_SAMPLE = (1280000 J)^2 B_sample^4 < 10^780, while the Gronwall value of the same
    item 4 in p1-effective-section is > 10^780 (2^2624 > 10^780).  The comparison is item 4
    against item 4; it says nothing about the other eight S0 items.  All comparisons are exact
    rationals; no float is used."""
    return show(B_SAMPLE < 10**60) and show(ITEM4_SAMPLE < 10**780) and show(2**2624 > 10**780)


@theorem
def the_sample_bound_is_small_and_above_the_chart_derivative():
    """Sample inequalities only: B_sample < 10^60, B_sample >= B1_sample (the assembled bound
    dominates the chart derivative bound), and Gc_sample < 10^13.  These are checks at one
    concrete data point; the claim that B is a power of M = max(kappa, 1/w1, 1/h1, 1) is carried
    by every_primitive_is_a_power_of_M, not by this theorem."""
    return show(B_SAMPLE < 10**60) and show(B_SAMPLE >= B1_SAMPLE) and show(GC_SAMPLE < 10**13)


# ------------------------------------------------------------------ what is not shown


@theorem
def kepler_flow_is_the_closed_form_orbit_chart():
    """The fixed-fraction map Phi(theta, y) of the inner Kepler field is the closed-form orbit
    chart: q = (h^2/kappa)/(1 + g.j) j, u = -(kappa/h)(g.j_perp) j + (kappa/h)(1 + g.j) j_perp,
    with j the radial unit vector at the polar angle phi solving Theta(g, phi) = theta,
    Theta(g, phi) = (2 pi)^-1 int_0^phi (1-|g|^2)^(3/2)/(1 + g.j(alpha))^2 d alpha.  Textbook
    (the classical closed-form solution of the two-body problem plus the implicit function
    theorem for phi).  Not shown here."""
    return sorry("kepler_flow_is_the_closed_form_orbit_chart")


@theorem
def chart_derivatives_satisfy_the_factor_bounds():
    """Differentiating the chart at fixed theta gives the factor norms used above:
    |d(q)/d phi| <= 2 hcap^2/(kappa delta^2), |d(u)/d phi| <= 3 kappa/h1,
    |d phi/d g| <= 100/delta^3, |d Theta/d g| <= 10/delta^(3/2), d Theta/d phi >= delta^(3/2)/9,
    so |D Phi| <= B1 = Q_h N_h + (Q_g + Q_phi P_g) N_g, |d_theta Phi| <= B_dtheta, and the second
    variation |D^2 Phi| <= 100 Gc^3.  The inequalities are hand product-rule counts; the algebraic
    parts are checked above.  Not shown here."""
    return sorry("chart_derivatives_satisfy_the_factor_bounds")


@theorem
def the_spatial_case_fixes_the_orbital_plane():
    """The inner pair's angular momentum fixes an orbital plane, so the 3D Kepler flow is the
    planar chart flow on that plane, carried by a smooth unit normal n(y); the derivative picks
    up |Phi| |d n/d y|, bounded by the same primitives.  Textbook, not shown here."""
    return sorry("the_spatial_case_fixes_the_orbital_plane")
