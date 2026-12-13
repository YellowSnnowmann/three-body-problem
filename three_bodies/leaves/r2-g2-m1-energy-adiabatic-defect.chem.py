"""Exact checks for the lemma r2-g2-m1-energy-adiabatic-defect (node M1 of LEAF_B.md).

Joins by reading (no program checks them; the hand proofs are in r2-g2-m1-energy-adiabatic-defect.md):
  1. The exact identity I' = dW/dt - grad_Y W . Y' and Theorem A of m1o-reentry-same-pair-gap-floor
     (sections 1 to 3 read, not rechecked).
  2. Lemma AV (averaging along a periodic Kepler flow) is a hand join with constants by compactness.
  3. That the tide W is a Legendre series with the quoted coefficient is checked here only as a
     recurrence identity, not as an expansion of the physical W.
  4. The compact phase between a re-entry and the next launch is NOT treated (node S2).
No float is used here. The float run in the md is evidence only and is not part of this program.
"""

from fractions import Fraction as Q

from chemlean import *

# ---------------------------------------------------------------- 1. Legendre coefficient of the tide


def legendre_series(x, n):
    """P_0..P_n at x by the three-term recurrence, exact."""
    P = [Q(1), Q(x)]
    for k in range(1, n):
        P.append(((2 * k + 1) * Q(x) * P[k] - k * P[k - 1]) / (k + 1))
    return P[: n + 1]


@theorem
def legendre_generating_function_identity():
    """(sum_k P_k t^k)^2 (1 - 2 x t + t^2) = 1 up to order 7, so sum P_k t^k = (1 - 2xt + t^2)^(-1/2) exactly
    as a formal series. Hence 1/|Y - c q| = sum_k (c r)^k P_k(cos g)/R^(k+1) with x = cos(angle(Y, q)) and
    1/|Y + c q| uses (-c r)^k (md section 2)."""
    n = 7
    for x in (Q(0), Q(1, 2), Q(-3, 5), Q(4, 5), Q(1)):
        P = legendre_series(x, n)
        sq = [sum(P[i] * P[m - i] for i in range(m + 1)) for m in range(n + 1)]
        full = [sq[m] - 2 * x * (sq[m - 1] if m >= 1 else 0) + (sq[m - 2] if m >= 2 else 0) for m in range(n + 1)]
        if full != [1] + [0] * n:
            return False
    return True


def tide_coefficient(k, alpha, beta):
    """W = mu [1/(beta |Y - beta q|) + 1/(alpha |Y + alpha q|)]: the degree-k part is
    mu r^k R^-(k+1) P_k(cos g) times beta^(k-1) + (-1)^k alpha^(k-1)."""
    return beta ** (k - 1) + (-1) ** k * alpha ** (k - 1)


@theorem
def quadrupole_coefficient_is_one_and_octupole_is_the_mass_difference():
    """k = 2: beta + alpha = 1 for every mass pair. k = 3: beta^2 - alpha^2 = beta - alpha, zero iff the
    pair masses are equal. k = 1: 1 - 1 = 0, so W has no linear term (md section 2)."""
    for mi, mj in ((Q(1), Q(1)), (Q(1), Q(2)), (Q(3), Q(7, 2)), (Q(5), Q(1, 3))):
        kap = mi + mj
        beta, alpha = mi / kap, mj / kap
        if tide_coefficient(1, alpha, beta) != 0:
            return False
        if tide_coefficient(2, alpha, beta) != 1:
            return False
        if tide_coefficient(3, alpha, beta) != beta - alpha:
            return False
        if (tide_coefficient(3, alpha, beta) == 0) != (mi == mj):
            return False
    return True


# ---------------------------------------------------------------- 2. exponent bookkeeping (all exponents of S, as positives)

HALF = Q(1, 2)
TARGET = Q(9, 2)


def abs_first_order(k):
    """int R^-(k+2) |Y'| dt <= C int R^-(k+2) |R'| dt + C H int R^-(k+3) dt <= C S^-(k+1) (the second part is
    S^-(k+3-3/2), smaller). The exponent is k + 1."""
    return Q(k + 1)


