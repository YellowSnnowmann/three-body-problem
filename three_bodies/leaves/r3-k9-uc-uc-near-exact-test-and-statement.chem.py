"""Scalar steps of r3-k9-uc-uc-near-exact-test-and-statement (see the markdown beside it).

Joins by reading (no program here checks them; each is a named sorry or stated in the markdown):
 (J1) Units and symbols of note 95 sec 1 as read in r2-g6b-low-spin-plunge-Uc: K = 1 + gamma,
      B = |V|^2/2 - K/R, h^2 = |Y x V|^2 = S T at an apocentre launch, P = S T / K.
 (J2) The differential inequality g' <= (2 L + 1) g + delta^2 for the squared gap g between the true
      motion and a computed polygon with defect delta, from the Lipschitz bound of part 3 (hand, md sec 3.2).
 (J3) The bootstrap that keeps every gap >= 1/2 along both paths (hand, md sec 3.3).
 (J4) pi < 22/7 (Archimedes; textbook, not read). It enters only as the hypothesis `pp < 22/7`.
 (J5) Everything about the real orbit after the window, and the cost of a high-order integrator:
      named sorries in part 5.
Run with --sorries to list every step that is not shown.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# Part 1. Outer apsides from the data (B, h, K): the exact output D needs from one pass.
# 2 B R^2 + 2 K R - h^2 = 0 at an apse (Rdot = 0).  w^2 = K^2 + 2 B h^2.
# ---------------------------------------------------------------------------


@theorem
def apse_equation_is_solved_by_the_two_roots():
    """With B < 0, w^2 = K^2 + 2 B h^2: R = (K + w)/(-2B) and R = (K - w)/(-2B) solve 2 B R^2 + 2 K R = h^2."""
    B, h2, K, w = (unknown(s) for s in ("B", "h2", "K", "w"))
    with given(B < 0, K > 0, w * w == K * K + 2 * B * h2, example=[B == -1, h2 == 3 / 2, K == 2, w == 1]):
        ra = (K + w) / (-2 * B)
        rp = (K - w) / (-2 * B)
        return all(
            [
                show(2 * B * ra * ra + 2 * K * ra == h2, using=[w * w]),
                show(2 * B * rp * rp + 2 * K * rp == h2, using=[w * w]),
            ]
        )


@theorem
def the_launch_is_the_apocentre_and_data_return_S():
    """At the launch B = T/(2S) - K/S, h^2 = S T, 0 <= T <= K: w = K - T and the apocentre is S."""
    S, T, K, w = (unknown(s) for s in ("S", "T", "K", "w"))
    with given(S > 0, K > 0, T >= 0, T <= K, w == K - T, example=[S == 4, T == 1, K == 2, w == 1]):
        B = T / (2 * S) - K / S
        h2 = S * T
        return all(
            [
                show(w * w == K * K + 2 * B * h2),
                show((K + w) / (-2 * B) == S, using=[w]),
            ]
        )


@theorem
def apocentre_section_data_S1_T1_equal_S1_B1():
    """On the apocentre section, T1 = 2 S1 B1 + 2 K with B1 = T1/(2 S1) - K/S1. So (S1, T1) and (S1, B1)
    carry the same information, and the return map sends launch data to launch data of the same kind."""
    S1, T1, K = (unknown(s) for s in ("S1", "T1", "K"))
    with given(S1 > 0, example=[S1 == 4, T1 == 1, K == 2]):
        B1 = T1 / (2 * S1) - K / S1
        return show(2 * S1 * B1 + 2 * K == T1)


@theorem
def apocentre_exists_iff_outer_binding_is_negative_at_the_return():
    """At an apse with h^2 > 0: 2 B R^2 + 2 K R = h^2 has a root R > 0 with the slope 4 B R + 2 K < 0
    (a maximum of R) only if B < 0. Shown: 4 B R + 2 K < 0 and R > 0, K > 0 force B < 0."""
    B, R, K = (unknown(s) for s in ("B", "R", "K"))
    with given(R > 0, K > 0, 4 * B * R + 2 * K < 0, example=[B == -1, R == 1, K == 1]):
        return show(B < 0, using=[R])


@theorem
def half_period_squared_in_terms_of_B():
    """Outer half period pi K/(-2B)^(3/2) satisfies (half)^2 = pi^2 K^2 S^3/(2K-T)^3 when -2B = (2K-T)/S."""
    pp, K, S, T, m = (unknown(s) for s in ("pp", "K", "S", "T", "m"))
    with given(S > 0, K > 0, 2 * K - T > 0, m * S == 2 * K - T, example=[S == 2, K == 1, T == 0, m == 1]):
        return show(pp * pp * K * K / (m * m * m) == pp * pp * K * K * S * S * S / (2 * K - T) ** 3, using=[m * S])


# ---------------------------------------------------------------------------
# Part 2. The window.  A window "t1 + O(1)" with t1 the Kepler time is ill-posed; a rational horizon
# N with N^2 (2K - T)^3 >= 4 (22/7)^2 K^2 S^3 covers the full Kepler period 2 t1 and is O(S^(3/2)).
# ---------------------------------------------------------------------------


@theorem
def relative_error_in_t1_gives_an_unbounded_shift():
    """If t1^2 >= 9 S^3/(8K) and eps^2 S^3 >= 8K/9 then (eps t1)^2 >= 1."""
    t1, eps, S, K = (unknown(s) for s in ("t1", "eps", "S", "K"))
    with given(K > 0, S > 0, eps > 0, t1 > 0, 8 * K * t1 * t1 >= 9 * S * S * S, 9 * eps * eps * S * S * S >= 8 * K,
               example=[t1 == 3, eps == 1, S == 1, K == 1]):
        return show(8 * K * (eps * t1) ** 2 >= 8 * K, using=[eps * eps * (8 * K * t1 * t1 - 9 * S * S * S)])


@theorem
def relative_error_P_minus_two_shifts_by_more_than_one():
    """With eps = 1/P^2: if P^4 <= S^2 and S >= K then eps^2 S^3 = S^3/P^4 >= S >= 8K/9."""
    P, S, K = (unknown(s) for s in ("P", "S", "K"))
    with given(P > 0, S > 0, K > 0, P * P * P * P <= S * S, S >= K, example=[P == 1, S == 2, K == 1]):
        return show(S * S * S / (P * P * P * P) >= 8 * K / 9, using=[S * S * S, P * P * P * P])


@theorem
def horizon_covers_the_full_kepler_period():
    """Let pp stand for pi, with 0 < pp < 22/7 (join J4). If the whole number N > 0 has
    N^2 (2K - T)^3 >= 4 (22/7)^2 K^2 S^3, then N^2 (2K - T)^3 > 4 pp^2 K^2 S^3, that is N > 2 t1."""
    pp, K, S, T, N, c = (unknown(s) for s in ("pp", "K", "S", "T", "N", "c"))
    # c stands for (2K - T)^3 > 0, the cube of a positive number.
    with given(pp > 0, pp < 22 / 7, K > 0, S > 0, c > 0, N > 0,
               N * N * c >= 4 * (22 / 7) ** 2 * K * K * S * S * S,
               example=[pp == 3, K == 1, S == 1, c == 1, N == 7, T == 1]):
        return show(N * N * c > 4 * pp * pp * K * K * S * S * S,
                    using=[((22 / 7) - pp) * ((22 / 7) + pp) * K * K * S * S * S])


@theorem
def least_horizon_is_order_S_three_halves():
    """If N is the least such whole number, (N - 1)^2 (2K - T)^3 < 4 (22/7)^2 K^2 S^3. With T <= K/2,
    (2K - T)^3 >= 27 K^3 / 8, so (N - 1)^2 < (32/27) (22/7)^2 S^3 / K: N = O(S^(3/2) / sqrt(K))."""
    K, S, c, n = (unknown(s) for s in ("K", "S", "c", "n"))
    # n stands for N - 1 >= 0 and c for (2K - T)^3.
    with given(K > 0, S > 0, n >= 0, 8 * c >= 27 * K * K * K,
               n * n * c < 4 * (22 / 7) ** 2 * K * K * S * S * S,
               example=[K == 1, S == 1, c == 4, n == 1]):
        return show(n * n * K < (32 / 27) * (22 / 7) ** 2 * S * S * S,
                    using=[n * n * (8 * c - 27 * K * K * K)])


# ---------------------------------------------------------------------------
# Part 3. A certified polygon (Euler, with rounding) and its a posteriori bound.
# Norm: |z| = max over bodies of max(|x_i|, |v_i|).  g = squared gap between the true state and the polygon.
# ---------------------------------------------------------------------------


@theorem
def block_row_sum_of_the_acceleration_jacobian():
    """Row i of the Jacobian of a_i = sum_{j != i} m_j (x_j - x_i)/d_ij^3: each off-diagonal block has norm
    <= 2 m_k / d^3, and the diagonal block is minus their sum. The block row sum is 4 (M - m_i) / d^3 <= 4 M / d^3."""
    M, mi, So = (unknown(s) for s in ("M", "mi", "So"))
    with given(mi > 0, M > 0, So == M - mi, example=[M == 3, mi == 1, So == 2]):
        return all(
            [
                show(2 * So + 2 * So == 4 * (M - mi), using=[So]),
                show(4 * (M - mi) <= 4 * M),
            ]
        )


@theorem
def lipschitz_constant_at_gaps_one_half():
    """With every gap d >= 1/2, 4 M / d^3 <= 32 M. So L = max(1, 32 M) bounds the field's Lipschitz constant."""
    M, d = (unknown(s) for s in ("M", "d"))
    with given(M > 0, d >= 1 / 2, example=[M == 1, d == 1]):
        return show(4 * M / (d * d * d) <= 32 * M, using=[d * d * d >= 1 / 8])


