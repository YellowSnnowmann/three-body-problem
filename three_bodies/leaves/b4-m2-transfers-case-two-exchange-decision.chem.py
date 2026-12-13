"""Leaf b4-m2-transfers-case-two-exchange-decision: the frozen Case II exchange decision.

Serves node M2 of LEAF_B.md (the frozen case M2.FROZEN), residual ids m2-transfers-r3 (frozen
reduction), m2-transfers-r7 (Case I / II split) and m2-transfers-r29 (Q_exch, the margin as a state
function). The question decided here is Q_II.

Setting. G = 1, exact rational masses m_i, m_j, m_k with m_i > 2 m_k (necessary in Case II, L1 of
m2-frozen-reduces-to-M1). E = -W < 0. The pair {i,j} is frozen by the note-107 gate, so r_ij = |q|
<= b on every safe prefix. k is the far body, R = |Q| its Jacobi distance, mu = m_i + m_j,
M = mu + m_k, nu = mu m_k/M, c = m_k mu. A turn is a time with R > S, R' = 0, R'' <= 0 (a local
maximum of R), S = max(S1, 6b). With E_pair the Kepler energy of {i,j} and u = E_pair - E, at a turn
(2/21) c/R <= u <= c/(R - b).

What this program checks, exactly (all algebra):

Part I  - the turn identities: the energy split u = Phi - K; the interaction bounds
          c/(R+b) <= Phi <= c/(R-b); the R'' <= 0 bound on the outer kinetic energy; the two-sided
          bound (2/21) c/R <= u <= c/(R-b); the margin/radius inversion R <= b + c/e.
Part II - Theorem A (the outer radial identity): Lagrange's identity and u_n R_n -> c along turns.
Part III- Theorem V (the pair virial over a window after a far turn) and the window-stays-far
          estimate.
Part IV - Case I: an explicit radius and margin (residual m2-transfers-r7), and the corollary that
          kind O forces Case II.
Part V  - the reversing symmetry of the turn map: the algebra rho Phi rho = Phi^-1 and u o rho = u
          give Delta(rho Phi x) = -Delta(x); a one-signed step law forces a zero step.
Part VI - the power-loss rate theorems: the cubic rate (Theorem R), its sharpness (Theorem S), the
          general-exponent chord bound, and the state-coboundary margin (Theorem C).
Part VII- the open statements Q_exch (residual r29) and Q_II (residual r3), as named sorries.

Joins made by reading or by hand, which no program checks (each a `sorry` below):

- note 107 sections 1, 2, 4: the gate freezes the order and gives r_ij <= b on every safe prefix.
- the Jacobi equations and the radial second derivative R R'' = |Q'|^2 - R'^2 + Q.Q'' (calculus).
- elementary real analysis: a continuous function on a compact interval has a maximum, and an
  interior maximum of a C^2 function has R' = 0 and R'' <= 0.
- that "final departure of k" means R(t) -> infinity (by reading of the_end_state).
- the Jacobi split of L and of the kinetic energy, and conservation of L and E.
- the pair equation q'' = -mu q/|q|^3 + tau and its two derivative identities.
- global existence under no hit, and the window bootstrap (Taylor remainder and continuity).
- the reversing symmetry of the turn map (hand proof in the markdown): the three-body flow commutes
  with the time-reversal involution rho: (x,v) -> (x,-v), the turn section is rho-invariant, and
  u = E_pair - E is rho-invariant, so rho Phi rho = Phi^-1 and u o rho = u.
- the general-exponent chord bound (hand, convexity of x -> (1-x)^-(p-1) on [0, 1/2]).

No float run is used as proof. Every number here is exact.
"""

from fractions import Fraction

from chemlean import *


# ---------------------------------------------------------------------------
# Part I. The turn identities.
# ---------------------------------------------------------------------------


@theorem
def the_energy_split_at_a_turn():
    """E = Ep + K - Phi with K the outer kinetic energy and Phi the interaction of k with the pair,
    so u = Ep - E = Phi - K. K >= 0, so u <= Phi."""
    Ep, E, K, Phi = (unknown(name) for name in ("Ep", "E", "K", "Phi"))
    with given(K >= 0, E == Ep + K - Phi):
        return show(Ep - E == Phi - K) and show(Ep - E <= Phi)


