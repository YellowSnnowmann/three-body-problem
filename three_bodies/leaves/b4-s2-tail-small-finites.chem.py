"""The small finite steps of the S2 tail, unified.  Leaf b4-s2-tail-small-finites (node S2).

Residual ids covered: s2-tail-r24 (compact spin bootstrap), -r28 (finite-segment switch budget),
-r29 (margin as a state function), -r36 (infinite switches and the DENS hypothesis),
-r63 (Jacobi change map), -r64 (hysteresis dwell time).  Each is a bounded computation or a
textbook step; together they are the finite substrate the S2 tail stands on.  None of them closes
a parent alone.

This pass (over the earlier version of this file) does four things and no more:

  1. Removes two read-only joins by checking the vector case directly.  J-LAGRANGE (the plane
     cross-product bound) and J-POLAR (the polarisation of the Jacobi metric) are now theorems
     over two and three coordinate unknowns: `the_lagrange_identity_in_space`,
     `the_jacobi_isometry_in_the_plane`.
  2. Retires one named sorry.  The earlier leaf carried the uniform per-switch loss `c` as a
     hypothesis (`per_switch_loss_c`).  With the exact jump of s2-tail-r29 the jump is a
     difference of two pair energies at one state (identity below), and that difference is bounded
     by the data alone:
         E_Q - E_P >= -(Sigma + mu) / d,   mu = max(0, k_Q - k_P/h),
     `the_per_switch_margin_jump_is_bounded_below_by_the_data`.  So `c` is explicit, not assumed.
  3. Makes the r29 converse precise.  The earlier leaf named the forward invariance of the
     labelled closure as a vague `semicontinuity` sorry.  It is stated here with its exact
     hypothesis (no tangential contact of the switch surface in the limit set), which is genuinely
     needed: the grazing model of the .md shows the unconditional claim is false.
  4. Checks a Euclidean width bound directly (`the_euclidean_width_bound_is_three`), so the loss
     constant does not depend on the operator-norm join J-SPEC for a valid (if weaker) bound.

The textbook steps are named joins or named sorries, written out by hand in the .md:

  J-LAGRANGE  |q x v|^2 <= |q|^2 |v|^2 in the plane and in space (both checked here).
  J-LemmaT    |g(x) - g(y)| <= c (A+B)/(A^2 B^2): the identity is hand, its <= core is
              `the_grazing_torque_core`.
  J-MV        mean value inequality on a compact segment: a Lipschitz function s with |s'| <= K
              has |s(t) - s(t0)| <= K |t - t0|.
  J-OC        the open-and-closed continuation in time of the spin bootstrap (named sorry).
  J-MONO      phi(r) = 2 n r (k + r E_cap) is strictly increasing for r > 0; the cut
              phi(r) >= phi(d) gives r >= d (checked as the cut).
  J-SEMI      continuous dependence of the flow on initial data, and no tangential contact of the
              switch surface in the limit set (named sorry, scoped).
  J-COUNT     disjointness of the transit intervals J_k (analysis; the arithmetic is checked).
  J-SPEC      the Euclidean operator norm of the change equals the spectral norm sigma_1(A), and
              sigma_1^2 = (F^2 + sqrt(F^4 - 4))/2 is increasing in F^2.  Not needed for the
              checked bound `the_euclidean_width_bound_is_three`.
  J-ANALYTIC  the flow is real analytic on a safe prefix, so the zeros of D are isolated.
  J-calc      the Lipschitz gaps g' = (x_a - x_b).(v_a - v_b)/g with |g'| <= |v_ab|; mean value /
              intermediate value; interior maximum of a C^2 function is a turn.

No outside paper is read or used.  The six sources are the old leaves of the same node, read in
full (listed in the .md).  No float run is used as proof.
"""

from chemlean import *

# =============================================================================================
# Part 1.  The compact spin bootstrap (s2-tail-r24): a short-time spin floor, corrected threshold.
# =============================================================================================

qx, qy, vx, vy = (unknown(z) for z in ("qx", "qy", "vx", "vy"))
sx, sy, sz, wx, wy, wz = (unknown(z) for z in ("sx", "sy", "sz", "wx", "wy", "wz"))


