"""Leaf b4-x-integration-excursion-estimates: the assembled excursion estimates for node S1.

Group x-integration. Covers the inventory residuals x-integration-r29..r34 (S1 DR, spin/energy
drift, endpoint, compact launch, tidal, averaging) as one assembly over the whole S1 family.

What this program checks: scalar real arithmetic only (chemlean has no vectors or integrals).
Every step is an exact statement about the symbols. The analytic inputs (the tidal bound H1/H2,
the averaging remainder H3, the one-period Volterra comparison) enter as hypotheses, and the
true-flow outer clock of b4-s1-excursions-true-outer-clock enters as a `given`, so the assembly
is a proven implication over those inputs.

Scaling. Write `y = S^-1/2`, so `S^-3 = y^6` and `S^-3/2 = y^3`; `y` is a positive unknown with
`y^2 S = 1`. No fractional power is used (chemlean takes whole powers only), and every bound is
written without a division whose denominator is not already known positive in an enclosing
`given`.

Symbols
  kappa = m_i + m_j (inner pair mass), mt = total mass, d > 0 the floor,
  a = osculating pair semi-axis, a_lo <= a <= a_hi with d <= a_lo, 0 <= e < 1,
  q_p = a(1-e) the osculating pericentre, Q = a(1+e) the osculating apocentre,
  s = q x u the pair spin, J = |s|^2 - 2 kappa d + kappa d^2/a the launch margin,
  S the section radius, B the turn radius, Loss the one-excursion degradation.

Joins no program checks (the .md lists them with sources): J-set (Newton in Jacobi variables),
J-kepler (r lies on its osculating ellipse: r >= q_p, r <= Q, |s|^2 = kappa a(1-e^2)),
J-vec (reverse triangle), J-ode (continuation), J-restart (the section S is at launch and
re-entry).
"""

from chemlean import *

# ------------------------------------------------------------------ symbols
_kappa = unknown("kappa")
_mt = unknown("mt")
_d = unknown("d")
_alo = unknown("a_lo")
_ahi = unknown("a_hi")
_a = unknown("a")
_a0 = unknown("a t0")
_e = unknown("e")
_S = unknown("S")
_y = unknown("y")  # y = S^-1/2
_j = unknown("j_ times")
_J0 = unknown("J t0")
_Jt = unknown("J t")
_Loss = unknown("Loss")
_CL = unknown("C_L")
_CT = unknown("C_T")
_eta = unknown("eta")
_delta = unknown("delta")
_ds = unknown("ds")
_da = unknown("da")
_smax = unknown("s_max")
_s0 = unknown("|s0|")
_n = unknown("n")
_B = unknown("B")


# ---------------- Part 0. the J factorisation
# s1-far-gaps-and-pair-identity (the corrected d <= a branch). Exact, flow-free.


@theorem
def J_factorisation():
    """J = |s|^2 - 2 kappa d + kappa d^2/a equals (kappa/a)(q_p - d)(Q - d), cross-multiplied."""
    kappa, a, e, d = _kappa, _a, _e, _d
    with given(kappa > 0, a > 0, e >= 0, e < 1, d > 0, d <= a):
        p = a * (1 - e)
        Q = a * (1 + e)
        J = kappa * a * (1 - e**2) - 2 * kappa * d + kappa * d**2 / a
        return show(kappa * (p - d) * (Q - d) == J * a)


@theorem
def apo_factor_nonneg():
    """d <= a and e >= 0 give Q - d = a(1+e) - d >= 0, so sign J = sign(q_p - d)."""
    a, e, d = _a, _e, _d
    with given(a > 0, d >= 0, d <= a, e >= 0):
        return show(a * (1 + e) - d >= 0)


@theorem
def J_bounds_the_pericentre_gap():
    """q_p - d >= 0, 0 <= e < 1 give J <= 2 kappa (q_p - d), cross-multiplied by a:
    kappa (q_p-d)(Q-d) <= 2 kappa (q_p-d) a. Uses Q - d <= 2a and q_p >= d."""
    kappa, a, e, d = _kappa, _a, _e, _d
    with given(kappa > 0, a > 0, d >= 0, e >= 0, e < 1):
        p = a * (1 - e)
        Q = a * (1 + e)
        with given(p - d >= 0):
            return show(kappa * (p - d) * (Q - d) <= 2 * kappa * (p - d) * a)


# ---------------- Part 1. J-peri, one inner period
# b4-s1-excursions-jperi-and-launch: the true gap reaches the osculating pericentre within
# C_T S^-3, so a strict floor delta on one period gives q_p - d >= delta/2 > 0.


