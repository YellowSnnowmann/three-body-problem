"""Scalar steps of r3-k7-clock-energy-drift (see the markdown beside it).

Joins by reading, which no program here checks (each is a named sorry below or a `given`):
(A) the chain rule: eps = |u|^2/2 - 1/|q| is C^1 where |q| >= 1, with derivative u.q'' + (q.u)/r^3
(the theorems below check only the algebra at one instant);
(B) the mean value inequality for a C^1 real function g on [t0, t]: g(t) - g(t0) >= -(t - t0) sup|g'|;
(C) u = q' (the hypotheses of the lemma say "q, u C^1" and mean the velocity), and T the tide of
r2-g6a-inner-floor-from-periapsis section 3 (its bound |T| <= K p^3 is a hypothesis here, not shown).
The Lagrange identity and the constants are checked below.
"""

from chemlean import *


@theorem
def the_kepler_terms_cancel_in_the_energy_rate():
    """At one instant: A_i = -c q_i + T_i (c = 1/r^3) gives u.A + c (q.u) = u.T. The sign of q does not matter."""
    u1, u2, u3, q1, q2, q3, T1, T2, T3, c, A1, A2, A3 = (
        unknown(n) for n in ("u1", "u2", "u3", "q1", "q2", "q3", "T1", "T2", "T3", "c", "A1", "A2", "A3")
    )
    with given(A1 == -c * q1 + T1, A2 == -c * q2 + T2, A3 == -c * q3 + T3):
        return show(
            u1 * A1 + u2 * A2 + u3 * A3 + c * (q1 * u1 + q2 * u2 + q3 * u3) == u1 * T1 + u2 * T2 + u3 * T3,
            using=[u1 * A1, u2 * A2, u3 * A3],
        )


@theorem
def the_sign_flip_leaves_u_dot_tide_alone():
    """If q is replaced by -q the tide becomes -T and the velocity -u: (-u).(-T) = u.T."""
    u1, u2, u3, T1, T2, T3 = (unknown(n) for n in ("u1", "u2", "u3", "T1", "T2", "T3"))
    return show((-u1) * (-T1) + (-u2) * (-T2) + (-u3) * (-T3) == u1 * T1 + u2 * T2 + u3 * T3)


@theorem
def lagrange_identity_for_three_components():
    """|u|^2 |T|^2 - (u.T)^2 is a sum of three squares, hence >= 0."""
    u1, u2, u3, T1, T2, T3 = (unknown(n) for n in ("u1", "u2", "u3", "T1", "T2", "T3"))
    d = (u1 * u1 + u2 * u2 + u3 * u3) * (T1 * T1 + T2 * T2 + T3 * T3) - (u1 * T1 + u2 * T2 + u3 * T3) ** 2
    return show(d >= 0, using=[u1 * T2 - u2 * T1, u2 * T3 - u3 * T2, u3 * T1 - u1 * T3])


@theorem
def the_rate_is_at_least_minus_speed_times_tide():
    """s = u.T, s^2 <= V^2 M^2, V >= 0, M >= 0 give s >= -V M. Here V = sqrt(2 kappa), M = K p^3."""
    s, V, M = unknown("s"), unknown("V"), unknown("M")
    with given(V >= 0, M >= 0, s * s <= V * V * M * M):
        return show(s >= -(V * M), using=[s + V * M, V * M - s])


@theorem
def the_squared_bounds_multiply():
    """|u|^2 <= 2 kappa = V^2 and |T|^2 <= M^2 (all >= 0) give |u|^2 |T|^2 <= V^2 M^2."""
    a, b, V, M = (unknown(n) for n in ("a", "b", "V", "M"))
    with given(a >= 0, b >= 0, a <= V * V, b <= M * M):
        return show(a * b <= V * V * M * M, using=[a * (M * M - b), b * (V * V - a), (V * V - a) * M * M])


@theorem
def the_drift_over_at_most_nineteen_nine():
    """eps(t) >= eps(t0) - dt V M, 0 <= dt <= 199/10, V, M >= 0 give eps(t) >= eps(t0) - (199/10) V M."""
    et, e0, dt, V, M = (unknown(n) for n in ("et", "e0", "dt", "V", "M"))
    with given(dt >= 0, dt <= exact("199/10"), V >= 0, M >= 0, et >= e0 - dt * V * M):
        return show(et >= e0 - exact("199/10") * V * M, using=[(exact("199/10") - dt) * V * M])


@theorem
def the_drift_constant_is_k3_p_cubed():
    """V = sqrt(2 kappa) (V2 = V*V = 2 kappa), K = 128 g C1 / c1^3 (K c1^3 = 128 g C1), c1 > 0:
    V K p^3 = K3 p^3 where K3 c1^3 = 128 g C1 V."""
    V, K, K3, g, C1, c1, p = (unknown(n) for n in ("V", "K", "K3", "g", "C1", "c1", "p"))
    with given(c1 > 0, K * c1 * c1 * c1 == 128 * g * C1, K3 * c1 * c1 * c1 == 128 * g * C1 * V):
        return show(K3 == V * K, using=[(K3 - V * K) * (c1 * c1 * c1)])


@theorem
def hand_the_chain_rule_and_the_mean_value_inequality():
    """Not shown in the program: real analysis. (A) eps is C^1 with eps' = u.q'' + (q.u)/r^3 where r >= 1
    (r = |q| is C^1 and 1/r is C^1 as r >= 1 > 0). (B) For C^1 g on [t0, t], g(t) - g(t0) = integral of g'
    (fundamental theorem) >= -(t - t0) sup|g'|."""
    return sorry(
        "A: chain rule for |u|^2/2 - 1/|q| on r >= 1; B: fundamental theorem of calculus / mean value "
        "inequality for a C^1 function of one variable"
    )


@theorem
def the_energy_does_not_fall_faster_than_the_tide_allows():
    """eps(t) >= eps(t0) - (t - t0) sqrt(2 kappa) K p^3 and, for t - t0 <= 19.9, eps(t) >= eps(t0) - (199/10) K3 p^3."""
    return (
        hand_the_chain_rule_and_the_mean_value_inequality()
        and the_kepler_terms_cancel_in_the_energy_rate()
        and the_sign_flip_leaves_u_dot_tide_alone()
        and lagrange_identity_for_three_components()
        and the_squared_bounds_multiply()
        and the_rate_is_at_least_minus_speed_times_tide()
        and the_drift_over_at_most_nineteen_nine()
        and the_drift_constant_is_k3_p_cubed()
    )
