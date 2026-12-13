"""Leaf b4-m2-transfers-a5-section-floor.

Group m2-transfers. Residual ids m2-transfers-r11 (the section constant delta) and
m2-transfers-r21 (the hysteresis dwell time and switch count). Serves node M2 / S2 of
LEAF_B.md, in the mechanical-sandwich strategy.

G = 1 unless written. Masses m_a > 0. Sigma = m1 m2 + m1 m3 + m2 m3. E = -W < 0.
b0 = Sigma / W. delta = min over ordered pairs (a, b) of m_a / (m_a + m_b), which equals
min over pairs a < b of min(m_a, m_b) / (m_a + m_b).

WHAT THIS PROGRAM CHECKS (exact algebra, rate invariants by `lasts`, and the algebraic
core of the Lipschitz bound):
  * delta is a positive mass ratio in (0, 1/2], so it is positive on every level and
    past S1 (the r11 content);
  * the section S = max(S1, 6 b0, 2 b0 / delta) is positive and finite from the data,
    and so is the combined section that also carries B3's own threshold S* finite;
  * the far-body geometry algebra: with the two triangle-inequality bounds taken as
    hypotheses, R_{k'} >= D - b0 and R_i <= b0 + (1 - delta) D, hence R_{k'} > R_i;
  * the energy inequality gmin <= b0 is an upper bound, never a positive distance floor;
  * the speed constant V^2 = 2 Sigma / (d mu_min), and |u_ab|^2 <= V^2 for every pair
    from mu_ab >= mu_min;
  * THE ALGEBRAIC CORE OF THE LIPSCHITZ BOUND: with the chain rule g g' = q.u taken as
    a hypothesis, Cauchy-Schwarz (q.u)^2 <= |q|^2 |u|^2, the square-to-band step and one
    division give -V <= g' <= V whenever |u| <= V. This was a bare `given` before;
  * the gap difference f = gQ - gX changes at most at rate 2V, so by `lasts` the clock
    2 V t - f never falls;
  * the dwell tau_h = (h-1) d / (2V) and the count N <= 1 + 2 V T / ((h-1) d);
  * the t = 0 change is only an inequality.

WHAT IT DOES NOT CHECK (hand or read joins, listed in the .md):
  * J-chain: g = |q| is differentiable where q != 0 and g g' = q.u (the chain rule);
  * J-triangle: the two triangle inequalities |x_{k'} - c_ij| >= r_{k'i} - (m_j/mu) r_ij
    and |x_i - c_{jk'}| <= r_ij + share r_{jk'};
  * J-energy: the Lagrange identity |u_ab|^2 <= 2 U / mu_ab and U <= Sigma / d;
  * J-ivt: the intermediate-value first-change existence (well posedness of the rule),
    which the dwell bound does not use;
  * J-b4: B4's delta is this mass ratio, and at a turn the far body is the third body of
    the strictly nearest pair;
  * J-start: the `lasts` rate invariant is proved conditional on f(t_1) <= 0 at the
    start, which is the hypothesis that Q is minimal at t_1;
  * J-flow: with no collision the strict order R_{k'} > R_i, R_j persists on a
    neighbourhood, so the far-body identification Rmax = R_{k'} is locally constant in
    time; the symmetric case (largest gap r_{k'j}) is the relabelling i <-> j;
  * J-b3: B3 Theorem F, the reduction of the admission test to the bounded-window gap
    floor; inherited below as the named sorry `b3_admission_reduces_to_the_window_floor`.

No float is used anywhere. See the .md for the honest status.
"""

from chemlean import *

# ============================================================ PART 1. THE SECTION

# --- delta is a positive, dimensionless mass ratio ---


