"""Assembly of the clock lemma r3-k7-clock-continuation (see the markdown beside it).

This replaces the three calculus sorries of r2-g6a-clock-lemma.chem.py by the statements of the four calculus
leaves, each named after its leaf file and worded as in that leaf's markdown. The assembly needs four more small
steps that no leaf states (named sorries `sorry_assembly_*` below). The Kepler identity at time 0, which the old
lemma took from the sibling S1, is checked here as a polynomial identity, so S1 is no longer used.

Joins by reading, which no program here checks:
  J1  S3, the bootstrap (leaf r2-g6a-bootstrap), is used as a HYPOTHESIS: on [0,7], with condition (1) of note 89,
      lam <= 1/1000, rho0 = 1 and all gaps >= d > 0, the solution is C^2 and collision free with
      q'' = -q/r^3 + T, and |rho - 1| < 15 lam, r < 2.04, |B| <= lam r^2, B = q.T. Not proved here; its proof was
      not audited.
  J2  Instantiation. chemlean has no integral and no function space, so a leaf cannot be applied to an f. The
      scalar unknowns of `time_and_error_bounds` stand for the leaf conclusions instantiated at f = forcing,
      M = 39.2 lam, tau1 = min(T*, 2 pi), a = r0 - 1, b = y0. Writing the instance is by reading.
  J3  "t is a function": t(tau1) - t(T*) = L (tau1 - T*) for some real L (the difference quotient if
      tau1 != T*, any L if tau1 = T*). And tau1 = min(T*, 2 pi) is encoded as tau1 <= T*, tau1 <= 2 pi,
      (tau1 - T*)(tau1 - 2 pi) = 0. Both are by reading.
  J4  pi < 3.1416 is classical, quoted.
No float is used.
"""

from chemlean import *

LAM = exact("1/1000")
PI_HI = exact("31416/10000")
M_COEF = exact("392/10")  # 39.2


# ---- the four leaves, as statements (named sorries; their proofs are in the leaf files) ----


@theorem
def sorry_leaf_regularised_ode():
    """Leaf r3-k7-clock-regularised-ode, statement as in its markdown. Let q, u be C^1 with q' = u,
    u' = -q/|q|^3 + T, T continuous, r = |q| >= d > 0 on [0,7]. Put tau(t) = int_0^t ds/r(s), rho = 2/r - |u|^2,
    y = q.u, B = q.T, f = (1 - rho) r + r B. Then (i) dr/dtau = y; (ii) r is C^2 in tau and r_tautau + r = 1 + f;
    (iii) with k = 1 + (r0 - 1) cos tau + y0 sin tau, delta = r - k solves delta'' + delta = f,
    delta(0) = delta'(0) = 0. (Its proof section 'Clock' also gives: tau is a C^1 bijection of [0,7] onto
    [0, T*], T* = tau(7), with C^1 inverse t(tau) and dt/dtau = r.)"""
    return sorry("leaf r3-k7-clock-regularised-ode: chain rule, product rule, regularity, linear ODE (its J1 to J4)")


@theorem
def sorry_leaf_duhamel():
    """Leaf r3-k7-clock-duhamel. Let tau1 > 0, f continuous on [0, tau1], delta in C^2([0, tau1]) with
    delta'' + delta = f, delta(0) = delta'(0) = 0. Then delta(tau) = int_0^tau f(z) sin(tau - z) dz on [0, tau1]."""
    return sorry("leaf r3-k7-clock-duhamel: FTC, product rule, mean value theorem, angle-difference formulas")


@theorem
def sorry_leaf_integrated_twice():
    """Leaf r3-k7-clock-integrated-twice. Let f be continuous on [0, T] and delta(tau) = int_0^tau f(z) sin(tau - z) dz.
    Then int_0^T delta = int_0^T f(z)(1 - cos(T - z)) dz. If |f| <= M on [0, T] and 0 <= T <= 2 pi, then
    |int_0^T delta| <= M (T - sin T) <= 2 pi M."""
    return sorry("leaf r3-k7-clock-integrated-twice: Leibniz or Fubini on a triangle, kernel integral")


@theorem
def sorry_leaf_turn_integrals():
    """Leaf r3-k7-clock-turn-integrals. For real a, b and every tau in [0, 2 pi]: (i) int_0^{2 pi} (1 + a cos + b sin)
    = 2 pi; (ii) int_0^{2 pi} |sin| = 4, hence int_0^tau |sin| <= 4; (iii) int_0^tau (1 - cos) = tau - sin tau <= 2 pi;
    (iv) if k >= 0 is integrable on [0, 2 pi], then int_0^tau k <= int_0^{2 pi} k."""
    return sorry("leaf r3-k7-clock-turn-integrals: antiderivatives, additivity and monotonicity of the integral")


