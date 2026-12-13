"""Leaf r2-g3-s2-caseII-restated-trichotomy: in the frozen Case II, "a common margin at every turn"
is the same as "the far body k stays bounded", and the only other orbit with no final departure is
the oscillatory kind O.

Setting. E = -W < 0, no hit, pair {i,j} frozen, r_ij <= b on every safe prefix, k the far body. R is
the Jacobi distance |Q|. A turn is a time with R > S, R' = 0, R'' <= 0 (a local maximum of R),
where S = max(S1, 6b). u = E_pair - E at the turn. c = m_k (m_i + m_j).

What is shown here, exactly:

- the energy split u = Phi - K, with Phi the interaction of k with the pair and K the outer kinetic
  energy (algebra);
- the upper bound u <= c / (R - b) (algebra on the gap bounds r_ik, r_jk >= R - b);
- the lower bound u >= (2/21) c / R for every turn with R >= 6b (algebra, from R'' <= 0);
- the margin form: u >= e > 0 gives R <= b + c / e;
- round 2: the outer radial identity (Lagrange's identity) with a bound on the outer angular momentum gives
  u_n R_n -> c along far turns, so u_n and c / R_n are the same to first order;
- round 2: a pair virial over a window of length R_n after a far turn gives
  W - m_i m_j/(2d) - err <= u_n <= W - m_i m_j/(2b) + err with err of order 1/R_n. In Case I this is an
  explicit common margin, so kind O is empty there; in Case II the limit pair axis lies in [d, b), so
  these bounds cannot exclude O.

Joins made by reading or by hand, which no program checks (each a `sorry` below):

- Note 107 sections 1, 2, 4: the gate freezes the order and gives r_ij <= b. Read through
  `m2-frozen-reduces-to-M1.md`; note 107 itself was not reopened here.
- The Jacobi equations of motion, in particular Q'' = -(M/mu)[m_i F(Q + a_j q) + m_j F(Q - a_i q)] and
  R R'' = |Q'|^2 - R'^2 + Q.Q'' (calculus). Written out in the markdown.
- Elementary real analysis: a continuous function on a compact interval has a maximum, and at an
  interior maximum of a C^2 function R' = 0 and R'' <= 0.
- That "final departure of k" means R(t) -> infinity. By reading of the_end_state and
  fact_what_is_left (a far body that leaves has a limit speed, positive or zero).
- Round 2: the Jacobi split of L and of the kinetic energy, and conservation of L and E.
- Round 2: the pair equation, the tide bound, |Q''| <= M/(R - b)^2, e' = q'.tau, (q.q')' = 2e + mu/|q| + q.tau.
- Round 2: global existence under no hit, the window bootstrap (Taylor remainder and continuity), and
  integrating pointwise bounds over the window.

Sources: m2-frozen-reduces-to-M1.md (read through section 4, and 5 in part), LEAF_B.md (read),
the_end_state.chem.py (read, and its docstring on S1 and turns), what_staying_rests_on.chem.py
`at_a_turn_the_pair_keeps_back` (docstring read, not re-proved; nothing here rests on it). No outside paper.
"""

from fractions import Fraction

from chemlean import *


@theorem
def the_energy_split_at_a_turn():
    """E = Ep + K - Phi, so u = Ep - E = Phi - K. K >= 0, so u <= Phi."""
    Ep, E, K, Phi = (unknown(name) for name in ("Ep", "E", "K", "Phi"))
    with given(K >= 0, E == Ep + K - Phi):
        return show(Ep - E == Phi - K) and show(Ep - E <= Phi)


@theorem
def the_interaction_is_between_two_bounds():
    """r_ik, r_jk lie in [R - b, R + b] (|q| <= b, R > b). With w_i = m_i / r_ik and w_j = m_j / r_jk:
    mu / (R + b) <= w_i + w_j <= mu / (R - b), mu = m_i + m_j."""
    R, b, mi, mj, rik, rjk = (unknown(name) for name in ("R", "b", "mi", "mj", "rik", "rjk"))
    with given(
        b > 0, R > b, mi > 0, mj > 0, rik > 0, rjk > 0, rik >= R - b, rjk >= R - b, rik <= R + b, rjk <= R + b,
        example=[R == 10, b == 1, mi == 1, mj == 1, rik == 10, rjk == 10],
    ):
        return (
            show(mi / rik <= mi / (R - b))
            and show(mj / rjk <= mj / (R - b))
            and show(mi / rik >= mi / (R + b))
            and show(mj / rjk >= mj / (R + b))
        )