@theorem
def the_interaction_is_between_two_bounds():
    """r_ik, r_jk lie in [R - b, R + b] (|q| <= b, R > b). Then c/(R + b) <= Phi <= c/(R - b),
    c = m_k (m_i + m_j)."""
    R, b, c, mk, mi, mj, rik, rjk = (
        unknown(name) for name in ("R", "b", "c", "mk", "mi", "mj", "rik", "rjk")
    )
    with given(
        b > 0, R > b, R - b > 0, R + b > 0, c > 0, mk > 0, mi > 0, mj > 0, rik > 0, rjk > 0,
        rik >= R - b, rjk >= R - b, rik <= R + b, rjk <= R + b, c == mk * (mi + mj),
        example=[R == 10, b == 1, c == 22, mk == 2, mi == 1, mj == 10, rik == 10, rjk == 10],
    ):
        low = show(mk * mi / rik + mk * mj / rjk >= c / (R + b))
        high = show(mk * mi / rik + mk * mj / rjk <= c / (R - b))
        return low and high


@theorem
def a_turn_gives_the_outer_kinetic_bound():
    """At R' = 0 and R'' <= 0: R R'' = |Q'|^2 + Q.Q'' <= 0, so |Q'|^2 <= -Q.Q''. Each force term
    has F(x).Q <= R/|x|^2 <= R/(R-b)^2, so |Q'|^2 <= M R/(R-b)^2, K = nu |Q'|^2/2 <= mu m_k R/(2 (R-b)^2)."""
    q2, mq, M, mu, mk, R, b, nu, K = (
        unknown(name) for name in ("q2", "mq", "M", "mu", "mk", "R", "b", "nu", "K")
    )
    with given(
        R > b, b > 0, mu > 0, mk > 0, M > 0, nu > 0, nu * M == mu * mk,
        q2 <= mq, mq * (R - b) ** 2 <= M * R, K == nu * q2 / 2,
        example=[R == 10, b == 1, mu == 2, mk == 1, M == 3, nu == Fraction(2, 3), q2 == Fraction(1, 5),
                 mq == Fraction(3, 10), K == Fraction(1, 15)],
    ):
        g2 = (R - b) ** 2
        step1 = show(q2 * g2 <= mq * g2)
        step2 = show(q2 * g2 <= M * R, using=[step1])
        step3 = show(nu * (q2 * g2) <= nu * (M * R), using=[step2])
        return show(2 * K * g2 <= mu * mk * R, using=[step3])


@theorem
def the_two_sided_turn_bound():
    """u = Phi - K with c/(R+b) <= Phi <= c/(R-b) and K <= mu m_k R/(2 (R-b)^2), which for the
    frozen pair is c R/(2 (R-b)^2). Then c/(R+b) - c R/(2 (R-b)^2) <= u <= c/(R-b). In particular
    u <= c/(R-b). For R >= 6b the lower form is at least (2/21) c/R."""
    R, b, c, Phi, K, u = (unknown(name) for name in ("R", "b", "c", "Phi", "K", "u"))
    with given(
        b > 0, c > 0, R >= 6 * b, u == Phi - K, K >= 0,
        Phi * (R + b) >= c, Phi * (R - b) <= c, K * 2 * (R - b) ** 2 <= c * R,
        example=[R == 6, b == 1, c == 1, Phi == Fraction(1, 7), K == Fraction(1, 50), u == Fraction(43, 350)],
    ):
        u_le_Phi = show(u <= Phi)
        s1 = show(u * (R - b) <= Phi * (R - b), using=[u_le_Phi])
        s2 = show(u * (R - b) <= c, using=[s1])
        upper = show(u <= c / (R - b), using=[s2])
        Phi_ge = show(Phi >= c / (R + b))
        K_le = show(K <= c * R / (2 * (R - b) ** 2))
        lower = show(u >= c / (R + b) - c * R / (2 * (R - b) ** 2), using=[Phi_ge, K_le])
        return upper and lower


@theorem
def the_margin_at_a_turn_is_positive_from_six_b():
    """For R >= 6b, b > 0, c > 0:  c/(R+b) - c R/(2 (R-b)^2) >= (2/21) c/R > 0."""
    R, b, c = (unknown(name) for name in ("R", "b", "c"))
    with given(b > 0, c > 0, R >= 6 * b):
        exact_form = c / (R + b) - c * R / (2 * (R - b) ** 2)
        return show(exact_form >= (2 / 21) * c / R) and show((2 / 21) * c / R > 0)


@theorem
def a_margin_bounds_the_turn_radius():
    """u >= e > 0 and u <= c/(R - b) with R > b give R <= b + c/e."""
    u, e, c, R, b = (unknown(name) for name in ("u", "e", "c", "R", "b"))
    with given(e > 0, c > 0, R > b, u >= e, u * (R - b) <= c):
        return show(R - b <= c / e) and show(R <= b + c / e)


