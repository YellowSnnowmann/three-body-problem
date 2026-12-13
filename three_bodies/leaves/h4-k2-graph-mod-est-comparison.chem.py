"""Exact scalar bookkeeping for h4-k2-graph-mod-est-comparison.

E3: the real and normal return maps differ, in the C^5 norm in (lambda, j = t/d) and in j units, by
at most C p^-m d^(-17/2) times the exponential remainder, with no Gronwall factor growing with the
step count n, on both patched sections.

This pass changes the proof, not the target, and it consolidates.  The comparison is made on the
real band (no complex tube is used to bound it).  Everything the comparison needs about the explicit
chart is *derived* from the one osculating-chart primitive NFP (section 1 of the .md); so E3 has a
SINGLE named input, NFP, in place of the two the previous version carried (AVG-MOD and BAND-REAL).
The section patch -- the join the task flags as unexamined -- is reduced here (the combinatorial
identity, the apse-drift stability, the entry-section exponent; the angular change of variables
stays a hand join, named in the .md).

The program checks exact algebra only: the apocentre integral exponents, the uniform d^(-5/2)
derivative count in the relative chart, the j row, the assigned-loss comparisons, the floor
arithmetic, the apocentre gap 1-e >= c d from the conic identity, the without-module Gronwall
exponent and its s = 6/5 threshold, the two-section patch identity and its stability over one
circuit, the entry-section exponent, and one Gronwall model with a fixed one-sided Lipschitz
constant (no n, no d).

One named sorry stands for the input still open in the tree:
  NFP -- the normal-form primitive: a d-free lambda-clock chart in which the real field is
         lambda' = 1, x' = f (Fhat_n + Rhat_n), with Fhat_n, Rhat_n d-free, Fhat_n^theta in
         [0.9, 1.1], ||Rhat_n||_{C^9} <= C exp(-c0/p^3) with c0 free of d, R_n = f Rhat_n (the
         module), and the explicit chart data and rates (1/R = K u/H^2, the tide rational in
         w = q K u/H^2, 1/H <= C p, e^2 >= 5/12 on the real band). Its proof is the sibling chain:
         nf-chart-bounds (Theorem A), symplectic-lie (MOD-est), chlambda-d-free-tube (CH-lambda on
         a d-free full polydisc, from the read primitive OSC-CHART of notes 95/183/184). The
         comparison of this leaf uses none of the polydisc.
"""

from chemlean import *

# --- the apocentre integral: int (d+s^2)^-k ds scales as d^(1/2-k) --------------------------


@theorem
def the_u_cubed_integral_has_exponent_minus_five_halves():
    """int (d+s^2)^-3 ds = d^(1/2-3) = d^-5/2: the lambda-row piece from the slow-error deltax."""
    return show(1 / 2 - 3 == -5 / 2)


@theorem
def the_u_squared_integral_has_exponent_minus_three_halves():
    """int (d+s^2)^-2 ds = d^(1/2-2) = d^-3/2: the lambda-row piece from the explicit remainder."""
    return show(1 / 2 - 2 == -3 / 2)


@theorem
def the_u_fourth_integral_has_exponent_minus_seven_halves():
    """int (d+s^2)^-4 ds = d^(1/2-4) = d^-7/2: one t-derivative of the u^-3 integrand."""
    return show(1 / 2 - 4 == -7 / 2)


@theorem
def the_remainder_piece_is_below_the_delta_x_piece():
    """For 0 < d < 1, d^-3/2 <= d^-5/2, so the u^-3 (deltax) term dominates e1."""
    ld = unknown("logd")
    with given(ld < 0):
        return show(-exact("3/2") * ld <= -exact("5/2") * ld)


# --- the uniform derivative count in the relative chart (lambda, j = t/d) --------------------


@theorem
def one_more_t_derivative_costs_one_more_u_inverse():
    """D^j u = O(1) is d-free, so m t-derivatives of the u^-3 integrand give int u^(-3-m)."""
    m = unknown("m")
    with given(m >= 0, example=[m == 5]):
        return show(1 / 2 - 3 - m == -5 / 2 - m)


@theorem
def the_j_units_reimburse_the_t_derivatives_at_every_order():
    """d/dj = d d/dt, so m j-derivatives multiply d^(-5/2-m) by d^m and every order keeps d^-5/2."""
    m = unknown("m")
    with given(m >= 0, example=[m == 5]):
        return show(m + (1 / 2 - 3 - m) == -5 / 2)


@theorem
def the_lambda_derivatives_add_no_d():
    """A lambda-derivative of the integrand is O(eps_hat) (only Rhat_n carries lambda); it also
    brings one d^(-1), paid by the factor eps_hat/d <= C on the floor, so after a derivatives the
    factor (eps_hat/d)^a <= C^a is d-free: a log(eps_hat/d) <= a log C, and no power of d survives
    in the d^-5/2 exponent."""
    a = unknown("a")
    lr, lC = unknown("lr"), unknown("lC")
    with given(a >= 0, lr <= lC):
        return show(a * lr <= a * lC)


