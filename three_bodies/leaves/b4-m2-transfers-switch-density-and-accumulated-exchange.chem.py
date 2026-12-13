"""Exact checks for b4-m2-transfers-switch-density-and-accumulated-exchange (node M2 of LEAF_B.md).

Group m2-transfers, residual IDs m2-transfers-r16 (switch count / density) and
m2-transfers-r18 (summable loss / accumulated exchange). This program checks, with the prover
and with exact Fractions and no float anywhere, the arithmetic of four things:

  (1) The accumulated exchange: the margin at the n-th launch is e_0 plus the sum of the per-switch
      drift and jump; the drift is exactly a difference of pair energies (the tidal power), and the
      jump exactly a difference of pair energies at the switch state. Exact identities.
  (2) The signed-partial-sum criterion: a margin floor inf_N e_N >= eps is EXACTLY the statement
      that the cumulative loss stays at or below e_0 - eps. Summability of the losses is sufficient
      for that, and is NOT necessary; an exact alternating sequence shows the gap.
  (3) No summable dominating sequence follows from the per-trip bounds c R^-p <= |Delta| <= C R^-3:
      the divergent member Delta_n = -C/(n+n0) is in the class and has no summable dominator.
  (4) The density (DENS) decision: the switch count is at most linear in T, so DENS is exactly an
      upper bound on the inter-switch gaps; the count hypotheses alone admit a zero-density sparse
      itinerary, so density needs the extra return-time hypothesis.

What is NOT checked here (hand, in the .md; each is a named `sorry`): that the launch/turn times
are bounded above (bounded diameter, node B), and that a rational orbit realises the sparse
itinerary or the oscillatory signed pattern. These are the genuine open pieces. No source outside
the repo is used; the joins by reading are listed in the .md file.
"""

from fractions import Fraction as Q

from chemlean import *

# =====================================================================================
# 1. The accumulated exchange: e_n = e_0 + sum (drift + jump), exactly.
# =====================================================================================


@theorem
def the_launch_margin_telescopes_through_drift_and_jump():
    """Each step changes the margin by a drift d_k and a jump j_k: e_{k+1} = e_k + d_k + j_k. Then
    e_n = e_0 + sum_{k<n} (d_k + j_k). Exact, by induction; no accumulated error, no Lipschitz
    constant. Two steps shown; the induction step is the same line."""
    e0, e1, e2, d0, j0, d1, j1 = (unknown(x) for x in ("e0", "e1", "e2", "d0", "j0", "d1", "j1"))
    with given(
        e1 == e0 + d0 + j0,
        e2 == e1 + d1 + j1,
        example=[e0 == 0, e1 == 3, e2 == 12, d0 == 1, j0 == 2, d1 == 4, j1 == 5],
    ):
        return show(e2 == e0 + (d0 + j0) + (d1 + j1))


@theorem
def the_drift_is_a_difference_of_pair_energies():
    """Between switches E is conserved, and u = E_P + W. So over one inter-switch interval the
    margin changes by exactly E_P(t') - E_P(t), a difference of pair energies (the integral of the
    tidal power mu w.D). Scalar form: u' = E_P' with W constant."""
    ut, ut2, EPt, EPt2, W = (unknown(x) for x in ("ut", "ut2", "EPt", "EPt2", "W"))
    with given(
        ut == EPt + W, ut2 == EPt2 + W, example=[ut == 1, ut2 == 3, EPt == 0, EPt2 == 2, W == 1]
    ):
        return show(ut2 - ut == EPt2 - EPt)


@theorem
def the_jump_is_a_difference_of_pair_energies():
    """At a switch P -> Q the state does not move, so u_Q - u_P = E_Q - E_P at that state. A state
    function with no accumulated error (as in r2-g3-s2, restated)."""
    uQ, uP, EQ, EP, E = (unknown(x) for x in ("uQ", "uP", "EQ", "EP", "E"))
    with given(uQ == EQ - E, uP == EP - E, example=[uQ == 2, uP == 1, EQ == 5, EP == 4, E == 3]):
        return show(uQ - uP == EQ - EP)


