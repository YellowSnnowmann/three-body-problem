"""Leaf c5-s2tail-B2-turn-margin-for-any-innermost-pair.

Claim. E = -W < 0 (centre of mass at rest). Put Sig = m1 m2 + m1 m3 + m2 m3 and b0 = Sig / W.
At a turn (R' = 0, R'' <= 0, R > S, S >= 6 b0), where P = {i,j} is the innermost pair and k the far
body, R = |Q| the Jacobi distance of k from the centre of mass of P, c_k = m_k (M - m_k) and
u_P = E_P - E:

    (2/21) c_k / R <= u_P <= c_k / (R - b0).

Along turns with R -> infinity, u_P R -> c_k. No gate and no switch history is used. The gate bound
r_ij <= b of the earlier leaf is replaced by r_ij <= b0, which is a consequence of the energy alone.

Shown here by program (algebra only): the energy bound on the innermost gap; the gap bounds that
follow from it; the uniqueness of the innermost pair; a bound on the pair's own angular momentum that
needs no lower bound d on the gaps (the earlier leaf used d, through the pair speed V; that is the
one change that matters); the two-sided bound and u R -> c. The (L) algebra repeats the earlier leaf
with b0 in place of b.

Joins that no program checks (each a `sorry` below):
- J2: the Jacobi equations Q'' = -(M/mu)[m_i F(Q + a_j q) + m_j F(Q - a_i q)] and
  R R'' = |Q'|^2 - R'^2 + Q.Q''. Hand calculus, written out in the markdown (checked again there).
- J5: with the centre of mass at rest, L = mr q x q' + nu Q x Q' and the kinetic energy is
  mr |q'|^2/2 + nu |Q'|^2/2. Standard.
- J8: local constancy. Where R_P > 3 b0 for the innermost P, P is the only pair with a gap <= b0, so
  P is locally constant and R = R_P is smooth there. Hand argument in the markdown.

Sources: r2-g3-s2-caseII-restated-trichotomy.md/.chem.py (read, sections 1 to 3 and 8.1); no outside paper.
"""

from fractions import Fraction

from chemlean import *


@theorem
def the_innermost_gap_is_below_the_energy_scale():
    """U = sum p_a / g_a >= W (since E = K - U = -W and K >= 0). With every gap g_a >= g > 0 and
    p_a > 0 the pair products: U <= (p1 + p2 + p3) / g. So g W <= Sig, g <= Sig / W = b0."""
    g, g1, g2, g3, p1, p2, p3, W, U = (
        unknown(n) for n in ("g", "g1", "g2", "g3", "p1", "p2", "p3", "W", "U")
    )
    w1, w2, w3 = (unknown(n) for n in ("w1", "w2", "w3"))
    with given(
        g > 0, W > 0, p1 > 0, p2 > 0, p3 > 0, g1 > 0, g2 > 0, g3 > 0, w1 > 0, w2 > 0, w3 > 0, g1 >= g, g2 >= g, g3 >= g,
        w1 * g1 == p1, w2 * g2 == p2, w3 * g3 == p3, U == w1 + w2 + w3, U >= W,
        example=[g == 1, W == 1, p1 == 1, p2 == 1, p3 == 1, g1 == 1, g2 == 2, g3 == 3,
                 w1 == 1, w2 == Fraction(1, 2), w3 == Fraction(1, 3), U == Fraction(11, 6)],
    ):
        a = show(w1 * g <= p1)
        b = show(w2 * g <= p2)
        c = show(w3 * g <= p3)
        d = show(g * W <= g * U)
        return show(g * W <= p1 + p2 + p3, using=[a, b, c, d])


@theorem
def the_far_body_is_far_from_both_others_and_the_innermost_pair_is_unique():
    """Pair P = {i,j} with gap g <= b0 and Jacobi distance R > 3 b0 (a_i, a_j <= 1, so the gaps from k
    are within a g of R). Then r_ik, r_jk >= R - b0 > 2 b0 > b0, so no other pair has a gap <= b0,
    and the interaction bounds of the earlier leaf hold with b0."""
    R, b0, g, rik, rjk, ai, aj = (unknown(n) for n in ("R", "b0", "g", "rik", "rjk", "ai", "aj"))
    with given(
        b0 > 0, g > 0, g <= b0, R > 3 * b0, ai > 0, aj > 0, ai <= 1, aj <= 1,
        rik >= R - aj * g, rjk >= R - ai * g, rik <= R + aj * g, rjk <= R + ai * g,
        example=[R == 10, b0 == 1, g == 1, rik == 10, rjk == 10, ai == Fraction(1, 2), aj == Fraction(1, 2)],
    ):
        s1 = show(aj * g <= b0)
        s2 = show(ai * g <= b0)
        return (
            show(rik >= R - b0, using=[s1]) and show(rjk >= R - b0, using=[s2])
            and show(rik > 2 * b0, using=[s1]) and show(rjk > 2 * b0, using=[s2])
            and show(rik <= R + b0, using=[s1]) and show(rjk <= R + b0, using=[s2])
        )