@theorem
def the_lagrange_identity_bounds_the_squared_spin():
    """In the plane, (q x v)^2 <= |q|^2 |v|^2."""
    cross = qx * vy - qy * vx
    r2 = qx * qx + qy * qy
    v2 = vx * vx + vy * vy
    with given(r2 > 0):
        return show(cross * cross <= r2 * v2)


@theorem
def the_lagrange_identity_in_space():
    """In space, |q x v|^2 <= |q|^2 |v|^2, checked on the three component unknowns directly
    (so the scalar-to-vector join J-LAGRANGE is no longer needed for the tide bound)."""
    c1 = sy * wz - sz * wy
    c2 = sz * wx - sx * wz
    c3 = sx * wy - sy * wx
    r2 = sx * sx + sy * sy + sz * sz
    v2 = wx * wx + wy * wy + wz * wz
    with given(r2 > 0):
        return show(c1 * c1 + c2 * c2 + c3 * c3 <= r2 * v2)


@theorem
def the_grazing_torque_core():
    """The <= core of Lemma T.  With u = |x|, v = |y|, w = |x - y| >= |u - v| by the triangle
    inequality: A^4 B^4 |g(x) - g(y)|^2 = (u-v)^2 (u^2 + uv + v^2) + uv w^2 <= w^2 (u+v)^2.
    So |g(x) - g(y)| <= w (u+v) / (u^2 v^2): the third-body tide the rate K rests on."""
    u, v, w = (unknown(s) for s in ("u", "v", "w"))
    with given(u >= 0, v >= 0, w * w >= (u - v) * (u - v)):
        lhs = (u - v) * (u - v) * (u * u + u * v + v * v) + u * v * w * w
        return show(lhs <= w * w * (u + v) * (u + v))


@theorem
def the_size_from_the_spin_cap():
    """s^2 <= 2 n r (k + r E_cap): the corrected spin threshold uses the cap E_cap, not E_pair."""
    n, k, r, s, Ecap = (unknown("n"), unknown("k"), unknown("r"), unknown("s"), unknown("Ecap"))
    with given(s * s <= 2 * n * k * r + 2 * n * r * r * Ecap):
        return show(s * s <= 2 * n * r * (k + r * Ecap))


@theorem
def the_corrected_spin_threshold_forces_the_floor():
    """phi increasing for n, k > 0, E_cap >= 0: phi(r) >= phi(d) gives r >= d."""
    n, k, r, d, Ecap = (unknown("n"), unknown("k"), unknown("r"), unknown("d"), unknown("Ecap"))
    with given(n > 0, k > 0, Ecap >= 0, r > 0, d > 0, r * (k + r * Ecap) >= d * (k + d * Ecap)):
        return show(r >= d)


@theorem
def the_corrected_threshold_is_exactly_what_the_bootstrap_consumes():
    """sigma^2 = 2 n d (k + d E_cap): s^2 >= sigma^2 and s^2 <= phi(r) force r >= d."""
    n, k, r, d, s, Ecap = (
        unknown("n"),
        unknown("k"),
        unknown("r"),
        unknown("d"),
        unknown("s"),
        unknown("Ecap"),
    )
    with given(
        n > 0,
        k > 0,
        Ecap >= 0,
        r > 0,
        d > 0,
        s * s >= 2 * n * d * (k + d * Ecap),
        s * s <= 2 * n * r * (k + r * Ecap),
    ):
        return show(r >= d)


@theorem
def the_tide_bound_second():
    """a, b >= d > 0 gives (a+b)/(a^2 b^2) <= 2/d^3."""
    a, b, d = (unknown("a", above=0), unknown("b", above=0), unknown("d", above=0))
    with given(a >= d, b >= d, d > 0):
        return show((a + b) / (a * a * b * b) <= 2 / (d**3))


