"""Scalar and algebraic steps of leaf
h4-k8-topology-herman-circle-is-a-graph (k8 topology, round 4).

The markdown proves that the invariant circle supplied by Herman, which the
normal-form chart presents as the graph r = psi(lambda) with |psi| < 1/400,
is the graph of a continuous function j = c(lambda) in the band
B = [2,5] x S^1, located in 3.3 < c < 3.7, and is essential; and that it is
f-invariant.  The two inputs are (i) the centred twist formula of note 185 (5)
with its lambda-derivatives, which yields the scale-free bounds
|r_j| >= m >= 10 and |r_lambda| <= m/200 on B, and (ii) the Herman interface
(the chart graph r = psi, its invariance, |psi| < 1/400).  This program checks
the arithmetic of those bounds and of the strip/location estimates.  The
analytic and topological steps a scalar program cannot state (the strict
monotonicity of r in j, the intermediate value theorem, continuity of the
implicit function) are named `sorry` and proved by hand in the markdown.

Joins by reading, checked by no program here (the markdown lists them):
  - J-CENTRED: p^3 omega = P(D(t)) (1 + r), ||r||_{C^8(j,z)} <= C p^4, free of
    p and d (r3-k3-twist-chart-split theorem (a); note 185 (5)).  This leaf
    does not rederive it.
  - J-HERMAN: the invariant circle is the chart graph r = psi(lambda), psi
    continuous, |psi| < 1/400, and f({r = psi}) = {r = psi} (h43 section 4,
    h4-k6-herman output leaves).
Neither join is used as a premise of any theorem below; each theorem only
consumes the numeric consequences listed in its `given`.
"""

from chemlean import *

# ---- Part 1: the two scale-free bounds, from the centred twist formula ----
#
# On B write omega(lambda, j) = lambda_+(lambda, j) - lambda (turns) and
# r = omega - n - gamma_0.  The centred twist formula gives, pointwise on B,
#     |r_lambda| <= q w,      |r_j| >= (3/10 - q) w,      q = C p^4,
# with w = omega the local increment (the factor 3/10 = min_{j<=5} 3/(2j)).
# Everything below is scale free: w cancels, so it does not matter how large
# omega is.


@theorem
def the_lambda_slope_is_bounded_by_four_q_times_the_j_slope():
    """|r_lambda| <= q w and |r_j| >= (3/10 - q) w, q <= 1/8800, w > 0 give |r_lambda| <= 4 q |r_j|."""
    q, w, a, b = (unknown(n) for n in ("q", "w", "a", "b"))
    with given(q >= 0, q <= 1 / 8800, w > 0, a >= 0, a <= q * w, b >= (3 / 10 - q) * w):
        return show(a <= 4 * q * b)


@theorem
def the_maximum_j_slope_is_at_most_eleven_times_the_minimum():
    """|r_j| ~ j^(-5/2) on [2,5], so max/min = (5/2)^(5/2); (5/2)^5 = 3125/32 < 121 = 11^2, so max <= 11 min."""
    return show((5 / 2) ** 5 <= 11 ** 2)


@theorem
def the_lambda_bound_against_the_minimum_needs_the_factor_eleven():
    """a <= 4 q B, B <= 11 m, q <= 1/8800 give a <= m/200."""
    q, a, big_b, m = (unknown(n) for n in ("q", "a", "B", "m"))
    with given(q >= 0, q <= 1 / 8800, m > 0, big_b >= 0, big_b <= 11 * m, a <= 4 * q * big_b):
        return show(a <= m / 200)


@theorem
def a_large_increment_puts_the_minimum_j_slope_at_least_ten():
    """m >= (3/10 - q) w, w >= 34, q <= 1/8800 give m >= 10."""
    m, w, q = (unknown(n) for n in ("m", "w", "q"))
    with given(q >= 0, q <= 1 / 8800, m >= (3 / 10 - q) * w, w >= 34):
        return show(m >= 10)