# ---- four small steps of the assembly that no leaf states ----


@theorem
def sorry_assembly_time_is_the_integral_of_r():
    """For tau in [0, T*]: t(tau) = int_0^tau r = int_0^tau k + int_0^tau delta. (FTC for t, with dt/dtau = r and
    t(0) = 0 from the regularised-ode leaf; then r = k + delta and linearity of the integral.)"""
    return sorry("FTC and linearity of the integral; hand proof in the markdown, section 3, step A1")


@theorem
def sorry_assembly_duhamel_kernel_bound():
    """If f is continuous with |f| <= M on [0, tau], then |int_0^tau f(z) sin(tau - z) dz| <= M int_0^tau |sin u| du.
    (|int g| <= int |g|, monotonicity, and the substitution u = tau - z.)"""
    return sorry("monotonicity of the integral and the substitution u = tau - z; markdown section 3, step A2")


@theorem
def sorry_assembly_forcing_is_continuous_in_the_clock():
    """f(tau) = f(t(tau)) is continuous on [0, T*], and T* > 0. (rho, r, B are continuous in t along a C^2
    collision-free solution, since T is continuous there; t(tau) is continuous; T* = tau(7) > 7/2.04.)"""
    return sorry("composition of continuous maps; T* >= 7/2.04 as 1/r > 1/2.04; markdown section 3, step A3")


@theorem
def sorry_assembly_polar_angle():
    """cos^2 u + sin^2 u = 1 for every real u, and every (c, s) with c^2 + s^2 = 1 is (cos u, sin u) for some
    u in [0, 2 pi). Classical."""
    return sorry("Pythagoras for cos, sin and the polar angle; classical, not in the prover; markdown section 3, A4")


# ---- scalar steps, all checked ----


@theorem
def forcing_bound_is_below_39_2_lambda():
    """f = (1 - rho) r + r B, with S3 (J1): |f| <= (15 c + c^3) lam < 39.2 lam, c = 2.04, at each point."""
    lam, rho, r, B = (unknown(n) for n in ("lam", "rho", "r", "B"))
    c = exact("204/100")
    with given(
        lam >= 0,
        r > 0,
        r <= c,
        rho - 1 <= 15 * lam,
        1 - rho <= 15 * lam,
        B <= lam * r * r,
        -B <= lam * r * r,
        example=[lam == 0, r == 1, rho == 1, B == 0],
    ):
        f = (1 - rho) * r + r * B
        return (
            show(f <= (15 * c + c**3) * lam)
            and show(-f <= (15 * c + c**3) * lam)
            and show(15 * c + c**3 < M_COEF)
            and show(15 * c + c**3 == exact("39089664/1000000"))
        )


@theorem
def lagrange_identity_for_the_cross_product():
    """|q x u|^2 = |q|^2 |u|^2 - (q.u)^2, in three dimensions (the plane is the case q3 = u3 = 0)."""
    q1, q2, q3, u1, u2, u3 = (unknown(n) for n in ("q1", "q2", "q3", "u1", "u2", "u3"))
    s1, s2, s3 = q2 * u3 - q3 * u2, q3 * u1 - q1 * u3, q1 * u2 - q2 * u1
    qq = q1 * q1 + q2 * q2 + q3 * q3
    uu = u1 * u1 + u2 * u2 + u3 * u3
    y = q1 * u1 + q2 * u2 + q3 * u3
    return show(s1 * s1 + s2 * s2 + s3 * s3 == qq * uu - y * y)


@theorem
def kepler_identity_at_time_zero():
    """rho0 = 2/r0 - U0 = 1 (written 2 - U0 r0 = r0), y0 = q0.u0, S0 = |s0|^2 = r0^2 U0 - y0^2 (Lagrange):
    then (r0 - 1)^2 + y0^2 = 1 - |s0|^2. This replaces the sibling S1 (r2-g6a-kepler-identities) at time 0."""
    r0, U0, y0, S0 = (unknown(n) for n in ("r0", "U0", "y0", "S0"))
    with given(
        r0 > 0,
        2 - U0 * r0 == r0,
        S0 == r0 * r0 * U0 - y0 * y0,
        example=[r0 == 1, U0 == 1, y0 == 0, S0 == 1],
    ):
        return show((r0 - 1) ** 2 + y0 * y0 == 1 - S0)