@theorem
def delta_is_a_positive_mass_ratio():
    """For one unordered pair {i,j}, the two ordered ratios m_i/(m_i+m_j) and
    m_j/(m_i+m_j) are both > 0 and sum to 1, so their minimum is > 0 and <= 1/2. The
    minimum over the three pairs is therefore the explicit mass ratio
    delta = min_{a<b} min(m_a,m_b)/(m_a+m_b), in (0, 1/2]. It is a positive rational
    fixed by the masses, independent of the level W and of S1."""
    mi, mj = (unknown(n) for n in ("mi", "mj"))
    with given(mi > 0, mj > 0, example=[mi == 2, mj == 1]):
        ri = mi / (mi + mj)
        rj = mj / (mi + mj)
        a1 = show(ri > 0)
        a2 = show(rj > 0)
        a3 = show(ri + rj == 1)
        a4 = show(min(ri, rj) > 0)
        a5 = show(min(ri, rj) <= 1 / 2)
    return a1 and a2 and a3 and a4 and a5


@theorem
def the_section_is_positive_and_finite():
    """b0 = Sigma / W with W > 0 and Sigma > 0, so b0 > 0 and 2 b0 / delta > 0 for
    delta > 0, and 6 b0 > 0. With S1 > 0, the section S = max(S1, 6 b0, 2 b0/delta) is
    positive, is at least each of its three arguments, and involves no hit distance d and
    no all-time gap floor. Every term is a fixed rational number."""
    W, Sig, dl, S1 = (unknown(n) for n in ("W", "Sigma", "delta", "S1"))
    with given(W > 0, Sig > 0, dl > 0, S1 > 0, example=[W == 1, Sig == 3, dl == 1 / 4, S1 == 8]):
        b0 = Sig / W
        S = max(S1, 6 * b0, 2 * b0 / dl)
        a1 = show(b0 > 0)
        a2 = show(2 * b0 / dl > 0)
        a3 = show(6 * b0 > 0)
        a4 = show(S > 0)
        a5 = show(S >= S1)
        a6 = show(6 * b0 <= S)
        a7 = show(2 * b0 / dl <= S)
    return a1 and a2 and a3 and a4 and a5 and a6 and a7


@theorem
def the_combined_section_is_finite():
    """B3 Theorem F needs its own section threshold S* (finite, but a different constant
    from max(S1, 6 b0, 2 b0/delta)). A finite section that serves BOTH the far-body
    geometry (needs >= 2 b0/delta) and B3 (needs >= S*) is
    S_tot = max(S1, 6 b0, 2 b0/delta, S*). With W, Sigma, delta, S1 > 0 and S* >= 0 this
    is positive, finite from the data, and at least each argument. So the finite section
    the task asks for exists; the point of this theorem is that B3's threshold is a
    separate finite constant that the section alone does not supply."""
    W, Sig, dl, S1, Sstar = (unknown(n) for n in ("W", "Sigma", "delta", "S1", "Sstar"))
    with given(
        W > 0,
        Sig > 0,
        dl > 0,
        S1 > 0,
        Sstar >= 0,
        example=[W == 1, Sig == 3, dl == 1 / 4, S1 == 8, Sstar == 20],
    ):
        b0 = Sig / W
        S = max(S1, 6 * b0, 2 * b0 / dl)
        Stot = max(S1, 6 * b0, 2 * b0 / dl, Sstar)
        a1 = show(Stot > 0)
        a2 = show(Stot >= S)
        a3 = show(Stot >= Sstar)
        a4 = show(Stot >= 2 * b0 / dl)
    return a1 and a2 and a3 and a4


# --- the far-body geometry, with the triangle inequalities as hypotheses ---


@theorem
def the_far_body_is_at_least_D_minus_b0():
    """x_{k'} - c_ij = (x_{k'} - x_i) - (m_j/mu) q, so the triangle inequality and
    m_j/mu <= 1, r_{k'i} = D, r_ij <= b0 give R_{k'} >= D - b0. The triangle-inequality
    step `Rk >= rkp - rip` and `rip <= rij` are the hand join J-triangle."""
    D, b0, Rk, rkp, rip, rij = (unknown(n) for n in ("D", "b0", "Rk", "rkp", "rip", "rij"))
    with given(
        Rk >= rkp - rip,
        rip <= rij,
        rkp == D,
        rij <= b0,
        example=[D == 3, b0 == 1, Rk == 2, rkp == 3, rip == 1, rij == 1],
    ):
        return show(Rk >= D - b0)