@theorem
def euler_step_defect():
    """On a polygon step z~(t) = z_k + (t - t_k) s, 0 <= t - t_k = tau <= h: the defect |s - F(z~(t))| is at most
    r + L h |s|, where r >= |s - F(z_k)| (rounding and the root in F) and |F(z_k) - F(z~(t))| <= L tau |s|."""
    a, b, r, L, tau, h, s, D = (unknown(x) for x in ("a", "b", "r", "L", "tau", "h", "s", "D"))
    # a = |s - F(z_k)|, b = |F(z_k) - F(z~(t))|, D = |s - F(z~(t))| <= a + b by the triangle inequality.
    with given(a <= r, b <= L * tau * s, tau <= h, L > 0, s >= 0, D <= a + b,
               example=[a == 0, b == 0, r == 0, L == 1, tau == 0, h == 1, s == 0, D == 0]):
        return show(D <= r + L * h * s, using=[L * s * (h - tau)])


@theorem
def defect_enters_the_squared_gap_as_a_constant():
    """If g' <= 2 L g + 2 q delta with q = sqrt(g) >= 0 (Cauchy-Schwarz on <gap, defect>), then
    g' <= (2 L + 1) g + delta^2, from 2 q delta <= q^2 + delta^2."""
    gp, L, q, dl = (unknown(s) for s in ("gp", "L", "q", "dl"))
    with given(L > 0, q >= 0, gp <= 2 * L * q * q + 2 * q * dl, example=[gp == 0, L == 1, q == 0, dl == 0]):
        return show(gp <= (2 * L + 1) * q * q + dl * dl, using=[(q - dl) ** 2])


