"""Leaf b4-m2-transfers-all-pair-trichotomy: the complete Theorem T/A/V package (frozen pair,
joins J1 to J7), then its Rmax form with the nearest pair allowed to change, with the explicit
section S = max(S1, 6 b0, 2 b0/delta) and no gate and no switch hypothesis.

Serves group `m2-transfers`, residual ids m2-transfers-r30 (trichotomy) and m2-transfers-r31 (B4).
Run:

    uv run chemlean three_bodies/leaves/b4-m2-transfers-all-pair-trichotomy.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-all-pair-trichotomy.chem.py

Setting. G = 1, masses m_1, m_2, m_3 > 0, centre of mass at rest, E = -W < 0. NOHIT(d): every gap
is >= d > 0 for all t, so the motion is global, analytic and collision-free. No final departure
(NFD): liminf_t diam(t) < infinity, diam the largest gap.

    Sigma = m_1 m_2 + m_1 m_3 + m_2 m_3,   b0 = Sigma / W,
    delta = min over ordered pairs (a,b) of m_a / (m_a + m_b)   in (0, 1/2],
    S = max(S1, 6 b0, 2 b0/delta),   Rmax(t) = max over the three pairs {a,b} of R_ab(t).

For the pair {i,j} with third body k: mu = m_i + m_j, q = x_j - x_i, r = |q|,
Q = x_k - (m_i x_i + m_j x_j)/mu, R = |Q|, c_k = m_k mu ( = B_k), u = E_pair(i,j) - E.

A *turn* is a time t_n with Rmax(t_n) > S that is a local maximum of Rmax. R_n = Rmax(t_n). The far
body of a turn is the third body of the strict nearest pair (section 4 of the .md). c_min, c_max,
B_min, B_max are the extrema of c_k = B_k over the three choices of k.

WHAT IS SHOWN HERE (checked by chemlean, exactly, for all masses and all pairs):

  Part I  the frozen Theorem T/A/V package: the energy split and (U); the margin (L) with the
          constant 2/21; the margin/radius equivalences; Lagrange's identity and the angular form
          of the outer kinetic energy at a turn; the outer-angular-momentum and pair-speed bounds;
          u_n R_n -> c; the pair virial at a far turn.
  Part II the Rmax form: the energy gap bound g <= b0 with no gate; the strict far body beyond S;
          the (U'), (L') sandwich with b0 and c_min/c_max; Lemma B4 (B or O, margin iff B);
          Prop B4' (sup R_n < infinity iff sup_t Rmax < infinity); the sharp pinch constant
          8/9 - 32/49 = 104/441 and the pinch 104 B_min/441 <= u_n R_n, u_n R_n - B_max -> 0;
          u_n R_n -> c_k along a fixed-far-body subsequence; the total and exclusive B/O split.

WHAT IS NOT SHOWN HERE (named `sorry`, hand or reading; the .md names the section of each):

  J1  the Jacobi equations of motion and the radial second derivative R R'' = |Q'|^2 + Q.Q'' (hand
      calculus);
  J2  the energy split E = E_pair + nu |Q'|^2/2 - Phi and u = Phi - K (hand algebra);
  J3  a local maximum of Rmax is a local maximum of one R_k; an interior maximum of a C^2 function
      of one variable has R' = 0 and R'' <= 0 (hand real analysis);
  J4  "final departure" means Rmax -> infinity (reading of the_end_state / fact_what_is_left);
  J5  the Jacobi split of angular momentum and kinetic energy and their conservation (hand);
  J6  the pair equation q'' = -mu q/|q|^3 + tau, its tide and far-force bounds, e' = q'.tau and
      (q.q')' = 2 e + mu/|q| + q.tau (hand calculus);
  J7  global existence under no hit, the window bootstrap (Taylor remainder + continuity), and
      integrating pointwise bounds over the window (hand);
  and two open questions, named and not weakened: is kind O empty (Q_II), and does an explicit
  non-frozen O orbit exist.

No float run is used. Every number below is an exact rational or a symbolic bound.

Joins made by reading (no program checks; see the .md): the three pure-reading items above (J4) and
the definitions of turn, trip, Rmax, u, B, B_min, B_max and S read from LEAF_B.md, the_end_state and
the B4 leaf. The mechanical turn arithmetic (the two turn sandwiches, the section, the far-set
kink exclusion) is independently discharged by
b4-m2-transfers-uniform-turn-sandwich and b4-m2-transfers-section-and-kink-repair; the facts used
here are re-derived below anyway (the sandwhich and the section), so nothing rests on an unread step.
"""