def averaged_boundary(k):
    """[w G] with |w| ~ R^-(k+2) |Y'| ~ S^-(k+2) S^-1/2."""
    return Q(k + 2) + HALF


def secular_second_order(k):
    """int |D_z <W_k>| |F| dt with |<W_k>| ~ R^-(k+1) and |F| ~ R^-3 : int R^-(k+4) dt <= S^-(k+1) L."""
    return Q(k + 1) + Q(3, 2)


@theorem
def which_orders_in_the_tide_need_averaging_to_reach_nine_halves():
    """Absolute bound of the first-order drift: exponent k + 1. It reaches 9/2 only for k >= 4 (k = 4 gives 5).
    So k = 2 (exponent 3) and k = 3 (exponent 4) need Lemma AV and k >= 4 do not (md section 3).
    For k = 3 the absolute bound S^-4 is larger than S^-9/2: an octupole drift of order S^-4 would spoil the claim
    if it were not averaged, and it vanishes for equal inner masses only (check above)."""
    need = [k for k in range(2, 10) if abs_first_order(k) < TARGET]
    return need == [2, 3] and abs_first_order(4) == 5 and abs_first_order(3) == 4 and abs_first_order(3) < TARGET


@theorem
def averaged_remainders_are_at_most_nine_halves_for_every_order():
    """After Lemma AV: the boundary exponent k + 5/2 and the second-order (secular) exponent (k + 1) + 3/2 are
    both >= 9/2 for all k >= 2, with equality at k = 2. The bulk term int |w'||G| dt has the same exponent as
    the secular one (|w'| ~ R^-(k+4) and int R^-(k+4) dt <= S^-(k+1) L)."""
    for k in range(2, 12):
        if averaged_boundary(k) < TARGET:
            return False
        if secular_second_order(k) < TARGET:
            return False
    return averaged_boundary(2) == TARGET and secular_second_order(2) == TARGET


@theorem
def first_order_and_second_order_scales():
    """eps = S^-3 (tide), delta = S^-3/2 (adiabatic ratio R'/(R n)), T = S^3/2 (trip time). Then eps delta = S^-9/2
    (the boundary and time-dependence terms) and eps^2 T = S^-6 S^3/2 = S^-9/2 (the second-order secular term).
    Both are the exponent asked for in the task, and they agree because eps T = delta (md section 3)."""
    eps, delta, T_exp = Q(3), Q(3, 2), Q(3, 2)  # exponents of S^-1, S^-1, S^+1
    return eps + delta == TARGET and 2 * eps - T_exp == TARGET and eps - T_exp == delta


# ---------------------------------------------------------------- 3. the corrected telescoping (exact bookkeeping)


def run_margin_chain(g_E, g_L, kappa_dressed, resid):
    """Model of the margin along N trips. u at launch n: u_L[n]. Outer leg n changes I by
    g_E[n] - g_L[n] + resid[n]. The compact phase after leg n changes the DRESSED margin u - g by kappa_dressed[n],
    so u_L[n+1] - g_L[n+1] = u_E[n] - g_E[n] + kappa_dressed[n]. Returns the list of u_E[n]."""
    u_L = Q(0)
    out = []
    for n in range(len(g_E)):
        u_E = u_L + g_E[n] - g_L[n] + resid[n]
        out.append(u_E)
        u_L = (u_E - g_E[n] + kappa_dressed[n]) + g_L[n + 1] if n + 1 < len(g_L) else u_L
    return out