@theorem
def the_turn_gives_a_bound_on_the_outer_kinetic_energy():
    """At R' = 0 and R'' <= 0: R R'' = |Q'|^2 + Q.Q'' <= 0, so |Q'|^2 <= -Q.Q''. Each force term has
    F(x).Q <= R / |x|^2 <= R / (R - b)^2. With -Q.Q'' = (M/mu)(m_i P_i + m_j P_j) and P <= R/(R-b)^2:
    |Q'|^2 <= M R / (R - b)^2, so K = nu |Q'|^2 / 2 <= mu m_k R / (2 (R - b)^2), nu = mu m_k / M."""
    q2, mq, M, mu, mk, R, b, nu, K = (
        unknown(name) for name in ("q2", "mq", "M", "mu", "mk", "R", "b", "nu", "K")
    )
    with given(
        R > b, b > 0, mu > 0, mk > 0, M > 0, nu > 0, nu * M == mu * mk,
        q2 <= mq, mq * (R - b) ** 2 <= M * R, K == nu * q2 / 2,
        example=[R == 10, b == 1, mu == 2, mk == 1, M == 3, nu == Fraction(2, 3), q2 == Fraction(1, 5), mq == Fraction(3, 10), K == Fraction(1, 15)],
    ):
        g2 = (R - b) ** 2
        step1 = show(q2 * g2 <= mq * g2)
        step2 = show(q2 * g2 <= M * R, using=[step1])
        step3 = show(nu * (q2 * g2) <= nu * (M * R), using=[step2])
        return show(2 * K * g2 <= mu * mk * R, using=[step3])


@theorem
def the_margin_at_a_turn_is_positive_from_six_b():
    """For R >= 6b, b > 0, c > 0:  c/(R+b) - c R/(2 (R-b)^2) >= (2/21) c / R > 0."""
    R, b, c = (unknown(name) for name in ("R", "b", "c"))
    with given(b > 0, c > 0, R >= 6 * b):
        exact_form = c / (R + b) - c * R / (2 * (R - b) ** 2)
        return show(exact_form >= (2 / 21) * c / R) and show((2 / 21) * c / R > 0)


@theorem
def the_numerator_is_positive_from_five_b():
    """R^2 - 5 b R + 2 b^2 > 0 for R >= 5b. (The real root is b (5 + sqrt 17) / 2, about 4.56 b, so
    the section 3b of the task is not enough but 5b is.)"""
    R, b = unknown("R"), unknown("b")
    with given(b > 0, R >= 5 * b):
        return show(R**2 - 5 * b * R + 2 * b**2 > 0)


@theorem
def a_margin_bounds_the_turn_radius():
    """u >= e > 0 and u <= c / (R - b) with R > b give R <= b + c / e."""
    u, e, c, R, b = (unknown(name) for name in ("u", "e", "c", "R", "b"))
    with given(e > 0, c > 0, R > b, u >= e, u * (R - b) <= c):
        return show(R - b <= c / e) and show(R <= b + c / e)


@theorem
def a_small_margin_means_a_large_radius():
    """u <= (2/21)-form: if u >= (2/21) c / R and u <= e, then R >= (2/21) c / e. So inf u = 0 over
    turns forces sup R = infinity."""
    u, e, c, R = (unknown(name) for name in ("u", "e", "c", "R"))
    with given(e > 0, c > 0, R > 0, u * R >= (2 / 21) * c, u <= e):
        return show(R * e >= (2 / 21) * c) and show(R >= (2 / 21) * c / e)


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
    """If R is above level C at t1 and below C at an earlier t0 and a later t2 (t0 < t1 < t2), R
    attains its maximum on [t0, t2] at an interior time, where R' = 0 and R'' <= 0 (R is smooth for R > 0)."""
    return sorry("elementary real analysis: compact maximum and the first and second derivative tests")


@theorem
def a_final_departure_is_R_going_to_infinity():
    """By reading: with E < 0 and no hit, k leaving for good (positive or zero limit speed) means R -> infinity,
    and R -> infinity means k leaves for good."""
    return sorry("by reading: the_end_state and fact_what_is_left, far body goes out or turns back")


