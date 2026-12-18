"""Checks for leaf h15-traverse-selection (note 184, section 1).

Joins by reading, not checked here (see the markdown, section 0):
J1 the definitions of note 95 (B = |V|^2/2 - K/R, A, h, L = s + rho h,
E = eps + rho B - Psi) and the outer Kepler identity
B = K^2 (|A|^2 - 1)/(2 |h|^2); J2 a safe prefix is a continuous curve that may
be cut anywhere; J3 the bounds of leaf h11 (r <= r_max, |u| <= C1, |s| <= S on
the prefix); J4 Newton's equation rho Y'' = -rho K Y/R^3 + grad_Y Psi; J5
diam <= R + r; J6 the action identity of leaves h16/h313 on the band. The
Taylor bound |grad_Y Psi| <= 8 c3 gamma r^2/R^4 is shown by hand (markdown
section 6), not here.

Checked: the scalar steps, and the duration of a traverse from a bound on the
rate (by `lasts`, which takes the rate bound as `throughout`). The selection of
the first and last endpoint times is proved by hand in section 3 of the
markdown. Since 2026-12-17 it is not a sorry of its own: it calls Claim T of
h5-graph-crossing-contradiction (`a_traverse_with_t_between_2d_and_5d_exists_if_t_turns_below_2d`),
a named sorry there. Claim T is the same lemma for any continuous function on an interval
(its proof uses only continuity), with t(s0) >= 5d in place of g(0) > u, so it asks less.
Read: apply it to t = g - c with d = (u - l)/3 > 0 and c = l - 2d, so that t >= 5d is g >= u,
t <= 2d is g <= l, and 2d < t < 5d is l < g < u; s0 = 0 and s1 = S.
"""

from totum import *

_h5_graph = use("h5-graph-crossing-contradiction")

rho, K = unknown("rho"), unknown("K")
d, b0 = unknown("d"), unknown("b0")


# --- Section 2: the far point --------------------------------------------


@theorem
def kinetic_term_gives_the_upper_bound_on_f():
    """B = T - K/R with T >= 0 and rho > 0 give f = -rho B/p^2 <= rho K/(R p^2).

    No pair need be closest: B is defined by the Jacobi vectors alone.
    """
    R, p2, T = unknown("R"), unknown("p2"), unknown("T")
    with given(rho > 0, K > 0, R > 0, p2 > 0, T >= 0):
        f = -rho * (T - K / R) / p2
        return show(f <= rho * K / (R * p2))


@theorem
def the_diameter_forces_a_large_scaled_radius():
    """diam <= R + r, r <= r_max, diam p^2 > n and r_max p^2 <= 1 give R p^2 > n - 1."""
    R, r, rm, D, p2, n = (unknown(x) for x in ("R", "r", "r_max", "D", "p2", "n"))
    with given(p2 > 0, r >= 0, r <= rm, D <= R + r, D * p2 > n, rm * p2 <= 1):
        return show(R * p2 > n - 1)


@theorem
def large_scaled_radius_puts_f_below_d():
    """If M = R p^2 >= rho K/d then rho K/M <= d."""
    M = unknown("M")
    with given(rho > 0, K > 0, d > 0, M > 0, M * d >= rho * K):
        return show(rho * K / M <= d)


@theorem
def initial_value_is_above_the_upper_endpoint():
    """6d < b0 <= f(0) gives f(0) > 6d > d > 0."""
    f0 = unknown("f0")
    with given(d > 0, 6 * d < b0, f0 >= b0):
        return show(f0 > 6 * d) and show(6 * d > d)


# --- Section 5: a ceiling on f, and why 12 d < rho K is redundant ----------


@theorem
def kepler_identity_caps_f():
    """B = K^2 (|A|^2 - 1)/(2 h2) and |A|^2 >= 0 give f <= rho K^2/(2 p^2 h2)."""
    A2, h2, p2 = unknown("A2"), unknown("h2"), unknown("p2")
    with given(rho > 0, K > 0, h2 > 0, p2 > 0, A2 >= 0):
        B = K**2 * (A2 - 1) / (2 * h2)
        return show(-rho * B / p2 <= rho * K**2 / (2 * p2 * h2))


@theorem
def spin_floor_caps_f_near_half_rho_K():
    """f <= rho K^2/(2 P2) with P2 = p^2 |h|^2 >= K (1 - x)^2, 0 <= x < 1,
    give f (1 - x)^2 <= rho K/2."""
    P2, f, x = unknown("P2"), unknown("f"), unknown("x")
    with given(
        rho > 0, K > 0, x >= 0, x < 1, P2 >= K * (1 - x) ** 2,
        f * 2 * P2 <= rho * K**2,
    ):
        if f >= 0:
            # K times the claim is f 2 K (1-x)^2 <= f 2 P2 <= rho K^2.
            return show(f * 2 * K * (1 - x) ** 2 <= rho * K**2) and show(
                f * 2 * (1 - x) ** 2 <= rho * K
            )
        return show(f * 2 * (1 - x) ** 2 <= rho * K)


@theorem
def a_start_above_half_rho_K_is_empty_for_small_p():
    """If b0 (1-x)^2 > rho K/2 then no start has f(0) >= b0 and f(0) (1-x)^2 <= rho K/2.

    So for b0 > rho K/2, H1 holds vacuously once p S/(rho sqrt K) is small.
    """
    f0, x = unknown("f0"), unknown("x")
    with given(
        rho > 0, K > 0, x >= 0, x < 1,
        2 * b0 * (1 - x) ** 2 > rho * K, 2 * f0 * (1 - x) ** 2 <= rho * K,
    ):
        return show(f0 < b0)


