"""Scalar checks for leaf h4-k2-graph-graph-to-error-transfer (k2-graph).

The proof is in h4-k2-graph-graph-to-error-transfer.md. This program checks
exact arithmetic and the elementary algebra only. It does not check derivatives,
functional analysis or the three-body dynamics.

The lemma as assigned says the C^5 graph error h_inf of the graph-transform
leaves passes to the chart error e = (e1, e2), giving ||e||_C1 <= C p^(N-65) and
||e||_C5 <= C p^(N-65-k) uniformly in d. That implication is FALSE from the
graph-transform data A1 to A6 alone. What this program checks:

  * the j-chart derivative gain d_j = d d_t with d <= 1 (no 1/d loss);
  * the eps^12 conversion: five j-derivatives cost ell^-5 = eps^-60, so the
    scaled graph bound eps^(N-5) gives eps^(N-65) in j, and the physical
    displacement with the ell gain gives eps^(N-53);
  * the EXACT DECOMPOSITION e = e_freq + e_rest, and the frequency part (the
    only part of e the graph controls): C^0 exponent N+4, C^5 exponent N-56,
    both below the assigned N-65, with the d-exponents N+11/2 and N-109/2 and
    the margins 69 and 9;
  * the no-go: a constant lambda-row shift cancels in every difference of
    F - id, so the graph-transform data is unchanged, while e1 equals the
    shift; a shift 1/4 exceeds the chart threshold 1/420;
  * the restoration part is the map x-row at y = 0 (not the graph), and the
    second-order term is controlled by eps^12 rho_*;
  * the transfer: rate condition beta > 0 iff N_H > q, and Lemma U (a d-free
    power bound on the drift is useless).

Joins by reading, not checked here (see the .md file): J-decomp (the exact
identity and the bound on Delta_Phi), J-graph (the graph transform and its
contraction constants), J-D2 (d_z omega_NF = O(p^-3 d^-3/2)), J-ERR (the
restoration estimate), J-flux (F_c is symplectic with zero flux). The no-go's
data-invariance and the witness are named sorries. No float run is used.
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


# ------------------------------------------------ the exact decomposition off y=0


@theorem
def the_first_row_splits_into_frequency_and_restoration():
    """e1 = F_1(x,h) - (lambda + omega_0) = [omega_NF(j,z_*+ell h) - omega_NF(j,z_*)]
    + Phi_{x,1}(x,h). Written with the frequency f and the value p of Phi at h:
    (lam + om + f + p) - (lam + om) = f + p."""
    lam, om, f, p = unknown("lam"), unknown("om"), unknown("f"), unknown("p")
    return show((lam + om + f + p) - (lam + om) == f + p)


@theorem
def the_restoration_splits_at_the_zero_graph():
    """Phi_{x,1}(x,h) = Phi_{x,1}(x,0) + Delta_Phi, so the restoration part is
    the map x-row at y = 0 plus a term vanishing with h. At h = 0 the value is
    exactly Phi(x,0)."""
    q0, dq = unknown("q0"), unknown("dq")
    return show((q0 + dq) - q0 == dq) and show(q0 + 0 == q0)


@theorem
def the_second_order_term_is_eps12_times_rho():
    """|Delta_Phi| <= ||D_y Phi_x|| |h_inf| <= C eps^12 . eps^(N-5) = C eps^(N+7):
    the exponent is 12 + (N-5) = N+7, strictly bigger than the restoration
    exponent, so Delta_Phi is negligible against (ERR)."""
    N = unknown("N")
    return show(12 + (N - 5) == N + 7) and show(N + 7 > N)


@theorem
def the_second_row_is_ell_times_the_map_x_row():
    """e2 = ell F_2 - j = ell (T + Phi_{x,2}(x,h)) - ell T = ell Phi_{x,2}(x,h):
    the drift is ell times the map T-row remainder, not a graph quantity."""
    T, phi = unknown("T"), unknown("phi")
    ell = unknown("ell")
    return show(ell * (T + phi) - ell * T == ell * phi)


# ----------------------------------------------------------- the frequency part


@theorem
def the_frequency_part_c0_exponent_is_N_plus_four():
    """||d_z omega_NF|| <= C p^-3 d^-3/2 and ell |h_inf| <= eps^(N+7), so the
    frequency part is C p^(N+4) d^(N+11/2): the p-exponent is (N+7)-3 = N+4,
    the d-exponent (N+7)-3/2 = N+11/2."""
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
def the_frequency_part_c0_is_below_the_assigned_exponent():
    """N+4 > N-65, so p^(N+4) <= p^(N-65) for 0 < p < 1: the frequency part's
    C^0 size is far below the assigned chart bound. (N+4)-(N-65) = 69."""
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
def the_frequency_part_c5_is_below_the_assigned_exponent():
    """N-56 > N-65, so p^(N-56) <= p^(N-65) for 0 < p < 1: even the C^5
    frequency part is below the assigned chart bound. (N-56)-(N-65) = 9."""
    N = unknown("N")
    return show((N - 56) - (N - 65) == 9) and show(9 >= 0)


@theorem
def the_frequency_part_c5_d_exponent_is_nonnegative():
    """The C^5 frequency part's d-exponent N-109/2 is nonnegative once
    N >= 55; N is a free averaging order, so take it that large."""
    N = unknown("N")
    with given(N >= 55):
        return show(N - 109 / 2 >= 0)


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
def the_constant_shift_is_the_flow_of_a_hamiltonian():
    """The lambda-shift (lambda, T) -> (lambda + c1, T) is the time-one map of
    the Hamiltonian H = c1 T (symplectic), so F_c is not excluded by area
    preservation, exactness or zero flux. Checked: the new action is
    T + d_t(c1 T)*1 = T + c1 (a constant shift)."""
    c1, T = unknown("c1"), unknown("T")
    return show(T + c1 - T == c1)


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


# ------------------------------------------------ the transfer and Lemma U


@theorem
def a_bounded_drift_needs_an_ell_inverse_T_shift():
    """e2 = Delta j = ell Delta T. A bounded e2 = E needs a T-shift
    Delta T = E/ell, which for ell <= 1 is at least E: finite for each p (A1)
    with zero derivatives (A2), so the drift is free of the graph too."""
    E, ell, dT = unknown("E"), unknown("ell"), unknown("dT")
    with given(E > 0, ell > 0, ell <= 1, dT >= 0, ell * dT == E):
        return show(dT >= E) and show(E - ell * dT == 0)


@theorem
def a_power_bound_is_useless_on_the_floor():
    """Lemma U(1): a d-free power bound |delta t| <= K p^M gives
    |e2| <= K p^M exp(a y), since 1/d <= exp(a y). With z = a/p^3 and
    exp(z) >= z^(M+1)/(M+1)! the exponent of p is M - 3(M+1) = -2M-3 < 0 for
    every M >= 0, so the quantity grows as p -> 0: a power bound cannot work."""
    M = unknown("M")
    with given(M >= 0):
        return show(M - 3 * (M + 1) == -2 * M - 3) and show(-2 * M - 3 < 0)


@theorem
def an_exponential_above_the_loss_rate_works():
    """Lemma U(2): a d-free exponential bound |delta t| <= K p^-m exp(-b y)
    gives |e2| <= K p^-m exp((a-b) y), small for small p iff b > a; at the
    comparison loss q the requirement is b > q a, i.e. beta = b - q a > 0."""
    b, a, q = unknown("b"), unknown("a"), unknown("q")
    with given(b > 0, a > 0, q >= 1, b > q * a):
        return show(b - q * a > 0)


@theorem
def the_cutoff_closes_iff_NH_exceeds_q():
    """With the H6 cutoff a = c0/N_H, the net exponent beta = c0 - q a =
    c0(1 - q/N_H) is positive iff N_H > q. (c0 > 0, N_H > 0.)"""
    c0, N_H, q, a = unknown("c0"), unknown("N_H"), unknown("q"), unknown("a")
    egs = [c0 == 18, N_H == 18, q == 5, a == 1]
    with given(c0 > 0, q < N_H, q >= 1, N_H * a == c0, example=egs):
        return show(c0 * (1 - q / N_H) == c0 - q * a) and show(c0 - q * a > 0)


@theorem
def the_h6_cutoff_meets_the_rate_condition():
    """a = c0/N_H with N_H = B + J + 11 >= 18 and q = 5/2 (the sharpest loss)
    give q < N_H, so beta > 0: the H6 cutoff meets the transfer's own rate."""
    c0, a, N = unknown("c0"), unknown("a"), unknown("N")
    with given(c0 > 0, N >= 18, N * a == c0, example=[c0 == 18, a == 1, N == 18]):
        return show(N > 5 / 2)