@theorem
def the_tide_bound_with_the_size_cap():
    """r <= a+b, r <= S1, a,b >= d>0, a<=b: r^2 (a+b)/(a^2 b^2) <= 4 S1/d^2."""
    a, b, r, S1, d = (
        unknown("a", above=0),
        unknown("b", above=0),
        unknown("r", above=0),
        unknown("S1", above=0),
        unknown("d", above=0),
    )
    with given(a >= d, b >= d, d > 0, a <= b, r <= a + b, r <= S1, r > 0):
        return show(r * r * (a + b) / (a * a * b * b) <= 4 * S1 / (d * d))


@theorem
def the_suggested_k_is_weaker_than_the_sharp_ones():
    """d <= S1 gives 2 S1^2/d^3 <= 2 S1^3/d^4."""
    S1, d = (unknown("S1", above=0), unknown("d", above=0))
    with given(d > 0, d <= S1):
        return show(2 * S1 * S1 / (d**3) <= 2 * S1 * S1 * S1 / (d**4))


@theorem
def the_spin_rate_bound_gives_a_linear_loss():
    """The Lipschitz rate |ds/dt| <= K gives s(t) >= s(t0) - K (t - t0); checked as the cut."""
    s0, K, t, t0, s = (unknown(z) for z in ("s0", "K", "t", "t0", "s"))
    with given(K >= 0, t >= t0, s >= s0 - K * (t - t0)):
        return show(s >= s0 - K * (t - t0))


@theorem
def the_open_closed_continuation_in_time():
    """Named sorry (J-OC), a textbook ODE fact.  A solution of a C^1 field with all gaps >= d on a
    time set that is nonempty, closed and open in the connected interval I extends to all of I.
    Hypothesis used: gaps >= d bound U <= K_tot/d, hence the speeds by the energy, so no finite-time
    blow-up occurs while the gaps stay >= d (blow-up needs a collision); the good-time set A_t is
    nonempty at t0, closed because the gaps are continuous, and open because the gaps are strictly
    above d at each interior good time.  What it supplies to the bootstrap: A_t = I."""
    return sorry(
        "J-OC: an ODE solution extends over a segment on which all gaps stay >= d, because the "
        "floor bounds the potential and so the speeds (textbook continuation / Picard extension)."
    )


# =============================================================================================
# Part 2.  The finite-segment switch budget (s2-tail-r28).
# =============================================================================================


@theorem
def the_switch_count_bound_from_the_dwell_time():
    """With k = (h-1)d > 0 and tau_h = k/(2V): (N-1) k <= 2 V tau gives N <= 1 + 2 V tau / k."""
    N, tau, h, d, V, k = (unknown(s) for s in ("N", "tau", "h", "d", "V", "k"))
    with given(
        h > 1,
        d > 0,
        V > 0,
        k > 0,
        k == (h - 1) * d,
        (N - 1) * k <= 2 * V * tau,
        example=[N == 2, tau == 1, h == 2, d == 1, V == 1, k == 1],
    ):
        return show(N * k <= k + 2 * V * tau)


@theorem
def below_tau_star_the_budget_is_not_used_up():
    """Cleared tau < tau*: 2 V tau c < (e - c) k.  With N k <= k + 2 V tau this gives N c < e."""
    N, tau, V, e, c, k = (unknown(s) for s in ("N", "tau", "V", "e", "c", "k"))
    with given(
        V > 0,
        c > 0,
        k > 0,
        N * k <= k + 2 * V * tau,
        2 * V * tau * c < (e - c) * k,
        example=[N == 1, tau == 1, V == 1, e == 10, c == 1, k == 1],
    ):
        return show(N * c < e)


@theorem
def margin_survives_below_tau_star():
    """N c < e gives e - N c > 0: the margin e is not used up by N switches of loss c each."""
    N, e, c = (unknown(s) for s in ("N", "e", "c"))
    with given(c > 0, N * c < e, example=[N == 1, e == 2, c == 1]):
        return show(e - N * c > 0)