# ---------------------------------------------------------------------------
# Part II. Theorem A: the outer radial identity, u_n R_n -> c.
# ---------------------------------------------------------------------------


@theorem
def lagrange_identity_in_space():
    """|Q|^2 |P|^2 = (Q.P)^2 + |Q x P|^2 for vectors in space (a polynomial identity)."""
    x, y, z, a, b, c = (unknown(n) for n in ("x", "y", "z", "a", "b", "c"))
    dot = x * a + y * b + z * c
    cr = (y * c - z * b) ** 2 + (z * a - x * c) ** 2 + (x * b - y * a) ** 2
    return show((x**2 + y**2 + z**2) * (a**2 + b**2 + c**2) == dot**2 + cr)


@theorem
def at_a_turn_the_outer_kinetic_energy_is_angular():
    """At R' = 0: nu^2 |Q x Q'|^2 = nu^2 R^2 |Q'|^2, so K = nu |Q'|^2/2 = Lo^2/(2 nu R^2) with
    Lo^2 = nu^2 |Q x Q'|^2. If Lo^2 <= Lam^2 then K <= Lam^2/(2 nu R^2)."""
    R, nu, p2, Lo2, Lam, K = (unknown(n) for n in ("R", "nu", "p2", "Lo2", "Lam", "K"))
    with given(R > 0, nu > 0, p2 >= 0, Lo2 == nu**2 * R**2 * p2, K == nu * p2 / 2, Lo2 <= Lam**2):
        return show(K == Lo2 / (2 * nu * R**2)) and show(K <= Lam**2 / (2 * nu * R**2))


@theorem
def the_outer_angular_momentum_is_bounded():
    """|Lo| <= |L| + |Lp| (triangle inequality on L = Lp + Lo) and |Lp| = mr |q x q'| <= mr b V.
    So |Lo| <= Lam := |L| + mr b V, and Lo^2 <= Lam^2."""
    lo, lt, lp, mr, b, V = (unknown(n) for n in ("lo", "lt", "lp", "mr", "b", "V"))
    with given(lo >= 0, lt >= 0, lp >= 0, mr > 0, b > 0, V > 0, lo <= lt + lp, lp <= mr * b * V):
        bound = show(lo <= lt + mr * b * V)
        return bound and show(lo**2 <= (lt + mr * b * V) ** 2, using=[bound])


@theorem
def the_pair_speed_is_bounded():
    """Tk = mr |q'|^2/2 + nu |Q'|^2/2 = E + U = U - W with U <= Um = (m_i m_j + m_i m_k + m_j m_k)/d
    under no hit. So |q'|^2 <= V^2 := 2 (Um - W)/mr."""
    s2, S2, mr, nu, U, Um, W = (unknown(n) for n in ("s2", "S2", "mr", "nu", "U", "Um", "W"))
    with given(s2 >= 0, S2 >= 0, mr > 0, nu > 0, U <= Um, mr * s2 / 2 + nu * S2 / 2 == U - W):
        return show(s2 <= 2 * (Um - W) / mr)


@theorem
def u_times_R_tends_to_c():
    """At a turn with R >= 2b: c - (c b + Lam^2/(2 nu))/R <= u R <= c + 2 c b/R, from
    c/(R+b) <= Phi <= c/(R-b) and K <= Lam^2/(2 nu R^2). So u_n R_n -> c along turns with R_n -> inf."""
    u, R, b, c, Phi, K, Lam, nu = (unknown(n) for n in ("u", "R", "b", "c", "Phi", "K", "Lam", "nu"))
    with given(
        b > 0, c > 0, nu > 0, R >= 2 * b, K >= 0, u == Phi - K,
        Phi * (R + b) >= c, Phi * (R - b) <= c, K * (2 * nu * R**2) <= Lam**2,
        example=[R == 10, b == 1, c == 11, Phi == 1, K == 0, u == 1, nu == 1, Lam == 0],
    ):
        low = show(u * R >= c - (c * b + Lam**2 / (2 * nu)) / R)
        high = show(u * R <= c + 2 * c * b / R)
        return low and high


# ---------------------------------------------------------------------------
# Part III. Theorem V: the pair virial over a window after a far turn.
# ---------------------------------------------------------------------------