@theorem
def the_energy_split_at_a_turn():
    """E = Ep + K - Phi, so u = Ep - E = Phi - K <= Phi."""
    Ep, E, K, Phi = (unknown(n) for n in ("Ep", "E", "K", "Phi"))
    with given(K >= 0, E == Ep + K - Phi):
        return show(Ep - E == Phi - K) and show(Ep - E <= Phi)


@theorem
def the_interaction_is_between_two_bounds():
    """r_ik, r_jk in [R - b0, R + b0]: c/(R + b0) <= Phi <= c/(R - b0), c = (m_i + m_j) m_k."""
    R, b, mi, mj, mk, rik, rjk, Phi, wi, wj = (
        unknown(n) for n in ("R", "b", "mi", "mj", "mk", "rik", "rjk", "Phi", "wi", "wj")
    )
    with given(
        b > 0, R > b, mi > 0, mj > 0, mk > 0, rik > 0, rjk > 0, wi > 0, wj > 0,
        rik >= R - b, rjk >= R - b, rik <= R + b, rjk <= R + b,
        wi * rik == mi, wj * rjk == mj, Phi == mk * (wi + wj),
        example=[R == 10, b == 1, mi == 1, mj == 1, mk == 1, rik == 10, rjk == 10, wi == Fraction(1, 10),
                 wj == Fraction(1, 10), Phi == Fraction(1, 5)],
    ):
        a = show(wi * (R - b) <= mi)
        c = show(wj * (R - b) <= mj)
        d = show(wi * (R + b) >= mi)
        e = show(wj * (R + b) >= mj)
        return (
            show(Phi * (R - b) <= mk * (mi + mj), using=[a, c])
            and show(Phi * (R + b) >= mk * (mi + mj), using=[d, e])
        )


@theorem
def the_turn_gives_a_bound_on_the_outer_kinetic_energy():
    """At R' = 0, R'' <= 0: |Q'|^2 <= -Q.Q'' <= M R / (R - b0)^2, so K = nu |Q'|^2/2 <= c R / (2 (R - b0)^2)."""
    q2, mq, M, mu, mk, R, b, nu, K = (
        unknown(n) for n in ("q2", "mq", "M", "mu", "mk", "R", "b", "nu", "K")
    )
    with given(
        R > b, b > 0, mu > 0, mk > 0, M > 0, nu > 0, nu * M == mu * mk,
        q2 <= mq, mq * (R - b) ** 2 <= M * R, K == nu * q2 / 2,
        example=[R == 10, b == 1, mu == 2, mk == 1, M == 3, nu == Fraction(2, 3), q2 == Fraction(1, 5),
                 mq == Fraction(3, 10), K == Fraction(1, 15)],
    ):
        g2 = (R - b) ** 2
        s1 = show(q2 * g2 <= mq * g2)
        s2 = show(q2 * g2 <= M * R, using=[s1])
        s3 = show(nu * (q2 * g2) <= nu * (M * R), using=[s2])
        return show(2 * K * g2 <= mu * mk * R, using=[s3])


@theorem
def the_margin_at_a_turn_is_positive_from_six_b0():
    """For R >= 6 b0: c/(R + b0) - c R/(2 (R - b0)^2) >= (2/21) c / R > 0."""
    R, b, c = (unknown(n) for n in ("R", "b", "c"))
    with given(b > 0, c > 0, R >= 6 * b):
        exact_form = c / (R + b) - c * R / (2 * (R - b) ** 2)
        return show(exact_form >= (2 / 21) * c / R) and show((2 / 21) * c / R > 0)


@theorem
def the_pair_angular_momentum_needs_no_lower_bound_on_the_gaps():
    """Kinetic energy of the pair: mr s2/2 = (u - W) + P/g, with P = m_i m_j, g = |q| in (0, b0], and
    s2 = |q'|^2, W > 0, u >= 0. Multiplying by g: mr s2 g / 2 = (u - W) g + P. Then
    |q x q'|^2 <= g^2 s2, and mr g^2 s2 <= 2 u g^2 + 2 P g <= 2 u b0^2 + 2 P b0. With 5 b0 u <= c (from (U)
    at R >= 6 b0): mr |q x q'|^2 <= 2 b0 (c/5 + P). No d, no pair speed V."""
    mr, s2, g, b0, u, W, P, c, cr2 = (
        unknown(n) for n in ("mr", "s2", "g", "b0", "u", "W", "P", "c", "cr2")
    )
    with given(
        mr > 0, g > 0, b0 > 0, g <= b0, W > 0, u >= 0, P > 0, c > 0, s2 >= 0, cr2 >= 0,
        mr * s2 * g == 2 * (u - W) * g + 2 * P, cr2 <= g**2 * s2, 5 * b0 * u <= c,
        example=[mr == 1, s2 == 2, g == 1, b0 == 1, u == 1, W == 1, P == 1, c == 5, cr2 == 1],
    ):
        k1 = show(mr * s2 * g**2 <= 2 * u * g**2 + 2 * P * g)
        k2 = show(2 * u * g**2 + 2 * P * g <= 2 * u * b0**2 + 2 * P * b0, using=[k1])
        k3 = show(mr * cr2 <= mr * g**2 * s2, using=[k1])
        k4 = show(mr * cr2 <= 2 * u * b0**2 + 2 * P * b0, using=[k1, k2, k3])
        return show(mr * cr2 <= 2 * b0 * (c / 5 + P), using=[k4])


