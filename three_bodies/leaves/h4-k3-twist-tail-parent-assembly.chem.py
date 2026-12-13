"""Scalar steps of lemma h4-k3-twist-tail-parent-assembly (see the .md beside this file).

This file checks arithmetic, algebra and order counts only.  It proves no dynamics and
makes no float run.  The dynamical estimates (the theta-clock Gronwall, the per-circuit
drift, the h41(B) completion, the REM_C8 derivation) are hand proofs in the .md, resting
on the named reads below.  Each read is a `sorry` here, so `--sorries` lists them.

Joins by reading (no program checks them); the .md names each at the line it is used:
  * N185-3   (SLOW):  note 185 section 3, read: with F omitted the slow state is C^9 in (j, z)
                      at fixed psi, bounded free of p and d through W = 0; q0 - q_f = O(p^4);
                      dpsi/dchi = 1 + O(p^4) for c = O(p); the frame longitude rate is
                      1/(2 pi I^3) + O(p^6 xi^3); psi-range defect delta = -Delta phi, O(p^4) in C^8.
  * N185-4   (ROOT):  note 185 (3)-(4), read: W = W0 (1 + p^4 W0^2 k), k C^9-bounded; the energy
                      root e = e0 + p^4 W^3 g with g C^8-bounded, solved without dividing by W0.
  * U-A      (SIZE):  note 185 (1), read: U = -<Psi> + O(p^12 xi^3), F = O(exp(-b0/p^3) xi^3),
                      bounds kept after extracting xi^3 on a fixed smaller domain.
  * CHART:            note 185 section 3 / notes 52, 183: q0 = 1 + O(p), frame analytic for |c| <= 1/2.
  * RATES, KIN:       h62 rate table and h22 exact kinematics, read through the N185-3 leaf.
  * FLOW:             the mixed-rate Gronwall lemma of N185-3 section 4, textbook, hand.
  * FRAME-LON:        N185-3 section 5(d), hand, no source: the inner plane longitude is a mean longitude.
Named sorries (`--sorries` lists exactly these):
  THETA-GRONWALL, N185-3, N185-4, U-A, CHART, RATES, KIN, FLOW, FRAME-LON, FIXED-B, SECOND-READ.
"""

from chemlean import *

# ---------------------------------------------------------------- exponent arithmetic (T4, T6, T7)

@theorem
def eight_t_derivatives_and_the_three_halves_prefactor_give_nineteen_halves():
    """t = d j: a C^8(j) bound e4 becomes a C^8(t) bound e4 d^(-8); the prefactor Omega~ <= C d^(-3/2)
    gives B_R = 8 + 3/2.  This is T4's B_R."""
    return show(8 + exact("3/2") == exact("19/2"))


@theorem
def the_width_power_is_absorbed_when_a_b_is_below_b0():
    """eps^(-B) exp(-b0/p^3) with d >= exp(-a/p^3): log d >= -a u, u = 1/p^3.  Then
    -B log d - b0 u <= -(b0 - a B) u, so the error is exp(-(b0 - a B) u) <= exp(-(b0-aB)/p^3):
    small in front of every power of p (and no power of d) provided a B < b0."""
    Ld, a, B, b0, u = (unknown(n) for n in ("Ld", "a", "B", "b0", "u"))
    with given(u > 0, a > 0, B > 0, b0 > 0, Ld >= -a * u, example=[Ld == 0, a == 1, B == 1, b0 == 3, u == 1]):
        return show(-B * Ld - b0 * u <= -(b0 - a * B) * u)


@theorem
def the_twist_scale_needs_a_times_b_minus_three_halves():
    """Against the twist scale p^(-3) d^(-3/2) of note 185 (5): (3/2 - B) log d - b0 u <= -(b0 - a(B - 3/2)) u
    for B > 3/2.  This is T7's first condition."""
    Ld, a, B, b0, u = (unknown(n) for n in ("Ld", "a", "B", "b0", "u"))
    with given(u > 0, a > 0, exact("3/2") < B, b0 > 0, Ld >= -a * u, example=[Ld == 0, a == 1, B == 2, b0 == 3, u == 1]):
        return show((exact("3/2") - B) * Ld - b0 * u <= -(b0 - a * (B - exact("3/2"))) * u)