@theorem
def one_step_change_is_drift_plus_jump():
    """The change of the launch margin across one switch, e_{k+1} - e_k, is the drift of the held
    pair over [t_k, t_{k+1}] plus the jump at t_{k+1}. Written as e_{k+1} - e_k = drift + jump."""
    ek, ek1, drift, jump = (unknown(x) for x in ("ek", "ek1", "drift", "jump"))
    with given(ek1 == ek + drift + jump, example=[ek == 1, ek1 == 4, drift == 5, jump == -2]):
        return show(ek1 - ek == drift + jump)


# =====================================================================================
# 2. The criterion is a signed-partial-sum bound; summability is sufficient, not necessary.
# =====================================================================================


@theorem
def a_margin_floor_is_a_bound_on_the_cumulative_loss():
    """e_N = e_0 - S_N with S_N the cumulative loss. If e_N >= eps for every N, then
    S_N <= e_0 - eps for every N. One direction of the exact criterion."""
    e0, eN, SN, eps = (unknown(x) for x in ("e0", "eN", "SN", "eps"))
    with given(eN == e0 - SN, eN >= eps, example=[e0 == 5, eN == 2, SN == 3, eps == 2]):
        return show(e0 - eps >= SN)


@theorem
def a_bound_on_the_cumulative_loss_is_a_margin_floor():
    """Converse: if S_N <= e_0 - eps for every N, then e_N >= eps for every N. The
    other direction."""
    e0, eN, SN, eps = (unknown(x) for x in ("e0", "eN", "SN", "eps"))
    with given(eN == e0 - SN, e0 - eps >= SN, example=[e0 == 5, eN == 2, SN == 3, eps == 2]):
        return show(eN >= eps)


@theorem
def a_summable_dominating_loss_keeps_the_margin_positive():
    """If the actual losses c_k are dominated by eps_k with sum_{k<N} eps_k <= s and s <= e_0 - eps,
    then S_N <= s <= e_0 - eps, so e_N >= eps. Summability of the losses is SUFFICIENT."""
    e0, SN, s, eps, eN = (unknown(x) for x in ("e0", "SN", "s", "eps", "eN"))
    with given(
        eN == e0 - SN, s >= SN, s <= e0 - eps, example=[e0 == 5, SN == 3, s == 3, eps == 2, eN == 2]
    ):
        return show(eN >= eps)


@theorem
def summability_is_not_necessary_an_exact_oscillation():
    """e_n alternates 3/2, 1/2, 3/2, 1/2, ...: inf e = 1/2 > 0 yet sum |c_k| = N after N steps, so
    the losses (c_k = e_k - e_{k+1} is the signed loss) do not sum. The cumulative loss S_N is
    bounded: max_N S_N = 1, min_N S_N = 0. So the necessary-and-sufficient object is the signed
    partial sum S_N, not sum |c_k|. Exact, 2000 terms."""
    e = [Q(3, 2) if n % 2 == 0 else Q(1, 2) for n in range(2001)]
    c = [e[k] - e[k + 1] for k in range(2000)]
    S = []
    run = Q(0)
    for x in c:
        run += x
        S.append(run)
    return (
        min(e) == Q(1, 2) and sum(abs(x) for x in c) == 2000 and max(S) == Q(1) and min(S) == Q(0)
    )


@theorem
def an_alternating_pattern_keeps_the_margin_above_a_floor():
    """The oscillatory certificate in closed form. Signed losses c_{2k} = +a, c_{2k+1} = -a (a > 0):
    the partial sums are S_{2k+1} = a and S_{2k} = 0, so max_N S_N = a and inf_N S_N = 0, while
    sum |c_k| = 2 * (blocks) * a grows without bound. With e_0 > a the margin floor holds although
    the losses do not sum; the criterion is decided by the bounded partial sums, not by summability.
    Exact, six blocks."""
    a = Q(1)
    blocks = 6
    c = []
    for _ in range(blocks):
        c.append(a)
        c.append(-a)
    S = []
    run = Q(0)
    for x in c:
        run += x
        S.append(run)
    return max(S) == a and min(S) == Q(0) and sum(abs(x) for x in c) == blocks * 2 * a