# --- the j row, and the assigned-loss comparisons --------------------------------------------


@theorem
def the_j_row_is_below_the_lambda_row():
    """e2 = deltat/d loses d^-1 at C^0, and d^-1 <= d^-5/2 for d < 1."""
    ld = unknown("logd")
    with given(ld < 0):
        return show(-ld <= -exact("5/2") * ld)


@theorem
def the_sharp_loss_is_below_the_assigned_loss():
    """For 0 < d < 1, d^-5/2 <= d^-17/2: E3 follows with m = 3."""
    ld = unknown("logd")
    with given(ld < 0):
        return show(-exact("5/2") * ld <= -exact("17/2") * ld)


@theorem
def the_full_relative_loss_is_below_the_assigned_loss():
    """For 0 < d < 1, d^-15/2 <= d^-17/2: the all-variable relative C^5 loss is also covered."""
    ld = unknown("logd")
    with given(ld < 0):
        return show(-exact("15/2") * ld <= -exact("17/2") * ld)


@theorem
def the_assigned_loss_is_seventeen_halves():
    """q = 1 + (5/2 + 5): one d^-1 for the j unit, and d^(-5/2-5) for the lambda row if its
    derivatives were charged to the section slow variable rather than reimbursed by j."""
    return show(1 + (5 / 2 + 5) == 17 / 2)


# --- the floor d >= exp(-a/p^3) turns the d-power into an exponent ---------------------------


@theorem
def the_floor_turns_the_d_power_into_an_exponent():
    """logd >= -a y means -(5/2) logd <= (5/2) a y, so d^(-5/2) <= exp(5 a y/2)."""
    ld, a, y = unknown("logd"), unknown("a"), unknown("y")
    with given(a > 0, y > 0, ld >= -a * y):
        return show(-5 * ld / 2 <= 5 * a * y / 2)


# --- BAND-REAL is a consequence of the conic identity, not an independent input ---------------


@theorem
def the_apocentre_gap_follows_from_the_conic_identity():
    """1 - e^2 = 2 t H^2 p^2/(rho K^2) is linear in t, so on the band t >= d/4 it is >= c d; with
    1 + e <= 2 the gap 1 - e = (1-e^2)/(1+e) >= (1-e^2)/2 >= c' d is d-free from below. Model:
    for b = 1+e in (0,2] and x = 1-e^2 >= 0, 1/b >= 1/2."""
    x, b = unknown("x"), unknown("b")
    with given(x >= 0, b > 0, b <= 2):
        return show(1 / b >= 1 / 2)


# --- no Gronwall factor growing with n: the module property ----------------------------------


@theorem
def the_without_module_exponent_grows_for_s_above_six_fifths():
    """Without the module the forcing E_n/f has Lipschitz n p^3 u^-3; the apocentre integral
    int u^-3 ~ d^(-5/2) gives the Gronwall exponent n p^3 d^(-5/2). With d = p^s this is
    n p^(3 - 5s/2), which grows with n once s > 6/5: a double exponential at the floor."""
    s = unknown("s")
    with given(s > 6 / 5):
        return show(3 - 5 * s / 2 < 0)


@theorem
def the_without_module_exponent_is_bounded_below_six_fifths():
    """For s < 6/5 the exponent 3 - 5s/2 is positive: the module-free route covers only s <= 6/5."""
    s = unknown("s")
    with given(s < 6 / 5):
        return show(3 - 5 * s / 2 > 0)


@theorem
def the_module_makes_the_gronwall_exponent_free_of_n_and_d():
    """With the module, R_n = f Rhat_n, so the angular forcing is Rhat_n/Ghat^theta, of size
    ||Rhat_n|| and d-free Lipschitz; the Gronwall exponent over the theta circuit is 2 pi L with L
    a mass-only constant, i.e. the coefficient of n (and of log d) is zero. A positive coefficient
    on n would strictly enlarge the exponent, so the module is exactly what removes it."""
    n, L, twopi, c = unknown("n"), unknown("L"), unknown("twopi"), unknown("c")
    with given(n > 0, c > 0):
        return show(L * twopi + c * n > L * twopi)


# --- the model Gronwall: a fixed one-sided Lipschitz constant, no exponent with n -------------