@theorem
def twelve_d_below_rho_K_follows_from_six_d_below_b0():
    """Along the sequence 2 b0 <= rho K; then 6d < b0 gives 12d < rho K."""
    with given(d > 0, 6 * d < b0, 2 * b0 <= rho * K):
        return show(12 * d < rho * K)


@theorem
def outer_eccentricity_stays_away_from_zero():
    """|A|^2 = 1 - 2 f P2/(rho K), P2 = p^2|h|^2/K <= (1+x)^2, f <= 6d,
    12 d <= b0 <= rho K/2 and x <= 1/10 give |A|^2 >= 1/4."""
    f, P2, x = unknown("f"), unknown("P2"), unknown("x")
    with given(
        rho > 0, K > 0, d > 0, f >= 0, f <= 6 * d, x >= 0, x <= exact("1/10"),
        P2 >= 0, P2 <= (1 + x) ** 2, 12 * d <= b0, 2 * b0 <= rho * K,
    ):
        A2 = 1 - 2 * f * P2 / (rho * K)
        return show(A2 >= exact("1/4"))


# --- Section 6: the rate of f and the length of the traverse ---------------


@theorem
def tide_force_is_order_p_to_the_eighth():
    """G R^4 <= c and R p^2 >= 1/4 give G <= 256 c p2^4."""
    G, R, c, p2 = unknown("G"), unknown("R"), unknown("c"), unknown("p2")
    with given(G >= 0, c >= 0, R > 0, p2 > 0, G * R**4 <= c, 4 * R * p2 >= 1):
        return show(G <= 256 * c * p2**4)


@theorem
def rate_of_f_is_order_p_to_the_seventh():
    """|f'| = |V| G/p^2 with |V|^2 <= 8 K p^2 and G <= 256 c p^8:
    |f'|^2 <= 8 K (256 c)^2 p^14."""
    v, G, c, p2, w = unknown("v"), unknown("G"), unknown("c"), unknown("p2"), unknown("w")
    with given(
        K > 0, c >= 0, p2 > 0, v >= 0, G >= 0, v**2 <= 8 * K * p2,
        G <= 256 * c * p2**4, w * p2 == v * G,
    ):
        bound = 8 * K * (256 * c) ** 2 * p2**9
        return (
            show(G**2 <= (256 * c) ** 2 * p2**8)
            and show(v**2 * G**2 <= bound)
            and show((w * p2) ** 2 <= bound)
            and show(
                w**2 <= 8 * K * (256 * c) ** 2 * p2**7,
                using=[(w * p2) ** 2 <= bound],
            )
        )


f_, clock, w_, w1 = unknown("f"), unknown("tau"), unknown("w"), unknown("w'")
f_top, cap = unknown("f_top"), unknown("cap")


@theorem
def f_falls_no_faster_than_its_rate_cap():
    """f' = w with |w| <= cap throughout: f + cap tau never falls."""
    return lasts(
        [(f_, w_), (clock, 1), (w_, w1)],
        always=[],
        never_falls=[f_ + cap * clock >= f_top],
        throughout=[w_ >= -cap, w_ <= cap],
    )


@theorem
def a_traverse_lasts_at_least_five_d_over_the_cap():
    """f + cap tau >= 6d (tau from t1, where f = 6d) and f = d at t2 give
    tau(t2) >= 5d/cap."""
    tau = unknown("tau2")
    with given(d > 0, cap > 0, d + cap * tau >= 6 * d):
        return show(tau >= 5 * d / cap)


# --- Section 4: the action traverse sits inside the f traverse -------------


@theorem
def action_endpoints_lie_outside_the_middle_band():
    """t = f + e with |e| <= kap < d: f = 6d gives t > 5d, f = d gives t < 2d."""
    e1, e2, kap = unknown("e1"), unknown("e2"), unknown("kap")
    with given(d > 0, kap >= 0, kap < d, e1 <= kap, e1 >= -kap, e2 <= kap, e2 >= -kap):
        return show(6 * d + e1 > 5 * d) and show(d + e2 < 2 * d)


@theorem
def middle_of_the_action_traverse_lies_in_the_f_band():
    """2d < t < 5d and f = t - e, |e| <= kap < d give d < f < 6d."""
    t, e, kap = unknown("t"), unknown("e"), unknown("kap")
    with given(d > 0, kap < d, e <= kap, e >= -kap, t > 2 * d, t < 5 * d):
        f = t - e
        return show(f > d) and show(f < 6 * d)


# --- Section 3: the selection of endpoints (real analysis) -----------------


@theorem
def traverse_exists_from_intermediate_values():
    """g continuous on [0,S], g(0) > u > l >= g(S): there are t1 < t2 with
    g(t1) = u, g(t2) = l and l < g < u on (t1, t2).

    t2 = least element of {g <= l}, t1 = greatest element of {g >= u} in [0,t2].
    Leaf h313 calls this for its `intermediate_value_selection_of_endpoints`, the same lemma.
    It is Claim T of leaf h5-graph-crossing-contradiction, shifted (top of the program).
    """
    return _h5_graph.a_traverse_with_t_between_2d_and_5d_exists_if_t_turns_below_2d()
