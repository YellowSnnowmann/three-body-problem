"""Scalar checks for the low-spin plunge U_c (G6b-apsidal, round 2).

U_c = { Y.V = 0, S T <= C0 (ln S)^(2/3) }, with |Y x V|^2 = S T, T = |N x z|^2
(note 186 sec 1), so |V|^2 = T/S at the launch. K = 1 + m3/(m1+m2), units of note 95.

Joins by reading (no program here checks them):
 1. The outer motion before the encounter is the Kepler motion of mass K
    (G(m1+m2)=1 units). Everything in part 1 is the exact point-mass problem. The
    claim that the real orbit follows it up to the first pericentre is the sorry
    `fall_tracks_kepler_to_first_pericentre`.
 2. The conserved L = s + rho h and the definitions of s, h, B, eps are note 95 sec 1
    (read there). Part 3 uses only the algebra of those definitions.
 3. The exchange of outer energy with the binary in a slow flyby is exponentially small in
    P^(3/2) (textbook: Heggie 1975, Roy and Haddow 2003; NOT read, nothing rests on them).
    It enters only as named sorries.
Run with --sorries to list every step that is not shown.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# Part 1. Point-mass Kepler facts for apocentre S, apocentre speed^2 = T/S, mass K.
# a = K S/(2K-T) is the semi-major axis, since B = T/(2S) - K/S = -K/(2a).
# ---------------------------------------------------------------------------


@theorem
def outer_binding_is_minus_K_over_two_a():
    """B = T/(2S) - K/S equals -K/(2a) with a = K S/(2K-T)."""
    S, T, K = (unknown(s) for s in ("S", "T", "K"))
    with given(S > 0, K > 0, T >= 0, 2 * K - T > 0):
        a = K * S / (2 * K - T)
        return show(T / (2 * S) - K / S == -K / (2 * a))


@theorem
def pericentre_distance_is_S_T_over_two_K_minus_T():
    """r_p = 2a - S = S T/(2K-T). For T << K this is S T/(2K)."""
    S, T, K = (unknown(s) for s in ("S", "T", "K"))
    with given(S > 0, K > 0, T >= 0, 2 * K - T > 0):
        a = K * S / (2 * K - T)
        return show(2 * a - S == S * T / (2 * K - T))


@theorem
def pericentre_within_factor_two_of_the_naive_value():
    """For 0 < T <= K: S T/(2K) <= S T/(2K-T) <= S T/K."""
    S, T, K = (unknown(s) for s in ("S", "T", "K"))
    with given(S > 0, K > 0, T > 0, T <= K, 2 * K - T > 0):
        return all(
            [
                show(S * T / (2 * K) <= S * T / (2 * K - T)),
                show(S * T / (2 * K - T) <= S * T / K),
            ]
        )


@theorem
def semilatus_rectum_is_h_squared_over_K():
    """2 r_a r_p/(r_a+r_p) = S T/K = h^2/K = P, with r_a = S, r_p = S T/(2K-T)."""
    S, T, K = (unknown(s) for s in ("S", "T", "K"))
    with given(S > 0, K > 0, T > 0, 2 * K - T > 0):
        rp = S * T / (2 * K - T)
        return show(2 * S * rp / (S + rp) == S * T / K)


@theorem
def pericentre_speed_squared():
    """v_p^2 = 2K (1/r_p - 1/(2a)) = (2K-T)^2/(S T). So v_p ~ 2K/h for T << K."""
    S, T, K = (unknown(s) for s in ("S", "T", "K"))
    with given(S > 0, K > 0, T > 0, 2 * K - T > 0):
        rp = S * T / (2 * K - T)
        a = K * S / (2 * K - T)
        return show(2 * K * (1 / rp - 1 / (2 * a)) == (2 * K - T) ** 2 / (S * T))


@theorem
def angular_momentum_at_pericentre_equals_launch_value():
    """r_p^2 v_p^2 = S T = |Y x V|^2 (conservation of h in the point-mass model)."""
    S, T, K = (unknown(s) for s in ("S", "T", "K"))
    with given(S > 0, K > 0, T > 0, 2 * K - T > 0):
        rp = S * T / (2 * K - T)
        vp2 = (2 * K - T) ** 2 / (S * T)
        return show(rp**2 * vp2 == S * T)


@theorem
def half_period_squared_over_pi_squared():
    """t_half^2 = pi^2 a^3/K, so (t_half/pi)^2 = K^2 S^3/(2K-T)^3.
    For 0 < T <= K this lies between S^3/(8K) and S^3/K: the first return time is ~ S^(3/2).
    """
    S, T, K = (unknown(s) for s in ("S", "T", "K"))
    with given(S > 0, K > 0, T >= 0, 2 * K - T > 0):
        a = K * S / (2 * K - T)
        return show(a**3 / K == K**2 * S**3 / (2 * K - T) ** 3)


@theorem
def first_return_time_is_between_S_three_halves_multiples():
    """For 0 < T <= K: S^3/(8K) <= K^2 S^3/(2K-T)^3 <= S^3/K."""
    S, T, K = (unknown(s) for s in ("S", "T", "K"))
    with given(S > 0, K > 0, T >= 0, T <= K, 2 * K - T > 0):
        return all(
            [
                show(S**3 / (8 * K) <= K**2 * S**3 / (2 * K - T) ** 3),
                show(K**2 * S**3 / (2 * K - T) ** 3 <= S**3 / K),
            ]
        )


@theorem
def flyby_time_squared_scales_as_P_cubed():
    """(r_p/v_p)^2 (2K-T)^4 = (S T)^3, and S T = K P with P = S T/K.
    So the flyby time r_p/v_p is ~ P^(3/2), against inner period O(1): adiabatic iff P >> 1.
    """
    S, T, K = (unknown(s) for s in ("S", "T", "K"))
    with given(S > 0, K > 0, T > 0, 2 * K - T > 0):
        rp = S * T / (2 * K - T)
        vp2 = (2 * K - T) ** 2 / (S * T)
        return show(rp**2 / vp2 * (2 * K - T) ** 4 == (S * T) ** 3)


# ---------------------------------------------------------------------------
# Part 2. Where U_c sits against the barrier of note 185.
# K D(launch) = rho T (K - T/2) (note 185 (2) with R = S; h77 sec 4, join 4, read).
# ---------------------------------------------------------------------------


@theorem
def launch_binding_is_rho_T_times_positive():
    """D = -rho B/p^2 with B = -(2K-T)/(2S), p^2 = K/(S T): K D = rho T (K - T/2)."""
    S, T, K, rho = (unknown(s) for s in ("S", "T", "K", "rho"))
    with given(S > 0, K > 0, T > 0, rho > 0):
        B = -(2 * K - T) / (2 * S)
        p2 = K / (S * T)
        return show(K * (-rho * B / p2) == rho * T * (K - T / 2))


@theorem
def launch_inside_barrier_interval_iff_P_small():
    """t_launch ~ T = K P/S. T <= 5 h with h = exp(-a P^(3/2)) is K P <= 5 S h.
    Algebra only: K P/S <= 5 h iff K P <= 5 S h, for S > 0.
    """
    S, K, P, h = (unknown(s) for s in ("S", "K", "P", "h"))
    with given(S > 0, K > 0, P > 0, h > 0, K * P <= 5 * S * h):
        return show(K * P / S <= 5 * h)


# ---------------------------------------------------------------------------
# Part 3. Angular momentum: the low spin is permanent while the inner pair stays tight.
# L = s + rho h is conserved; |s|^2 <= a_inner (shown here); so rho |h| <= |L| + |s|.
# ---------------------------------------------------------------------------


@theorem
def lagrange_identity_in_the_plane():
    """(q1 u2 - q2 u1)^2 + (q1 u1 + q2 u2)^2 = |q|^2 |u|^2."""
    q1, q2, u1, u2 = (unknown(s) for s in ("q1", "q2", "u1", "u2"))
    return show(
        (q1 * u2 - q2 * u1) ** 2 + (q1 * u1 + q2 * u2) ** 2
        == (q1**2 + q2**2) * (u1**2 + u2**2)
    )


@theorem
def squared_spin_is_at_most_the_semi_major_axis():
    """For a bound pair, e = -eps > 0, u^2 = 2/r - 2e, s^2 <= r^2 u^2 = 2r - 2 r^2 e <= 1/(2e) = a.
    The gap is (1 - 2 r e)^2/(2e) >= 0.
    """
    r, e = unknown("r"), unknown("e")
    with given(r > 0, e > 0):
        return show(1 / (2 * e) - (2 * r - 2 * r**2 * e) == (1 - 2 * r * e) ** 2 / (2 * e))


@theorem
def squared_spin_bound_follows():
    """s2 + w2 = r^2 u^2, w2 >= 0, u^2 = 2/r - 2e imply 2 e s2 <= 1, i.e. s^2 <= a."""
    s2, w2, r, e, u2 = (unknown(s) for s in ("s2", "w2", "r", "e", "u2"))
    with given(
        r > 0,
        e > 0,
        w2 >= 0,
        u2 * r == 2 - 2 * e * r,
        s2 + w2 == r**2 * u2,
    ):
        return show(2 * e * s2 <= 1)


# ---------------------------------------------------------------------------
# Part 4. Exact rational witness that the data of U_c exist (initial conditions only).
# Masses 3/4, 1/4, 1: K = 2. Inner relative q = (3/2, 0), u = (0, 3/4): apocentre of an
# ellipse with eps = -37/96, s = 9/8, e = 5/32, periapsis 81/74 >= 1. Outer H = 4, S = 10^4.
# ---------------------------------------------------------------------------


@theorem
def witness_inner_energy_and_floor():
    """eps = u^2/2 - 1/r = -37/96 <= -1/4; s = 9/8; e^2 = 1 + 2 eps s^2 = 25/1024 so e = 5/32;
    a = 48/37 and the periapsis a (1-e) = 81/74 >= 1.
    """
    r = exact("3/2")
    u = exact("3/4")
    eps = u**2 / 2 - 1 / r
    s = r * u
    e2 = 1 + 2 * eps * s**2
    a = -1 / (2 * eps)
    e = exact("5/32")
    return all(
            [
                show(eps == exact("-37/96")),
                show(eps <= exact("-1/4")),
                show(s == exact("9/8")),
                show(e2 == e**2),
                show(a * (1 - e) == exact("81/74")),
                show(a * (1 - e) >= 1),
                show(r == a * (1 + e)),
            ]
        )


@theorem
def witness_outer_data():
    """K = 2, S = 10^4, H = |Y x V| = 4 gives P = H^2/K = 8, T = H^2/S = 16/10^4,
    |V| = H/S = 4/10^4, r_p = S T/(2K-T) just above 4 = P/2 (4.0016). Y.V = 0 holds by choosing V perpendicular.
    The point is only that the launch data are admissible: rational, all gaps >= 1, E <= -1/4.
    """
    K = exact("2")
    S = exact("10000")
    H = exact("4")
    T = H**2 / S
    P = H**2 / K
    rp = S * T / (2 * K - T)
    return all(
            [
                show(P == 8),
                show(T == exact("16/10000")),
                show(rp > 4),
                show(rp < exact("4.002")),
                show(T / 2 - K < 0),
            ]
        )


# ---------------------------------------------------------------------------
# Part 5. Named steps that are not shown.
# ---------------------------------------------------------------------------


@theorem
def fall_tracks_kepler_to_first_pericentre():
    """NOT shown. The true third-body orbit on [0, t1] stays within a relative O(P^-2) of
    the point-mass fall in h, with tidal torque Delta h <= C r^2 r_p^(-3/2) (r = inner separation
    <= 2 a_inner) and r_p(true) = r_p(Kepler) (1 + O(P^-2)), for P >= P0. Needs a bootstrap on
    the quadrupole force over time ~ S^(3/2), including the region R ~ S where h is tiny.
    """
    return sorry(
        "bootstrap: third-body orbit follows the Kepler fall from R = S to R ~ r_p, with "
        "quadrupole torque integral of order r^2 r_p^(-3/2) and relative error O(P^-2) in r_p"
    )


@theorem
def first_pass_energy_kick_formula():
    """NOT shown. Delta(eps_inner) = - rho Delta B = A(P) f(phi) (1 + o(1)), A(P) = exp(-c P^(3/2))
    up to power factors, f continuous in the inner phase phi, for P0 <= P. Textbook form: Heggie 1975,
    Roy and Haddow 2003. Not read.
    """
    return sorry(
        "exponentially small energy exchange in a slow parabolic-like flyby, with explicit "
        "continuous dependence on the inner phase and a lower bound for the amplitude"
    )


@theorem
def kick_takes_both_signs_in_the_inner_phase():
    """NOT shown. f in the previous step changes sign on the circle of inner phases. Then, by
    the intermediate value theorem in the launch phase, a first-return apocentre S' with
    S'^(-1) in (0, S^(-c)) is attained, so no bound R <= S^c holds on U_c with P <= (ln S/a)^(2/3).
    """
    return sorry("sign change of the Melnikov-type amplitude f(phi); closes the refutation of the bound")


@theorem
def plunge_with_P_below_P0_is_a_non_hierarchical_encounter():
    """NOT shown. For P <= P0 no description by inner Kepler elements holds at pericentre.
    The outcome (hit, positive-speed escape, compact motion, new far orbit) is not decided by E, L.
    """
    return sorry("classification of the exact near-radial three-body encounter for P <= P0, by exact test")


@theorem
def nohit_forever_set_is_nonempty_in_U_c():
    """NOT shown. Existence of a rational launch in U_c that never hits. Only the launch data are shown
    to exist (witness_outer_data, witness_inner_energy_and_floor).
    """
    return sorry("existence of an all-time NOHIT orbit with Y.V = 0 and S T <= C0 (ln S)^(2/3)")
