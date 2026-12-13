"""Scalar checks for leaf h4-k2-graph-graph-to-error-transfer (k2-graph).

The proof is in h4-k2-graph-graph-to-error-transfer.md. This program checks
exact arithmetic and the elementary algebra only. It does not check derivatives,
functional analysis or the three-body dynamics.

The lemma as assigned says the C^5 graph error h_inf of the graph-transform
leaves passes to the chart error e = (e1, e2), giving ||e||_C1 <= C p^(N-65) and
||e||_C5 <= C p^(N-65-k) uniformly in d.  That implication is FALSE.  What this
program checks:

  * the j-chart derivative gain d_j = d d_t with d <= 1 (no 1/d loss);
  * the eps^12 conversion: five j-derivatives cost ell^-5 = eps^-60, so the
    scaled graph bound eps^(N-5) gives eps^(N-65) in j, and the physical
    displacement with the ell gain gives eps^(N-53);
  * the frequency part, the only part of e the graph controls:
    C^0 exponent N+4, C^5 exponent N-56, both below the claimed N-65;
  * the NO-GO: a constant lambda-row shift cancels in every difference of
    F - id, so the graph-transform data is unchanged, while e1 equals the
    shift; a shift 1/4 exceeds the chart threshold 1/420;
  * the j-row (drift) part: e2 = ell * (T-shift), so a bounded e2 needs a T-shift
    of size 1/ell, and a constant T-shift has NONZERO flux, so (FLUX) removes
    the drift obstruction but not the lambda-row one;
  * the frequency part is exponential only when the A5 activation N_av is
    arbitrary, i.e. when A5 (the forcing) is itself exponentially small;
  * the corrected transfer and its rate condition c0 > q a, q = 5/2.

Joins by reading, not checked here (see the .md file): J-graph (the graph
transform and its contraction constants), J-D2 (the normal-form z-derivative
O(p^-3 d^-3/2)), J-ident (e is the return-map deviation), J-ERR (the restoration
estimate), J-A5 (A5 for the real map is D4's y-row forcing).  The no-go's
data-invariance and the witness's area/zero-flux are named sorries.  No float run
is used.
"""

from chemlean import *

# --------------------------------------------------- the j-chart derivative gain


@theorem
def the_j_chart_derivative_gain_is_at_most_one():
    """j = t/d gives d_j = d d_t, and d <= 1, so a j-derivative never exceeds
    the corresponding t-derivative: the C^k norm in j is at most that in t."""
    d, x = unknown("d"), unknown("x")
    with given(d > 0, d <= 1, x >= 0):
        return show(d * x <= x)


@theorem
def the_fine_scale_is_eps_to_the_twelfth():
    """The graph chart is T = j/ell with ell = eps^12, eps = p d, so five
    T-derivatives cost ell^5 = eps^60 = p^60 d^60."""
    eps = unknown("eps")
    with given(eps > 0):
        return show((eps**-12) ** 5 == eps**-60) and show(12 * 5 == 60)


@theorem
def the_graph_displacement_exponent_is_N_minus_65():
    """eps^(N-5) divided by eps^60 is eps^(N-65): N - 5 - 60 = N - 65."""
    N = unknown("N")
    return show(N - 5 - 60 == N - 65)


@theorem
def the_physical_displacement_keeps_the_ell_gain():
    """z - z_* = P ell h_inf, so the C^5 displacement in j is ell times the
    C^5 graph bound: eps^(N-65) * eps^12 = eps^(N-53)."""
    N = unknown("N")
    return show((N - 65) + 12 == N - 53)


# ----------------------------------------------------------- the frequency part


@theorem
def the_frequency_part_c0_exponent_is_N_plus_four():
    """||d_z omega_NF|| <= C p^-3 d^-3/2 and ||z - z_*||_C0 <= C eps^(N+7),
    so the frequency part is C p^(N+4) d^(N+11/2): the p-exponent is
    (N+7)-3 = N+4, the d-exponent (N+7)-3/2 = N+11/2."""
    N = unknown("N")
    return show((N + 7) - 3 == N + 4) and show((N + 7) - 3 / 2 == N + 11 / 2)


@theorem
def the_frequency_part_c0_d_exponent_is_nonnegative():
    """The frequency part's d-exponent N+11/2 is nonnegative for N >= 0, so
    the C^0 part is at most its value at d = 1, C p^(N+4)."""
    N = unknown("N")
    with given(N >= 0):
        return show(N + 11 / 2 >= 0)


