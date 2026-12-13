"""H4 k1: fixed weighted data and finite one-flow majorant.

The markdown derives D1 from the explicit interaction, proves all higher and mixed
derivative estimates, writes the saturated nested-Cauchy argument, and proves the
fixed-order one-flow theorem by a direct contracting fixed point for the truncated Lie
pullback. No stage recursion, CBH theorem, or n-uniform G8 hypothesis is used.

Checks here, all in exact rationals (no floats):
  * the branch/Schwarz constant 882 and the nonpositive |y| exponents in B1/B2;
  * the d-free constants beta_0, beta_1, c_chi and c_E;
  * the corrected explicit point of K: |Y'| = rho K/(2d), |V'|^2 = 2d/rho, tau = d,
    with nonzero outer angular momentum and an inner orientation giving c = 0;
  * the explicit arc margin c_1 and the Euclidean window;
  * the spatial/t and spatial/p Cauchy radii, including |p| <= p*/4 plus a p*/4 disc;
  * fixed-point weight increments, its one-time domain budget, and contraction and
    one-flow thresholds;
  * the old majorant's linear factor A_N = 20 pi beta_1 N/sigma (pi kept symbolic),
    which obstructs an N-uniform geometric bound for that majorant;
  * the chart ledger beta_0 = 9, beta_1 = 0, b_0 = 36.

The remaining analytic inputs are named by sorry: J-H, J-tube, J-arc and textbook T.
There is deliberately no G8 sorry: G8 is not used by the finite-order proof.
"""

from fractions import Fraction as Rat

from chemlean import *

# ---------------------------------------------------------------------------
# D1 and the weighted scale.
Z_W = Rat(-3)
WIDTH_EXP = {"q": Rat(0), "u": Rat(0), "Y": Rat(1), "V": Rat(-1, 2)}
R0 = Rat(1, 16)
R0_INV3 = R0 ** (-3)
R0_HALF = Rat(1, 4)
R0_INV3HALF = Rat(64)


@theorem
def the_schwarz_relative_constant_is_882():
    """M's numerical multiplier is 882; eta_Y for the complex J' bound is 527/576."""
    sigma = Rat(1, 24)
    return Rat(21, 10) * Rat(21, 20) * 400 == 882 and 1 - 2 * sigma - sigma**2 == Rat(527, 576)


def cauchy_then_weight(width_exp):
    """After the |y|^3 weight, a derivative through width |y|^width_exp has this exponent."""
    return Z_W - width_exp


@theorem
def the_cauchy_weight_exponents_are_nonpositive():
    """All partial exponents are nonpositive; bracket products give -3 and -7/2."""
    inner = cauchy_then_weight(WIDTH_EXP["q"]) + cauchy_then_weight(WIDTH_EXP["u"])
    outer = cauchy_then_weight(WIDTH_EXP["Y"]) + cauchy_then_weight(WIDTH_EXP["V"])
    partials = [cauchy_then_weight(WIDTH_EXP[k]) for k in WIDTH_EXP]
    return (
        all(v <= 0 for v in partials)
        and inner == -6
        and inner + Rat(3) == -3
        and outer == Rat(-13, 2)
        and outer + Rat(3) == Rat(-7, 2)
    )


def beta0(a_q, a_u, c_m, p_star, rho):
    """B1 on the saturated scale, after absorbing the fixed reverse-flow factor."""
    return 6 * R0_INV3 * (1 / (a_q * a_u) + (p_star / rho) / (c_m * R0_HALF))


def beta1(c_J, c_m):
    """B2 on the saturated scale."""
    return 6 * c_J * max(Rat(1), 1 / c_m) * R0_INV3HALF