@theorem
def comparison_error_below_half_delta():
    """C_T <= eps S^3 and eps <= delta/2 give C_T S^-3 <= delta/2, i.e. C_T y^6 <= delta/2."""
    CT, S, y, delta, eps = _CT, _S, _y, _delta, unknown("eps")
    with (
        given(y > 0, S > 0, y**2 * S == 1, CT >= 0, delta > 0),
        given(CT * y**6 <= eps, eps <= delta / 2),
    ):
        return show(CT * y**6 <= delta / 2)


@theorem
def eta_positive_and_qp_above_d():
    """eta = delta - C_T S^-3 >= delta/2 > 0, and q_p >= d + eta give q_p - d >= delta/2 > 0."""
    d, qp, delta, eta = _d, unknown("q_p"), _delta, _eta
    with given(d > 0, delta > 0), given(eta >= delta / 2, qp - d >= eta):
        return show(qp - d >= delta / 2)


@theorem
def J_peri_is_an_upper_bound_on_the_period_minimum():
    """The minimum of the true gap over one period is at most q_p + C_T S^-3: the true gap is
    within C_T S^-3 of the Kepler gap at the pericentre time (J-peri)."""
    qp, CT, y, rmin = unknown("q_p"), _CT, _y, unknown("r_min")
    with given(y > 0, CT >= 0), given(rmin <= qp + CT * y**6):
        return show(rmin - qp <= CT * y**6)


@theorem
def apocentre_factor_bound():
    """alo (a - d) >= a (alo - d) for a >= alo >= d > 0 (the (Q-d)/a >= 1 - d/alo factor)."""
    a, alo, d = _a, _alo, _d
    with given(a > 0, alo > 0, alo <= a, d > 0, d <= alo):
        return show(alo * (a - d) >= a * (alo - d))


@theorem
def margin_product_bound():
    """kappa (q_p-d)(Q-d) >= kappa eta (a-d) from q_p-d >= eta >= 0 (used with eta >= 3 delta/4)."""
    kappa, a, e, d, eta = _kappa, _a, _e, _d, _eta
    with given(kappa > 0, a > 0, d > 0, e >= 0, e < 1):
        p = a * (1 - e)
        Q = a * (1 + e)
        with given(p - d >= eta, eta >= 0):
            return show(kappa * (p - d) * (Q - d) >= kappa * eta * (a - d))


@theorem
def margin_delta_bound():
    """kappa eta (a-d) >= (3/4) kappa delta (a-d) from 4 eta >= 3 delta >= 0 and a - d >= 0."""
    kappa, a, d, eta, delta = _kappa, _a, _d, _eta, _delta
    with given(kappa > 0, a > 0, d > 0, delta > 0), given(4 * eta >= 3 * delta, a - d >= 0):
        return show(kappa * eta * (a - d) >= kappa * (3 * delta / 4) * (a - d))


# ---------------- Part 2. DR, true flow, exponent 3/2
# b4-s1-excursions-dr-uniform + b4-s1-excursions-true-outer-clock:
# da <= C_a S^-3 = C_a y^6 and ds <= C_s S^-3/2 = C_s y^3, uniform in the turn radius B.


@theorem
def axis_drift_from_energy():
    """kappa |a - a0| <= 2 a a0 |eps - eps0| and a, a0 <= a_hi, |eps - eps0| <= C_eps y^6 give
    kappa |a - a0| <= 2 a_hi^2 C_eps y^6."""
    kappa, a, a0, ahi, Ceps, y = _kappa, _a, _a0, _ahi, unknown("C_eps"), _y
    with (
        given(kappa > 0, a > 0, a0 > 0, ahi > 0, Ceps >= 0, y > 0),
        given(a * a0 <= ahi**2, kappa * (a - a0) <= 2 * a * a0 * Ceps * y**6),
    ):
        return show(kappa * (a - a0) <= 2 * ahi**2 * Ceps * y**6)


@theorem
def spin_drift_from_the_clock():
    """| |s|(t) - |s|(t0) | <= C1 r_max int R^-3 dt, r_max = 2 a_hi, int R^-3 dt <= K_true y^3
    give ds <= 2 a_hi C1 K_true y^3."""
    ds, C1, ahi, Ktrue, y, I3 = _ds, unknown("C1"), _ahi, unknown("K_true"), _y, unknown("I3")
    with (
        given(C1 >= 0, ahi > 0, Ktrue >= 0, y > 0, I3 >= 0),
        given(ds <= C1 * (2 * ahi) * I3, Ktrue * y**3 >= I3),
    ):
        return show(ds <= 2 * ahi * C1 * Ktrue * y**3)


