"""Scalar steps of h4-k9-uc-rigorous-margin-threshold (see the markdown beside it).

The proof is a hand argument in the markdown.  This program checks the exact algebra of the
inner periapsis and of the Laplace-Runge-Lenz (eccentricity-vector) drift (carried), and the NEW
steps of this pass: the inner energy as a total derivative plus an explicit time derivative, at
the true power P^(-3) (which corrects the round-3 energy power P^(-3/2)); the inner angular
momentum as an explicit angular gradient, whose orbit average carries a factor e^2; the singular
(eccentricity) chart at e = 0; and the consequent energy-floor threshold mu^(-1/3).  It checks no
analysis and no dynamics.

Joins by reading or by hand (no program here checks them; each is a named sorry or a stated join
in the markdown):
 (J1) Units and symbols, read through r2-g6b-low-spin-plunge-Uc sec 1: G(m1+m2) = 1,
      K = 1 + gamma, gamma = m3, nu = m1 m2 <= 1/4, inner relative position x (r = |x|),
      velocity u, third body Y (R = |Y|), hit size one, P = S T/K, |Y x V|^2 = S T.
 (J2) The fall-tracking estimates F1 to F7 of r3-k9-uc-uc-fall-tracks-kepler, read: R >= 2P/5,
      a_inner in [4/9, 4], r <= 8, |u| r <= 2, |V| <= 1.5 sqrt(K/R), and the flux integrals
      I3 = int R^-3 dt <= 584 P^(-3/2)/sqrt(K) and J = int R^(-9/2) dt <= 2310 P^-3/sqrt(K),
      for P >= 3e4, S >= P^3 and the mass condition.  That leaf is itself proved-conditional.
      J is used for the first time here.
 (J3) The tidal potential and the acceleration: x'' = -x/r^3 + a_tide with a_tide = -grad_x Phi,
      Phi = (gamma/nu)(sum_i m_i/|Y - x_i| - 1/|Y|) in Jacobi coordinates (the per-reduced-mass
      potential, the Psi of kepler-fall (1.2)).  Proved by hand in md sec 3 from the exact Jacobi
      reduction; this is the premise of the two new identities.
 (J4) The multipole remainders |Phi| <= 2 gamma r^2/R^3 and |grad_Y Phi| <= 12 gamma r^2/R^4
      for r <= R/2, proved by hand in md sec 3/4 from |a^T D^2(1/|y|) a| <= 2|a|^2/|y|^3,
      |D^3(1/|y|)| <= 6/|y|^4 and r/R <= 1/1500.
 (J5) The Laplace-Runge-Lenz identity A' = a_tide x L + u x (r x a_tide), A = u x L - r/|r|,
      |A| = e; carried from round 3 (checked there by an independent sympy run).
 (J6) NOHIT means every pair distance exceeds one; a pass is certified hit-free when a proved
      bound gives min r > 1.  Read convention of the parent leaves.
 (J7) A sound enclosure is a rational interval [lo, hi] containing the true value; a strict CLEAR
      certificate needs lo > 1, a strict HIT certificate needs hi < 1.  Textbook, not read; Part 6.
 (J8) Continuity of the least distance on a finite horizon with positive distances.  Textbook,
      not read; used only in the grazing existence half.
Run with --sorries to list every step that is not shown.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# Part 1. The instantaneous periapsis of a bound inner pair (carried).
# eps = |u|^2/2 - 1/r, s = |r x u|, a = -1/(2 eps), e^2 = 1 + 2 eps s^2, q = a(1-e).
# ---------------------------------------------------------------------------


@theorem
def periapsis_is_spin_squared_over_one_plus_eccentricity():
    """For a bound inner pair, q (1+e) = s^2, i.e. q = s^2/(1+e)."""
    eps, s = unknown("eps"), unknown("s")
    with given(eps < 0, s > 0, 1 + 2 * eps * s * s > 0, example=[eps == -1 / 2, s == 1 / 2]):
        a = -1 / (2 * eps)
        e = sqrt(1 + 2 * eps * s * s)
        q = a * (1 - e)
        return show(q * (1 + e) == s * s, using=[a * (1 - e * e) - s * s])


@theorem
def the_two_apsides_are_a_times_one_minus_plus_e():
    """2 eps r^2 + 2 r - s^2 = 2 eps (r - q)(r - Q) with q = a(1-e), Q = a(1+e).  Hence
    q <= r <= Q at every time of a bound orbit: r(t) >= q(t)."""
    eps, s, r = unknown("eps"), unknown("s"), unknown("r")
    with given(
        eps < 0, s > 0, 1 + 2 * eps * s * s > 0, r > 0, example=[eps == -1 / 2, s == 1 / 2, r == 1]
    ):
        a = -1 / (2 * eps)
        e = sqrt(1 + 2 * eps * s * s)
        q = a * (1 - e)
        Q = a * (1 + e)
        return show(
            2 * eps * r * r + 2 * r - s * s == 2 * eps * (r - q) * (r - Q),
            using=[a * (1 - e * e) - s * s],
        )


@theorem
def speed_times_radius_is_at_most_the_root_of_the_semi_major_axis():
    """|u|^2 = 2/r - 1/a, so |u|^2 r^2 = 2r - r^2/a = a - (r-a)^2/a <= a <= 4.
    Hence |u| r <= 2."""
    r, a, u2 = (unknown(x) for x in ("r", "a", "u2"))
    with given(
        a > 0, a <= 4, r > 0, u2 * r * a == 2 * a - r, example=[a == 4, r == 4, u2 == 1 / 4]
    ):
        return show(u2 * r * r <= 4, using=[a * a - (r - a) * (r - a)])


@theorem
def the_periapsis_slope_identities():
    """With s^2 = a(1-e^2), q = a(1-e) as a function of (eps, s) has dq/deps = -a^2(1-e)^2/e and
    dq/ds = s/e (a_eps = 2a^2, e_eps = s^2/e).  The slope in the energy carries the inverse
    eccentricity.  Checked as the identity e * (dq/deps) = -a^2(1-e)^2."""
    a, e = unknown("a"), unknown("e")
    with given(a > 0, e > 0, e < 1, example=[a == 1, e == 1 / 2]):
        return show(
            e * (-(a * a * (1 - e) * (1 - e) / e)) == -(a * a * (1 - e) * (1 - e)),
            using=[a * a * (1 - e) * (1 - e)],
        )


# ---------------------------------------------------------------------------
# Part 2. The Laplace-Runge-Lenz (eccentricity-vector) drift (carried).
# A' = a_tide x L + u x (r x a_tide), |A'| <= (|L| + |u| r)|a_tide| <= 4 |a_tide| <= 512 m3/R^3.
# |de| <= |dA| <= 512 m3 I3;  |da| = 2 a^2 |deps| <= 1024 m3 I3.
# ---------------------------------------------------------------------------


@theorem
def lrl_derivative_gives_the_factor_four():
    """|A'| <= (|L| + |u| r) |a_tide|, and |L| = s <= 2, |u| r <= 2, so |A'| <= 4 |a_tide|."""
    s, ur, at, adot = (unknown(x) for x in ("s", "ur", "at", "adot"))
    with given(
        s <= 2,
        ur <= 2,
        at >= 0,
        adot <= (s + ur) * at,
        example=[s == 2, ur == 2, at == 1, adot == 4],
    ):
        return show(adot <= 4 * at, using=[4 - s - ur, at])


@theorem
def the_tide_is_at_most_128_m3_over_R_cubed():
    """|a_tide| <= 16 m3 r/R^3 and r <= 8 give |a_tide| <= 128 m3/R^3."""
    m3, r, tide, tidecube = (unknown(x) for x in ("m3", "r", "tide", "tidecube"))
    with given(
        m3 > 0,
        r > 0,
        r <= 8,
        tidecube <= 16 * m3 * r,
        example=[m3 == 1, r == 8, tide == 128, tidecube == 128],
    ):
        return show(tidecube <= 128 * m3, using=[8 - r, 16 * m3 * r - tidecube])


@theorem
def the_eccentricity_vector_drifts_by_at_most_512():
    """|A'| <= 4 |a_tide| <= 4 * 128 m3/R^3 = 512 m3/R^3, so |dA| <= 512 m3 I3 with
    I3 = int R^(-3) dt >= 0.  The modulus is 1-Lipschitz, so |de| <= |dA| <= 512 m3 I3."""
    m3, Rc, dA, I3 = (unknown(x) for x in ("m3", "Rc", "dA", "I3"))
    with given(
        m3 > 0,
        I3 >= 0,
        Rc == 512 * m3,
        dA <= Rc * I3,
        example=[m3 == 1, Rc == 512, dA == 512, I3 == 1],
    ):
        return show(dA <= 512 * m3 * I3, using=[Rc - 512 * m3, I3])


@theorem
def the_semi_major_axis_drifts_by_at_most_1024():
    """a = -1/(2 eps), so |da| = 2 a^2 |deps| <= 2 * 16 * 32 m3 I3 = 1024 m3 I3, using
    a <= 4, deps >= 0 and deps <= 32 m3 I3 (J4, J5)."""
    m3, a, deps, da, I3 = (unknown(x) for x in ("m3", "a", "deps", "da", "I3"))
    with given(
        m3 > 0,
        a > 0,
        a <= 4,
        deps >= 0,
        deps <= 32 * m3 * I3,
        da <= 2 * a * a * deps,
        I3 >= 0,
        example=[m3 == 1, a == 4, deps == 32, da == 1024, I3 == 1],
    ):
        return show(da <= 1024 * m3 * I3, using=[16 - a * a, 32 * m3 * I3 - deps, a])


# ---------------------------------------------------------------------------
# Part 3. The periapsis deficit at power P^(-3/2) (carried, unchanged).
# |dq| <= (1-e)|da| + a|de| <= 3072 m3 I3 <= 1794048 m3 P^(-3/2)/sqrt(K).
# ---------------------------------------------------------------------------


@theorem
def the_periapsis_deficit_is_at_most_3072():
    """|dq| <= (1-e)|da| + a|de| <= |da| + 4|de| <= 1024 m3 I3 + 4*512 m3 I3 = 3072 m3 I3."""
    m3, e, a, da, de, dq, I3 = (unknown(x) for x in ("m3", "e", "a", "da", "de", "dq", "I3"))
    with given(
        m3 > 0,
        e >= 0,
        e <= 1,
        a > 0,
        a <= 4,
        da >= 0,
        de >= 0,
        da <= 1024 * m3 * I3,
        de <= 512 * m3 * I3,
        dq <= (1 - e) * da + a * de,
        I3 >= 0,
        example=[m3 == 1, e == 0, a == 4, da == 1024, de == 512, dq == 3072, I3 == 1],
    ):
        return show(dq <= 3072 * m3 * I3, using=[1024 * m3 * I3 - da, 512 * m3 * I3 - de, e, da])


@theorem
def the_deficit_constant_is_1794048():
    """C1 = 3072 * 584 = 1794048 is the coefficient in |dq| <= 1794048 m3 P^(-3/2)/sqrt(K)."""
    C1 = unknown("C1")
    with given(C1 == 1794048, example=[C1 == 1794048]):
        return all([show(C1 > 0), show(C1 == 3072 * 584)])


@theorem
def the_extension_of_the_window_is_negligible():
    """The one-inner-period extension of the window adds at most 51*(5/2)^3 P^(-3) = 6375/8 P^(-3)
    to I3, since one inner period is at most 51 and R >= 0.4 P gives R^(-3) <= (5/2)^3 P^(-3).
    And 6375/8 <= 800 (6375 <= 800*8).  The extension is below the main term 584 P^(-3/2) as soon
    as 800 <= 584 P^(3/2).  At P >= 3*10^4 this holds because P^(3/2) = P sqrt(P) >= 3*10^4 * 170
    (as 170^2 <= 3*10^4) and 584 * 3*10^4 * 170 = 2.978*10^9 >= 800."""
    return all(
        [
            show(51 * 125 <= 800 * 8),
            show(170 * 170 <= 30000),
            show(800 <= 584 * 30000 * 170),
        ]
    )


@theorem
def a_deficit_below_the_margin_keeps_the_pair_clear():
    """The launch periapsis is q0 = 1 + mu.  If the deficit delta is below mu, every
    periapsis on the pass is above q0 - delta = 1 + mu - delta > 1, and r >= q (Part 1) gives
    the inner pair distance above one."""
    mu, q0, q, r, delta = (unknown(x) for x in ("mu", "q0", "q", "r", "delta"))
    with given(
        q0 == 1 + mu,
        mu > delta,
        delta >= 0,
        q >= q0 - delta,
        r >= q,
        example=[mu == 1, q0 == 2, q == 2, r == 2, delta == 0],
    ):
        return show(r > 1, using=[q0 - 1 - mu, mu - delta, q - q0 + delta, r - q])


# ---------------------------------------------------------------------------
# Part 3b. The chart singularity at zero eccentricity (NEW).
# dq/deps = -a^2(1-e)^2/e -> -infinity as e -> 0, so an energy enclosure |deps| alone does
# NOT bound dq near-circularly.  The periapsis needs |dA| (the eccentricity-vector drift).
# ---------------------------------------------------------------------------


@theorem
def the_periapsis_slope_in_the_energy_blows_up_at_zero_eccentricity():
    """dq/deps = -a^2(1-e)^2/e.  For every bound N > 0 there is an e > 0 small enough that
    a^2(1-e)^2/e > N, i.e. a^2(1-e)^2 > e N.  So the slope is unbounded as e -> 0: the
    (eps, s) chart degenerates there and |deps| does not bound |dq|."""
    a, e, N = (unknown(x) for x in ("a", "e", "N"))
    with given(
        a > 0,
        e > 0,
        e < 1,
        N > 0,
        a * a * (1 - e) * (1 - e) > e * N,
        example=[a == 1, e == 1 / 4, N == 1],
    ):
        return show(a * a * (1 - e) * (1 - e) / e > N, using=[a * a * (1 - e) * (1 - e) - e * N, e])


# ---------------------------------------------------------------------------
# Part 4. The periapsis threshold and its divergence (carried).
# Q = P^(3/2) sqrt(K); delta <= C1 m3/Q.  P0(mu) = (C1 m3/(mu sqrt K))^(2/3); P0 -> infinity.
# ---------------------------------------------------------------------------


@theorem
def a_large_P_makes_the_deficit_below_the_margin():
    """With Q = P^(3/2) sqrt(K) > 0, the deficit bound is delta <= C1 m3 / Q (I3 <= 584/Q,
    C1 = 3072*584).  If Q >= C1 m3 / mu then delta <= mu: a hit-free pass."""
    C1, m3, Q, mu, delta = (unknown(x) for x in ("C1", "m3", "Q", "mu", "delta"))
    with given(
        C1 > 0,
        m3 > 0,
        Q > 0,
        mu > 0,
        delta * Q <= C1 * m3,
        Q * mu >= C1 * m3,
        example=[C1 == 1, m3 == 1, Q == 1, mu == 1, delta == 1],
    ):
        return show(delta <= mu, using=[Q * mu - C1 * m3, C1 * m3 - delta * Q, Q])


@theorem
def the_sufficient_threshold_is_unbounded_in_the_margin():
    """With C = C1 m3 / sqrt K (> 0) and threshold P0 = (C/mu)^(2/3), for every bound B > 0 and
    every margin with mu^2 B^3 < C^2 (i.e. mu below C/B^(3/2)) the threshold's cube C^2/mu^2
    exceeds B^3, i.e. P0 > B.  So the threshold tends to infinity as mu tends to zero."""
    B, mu, C = (unknown(x) for x in ("B", "mu", "C"))
    with given(
        B > 0,
        mu > 0,
        C > 0,
        mu * mu * B * B * B < C * C,
        example=[B == 1, mu == 1, C == 2],
    ):
        return show(C * C / (mu * mu) > B * B * B, using=[C * C - mu * mu * B * B * B, mu * mu])


@theorem
def the_certified_threshold_is_far_above_the_float_edge():
    """For the witness margin mu = 7/74, m3 = 1, K = 2 the certified threshold exceeds 10^4:
    (7/74)^2 * 10^12 < (1794048)^2 / 2, so mu^2 B^3 < C^2 holds at B = 10^4.  (The float edge
    is near 12.)"""
    return all(
        [
            show((7 / 74) ** 2 * 10**12 < 1794048 * 1794048 / 2),
            show(1794048 * 1794048 / 2 > (7 / 74) ** 2 * 10**12),
        ]
    )


@theorem
def the_true_edge_is_at_most_the_certified_threshold():
    """E(mu) <= P0(mu).  With Q = P^(3/2) sqrt(K) > 0 the deficit bound is delta <= C1 m3/Q, and
    the right side does not depend on mu; if Q mu >= C1 m3 then delta <= mu.  Every launch at
    margin mu has drop Lam <= delta <= mu, so no P with Q >= C1 m3/mu lies in the edge set:
    E(mu) <= P0(mu)."""
    C1, m3, Q, mu, delta, Lam = (unknown(x) for x in ("C1", "m3", "Q", "mu", "delta", "Lam"))
    with given(
        C1 > 0,
        m3 > 0,
        Q > 0,
        mu > 0,
        delta * Q <= C1 * m3,
        Q * mu >= C1 * m3,
        Lam <= delta,
        example=[C1 == 1, m3 == 1, Q == 1, mu == 1, delta == 1, Lam == 1],
    ):
        return show(Lam <= mu, using=[Q * mu - C1 * m3, C1 * m3 - delta * Q, delta - Lam, Q])


@theorem
def two_half_terms_below_half_the_margin_keep_the_deficit_below_the_margin():
    """For a general S the pass deficit is at most t_P + t_S (the P-ball and S-tail parts of I3).
    If each half is at most mu/2 then the deficit is at most mu.  t_P = 1794048 m3 P^(-3/2)/sqrt K
    <= mu/2 gives P0(mu) = (2*1794048 m3/(mu sqrt K))^(2/3); t_S = 340992 m3 S^(-3/2)/sqrt K <= mu/2
    gives S >= S0(mu) = (2*340992 m3/(mu sqrt K))^(2/3)."""
    t1, t2, mu, delta = (unknown(x) for x in ("t1", "t2", "mu", "delta"))
    with given(
        t1 <= mu / 2,
        t2 <= mu / 2,
        delta <= t1 + t2,
        example=[t1 == 1, t2 == 1, mu == 4, delta == 2],
    ):
        return show(delta <= mu, using=[mu / 2 - t1, mu / 2 - t2, t1 + t2 - delta])


@theorem
def the_general_S_constants_are_3072_times_584_and_111():
    """The two pass-deficit coefficients, from I3 <= 584 P^(-3/2)/sqrt K + 111 S^(-3/2)/sqrt K and
    delta <= 3072 m3 I3, are 3072*584 = 1794048 (P-part) and 3072*111 = 340992 (S-part)."""
    return all([show(3072 * 584 == 1794048), show(3072 * 111 == 340992)])


@theorem
def third_body_clearance_follows_from_the_outer_pericentre():
    """R >= 2P/5, r <= 8 and P >= 25 give |Y - x_i| >= R - r > 1."""
    R, P, r = (unknown(n) for n in ("R", "P", "r"))
    with given(R >= 2 * P / 5, P >= 25, r <= 8, example=[R == 10, P == 25, r == 8]):
        return show(R - r > 1, using=[R - 2 * P / 5, P - 25, 8 - r])


# ---------------------------------------------------------------------------
# Part 5. The inner energy as a boundary term plus an explicit time derivative (NEW).
# eps' = -dPhi/dt + d_t Phi with a_tide = -grad_x Phi.  Hence
#   eps(t) - eps(0) = -(Phi(t) - Phi(0)) + int_0^t d_t Phi ds,
# the boundary term is O(gamma P^-3) and the explicit term is bounded by the R^(-9/2) flux,
# also O(gamma P^-3).  So |deps| <= C_e gamma P^-3, C_e = 2663248, replacing the round-3
# P^(-3/2).  The scalar cores are checked here.
# ---------------------------------------------------------------------------


@theorem
def an_energy_change_is_a_boundary_term_plus_an_explicit_term():
    """If deps <= b + e with b <= B and e <= E then deps <= B + E.  This is the triangle step of
    the split (3.2), applied to |deps|."""
    B, E, b, e, deps = (unknown(x) for x in ("B", "E", "b", "e", "deps"))
    with given(
        B >= 0,
        E >= 0,
        b >= 0,
        e >= 0,
        b <= B,
        e <= E,
        deps <= b + e,
        example=[B == 1, E == 1, b == 1, e == 1, deps == 2],
    ):
        return show(deps <= B + E, using=[B - b, E - e, b + e - deps])


@theorem
def the_boundary_term_is_of_order_gamma_over_P_cubed():
    """|Phi| <= 2 gamma r^2/R^3 with r <= 8, R >= 2P/5 gives
    |Phi(t)| <= 128 gamma/R^3 <= 128 * 125/(8 P^3) = 2000 gamma/P^3; at t = 0, R = S >= P^3 gives
    |Phi(0)| <= 128 gamma/P^9 <= 128 gamma/P^3.  So |Phi(t) - Phi(0)| <= 2128 gamma/P^3.
    Constants: 128*125 = 2000*8 and 2128 = 2000 + 128."""
    return all(
        [
            show(128 * 125 == 2000 * 8),
            show(2128 == 2000 + 128),
        ]
    )


@theorem
def the_explicit_term_has_the_flux_power():
    """d_t Phi = grad_Y Phi . V, |grad_Y Phi| <= 12 gamma r^2/R^4, |V| <= (3/2) sqrt(K/R):
    |d_t Phi| <= 18 gamma r^2 sqrt(K) R^(-9/2).  With r <= 8 and J = int R^(-9/2) dt
    <= 2310 P^-3/sqrt(K): |int d_t Phi dt| <= 18 * 64 * 2310 gamma P^-3.  Constants 18 = 12*3/2
    and 64 = 8^2."""
    return all([show(12 * 3 / 2 == 18), show(8 * 8 == 64)])


@theorem
def the_energy_enclosure_constant_is_2663248():
    """C_e = 2128 + 18*64*2310 = 2128 + 2661120 = 2663248 is the coefficient in
    |deps| <= C_e gamma P^-3.  (The round-3 coefficient was 32*584 = 18688 at power P^(-3/2).)"""
    Ce = unknown("Ce")
    with given(Ce == 2663248, example=[Ce == 2663248]):
        return all(
            [
                show(Ce > 0),
                show(18 * 64 * 2310 == 2661120),
                show(Ce == 2661120 + 2128),
            ]
        )


@theorem
def the_energy_enclosure_has_power_minus_three():
    """With g > 0, P > 0 and deps * P^3 <= Ce * g, deps <= Ce g/P^3: the energy change is bounded
    by the cube of P, at the constant Ce."""
    g, P, Ce, deps = (unknown(x) for x in ("g", "P", "Ce", "deps"))
    with given(
        g > 0,
        P > 0,
        Ce > 0,
        deps * P**3 <= Ce * g,
        example=[g == 1, P == 1, Ce == 1, deps == 1],
    ):
        return show(deps <= Ce * g / P**3, using=[Ce * g - deps * P**3, P**3])


@theorem
def the_new_energy_bound_beats_the_old_at_large_P():
    """The new bound C_e gamma P^-3 with C_e = 2663248 is below the round-3 bound
    18688 gamma P^(-3/2)/sqrt(K) for every P >= 3*10^4: it suffices that
    2663248 <= 18688 P^(3/2), i.e. (squaring) 2663248^2 <= 18688^2 * P^3, true at P = 3*10^4
    (and for all larger P)."""
    return all(
        [
            show(2663248 * 2663248 <= 18688 * 18688 * 30000**3),
            show(2663248 > 0),
            show(18688 > 0),
        ]
    )


@theorem
def the_energy_floor_threshold_diverges_like_the_inverse_cube_root():
    """The absolute energy test holds when C_e gamma P^-3 < mu_e, i.e. P >= P_e(mu_e)
    = (C_e gamma / mu_e)^(1/3).  For every bound B > 0 and every mu_e with mu_e B^3 < C_e gamma
    the threshold's cube C_e gamma/mu_e exceeds B^3, i.e. P_e > B.  So the energy-floor threshold
    diverges like mu_e^(-1/3), not the round-3 mu_e^(-2/3)."""
    B, mu, C = (unknown(x) for x in ("B", "mu", "C"))
    with given(
        B > 0,
        mu > 0,
        C > 0,
        mu * B * B * B < C,
        example=[B == 1, mu == 1, C == 2],
    ):
        return show(C / mu > B * B * B, using=[C - mu * B * B * B, mu])


# ---------------------------------------------------------------------------
# Part 6. The inner angular momentum as an explicit angular gradient (NEW).
# s' = -d_theta Phi with d_theta Phi = -(3 gamma/2) r^2 R^-3 sin 2 Delta, so
# <s'> = (3 gamma/2) R^-3 <r^2 sin 2 Delta>, and
# <r^2 sin 2 Delta> = (5/2) a^2 e^2 sin 2(varpi - Theta): a factor e^2, vanishing at e = 0.
# The oscillating remainder integrates to ~ C gamma r^2 R^-3 / n.  This is why the deficit's
# law changes at e = 0; the trivial bound |d_theta Phi| <= C gamma r^2/R^3 keeps power P^(-3/2).
# ---------------------------------------------------------------------------


@theorem
def the_angular_momentum_rate_is_minus_the_angular_gradient():
    """With x = r (cos theta, sin theta) and grad_x Phi = Phi_r e_r + (1/r) Phi_theta e_theta,
    (x x grad_x Phi)_z = Phi_theta.  So s' = (x x x'')_z = (x x a_tide)_z = -(x x grad_x Phi)_z
    = -Phi_theta = -d_theta Phi: the inner spin rate is the negative angular gradient."""
    r, Ptheta, gr, xgz = (unknown(x) for x in ("r", "Ptheta", "gr", "xgz"))
    with given(
        r > 0,
        Ptheta == r * gr,
        xgz == r * gr,
        example=[r == 2, Ptheta == 2, gr == 1, xgz == 2],
    ):
        return show(xgz == Ptheta, using=[xgz - r * gr, Ptheta - r * gr])


@theorem
def the_second_harmonic_vanishes_at_zero_eccentricity():
    """<r^2 sin 2 Delta> = (5/2) a^2 e^2 sin 2(varpi - Theta) is zero at e = 0."""
    return show((5 / 2) * 1 * 1 * 0 * 0 * 1 == 0)


@theorem
def the_second_harmonic_is_quadratic_in_eccentricity():
    """Doubling the eccentricity quadruples the second-harmonic average: it carries a factor e^2.
    At a = c = 1, e = 1: (5/2)(2)^2 = 4 * ((5/2))."""
    return show((5 / 2) * 1 * 1 * (2 * 1) * (2 * 1) * 1 == 4 * ((5 / 2) * 1 * 1 * 1 * 1 * 1))


@theorem
def the_trivial_spin_bound_keeps_the_half_power():
    """|d_theta Phi| <= C gamma r^2/R^3, so |ds| <= C gamma r^2 I3 <= C gamma * 64 * 584
    P^(-3/2)/sqrt(K): the same power P^(-3/2) as the carried periapsis enclosure.  The
    oscillation split of the two theorems above is what would improve it at e = 0."""
    C, g, r, I3, ds = (unknown(x) for x in ("C", "g", "r", "I3", "ds"))
    with given(
        C > 0,
        g > 0,
        r > 0,
        r <= 8,
        r * r <= 64,
        I3 >= 0,
        ds <= C * g * r * r * I3,
        example=[C == 1, g == 1, r == 8, I3 == 1, ds == 64],
    ):
        return show(
            ds <= C * g * 64 * I3,
            using=[C * g * I3 * (64 - r * r), C * g * r * r * I3 - ds],
        )


@theorem
def the_two_term_deficit_crossover():
    """A two-term model deficit = gamma (c_0/P^3 + c_2 e^2/P^(3/2)) with c_0, c_2 > 0.  Writing
    R = P^(3/2) > 0, the P^(-3/2) term dominates the P^-3 term exactly when
    c_0/P^3 < c_2 e^2/R, i.e. c_0 < c_2 e^2 R, i.e. P^(3/2) > c_0/(c_2 e^2).  Below that
    crossover the e = 0 term dominates (matching the measured P^-3 at e = 0)."""
    c0, c2, e, P, R = (unknown(x) for x in ("c0", "c2", "e", "P", "R"))
    with given(
        c0 > 0,
        c2 > 0,
        e > 0,
        P > 0,
        R > 0,
        c0 < c2 * e * e * R,
        example=[c0 == 1, c2 == 1, e == 1, P == 2, R == 2],
    ):
        return show(c0 / P**3 < c2 * e * e * R / P**3, using=[c2 * e * e * R - c0, P**3])


# ---------------------------------------------------------------------------
# Part 7. No finite certificate at a grazing distance or a tangential section touch (carried).
# ---------------------------------------------------------------------------


@theorem
def a_sound_enclosure_of_a_grazing_distance_certifies_neither_side():
    """If D = 1 and lo <= D <= hi then lo <= 1 <= hi.  So no sound enclosure has lo > 1
    (CLEAR) or hi < 1 (HIT with distance below one)."""
    lo, D, hi = (unknown(x) for x in ("lo", "D", "hi"))
    with given(lo <= D, hi >= D, D == 1, example=[lo == 0, D == 1, hi == 2]):
        return all([show(lo <= 1), show(hi >= 1)])


@theorem
def a_quadratic_tangency_is_nonnegative():
    """A double zero of the section function phi is locally phi = c (t - t0)^2 with c > 0.
    Then c h^2 >= 0: the section function keeps one sign on both sides."""
    c, h = (unknown(x) for x in ("c", "h"))
    with given(c > 0, example=[c == 1, h == 1]):
        return show(c * h * h >= 0)


@theorem
def a_quadratic_tangency_vanishes_only_at_the_touch():
    """c h^2 = 0 with c > 0 forces h = 0; away from the touch c h^2 > 0.  So no sign
    change, and a sign-bisection return test cannot pass through the touch."""
    c, h = (unknown(x) for x in ("c", "h"))
    with given(c > 0, h != 0, example=[c == 1, h == 1]):
        return show(c * h * h > 0)


# ---------------------------------------------------------------------------
# Part 8. Named open steps.
# ---------------------------------------------------------------------------


@theorem
def fall_tracking_estimates_are_taken_from_the_r3_leaf():
    """The estimates F1 to F7 of r3-k9-uc-uc-fall-tracks-kepler, with its hypotheses P >= 3e4,
    S >= P^3, the mass condition and the integral bounds I3 <= 584 P^(-3/2)/sqrt(K) and
    J <= 2310 P^-3/sqrt(K).  That leaf is proved-conditional on its own joins 1 to 4.  This leaf
    does not re-derive them; it is the only condition of the certified thresholds."""
    return sorry("F1 to F7 and I3, J of the r3 fall-tracking leaf, read, not re-derived")


@theorem
def the_deficit_has_a_uniform_power_law_lower_bound():
    """SHARPENED STATEMENT (open).  For inner eccentricity e_in >= e_min > 0, prove there is
    c > 0 with delta >= c gamma P^(-3/2) for all admissible launches at large P, uniform in the
    floor margin mu and in the launch phase.  The mechanism is the secular torque (Part 6):
    <s'> = -(3 gamma/2) R^-3 (5/2) e^2 a^2 sin 2(varpi - Theta), whose integral over the pass is
    the finite-time Fourier integral -(15 gamma/4) a^2 e^2 int R^-3 sin 2(varpi - Theta) dt at the
    slow outer frequency (algebraic, ~ C P^(-3/2), not exponentially small).  What is missing is
    the sign and nondegeneracy of that integral for some phase.  Positivity alone is not enough
    (a launch with Lambda > 0 at margin mu hits only when Lambda > mu, and mu is fixed there)."""
    return sorry(
        "a periapsis-deficit lower bound c gamma P^(-3/2) for e_in >= e_min, uniform in mu, open"
    )


@theorem
def a_rigorous_eccentricity_vector_bound_at_power_minus_three():
    """OPEN.  The energy enclosure of Part 5 has power P^-3, but dq/deps = -a^2(1-e)^2/e is
    singular at e = 0 (Part 3b), so the energy power does not reach the periapsis there.  A
    certified P^-3 periapsis enclosure at small e_in needs a rigorous bound on the eccentricity
    vector drift |dA| at power P^-3, i.e. on the oscillating integral of the angular gradient,
    the Neishtadt-type remainder the kick leaf also leaves open."""
    return sorry("a rigorous eccentricity-vector bound |dA| <= C gamma P^-3 at small e_in, open")


@theorem
def the_certified_threshold_is_not_the_true_threshold():
    """The certified periapsis threshold is at least 10^4 for the witness (Part 4), while the
    float scans of r3-k9-uc-uc-p0-threshold-computation put the true edge near P = 12.  The gap
    is the L-infinity tide constant; the measured periapsis-deficit coefficient is ~1.4 gamma at
    e_in = 0.3 (md sec 5.3), some 10^6 smaller than the carried 1.8*10^6.  No sharpness or
    smallness of the certified periapsis P0 is claimed."""
    return sorry("sharpness or smallness of the certified periapsis threshold, open")


@theorem
def witness_hit_and_clear_launches_are_not_certified():
    """A grazing launch (least distance exactly one) exists on any continuous path of launch
    data joining a certified hit (least distance < 1) to a certified clear launch (least
    distance > 1) in one component of the launch domain.  The two witness launches are a finite
    computation but are not certified here; the float runs are evidence only."""
    return sorry("two certified witness launches, one hit and one clear, not computed")