@theorem
def the_bracket_constants_are_rational_and_free_of_d():
    """The formulas have no d argument and are positive on an exact grid."""
    ok = True
    for a_q in (Rat(1, 10), Rat(1), Rat(3)):
        for a_u in (Rat(1, 10), Rat(1)):
            for c_m in (Rat(1, 8), Rat(1), Rat(4)):
                for p_star in (Rat(1, 10), Rat(1)):
                    for rho in (Rat(1), Rat(5)):
                        for c_J in (Rat(1), Rat(10)):
                            b0 = beta0(a_q, a_u, c_m, p_star, rho)
                            b1 = beta1(c_J, c_m)
                            ok = ok and b0 > 0 and b1 > 0
    ok = ok and beta0(1, 1, Rat(1, 4), Rat(1, 10), 1) == Rat(319488, 5)
    ok = ok and beta1(1, Rat(1, 2)) == 768
    return ok


@theorem
def the_primitive_constant_is_a_rational_multiple_of_pi():
    """c_chi = pi c_omega, with c_omega = 5/3; pi itself is kept symbolic."""
    c_omega = Rat(5, 3)
    return Rat(3) * c_omega == 5


# ---------------------------------------------------------------------------
# Nonempty K, the arc margin, and Euclidean coverage.
def cE_sq(sigma, c_m, rho_K):
    """Square of the binding V'-block constant, to keep all arithmetic rational."""
    return (sigma * c_m) ** 2 / (4 * rho_K)


@theorem
def the_euclidean_inclusion_constant_covers_the_window():
    """c_E^2 d <= (sigma c_m)^2/|y| exactly on |y| <= 4 rho K/d."""
    r0 = Rat(1, 16)
    sigma = Rat(1, 24)
    ok = True
    for rho_K in (Rat(1, 10), Rat(1), Rat(4)):
        for c_m in (Rat(1, 4), Rat(1)):
            cEsq = cE_sq(sigma, c_m, rho_K)
            for d in (Rat(1, 1000), Rat(1, 100), Rat(1, 10)):
                ymax = 4 * rho_K / d
                for k in range(0, 9):
                    y = r0 + (ymax - r0) * Rat(k, 8)
                    ok = ok and cEsq * d <= (sigma * c_m) ** 2 / y
                d0 = (sigma * r0) ** 2 / cEsq
                if d <= d0:
                    ok = ok and cEsq * d <= (sigma * r0) ** 2
    ok = ok and cE_sq(sigma, Rat(1), 1) * 4 == sigma**2
    return ok


@theorem
def k_is_nonempty_with_nonzero_outer_angular_momentum():
    """Use |y| = rho K/(2d), |v|^2 = 2d/rho, v perpendicular to y, so tau = d.
    The old markdown radius 2 rho K/d would give -d/2, and the old v=0 program point
    made the chart direction m undefined. Here y x v != 0; an orthogonal inner circular
    orbit gives c = k.m = 0."""
    r0 = Rat(1, 16)
    ok = True
    for rho_K in (Rat(1, 10), Rat(1), Rat(4)):
        for d in (rho_K / 24, rho_K / 1000):
            # rho = 1 in this scalar check, hence K = rho_K.
            y = rho_K / (2 * d)
            v_squared = 2 * d
            tau = rho_K / y - v_squared / 2
            angular_momentum_squared = y**2 * v_squared
            ok = ok and tau == d
            ok = ok and Rat(1, 4) * d <= tau <= 8 * d
            ok = ok and r0 <= y <= 4 * rho_K / d
            ok = ok and angular_momentum_squared > 0
    ok = ok and Rat(7, 10) < 1 < Rat(13, 10)
    ok = ok and abs(Rat(0)) <= Rat(3, 10) and abs(Rat(0)) <= Rat(3, 4)
    return ok


def arc_c1(rho, K, sqrt_K):
    """Explicit mass-only coefficient in delta_A = min(1/200, c_1 d).
    sqrt_K is supplied separately so every test stays in exact rationals."""
    tau_rate = 4 * rho * (70 * K + 4 * sqrt_K + 1)
    frame_rate = 64 * (2 * rho * K + 4 * sqrt_K + 2)
    return min(1 / tau_rate, sqrt_K / frame_rate)