@theorem
def the_trichotomy_for_a_frozen_orbit_without_final_departure():
    """Frozen pair, E < 0, no hit, liminf R < infinity. Then exactly one of:
    B: sup R < infinity, and u >= (2/21) c / sup R > 0 at every turn;
    O: sup R = infinity, infinitely many turns, and along a subsequence R_n -> infinity and u_n -> 0, with
       (2/21) c / R_n <= u_n <= c / (R_n - b) at every turn, so inf u_n = 0 and u_n > 0 for all n.
    And: a common margin (some e > 0 with u_n >= e at every turn) holds if and only if the orbit is B."""
    return (
        the_energy_split_at_a_turn()
        and the_interaction_is_between_two_bounds()
        and the_turn_gives_a_bound_on_the_outer_kinetic_energy()
        and the_margin_at_a_turn_is_positive_from_six_b()
        and the_numerator_is_positive_from_five_b()
        and a_margin_bounds_the_turn_radius()
        and a_small_margin_means_a_large_radius()
        and note_107_gate_gives_r_ij_below_b()
        and the_jacobi_equations_and_the_radial_second_derivative()
        and a_maximum_of_R_over_an_interval_is_a_turn()
        and a_final_departure_is_R_going_to_infinity()
    )


@theorem
def m1_fixed_pair_diameter_as_written_is_the_exclusion_of_kind_O():
    """The leaf as written (a common margin at every turn, for every Case II orbit with no final
    departure) holds exactly when kind O is empty in Case II. Corrected leaf: either a common margin or
    kind O, and that is the previous theorem. The open question is whether O is empty in Case II."""
    return the_trichotomy_for_a_frozen_orbit_without_final_departure()

@theorem
def lagrange_identity_in_space():
    """|Q|^2 |P|^2 = (Q.P)^2 + |Q x P|^2 for vectors in space (a polynomial identity)."""
    x, y, z, a, b, c = (unknown(n) for n in ("x", "y", "z", "a", "b", "c"))
    dot = x * a + y * b + z * c
    cr = (y * c - z * b) ** 2 + (z * a - x * c) ** 2 + (x * b - y * a) ** 2
    return show((x**2 + y**2 + z**2) * (a**2 + b**2 + c**2) == dot**2 + cr)


@theorem
def at_a_turn_the_outer_kinetic_energy_is_angular():
    """At R' = 0 (Q.Q' = 0): nu^2 |Q x Q'|^2 = nu^2 R^2 |Q'|^2, so K = nu |Q'|^2 / 2 = Lo^2 / (2 nu R^2)
    with Lo^2 = nu^2 |Q x Q'|^2. If Lo^2 <= Lam^2 then K <= Lam^2 / (2 nu R^2)."""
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
    """Kinetic energy splits as Tk = mr |q'|^2 / 2 + nu |Q'|^2 / 2, and Tk = E + U = U - W with
    U <= Um = (m_i m_j + m_i m_k + m_j m_k) / d under no hit. So |q'|^2 <= V^2 := 2 (Um - W) / mr."""
    s2, S2, mr, nu, U, Um, W = (unknown(n) for n in ("s2", "S2", "mr", "nu", "U", "Um", "W"))
    with given(s2 >= 0, S2 >= 0, mr > 0, nu > 0, U <= Um, mr * s2 / 2 + nu * S2 / 2 == U - W):
        return show(s2 <= 2 * (Um - W) / mr)


@theorem
def u_times_R_tends_to_c():
    """At a turn: c/(R+b) <= Phi <= c/(R-b), K <= Lam^2/(2 nu R^2), u = Phi - K. For R >= 2b:
    c - (c b + Lam^2/(2 nu))/R <= u R <= c + 2 c b / R. So u_n R_n -> c along turns with R_n -> infinity."""
    u, R, b, c, Phi, K, Lam, nu = (unknown(n) for n in ("u", "R", "b", "c", "Phi", "K", "Lam", "nu"))
    with given(
        b > 0, c > 0, nu > 0, R >= 2 * b, K >= 0, u == Phi - K,
        Phi * (R + b) >= c, Phi * (R - b) <= c, K * (2 * nu * R**2) <= Lam**2,
        example=[R == 10, b == 1, c == 11, Phi == 1, K == 0, u == 1, nu == 1, Lam == 0],
    ):
        low = show(u * R >= c - (c * b + Lam**2 / (2 * nu)) / R)
        high = show(u * R <= c + 2 * c * b / R)
        return low and high


@theorem
def the_turn_margin_is_positive_beyond_an_angular_threshold():
    """c/(R+b) - Lam^2/(2 nu R^2) > 0 when R >= b and R > Lam^2/(nu c)."""
    R, b, c, Lam, nu = (unknown(n) for n in ("R", "b", "c", "Lam", "nu"))
    with given(b > 0, c > 0, nu > 0, R >= b, R * nu * c > Lam**2):
        return show(c / (R + b) - Lam**2 / (2 * nu * R**2) > 0)


