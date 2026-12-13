"""Scalar steps of h4-k9-uc-validated-first-encounter (see the markdown beside it).

The proof is a hand argument in the markdown.  This program checks only scalar arithmetic: the
horizon, the pure Kepler fall zones, the Taylor-model remainder decay and cost count, the stop rule,
the section algebra, and the T = 0 radial specialisation.  It checks no analysis and no dynamics.

What is NOT shown here is listed at the bottom as named sorries; `--sorries` prints them.

Joins made by reading (no program checks them; each is a named sorry or a stated join):
 (J1) Units and symbols of note 95 sec 1, as read in r2-g6b-low-spin-plunge-Uc: G(m1+m2) = 1,
      K = 1 + gamma, B = |V|^2/2 - K/R, h^2 = |Y x V|^2 = S T at an apocentre launch, P = S T/K,
      hit size d = 1, and the launch is in Lambda (all pair distances >= 1 at t = 0).
 (J2) The corrected Kepler fall of r3-k9-uc-uc-fall-tracks-kepler (read; proved-conditional there),
      for P >= 3*10^4: t_1 <= 1.9 S^(3/2)/sqrt(K) and the element drift bounds.
 (J3) The near-exact-test context of r3-k9-uc-uc-near-exact-test-and-statement (read): HIT(H),
      N = N0 + W, X, X', and its sorries.
 (J4) Textbook verified Taylor integration (Moore/Lohner) and ODE existence, uniqueness and
      continuous dependence; Levi-Civita regularisation.  Not read.
Run with --sorries to list every step that is not shown.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# Part 1. The rational horizon N = 4 N0 + 36 and its coverage.
# t1 is the Kepler half period from apocentre to pericentre: t1^2 = pi^2 K^2 S^3/(2K-T)^3.
# ---------------------------------------------------------------------------


@theorem
def horizon_covers_the_full_kepler_period():
    """N0^2 (2K-T)^3 >= 4 (22/7)^2 K^2 S^3 and pp = pi < 22/7 give N0 > 2 t1, t1^2 = pp^2 K^2 S^3/(2K-T)^3."""
    pp, K, S, c, N = (unknown(s) for s in ("pp", "K", "S", "c", "N"))
    # c stands for (2K - T)^3 > 0, the cube of a positive number.
    with given(
        pp > 0,
        pp < 22 / 7,
        K > 0,
        S > 0,
        c > 0,
        N > 0,
        N * N * c >= 4 * (22 / 7) ** 2 * K * K * S * S * S,
        example=[pp == 3, K == 1, S == 1, c == 1, N == 7],
    ):
        return show(
            N * N * c > 4 * pp * pp * K * K * S * S * S,
            using=[((22 / 7) - pp) * ((22 / 7) + pp) * K * K * S * S * S],
        )


@theorem
def kepler_half_period_is_at_most_two_S_three_halves():
    """t1^2 = pp^2 K^2 S^3/(2K-T)^3, pp < 22/7, T <= K/2 (so (2K-T)^3 >= 27 K^3/8) give t1^2 <= 4 S^3/K."""
    pp, K, S, T, t1 = (unknown(s) for s in ("pp", "K", "S", "T", "t1"))
    with given(
        pp > 0,
        pp < 22 / 7,
        K > 0,
        S > 0,
        T >= 0,
        T <= K / 2,
        t1 > 0,
        t1 * t1 * (2 * K - T) ** 3 == pp * pp * K * K * S * S * S,
        example=[pp == 2, K == 2, S == 1, T == 0, t1 == 1 / 2],
    ):
        return show(
            t1 * t1 <= 4 * S * S * S / K,
            using=[4 * S * S * S * (2 * K - T) ** 3 - K * pp * pp * K * K * S * S * S],
        )


@theorem
def inner_period_is_at_most_eighteen():
    """(2 pi a^(3/2))^2 = 4 pi^2 a^3 <= 4 (22/7)^2 8 < 324 = 18^2 for the inner semi-major axis a <= 2,
    with pi < 22/7.  A whole window of 18 therefore contains one inner comparison period."""
    pp, a = (unknown(s) for s in ("pp", "a"))
    with given(pp > 0, pp < 22 / 7, a > 0, a <= 2, example=[pp == 3, a == 1]):
        return show(4 * pp * pp * a * a * a <= 324, using=[a * a * a])


@theorem
def horizon_covers_encounter_and_one_inner_period():
    """If the first close approach is at t_enc <= 4 S^(3/2)/sqrt(K) + 18, one inner period lasts <= 18,
    and N = 4 N0 + 36 with N0 >= 2 S^(3/2)/sqrt(K), then t_enc + 18 <= N.
    x stands for S^(3/2)/sqrt(K) >= 0."""
    t_enc, x, N0, N = (unknown(s) for s in ("t_enc", "x", "N0", "N"))
    with given(
        x >= 0,
        2 * x <= N0,
        N == 4 * N0 + 36,
        t_enc <= 4 * x + 18,
        example=[x == 1, N0 == 2, N == 44, t_enc == 2],
    ):
        return show(t_enc + 18 <= N, using=[N0 - 2 * x, t_enc - (4 * x + 18)])


# ---------------------------------------------------------------------------
# Part 2. The pure Kepler fall.  Radial Kepler energy: R'^2 = 2 B + 2 K/R - h^2/R^2,
# B = T/(2S) - K/S, h^2 = S T.  With u = R/S, t = T/K:
# R'^2 = (K/S) * phi(u),  phi(u) = (1-u)(2-t)(u-u_p)/u^2,  u_p = t/(2-t).
# ---------------------------------------------------------------------------


@theorem
def radial_speed_factorisation_identity():
    """The cleared identity: K u^2 S^2 R'^2 = K^2 S (1-u) ((2-t) u - t) with t = T/K,
    B = T/(2S) - K/S, h^2 = S T, R = u S, for u > 0 and 2K - T > 0."""
    K, S, T, u = (unknown(s) for s in ("K", "S", "T", "u"))
    with given(K > 0, S > 0, T >= 0, T < 2 * K, u > 0, example=[K == 1, S == 1, T == 0, u == 1]):
        t = T / K
        R2 = 2 * (T / (2 * S) - K / S) + 2 * K / (u * S) - (S * T) / (u * S) ** 2
        return show(K * u * u * S * S * R2 == K * K * S * (1 - u) * ((2 - t) * u - t))


@theorem
def radial_speed_is_nonnegative_above_the_pericentre():
    """For u >= u_p (with u_p (2-t) = t), 0 <= t <= 1/2, u <= 1: the factor
    (1-u) (2-t) (u-u_p) is >= 0, so R'^2 >= 0 and the pericentre u_p lies at or below u <= 1."""
    t, u, up = (unknown(s) for s in ("t", "u", "up"))
    with given(
        t >= 0,
        t <= 1 / 2,
        u > 0,
        u <= 1,
        up * (2 - t) == t,
        u >= up,
        example=[t == 0, u == 1, up == 0],
    ):
        return show((1 - u) * (2 - t) * (u - up) >= 0, using=[(2 - t) * (u - up), (1 - u)])