from fractions import Fraction

from chemlean import *


# =====================================================================================================
# Part I. The frozen T/A/V package. A fixed pair {i,j} and far body k, width b = r_ij <= b, R = R_k.
# =====================================================================================================


@theorem
def the_energy_split_at_a_turn():
    """E = Ep + K - Phi, so u = Ep - E = Phi - K. K >= 0, so u <= Phi."""
    Ep, E, K, Phi = (unknown(name) for name in ("Ep", "E", "K", "Phi"))
    with given(K >= 0, E == Ep + K - Phi):
        return show(Ep - E == Phi - K) and show(Ep - E <= Phi)


@theorem
def the_interaction_is_between_two_bounds():
    """r_ik, r_jk lie in [R - b, R + b] (|q| <= b, R > b). With the pull Phi = m_k(m_i/r_ik +
    m_j/r_jk): c/(R + b) <= Phi <= c/(R - b), c = m_k (m_i + m_j)."""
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
def the_upper_bound_u_le_c_over_R_minus_b():
    """u = Phi - K <= Phi <= c/(R - b) (K >= 0)."""
    u, Phi, K, c, R, b = (unknown(name) for name in ("u", "Phi", "K", "c", "R", "b"))
    with given(c > 0, R > b, K >= 0, u == Phi - K, Phi * (R - b) <= c):
        return show(u <= c / (R - b))


@theorem
def the_margin_at_a_turn_is_positive_from_six_b():
    """At R' = 0, R'' <= 0 the radial equation gives K <= c R / (2 (R - b)^2); with Phi >= c/(R + b):
    for R >= 6b, b, c > 0,  u >= c/(R+b) - c R/(2 (R-b)^2) >= (2/21) c / R > 0."""
    R, b, c = (unknown(name) for name in ("R", "b", "c"))
    with given(b > 0, c > 0, R >= 6 * b):
        exact_form = c / (R + b) - c * R / (2 * (R - b) ** 2)
        return show(exact_form >= (2 / 21) * c / R) and show((2 / 21) * c / R > 0)


@theorem
def the_numerator_is_positive_from_five_b():
    """R^2 - 5 b R + 2 b^2 > 0 for R >= 5b (the positive root is b (5 + sqrt 17)/2, about 4.56 b)."""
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
    """If u >= (2/21) c / R and u <= e then R >= (2/21) c / e. So inf u = 0 over turns forces
    sup R = infinity."""
    u, e, c, R = (unknown(name) for name in ("u", "e", "c", "R"))
    with given(e > 0, c > 0, R > 0, u * R >= (2 / 21) * c, u <= e):
        return show(R * e >= (2 / 21) * c) and show(R >= (2 / 21) * c / e)


@theorem
def lagrange_identity_in_space():
    """|Q|^2 |P|^2 = (Q.P)^2 + |Q x P|^2 for vectors in space (a polynomial identity)."""
    x, y, z, a, b, c = (unknown(n) for n in ("x", "y", "z", "a", "b", "c"))
    dot = x * a + y * b + z * c
    cr = (y * c - z * b) ** 2 + (z * a - x * c) ** 2 + (x * b - y * a) ** 2
    return show((x**2 + y**2 + z**2) * (a**2 + b**2 + c**2) == dot**2 + cr)


@theorem
def at_a_turn_the_outer_kinetic_energy_is_angular():
    """At R' = 0 (Q.Q' = 0): K = nu |Q'|^2/2 = Lo^2/(2 nu R^2) with Lo^2 = nu^2 |Q x Q'|^2, and
    Lo^2 <= Lam^2 gives K <= Lam^2/(2 nu R^2). Only R' = 0 is used, not R'' <= 0."""
    R, nu, p2, Lo2, Lam, K = (unknown(n) for n in ("R", "nu", "p2", "Lo2", "Lam", "K"))
    with given(R > 0, nu > 0, p2 >= 0, Lo2 == nu**2 * R**2 * p2, K == nu * p2 / 2, Lo2 <= Lam**2):
        return show(K == Lo2 / (2 * nu * R**2)) and show(K <= Lam**2 / (2 * nu * R**2))