@theorem
def the_pair_virial_over_a_window():
    """Over a window of length T: (q.q')' = 2 e + mu/|q| + q.tau. With I1 = int mu/|q|, Ie = int e,
    P0, P1 the ends of q.q', Iq = int q.tau: P1 - P0 = 2 Ie + I1 + Iq. d <= |q| <= b gives
    mu T / b <= I1 <= mu T / d, |P| <= b V, |Iq| <= b G, and |e - e0| <= V G gives
    T (e0 - V G) <= Ie <= T (e0 + V G). Then
    mu/(2b) - err <= -e0 <= mu/(2d) + err,  err = b V / T + b G / (2 T) + V G."""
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
        example=[T == 1, mu == 1, b == 1, d == 1, I1 == 1, P0 == 0, P1 == 0, Iq == 0, Ie == Fraction(-1, 2),
                 e0 == Fraction(-1, 2), G == 0, V == 1],
    ):
        err = b * V / T + b * G / (2 * T) + V * G
        return show(-e0 <= mu / (2 * d) + err) and show(-e0 >= mu / (2 * b) - err)


@theorem
def the_window_stays_far():
    """From the turn, R(t) >= R_n - (s^2/2) sup|Q''| (Q_n.Q_n' = 0). While R >= R_n/2 and R_n >= 4b:
    |Q''| <= M/(R - b)^2 <= 16 M / R_n^2. For s <= R_n and R_n >= 32 M this gives R >= 3 R_n / 4.
    Then R - b >= R_n / 2 and the tide is at most 2 m_k b/(R - b)^3 <= 16 m_k b / R_n^3."""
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
    """With T = R_n and G <= T 16 m_k b / R_n^3 = 16 m_k b / R_n^2:
    err <= b V / R_n + 8 m_k b^2 / R_n^3 + 16 m_k b V / R_n^2."""
    Rn, b, V, mk, G = (unknown(n) for n in ("Rn", "b", "V", "mk", "G"))
    with given(Rn > 0, b > 0, V > 0, mk > 0, G >= 0, G * Rn**2 <= 16 * mk * b):
        err = b * V / Rn + b * G / (2 * Rn) + V * G
        return show(err <= b * V / Rn + 8 * mk * b**2 / Rn**3 + 16 * mk * b * V / Rn**2)


@theorem
def case_one_turns_far_out_keep_a_margin():
    """u = W + mr e0 (E_pair = mr e0) and -e0 <= mu/(2d) + err give u >= delta - mr err with
    delta = W - m_i m_j/(2d) (mr mu = m_i m_j). In Case I delta > 0. If R_n >= 1 and R_n is above
    6 mr b V/delta, 48 mr mk b^2/delta and 96 mr mk b V/delta, then mr err <= delta/2, so u >= delta/2."""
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
    """u >= delta/2 and u (R - b) <= c give R <= b + 2 c / delta."""
    u, R, b, c, delta = (unknown(n) for n in ("u", "R", "b", "c", "delta"))
    with given(b > 0, c > 0, delta > 0, R > b, u >= delta / 2, u * (R - b) <= c):
        return show(R <= b + 2 * c / delta)


@theorem
def case_two_puts_the_limit_axis_in_the_window():
    """With A = m_j m_k, B = m_i (m_j + m_k), d W > A, b (W - A/d) = B (note 107 width) and Case II
    2 W d <= m_i m_j: the Kepler axis a_W = m_i m_j / (2 W) of a pair with energy -W lies in [d, b),
    in fact 2 W b > 2 B > m_i m_j always. So the virial window [d, b] never excludes the limit pair."""
    mi, mj, mk, W, d, b = (unknown(n) for n in ("mi", "mj", "mk", "W", "d", "b"))
    with given(
        mi > 0, mj > 0, mk > 0, W > 0, d > 0, b > 0,
        d * W > mj * mk, b * (W * d - mj * mk) == mi * (mj + mk) * d, 2 * W * d <= mi * mj,
        example=[mi == 1, mj == 1, mk == Fraction(1, 100), d == Fraction(1, 1000), W == 164, b == Fraction(101, 15400)],
    ):
        lowside = show(d <= mi * mj / (2 * W))
        bw = show(b * W > mi * (mj + mk))
        highside = show(mi * mj / (2 * W) < b, using=[bw])
        return lowside and bw and highside


# Round 2: the outer radial identity with bounded angular momentum, and the pair virial at a far turn.


@theorem
def the_jacobi_split_of_angular_momentum_and_kinetic_energy():
    """With the centre of mass at rest: L = mr q x q' + nu Q x Q' and Tk = mr |q'|^2/2 + nu |Q'|^2/2,
    mr = m_i m_j / mu, nu = mu m_k / M. L and E = Tk - U are conserved."""
    return sorry("hand: Jacobi split of angular momentum and kinetic energy, and their conservation")