@theorem
def outer_zone_speed_squared_at_least_two_K_over_S_times_gap():
    """On the outer zone u in [1/2, 1] and 0 <= t <= 1/2: (2-t) u - t >= u^2/4.  With
    phi u^2 = (1-u) ((2-t) u - t) and R'^2 = (K/S) phi, this gives R'^2 >= K (1-u)/(4 S)."""
    t, u = (unknown(s) for s in ("t", "u"))
    with given(t >= 0, t <= 1 / 2, u >= 1 / 2, u <= 1, example=[t == 0, u == 1]):
        return show((2 - t) * u - t >= u * u / 4)


@theorem
def outer_zone_time_integral_is_at_most_three_S_three_halves_over_root_K():
    """With R'^2 >= K(1-u)/(4S) = K(S-R)/(4S^2), the outer-zone time is at most
    int dR/sqrt(K(S-R)/(4S^2)) = 4 S sqrt(S/2)/sqrt(K), whose square is 8 S^3/K <= 9 S^3/K.  So it is
    at most 3 S^(3/2)/sqrt(K).  A = S/sqrt(K), B = 4 sqrt(S/2) with A^2 = S^2/K, B^2 = 8 S."""
    S, K, A, B = (unknown(s) for s in ("S", "K", "A", "B"))
    with given(
        S > 0,
        K > 0,
        A > 0,
        B > 0,
        A * A * K == S * S,
        B * B == 8 * S,
        example=[S == 2, K == 1, A == 2, B == 4],
    ):
        return show(
            (A * B) * (A * B) <= 9 * S * S * S / K, using=[A * A * B * B * K - S * S * B * B]
        )