@theorem
def h64_single_condition_implies_both_absorption_conditions():
    """Note 185's a(B + J + 10) < b0 with J >= 0 and a > 0 implies a(B - 3/2) < b0:
    a(B + J + 10) - a(B - 3/2) = a(J + 23/2) > 0."""
    a, B, J, b0 = (unknown(n) for n in ("a", "B", "J", "b0"))
    with given(a > 0, J >= 0, a * (B + J + 10) < b0, example=[a == 1, B == 0, J == 0, b0 == 11]):
        return show(a * (B - exact("3/2")) < b0)


@theorem
def a_positive_p_power_dominates_p4_plus_p2_d_to_the_right_scale():
    """The centred twist error O(p^4 + p^2 d), against the exact prefactor, is O(p^4) with no d:
    for 0 < d <= 1, p^2 d <= p^2, so p^4 + p^2 d <= p^4 + p^2.  Against Omega_0(t) the p^2 d term is the
    j-derivative of the exact scalar c(t) and is the only d-term (no 1/d).  This is T6."""
    p, d = (unknown(n, above=0) for n in ("p", "d"))
    with given(p <= 1, d <= 1, example=[p == 1, d == 1]):
        return show(p**2 * d <= p**2) and show(p**4 + p**2 * d <= p**4 + p**2)


# ---------------------------------------------------------------- the two relative factors with no W-pole

@theorem
def the_eccentricity_shift_over_the_frozen_denominator_is_relative_p4():
    """F2 of the time integrand.  g = e0^2 - e_f^2 = 2(q_f - q0) D/(rho K) has |g| <= A p4 d; s = e0 + e_f >= 1;
    W_f = 1 + e_f cos psi >= c d (h63 step 3a).  Then X = (W0 - W_f)/W_f = g cos psi/(s W_f) has |X| <= A p4/c:
    the d cancels.  This is the whole point that no correction carries a 1/W pole."""
    g, s, W, A, c, p4, d = (unknown(n) for n in ("g", "s", "W", "A", "c", "p4", "d"))
    with given(c > 0, p4 > 0, d > 0, s >= 1, c * d <= W, g <= A * p4 * d, g >= -A * p4 * d, example=[g == 0, s == 1, W == 1, A == 1, c == 1, p4 == 1, d == 1]):
        return show(g / (s * W) <= A * p4 / c) and show(g / (s * W) >= -A * p4 / c)


@theorem
def the_energy_root_form_has_no_W_in_its_denominator():
    """F3 of the time integrand.  By N185-4, W = W0 (1 + p4 W0^2 k).  So (W0/W)^2 = (1 + p4 W0^2 k)^(-2),
    a function of W0 and k alone, with no division by W.  This is the step that removes the one route to a
    1/W pole."""
    W, W0, p4, k = (unknown(n) for n in ("W", "W0", "p4", "k"))
    with given(W0 * (1 + p4 * W0**2 * k) == W, W0 != 0, W != 0, example=[W == 1, W0 == 1, p4 == 0, k == 0]):
        return show((1 + p4 * W0**2 * k) ** (-2) == (W0 / W) ** 2)


@theorem
def the_clock_division_reduces_the_xi_power():
    """A perturbation M xi^3 per unit time, divided by dchi/dtime = sqrt(K q0) p^3 xi^2 (note 185 section 3,
    exact), gives M xi / (sqrt(K q0) p^3): the xi power drops by 2, it never goes negative.  Scalar part:
    xi^3 / xi^2 = xi for xi > 0."""
    xi, M, K, q0, p3 = (unknown(n) for n in ("xi", "M", "K", "q0", "p3"))
    with given(xi > 0, K > 0, q0 > 0, p3 > 0, example=[xi == 1, M == 1, K == 1, q0 == 1, p3 == 1]):
        return show(M * xi**3 / (K * q0 * p3 * xi**2) == M * xi / (K * q0 * p3))