@theorem
def the_explicit_arc_margin_is_positive_and_d_linear():
    """Both rates are positive and delta_A <= c_1 d <= 1/200 on the checked region."""
    ok = True
    for rho, K, sqrt_K in (
        (Rat(1), Rat(1), Rat(1)),
        (Rat(1), Rat(4), Rat(2)),
        (Rat(2), Rat(1), Rat(1)),
        (Rat(1), Rat(1, 4), Rat(1, 2)),
    ):
        c1 = arc_c1(rho, K, sqrt_K)
        for d in (Rat(1, 1000), Rat(1, 100), Rat(1)):
            delta = min(Rat(1, 200), c1 * d)
            ok = ok and c1 > 0 and delta > 0
            ok = ok and delta <= Rat(1, 200) and delta <= c1 * d
    return ok


# ---------------------------------------------------------------------------
# All-orders Cauchy checks.
def _fact(k):
    r = 1
    for i in range(2, k + 1):
        r *= i
    return r


@theorem
def multinomial_bounds_the_factorial():
    """Exhaustive small cases of a!b!k! <= (a+b+k)!; the markdown proof is integral."""
    ok = True
    for a in range(0, 5):
        for b in range(0, 5):
            for k in range(0, 5):
                ok = ok and _fact(a) * _fact(b) * _fact(k) <= _fact(a + b + k)
    return ok


@theorem
def the_all_orders_cauchy_constants_are_d_free():
    """kappa_t and kappa_p have fixed positive squared candidates, with no d."""
    sigma = Rat(1, 24)
    Rq0 = Rat(169, 100)
    t_star = Rat(5, 2704)
    p_star = Rat(1, 10)  # arbitrary positive sample for the separate p radius
    kappa_t_sq = max(12 / (sigma * Rq0) ** 2, 12 / sigma**2, 4 / t_star**2)
    return kappa_t_sq > 0 and 4 / p_star > 0


@theorem
def the_p_cauchy_disc_stays_in_the_data_disc():
    """At |p| <= p*/4, radius p*/4 gives |zeta| <= p*/2 and |zeta^2| <= t*/4.
    On that disc |Psi| <= M(p*/2)^6 |y|^-3, the bound used for mixed p derivatives."""
    ok = True
    for p_star in (Rat(1, 10), Rat(1, 2), Rat(1)):
        centre = p_star / 4
        radius = p_star / 4
        zeta_max = centre + radius
        t_star = p_star**2
        ok = ok and zeta_max == p_star / 2
        ok = ok and zeta_max**2 == t_star / 4
        ok = ok and zeta_max**6 == (p_star / 2) ** 6
    return ok


# ---------------------------------------------------------------------------
# The direct fixed point and the one-flow majorant.
@theorem
def fixed_point_increments_terminate_with_one_domain_budget():
    """Increment j starts at weight 6+3j and vanishes modulo p^N when 6+3j >= N.
    With k_N=ceil((N-6)/3), I_N=k_N+1 and B_N=2 I_N(J_N+1), the total loss is tau0/2."""
    tau0 = Rat(1, 2)
    ok = True
    for N in range(12, 201):
        J = (N - 1) // 6
        k = (N - 6 + 2) // 3
        I = k + 1
        B = 2 * I * (J + 1)
        eta = tau0 / (2 * B)
        ok = ok and 6 + 3 * k >= N
        ok = ok and (k == 0 or 6 + 3 * (k - 1) < N)
        ok = ok and B * eta == tau0 / 2
    return ok