@theorem
def the_frequency_part_c0_is_below_the_claimed_exponent():
    """N+4 > N-65, so p^(N+4) <= p^(N-65) for 0 < p < 1: the frequency part's
    C^0 size is far below the claimed chart bound. (N+4)-(N-65) = 69."""
    N = unknown("N")
    return show((N + 4) - (N - 65) == 69) and show(69 >= 0)


@theorem
def the_frequency_part_c5_exponent_is_N_minus_56():
    """In C^5(j) the displacement is C eps^(N-53) (using the ell gain), so the
    frequency part is C p^(N-56) d^(N-109/2): (N-53)-3 = N-56 and
    (N-53)-3/2 = N-109/2."""
    N = unknown("N")
    return show((N - 53) - 3 == N - 56) and show((N - 53) - 3 / 2 == N - 109 / 2)


@theorem
def the_frequency_part_c5_is_below_the_claimed_exponent():
    """N-56 > N-65, so p^(N-56) <= p^(N-65) for 0 < p < 1: even the C^5
    frequency part is below the claimed chart bound. (N-56)-(N-65) = 9."""
    N = unknown("N")
    return show((N - 56) - (N - 65) == 9) and show(9 >= 0)


@theorem
def the_frequency_part_c5_d_exponent_is_nonnegative():
    """The C^5 frequency part's d-exponent N-109/2 is nonnegative once
    N >= 55; N is a free averaging order, so take it that large."""
    N = unknown("N")
    with given(N >= 55):
        return show(N - 109 / 2 >= 0)


@theorem
def a_power_activation_gives_only_a_power_frequency_part():
    """The frequency part is C p^(N_av-56) where N_av is the A5 exponent. At
    the existence level N_av = M_gr + 7 the exponent is M_gr - 49, a fixed
    power: not exponential."""
    M = unknown("M")
    return show((M + 7) - 56 == M - 49)


@theorem
def an_exponential_frequency_part_needs_an_arbitrary_A5_exponent():
    """To make the frequency part p^(N_av-56) smaller than every fixed power
    p^M one needs N_av > M+56 with M arbitrary, i.e. A5 at arbitrary order."""
    N, M = unknown("N"), unknown("M")
    with given(N >= M + 57):
        return show(N - 56 >= M + 1) and show(N - 5 >= M + 52)


# ------------------------------------------------- the no-go and its invariance


@theorem
def a_constant_lambda_shift_is_the_chart_error():
    """Clean witness: F_c = (lambda + omega_0(j) + c1, T), r = 0, so h_inf = 0
    exactly, and the restricted return is G = (lambda + omega_0(j) + c1, j):
    e1 = (lambda + omega_0 + c1) - (lambda + omega_0) = c1."""
    lam, om, c1 = unknown("lam"), unknown("om"), unknown("c1")
    return show((lam + om + c1) - (lam + om) == c1)


@theorem
def a_large_lambda_shift_violates_the_chart_threshold():
    """A shift c1 = 1/4 makes the chart error e1 = 1/4 > 1/420, the absolute
    threshold the chart needs, while h_inf = 0."""
    c1 = unknown("c1")
    with given(c1 == 1 / 4):
        return show(c1 > 1 / 420) and show(1 / 4 > 1 / 420)


@theorem
def a_constant_x_row_shift_cancels_in_every_difference():
    """No-go algebra: with F_c = F_0 + c, the value of F_c - id at a point is
    (F_0 - id at that point) + c, and c cancels in every difference. So every
    derivative of F_c - id, and sup |F_c - (lambda shift)| up to the finite
    constant |c|, are the same for all c: the graph-transform data is fixed."""
    g1, g2, c = unknown("g1"), unknown("g2"), unknown("c")
    return show((g1 + c) - (g2 + c) == g1 - g2) and show(c - c == 0)


@theorem
def the_zero_graph_is_fixed_when_the_forcing_vanishes():
    """r(.,0) = 0 makes h = 0 a fixed point of the graph map for every F:
    n_s(0) = (D_s 0 + r_s(.,0)) o f_0^-1 = 0 and n_u(0) = D_u^-1 (0 - r_u(.,0))
    = 0. By uniqueness of the contraction the fixed graph is h_inf = 0."""
    Duinv, Ds = unknown("Duinv"), unknown("Ds")
    return show(Duinv * (0 - 0) == 0) and show(Ds * 0 + 0 == 0)