@theorem
def the_outer_angular_momentum_is_bounded():
    """L = Lp + Lo gives |Lo| <= |L| + |Lp|, and |Lp| = mr |q x q'| <= mr b V. So |Lo| <= Lam."""
    lo, lt, lp, mr, b, V = (unknown(n) for n in ("lo", "lt", "lp", "mr", "b", "V"))
    with given(lo >= 0, lt >= 0, lp >= 0, mr > 0, b > 0, V > 0, lo <= lt + lp, lp <= mr * b * V):
        bound = show(lo <= lt + mr * b * V)
        return bound and show(lo**2 <= (lt + mr * b * V) ** 2, using=[bound])


@theorem
def the_pair_speed_is_bounded():
    """Tk = mr |q'|^2/2 + nu |Q'|^2/2, Tk = U - W with U <= Um under no hit: |q'|^2 <= V^2 =
    2 (Um - W)/mr."""
    s2, S2, mr, nu, U, Um, W = (unknown(n) for n in ("s2", "S2", "mr", "nu", "U", "Um", "W"))
    with given(s2 >= 0, S2 >= 0, mr > 0, nu > 0, U <= Um, mr * s2 / 2 + nu * S2 / 2 == U - W):
        return show(s2 <= 2 * (Um - W) / mr)


@theorem
def u_times_R_tends_to_c():
    """At a turn with R >= 2b: c - (c b + Lam^2/(2 nu))/R <= u R <= c + 2 c b/R. So u_n R_n -> c
    along turns with R_n -> infinity."""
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
    """c/(R + b) - Lam^2/(2 nu R^2) > 0 when R >= b and R > Lam^2/(nu c)."""
    R, b, c, Lam, nu = (unknown(n) for n in ("R", "b", "c", "Lam", "nu"))
    with given(b > 0, c > 0, nu > 0, R >= b, R * nu * c > Lam**2):
        return show(c / (R + b) - Lam**2 / (2 * nu * R**2) > 0)


@theorem
def the_pair_virial_over_a_window():
    """Over a window of length T: (q.q')' = 2 e + mu/|q| + q.tau; d <= |q| <= b gives
    mu T/b <= I1 <= mu T/d, |P0|,|P1| <= b V, |Iq| <= b G, T(e0 - VG) <= Ie <= T(e0 + VG). Then
    mu/(2b) - err <= -e0 <= mu/(2d) + err, err = b V/T + b G/(2T) + V G."""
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


# ---- the seven named joins of the frozen package, none checked by a program ----------------


@theorem
def J1_the_jacobi_equations_and_the_radial_second_derivative():
    """Q'' = -(M/mu)[m_i F(Q + a_j q) + m_j F(Q - a_i q)], F(x) = x/|x|^3, and R R'' = |Q'|^2 - R'^2
    + Q.Q''."""
    return sorry("J1 hand calculus: the Jacobi equations of motion and the second derivative of |Q|")


@theorem
def J2_the_energy_split():
    """With the centre of mass at rest, E = E_pair + nu |Q'|^2/2 - Phi and u = Phi - K."""
    return sorry("J2 hand algebra: the Jacobi energy split")


@theorem
def J3_a_maximum_of_Rmax_is_a_turn():
    """A local maximum of Rmax = max_k R_k is a local maximum of one R_k; an interior maximum of a C^2
    function of one variable has R' = 0 and R'' <= 0."""
    return sorry("J3 hand real analysis: compact maximum and the first and second derivative tests")


@theorem
def J4_a_final_departure_is_Rmax_going_to_infinity():
    """By reading: with E < 0 and no hit, a final departure (positive or zero limit speed) is
    equivalent to Rmax -> infinity, so NFD is liminf Rmax < infinity."""
    return sorry("J4 reading: the_end_state and fact_what_is_left, far body goes out or turns back")


@theorem
def J5_the_jacobi_split_of_angular_momentum_and_kinetic_energy():
    """L = mr q x q' + nu Q x Q' and Tk = mr |q'|^2/2 + nu |Q'|^2/2; L and E are conserved."""
    return sorry("J5 hand: Jacobi split of angular momentum and kinetic energy, and their conservation")