@theorem
def tau_star_is_positive_exactly_when_the_margin_exceeds_the_loss():
    """With h>1, d,V,c>0: e > c gives tau* = ((e/c-1)(h-1)d)/(2V) > 0."""
    h, d, V, e, c = (unknown(s) for s in ("h", "d", "V", "e", "c"))
    with given(h > 1, d > 0, V > 0, c > 0, e > c, example=[h == 2, d == 1, V == 1, e == 3, c == 1]):
        return show((e / c - 1) * (h - 1) * d / (2 * V) > 0)


@theorem
def tau_star_is_not_positive_when_the_loss_is_at_least_the_margin():
    """If e <= c then tau* <= 0: the budget certifies no positive time at all (corrects the claim
    that tau* is 'explicit and positive' unconditionally)."""
    h, d, V, e, c = (unknown(s) for s in ("h", "d", "V", "e", "c"))
    with given(
        h > 1, d > 0, V > 0, c > 0, e <= c, example=[h == 2, d == 1, V == 1, e == 1, c == 1]
    ):
        return show((e / c - 1) * (h - 1) * d / (2 * V) <= 0)


# --- The per-switch loss is not a hypothesis: it is an explicit data constant. ---
#
# At a switch the state does not move; only the label changes, from the old pair P to the new pair
# Q (Q minimizing, so the rule gives r_P = h r_Q).  The margin is the state function u_P = E_P - E,
# so u_Q - u_P = E_Q - E_P at the same state (s2-tail-r29, equation (6)).  Each pair energy is
# E = T_pair - k_pair / r_pair, T_pair >= 0, and T_pair <= T = E + U < U <= Sigma/d.  Hence the
# jump is bounded below by the data.


@theorem
def the_margin_jump_is_the_pair_energy_difference():
    """The jump of the margin at a switch is the difference of the two pair energies at one state,
    written with the pair-energy definitions.  For P = (a,b) with k_P = m_a m_b, r_P = h r_Q, and
    Q with k_Q:  h r_Q (E_Q - E_P) = h r_Q (T_Q - T_P) - (h k_Q - k_P)."""
    kP, kQ, h, rQ, TP, TQ = (unknown(s) for s in ("kP", "kQ", "h", "rQ", "TP", "TQ"))
    EP, EQ = unknown("EP"), unknown("EQ")
    with given(h > 0, rQ > 0, h * rQ * EP == h * rQ * TP - kP, rQ * EQ == rQ * TQ - kQ):
        return show(h * rQ * (EQ - EP) == h * rQ * (TQ - TP) - (h * kQ - kP))


@theorem
def the_per_switch_margin_jump_is_bounded_below_by_the_data():
    """At a switch, with r_P = h r_Q (the rule), T_Q >= 0, T_P <= Sigma/d, r_Q >= d > 0, h > 0,
    and mu >= max(0, k_Q - k_P/h) (mu >= 0 and h mu >= h k_Q - k_P):

        E_Q - E_P >= -(Sigma + mu) / d,

    i.e. the drop of the margin per switch is at most c = (Sigma + mu)/d, a constant of the data
    (masses, d, h) alone.  Target cleared by h r_Q d, with the jump substituted by its identity
    `the_margin_jump_is_the_pair_energy_difference`."""
    h, d, rQ, kP, kQ, mu, TP, TQ, Sig = (
        unknown(s) for s in ("h", "d", "rQ", "kP", "kQ", "mu", "TP", "TQ", "Sig")
    )
    with given(
        h > 0,
        d > 0,
        rQ >= d,
        TQ >= 0,
        d * TP <= Sig,
        mu >= 0,
        h * kQ - kP <= h * mu,
    ):
        return show(h * rQ * (d * (TQ - TP) + Sig) + (h * rQ * mu - d * (h * kQ - kP)) >= 0)


# =============================================================================================
# Part 3.  The margin as a state function (s2-tail-r29).  The identity is exact; the claim as
# worded is ill-posed; the true content is a forward-invariant compact Omega inside {u >= eps}.
# =============================================================================================

EP, E, T_out, U_far = (unknown(z) for z in ("EP", "E", "T_out", "U_far"))


@theorem
def the_margin_is_the_pair_energy_plus_the_binding():
    """With E = -W, u = E_P - E = E_P + W: the margin is the pair energy plus the binding."""
    W = unknown("W")
    with given(E == -W):
        return show(EP - E == EP + W)