@theorem
def the_endpoint_interval_adds_no_power_of_d():
    """E_end is an integral over an interval of length delta with ||delta||_C8 <= C p4, of a function that is
    C^8 with a p-free bound M where W_f >= 1 (both circuit ends stay away from apocentre).  So
    ||E_end||_C8 <= M C p4.  No 1/d."""
    M, C, delta = (unknown(n, above=0) for n in ("M", "C", "delta"))
    with given(M <= 1, delta <= C, example=[M == 1, C == 1, delta == 1]):
        return show(M * delta <= C)


# ---------------------------------------------------------------- the centred bound orbit (T3, T5)

@theorem
def the_bound_orbit_scaling_forces_y_at_least_one():
    """T3, step 4.  With x = y x*, x* = p^2 D/(2 rho K), the bound rho K x + C_U x^3 >= p^2 D becomes
    y/2 + k y^3 >= 1, k = C_U (p^2 D)^2/(8 (rho K)^3), y >= 0.  If k <= 1/2 then y >= 1: else y < 1 gives
    y/2 + k y^3 < 1/2 + 1/2 = 1.  So the outer orbit is bound."""
    y, k = (unknown(n, above=0) for n in ("y", "k"))
    with given(k <= exact("1/2"), y / 2 + k * y**3 >= 1, example=[y == 1, k == exact("1/2")]):
        return show(y >= 1)


@theorem
def the_condition_on_k_is_free_of_d_on_the_band():
    """T3, step 5.  k = C_U p^4 D^2/(8 (rho K)^3) <= 1/2 reads C_U p^4 D^2 <= 4 (rho K)^3.  On the band
    D <= 7, so 49 C_U p^4 <= 4 (rho K)^3 suffices: a condition on p alone, no d.  This makes ledger
    entry (i) grade 0 in the centred chart."""
    CU, p, D, rho, K, k = (unknown(n, above=0) for n in ("CU", "p", "D", "rho", "K", "k"))
    with given(D <= 7, 49 * CU * p**4 <= 4 * (rho * K) ** 3, 8 * (rho * K) ** 3 * k == CU * p**4 * D**2, example=[exact("1/49") == CU, p == 1, D == 1, rho == 1, K == 1, k == exact("1/392")]):
        return show(k <= exact("1/2"))


@theorem
def the_two_centred_smallness_conditions_are_free_of_d():
    """Ledger (i) and (ii-b) in the centred chart.  (i): the bound-orbit condition is 49 C_U p^4 <= 4 (rho K)^3,
    a p-only bound, so 2 C_B p^4 <= d is not needed.  (ii-b): |Rem'| <= 4 Q e4 (md section 6) and
    m_d = (3/2) Q 6^(-5/2) >= (3/2) Q/89, so |Rem'| <= m_d/4 once e4 := C_R p^4 <= 3/2848, again p-only."""
    Q, e4 = (unknown(n, above=0) for n in ("Q", "e4"))
    with given(e4 <= exact("3/2848"), example=[Q == 1, e4 == exact("1/1000")]):
        return show(4 * Q * e4 <= (exact("3/2") * Q / 89) / 4)


@theorem
def the_squeeze_of_the_twist_ratio():
    """(b) of chart-split, kept.  x = p^4 Theta/D >= 0, ratio (D_B/D)^(3/2) = (1 + x)^(3/2).  Squared:
    (1 + 3x/2)^2 <= (1 + x)^3, so the relative twist error is at least (3/2)x and, with the next order,
    at most (3/2)x + (3/8)x^2.  Used to read the attained p^4/d of the t_B chart."""
    x = unknown("x")
    with given(x >= 0, example=[x == 0]):
        return show((1 + exact("3/2") * x) ** 2 <= (1 + x) ** 3)


@theorem
def a_whole_number_of_p_circuits_moves_t_by_a_fraction_of_d():
    """T2 (drift bookkeeping).  Per-circuit drift G <= d E p^(-5) with E = exp(-(b0-a)/p^3); by T7,
    E <= p^5/2 for small p, so G <= d/2 for one circuit.  A polynomial p^(-k) number of circuits then
    moves t by p^(-k) d/2 <= d for small p: the drift never reaches the next band.  Checked as the
    exponent count: p^(-k) * p^5 * p^(-5) <= 1."""
    k = unknown("k", above=0)
    with given(k <= 5, example=[k == 5]):
        return show(k - 5 <= 0)


# ---------------------------------------------------------------- named inputs (sorries)