@theorem
def the_outer_angular_momentum_is_bounded_at_a_turn():
    """|Lo| <= |L| + |Lp|, Lp = mr q x q'. So Lo^2 <= (|L| + lp)^2 with lp^2 = mr^2 |q x q'|^2 <= mr * 2 b0 (c/5 + P),
    a number that depends only on the masses and W. Take Lam = |L| + max over the three pairs."""
    lo, lt, lp, Lp = (unknown(n) for n in ("lo", "lt", "lp", "Lp"))
    with given(lo >= 0, lt >= 0, lp >= 0, Lp >= 0, lo <= lt + lp, lp <= Lp):
        s = show(lo <= lt + Lp)
        return s and show(lo**2 <= (lt + Lp) ** 2, using=[s])


@theorem
def at_a_turn_the_outer_kinetic_energy_is_angular():
    """At R' = 0: K = nu |Q'|^2/2 = Lo^2/(2 nu R^2) <= Lam^2/(2 nu R^2) (Lagrange's identity, as before)."""
    R, nu, p2, Lo2, Lam, K = (unknown(n) for n in ("R", "nu", "p2", "Lo2", "Lam", "K"))
    with given(R > 0, nu > 0, p2 >= 0, Lo2 == nu**2 * R**2 * p2, K == nu * p2 / 2, Lo2 <= Lam**2):
        return show(K == Lo2 / (2 * nu * R**2)) and show(K <= Lam**2 / (2 * nu * R**2))


@theorem
def u_times_R_tends_to_c():
    """For R >= 2 b0: c - (c b0 + Lam^2/(2 nu))/R <= u R <= c + 2 c b0/R."""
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
def the_jacobi_equations_and_the_radial_second_derivative():
    """J2. Q'' = -(M/mu)[m_i F(Q + a_j q) + m_j F(Q - a_i q)], F(x) = x/|x|^3, R R'' = |Q'|^2 - R'^2 + Q.Q''."""
    return sorry("hand calculus: Jacobi equations of motion and the second derivative of |Q|")


@theorem
def the_jacobi_split_of_angular_momentum_and_kinetic_energy():
    """J5. L = mr q x q' + nu Q x Q', kinetic energy mr |q'|^2/2 + nu |Q'|^2/2, in the centre-of-mass frame."""
    return sorry("standard: Jacobi split, conservation of L and E")


@theorem
def where_the_far_body_is_beyond_three_b0_the_innermost_pair_is_locally_constant():
    """J8. R_P > 3 b0 and gap_P <= b0 give other gaps > 2 b0, an open condition, so P is locally the
    innermost pair and R = R_P is smooth there."""
    return sorry("hand: continuity of the gaps")


@theorem
def turn_margin_for_any_innermost_pair():
    """At every turn with R > S >= 6 b0: (2/21) c_k/R <= u_P <= c_k/(R - b0), and
    c - (c b0 + Lam^2/(2 nu))/R <= u R <= c + 2 c b0/R. No gate, no switch history."""
    return (
        the_innermost_gap_is_below_the_energy_scale()
        and the_far_body_is_far_from_both_others_and_the_innermost_pair_is_unique()
        and the_energy_split_at_a_turn()
        and the_interaction_is_between_two_bounds()
        and the_turn_gives_a_bound_on_the_outer_kinetic_energy()
        and the_margin_at_a_turn_is_positive_from_six_b0()
        and the_pair_angular_momentum_needs_no_lower_bound_on_the_gaps()
        and the_outer_angular_momentum_is_bounded_at_a_turn()
        and at_a_turn_the_outer_kinetic_energy_is_angular()
        and u_times_R_tends_to_c()
        and the_jacobi_equations_and_the_radial_second_derivative()
        and the_jacobi_split_of_angular_momentum_and_kinetic_energy()
        and where_the_far_body_is_beyond_three_b0_the_innermost_pair_is_locally_constant()
    )