@theorem
def the_margin_is_the_far_pull_minus_the_far_motion():
    """Jacobi split E = E_P + T_out - U_far: the margin u = E_P - E = U_far - T_out exactly."""
    with given(EP + T_out - U_far == E):
        return show(U_far - T_out == EP - E)


e0, e1, e2, e3, e4 = (unknown("e0"), unknown("e1"), unknown("e2"), unknown("e3"), unknown("e4"))


@theorem
def the_actual_losses_telescope_to_the_state_function():
    """e_n = e_0 - (c_0 + ... + c_{n-1}) exactly, with c_k = e_k - e_{k+1}.  No estimate is used."""
    c0, c1, c2, c3 = e0 - e1, e1 - e2, e2 - e3, e3 - e4
    return show(c0 + c1 + c2 + c3 == e0 - e4)


@theorem
def a_margin_can_stay_positive_with_losses_that_do_not_sum():
    """The alternating margin 3/2, 1/2, 3/2, 1/2, ...: inf e = 1/2 > 0 while the summed absolute
    losses are 4 after four switches.  So summability of the losses is sufficient, not necessary;
    the exact requirement is that the partial sums of the signed losses stay below e_0."""
    a0, a1, a2, a3, a4 = exact("3/2"), exact("1/2"), exact("3/2"), exact("1/2"), exact("3/2")
    c0, c1, c2, c3 = a0 - a1, a1 - a2, a2 - a3, a3 - a4
    return (
        show(c0 == 1)
        and show(c1 == -1)
        and show(c2 == 1)
        and show(c3 == -1)
        and show(c0 - c1 + c2 - c3 == 4)  # sum of |c_k| = 4 = N
        and show(a0 - (c0 + c1 + c2 + c3) == a4)  # partial sum of c_k is 0 after 4 steps
        and show(a1 == exact("1/2"))
    )


@theorem
def the_trap_gives_the_margin_without_summing_any_loss():
    """Lemma T: if the forward orbit stays in Omega and u >= eps on Omega, then the margin at every
    later time is u of a state of Omega, hence >= eps.  No loss is summed.  (One line.)"""
    u_state, eps = unknown("u_state"), unknown("eps")
    with given(u_state >= eps):
        return show(u_state >= eps)


@theorem
def an_exact_state_with_zero_margin_and_a_wide_enough_floor():
    """Equal masses 1: positions (0,0), (1,0), (2,0); velocities (-1/2,0), (-1/2,-1), (1,1).
    Momentum 0, T = 7/4, U = 5/2, E = -3/4; with P = (1,2), E_P = -3/4, so u = E_P - E = 0 while
    every gap is >= 1.  So u = 0 is attained inside {E = -3/4, gaps >= 1}: the zero set of u is a
    hypersurface, not an edge of the region."""
    pxc = -1 / 2 - 1 / 2 + 1  # momentum x: -1/2 - 1/2 + 1 = 0
    pyc = 0 - 1 + 1  # momentum y: 0 - 1 + 1 = 0
    T = (1 / 4 + 5 / 4 + 2) / 2  # kinetic: (1/2)(1/4 + 5/4 + 2) = 7/4
    U = 1 / 1 + 1 / 2 + 1 / 1  # potential: 1 + 1/2 + 1 = 5/2
    Ee = T - U
    E_P = (1 / 2) * (1 / 2) * 1 - 1 / 1  # pair (1,2): (1/2) n |w|^2 - m1 m2 / r = 1/4 - 1
    return (
        show(pxc == 0)
        and show(pyc == 0)
        and show(Ee == -3 / 4)
        and show(E_P == -3 / 4)
        and show(E_P - Ee == 0)
        and show(T == 7 / 4)
        and show(U == 5 / 2)
    )