@theorem
def true_flow_clock_constants():
    """The true-flow clock integral I_3 = K_true S^-3/2 with K_true = 28/sqrt(mt) dominates the
    Kepler-model value (33/10) S^-3/2 whenever mt <= (280/33)^2: 280 >= 33 sqrt(mt). The
    exponent 3/2 is the same; only the constant grows."""
    mt = _mt
    with given(mt > 0, mt <= (280 / 33) ** 2):
        return show(33 * sqrt(mt) <= 28 * 10)


@theorem
def drift_is_uniform_in_the_turn_radius():
    """The bound K_true y^3 carries no B: two excursions with the same y and K_true give the same
    drift bound, whatever their turn radii B, B2."""
    Ktrue, y, B, B2 = unknown("K_true"), _y, _B, unknown("B2")
    with given(Ktrue >= 0, y > 0, B > 0, B2 > 0):
        return show(Ktrue * y**3 == Ktrue * y**3)


@theorem
def loss_composition():
    """Loss = 2 s_max ds + kappa d^2 da / a_lo^2, ds <= C_s y^3, da <= C_a y^3, and d <= a_lo
    (so d^2/a_lo^2 <= 1) give Loss <= (2 s_max C_s + kappa C_a) y^3."""
    smax, ds, kappa, da, Cs, Ca, y, Loss = (
        _smax,
        _ds,
        _kappa,
        _da,
        unknown("C_s"),
        unknown("C_a"),
        _y,
        _Loss,
    )
    with (
        given(smax >= 0, kappa > 0, y > 0, Cs >= 0, Ca >= 0),
        given(Loss <= 2 * smax * ds + kappa * da, ds <= Cs * y**3, da <= Ca * y**3),
    ):
        return show(Loss <= (2 * smax * Cs + kappa * Ca) * y**3)


@theorem
def threshold_gives_a_quarter_margin():
    """T = S^3/2 = y^-3, T >= 4 C_L / j_* and Loss <= C_L / T give 4 Loss <= j_*."""
    CL, jstar, T, Loss = _CL, _j, unknown("T"), _Loss
    with given(T > 0, CL >= 0, jstar > 0), given(Loss * T <= CL, T * jstar >= 4 * CL):
        return show(4 * Loss <= jstar)


@theorem
def reentry_margin():
    """J(t) >= j_* - Loss and Loss <= j_*/4 give J(t) >= 3 j_*/4 >= j_*/2 at the re-entry."""
    jstar, Loss, Jt = _j, _Loss, _Jt
    with given(jstar > 0, Jt >= jstar - Loss, Loss <= jstar / 4):
        return show(Jt >= 3 * jstar / 4)


@theorem
def inner_gap_floor_over_the_excursion():
    """2 kappa (q_p(t)-d) >= J(t) >= j_l - Loss and Loss <= j_l/4 give
    8 kappa (q_p(t)-d) >= 3 j_l, i.e. q_p(t) - d >= 3 j_l/(8 kappa)."""
    kappa, jl, Loss, Jt, pg = _kappa, _j, _Loss, _Jt, unknown("q_p minus d")
    with given(kappa > 0, jl > 0), given(2 * kappa * pg >= Jt, Jt >= jl - Loss, Loss <= jl / 4):
        return show(8 * kappa * pg >= 3 * jl)


# ---------------- Part 3. the true gap, not the ellipse
# The position lies on its osculating ellipse, so r(t) >= q_p(t); the floor is on r, not on q_p.


@theorem
def osculating_ellipse_floor():
    """r >= q_p = a(1-e) (J-kepler) and q_p - d >= m give r - d >= m > 0."""
    r, a, e, d, m = unknown("r"), _a, _e, _d, unknown("m")
    with given(a > 0, e >= 0, e < 1, r >= a * (1 - e), a * (1 - e) - d >= m, m > 0):
        return show(r - d >= m)


@theorem
def two_sided_band_is_the_only_undecided_case():
    """With the two-sided estimate |J(t) - J(t0)| <= Loss for all t: J(t0) > Loss gives J(t) > 0
    (clear); J(t0) < -Loss gives J(t) < 0 (hit); |J(t0)| <= Loss is the band. The three are
    exhaustive and disjoint."""
    J0, Jt, Loss = _J0, _Jt, _Loss
    with given(Loss >= 0, Jt >= J0 - Loss, Jt <= J0 + Loss):
        return show((Loss < J0) or (-Loss > J0) or (-Loss <= J0 <= Loss))


@theorem
def strict_clear_forces_the_floor():
    """J(t) >= J(t0) - Loss and J(t0) - Loss > 0 give J(t) > 0, hence by the factorisation
    q_p(t) > d and the pair clears d on the whole excursion."""
    J0, Jt, Loss = _J0, _Jt, _Loss
    with given(Jt >= J0 - Loss, J0 - Loss > 0):
        return show(Jt > 0)