# ------------------------------------- the read inputs of the corrected transfer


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
    """J-ERR: the exact map minus the normal form, both rows, is bounded by
    C eps^-B exp(-b0/p^3). This is the independent input of the corrected
    transfer; it is open in the sibling leaves."""
    return sorry(
        "J-ERR: the restoration estimate (ERR), exponential with d-power loss "
        "B (5/2 sharpest in exponential-assembly, 17/2 in return-comparison, "
        "B in absolute-graph-error); open in the sibling leaves"
    )


@theorem
def the_graph_transform_gives_only_the_graph_displacement():
    """J-graph: the direct graph transform supplies a C^5 invariant graph
    h_inf with ||h_inf|| <= rho_* = (4C/kappa) eps^(N_av-5), hence a bound on
    z - z_*. It bounds only the frequency part e_freq of e, not the map
    deviation e."""
    return sorry(
        "J-graph: the direct graph transform supplies a C5 invariant graph "
        "h_inf with ||h_inf|| <= rho_* = (4C/kappa) eps^(N_av-5), hence "
        "z - z_* <= C p^(N_av-65); it bounds only e_freq"
    )


@theorem
def the_corrected_transfer_holds_given_the_named_inputs():
    """With h_inf (the frequency part) and (ERR) (the restoration part), e is
    below C p^-m exp(-beta/p^3) with beta = b0 - (B+m) a, small on the floor
    once b0 > (B+m) a. The arithmetic is checked above; the estimates are
    joined."""
    return (
        the_normal_form_z_derivative_is_D2()
        and the_restoration_estimate_is_ERR()
        and the_graph_transform_gives_only_the_graph_displacement()
        and the_frequency_part_c0_is_below_the_assigned_exponent()
        and the_frequency_part_c5_is_below_the_assigned_exponent()
        and the_second_order_term_is_eps12_times_rho()
        and the_cutoff_closes_iff_NH_exceeds_q()
        and the_h6_cutoff_meets_the_rate_condition()
    )