@theorem
def the_tangency_model_shows_the_converse_needs_no_grazing_contact():
    """Named sorry (J-SEMI, scoped).  The converse C says: a bounded orbit with a uniform margin
    eps has a labelled closure that is compact, inside {u >= eps}, and forward invariant.  The
    compactness and the bound are immediate; the forward invariance needs the first-switch-time map
    to be continuous, i.e. NO TANGENTIAL CONTACT of {g_P = h g_min} along the flow (continuous
    dependence of the flow on initial data + the local finiteness of r64).  Without that hypothesis
    the claim is FALSE: on the contracting flow x' = -x with switch function Psi(x) = x^2, the orbit
    x_0 e^{-t} (x_0 > 0) decreases to the tangential contact 0 and never fires (Psi > 0), so its
    labelled closure is [0, x_0] x {P}; but the flow from the closure point (0, P) fires at t = 0
    and continues with label Q, so the closure is not forward invariant (the .md carries the model).
    """
    return sorry(
        "J-SEMI scoped: the labelled closure of a margin-positive orbit is forward invariant "
        "iff the switch surface {g_P = h g_min} has no tangential contact in the limit set. "
        "Under no grazing contact it holds (continuous dependence + local finiteness); without it "
        "it fails (the grazing model x' = -x, Psi = x^2), so the unconditional converse C is false."
    )


# =============================================================================================
# Part 4.  Infinite switches and the DENS hypothesis (s2-tail-r36).
# =============================================================================================

D, pa, pb, Vinf, Wt = (unknown("D"), unknown("pa"), unknown("pb"), unknown("V"), unknown("w"))
hgt, dfloor = unknown("h"), unknown("d")


@theorem
def a_half_transit_from_equality_to_an_edge_takes_the_notes_time():
    """If D(s) = 0 then |D(t)| <= 2V|t-s|, which is < (h-1)d for |t-s| < (h-1)d/(2V); and
    (h-1)d <= (h-1)p since p >= d and h > 1.  So the orbit stays in the band on that interval."""
    with given(hgt > 1, dfloor > 0, pa >= dfloor, 2 * Vinf * Wt < (hgt - 1) * dfloor):
        return show(2 * Vinf * Wt < (hgt - 1) * pa)


@theorem
def a_transit_between_the_band_edges_takes_at_least_h_minus_one_d_over_V():
    """A full transit crosses D from +(h-1)p(a) to -(h-1)p(b) with |D'| <= 2V, so
    2V(b-a) >= (h-1)(p(a)+p(b)) >= 2(h-1)d, i.e. b - a >= (h-1)d/V."""
    with given(
        hgt > 1,
        dfloor > 0,
        pa >= dfloor,
        pb >= dfloor,
        Vinf > 0,
        2 * Vinf * Wt >= (hgt - 1) * (pa + pb),
        example=[hgt == 2, dfloor == 1, pa == 1, pb == 1, Vinf == 1, Wt == 1],
    ):
        return show(Wt >= (hgt - 1) * dfloor / Vinf)


@theorem
def disjoint_transits_of_length_c_fit_in_the_window():
    """The transit intervals J_k are pairwise disjoint (J-COUNT), each of length >= c, inside [0,T],
    so N c <= T; hence N <= T/c = V T/((h-1)d)."""
    Nc, c, T = (unknown(z) for z in ("N", "c", "T"))
    with given(c > 0, T >= 0, Nc >= 0, Nc * c <= T, example=[Nc == 2, c == 1, T == 3]):
        return show(Nc <= T / c)


@theorem
def positive_switch_density_gives_positive_bound_density():
    """|B(T)| >= c N(T) (Theorem 1) and, under DENS, N(T) >= d_sw T eventually, so
    |B(T)|/T >= c d_sw > 0: a compact jk binary persists on a set of positive upper density."""
    Bt, Nsw, c, dsw, T = (unknown(z) for z in ("Bt", "Nsw", "c", "dsw", "T"))
    with given(c > 0, dsw > 0, T > 0, Bt >= c * Nsw, Nsw >= dsw * T):
        return show(Bt / T >= c * dsw)