@theorem
def the_pair_virial_over_a_window():
    """Over a window of length T: (q.q')' = 2 e + mu/|q| + q.tau. With I1 = int mu/|q|, Ie = int e,
    P0, P1 the end values of q.q', Iq = int q.tau: P1 - P0 = 2 Ie + I1 + Iq. Also d <= |q| <= b gives
    mu T/b <= I1 <= mu T/d, |P| <= b V, |Iq| <= b G, and |e - e0| <= V G gives
    T (e0 - V G) <= Ie <= T (e0 + V G). Then mu/(2b) - err <= -e0 <= mu/(2d) + err,
    err = b V/T + b G/(2 T) + V G."""
    T, I1, Ie, P0, P1, Iq, e0, G, V, b, d, mu = (
        unknown(n) for n in ("T", "I1", "Ie", "P0", "P1", "Iq", "e0", "G", "V", "b", "d", "mu")
    )
    with given(
        T > 0, G >= 0, V > 0, b > 0, d > 0, mu > 0,
        P1 - P0 == 2 * Ie + I1 + Iq,
        I1 * b >= mu * T, I1 * d <= mu * T,
        P0 <= b * V, -P0 <= b * V, P1 <= b * V, -P1 <= b * V,
        Iq <= b * G, -Iq <= b * G,
        Ie <= T * (e0 + V * G), Ie >= T * (e0 - V * G),
        example=[T == 1, mu == 1, b == 1, d == 1, I1 == 1, P0 == 0, P1 == 0, Iq == 0,
                 Ie == Fraction(-1, 2), e0 == Fraction(-1, 2), G == 0, V == 1],
    ):
        err = b * V / T + b * G / (2 * T) + V * G
        return show(-e0 <= mu / (2 * d) + err) and show(-e0 >= mu / (2 * b) - err)


@theorem
def the_window_stays_far():
    """From the turn, R(t) >= R_n - (s^2/2) sup|Q''| (Q_n.Q_n' = 0). While R >= R_n/2 and R_n >= 4b:
    |Q''| <= M/(R - b)^2 <= 16 M/R_n^2. For s <= R_n and R_n >= 32 M this gives R >= 3 R_n/4; then
    R - b >= R_n/2 and the tide satisfies 2 m_k b/(R - b)^3 <= 16 m_k b/R_n^3."""
    Rn, b, M, s, mk, R = (unknown(n) for n in ("Rn", "b", "M", "s", "mk", "R"))
    with given(b > 0, M > 0, mk > 0, Rn >= 4 * b, Rn >= 32 * M, s >= 0, s <= Rn):
        acc = show(M / (Rn / 2 - b) ** 2 <= 16 * M / Rn**2)
        stay = show(Rn - (s**2 / 2) * (16 * M / Rn**2) >= 3 * Rn / 4)
    with given(b > 0, mk > 0, Rn >= 4 * b, R >= 3 * Rn / 4):
        gap = show(R - b >= Rn / 2)
        tide = show(2 * mk * b / (R - b) ** 3 <= 16 * mk * b / Rn**3, using=[gap])
    return acc and stay and gap and tide


@theorem
def the_window_error_at_length_R_n():
    """With T = R_n and G <= 16 m_k b/R_n^2:
    err <= b V/R_n + 8 m_k b^2/R_n^3 + 16 m_k b V/R_n^2."""
    Rn, b, V, mk, G = (unknown(n) for n in ("Rn", "b", "V", "mk", "G"))
    with given(Rn > 0, b > 0, V > 0, mk > 0, G >= 0, G * Rn**2 <= 16 * mk * b):
        err = b * V / Rn + b * G / (2 * Rn) + V * G
        return show(err <= b * V / Rn + 8 * mk * b**2 / Rn**3 + 16 * mk * b * V / Rn**2)


# ---------------------------------------------------------------------------
# Part IV. Case I: an explicit radius and margin; O forces Case II (residual r7).
# ---------------------------------------------------------------------------