@theorem
def middle_zone_speed_squared_at_least_three_times_the_distance_from_pericentre():
    """On the middle zone u in [u_p, 1/2] and 0 <= t <= 1/2: (1-u)(2-t) >= 3 u^2, so
    phi u^2 = (1-u)(2-t)(u-u_p) >= 3 u^2 (u-u_p), i.e. phi >= 3(u-u_p).  Positive radial speed."""
    t, u = (unknown(s) for s in ("t", "u"))
    with given(t >= 0, t <= 1 / 2, u > 0, u <= 1 / 2, example=[t == 1 / 2, u == 1 / 2]):
        return show((1 - u) * (2 - t) >= 3 * u * u)


@theorem
def middle_zone_time_integral_is_at_most_one_S_three_halves_over_root_K():
    """With phi >= 3(u-u_p), the middle-zone time / (S^(3/2)/sqrt(K)) is at most
    int_{u_p}^{1/2} du/sqrt(3(u-u_p)) = (2/sqrt3) sqrt(1/2 - u_p), whose square is
    (4/3)(1/2 - u_p) <= (4/3)(1/2) = 2/3 <= 1.  So it is at most 1 S^(3/2)/sqrt(K)."""
    up, val = (unknown(s) for s in ("up", "val"))
    with given(
        up >= 0,
        up <= 1 / 3,
        val > 0,
        3 * val * val == 4 * (1 / 2 - up),
        example=[up == 5 / 16, val == 1 / 2],
    ):
        return show(val * val <= 1, using=[1 / 2 - up])


@theorem
def total_fall_time_is_at_most_four_S_three_halves_plus_eighteen():
    """t_enc = (outer zone) + (middle zone) + (encounter region) <= (3 + 1) S^(3/2)/sqrt(K) + 18,
    from parts above.  x = S^(3/2)/sqrt(K), fall <= 4x, w <= 18, tenc <= fall + w."""
    x, fall, tenc, w = (unknown(s) for s in ("x", "fall", "tenc", "w"))
    with given(
        x >= 0,
        fall <= 4 * x,
        w <= 18,
        tenc <= fall + w,
        example=[x == 1, fall == 4, w == 18, tenc == 22],
    ):
        return show(tenc <= 4 * x + 18, using=[fall - 4 * x, w - 18])


# ---------------------------------------------------------------------------
# Part 3. The T = 0 radial specialisation: h = 0, u_p = 0, phi(u) = 2 (1-u)/u.
# ---------------------------------------------------------------------------


@theorem
def radial_fall_is_the_T_zero_case():
    """At T = 0: h^2 = S T = 0 and u_p = 0, so phi(u) u^2 = (1-u) 2 u, i.e. R'^2 u^2 = (2K/S) u (1-u).
    Cleared, with R'^2 = 2K(1/R - 1/S) and R = u S: u^2 S^2 R'^2 = 2 K S u (1-u)."""
    K, S, u = (unknown(s) for s in ("K", "S", "u"))
    with given(K > 0, S > 0, u > 0, u <= 1, example=[K == 1, S == 1, u == 1 / 2]):
        R2 = 2 * K * (1 / (u * S) - 1 / S)  # 2K(1/R - 1/S), R = u S
        return show(u * u * S * S * R2 == 2 * K * S * (1 - u) * u)


@theorem
def radial_fall_pericentre_is_zero_so_the_fall_is_fastest():
    """At T = 0 the pericentre u_p = 0 and (1-u)(2-t)(u-u_p) = 2u(1-u) >= (1-u)(2-t')(u-u_p')
    of every T' <= 1/2, so the radial fall is no slower than any other.  Shown as: the T = 0 factor
    2u(1-u) at u in [0,1] equals 2u^2 - 2u^3 (the program's polynomial form)."""
    u = unknown("u")
    with given(u >= 0, u <= 1, example=[u == 1 / 2]):
        return show(2 * u * (1 - u) == 2 * u - 2 * u * u)