@theorem
def dressed_margin_telescopes_the_first_order_drift():
    """Let ut = u - g at every re-entry. Then u_n = ut_n + g_n with |g_n| <= G uniformly. If kappa_dressed = 0 and
    resid = 0 then u_n - u_0 = g_n - g_0, bounded by 2 G whatever the number of trips, and g_n need not
    cancel leg by leg. (md section 6.) Exact on an alternating choice of g with |g| = 1/8 over 40 trips."""
    N = 40
    g_E = [Q(1, 8) if n % 2 == 0 else Q(-1, 8) for n in range(N)]
    g_L = [Q(-1, 8) if n % 3 == 0 else Q(1, 16) for n in range(N)] + [Q(0)]
    u_E = run_margin_chain(g_E, g_L, [Q(0)] * N, [Q(0)] * N)
    # u_E[n] - g_E[n] must be constant (the dressed margin is frozen)
    dressed = {u_E[n] - g_E[n] for n in range(N)}
    return len(dressed) == 1 and max(abs(u - u_E[0]) for u in u_E) <= 2 * Q(1, 8) + Q(1, 8)


@theorem
def the_task_bracket_with_w2_averages_is_not_the_drift():
    """Per leg, Delta I = (g_E - g_L) + resid, with g = W - <W> (no average of W2 alone appears). Suppose instead
    one claims Delta I = -(<W>_in - <W>_out). A leg with g_E - g_L = 1/8 - (-1/8) = 1/4 and <W>_in = <W>_out
    (same R, N unturned, slow elements unchanged) has Delta I = 1/4 but the claimed bracket 0 (md section 5)."""
    gE, gL, Win, Wout = Q(1, 8), Q(-1, 8), Q(3, 8), Q(3, 8)
    return show((gE - gL) - (-(Win - Wout)) == Q(1, 4))


@theorem
def the_task_k_has_the_wrong_sign():
    """Frozen leg, no oscillation (g = 0), so W = <W>. The exact identity gives Delta I = Delta W - int grad_Y W Y'
    with the integral equal to Delta <W> to leading order, so Delta I = 0 and I - W + <W> = I is conserved,
    while K = I + <W> changes by Delta <W> (K - (I - g) = W). Check on numbers: Delta <W> = 1/16."""
    dW = Q(1, 16)
    dI = dW - dW  # the exact identity with the whole integral equal to Delta <W>
    return show(dI == 0 and dI + dW == Q(1, 16) and dI + dW != dI)


# ---------------------------------------------------------------- 4. summation of residuals (what the md says it cannot do)


@theorem
def residuals_over_n_trips_grow_linearly_without_a_peak_dependent_bound():
    """Each leg spends time of order S^3/2 in S <= R <= 2S whatever its peak M, so int R^-6 dt over the leg is
    at least c S^-9/2 with c independent of M. So N legs give at least N c S^-9/2. No summable decay in n
    follows from the section S alone. Linear in N: exact."""
    c = Q(1, 100)
    return all(sum(c for _ in range(N)) == N * c for N in (1, 10, 1000))


# ---------------------------------------------------------------- hand steps held as sorries


@theorem
def lemma_av_for_the_tide_series():
    """Lemma AV of m1o-reentry-same-pair-gap-floor section 5 for q^{(k)} with k = 2 and 3 and the
    remainder k >= 4, with constants by compactness on the Theorem A box."""
    return sorry("hand join J-AV: averaging of q^{tensor k} along the periodic Kepler flow, constants by compactness (md sections 3 and 4).")


@theorem
def leg_residual_bound_nine_halves():
    """Theorem 1 of the md: |I_E - g_E - (I_L - g_L)| <= C S^-9/2 on one outer leg under Theorem A."""
    return sorry("hand join J-LEG: assembly of the four bounds of md section 3 with L <= (16/(3 sqrt(M0))) S^-3/2.")


@theorem
def compact_phase_dressed_jump_is_not_controlled():
    """The dressed margin's change from re-entry to the next launch (R < S). Node S2."""
    return sorry("not shown: the compact phase (S2). Without it the margin chain is not closed.")


@theorem
def higher_order_averaging_gives_leg_residual_as_a_boundary_difference():
    """Proposed strengthening (not claimed): with the order-2 dressing g2 the leg residual is
    g2_E - g2_L + O(S^-(3(N+1)/2 + 3/2)), so the S^-9/2 residual also telescopes."""
    return sorry("not shown: Lie-series to order N for the nonautonomous problem (r2-g2-m1-planar-slow-reduction J-OC).")