@theorem
def a_pair_member_is_at_most_b0_plus():
    """x_i - c_{jk'} = -q + share (x_j - x_{k'}) with share = m_{k'}/(m_j+m_{k'}), so the
    triangle inequality and r_ij <= b0, r_{jk'} <= D, share <= 1 - delta give
    R_i <= b0 + (1 - delta) D. The triangle-inequality step is the hand join J-triangle."""
    D, b0, Ri, rij, rjk, share, dl = (
        unknown(n) for n in ("D", "b0", "Ri", "rij", "rjk", "share", "delta")
    )
    with given(
        Ri <= rij + share * rjk,
        rij <= b0,
        rjk <= D,
        share <= 1 - dl,
        D >= 0,
        share >= 0,
        rjk >= 0,
        rij >= 0,
        dl >= 0,
        example=[Ri == 2, rij == 1, rjk == 3, share == 1 / 2, b0 == 1, D == 3, dl == 1 / 4],
    ):
        return show(Ri <= b0 + (1 - dl) * D)


@theorem
def the_separation_margin_is_positive_above_the_section():
    """At a time with Rmax > S, the largest gap satisfies D >= Rmax > S >= 2 b0/delta,
    so delta * D > 2 b0 and the strict-far-body margin delta * D - 2 b0 > 0. With
    R_{k'} >= D - b0 and R_i <= b0 + (1 - delta) D (the two theorems above), this gives
    R_{k'} > R_i. The positive quantity the section really buys is this separation
    margin; it is the dimensionless coefficient delta (not a distance floor) that makes
    it positive."""
    S, D, b0, dl, Rkp, Ro = (unknown(n) for n in ("S", "D", "b0", "delta", "Rkp", "Ro"))
    with given(
        b0 > 0,
        dl > 0,
        S * dl >= 2 * b0,
        D > S,
        Rkp >= D - b0,
        Ro <= b0 + (1 - dl) * D,
        example=[S == 8, D == 9, b0 == 1, dl == 1 / 2, Rkp == 8, Ro == 5],
    ):
        a1 = show(D * dl > 2 * b0)
        a2 = show(D * dl - 2 * b0 > 0)
        a3 = show(Rkp > Ro)
    return a1 and a2 and a3


@theorem
def the_energy_bound_gives_no_positive_distance_floor():
    """B1 says gmin <= b0 = Sigma / W. This is an upper bound on the smallest gap. It is
    not a floor: for any proposed floor f > 0, taking W > Sigma / f makes b0 < f, and
    gmin <= b0 is consistent with gmin < f. So no positive distance gap floor can be read
    off the energy; the only distance floors available are d (from NOHIT) and the S2
    obligation NB(d,S1). This refutes the reading of the section constant as a distance
    gap floor."""
    W, Sig, f, g = (unknown(n) for n in ("W", "Sigma", "f", "g"))
    with given(
        W > 0,
        Sig > 0,
        f > 0,
        W * f > Sig,
        g * W <= Sig,
        example=[W == 10, Sig == 1, f == 1 / 2, g == 1 / 20],
    ):
        a1 = show(Sig / W < f)
        a2 = show(g <= Sig / W)
        a3 = show(g < f)
    return a1 and a2 and a3


# ============================================================ PART 2. THE DWELL

# --- the speed constant, the pair speed bound, and the gap-rate (Lipschitz) band ---


@theorem
def the_speed_constant_is_two_sigma_over_d_mu_min():
    """While every gap is >= d, the relative speed of any pair obeys |v_a - v_b|^2 <=
    2 U / mu_ab <= 2 Sigma / (d mu_min) = V^2, because U <= Sigma/d. Checked as the
    identity V^2 * d * mu_min = 2 Sigma, with V > 0."""
    Sig, d, mu = (unknown(n) for n in ("Sigma", "d", "mu_min"))
    with given(Sig > 0, d > 0, mu > 0, example=[Sig == 3, d == 1, mu == 1 / 2]):
        V2 = 2 * Sig / (d * mu)
        a1 = show(V2 * d * mu == 2 * Sig)
        a2 = show(V2 > 0)
    return a1 and a2