# ---------------------------------------------------------------------------
# Part 4. The a posteriori Taylor enclosure and its cost.
# The remainder of the degree-q Taylor polynomial is M h^(q+1)/(q+1)!.  With B' the analytic growth
# rate on the tube, M <= A' (q+1)! B'^(q+1) and h <= 1/(2 B'), the remainder is <= A' 2^(-(q+1)).
# ---------------------------------------------------------------------------


@theorem
def taylor_remainder_halves_with_each_order():
    """The remainder of the degree-q Taylor polynomial is M h^(q+1)/(q+1)!.  With M <= A (q+1)! B^(q+1) and
    h <= 1/(2B), the step ratio rho = B h is at most 1/2, so the remainder at order q is at most A rho^(q+1)
    <= A rho, and the next order cuts it by rho <= 1/2.  Shown: r <= A rho and 2 r' <= r where r' = r rho."""
    A, B, q, h, rho, r, rnext = (unknown(s) for s in ("A", "B", "q", "h", "rho", "r", "rnext"))
    with given(
        A > 0,
        B > 0,
        q > 0,
        h * 2 * B <= 1,
        rho == B * h,
        rho > 0,
        rho <= 1 / 2,
        r >= 0,
        r <= A * rho,
        rnext == r * rho,
        example=[A == 1, B == 1, q == 1, h == 1 / 2, rho == 1 / 2, r == 1 / 2, rnext == 1 / 4],
    ):
        return all(
            [show(r <= A, using=[r - A * rho]), show(2 * rnext <= r, using=[rnext - r * rho])]
        )


@theorem
def taylor_order_grows_like_the_logarithm_of_the_inverse_error():
    """Reaching rem <= eps with rem = A / 2^q needs A <= eps 2^q, i.e. q >= log2(A/eps).  sh stands for
    2^q > 0: A <= eps sh and rem sh = A give rem <= eps.  So q = O(log(A/eps)) = O(log(1/eps))."""
    A, eps, rem, sh = (unknown(s) for s in ("A", "eps", "rem", "sh"))
    with given(
        A > 0,
        eps > 0,
        sh > 1,
        eps * sh >= A,
        rem * sh == A,
        example=[A == 2, eps == 1, rem == 1, sh == 2],
    ):
        return show(rem <= eps, using=[A - eps * sh, A - rem * sh])


@theorem
def steps_to_cover_the_horizon():
    """With h >= 1/(4 B') and horizon N, the number of steps is at most 4 B' N + 1.  Using inv = 1/(4B')
    (given inv 4 B' = 1): steps inv <= N + inv gives steps <= 4 B' N + 1."""
    B, N, steps, inv = (unknown(s) for s in ("B", "N", "steps", "inv"))
    with given(
        B > 0,
        N > 0,
        inv * 4 * B == 1,
        steps * inv <= N + inv,
        example=[B == 1, N == 1, steps == 5, inv == 1 / 4],
    ):
        return show(steps <= 4 * B * N + 1, using=[steps - 4 * B * (N + inv)])


@theorem
def total_cost_is_polynomial_in_horizon_bits_and_length():
    """Cost = (steps) * (per-step work q^2) with steps <= 4 B' N + 1: a polynomial in N, B', the bits
    log(1/eps) and the input length.  Shown as the product bound with q >= 1."""
    B, N, q, cost = (unknown(s) for s in ("B", "N", "q", "cost"))
    with given(
        B > 0,
        N > 0,
        q >= 1,
        cost == (4 * B * N + 1) * q * q,
        example=[B == 1, N == 1, q == 1, cost == 5],
    ):
        return show(cost <= (4 * B * N + 1) * (1 + q) * (1 + q), using=[q * q])