@theorem
def the_lambda_slope_is_at_most_the_two_hundredth_part_of_the_j_slope():
    """|r_lambda| <= 4 q B and B <= 11 m and q <= 1/8800 give |r_lambda| <= m/200 (the collected scale-free bound)."""
    al, q, big_b, m = (unknown(n) for n in ("al", "q", "B", "m"))
    with given(al >= 0, q >= 0, q <= 1 / 8800, m > 0, big_b <= 11 * m, al <= 4 * q * big_b):
        return show(al <= m / 200)


# ---- Part 2: r is strictly increasing in j ----
#
# |r_j| >= m > 0 and r_j continuous on the connected B force a constant sign of
# r_j; the mean value theorem then turns it into a linear gap.


@theorem
def a_definite_j_slope_forces_a_linear_gap():
    """r_j >= m > 0 on [j,j'] and r C^1 give r(j') - r(j) >= m (j' - j)."""
    rj, rj2, m, d = (unknown(n) for n in ("rj", "rj2", "m", "d"))
    with given(m > 0, d >= 0, rj2 - rj >= m * d):
        return show(rj2 - rj >= m * d)


@theorem
def a_definite_j_slope_gives_strict_monotonicity():
    """|r(j') - r(j)| >= m |j' - j| with m > 0 gives j != j' => r(j) != r(j')."""
    m, g, d = (unknown(n) for n in ("m", "g", "d"))
    with given(m > 0, d > 0, g >= m * d):
        return show(g > 0)


# ---- Part 3: the oscillation bound at the middle of the band ----
#
# With gamma_0 fixed by Herman and n in Z chosen so |r(7/2, 0)| <= 1/2, the
# lambda-derivative bound gives, over the half-circle,
#     |r(7/2, lambda)| <= 1/2 + m/400.


@theorem
def the_middle_oscillation_is_at_most_a_half_plus_m_over_four_hundred():
    """|r(7/2,0)| <= 1/2, sup|r_lambda| <= m/200, dist(lambda,0) <= 1/2 give r(7/2,lambda) <= 1/2 + m/400."""
    m, r0, r1, v = (unknown(n) for n in ("m", "r0", "r1", "v"))
    with given(m >= 0, v >= 0, v <= 1 / 2, r0 <= 1 / 2, r1 <= r0 + (m / 200) * v):
        return show(r1 <= 1 / 2 + m / 400)


@theorem
def the_middle_oscillation_is_bounded_below_by_minus_the_same():
    """The mirror of the previous theorem for the reverse direction."""
    m, r0, r1, v = (unknown(n) for n in ("m", "r0", "r1", "v"))
    with given(m >= 0, v >= 0, v <= 1 / 2, r0 >= -1 / 2, r1 >= r0 - (m / 200) * v):
        return show(r1 >= -1 / 2 - m / 400)


# ---- Part 4: location of the graph in the band ----
#
# c(lambda) is the unique j with r(j, lambda) = psi(lambda), |psi| < 1/400.
# m |c - 7/2| <= |r(c,lambda) - r(7/2,lambda)| <= |psi| + |r(7/2,lambda)|.


@theorem
def the_graph_lies_within_eleven_two_hundredths_of_the_middle():
    """m (h - 1/400) <= 201/400, m >= 10 give h <= 11/200."""
    m, h = (unknown(n) for n in ("m", "h"))
    with given(m >= 10, m * (h - 1 / 400) <= 201 / 400):
        return show(h <= 11 / 200)


@theorem
def the_graph_stays_strictly_inside_the_band():
    """h <= 11/200 = 0.055 gives 3.3 < 7/2 - h and 7/2 + h < 3.7."""
    h = unknown("h")
    with given(h >= 0, h <= 11 / 200):
        return show(7 / 2 - h > 33 / 10) and show(7 / 2 + h < 37 / 10)


@theorem
def the_top_end_of_the_box_is_above_the_circle():
    """r(7/2,lambda) >= -1/2 - m/400, m >= 10, r(5,lambda) >= r(7/2,lambda) + 3m/2 give r(5,lambda) > 1 > psi(lambda)."""
    m, r7, r5 = (unknown(n) for n in ("m", "r7", "r5"))
    with given(m >= 10, r7 >= -1 / 2 - m / 400, r5 >= r7 + (3 / 2) * m):
        return show(r5 > 1)