@theorem
def amplitude_is_at_most_one():
    """With (r0 - 1)^2 + y0^2 = 1 - |s0|^2 and e0 = sqrt(1 - |s0|^2) >= 0: e0 <= 1."""
    a, b, s2, e0 = (unknown(n) for n in ("a", "b", "s2", "e0"))
    with given(
        s2 >= 0,
        e0 >= 0,
        e0 * e0 == a * a + b * b,
        a * a + b * b == 1 - s2,
        example=[a == 0, b == 0, s2 == 1, e0 == 0],
    ):
        return show(e0 * e0 <= 1) and show(e0 <= 1)


@theorem
def square_below_gives_bound():
    """If e0 >= 0 and x^2 <= e0^2 then x >= -e0."""
    x, e0 = unknown("x"), unknown("e0")
    with given(e0 >= 0, x * x <= e0 * e0, example=[x == 0, e0 == 0]):
        return show(x >= -e0)


@theorem
def cosine_sine_form_is_at_least_minus_amplitude():
    """(a c + b s)^2 <= e0^2 (Lagrange); the step to a c + b s >= -e0 is square_below_gives_bound."""
    a, b, c, s, e0 = (unknown(n) for n in ("a", "b", "c", "s", "e0"))
    with given(
        c * c + s * s == 1,
        e0 >= 0,
        e0 * e0 == a * a + b * b,
        example=[a == 0, b == 0, c == 1, s == 0, e0 == 0],
    ):
        x = a * c + b * s
        return show(x * x + (a * s - b * c) ** 2 == e0 * e0) and show(x * x <= e0 * e0)


@theorem
def k_is_nonnegative():
    """k = 1 + x with x = a c + b s >= -e0 and e0 <= 1: k >= 1 - e0 >= 0."""
    x, e0 = unknown("x"), unknown("e0")
    with given(x >= -e0, e0 <= 1, example=[x == 0, e0 == 0]):
        return show(1 + x >= 1 - e0) and show(1 + x >= 0)


@theorem
def minimum_of_k_is_attained_at_the_opposite_phase():
    """With c = -a/e0, s = -b/e0 (e0 > 0): c^2 + s^2 = 1 and a c + b s = -e0, so min k = 1 - e0."""
    a, b, e0 = unknown("a"), unknown("b"), unknown("e0")
    with given(e0 > 0, e0 * e0 == a * a + b * b, example=[a == 1, b == 0, e0 == 1]):
        c, s = -a / e0, -b / e0
        return show(c * c + s * s == 1) and show(a * c + b * s == -e0)


@theorem
def time_and_error_bounds():
    """The leaf conclusions instantiated at tau1 = min(T*, 2 pi) (J2) give: t(tau1) <= 2 pi (1 + 39.2 lam) < 6.53 < 7,
    and |delta| <= 4 M = 156.8 lam <= 157 lam. Here Ik = int_0^tau1 k, Id = int_0^tau1 delta, K = tau1 - sin tau1,
    S = int_0^tau |sin| at a point tau <= tau1, dmax = |delta(tau)| there."""
    lam, pi, t1, Ik, Id, K, S, dmax, M = (
        unknown(n) for n in ("lam", "pi", "t1", "Ik", "Id", "K", "S", "dmax", "M")
    )
    with given(
        lam >= 0,
        lam <= LAM,
        pi > 0,
        pi < PI_HI,
        # forcing_bound_is_below_39_2_lambda
        M == M_COEF * lam,
        # sorry_assembly_time_is_the_integral_of_r
        t1 == Ik + Id,
        # sorry_leaf_turn_integrals (i) and (iv), with k >= 0 (k_is_nonnegative)
        Ik <= 2 * pi,
        # sorry_leaf_integrated_twice, consequence, at T = tau1 <= 2 pi
        Id <= M * K,
        -M * K <= Id,
        K <= 2 * pi,
        # sorry_leaf_duhamel and sorry_assembly_duhamel_kernel_bound
        dmax <= M * S,
        # sorry_leaf_turn_integrals (ii)
        S <= 4,
        S >= 0,
        example=[lam == 0, pi == 3, M == 0, t1 == 0, Ik == 0, Id == 0, K == 0, S == 0, dmax == 0],
    ):
        return (
            show(t1 <= 2 * pi + M * 2 * pi)
            and show(t1 < exact("653/100"))
            and show(t1 < 7)
            and show(dmax <= 4 * M)
            and show(dmax <= exact("1568/10") * lam)
            and show(dmax <= 157 * lam)
        )