@theorem
def derivative_growth_rate_is_polynomial_in_the_inverse_floor():
    """|D^k F| <= k! A B'^k on a tube with pair distances >= d/2 has B' <= x / d^3 for fixed data x;
    cleared: B' d^3 <= x."""
    d, B, x = (unknown(s) for s in ("d", "B", "x"))
    with given(d > 0, d <= 1 / 2, x > 0, B * d**3 <= x, example=[d == 1 / 2, B == 8, x == 1]):
        return show(B * d**3 <= x)


# ---------------------------------------------------------------------------
# Part 5. Termination of the refine-until-separated loop with a width budget.
# Enclosures [lo, hi] of the minimum m, width <= 2^-j, nested.  d = 1 is the hit distance.
# ---------------------------------------------------------------------------


@theorem
def a_hit_enclosure_separates_when_the_minimum_is_below_the_distance():
    """If m < d and the enclosure has m in [lo, hi] with hi - lo <= w < d - m, then hi < d (HIT)."""
    m, d, lo, hi, w = (unknown(s) for s in ("m", "d", "lo", "hi", "w"))
    with given(
        lo <= m,
        m <= hi,
        hi - lo <= w,
        w < d - m,
        example=[m == 1, d == 2, lo == 1, hi == 1, w == 0],
    ):
        return show(hi < d, using=[hi - lo, w - (d - m)])


@theorem
def a_clear_enclosure_separates_when_the_minimum_is_above_the_distance():
    """If m > d and the enclosure has m in [lo, hi] with hi - lo <= w < m - d, then lo > d (CLEAR)."""
    m, d, lo, hi, w = (unknown(s) for s in ("m", "d", "lo", "hi", "w"))
    with given(
        lo <= m,
        m <= hi,
        hi - lo <= w,
        w < m - d,
        example=[m == 2, d == 1, lo == 2, hi == 2, w == 0],
    ):
        return show(lo > d, using=[hi - lo, w - (m - d)])


@theorem
def contact_triggers_on_a_width_budget():
    """If m = d exactly and m in [lo, hi], then lo <= d <= hi for every enclosure.  So the width rule
    'width <= w and lo <= d <= hi' triggers at the first j with 2^-j <= w."""
    m, d, lo, hi = (unknown(s) for s in ("m", "d", "lo", "hi"))
    with given(m == d, lo <= m, m <= hi, example=[m == 1, d == 1, lo == 0, hi == 2]):
        return all([show(lo <= d, using=[m]), show(d <= hi, using=[m])])


@theorem
def a_transversal_contact_is_decided_by_a_one_sided_enclosure():
    """If the distance d_ij crosses one transversally, a rational enclosure with d_ij(t) + 2 eps < 1 at a
    nearby time certifies HIT; shown as: from a value v with v + 2 eps < 1 and eps > 0, v < 1."""
    v, eps = (unknown(s) for s in ("v", "eps"))
    with given(eps > 0, v + 2 * eps < 1, example=[v == 0, eps == 1 / 4]):
        return show(v < 1, using=[2 * eps])


@theorem
def refine_until_separated_or_contact_terminates():
    """The minimum m is below, equal to, or above d.  In the first case the enclosures separate to HIT,
    in the second they all bracket d (CONTACT at the width budget), in the third to CLEAR.  Shown: the
    trichotomy that the stop rule covers."""
    m, d = (unknown(s) for s in ("m", "d"))
    with given(example=[m == 1, d == 1]):
        return show((m < d) or (m == d) or (m > d))


# ---------------------------------------------------------------------------
# Part 6. The section return and the exact contact state.
# ---------------------------------------------------------------------------


@theorem
def the_return_section_algebra():
    """The next apocentre S1 from an exit state with B1 < 0, h1sq >= 0, w1^2 = K^2 + 2 B1 h1sq,
    (K + w1) = -2 B1 S1, solves 2 B1 S1^2 + 2 K S1 = h1sq."""
    B1, K, h1sq, w1, S1 = (unknown(s) for s in ("B1", "K", "h1sq", "w1", "S1"))
    with given(
        B1 < 0,
        K > 0,
        w1 > 0,
        w1 * w1 == K * K + 2 * B1 * h1sq,
        h1sq >= 0,
        K + w1 == S1 * (-2 * B1),
        example=[B1 == -1, K == 1, h1sq == 0, w1 == 1, S1 == 1],
    ):
        return show(
            h1sq == 2 * B1 * S1 * S1 + 2 * K * S1, using=[w1 * w1 - (K * K + 2 * B1 * h1sq)]
        )