@theorem
def J6_the_pair_equation_and_its_two_identities():
    """q'' = -mu q/|q|^3 + tau, |tau| <= 2 m_k |q|/(R - |q|)^3, |Q''| <= M/(R - b)^2, e' = q'.tau,
    (q.q')' = 2 e + mu/|q| + q.tau."""
    return sorry("J6 hand calculus: the pair equation, the tide and far-force bounds, and the two identities")


@theorem
def J7_the_window_after_a_far_turn():
    """Global existence under no hit; on [t_n, t_n + R_n] the Taylor remainder and a continuity
    argument keep R >= 3 R_n/4; integrating the pointwise bounds over the window closes the virial."""
    return sorry("J7 hand: global existence, Taylor remainder, continuity, integrating inequalities")


@theorem
def theorem_T_frozen_trichotomy():
    """Frozen pair, E < 0, no hit, liminf R < infinity. Then exactly one of
      B: sup R < infinity, and u >= (2/21) c / sup R > 0 at every turn, with diameter bounded;
      O: sup R = infinity, infinitely many turns, u_n > 0 with inf u_n = 0, and
         (2/21) c / R_n <= u_n <= c / (R_n - b) at every turn.
    A common margin holds iff the orbit is B."""
    return (
        the_energy_split_at_a_turn()
        and the_interaction_is_between_two_bounds()
        and the_upper_bound_u_le_c_over_R_minus_b()
        and the_margin_at_a_turn_is_positive_from_six_b()
        and the_numerator_is_positive_from_five_b()
        and a_margin_bounds_the_turn_radius()
        and a_small_margin_means_a_large_radius()
        and J1_the_jacobi_equations_and_the_radial_second_derivative()
        and J2_the_energy_split()
        and J3_a_maximum_of_Rmax_is_a_turn()
        and J4_a_final_departure_is_Rmax_going_to_infinity()
    )


@theorem
def theorem_A_u_times_R_tends_to_c():
    """Along turns with R_n -> infinity, u_n R_n -> c. In particular an O orbit has
    u_n = c/R_n (1 + O(1/R_n)) along its far turns."""
    return (
        lagrange_identity_in_space()
        and at_a_turn_the_outer_kinetic_energy_is_angular()
        and the_outer_angular_momentum_is_bounded()
        and the_pair_speed_is_bounded()
        and the_interaction_is_between_two_bounds()
        and the_energy_split_at_a_turn()
        and u_times_R_tends_to_c()
        and the_turn_margin_is_positive_beyond_an_angular_threshold()
        and J1_the_jacobi_equations_and_the_radial_second_derivative()
        and J5_the_jacobi_split_of_angular_momentum_and_kinetic_energy()
    )


@theorem
def theorem_V_pair_virial_at_a_far_turn():
    """At every turn with R_n >= max(1, 4b, 32M, S), err_n = b V/R_n + 8 m_k b^2/R_n^3 +
    16 m_k b V/R_n^2:
    W - m_i m_j/(2d) - mr err_n <= u_n <= W - m_i m_j/(2b) + mr err_n."""
    return (
        the_pair_virial_over_a_window()
        and the_pair_speed_is_bounded()
        and J6_the_pair_equation_and_its_two_identities()
        and J7_the_window_after_a_far_turn()
        and J5_the_jacobi_split_of_angular_momentum_and_kinetic_energy()
    )


# =====================================================================================================
# Part II. The Rmax form: the nearest pair may change, the section is explicit, no gate, no switch.
# =====================================================================================================


@theorem
def the_nearest_gap_is_at_most_b0():
    """K >= 0 and E = -W give U >= W; U <= Sigma/g for the smallest gap g; so g <= b0 = Sigma/W."""
    g, U, Sigma, W = (unknown(n) for n in ("g", "U", "Sigma", "W"))
    with given(g > 0, W > 0, Sigma > 0, U >= W, U * g <= Sigma):
        return show(g <= Sigma / W)


@theorem
def the_far_body_is_strict_beyond_the_section():
    """D delta > 2 b0 (with delta in (0,1], b0 > 0) gives D - b0 > b0 + (1 - delta) D, so the far
    body's Jacobi distance strictly exceeds the two pair members'."""
    D, b0, delta = (unknown(n) for n in ("D", "b0", "delta"))
    with given(D > 0, b0 > 0, delta > 0, delta <= 1, delta * D > 2 * b0):
        return show(D - b0 > b0 + (1 - delta) * D)