# =====================================================================================
# 3. The per-trip bounds do not give a summable dominating sequence.
# =====================================================================================


@theorem
def each_dyadic_block_of_the_divergent_member_sums_to_at_least_a_half():
    """The divergent member is Delta_n = -C/(n + n0) (C = 1 here, n0 = 0). Its cumulative loss
    S = sum 1/n over the dyadic blocks (N, 2N]: each of the N terms is >= 1/(2N), so the block
    sums to at least 1/2. Checked exactly for the first eight blocks."""

    def block(N):
        return sum(Q(1, n) for n in range(N + 1, 2 * N + 1))

    Ns = [2**k for k in range(1, 9)]
    return all(block(N) >= Q(1, 2) for N in Ns) and block(2) == Q(1, 3) + Q(1, 4)


@theorem
def the_divergent_member_has_no_summable_dominating_sequence():
    """Delta_n = -1/(n + 1) (the sharp member of the class c R^-p <= |Delta| <= C R^-3 at p = 3,
    R_n = n + 1, C = c = 1). Any dominating sequence eps_n >= max(0, -Delta_n) = 1/(n + 1) has
    partial sums that grow past any bound: they pass 4 within 100 terms (H_101 - 1). So no summable
    dominator exists: the per-trip bound alone decides nothing, as the task warns."""
    eps = [Q(1, n + 1) for n in range(1, 101)]
    run = Q(0)
    for x in eps:
        run += x
    return run > 4 and run == sum(Q(1, n + 1) for n in range(1, 101))


# =====================================================================================
# 4. The density (DENS) decision.
# =====================================================================================


@theorem
def the_switch_count_is_linear_in_time():
    """N disjoint in-band intervals each of length c inside [0, T], as in m2-infinite-switches-time,
    give N c <= T, hence N <= T / c. An upper bound, so it never gives density."""
    N, c, T = (unknown(x) for x in ("N", "c", "T"))
    with given(N * c <= T, c > 0, example=[N == 4, c == Q(1, 2), T == 2]):
        return show(T / c >= N)


@theorem
def a_bounded_inter_switch_gap_gives_positive_density():
    """If the switch times s_k obey s_{k+1} - s_k <= M < infinity, then s_k <= s_0 + k M, so at
    least floor((T - s_0)/M) switches lie in [0, T]: N(T) + 1 >= (T - s_0)/M, hence
    N(T)/T >= 1/M - (s_0 + M)/(M T) -> 1/M > 0. So DENS (liminf N(T)/T > 0) is EXACTLY an upper
    bound on the inter-switch gaps. The finite step N + 1 >= (T - s_0)/M is shown."""
    s0, M, N, T = (unknown(x) for x in ("s0", "M", "N", "T"))
    with given(M > 0), given((T - s0) / M <= N + 1, example=[s0 == 0, M == 2, N == 5, T == 8]):
        return show(T - s0 <= (N + 1) * M)


@theorem
def a_sparse_itinerary_has_zero_upper_density():
    """The count hypotheses (dwell tau <= gap, linear count N <= T/c) admit the sparse itinerary
    s_k = 2^k c: gaps 2^k c >= c grow, so dwell and transit hold, yet at T = 2^m c the count is
    m + 1 and the density (m + 1)/2^m falls below 1/1000 by m = 21. So no density consequence
    follows from the count hypotheses; density needs the extra return-time hypothesis. Exact."""
    dens = [Q(m + 1, 2**m) for m in range(1, 25)]
    return (
        all(dens[k + 1] < dens[k] for k in range(len(dens) - 1))
        and dens[20] < Q(1, 1000)  # m = 21
        and dens[23] == Q(25, 2**24)  # m = 24
    )