@theorem
def the_constant_shift_preserves_A1_to_A6():
    """Hand step (section 3): a constant x-row shift has zero derivatives, so
    A2, A3, A4, A5 are unchanged and A1's finiteness is unchanged (|c| finite);
    with r(.,0) = 0 the fixed graph is unchanged. So A1-A6 hold with the same
    constants C, kappa, N and h_inf = 0, while e1 = c1."""
    return sorry(
        "constant-shift no-go: a constant x-row shift has zero derivatives and "
        "a finite value, so A1-A6 and the h41 ball and contraction constants are "
        "unchanged and h_inf = 0 for r(.,0) = 0, while e1 equals the shift; hand "
        "proof in section 3 of h4-k2-graph-graph-to-error-transfer.md"
    )


@theorem
def the_graph_error_does_not_bound_the_chart_error():
    """The assigned implication h_inf small => e small is false: for every
    c1 > 1/420 there is a map with the same graph-transform data as the clean
    witness (r = 0, the same D, the same derivatives of F - id), with h_inf = 0
    and e1 = c1."""
    return (
        the_constant_shift_preserves_A1_to_A6()
        and a_constant_x_row_shift_cancels_in_every_difference()
        and a_constant_lambda_shift_is_the_chart_error()
        and a_large_lambda_shift_violates_the_chart_threshold()
        and the_zero_graph_is_fixed_when_the_forcing_vanishes()
    )


# ------------------------------------------------ the drift: units and the flux


@theorem
def a_bounded_drift_needs_an_ell_inverse_T_shift():
    """e2 = Delta j = ell Delta T. A bounded e2 = E needs a T-shift
    Delta T = E/ell, which for ell <= 1 is at least E: finite for each p (A1)
    with zero derivatives (A2), so the drift is free of the graph too."""
    E, ell, dT = unknown("E"), unknown("ell"), unknown("dT")
    with given(E > 0, ell > 0, ell <= 1, dT >= 0, ell * dT == E):
        return show(dT >= E) and show(E - ell * dT == 0)


@theorem
def a_constant_T_shift_has_nonzero_flux():
    """The drift witness F = (lambda + omega_0, T + c2) has e2 = ell c2, whose
    mean over lambda is ell c2 (times 2 pi): the signed flux is nonzero. So the
    drift part of the obstruction is removed by (FLUX); the lambda-row part is
    not (its witness has zero drift)."""
    c2, ell = unknown("c2"), unknown("ell")
    with given(c2 > 0, ell > 0):
        return show(ell * c2 > 0)


@theorem
def a_zeromean_drift_is_power_small():
    """If the drift has zero mean over lambda (which is what (FLUX) says at the
    barrier circle) and |d_lambda e2| <= M, then |e2| <= pi M: a power bound
    M = C p^9 from A2. So (FLUX) gives a power bound on the drift at the circle
    but not the exponential bound the chart needs on the floor."""
    M, pi_est = unknown("M"), unknown("pi_est")
    with given(M >= 0, pi_est >= 1, pi_est <= 4):
        return show(pi_est * M >= 0) and show(M * pi_est >= M)


@theorem
def a_power_drift_cannot_beat_the_floor_twist():
    """The chart needs ||e||_C1 <= p^3 d^(3/2) / (12 C0); on the floor
    d^(3/2) = exp(-3 a y / 2), so the bound is p^3 exp(-3 a y/2)/(12 C0), which
    is smaller than p^K for every fixed K once p is small. A drift that is only
    a power p^K (K > 3) therefore cannot meet it: the drift must be
    exponentially small."""
    K = unknown("K")
    with given(K > 3):
        return show(K - 3 > 0)


@theorem
def the_lambda_shift_witness_is_area_preserving_with_zero_flux():
    """The clean witness G = (lambda + omega_0(j) + c1, j) has DG = [[1,
    omega_0'], [0, 1]], det DG = 1, and its image of the circle j = j_0 is that
    circle, so its flux is 0: (AREA) and (FLUX) do not bound e1."""
    om = unknown("om")
    return show(1 * 1 - 0 * om == 1) and show(om * 0 == 0)