_gap, _gap_rate = unknown("g"), unknown("g'")
_bend = unknown("g''")
_rate_cap = unknown("Kg", above=0)
_push = unknown("c", above=0)
_clock, _start = unknown("t"), unknown("a", above=0)
_growth, _added = unknown("E"), unknown("W")
_paths = [(_gap, _gap_rate), (_gap_rate, _bend), (_clock, 1)]
_all = [*_paths, (_growth, _rate_cap * _growth), (_added, _push * _growth)]
_grows = [_gap_rate <= _rate_cap * _gap + _push]
_short = [2 * _rate_cap * _clock <= 1]


@theorem
def the_squared_gap_obeys_gronwall():
    """If g starts below a and g' <= Kg g + c, then g < a E + W, with E' = Kg E and W' = c E (Gronwall)."""
    return gronwall(
        _gap,
        _paths,
        grows_by=_rate_cap,
        adds=_push,
        starts_below=_start,
        growth=_growth,
        total=_added,
        throughout=_grows,
    )


@theorem
def the_growth_is_at_most_two_for_a_while():
    """While 2 Kg t <= 1, E is at most 2, as E (1 - Kg t) never rises above 1."""
    soon = 1 - _rate_cap * _clock
    return lasts(
        [(_clock, 1), (_growth, _rate_cap * _growth)],
        always=[_growth > 0],
        never_falls=[_rate_cap * _clock >= 0, 1 - _growth * soon >= 0],
        throughout=_short,
        so=[_growth <= 2],
    )