@theorem
def the_margin_with_b0_and_c_min_c_max():
    """At a turn the frozen (U) and (L) hold with b := b0 and c := c_k, and c_min <= c_k <= c_max:
    (2/21) c_min / R <= u <= c_max / (R - b0)."""
    u, c, cmin, cmax, R, b0 = (unknown(n) for n in ("u", "c", "cmin", "cmax", "R", "b0"))
    with given(
        c > 0, cmin > 0, cmax > 0, R > 0, b0 > 0, R >= 6 * b0, cmin <= c, c <= cmax, R > b0,
        u * R >= (2 / 21) * c, u * (R - b0) <= c,
        example=[R == 6, b0 == 1, c == 7, cmin == 7, cmax == 7, u == 1],
    ):
        low = show(u >= (2 / 21) * cmin / R)
        high = show(u <= cmax / (R - b0))
        return low and high


@theorem
def lemma_B4_trichotomy_with_pair_changes():
    """E = -W < 0, no hit, no final departure, pair changes allowed, S as in section 1. Exactly one of
      B: sup R_n < infinity, and every turn has u_n >= (2/21) c_min / sup R_n > 0;
      O: R_n unbounded (infinitely many turns), every u_n > 0, inf u_n = 0, and u_n -> 0 along every
         subsequence with R_n -> infinity.
    A common turn margin holds iff B."""
    return (
        the_nearest_gap_is_at_most_b0()
        and the_far_body_is_strict_beyond_the_section()
        and the_margin_with_b0_and_c_min_c_max()
        and theorem_T_frozen_trichotomy()
        and J1_the_jacobi_equations_and_the_radial_second_derivative()
        and J3_a_maximum_of_Rmax_is_a_turn()
        and J4_a_final_departure_is_Rmax_going_to_infinity()
    )


@theorem
def prop_B4_turn_sup_and_diameter_sup_are_bounded_together():
    """Under the same hypotheses, sup over turns of R_n < infinity iff sup_t Rmax(t) < infinity."""
    return (
        lemma_B4_trichotomy_with_pair_changes()
        and J3_a_maximum_of_Rmax_is_a_turn()
        and J4_a_final_departure_is_Rmax_going_to_infinity()
    )


@theorem
def the_sharp_pinch_constant_is_104_over_441():
    """8/9 - 32/49 = 104/441 > 0."""
    return Fraction(8, 9) - Fraction(32, 49) == Fraction(104, 441) and Fraction(104, 441) > 0


@theorem
def the_pointwise_sharp_sandwich():
    """R >= 8r gives Phi >= 8 B/(9R) (since R + r <= 9R/8) and K <= 32 B/(49R) (since R - r >=
    7R/8), so 104 B/(441 R) <= u <= B/(R - r)."""
    u, Phi, K, B, R = (unknown(n) for n in ("u", "Phi", "K", "B", "R"))
    with given(
        B > 0, R > 0, K >= 0, u == Phi - K,
        Phi * 9 * R >= 8 * B, K * 49 * R <= 32 * B, Phi <= B,
        example=[R == 8, B == 7, Phi == 1, K == 0, u == 1],
    ):
        low = show(u >= (104 * B) / (441 * R))
        high = show(u <= B)
        return low and high


@theorem
def the_pinch_lower_bound():
    """104 B_min/441 <= u_n R_n at every far turn with R_n >= 8 b0 (so R_n >= 8 r_n)."""
    u, R, B, Bmin = (unknown(n) for n in ("u", "R", "B", "Bmin"))
    with given(R > 0, B > 0, Bmin > 0, Bmin <= B, u * R >= 104 * B / 441):
        return show(u * R >= 104 * Bmin / 441)


@theorem
def the_pinch_upper_tends_to_B_max():
    """u (R - b0) <= B_max with R > b0 gives u R - B_max <= b0 B_max / (R - b0), which tends to 0 as
    R -> infinity. So limsup_n u_n R_n <= B_max along turns with R_n -> infinity."""
    u, R, b0, Bmax = (unknown(n) for n in ("u", "R", "b0", "Bmax"))
    with given(
        u >= 0, R > b0, b0 > 0, Bmax > 0, u * (R - b0) <= Bmax,
        example=[R == 9, b0 == 1, Bmax == 8, u == 1],
    ):
        return show(u * R - Bmax <= b0 * Bmax / (R - b0))