@theorem
def case_one_turns_far_out_keep_a_margin():
    """u = W + mr e0 (E_pair = mr e0) and -e0 <= mu/(2d) + err give u >= delta - mr err with
    delta = W - m_i m_j/(2d) (mr mu = m_i m_j). In Case I delta > 0. If R_n is above 6 mr b V/delta,
    48 mr mk b^2/delta and 96 mr mk b V/delta, then mr err <= delta/2, so u >= delta/2."""
    u, W, mr, e0, mu, d, Rn, b, V, mk, err, delta = (
        unknown(n) for n in ("u", "W", "mr", "e0", "mu", "d", "Rn", "b", "V", "mk", "err", "delta")
    )
    with given(
        mr > 0, mu > 0, d > 0, b > 0, V > 0, mk > 0, delta > 0, Rn >= 1,
        u == W + mr * e0, -e0 * 2 * d <= mu + 2 * d * err, 2 * d * delta == 2 * d * W - mr * mu,
        err * Rn**3 <= b * V * Rn**2 + 8 * mk * b**2 + 16 * mk * b * V * Rn,
        Rn * delta >= 6 * mr * b * V, Rn * delta >= 48 * mr * mk * b**2, Rn * delta >= 96 * mr * mk * b * V,
        example=[mr == 1, mu == 1, d == 1, b == 1, V == 1, mk == 1, delta == 1, Rn == 100,
                 W == Fraction(3, 2), err == 0, e0 == Fraction(-1, 2), u == 1],
    ):
        t1 = show(mr * b * V / Rn <= delta / 6)
        t2 = show(mr * 8 * mk * b**2 / Rn**3 <= delta / 6)
        t3 = show(mr * 16 * mk * b * V / Rn**2 <= delta / 6)
        small = show(mr * err <= delta / 2, using=[t1, t2, t3])
        base = show(u >= delta - mr * err)
    x = unknown("x")
    with given(delta > 0, u >= delta - x, x <= delta / 2):
        last = show(u >= delta / 2)
    return t1 and t2 and t3 and small and base and last


@theorem
def a_far_turn_in_case_one_is_not_too_far():
    """u >= delta/2 and u (R - b) <= c give R <= b + 2 c/delta."""
    u, R, b, c, delta = (unknown(n) for n in ("u", "R", "b", "c", "delta"))
    with given(b > 0, c > 0, delta > 0, R > b, u >= delta / 2, u * (R - b) <= c):
        return show(R <= b + 2 * c / delta)


@theorem
def case_two_puts_the_limit_axis_in_the_window():
    """With A = m_j m_k, B = m_i (m_j + m_k), d W > A, b (W - A/d) = B (the note 107 width) and
    Case II 2 W d <= m_i m_j: the Kepler axis a_W = m_i m_j/(2 W) lies in [d, b). In fact
    2 W b > 2 B > m_i m_j always. So the virial window cannot exclude the limit pair in Case II."""
    mi, mj, mk, W, d, b = (unknown(n) for n in ("mi", "mj", "mk", "W", "d", "b"))
    with given(
        mi > 0, mj > 0, mk > 0, W > 0, d > 0, b > 0,
        d * W > mj * mk, b * (W * d - mj * mk) == mi * (mj + mk) * d, 2 * W * d <= mi * mj,
        example=[mi == 1, mj == 1, mk == Fraction(1, 100), d == Fraction(1, 1000), W == 164,
                 b == Fraction(101, 15400)],
    ):
        lowside = show(d <= mi * mj / (2 * W))
        bw = show(b * W > mi * (mj + mk))
        highside = show(mi * mj / (2 * W) < b, using=[bw])
        return lowside and bw and highside


# ---------------------------------------------------------------------------
# Part V. The reversing symmetry of the turn map.
# ---------------------------------------------------------------------------


@theorem
def reversal_turns_a_step_into_its_negative():
    """Suppose rho is an involution of the turn section with rho Phi rho = Phi^-1 and u o rho = u.
    Then Phi rho Phi = rho. For a state x with a next turn,
    Delta(rho Phi x) = u(Phi rho Phi x) - u(rho Phi x) = u(rho x) - u(Phi x) = u(x) - u(Phi x) = -Delta(x).
    Modelled with a = u(x), b = u(Phi x): the two rho-invariances give u(Phi rho Phi x) = a and
    u(rho Phi x) = b."""
    a, b = unknown("a"), unknown("b")
    # u(Phi rho Phi x) = u(rho x) = u(x) = a ; u(rho Phi x) = u(Phi x) = b.
    delta_rho = show((a - b) == -(b - a))
    delta_x = show((b - a) == -((a) - (b)))
    return delta_rho and delta_x


@theorem
def a_one_signed_law_forces_zero_step():
    """If Delta(rho Phi x) = -Delta(x) for every state x with a next turn, then a law "Delta >= 0 on
    all such states" forces Delta = 0 on all of them (so no one-sided step law holds)."""
    D, Drho = unknown("D"), unknown("Drho")
    with given(Drho == -D, D >= 0, Drho >= 0):
        return show(D == 0) and show(Drho == 0)


@theorem
def the_step_is_the_pair_energy_change():
    """E is conserved, so u_{n+1} - u_n = E_pair(n+1) - E_pair(n) =: Delta_n, and E_out = -u at a
    turn, so Delta_n is minus the change of the outer energy. This is a definition, not a law."""
    u0, u1, Ep0, Ep1, E = (unknown(n) for n in ("u0", "u1", "Ep0", "Ep1", "E"))
    with given(u0 == Ep0 - E, u1 == Ep1 - E):
        return show(u1 - u0 == Ep1 - Ep0)