@theorem
def the_added_part_is_at_most_two_c_t():
    """While E <= 2 and t >= 0, W <= 2 c t, as 2 c t - W never falls."""
    return lasts(
        [(_clock, 1), (_growth, _rate_cap * _growth), (_added, _push * _growth)],
        always=[],
        never_falls=[_clock >= 0, 2 * _push * _clock - _added >= 0],
        throughout=[_growth <= 2],
    )


@theorem
def over_one_span_the_gap_is_at_most_twice_plus_c_over_Kg():
    """From g below a, g stays below 2 a + c / Kg up to t = 1 / (2 Kg)."""
    return joined(
        [the_squared_gap_obeys_gronwall, the_growth_is_at_most_two_for_a_while, the_added_part_is_at_most_two_c_t],
        _all,
        start=[_clock == 0, _growth == 1, _added == 0, _gap < _start],
        throughout=[*_grows, *_short],
        always=[_gap < 2 * _start + _push / _rate_cap],
    )


@theorem
def over_n_spans_the_gap_is_at_most_2_to_the_n_times_a_plus_c_over_Kg():
    """If each span sends a bound b to 2 b + c/Kg, then after n spans b + c/Kg <= 2^n (a + c/Kg)."""
    bound, share = unknown("bound"), unknown("2^n")
    now, later = unknown("g now"), unknown("g next")
    first, extra = unknown("a", above=0), unknown("e", above=0)
    # extra stands for c / Kg.
    return repeats(
        [(now, later), (bound, 2 * bound + extra), (share, 2 * share)],
        start=[(now, first), (bound, first), (share, 1)],
        keeps=[now <= bound, bound + extra <= share * (first + extra), share >= 1],
        new=[later],
        each=[later <= 2 * bound + extra],
    )


@theorem
def bits_needed_for_a_clear_or_hit_certificate():
    """If the start error a and c/Kg satisfy a + c/Kg <= nu, and 2^n nu <= eps^2 (2^n <= Q), then the
    bound 2^n (a + c/Kg) on the squared gap is at most eps^2: every node is within eps."""
    a, e, nu, Q, eps = (unknown(s) for s in ("a", "e", "nu", "Q", "eps"))
    with given(a >= 0, e >= 0, Q > 0, a + e <= nu, Q * nu <= eps * eps,
               example=[a == 0, e == 0, nu == 0, Q == 1, eps == 1]):
        return show(Q * (a + e) <= eps * eps, using=[Q * (nu - a - e)])


@theorem
def clear_and_hit_certificates():
    """With |d - dt| <= 2 eps: dt - 2 eps > 1 gives d > 1 (clear), and dt + 2 eps < 1 gives d < 1 (hit)."""
    d, dt, eps = (unknown(s) for s in ("d", "dt", "eps"))
    with given(eps >= 0, d - dt <= 2 * eps, dt - d <= 2 * eps, example=[d == 1, dt == 1, eps == 0]):
        return all(
            [
                show(dt - 2 * eps <= d, using=[dt - d]),
                show(d <= dt + 2 * eps, using=[d - dt]),
            ]
        )


@theorem
def a_grazing_distance_has_no_certificate():
    """If the true least distance m is exactly 1 and |m - mt| <= 2 eps, then neither mt - 2 eps > 1 (clear)
    nor mt + 2 eps < 1 (hit) can hold: mt - 2 eps <= 1 <= mt + 2 eps, for every eps >= 0."""
    m, mt, eps = (unknown(s) for s in ("m", "mt", "eps"))
    with given(m == 1, eps >= 0, m - mt <= 2 * eps, mt - m <= 2 * eps, example=[m == 1, mt == 1, eps == 0]):
        return all([show(mt - 2 * eps <= 1, using=[m]), show(mt + 2 * eps >= 1, using=[m])])


@theorem
def a_hit_has_a_margin_before_any_collision():
    """If some distance falls below 1, take the first time it reaches v = max(3/4, (1 + dmin)/2) < 1.
    Up to then every gap is >= v >= 3/4 > 1/2, and the margin 1 - v is > 0. Shown: v < 1 and v >= 3/4."""
    dmin, v = (unknown(s) for s in ("dmin", "v"))
    with given(dmin >= 0, dmin < 1, v >= 3 / 4, v >= (1 + dmin) / 2, (v - 3 / 4) * (v - (1 + dmin) / 2) == 0,
               example=[dmin == 0, v == 3 / 4]):
        return all([show(v < 1, using=[(v - 3 / 4) * (v - (1 + dmin) / 2)]), show(v > 1 / 2)])