@theorem
def the_pair_speed_is_at_most_V():
    """For a pair (a,b) the Lagrange identity gives |u_ab|^2 <= 2 U / mu_ab <=
    2 Sigma / (d mu_ab), and mu_ab >= mu_min > 0 gives 2 Sigma / (d mu_ab) <=
    2 Sigma / (d mu_min) = V^2. So the pair's relative speed is at most V. The Lagrange
    identity (|u_ab|^2 <= 2 U / mu_ab) is the hand join J-energy; the rest is checked."""
    u2, Sig, d, mab, mu = (unknown(n) for n in ("u2", "Sigma", "d", "mu_ab", "mu_min"))
    with given(
        Sig > 0,
        d > 0,
        mab > 0,
        mu > 0,
        mab >= mu,
        u2 * d * mab <= 2 * Sig,
        example=[u2 == 1, Sig == 3, d == 1, mab == 1, mu == 1 / 2],
    ):
        V2 = 2 * Sig / (d * mu)
        a1 = show(u2 <= 2 * Sig / (d * mab))
        a2 = show(2 * Sig / (d * mab) <= V2)
        a3 = show(u2 <= V2)
    return a1 and a2 and a3


# The algebraic core of the Lipschitz bound, split into two small helpers and the main
# theorem. Before this, `|g'| <= V` was a bare `given`; now only the chain rule
# g g' = q.u (J-chain) is assumed, and the Cauchy-Schwarz algebra is checked.
# The helpers' unknowns are module level, so that `where` can substitute them.

_band_x, _band_y = unknown("band_x"), unknown("band_y")
_factor_p, _factor_q, _factor_r = unknown("factor_p"), unknown("factor_q"), unknown("factor_r")


@theorem
def squares_give_the_band():
    """From x^2 <= y^2 and y >= 0, the band -y <= x <= y. Machine-checked."""
    with given(
        _band_x * _band_x <= _band_y * _band_y, _band_y >= 0, example=[_band_x == 0, _band_y == 1]
    ):
        return show(_band_x <= _band_y) and show(_band_x >= -_band_y)


@theorem
def a_positive_factor_keeps_the_bound():
    """p > 0 and p * aa <= p * bb give aa <= bb. Machine-checked."""
    with given(
        _factor_p > 0,
        _factor_p * _factor_q <= _factor_p * _factor_r,
        example=[_factor_p == 1, _factor_q == 0, _factor_r == 1],
    ):
        return show(_factor_q <= _factor_r)


@theorem
def a_positive_factor_keeps_the_lower_bound():
    """p > 0 and p * aa >= -p * bb give -aa <= bb. Machine-checked."""
    with given(
        _factor_p > 0,
        _factor_p * _factor_q >= -_factor_p * _factor_r,
        example=[_factor_p == 1, _factor_q == 0, _factor_r == 1],
    ):
        return show(-_factor_q <= _factor_r)