@theorem
def a_step_is_bounded_only_by_the_range_of_u():
    """Both u_n and u_{n+1} lie in (0, c/(S - b)], so |Delta_n| < c/(S - b), the size of u itself.
    A bound of order R_n^-3 holds, if at all, only for the legs, not the compact passage."""
    u0, u1, D, c, S, b = (unknown(n) for n in ("u0", "u1", "D", "c", "S", "b"))
    with given(
        c > 0, S > b, b > 0, D == u1 - u0, u0 * (S - b) <= c, u1 * (S - b) <= c, u0 > 0, u1 > 0,
        example=[c == 1, S == 10, b == 1, u0 == Fraction(1, 9), u1 == Fraction(1, 9), D == 0],
    ):
        return show(D < c / (S - b)) and show(D > -c / (S - b))


# ---------------------------------------------------------------------------
# Part VI. The power-loss rate theorems.
# ---------------------------------------------------------------------------


@theorem
def the_cubic_step_loses_at_most_six_C_in_inverse_square():
    """On [0, 1/2]: (1 - x)^2 (1 + 6x) >= 1, i.e. 4 - 11x + 6x^2 = (1 - 2x)(4 - 3x) >= 0."""
    x = unknown("x")
    with given(x >= 0, x <= Fraction(1, 2)):
        ident = show((1 - x) ** 2 * (1 + 6 * x) - 1 == x * (4 - 11 * x + 6 * x**2))
        factor = show(4 - 11 * x + 6 * x**2 == (1 - 2 * x) * (4 - 3 * x))
        pos = show((1 - 2 * x) * (4 - 3 * x) >= 0)
        return ident and factor and pos


@theorem
def the_inverse_square_grows_at_most_linearly():
    """If u_{n+1} >= u_n (1 - C u_n^2) and C u_n^2 <= 1/2 for all n, then
    u_n^-2 <= u_0^-2 + 6 C n for all n (induction)."""
    return sorry("induction using (1 - x)^2 (1 + 6x) >= 1 on [0, 1/2], x = C u_n^2")


@theorem
def the_extreme_step_is_in_the_class_and_has_cubic_loss_exactly():
    """The step u_{n+1} = u_n (1 - C u_n^2) has loss exactly C u_n^3, and (1 + 2x)(1 - x)^2 <= 1 for
    0 <= x < 1, so u_{n+1}^-2 >= u_n^-2 + 2 C: (D) alone has a member with u_n -> 0 like n^-1/2."""
    x = unknown("x")
    with given(x >= 0, x <= Fraction(1, 2)):
        ident = show((1 + 2 * x) * (1 - x) ** 2 <= 1)
        expand = show((1 + 2 * x) * (1 - x) ** 2 == 1 - 3 * x**2 + 2 * x**3)
        return ident and expand


@theorem
def the_chord_bound_for_the_general_exponent():
    """The cubic case p = 3: the loss C u^3 is the exponent p = 3 (r = p - 1 = 2). The rate theorem
    uses the chord bound (1 - x)^-r <= 1 + 2 (2^r - 1) x on [0, 1/2] for the convex function
    f(x) = (1 - x)^-r. This is the case r = 2: (1 - x)^-2 <= 1 + 6x, equivalent to (1 - x)^2 (1 + 6x) >= 1."""
    x = unknown("x")
    with given(x >= 0, x <= Fraction(1, 2)):
        return show((1 - x) ** 2 * (1 + 6 * x) >= 1)


@theorem
def a_state_coboundary_gives_a_margin():
    """Theorem C. If |G(x)| <= C u(x)^3 for a state function G, u_{n+1} - u_n = G_{n+1} - G_n, and
    C u_n^2 <= 1/2, then w = u - G is constant along the orbit and u_n >= u_0/3 > 0."""
    u0, G0, C, w, u1, G1 = (unknown(n) for n in ("u0", "G0", "C", "w", "u1", "G1"))
    with given(
        C >= 0, u0 > 0, w == u0 - G0, G0 <= C * u0**3, C * u0**2 <= Fraction(1, 2),
        example=[C == 1, u0 == Fraction(1, 4), G0 == Fraction(1, 64), w == Fraction(15, 64)],
    ):
        base = show(w >= u0 / 2)
        # At turn n: u_n = w + G_n >= w - C u_n^3, so u_n (1 + C u_n^2) >= w >= u0/2.
        un = unknown("un")
    with given(un > 0, C >= 0, un * (1 + C * un**2) >= u0 / 2, C * un**2 <= Fraction(1, 2)):
        last = show(un >= u0 / 3)
    return base and last