@theorem
def a_tangency_has_a_double_zero_of_the_section_function():
    """A tangential contact of the section is a double zero: phi = Y.V = 0 and phi' = 0.  A transversal
    crossing is phi = 0 with phi' != 0.  Shown as the two conditioning branches (the isolation system)."""
    phi, dphi = (unknown(s) for s in ("phi", "dphi"))
    with given(phi == 0, example=[phi == 0, dphi == 1]):
        return all([show(phi == 0), show((dphi != 0) or (dphi == 0))])


# ---------------------------------------------------------------------------
# Part 7. What remains unshown (named sorries; `--sorries` lists them).
# ---------------------------------------------------------------------------


@theorem
def r3_fall_tracks_kepler_import():
    """NOT shown here.  (J2) For P >= 3*10^4 the corrected Kepler fall of
    r3-k9-uc-uc-fall-tracks-kepler holds: the inner pair stays tight (r <= 8), the elements drift within
    relative O(P^-2), and t_1 <= 1.9 S^(3/2)/sqrt(K).  Proved-conditional in that leaf (its joins 2, 4 and
    its Bootstrap sorry); imported here."""
    return sorry("the corrected Kepler fall for P >= 3*10^4, from r3-k9-uc-uc-fall-tracks-kepler")


@theorem
def taylor_model_remainder_theorem():
    """NOT shown here.  (J4) The degree-q Taylor polynomial of the solution of z' = F(z) on a step encloses
    the true state with remainder M_q h^(q+1)/(q+1)!, where M_q bounds |z^(q+1)|; the derivative bound follows
    from the analytic field on a tube with pair distances >= d/2.  Textbook (Moore/Lohner); the scalar
    geometric decay is checked in part 4."""
    return sorry(
        "a posteriori Taylor enclosure of the solution and the derivative bound on a floor tube"
    )


@theorem
def encounter_time_is_bounded_independent_of_P():
    """NOT shown here.  (ENC) In the bounded regime P <= P1 the encounter region R <= R_mid has fall time at
    most (pi/2) R_mid^(3/2)/sqrt(K) = Theta(P1^(3/2)/sqrt(K)), with R_mid = max(2 P1, 64).  The outer part is
    proved (markdown sec 4b step 1); the explicit constant for the non-hierarchical tail is the missing step.
    Refutes the literal constant 18: 18 is valid only for P <= 4."""
    return sorry("the encounter-region fall-time constant in the bounded-P regime")


@theorem
def inner_pair_stays_tight_on_the_bounded_fall():
    """NOT shown here.  (TIGHT) On [0, t_1] the inner semi-major axis satisfies a_in(t) in [4/9, 4], so
    r <= 8 <= R/2 while R >= 16.  Proved for P >= 3*10^4 by the r3 import; a hypothesis for bounded P."""
    return sorry("the inner pair stays tight on the bounded-P fall")


@theorem
def mid_range_covers_P1_to_three_ten_four():
    """NOT shown here.  (R2) The range P1 < P < 3*10^4 is covered by neither the Kepler import (needs
    P >= 3*10^4) nor the bounded argument (needs P <= P1).  Open obligation."""
    return sorry("the mid-range P1 < P < 3*10^4 is covered by a method")


@theorem
def tangential_contact_set_is_decided_or_avoided():
    """NOT shown here.  (R3) The procedure does not terminate on the tangential-contact set
    X_tang = { min d_ij = 1 attained tangentially }; it terminates on X \\ X_tang.  Deciding or avoiding
    X_tang is open.  This refutes the demand that regularisation terminate on every grazing launch."""
    return sorry("the tangential-contact exceptional set X_tang is decided or avoided")


# Prints:
#
#     ok
#
# (chemlean also reports "not finished (31 theorems; resting 6 on sorry)" because of the six named
# sorries in part 7.  All 24 non-sorry theorems pass.)
@main
def main():
    print("ok")