@theorem
def the_gap_rate_is_between_minus_V_and_V():
    """g = |q| > 0, |u|^2 <= V^2 and V >= 0. The chain rule makes the rate w of g obey
    g w = q.u (this is J-chain, taken as a hypothesis). Then (q.u)^2 <= (q.q)(u.u) by
    Cauchy-Schwarz, (q.q) = g^2 and (u.u) <= V^2 give (q.u)^2 <= (g V)^2, the square-to-
    band step with g V >= 0 gives |q.u| <= g V, and dividing by g > 0 gives -V <= w <= V.
    So the gap rate is bounded by V; this is the algebraic heart of the previous `given`
    `|g'| <= V`, now machine-checked."""
    q1, q2, q3 = (unknown(n) for n in ("q1", "q2", "q3"))
    u1, u2, u3 = (unknown(n) for n in ("u1", "u2", "u3"))
    g, w, V, s = (unknown(n) for n in ("g", "w", "V", "s"))
    with given(
        g > 0,
        g * g == q1 * q1 + q2 * q2 + q3 * q3,
        s == q1 * u1 + q2 * u2 + q3 * u3,
        u1 * u1 + u2 * u2 + u3 * u3 <= V * V,
        V >= 0,
        g * w == s,
        example=[
            q1 == 1,
            q2 == 0,
            q3 == 0,
            g == 1,
            u1 == 1,
            u2 == 0,
            u3 == 0,
            V == 1,
            w == 1,
            s == 1,
        ],
    ):
        cs = show(s * s <= (q1 * q1 + q2 * q2 + q3 * q3) * (u1 * u1 + u2 * u2 + u3 * u3))
        sq = show(s * s <= (g * V) * (g * V))
        ypos = show(g * V >= 0)
        upper = show(
            w <= V,
            using=[
                squares_give_the_band.where([(_band_x, s), (_band_y, g * V)]),
                a_positive_factor_keeps_the_bound.where(
                    [(_factor_p, g), (_factor_q, w), (_factor_r, V)]
                ),
            ],
        )
        lower = show(
            w >= -V,
            using=[
                squares_give_the_band.where([(_band_x, -s), (_band_y, g * V)]),
                a_positive_factor_keeps_the_lower_bound.where(
                    [(_factor_p, g), (_factor_q, w), (_factor_r, V)]
                ),
            ],
        )
    return cs and sq and ypos and upper and lower


@theorem
def the_gap_difference_never_rises_faster_than_twice_the_speed():
    """Let f = gQ - gX be the difference of two gap lengths, with rates wQ = gQ' and
    wX = gX'. By the gap-rate band, |wQ| <= V and |wX| <= V, so f' = wQ - wX <= 2V.
    Therefore the clock 2 V t - f has derivative 2V - f' >= 0 and never falls; with
    2 V * 0 - f(0) = -(gQ(0)-gX(0)) >= 0 (f(0) <= 0), it stays >= 0. So f(t) <= 2 V t
    for all t >= 0. This is the analytic core of the dwell bound, checked by the rate
    invariant `lasts`, not left to a hand estimate."""
    gQ, gX = (unknown(n) for n in ("gQ", "gX"))
    wQ, wX = (unknown(n) for n in ("wQ", "wX"))
    V, t = (unknown(n) for n in ("V", "t"))
    with given(
        V > 0,
        t >= 0,
        wQ <= V,
        wQ >= -V,
        wX <= V,
        wX >= -V,
        gQ <= gX,
        example=[gQ == 0, gX == 1, wQ == 0, wX == 0, V == 1, t == 1],
    ):
        a = show(2 * V - (wQ - wX) >= 0)
        b = lasts([(gQ, wQ), (gX, wX), (t, 1)], always=[], never_falls=[2 * V * t - (gQ - gX) >= 0])
    return a and b


@theorem
def the_dwell_time_follows_from_the_rate_bound():
    """At the next change t2, f(t2) = gQ(t2) - gX(t2) = (h-1) gX(t2) >= (h-1) d, and
    the rate bound gives f(t2) <= 2 V (t2 - t1). So t2 - t1 >= tau_h = (h-1) d / (2V).
    Checked, and the identity tau_h * 2V = (h-1) d. The bound holds for a change at
    t1 >= 0; it does not use the existence of t2 (that is J-ivt)."""
    h, d, V, t1, t2, f2, gX2 = (unknown(n) for n in ("h", "d", "V", "t1", "t2", "f2", "gX2"))
    with given(
        h > 1,
        d > 0,
        V > 0,
        t1 >= 0,
        t2 >= t1,
        f2 == (h - 1) * gX2,
        gX2 >= d,
        2 * V * (t2 - t1) - f2 >= 0,
        example=[h == 2, d == 1, V == 1, t1 == 0, t2 == 1, f2 == 1, gX2 == 1],
    ):
        tau = (h - 1) * d / (2 * V)
        a1 = show(t2 - t1 >= tau)
        a2 = show(tau * (2 * V) == (h - 1) * d)
    return a1 and a2