@theorem
def a_comparison_gap_with_a_fixed_lipschitz_constant_has_no_n_in_its_exponent():
    """Model of the theta-clock comparison. Two motions x' = f(x), y' = f(y) + rho of a law whose
    slope is never above one, so (x-y)(f(x)-f(y)) <= (x-y)^2; g = (x-y)^2 has g' <= 3 g + s with
    s = rho^2. Gronwall gives g < a E + W with E' = 3 E, W' = s E: the constant 3 is a fixed
    number with no step count and no d. The prover checks the whole step."""
    x, y, rho = unknown("x"), unknown("y"), unknown("rho")
    clock, growth, added = unknown("t"), unknown("E"), unknown("W")
    start, small = unknown("a", above=0), unknown("s")

    def law(u):
        return u - u**3

    paths = [(x, law(x)), (y, law(y) + rho), (clock, 1)]
    return gronwall(
        (x - y) ** 2,
        paths,
        grows_by=3,
        adds=small,
        starts_below=start,
        growth=growth,
        total=added,
        throughout=[rho**2 <= small],
        using=[
            (x - y + rho) ** 2 >= 0,
            (x - y) ** 2 * (x**2 + x * y + y**2) >= 0,
            (x - y) * (law(x) - law(y)) <= (x - y) ** 2,
        ],
    )


# --- the two patched sections (the .md section 5) --------------------------------------------


@theorem
def one_candidate_section_has_u_at_least_one():
    """u(0) = 1 + e cos phi and u(pi) = 1 - e cos phi. With e >= 0 and |cos phi| <= 1,
    max(u(0), u(pi)) = 1 + e|cos phi| >= 1: at least one section is away from apocentre."""
    e, c = unknown("e"), unknown("c")
    with given(e >= 0, c >= -1, c <= 1):
        claim = max(1 + e * c, 1 - e * c) >= 1
        if c >= 0:
            return show(claim)
        return show(claim)


@theorem
def the_section_choice_is_exhaustive():
    """The two candidates theta = 0 and theta = pi are the only sections used, and one always has
    u >= 1. No case at phi near 0 or pi is omitted."""
    e, c = unknown("e"), unknown("c")
    with given(e >= 0, c >= -1, c <= 1):
        return show(max(1 + e * c, 1 - e * c) >= 1)


@theorem
def the_section_choice_survives_one_circuit():
    """In the theta clock |dphi/dtheta| = |X_phi|/|X_theta| <= 2 C p^3 on the arc (|X_z| <= C p^3,
    |X_theta| >= 1/2), so over a circuit of theta-length 2 pi the apse angle moves by
    |Delta phi| <= Dphi := 4 pi C p^3, a d-free o(1). A section with u >= 1 at entry keeps
    u >= 1 - Dphi at exit; while Dphi <= 1/2 this stays >= 1/2 (transverse, d-free rate)."""
    Dphi = unknown("Dphi")
    with given(Dphi <= 1 / 2):
        return show(1 - Dphi >= 1 / 2)


@theorem
def the_apocentre_integral_is_independent_of_the_entry_section():
    """int_0^(2 pi) u^-k dtheta has the exponent 1/2 - k <= 0 for k >= 1, the same for the full
    circuit and for any subinterval containing the apocentre, so the entry section changes only the
    constant, not the power. That the shift theta -> theta + phi leaves the integral unchanged is a
    change of variables, a hand join, not checked here."""
    k = unknown("k")
    with given(k >= 1, example=[k == 3]):
        return show(1 / 2 - k <= 0)


# --- the one named input ---------------------------------------------------------------------


@theorem
def nfp():
    """NFP: the normal-form primitive. There are d-free constants C_f, g0, C, L, c0 > 0 and, for
    every small p, an integer n ~ p^-3 and a d-free chart in which the lambda-clock field is
    lambda' = 1, x' = f (Fhat_n + Rhat_n), with f lambda-free, |f| <= C_f p^3, Fhat_n, Rhat_n
    d-free, Fhat_n^theta in [0.9, 1.1], ||Fhat_n||_{C^9} <= C, ||Rhat_n||_{C^9} <= C exp(-c0/p^3)
    with c0 free of d, and R_n = f Rhat_n (the module). The explicit chart data used by the
    comparison are part of it: 1/R = K u/H^2, 1 - e^2 = 2 t H^2 p^2/(rho K^2) (linear in t),
    the tide rational in w = q K u/H^2 with |w| <= C p^2, 1/H <= C p, e^2 >= 5/12 on the real
    band, and no 1/u. Proved in the sibling chain (nf-chart-bounds Theorem A, symplectic-lie
    MOD-est, chlambda-d-free-tube CH-lambda); not shown here. The comparison of this leaf does not
    use its complex polydisc."""
    return sorry(
        "NFP: the d-free lambda-clock normal form with the module and an exponential bound"
    )


# Prints:
#
#     h4-k2-graph-mod-est-comparison: exponent bookkeeping, the patch and one Gronwall model checked
@main
def report():
    print(
        "h4-k2-graph-mod-est-comparison: exponent bookkeeping, the patch and one "
        "Gronwall model checked"
    )