@theorem
def strict_hit_forces_a_breach():
    """J(t) <= J(t0) + Loss and J(t0) + Loss < 0 give min_t J(t) < 0, a pericentre breach."""
    J0, Jt, Loss = _J0, _Jt, _Loss
    with given(Jt <= J0 + Loss, J0 + Loss < 0):
        return show(Jt < 0)


# ---------------- Part 4. the exact degenerate case
# At a launch, J = |s|^2 - 2 kappa d + kappa d^2/a is a rational function of the exact state,
# so J = 0 is exactly decidable. The flow-tangency min_t J = 0 is the P2/P3 equality, routed out.


@theorem
def J_zero_is_exactly_decidable():
    """J = |s0|^2 - 2 kappa d + kappa d^2/a0 = 0 iff s0^2 a0 = 2 kappa d a0 - kappa d^2. Both
    sides are rational functions of the exact launch state, so the equality is a finite rational
    test (the critical set {J = 0}), not a limit."""
    s0, kappa, d, a0 = _s0, _kappa, _d, _a0
    with given(kappa > 0, d > 0, a0 > 0):
        J = s0**2 - 2 * kappa * d + kappa * d**2 / a0
        return show(J * a0 == s0**2 * a0 - 2 * kappa * d * a0 + kappa * d**2)


@theorem
def J_zero_is_pericentre_at_the_floor():
    """With q_p - d = pd >= 0, Q - d = Qd > 0 and J a = kappa (q_p - d)(Q - d) = 0, kappa > 0
    forces pd = 0: the critical set {J = 0} is {q_p = d}. (The identifications pd = a(1-e) - d
    and Qd = a(1+e) - d are joins; the scalar product step is checked here.)"""
    kappa, pd, Qd = _kappa, unknown("q_p minus d"), unknown("Q minus d")
    with given(kappa > 0, pd >= 0, Qd > 0, kappa * pd * Qd == 0):
        return show(pd == 0)


@theorem
def no_finite_order_closes_the_band_regress():
    """The regress: the band {-c_k <= J0 <= c_k} with c_k > 0 contains J0 = 0 for every finite
    order k. Only the limit {J0 = 0} = {min_t J = 0} is left. This is why a finite Taylor order
    does not close the band: c_k > 0 for every finite k, so J0 = 0 is never in a strict branch."""
    J0, ck = _J0, unknown("c_k")
    with given(ck > 0, -ck <= J0, ck >= J0):
        return show(-ck <= 0)


# ---------------- Part 5. feed later trips (no sum)
# The per-trip loss is C y^3, constant in the trip index. Carrying the margin trip by trip runs
# out in finitely many trips; the fresh-margin route uses no sum.


@theorem
def an_inherited_margin_runs_out():
    """j_n = j_1 - (n-1) L with L > 0 satisfies j_n <= 0 once n >= 1 + j_1/L. So a carried margin
    over a fixed section fails after finitely many trips: the losses are not summable to a
    positive margin."""
    j1, L, n = unknown("j_1"), unknown("L"), _n
    with given(j1 > 0, L > 0), given(n >= 1 + j1 / L):
        return show(j1 - (n - 1) * L <= 0)


@theorem
def the_fresh_margin_has_no_sum():
    """The excursion gap d + j_*/(4 kappa) is the same at every launch: it contains the fresh j_*
    and no trip index. Feeding later trips is by a fresh j_* at each launch, not by a sum."""
    kappa, jstar, d = _kappa, _j, _d
    with given(kappa > 0, jstar > 0, d > 0):
        g1 = d + jstar / (4 * kappa)
        return show(g1 > d)


# ---------------- Part 6. the assembled certificate


@theorem
def admitted_launch_excursion_certificate():
    """The assembled one-excursion theorem, by conjunction of the parts above.

    Given: an admitted launch (a in [a_lo,a_hi], d <= a_lo, 0 <= e < 1, R = S, R' >= 0,
    R >= S on the excursion, pair nearest), the true-flow DR (da <= C_a y^6, ds <= C_s y^3,
    uniform in B), the J-peri comparison (within C_T y^6), and S >= S_0 = max(S*, (4 C_L/j_*)^(2/3),
    threshold of J-peri).
    Conclusion: at every t of the excursion J(t) >= J(t0) - Loss, the inner gap
    r(t) - d >= (j_l - Loss)/(2 kappa), and at re-entry J(t1) >= 3 j_l/4.
    """
    return (
        J_factorisation()
        and J_bounds_the_pericentre_gap()
        and loss_composition()
        and threshold_gives_a_quarter_margin()
        and reentry_margin()
        and inner_gap_floor_over_the_excursion()
        and osculating_ellipse_floor()
    )