@theorem
def speed_bound_from_energy_when_gaps_are_at_least_three_quarters():
    """Kinetic energy = E_tot + U with U <= sum m_i m_j / d_ij <= (4/3) sum m_i m_j when all d >= 3/4."""
    KE, E, U, Ssum = (unknown(s) for s in ("KE", "E", "U", "Ssum"))
    with given(KE + (-U) == E, U >= 0, U <= 4 * Ssum / 3, example=[KE == 1, E == 0, U == 1, Ssum == 1]):
        return show(KE <= E + 4 * Ssum / 3, using=[U])


# ---------------------------------------------------------------------------
# Part 4. The return map: an exit state on the section gives the new apocentre.
# ---------------------------------------------------------------------------


@theorem
def the_new_apocentre_is_the_larger_root():
    """With B1 < 0, w1^2 = K^2 + 2 B1 h1^2, w1 >= 0: S1 = (K + w1)/(-2 B1) >= (K - w1)/(-2 B1). Equal iff w1 = 0."""
    B1, K, w1 = (unknown(s) for s in ("B1", "K", "w1"))
    with given(B1 < 0, K > 0, w1 >= 0, example=[B1 == -1, K == 1, w1 == 0]):
        return show((K + w1) / (-2 * B1) - (K - w1) / (-2 * B1) == w1 / (-B1))


@theorem
def a_larger_binding_gives_a_larger_apocentre_bound():
    """S1 <= K/(-B1) (both roots sum to K/(-B1) and are >= 0). So -B1 >= K / Smax forces S1 <= Smax."""
    S1, B1, K, Smax = (unknown(s) for s in ("S1", "B1", "K", "Smax"))
    with given(B1 < 0, K > 0, Smax > 0, S1 >= 0, S1 * (-B1) <= K, -B1 * Smax >= K,
               example=[S1 == 1, B1 == -1, K == 1, Smax == 1]):
        return show(S1 <= Smax, using=[S1 * (-B1 * Smax - K), Smax * (K - S1 * (-B1))])


# ---------------------------------------------------------------------------
# Part 5. Named steps that are not shown.
# ---------------------------------------------------------------------------


@theorem
def high_order_integrator_cost_is_polynomial():
    """NOT shown (textbook, not read). A Taylor method of order q on steps h <= 1/(8 L), with dyadic rounding,
    reaches defect 2^(-b) after q = O(b) terms and O(L N) steps, so the clear-or-hit decision on [0, N] costs a
    polynomial in N, b and the input length. Only the COST of Theorem A rests on it; decidability uses the polygon."""
    return sorry("verified Taylor integrator for the planar three-body field: polynomial cost in N and the bits")


@theorem
def first_pericentre_pass_lies_inside_the_horizon():
    """NOT shown. For a launch in Lambda with no hit before, the first turning time tau_c (Y.V changes sign)
    satisfies tau_c + W <= N, the rational horizon of part 2. For P >= P0 it is the time part of the
    fall-tracking leaf; for P <= P0 it also needs the arrival time when the hierarchy fails at pericentre.
    It gives HIT1 its meaning ('a hit in the first pass'); the decision of Theorem A does not use it."""
    return sorry("the first pericentre pass ends before the rational horizon N >= 2 t1 + W")


@theorem
def rational_launches_avoid_the_exceptional_set():
    """OPEN (may be false). No rational launch in Lambda has min_{[0, N]} min d_ij = 1 exactly (grazing), and none
    has a double zero of Y.V before its first return. With it, HIT1 is decidable on every rational launch."""
    return sorry("no rational launch grazes distance one or touches the apocentre section tangentially")


@theorem
def escape_certificate_from_the_apocentre_section_state():
    """NOT shown. From a computed exit state with B1 > 0 and the hierarchy holding, positive-speed escape of the
    third body is certified (F2). Needs a Lyapunov argument for the outer motion with the tidal field."""
    return sorry("certificate for positive-speed escape from an exit state, with tidal control")


@theorem
def kepler_map_decision_problem_O3():
    """OPEN, named not solved (KM). Given the first-return map Phi on apocentre-section data, decide which of:
    a hit at some passage, positive-speed escape, compact motion, or none of these, holds. The Kepler map is a
    model of Phi, not Phi."""
    return sorry("decision on the sequence of returns of the exact first-return map (part of O3 of the tree)")