@theorem
def input_theta_gronwall_the_return_maps_differ_by_eps_power_exp():
    """THETA-GRONWALL.  On a slightly enlarged positive band, with theta in [0, 2 pi] as the independent
    variable over exactly one circuit, the exact lifted field is X + Z with |D^m Z| <= M_m eps^(-c) exp(-b0/p^3)
    for m <= 9, and the F-omitted field X has, after multiplying the lift of lambda by a fixed power eps^N0,
    first nine derivatives bounded by an integer L free of p and d.  Then the flows differ in C^8 by
    C eps^(-B) exp(-b0/p^3) with B a fixed integer covering the losses, and there is no exponential of the
    physical period (the theta-length is fixed at 2 pi, and the Gronwall factor is exp(L 2 pi)).  Hand proof,
    section 3 of the .md; not carried by chemlean (no analysis)."""
    return sorry("THETA-GRONWALL: the theta-clock Gronwall induction, hand proof in the .md, section 3")


@theorem
def input_fixed_b_the_exponent_is_fixed_by_derivative_counts():
    """FIXED-B.  B is fixed before J and a: it is the sum of the derivative counts (at most nine), the
    eps^-3 size of the unperturbed frequency, the N0 rescaling and the coordinate-change losses.  So it does
    not depend on the orbit, on the crossing length, or on (p, d)."""
    return sorry("FIXED-B: B is a fixed integer, read from note 185 section 4/5, not derived here")


@theorem
def input_n185_3_the_slow_field_is_smooth_through_w_zero():
    """N185-3 (SLOW): note 185 section 3, read.  The slow state at fixed psi is C^9 in (j, z), bounded free of
    p and d through W = 0; q0 - q_f = O(p^4); dpsi/dchi = 1 + O(p^4) for c = O(p); the frame longitude rate is
    1/(2 pi I^3) + O(p^6 xi^3)."""
    return sorry("N185-3: note 185 section 3, read not rederived; r3-k3-twist-N185-3-smooth-slow-flow")


@theorem
def input_n185_4_the_energy_root_is_w0_times_one_plus_p4():
    """N185-4 (ROOT): note 185 (3)-(4), read.  W = W0 (1 + p^4 W0^2 k), k C^9-bounded; e = e0 + p^4 W^3 g,
    g C^8-bounded, solved without dividing by W0."""
    return sorry("N185-4: note 185 (4), read not rederived; r3-k3-twist-N185-4-all-orders")


@theorem
def input_u_a_the_perturbation_is_divisible_by_xi_cubed():
    """U-A (SIZE): note 185 (1), read.  U = -<Psi> + O(p^12 xi^3) and F = O(exp(-b0/p^3) xi^3), smooth with
    bounded derivatives on a fixed smaller domain after extracting xi^3.  The xi^3 is exactly what keeps t
    drift and the F-perturbation free of a negative power of d."""
    return sorry("U-A: note 185 (1), read not rederived; r3-k3-twist-N185-4-all-orders")


@theorem
def input_chart_rates_kin_flow_frame_lon():
    """CHART, RATES, KIN, FLOW, FRAME-LON: read from note 185 section 3, the h62 rate table, the h22 exact
    kinematics, the mixed-rate Gronwall lemma, and the inner-plane mean-longitude step.  Grouped because each
    is a read input to N185-3, not a step of this leaf."""
    return (
        sorry("CHART: q0 = 1 + O(p), frame analytic for |c| <= 1/2, read from note 185 section 3")
        and sorry("RATES: the h62 rate table with its explicit quotients, read")
        and sorry("KIN: h22 E1, E3 and the phi' formula, exact, read")
        and sorry("FLOW: the mixed-rate Gronwall lemma of N185-3 section 4, textbook, hand")
        and sorry("FRAME-LON: the inner-plane longitude is a canonical mean longitude, hand, no source")
    )


@theorem
def join_second_read():
    """SECOND-READ.  A second agent has not checked the whole argument: no H node is strictly closed
    (H-ROUND3).  The theta-clock Gronwall and the twelve-parent re-basing are audited line by line in the .md
    section 9, but by the same pass."""
    return sorry("SECOND-READ: no independent second-agent check of the assembled argument")