@theorem
def the_change_count_is_bounded_by_one_plus_T_over_tau():
    """If changes occur at t_1 < ... < t_N in [0, T], each pair of consecutive ones is at
    least tau_h apart, so t_N >= t_1 + (N-1) tau_h with t_1 >= 0. Hence (N-1) tau_h <= T,
    i.e. N <= 1 + T/tau_h = 1 + 2 V T / ((h-1) d). Checked."""
    h, d, V, T, N, t1, tN = (unknown(n) for n in ("h", "d", "V", "T", "N", "t1", "tN"))
    with given(h > 1, d > 0, V > 0, T >= 0, t1 >= 0):
        tau = (h - 1) * d / (2 * V)
        with given(tN == t1 + (N - 1) * tau, tN <= T):
            return show(1 + T / tau >= N)


@theorem
def the_t_zero_change_is_only_an_inequality():
    """At t = 0 the initial pair P0 is arbitrary: a change to a minimising pair happens
    iff g_{P0}(0) >= h gmin(0), so g_{P0}(0) - h gmin(0) may be positive. The equality
    g_P = h g_Q is forced only at changes at t > 0, so the band-edge statement (iii) of
    s2-hysteresis is claimed for t > 0 only. Checked: with A >= 0, gP = h gQ + A admits
    gP > h gQ."""
    gP, gQ, h, A = (unknown(n) for n in ("gP", "gQ", "h", "A"))
    with given(h > 1, gQ > 0, A >= 0, gP == h * gQ + A, example=[h == 2, gQ == 1, A == 1, gP == 3]):
        a1 = show(gP >= h * gQ)
        a2 = show(gP - h * gQ >= 0)
    return a1 and a2


# ============================================================ INHERITED B3 INTERFACE


@theorem
def b3_admission_reduces_to_the_window_floor():
    """B3 Theorem F: there are explicit T*, S* (fixed by the data, d and theta) such that
    for a section past S*, a launch state that keeps every gap >= d for time T* after the
    launch is admitted with clearance (1-theta) d. This is the reduction the lemma's first
    half names, and it is NOT proved here: B3 proves it conditional on its four-phase sign
    walk (its J7), a hand real-analysis step about J = r r'. It also needs S* as a separate
    threshold (the theorem `the_combined_section_is_finite` above makes the section that
    serves both finite). Named here so the dependency is visible; this leaf supplies only
    the finite section and the dwell, not B3."""
    return sorry(
        "B3 Theorem F and its J7 four-phase sign walk: admission reduces to the gap "
        "floor on the bounded window [t_L, t_L + T*]; c5-s2tail-B3 section 6.4"
    )


@theorem
def the_section_and_the_dwell():
    """Collected content of the lemma: the delta mass ratio and the finite section (and
    the combined section carrying B3's S*); the far-body geometry algebra and the positive
    separation margin; the no-distance-floor correction; the speed constant and the pair
    speed bound; the gap-rate (Lipschitz) band; the rate invariant; the dwell and the
    count; the t = 0 exception. The B3 reduction is the named sorry, not this theorem."""
    return (
        delta_is_a_positive_mass_ratio()
        and the_section_is_positive_and_finite()
        and the_combined_section_is_finite()
        and the_far_body_is_at_least_D_minus_b0()
        and a_pair_member_is_at_most_b0_plus()
        and the_separation_margin_is_positive_above_the_section()
        and the_energy_bound_gives_no_positive_distance_floor()
        and the_speed_constant_is_two_sigma_over_d_mu_min()
        and the_pair_speed_is_at_most_V()
        and the_gap_rate_is_between_minus_V_and_V()
        and the_gap_difference_never_rises_faster_than_twice_the_speed()
        and the_dwell_time_follows_from_the_rate_bound()
        and the_change_count_is_bounded_by_one_plus_T_over_tau()
        and the_t_zero_change_is_only_an_inequality()
    )