# ------------------------------------- the restoration input and the transfer


@theorem
def the_normal_form_z_derivative_is_D2():
    """J-D2: the z-derivative of the normal-form twist is O(p^-3 d^-3/2), read
    from D2 of h4-k2-graph-graph-transform. Used only for the frequency part."""
    return sorry(
        "J-D2: d_z omega_NF = O(p^-3 d^-3/2), from D2 of "
        "h4-k2-graph-graph-transform; read, not rederived"
    )


@theorem
def the_restoration_estimate_is_ERR():
    """J-ERR: the exact map minus the normal form, restricted to the graph, is
    bounded by C p^-m d^-q exp(-c0/p^3). This is the second, independent input
    of the corrected transfer; it is open in the sibling leaves."""
    return sorry(
        "J-ERR: the restoration estimate (ERR), exponential with d-power loss "
        "q (5/2 sharpest in exponential-assembly, 5 in return-comparison, "
        "17/2 in absolute-error-c1); open in the sibling leaves"
    )


@theorem
def the_A5_activation_is_the_exponential_forcing():
    """J-A5: for the real map the graph-transform hypothesis A5, r(x,0) <=
    C p^N, is satisfied at arbitrary N by D4 (r(x,0) <= C eps^-B exp(-b0/p^3),
    smaller than every power). So A5 at arbitrary N is exactly D4's y-row
    forcing: the graph half consumes the exponential, it does not supply it."""
    return sorry(
        "J-A5: A5 at arbitrary order is D4's y-row forcing (graph-transform "
        "leaf section 2, A5); so the graph half's exponential input is the "
        "restoration estimate, read not rederived"
    )


@theorem
def the_corrected_transfer_needs_the_chart_rate():
    """Given (ERR), ||e||_C5 <= C p^-m d^-q exp(-c0/p^3). On d >= exp(-a/p^3)
    the exponent is -(c0 - q a) y, so e is small iff c0 > q a; q = 5/2 gives
    a < 2 c0 / 5, which the H6 cutoff meets. No d-power survives the rate."""
    c0, a = unknown("c0"), unknown("a")
    with given(c0 > 0, a > 0, 5 * a < 2 * c0):
        return show(c0 - 5 * a / 2 > 0) and show(2 * c0 / 5 - a > 0)


@theorem
def the_h6_cutoff_meets_the_rate_condition():
    """a = c0/N_H with N_H = B + J + 11 >= 18 gives a < 2 c0 / 5, so the
    corrected transfer adds no hypothesis beyond the chart's own rate."""
    c0, a, N = unknown("c0"), unknown("a"), unknown("N")
    with given(c0 > 0, N >= 18, N * a == c0, example=[c0 == 18, a == 1, N == 18]):
        return show(5 * a < 2 * c0)


@theorem
def the_corrected_transfer_holds_given_the_named_inputs():
    """With h_inf (the frequency part) and (ERR) (the restoration part), and
    A5 at arbitrary order, e is below C exp(-beta/p^3) with beta = c0 - q a,
    small on the floor once c0 > q a. The arithmetic is checked above; the
    estimates are joined."""
    return (
        the_normal_form_z_derivative_is_D2()
        and the_restoration_estimate_is_ERR()
        and the_A5_activation_is_the_exponential_forcing()
        and the_frequency_part_c0_is_below_the_claimed_exponent()
        and the_frequency_part_c5_is_below_the_claimed_exponent()
        and an_exponential_frequency_part_needs_an_arbitrary_A5_exponent()
        and the_corrected_transfer_needs_the_chart_rate()
        and the_h6_cutoff_meets_the_rate_condition()
    )


@theorem
def the_graph_transform_gives_only_the_graph_displacement():
    """J-graph: the direct graph transform supplies a C^5 invariant graph
    h_inf with ||h_inf|| <= rho_* = (4C/kappa) eps^(N_av-5), hence a bound on
    z - z_*. It does not bound the map deviation e. (GRAPH) and (ERR) are not
    independent: (GRAPH)'s A5 is (ERR)'s y-row forcing."""
    return sorry(
        "J-graph: the direct graph transform supplies a C5 invariant graph "
        "h_inf with ||h_inf|| <= rho_* = (4C/kappa) eps^(N_av-5), hence "
        "z - z_* <= C p^(N_av-65); it does not bound the map deviation e"
    )