@theorem
def the_clock_does_not_stop_short_of_a_turn():
    """tau1 = min(T*, P) with P = 2 pi (J3), t1 = t(tau1) < 6.53, t(T*) = 7, and t a function (J3):
    then tau1 != T*, so tau1 = 2 pi < T*."""
    Ts, P, tau1, t1, L = (unknown(n) for n in ("Ts", "P", "tau1", "t1", "L"))
    with given(
        Ts > 0,
        P > 0,
        tau1 <= Ts,
        tau1 <= P,
        (tau1 - Ts) * (tau1 - P) == 0,
        t1 < exact("653/100"),
        t1 - 7 == L * (tau1 - Ts),
        example=[Ts == 7, P == 6, tau1 == 6, t1 == 6, L == 1],
    ):
        return show(tau1 != Ts) and show(tau1 == P) and show(P < Ts)


@theorem
def hit_test_bound():
    """r(tau_m) <= k(tau_m) + 157 lam = 1 - e0 + 157 lam, when |r - k| <= 157 lam and k(tau_m) = 1 - e0."""
    r, k, e0, lam = (unknown(n) for n in ("r", "k", "e0", "lam"))
    with given(r - k <= 157 * lam, k == 1 - e0, example=[r == 1, k == 1, e0 == 0, lam == 0]):
        return show(r <= 1 - e0 + 157 * lam)


# ---- the assembly ----


@theorem
def clock_continuation():
    """The clock lemma (a) to (d) from S3 (J1). Rests exactly on the four sorry_leaf_* and the four sorry_assembly_*."""
    return (
        sorry_leaf_regularised_ode()
        and sorry_leaf_duhamel()
        and sorry_leaf_integrated_twice()
        and sorry_leaf_turn_integrals()
        and sorry_assembly_time_is_the_integral_of_r()
        and sorry_assembly_duhamel_kernel_bound()
        and sorry_assembly_forcing_is_continuous_in_the_clock()
        and sorry_assembly_polar_angle()
        and forcing_bound_is_below_39_2_lambda()
        and lagrange_identity_for_the_cross_product()
        and kepler_identity_at_time_zero()
        and amplitude_is_at_most_one()
        and square_below_gives_bound()
        and cosine_sine_form_is_at_least_minus_amplitude()
        and k_is_nonnegative()
        and minimum_of_k_is_attained_at_the_opposite_phase()
        and time_and_error_bounds()
        and the_clock_does_not_stop_short_of_a_turn()
        and hit_test_bound()
    )


# ---- the same assembly resting on the leaf programs themselves (use), not on the restated statements ----

duhamel_leaf = use("r3-k7-clock-duhamel")
twice_leaf = use("r3-k7-clock-integrated-twice")
turn_leaf = use("r3-k7-clock-turn-integrals")
ode_leaf = use("r3-k7-clock-regularised-ode")


@theorem
def clock_continuation_on_the_leaf_programs():
    """clock_continuation, with the leaf programs' own theorems beside it. The leaves publish no single theorem for
    their statement, so their steps are named one by one: every sorry inside them shows up in --sorries."""
    return (
        ode_leaf.clock_regularised_ode()
        and duhamel_leaf.first_derivative_of_g()
        and duhamel_leaf.second_derivative_of_g()
        and duhamel_leaf.initial_values_of_g_vanish()
        and duhamel_leaf.the_difference_of_equations_is_homogeneous()
        and duhamel_leaf.energy_of_the_difference_is_constant()
        and duhamel_leaf.zero_energy_means_zero()
        and duhamel_leaf.sine_of_a_difference_splits()
        and twice_leaf.kernel_is_nonnegative_from_cosine_at_most_one()
        and twice_leaf.sup_times_kernel_integral_bound()
        and twice_leaf.sorry_fubini_triangle()
        and twice_leaf.sorry_kernel_integral_over_a_turn()
        and turn_leaf.sorry_integral_of_cos_sin_over_a_period()
        and turn_leaf.sorry_integral_of_abs_sin_over_a_turn()
        and turn_leaf.sorry_integral_of_one_minus_cos()
        and turn_leaf.sorry_nonnegative_integrand_monotone_in_the_end_point()
        and clock_continuation()
    )