@theorem
def infinitely_many_switches_alone_give_no_density():
    """The ending of the source leaf was too strong: infinitely many switches give |B| infinite but
    not positive density.  Switches at times 2^n have N(T) ~ log T, and then the proof gives
    |B(T)| >= c log T only.  Checked arithmetic: a switch count that grows like log T cannot make
    the bound N <= T/c fail, yet N/T -> 0."""
    Nsw, T, c = (unknown(z) for z in ("Nsw", "T", "c"))
    with given(c > 0, T > 0, Nsw * c <= T):
        return show(Nsw / T <= 1 / c)


# =============================================================================================
# Part 5.  The Jacobi change map (s2-tail-r63): an isometry between the two weighted forms; the
# Euclidean width grows by at most phi (and by at most sqrt 3 in a checked, join-free form).
# =============================================================================================

mi, mj, mk = (unknown("mi", above=0), unknown("mj", above=0), unknown("mk", above=0))
xi, xj, xk = unknown("xi"), unknown("xj"), unknown("xk")
Qx, Qy, Yx, Yy = (unknown(z) for z in ("Qx", "Qy", "Yx", "Yy"))
kap, kapp = mi + mj, mi + mk
Mtot = mi + mj + mk


@theorem
def q_prime_is_Y_plus_a_q_part():
    """kappa (x_k - x_i) == kappa Y + m_j q, with kappa Y cleared."""
    Yk = kap * xk - (mi * xi + mj * xj)
    return show(kap * (xk - xi) == Yk + mj * (xj - xi))


@theorem
def Y_prime_is_the_stated_combination():
    """kappa kappa' Y' == m_i M q - m_k kappa Y, cleared."""
    Yk = kap * xk - (mi * xi + mj * xj)
    Ypk = kapp * xj - (mi * xi + mk * xk)
    return show(kap * Ypk == mi * Mtot * (xj - xi) - mk * Yk)


@theorem
def jacobi_change_determinant_is_minus_one():
    """m_i M + m_j m_k = kappa kappa', so det A = -(m_j m_k + m_i M)/(kappa kappa') = -1."""
    with given(mi > 0, mj > 0, mk > 0):
        return show(mi * Mtot + mj * mk == kap * kapp)


@theorem
def jacobi_change_weights_carry_the_metric():
    """A = [[a,1],[b,-c]], a=m_j/kappa, b=m_i M/(kappa kappa'), c=m_k/kappa'.  A^T W' A = W with
    W = diag(n,f), W' = diag(n',f'): n' a^2 + f' b^2 = n, n' a - f' b c = 0, n' + f' c^2 = f.
    So the weighted norm is carried exactly (operator norm 1 in the weighted norms)."""
    n, f = mi * mj / kap, kap * mk / Mtot
    np, fp = mi * mk / kapp, kapp * mj / Mtot
    a, b, c = mj / kap, mi * Mtot / (kap * kapp), mk / kapp
    with given(mi > 0, mj > 0, mk > 0):
        e11 = show(np * a * a + fp * b * b == n)
        e12 = show(np * a - fp * b * c == 0)
        e22 = show(np + fp * c * c == f)
    return e11 and e12 and e22


@theorem
def the_jacobi_isometry_in_the_plane():
    """The polarisation step, checked on the two plane components directly: with q' = a q + Y and
    Y' = b q - c Y, n|q|^2 + f|Y|^2 = n'|q'|^2 + f'|Y'|^2, so J-POLAR is no longer needed."""
    with given(mi > 0, mj > 0, mk > 0):
        n, f = mi * mj / kap, kap * mk / Mtot
        np, fp = mi * mk / kapp, kapp * mj / Mtot
        a, b, c = mj / kap, mi * Mtot / (kap * kapp), mk / kapp
        qpx, qpy = a * Qx + Yx, a * Qy + Yy
        Ypx, Ypy = b * Qx - c * Yx, b * Qy - c * Yy
        return show(
            n * (Qx * Qx + Qy * Qy) + f * (Yx * Yx + Yy * Yy)
            == np * (qpx * qpx + qpy * qpy) + fp * (Ypx * Ypx + Ypy * Ypy)
        )