@theorem
def without_a_state_function_every_orbit_is_a_coboundary():
    """For any orbit, u_n - u_0 = G_n - G_0 with G_n := u_n. This G is not small, so the word
    "coboundary" alone is empty; the content is the size |G| <= C u^3."""
    u0, un = unknown("u0"), unknown("un")
    with given(example=[u0 == 1, un == 2]):
        return show(un - u0 == un - u0)


# ---------------------------------------------------------------------------
# Part VII. The joins, and the open statements Q_exch and Q_II.
# ---------------------------------------------------------------------------


@theorem
def note_107_gate_gives_r_ij_below_b():
    """Note 107 sections 1, 2, 4 (as in m2-frozen-reduces-to-M1)."""
    return sorry("note 107: the gate freezes the order of r_ij, r_ik and gives r_ij <= b on every safe prefix")


@theorem
def the_jacobi_equations_and_the_radial_second_derivative():
    """Q'' = -(M/mu)[m_i F(Q + a_j q) + m_j F(Q - a_i q)], F(x) = x/|x|^3, and R R'' = |Q'|^2 - R'^2 + Q.Q''."""
    return sorry("hand calculus: Jacobi equations of motion and the second derivative of |Q|")


@theorem
def a_maximum_of_R_over_an_interval_is_a_turn():
    """If R exceeds a level C at t1 and is below C at an earlier t0 and a later t2, R attains its
    maximum on [t0, t2] at an interior time, where R' = 0 and R'' <= 0 (R is smooth for R > 0)."""
    return sorry("elementary real analysis: compact maximum and the first and second derivative tests")


@theorem
def a_final_departure_is_R_going_to_infinity():
    """By reading (the_end_state): with E < 0 and no hit, k leaving for good (positive or zero limit
    speed) means R -> infinity, and R -> infinity means k leaves for good."""
    return sorry("by reading: the_end_state, a far body goes out or turns back")


@theorem
def the_jacobi_split_of_angular_momentum_and_kinetic_energy():
    """With the centre of mass at rest: L = mr q x q' + nu Q x Q' and Tk = mr |q'|^2/2 + nu |Q'|^2/2,
    mr = m_i m_j/mu, nu = mu m_k/M. L and E = Tk - U are conserved."""
    return sorry("hand: Jacobi split of angular momentum and kinetic energy, and their conservation")


@theorem
def the_pair_equation_and_its_two_identities():
    """q'' = -mu q/|q|^3 + tau with |tau| <= 2 m_k |q|/(R - |q|)^3 and |Q''| <= M/(R - b)^2. With
    e = |q'|^2/2 - mu/|q|: e' = q'.tau and (q.q')' = 2 e + mu/|q| + q.tau."""
    return sorry("hand calculus: the pair equation, the tide and far-force bounds, the two derivative identities")


@theorem
def the_window_after_a_far_turn():
    """The motion exists for all time (no hit). On [t_n, t_n + R_n] after a turn with
    R_n >= max(1, 4b, 32M, S), Taylor with integral remainder and a continuity argument keep
    R >= 3 R_n/4; integrating the identities and pointwise bounds over the window gives the
    hypotheses of `the_pair_virial_over_a_window` with G = int |tau| <= 16 m_k b/R_n^2."""
    return sorry("hand: global existence under no hit, Taylor remainder, continuity, integrating inequalities")


@theorem
def the_reversing_symmetry_of_the_turn_map():
    """The three-body flow commutes with the time-reversal involution rho: (x, v) -> (x, -v). The turn
    section {R' = 0} is rho-invariant, and u = E_pair - E is rho-invariant (both are even in the
    velocities). So rho Phi rho = Phi^-1 and u o rho = u. (Hand proof in the markdown; not a
    polynomial identity.)"""
    return sorry(
        "hand: time reversal (x,v) -> (x,-v) is a symmetry of the flow; it maps the turn map Phi to"
        " Phi^-1 and keeps u = E_pair - E, so rho Phi rho = Phi^-1 and u o rho = u"
    )


@theorem
def the_chord_bound_for_a_general_p():
    """Hand (convexity): for p > 1, r = p - 1 > 0, x -> (1 - x)^-r is convex on [0, 1/2], so it lies
    under its chord, (1 - x)^-r <= 1 + 2 (2^r - 1) x. Then u_{n+1} >= u_n (1 - C u_n^p) with
    C u_n^(p-1) <= 1/2 gives u_n^-(p-1) <= u_0^-(p-1) + 2 (2^(p-1) - 1) C n."""
    return sorry("hand: convexity of x -> (1 - x)^-(p-1) on [0, 1/2] and its chord bound, then induction")