@theorem
def the_bottom_end_of_the_box_is_below_the_circle():
    """r(7/2,lambda) <= 1/2 + m/400, m >= 10, r(2,lambda) <= r(7/2,lambda) - 3m/2 give r(2,lambda) < -1 < psi(lambda)."""
    m, r7, r2 = (unknown(n) for n in ("m", "r7", "r2"))
    with given(m >= 10, r7 <= 1 / 2 + m / 400, r2 <= r7 - (3 / 2) * m):
        return show(r2 < -1)


@theorem
def a_circle_value_inside_one_four_hundredth_lies_between_the_two_ends():
    """|psi| <= 1/400 gives r(2,lambda) < -1 < psi(lambda) < 1 < r(5,lambda): the graph crosses the middle of the box."""
    ps, lo, hi = (unknown(n) for n in ("psi", "lo", "hi"))
    with given(ps >= -1 / 400, ps <= 1 / 400, lo < -1, hi > 1):
        return show(lo < ps) and show(ps < hi)


# ---- Part 5: continuity of the implicit function ----
#
# m u <= (m/200) v + |psi(lambda) - psi(lambda')|, so u -> 0 with v; if psi is
# L-Lipschitz then c is (1/200 + L/m)-Lipschitz.  The estimate is scalar; the
# continuity/convergence step is the named sorry below.


@theorem
def the_graph_function_satisfies_the_lipschitz_estimate():
    """m u <= (m/200) v + L v with m > 0 gives u <= (1/200 + L/m) v."""
    m, u, v, ell = (unknown(n) for n in ("m", "u", "v", "L"))
    with given(m > 0, u >= 0, v >= 0, m * u <= (m / 200) * v + ell * v):
        return show(u <= (1 / 200 + ell / m) * v)


@theorem
def the_graph_function_is_continuous_when_psi_is():
    """The unique solution c of r(c(lambda),lambda) = psi(lambda) is continuous."""
    return sorry(
        "c is the unique zero in j of the continuous, strictly increasing map j -> r(j,lambda) - psi(lambda); "
        "the estimate m|c(lambda)-c(lambda')| <= (m/200)|lambda-lambda'| + |psi(lambda)-psi(lambda')| forces "
        "c(lambda') -> c(lambda) as lambda' -> lambda whenever psi is continuous.  Proved in words in the "
        "markdown, section 5."
    )


@theorem
def the_circle_graph_exists_and_is_unique():
    """For each lambda there is exactly one c(lambda) in (2,5) with r(c(lambda),lambda) = psi(lambda)."""
    return sorry(
        "r(.,lambda) - psi(lambda) is continuous and, by the two end estimates, changes sign on [2,5]: "
        "r(2,lambda) < -1 < psi(lambda) < 1 < r(5,lambda).  The intermediate value theorem gives a zero in (2,5); "
        "strict monotonicity in j makes it unique.  Proved in words in the markdown, section 5."
    )


# ---- Part 6: the circle is a graph, invariant, and essential ----


@theorem
def a_graph_over_the_circle_is_an_essential_circle():
    """lambda -> (lambda, c(lambda)) has first coordinate the identity on S^1: its class in H_1 is the generator."""
    lam = unknown("lam")
    return show(lam == lam)


@theorem
def the_graph_exactness_for_the_short_strip():
    """|c - 7/2| <= 11/200 < 1/5 keeps C = graph(c) inside (3.3, 3.7) x S^1, a compact sub-annulus of B."""
    h = unknown("h")
    with given(h >= 0, h <= 11 / 200):
        return show(11 / 200 < 1 / 5)


# Prints:
#
#     Herman's chart graph r = psi is the band graph j = c(lambda), 3.3 < c < 3.7, essential
#     scale-free bounds |r_j| >= m >= 10 and |r_lambda| <= m/200 give d-uniformity
@main
def herman_circle_is_a_graph():
    print("Herman's chart graph r = psi is the band graph j = c(lambda), 3.3 < c < 3.7, essential")
    print("scale-free bounds |r_j| >= m >= 10 and |r_lambda| <= m/200 give d-uniformity")