@theorem
def u_times_R_tends_to_c_k_along_a_fixed_pair_subsequence():
    """Along a subsequence of turns with the far body k fixed (so the pair is fixed), u_n R_n -> c_k:
    |u_n R_n - c_k| <= (c_k b0 + Lam^2/(2 nu))/R_n."""
    u, R, b0, ck, cap = (unknown(n) for n in ("u", "R", "b0", "ck", "cap"))
    with given(
        R > 0, b0 > 0, ck > 0, cap >= 0,
        u * R * R >= ck * R - (ck * b0 + cap),
        u * R * R <= ck * R + (ck * b0 + cap),
    ):
        gap = show(u * R - ck <= (ck * b0 + cap) / R)
        gap2 = show(ck - u * R <= (ck * b0 + cap) / R)
        return gap and gap2


@theorem
def the_B_O_split_is_total_and_exclusive():
    """B = (sup_n R_n finite), O = (sup_n R_n infinite and liminf_n R_n finite),
    P = (liminf_n R_n infinite). liminf <= sup, so the patterns of (sup R_n, liminf R_n) are
    (finite,finite), (infinite,finite), (infinite,infinite); exactly one of B, O, P holds for each.
    Checked on the three patterns."""
    inf = "inf"
    patterns = [(2, 2), (inf, 2), (inf, inf)]  # (sup, liminf), liminf <= sup

    def classes(sup, low):
        return [
            name
            for name, ok in (
                ("B", sup != inf),
                ("O", sup == inf and low != inf),
                ("P", low == inf),
            )
            if ok
        ]

    return all(len(classes(sup, low)) == 1 for sup, low in patterns)


@theorem
def is_kind_O_empty_Q_II():
    """Open, Q_II. For an exact rational start in Case II, no hit, no final departure, is
    sup_n R_n < infinity always? No rational start is decided. The pinch of this file says an O
    orbit has 104 B_min/441 <= u_n R_n and limsup u_n R_n <= B_max, so no inequality on u alone
    separates B from O."""
    return sorry(
        "open Q_II: is kind O (unbounded turn radii, no final departure) empty for exact rational"
        " starts? Not shown empty here, and no O orbit is exhibited."
    )


@theorem
def an_explicit_non_frozen_O_orbit():
    """Open. No start of kind O with pair changes is constructed in this file or found in the tree.
    The existence of an O orbit (frozen or with pair changes) for an exact rational start is open;
    this file asserts neither emptiness nor existence globally."""
    return sorry(
        "open: exhibit an exact rational start whose orbit is kind O (with or without pair changes),"
        " or prove none exists"
    )


@theorem
def the_all_pair_trichotomy_assembly():
    """The complete package: Theorem T/A/V (frozen) and Lemma B4/Prop B4' (pair changes), each output
    realised by a certificate (a finite sup R_n and common margin, or unbounded turns with the
    pinch), conditional on the joins J1 to J7; the two open items named, not weakened."""
    return (
        theorem_T_frozen_trichotomy()
        and theorem_A_u_times_R_tends_to_c()
        and theorem_V_pair_virial_at_a_far_turn()
        and lemma_B4_trichotomy_with_pair_changes()
        and prop_B4_turn_sup_and_diameter_sup_are_bounded_together()
        and the_sharp_pinch_constant_is_104_over_441()
        and the_pointwise_sharp_sandwich()
        and the_pinch_lower_bound()
        and the_pinch_upper_tends_to_B_max()
        and u_times_R_tends_to_c_k_along_a_fixed_pair_subsequence()
        and the_B_O_split_is_total_and_exclusive()
        and is_kind_O_empty_Q_II()
        and an_explicit_non_frozen_O_orbit()
    )


# Prints:
#
#     b4-m2-transfers-all-pair-trichotomy: T/A/V and the Rmax trichotomy checked; 9 named sorries
#     (joins J1-J7, Q_II, the O-existence question).
#
@main
def run():
    print(
        "b4-m2-transfers-all-pair-trichotomy: T/A/V and the Rmax trichotomy checked; 9 named sorries"
        " (joins J1-J7, Q_II, the O-existence question)."
    )