@theorem
def the_compact_passage_exchange_is_a_state_coboundary():
    """Q_exch (residual m2-transfers-r29). Open. For the full step (outward leg, compact passage,
    inward leg) in the frozen Case II, is u - G invariant for a state function G with |G| <= C u^3?
    A yes gives u_n >= u_0/3 (the state-coboundary margin) and hence Q_II. The legs give this at first
    order; the compact passage is not a coboundary of anything known."""
    return sorry(
        "open Q_exch: is the exchange over the full step (including the compact passage) a state"
        " coboundary with |G| <= C u^3? It is stronger than Q_II and not known either way"
    )


@theorem
def is_kind_O_empty_in_case_II():
    """Q_II (residual m2-transfers-r3). Open. For every exact rational start in the frozen Case II
    (m_i > 2 m_k, d > G0, 2 W d <= m_i m_j, E < 0, no hit, no final departure of k), is sup R <
    infinity? By Theorem T of the trichotomy leaf this is exactly "a common margin at every turn".
    Neither a proof (a state coboundary) nor a counterexample (an exact rational start with infinitely
    many turns and R_n unbounded) is produced. The escaping starts of m2-frozen-reduces-to-M1
    section 5 are final departures and do not answer this rational no-departure question."""
    return sorry(
        "open Q_II: is kind O empty in Case II for exact rational starts? A yes needs the state"
        " coboundary (Q_exch); a no needs an exact rational start with infinitely many validated turns"
        " and R_n unbounded. Neither is available"
    )


@theorem
def the_case_two_exchange_decision():
    """The decision leaf: in the frozen Case II, the conservation splits, the window bootstrap, Theorem
    A (u_n R_n -> c), Theorem V (the pair virial), the reversing symmetry and the power-loss rate
    theorems all hold. Q_II is reduced to Q_exch (the state coboundary) on the positive side, or an
    exact rational kind-O start on the negative side; neither is decided, so the leaf is `reduced`."""
    return (
        the_energy_split_at_a_turn()
        and the_interaction_is_between_two_bounds()
        and a_turn_gives_the_outer_kinetic_bound()
        and the_two_sided_turn_bound()
        and the_margin_at_a_turn_is_positive_from_six_b()
        and a_margin_bounds_the_turn_radius()
        and lagrange_identity_in_space()
        and at_a_turn_the_outer_kinetic_energy_is_angular()
        and the_outer_angular_momentum_is_bounded()
        and the_pair_speed_is_bounded()
        and u_times_R_tends_to_c()
        and the_pair_virial_over_a_window()
        and the_window_stays_far()
        and the_window_error_at_length_R_n()
        and case_one_turns_far_out_keep_a_margin()
        and a_far_turn_in_case_one_is_not_too_far()
        and case_two_puts_the_limit_axis_in_the_window()
        and reversal_turns_a_step_into_its_negative()
        and a_one_signed_law_forces_zero_step()
        and the_step_is_the_pair_energy_change()
        and a_step_is_bounded_only_by_the_range_of_u()
        and the_cubic_step_loses_at_most_six_C_in_inverse_square()
        and the_extreme_step_is_in_the_class_and_has_cubic_loss_exactly()
        and the_chord_bound_for_the_general_exponent()
        and a_state_coboundary_gives_a_margin()
        and without_a_state_function_every_orbit_is_a_coboundary()
        and note_107_gate_gives_r_ij_below_b()
        and the_jacobi_equations_and_the_radial_second_derivative()
        and a_maximum_of_R_over_an_interval_is_a_turn()
        and a_final_departure_is_R_going_to_infinity()
        and the_jacobi_split_of_angular_momentum_and_kinetic_energy()
        and the_pair_equation_and_its_two_identities()
        and the_window_after_a_far_turn()
        and the_reversing_symmetry_of_the_turn_map()
        and the_chord_bound_for_a_general_p()
        and the_compact_passage_exchange_is_a_state_coboundary()
        and is_kind_O_empty_in_case_II()
    )


# Prints:
#
#     b4-m2-transfers-case-two-exchange-decision: the frozen Case II exchange decision
#
@main
def b4_m2_transfers_case_two_exchange_decision():
    print("b4-m2-transfers-case-two-exchange-decision: the frozen Case II exchange decision")