@theorem
def the_pair_equation_and_its_two_identities():
    """q'' = -mu q/|q|^3 + tau with |tau| <= 2 m_k |q| / (R - |q|)^3 and |Q''| <= M/(R - b)^2 (as in the m2
    leaf). With e = |q'|^2/2 - mu/|q|: e' = q'.tau and (q.q')' = 2 e + mu/|q| + q.tau."""
    return sorry("hand calculus: the pair equation, the tide and far-force bounds, and the two derivative identities")


@theorem
def the_window_after_a_far_turn():
    """The motion exists for all time (no hit). On [t_n, t_n + R_n] after a turn with R_n >= max(1, 4b, 32M, S):
    Taylor with integral remainder and a continuity argument keep R >= 3 R_n/4; integrating the two identities
    and the pointwise bounds over the window gives the hypotheses of `the_pair_virial_over_a_window` with
    G = int |tau| <= 16 m_k b / R_n^2."""
    return sorry("hand: global existence under no hit, Taylor remainder, continuity, integrating inequalities")


@theorem
def at_far_turns_u_times_R_tends_to_c():
    """At every turn with R_n >= 2b: c - (c b + Lam^2/(2 nu))/R_n <= u_n R_n <= c + 2 c b / R_n, with
    Lam = |L| + mr b V and V^2 = 2 (Um - W)/mr. So along turns with R_n -> infinity, u_n R_n -> c."""
    return (
        lagrange_identity_in_space()
        and at_a_turn_the_outer_kinetic_energy_is_angular()
        and the_outer_angular_momentum_is_bounded()
        and the_pair_speed_is_bounded()
        and the_interaction_is_between_two_bounds()
        and the_energy_split_at_a_turn()
        and u_times_R_tends_to_c()
        and the_turn_margin_is_positive_beyond_an_angular_threshold()
        and the_jacobi_split_of_angular_momentum_and_kinetic_energy()
        and note_107_gate_gives_r_ij_below_b()
    )


@theorem
def the_pair_virial_at_a_far_turn():
    """At every turn with R_n >= max(1, 4b, 32M, S), with err_n = b V/R_n + 8 m_k b^2/R_n^3 + 16 m_k b V/R_n^2:
    W - m_i m_j/(2d) - mr err_n <= u_n <= W - m_i m_j/(2b) + mr err_n."""
    return (
        the_pair_virial_over_a_window()
        and the_window_stays_far()
        and the_window_error_at_length_R_n()
        and the_pair_speed_is_bounded()
        and the_pair_equation_and_its_two_identities()
        and the_window_after_a_far_turn()
        and the_jacobi_split_of_angular_momentum_and_kinetic_energy()
        and note_107_gate_gives_r_ij_below_b()
    )


@theorem
def kind_O_is_empty_in_case_I_by_the_pair_virial():
    """Case I (2 W d > m_i m_j), frozen, no hit, no final departure: every turn has
    R_n <= max(R_I, b + 2c/delta), delta = W - m_i m_j/(2d), R_I = max(1, 4b, 32M, S, 6 mr b V/delta,
    48 mr m_k b^2/delta, 96 mr m_k b V/delta). So the orbit is B with an explicit common margin.
    Equivalently: kind O can occur in a frozen orbit only if 2 W d <= m_i m_j (Case II)."""
    return (
        the_pair_virial_at_a_far_turn()
        and case_one_turns_far_out_keep_a_margin()
        and a_far_turn_in_case_one_is_not_too_far()
        and the_interaction_is_between_two_bounds()
        and the_trichotomy_for_a_frozen_orbit_without_final_departure()
    )


@theorem
def in_case_II_the_virial_does_not_exclude_O():
    """In Case II the limit of the pair virial bounds as R_n -> infinity is d <= m_i m_j/(2W) <= b, and this
    holds: the axis a_W = m_i m_j/(2W) of a pair with energy -W lies in [d, b). So the pair virial, the energy
    and the angular momentum bounds of this file leave kind O possible in Case II."""
    return case_two_puts_the_limit_axis_in_the_window() and the_pair_virial_at_a_far_turn()


@theorem
def is_kind_O_empty_in_case_II():
    """Open. For an exact rational start with d > G0, 2Wd <= m_i m_j (so m_i > 2 m_k), no hit, no final
    departure of k, is it always true that sup R < infinity? By the round 2 theorems an O orbit would have
    u_n R_n -> c along its far turns and the pair axis tending to m_i m_j/(2W), which lies in [d, b)."""
    return sorry(
        "open: is kind O (oscillatory, R_n -> infinity along turns with no final departure) empty"
        " in Case II for exact rational starts?"
    )