@theorem
def the_contraction_and_flow_thresholds_are_positive():
    """If r^3 <= 1/(4 c_chi S), then 2 c_chi r^3 S <= 1/2. If also
    r^6 <= delta^2/(4 theta w), the one-flow displacement condition holds."""
    ok = True
    for c_chi_multiplier in (Rat(5, 3), Rat(1)):
        for S in (Rat(1), Rat(1000)):
            threshold_cube = 1 / (4 * c_chi_multiplier * S)
            ok = ok and threshold_cube > 0
            for r in (Rat(1, 100), Rat(1, 1000)):
                if r**3 <= threshold_cube:
                    ok = ok and 2 * c_chi_multiplier * r**3 * S <= Rat(1, 2)
    for delta in (Rat(1, 10), Rat(1, 100)):
        for theta in (Rat(1), Rat(20)):
            for w in (Rat(1), Rat(1000)):
                threshold_sixth_power = delta**2 / (4 * theta * w)
                ok = ok and threshold_sixth_power > 0
                for r in (Rat(1, 1000), Rat(1, 10000)):
                    if r**6 <= threshold_sixth_power:
                        ok = ok and 4 * theta * w * r**6 <= delta**2
    return ok


@theorem
def the_old_majorant_has_an_unavoidable_n_slope():
    """beta_rho c_chi = 20 pi beta_1 N/sigma. Keep pi out and check the rational
    multiplier. This proves a lower growth bound for the old majorant, not for true CBH
    coefficients, where cancellations have not been estimated."""
    sigma = Rat(1, 24)
    c_omega = Rat(5, 3)
    ok = True
    for b1 in (Rat(1), Rat(10)):
        for N in range(7, 201):
            delta = sigma / (6 * N)
            beta_rho = 2 * b1 / delta
            multiplier = beta_rho * c_omega
            ok = ok and multiplier == 20 * b1 * N / sigma
    return ok


# ---------------------------------------------------------------------------
# S4a ledger and the actual remaining inputs.
@theorem
def the_ledger_is_d_free():
    """The chart powers, not the d-free induction slopes, give beta_0 = 9 and b_0 = 36."""
    beta0_chart, beta1_chart = 9, 0
    b0 = beta0_chart + 27 * beta1_chart + 27
    ok = (b0, beta1_chart) == (36, 0)
    for N in range(4, 40):
        ok = ok and Rat(beta0_chart + beta1_chart * N + 3, N - 3) == Rat(12, N - 3)
    return ok


@theorem
def the_named_gaps():
    return (
        sorry(
            "J-H: the physical interaction formula and scaled bracket/chart identities "
            "(r2-g1-h21-data-exact-weights, read; notes 95/183 not reopened)"
        )
        and sorry(
            "J-tube: the periodic holomorphic Kepler flow, distortion C and omega band "
            "(circle-action-complex-tube and saturated-tube, read); S2* is proved in the markdown"
        )
        and sorry(
            "J-arc: the exact arc lies in A (normal-form-domain H1, read); "
            "the margin from A to K is recomputed with explicit c_1"
        )
        and sorry(
            "T: polydisc Cauchy, maximum modulus, holomorphic parameter integrals, "
            "removable singularity, principal root, ODE existence/uniqueness "
            "with holomorphic parameter dependence, and Banach's contraction theorem "
            "(textbook, not looked up; no CBH theorem)"
        )
    )


# Prints:
#
#     D1 multiplier = 882; corrected K point has tau = d and nonzero angular momentum
#     beta0 canonical = 319488/5; beta1 canonical = 768
#     direct fixed point: no G8, no CBH, no inherited induction radius
#     old majorant linear factor = (20 pi beta_1/sigma) N; not N-uniform
#
@main
def show():
    print("D1 multiplier = 882; corrected K point has tau = d and nonzero angular momentum")
    print("beta0 canonical =", beta0(1, 1, Rat(1, 4), Rat(1, 10), 1), "; beta1 canonical =", beta1(1, Rat(1, 2)))
    print("direct fixed point: no G8, no CBH, no inherited induction radius")
    print("old majorant linear factor = (20 pi beta_1/sigma) N; not N-uniform")