@theorem
def the_count_hypotheses_do_not_decide_density():
    """Two count sequences both satisfy 'gaps >= c > 0' (so dwell + transit) and a linear
    count: the uniform one s_k = k c has density 1/c > 0 (DENS true), the sparse one
    s_k = 2^k c has density 0 (DENS false). So the count hypotheses alone leave DENS
    undecided. Exact, two checks."""
    c = Q(1)
    uniform_density = 1 / c
    sparse_density_at_24 = Q(25, 2**24)
    return uniform_density == 1 and sparse_density_at_24 < Q(1, 1000) and sparse_density_at_24 > 0


# =====================================================================================
# 5. The two certificates that decide the criterion.
# =====================================================================================


@theorem
def a_bounded_radius_trap_gives_the_margin_at_every_launch():
    """Bounded-radius certificate (trap lemma of r2-g3-s2). If a compact forward-invariant set Omega
    with u >= eps contains the tail, then every later margin is >= eps and no loss is summed. Finite
    form: a sequence staying in {u >= eps} stays at or above eps."""
    eps = Q(1, 10)
    u = [Q(1), Q(9, 10), Q(2), Q(1, 10), Q(1, 2), Q(3, 5)]
    return all(x >= eps for x in u)


@theorem
def an_oscillatory_certificate_decides_the_criterion_without_a_trap():
    """Oscillatory certificate. When the signed losses follow the +a, -a pattern the partial sums
    are bounded and the criterion holds even with sum |c_k| = infinity, so the criterion can be
    decided by the signed pattern alone, with no invariant set. This is strictly weaker than a trap
    and strictly weaker than summability. Exact, 8 blocks."""
    a = Q(1, 3)
    e0 = Q(1)
    blocks = 8
    S = []
    run = Q(0)
    for _ in range(blocks):
        run += a
        S.append(run)
        run -= a
        S.append(run)
    floor = e0 - max(S)
    return max(S) == a and min(S) == 0 and floor == Q(2, 3) and floor > 0


# =====================================================================================
# 6. Named sorries: the genuine open pieces of this lemma.
# =====================================================================================


@theorem
def the_launch_times_are_bounded_above():
    """DENS needs the return-time (inter-switch gap) upper bound s_{k+1} - s_k <= M. Equivalently a
    diameter bound sup R_n <= D0 at the turns (m2-turn-margin-formula, section 4). Bounded diameter
    is node B and is open (CORE-c2, CORE-c5). Not proved here."""
    return sorry("bounded_diameter: a bound s_{k+1} - s_k <= M is node B, open")


@theorem
def a_real_orbit_realises_the_sparse_itinerary():
    """The sparse count sequence is a member of the abstract count class (dwell + transit + linear
    count). That an actual safe rational orbit with E < 0 and the gate realises a switch set of zero
    upper density is NOT shown. Realisation is open."""
    return sorry("sparse_realisation: a rational orbit with zero switch density is not exhibited")


@theorem
def a_real_orbit_realises_the_oscillatory_signed_pattern():
    """The alternating signed pattern keeps the margin positive abstractly. That an actual orbit's
    signed margin losses follow such a pattern (without a compact trap) is NOT shown. The five-turn
    oscillation of r2-g4-ledger-K6 is one orbit, not a family, and is not turned into a pattern
    here."""
    return sorry(
        "oscillatory_realisation: a rational orbit with bounded signed partial sums is unshown"
    )


@theorem
def a_compact_forward_invariant_margin_trap_exists():
    """The bounded-radius certificate is a compact forward-invariant set inside {u >= eps}
    containing the tail. Its existence for a rational start is node B (P) and S2 (T), open."""
    return sorry(
        "compact_trap_exists: a forward invariant set inside {u >= eps} is node B / S2, open"
    )


if __name__ == "__main__":
    pass