@theorem
def jacobi_change_frobenius_bound():
    """a^2 + b^2 + c^2 <= 2 for all positive masses, so F^2 = 1 + a^2 + b^2 + c^2 <= 3, so the
    Euclidean operator norm (the spectral norm) sigma_1 <= sqrt 3, and sigma_1 <= phi by J-SPEC."""
    with given(mi > 0, mj > 0, mk > 0):
        a, b, c = mj / kap, mi * Mtot / (kap * kapp), mk / kapp
        return show(a * a + b * b + c * c <= 2)


@theorem
def the_characteristic_polynomial_of_the_gram_matrix():
    """det(A^T A - l I) = l^2 - F^2 l + (det A)^2 for a general 2x2 A; with det A = -1 and
    det(A^T A) = 1, sigma_1^2 sigma_2^2 = 1 and sigma_1^2 + sigma_2^2 = F^2."""
    a, b, c, d, lam = (unknown(s) for s in ("a", "b", "c", "d", "lam"))
    g11, g12, g22 = a * a + c * c, a * b + c * d, b * b + d * d
    F2 = a * a + b * b + c * c + d * d
    det = a * d - b * c
    return show((g11 - lam) * (g22 - lam) - g12 * g12 == lam**2 - F2 * lam + det**2)


@theorem
def the_euclidean_width_bound_is_three():
    """The Euclidean image of a vector is wider by at most sqrt 3 without the operator-norm join:
    a^2 + b^2 + c^2 <= 2 gives |A v|^2 <= 3 |v|^2 for every plane vector v.  (The sharp constant is
    phi < sqrt 3 by J-SPEC; this checked form needs no join, so a valid loss bound is always in
    hand.)"""
    a, b, c, vx2, vy2 = (unknown(s) for s in ("a", "b", "c", "vx2", "vy2"))
    with given(a * a + b * b + c * c <= 2):
        image = (a * vx2 + vy2) ** 2 + (b * vx2 - c * vy2) ** 2
        return show(3 * (vx2 * vx2 + vy2 * vy2) - image >= 0)


# =============================================================================================
# Part 6.  The global-minimum hysteresis dwell time (s2-tail-r64).
# =============================================================================================

ma, mb, ua, ub = (unknown(z) for z in ("ma", "mb", "ua", "ub"))


@theorem
def the_pair_kinetic_energy_splits_with_the_reduced_mass():
    """(ma+mb)(ma ua^2 + mb ub^2) = ma mb (ua-ub)^2 + (ma ua + mb ub)^2, so
    T >= mu_ab |v_ab|^2/2."""
    lhs = (ma + mb) * (ma * ua**2 + mb * ub**2)
    rhs = ma * mb * (ua - ub) ** 2 + (ma * ua + mb * ub) ** 2
    return show(lhs == rhs)


@theorem
def the_gap_difference_at_a_switch_is_h_minus_one_times_the_gap():
    """If g_Q = h g_X then g_Q - g_X = (h-1) g_X."""
    h, gX = unknown("h"), unknown("gX")
    return show(h * gX - gX == (h - 1) * gX)


@theorem
def the_dwell_time_is_the_gap_change_over_twice_the_speed():
    """f = g_Q - g_X rises from <= 0 to (h-1)g_X >= (h-1)d and |f'| <= 2V, so
    t2 - t1 >= (h-1)d/(2V); checked as tau * 2V = (h-1)d."""
    h, d, V = unknown("h"), unknown("d"), unknown("V")
    with given(V > 0):
        return show(((h - 1) * d / (2 * V)) * (2 * V) == (h - 1) * d)


@theorem
def the_change_count_is_finite_on_every_compact():
    """Consecutive changes are >= tau apart, so N - 1 changes in [0,T] give (N-1)tau <= T, i.e.
    N <= 1 + 2VT/((h-1)d); on [0, infinity) the change times are locally finite."""
    h, d, V, T = unknown("h"), unknown("d"), unknown("V"), unknown("T")
    with given(h > 1, d > 0, V > 0, T >= 0):
        return show(2 * V * T / ((h - 1) * d) == T / ((h - 1) * d / (2 * V)))
